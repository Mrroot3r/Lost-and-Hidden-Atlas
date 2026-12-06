#!/usr/bin/env python3
"""Test of tools/ownphoto.py: the owner's own photograph, made ready for the Atlas.
   python3 tools/ownphoto_test.py
Made-up pictures, a made-up repository folder, a made-up place list: nothing of anybody's is read."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
import photo_find as pf
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)[:500]))
    if not cond: fails.append(name)
d = tempfile.mkdtemp(); repo = os.path.join(d, 'repo'); os.makedirs(os.path.join(repo, 'source', 'tools')); tools = os.path.join(d, 'tools'); os.makedirs(tools)
sites = os.path.join(d, 'sites.json'); json.dump([{'id': 'old-kiln-example', 'name': 'Old kiln'}, {'id': 'stone-arch-example', 'name': 'Stone arch'}], open(sites, 'w'))
# a phone's photograph: big, lying on its side, and saying where it was taken
im = Image.new('RGB', (4000, 3000), (120, 90, 60)); ex = Image.Exif(); ex[0x0112] = 6; ex[0x010F] = 'ExamplePhone'
ex[0x8825] = {1: 'N', 2: (42.0, 51.0, 12.0), 3: 'W', 4: (73.0, 53.0, 40.0)}
src = os.path.join(d, 'IMG_0001.jpg'); im.save(src, 'JPEG', exif=ex, quality=90)
ok('the made-up photograph does carry a place, to begin with', 0x8825 in Image.open(src).getexif() and b'Exif' in open(src, 'rb').read())
run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, 'ownphoto.py')] + list(a), capture_output=True, text=True, env=dict(os.environ, OWNPHOTO_SITES=sites, OWNPHOTO_TOOLS=tools))
r = run('add', 'old-kiln-example', src, '--clone', repo)
ok('it is refused until somebody says they looked and nobody is in it', r.returncode != 0 and 'nobody' in (r.stdout + r.stderr).lower() and not os.path.exists(os.path.join(repo, 'source', 'photos', 'own')), r.stdout + r.stderr)
r = run('add', 'no-such-place', src, '--clone', repo, '--nobody')
ok('a place the Atlas does not have is refused', r.returncode != 0 and 'not a place' in (r.stdout + r.stderr), r.stdout + r.stderr)
r = run('add', 'old-kiln-example', src, '--clone', repo, '--nobody')
out = os.path.join(repo, 'source', 'photos', 'own', 'old-kiln-example.jpg')
ok('with that said, the photograph is put in the folder kept for them, named for its place', r.returncode == 0 and os.path.exists(out), r.stdout + r.stderr)
if os.path.exists(out):
    o = Image.open(out); raw = open(out, 'rb').read()
    ok('it is made small enough for a phone: 1280 on its long side', max(o.size) == 1280, o.size)
    ok('it is turned the right way up (the phone held it on its side)', o.size[1] > o.size[0], o.size)
    ok('nothing in the file says where or with what it was taken', len(o.getexif()) == 0 and b'Exif' not in raw and b'ExamplePhone' not in raw and not o.info.get('comment'), [dict(o.getexif()), b'Exif' in raw])
    ok('and it is a few hundred kilobytes at most', len(raw) < 700000, len(raw))
P = pf.all_pics(tools); row = P.get('old-kiln-example')
ok('the place gets a picture row: the address, the size, the owner\'s credit and the Atlas\'s licence', bool(row) and row[0] == 'source/photos/own/old-kiln-example.jpg' and row[3] == 'mrrooterBOTG' and row[4] == 'CC BY 4.0' and row[7] == 'own' and (row[1], row[2]) == Image.open(out).size, row)
ok('and the row is one the Atlas\'s own check passes', bool(row) and pf.row_problem(row) == '', row and pf.row_problem(row))
r = run('add', 'old-kiln-example', src, '--clone', repo, '--nobody')
ok('a second photograph for the same place is refused unless it is to take the first one\'s place', r.returncode != 0 and 'already' in (r.stdout + r.stderr), r.stdout + r.stderr)
r = run('add', 'old-kiln-example', src, '--clone', repo, '--nobody', '--replace')
ok('and with --replace it does', r.returncode == 0, r.stdout + r.stderr)
r = run('check', '--clone', repo)
ok('the check of the folder passes: every row has its file and every file is clean', r.returncode == 0 and 'ok' in r.stdout.lower(), r.stdout + r.stderr)
im.save(os.path.join(repo, 'source', 'photos', 'own', 'stone-arch-example.jpg'), 'JPEG', exif=ex)
r = run('check', '--clone', repo)
ok('a file put there by hand, still saying where it was taken, fails the check', r.returncode != 0 and 'stone-arch-example' in (r.stdout + r.stderr), r.stdout + r.stderr)
print('%d FAILED' % len(fails) if fails else 'ownphoto test passed'); sys.exit(1 if fails else 0)
