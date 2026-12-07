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
# a photograph somebody sent (December 6, 2026): the same road, credited to the sender, with the record of what they agreed to
os.remove(os.path.join(repo, 'source', 'photos', 'own', 'stone-arch-example.jpg'))
sent = json.dumps({'by': 'Example Walker', 'terms': 'p1', 'sha': 'ab' * 32, 'when': '2026-12-06T22:00:00Z', 'row': 2, 'key': ''})
r = run('add', 'stone-arch-example', src, '--clone', repo, '--nobody', '--by', 'Example Walker', '--sent', sent)
P = pf.all_pics(tools); row = P.get('stone-arch-example'); led = os.path.join(repo, 'source', 'photos', 'own', 'sent.json')
ok('a sent photograph goes in credited to the name its sender gave', r.returncode == 0 and bool(row) and row[3] == 'Example Walker' and row[4] == 'CC BY 4.0' and row[7] == 'own' and pf.row_problem(row) == '', r.stdout + r.stderr)
L = json.load(open(led)) if os.path.exists(led) else {}
ok('and what they agreed to is written down beside it: the name, the terms, the hash of what they sent and when', L.get('stone-arch-example', {}).get('by') == 'Example Walker' and L['stone-arch-example'].get('terms') == 'p1' and L['stone-arch-example'].get('sha') == 'ab' * 32, L)
ok('that record says nothing else about them', set(L.get('stone-arch-example', {})) <= {'by', 'terms', 'sha', 'when', 'row', 'key'}, L)
r = run('check', '--clone', repo)
ok('the check passes with the record there', r.returncode == 0, r.stdout + r.stderr)
r = run('add', 'stone-arch-example', src, '--clone', repo, '--nobody', '--replace', '--by', 'Somebody Unrecorded')
ok('a credit that is not the owner\'s is refused without the record of what was sent', r.returncode != 0 and 'sent' in (r.stdout + r.stderr).lower(), r.stdout + r.stderr)
json.dump({}, open(led, 'w'))
r = run('check', '--clone', repo)
ok('and a photograph credited to somebody with no such record fails the check', r.returncode != 0 and 'stone-arch-example' in (r.stdout + r.stderr), r.stdout + r.stderr)
json.dump(L, open(led, 'w'))
r = run('add', 'old-kiln-example', src, '--clone', repo, '--nobody', '--replace')
ok('the owner\'s own still go in as before, with no record needed', r.returncode == 0 and pf.all_pics(tools)['old-kiln-example'][3] == 'mrrooterBOTG' and run('check', '--clone', repo).returncode == 0, r.stdout + r.stderr)
# ---- more than one photograph a place (the owner, December 7, 2026: "a small gallery would be good, id like to have multiple pictures
#      per place"), and an odd find inside a place: a photograph with a few words, marked odd, with its own spot for a dot on the map
im2 = Image.new('RGB', (2000, 1500), (30, 90, 160)); src2 = os.path.join(d, 'IMG_0002.jpg'); im2.save(src2, 'JPEG', quality=90)
r = run('add', 'old-kiln-example', src2, '--clone', repo, '--nobody', '--more', '--caption', 'The iron door of the firebox', '--odd', '--at', '42.00012,-73.80005')
M = pf.all_more(tools).get('old-kiln-example', []); G = [f for f in os.listdir(os.path.join(repo, 'source', 'photos', 'own')) if f.startswith('old-kiln-example--')]
ok('a second photograph goes in beside the first, under a name of its own, and the first stays', r.returncode == 0 and len(G) == 1 and os.path.exists(out) and len(M) == 1 and pf.all_pics(tools)['old-kiln-example'][0].endswith('old-kiln-example.jpg'), r.stdout + r.stderr + str(G))
ok('its row holds the words, that it is an odd find, and where it is', len(M) == 1 and M[0][8] == 'The iron door of the firebox' and M[0][9] == 1 and abs(M[0][10] - 42.00012) < 1e-9 and abs(M[0][11] + 73.80005) < 1e-9 and pf.more_problem(M[0]) == '', M)
if G:
    o2 = Image.open(os.path.join(repo, 'source', 'photos', 'own', G[0]))
    ok('it is made ready like any other: 1280 on its long side, nothing in the file but pixels', max(o2.size) == 1280 and not len(o2.getexif()), o2.size)
r = run('check', '--clone', repo)
ok('the folder passes its check with a gallery in it', r.returncode == 0, r.stdout + r.stderr)
r = run('add', 'old-kiln-example', src2, '--clone', repo, '--nobody', '--more')
ok('the same picture is not added twice', r.returncode != 0 and len(pf.all_more(tools).get('old-kiln-example', [])) == 1, r.stdout + r.stderr)
r = run('add', 'stone-arch-example', src2, '--clone', repo, '--nobody', '--more', '--caption', 'x' * 90)
ok('a caption is a few words, not a paragraph', r.returncode != 0 and 'caption' in (r.stdout + r.stderr).lower(), r.stdout + r.stderr)
r = run('add', 'old-kiln-example', src, '--clone', repo, '--nobody', '--replace')
ok('replacing the first photograph leaves the gallery alone', r.returncode == 0 and len(pf.all_more(tools).get('old-kiln-example', [])) == 1 and run('check', '--clone', repo).returncode == 0, r.stdout + r.stderr)
X = pf.merge_more(pf.all_more(tools), {'old-kiln-example'})
ok('for the site: the place\'s extra photographs as [address, width, height, who, licence, page, words, odd, lat, lon]', list(X) == ['old-kiln-example'] and len(X['old-kiln-example'][0]) == 10 and X['old-kiln-example'][0][6] == 'The iron door of the firebox' and X['old-kiln-example'][0][7] == 1 and X['old-kiln-example'][0][8] == 42.00012, X)
ok('a place that is gone has none', pf.merge_more(pf.all_more(tools), {'stone-arch-example'}) == {})
bad = list(M[0]) if M else []
if bad:
    b1 = tuple(bad[:8] + ['fine', 2, None, None]); b2 = tuple(bad[:8] + ['fine', 1, 42.0, None]); b3 = tuple(['https://upload.wikimedia.org/x.jpg'] + bad[1:])
    ok('a gallery row with a wrong mark, half a position or a picture from elsewhere is refused by the check', pf.more_problem(b1) != '' and pf.more_problem(b2) != '' and pf.more_problem(b3) != '', [pf.more_problem(b1), pf.more_problem(b2), pf.more_problem(b3)])
# a crop, for a picture that is good but for what stands at its edge (the first sent photograph had a passer-by at one side)
r = run('add', 'stone-arch-example', src2, '--clone', repo, '--nobody', '--more', '--crop', '0,0.25,0.5,1')
M2 = pf.all_more(tools).get('stone-arch-example', [])
ok('--crop keeps the part asked for (left, top, right, bottom, as parts of the picture)', r.returncode == 0 and len(M2) == 1 and (M2[0][1], M2[0][2]) == (1000, 1125), r.stdout + r.stderr + str(M2))
print('%d FAILED' % len(fails) if fails else 'ownphoto test passed'); sys.exit(1 if fails else 0)
