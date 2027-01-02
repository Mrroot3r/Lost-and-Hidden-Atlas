#!/usr/bin/env python3
"""Checks the script a shelf of old-map pictures runs (source/shelf/shelve.py; GUIDE.md section 3, "The old maps' shelves").

The old-map pictures are most of the Atlas's size, and GitHub allows a published site 1 GB (January 2027: the site was over it),
so they live in a few repositories of their own, each with its own site. Every hour a shelf takes from the Atlas's topo/ folder
the pictures that belong to it, and the Atlas's build stops keeping a picture once a shelf has shown it for a day
(tools/topo_shelf.py, tools/topo_shelf_test.py). This test makes a small Atlas and four shelves in a temporary folder.

    python3 tools/shelf_test.py [<clone of the repository>]
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
REPO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/lost-and-hidden-atlas'
SHELVE = os.path.join(REPO, 'source', 'shelf', 'shelve.py')
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (got,)))
    if not cond: fails.append(what)
def webp(seed): return b'RIFF' + (len(seed) + 4).to_bytes(4, 'little') + b'WEBP' + seed
def run(atlas, shelf_dir, env=None, name=None):
    e = dict(os.environ); e.pop('GITHUB_REPOSITORY', None); e.pop('SHELF', None); out = os.path.join(shelf_dir, '..', 'out-' + os.path.basename(shelf_dir)); open(out, 'w').close()
    e['GITHUB_OUTPUT'] = out; e.update(env or {})
    r = subprocess.run([sys.executable, SHELVE, atlas, shelf_dir], env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    o = dict(l.split('=', 1) for l in open(out).read().split('\n') if '=' in l)
    return r.returncode, r.stdout, o
def held(d):
    t = os.path.join(d, 'topo'); return sorted(f[:-5] for f in os.listdir(t)) if os.path.isdir(t) else []
def index(d): return json.load(open(os.path.join(d, 'index.json')))

if not os.path.exists(SHELVE): print('FAIL no', SHELVE); sys.exit(1)
tmp = tempfile.mkdtemp(prefix='atlas-shelf-')
try:
    atlas = os.path.join(tmp, 'atlas'); topo = os.path.join(atlas, 'topo'); os.makedirs(topo)
    ids = ['bannerman', 'joliet-iron-works', 'pig-rock-speculator', 'fort-frederick'] + ['place-%02d-of-the-test' % i for i in range(60)]
    for i in ids: open(os.path.join(topo, i + '.webp'), 'wb').write(webp(i.encode() * 9))
    # what a shelf must not take
    open(os.path.join(topo, 'notes.txt'), 'w').write('not a picture')
    open(os.path.join(topo, 'not-a-picture.webp'), 'wb').write(b'<html>hello</html>' * 3)
    open(os.path.join(topo, 'Bad Name.webp'), 'wb').write(webp(b'x' * 40))
    open(os.path.join(topo, 'far-too-big.webp'), 'wb').write(webp(b'\0' * (3 * 1024 * 1024)))
    os.symlink(os.path.join(topo, 'bannerman.webp'), os.path.join(topo, 'a-link.webp'))
    S = {n: os.path.join(tmp, 'Lost-and-Hidden-Atlas-maps-%d' % n) for n in (1, 2, 3, 4)}
    for d in S.values(): os.makedirs(d)
    R = {n: run(atlas, S[n], {'SHELF': str(n)}) for n in S}
    H = {n: held(S[n]) for n in S}
    ok('every shelf ran', all(R[n][0] == 0 for n in S), [R[n][1][-200:] for n in S if R[n][0]])
    ok('between them the four shelves hold every picture, each on one shelf only', sorted(sum(H.values(), [])) == sorted(ids), [len(H[n]) for n in S])
    ok('and the pictures are spread: no shelf is empty and none has more than half', all(0 < len(H[n]) <= len(ids) // 2 for n in S), [len(H[n]) for n in S])
    ok('nothing that is not a small picture with a plain name was taken', not any(x in sum(H.values(), []) for x in ('not-a-picture', 'Bad Name', 'far-too-big', 'a-link', 'notes')) and 'refused' in ''.join(R[n][1] for n in S), ''.join(R[n][1] for n in S)[-300:])
    i1 = index(S[1])
    ok('a shelf\'s index says which shelf it is, how many there are, and each picture with a stamp of its content', i1['shelf'] == 1 and i1['of'] == 4 and i1['count'] == len(H[1]) and sorted(i1['v']) == H[1] and all(i1['v'][k] == hashlib.md5(open(os.path.join(topo, k + '.webp'), 'rb').read()).hexdigest()[:6] for k in H[1]), i1)
    ok('the stamp is the one the page gives the picture (the first six letters of its md5)', all(len(v) == 6 for v in i1['v'].values()))
    ok('a run that took something says so to the workflow', R[1][2].get('changed') == 'yes' and R[1][2].get('took') == str(len(H[1])) and R[1][2].get('holds') == str(len(H[1])), R[1][2])
    # the sum is the Atlas's own: the page puts "bannerman" in file d1 of data/p/ (the low eight bits), and the shelf is read from the bits above
    sys.path.insert(0, os.path.dirname(SHELVE)); import shelve as SH
    ok('the sum over the id is the one the page uses (FNV-1a)', SH.fnv('bannerman') & 255 == 0xd1 and SH.fnv('joliet-iron-works') & 255 == 0x1a, [hex(SH.fnv('bannerman') & 255), hex(SH.fnv('joliet-iron-works') & 255)])
    ok('and a picture\'s shelf is worked out from it alone', all(SH.shelf_of(k, 4) == n for n in S for k in H[n]))
    # a second run changes nothing
    before = open(os.path.join(S[2], 'index.json')).read(); r2 = run(atlas, S[2], {'SHELF': '2'})
    ok('an hour later, with nothing new, the shelf takes nothing and says nothing changed', r2[0] == 0 and r2[2].get('changed') == 'no' and r2[2].get('took') == '0' and open(os.path.join(S[2], 'index.json')).read() == before, r2[2])
    # a picture cut again (its place moved): only its shelf takes it, and the stamp follows
    k = H[3][0]; open(os.path.join(topo, k + '.webp'), 'wb').write(webp(b'cut again ' * 20)); new = hashlib.md5(open(os.path.join(topo, k + '.webp'), 'rb').read()).hexdigest()[:6]
    r3 = run(atlas, S[3], {'SHELF': '3'}); r1 = run(atlas, S[1], {'SHELF': '1'})
    ok('a picture that was cut again is taken again by its own shelf, and its stamp changes', r3[2].get('took') == '1' and index(S[3])['v'][k] == new and open(os.path.join(S[3], 'topo', k + '.webp'), 'rb').read() == open(os.path.join(topo, k + '.webp'), 'rb').read() and r1[2].get('took') == '0', [r3[2], r1[2]])
    # the Atlas stops keeping a picture the shelf has: the shelf still holds it
    gone = H[4][0]; os.remove(os.path.join(topo, gone + '.webp')); r4 = run(atlas, S[4], {'SHELF': '4'})
    ok('when the Atlas no longer keeps a picture, the shelf still holds it', r4[0] == 0 and gone in held(S[4]) and gone in index(S[4])['v'] and r4[2].get('changed') == 'no', r4[2])
    # a new picture arrives
    open(os.path.join(topo, 'a-new-place.webp'), 'wb').write(webp(b'new' * 30)); T = {n: run(atlas, S[n], {'SHELF': str(n)}) for n in S}
    ok('a new picture goes to one shelf', sorted(T[n][2].get('took') for n in S) == ['0', '0', '0', '1'] and sum('a-new-place' in held(S[n]) for n in S) == 1, [T[n][2] for n in S])
    # a shelf knows its number from its repository's name
    d7 = os.path.join(tmp, 'elsewhere'); os.makedirs(d7); r7 = run(atlas, d7, {'GITHUB_REPOSITORY': 'Someone/Lost-and-Hidden-Atlas-maps-2'})
    ok('a shelf knows its number from the end of its repository\'s name', r7[0] == 0 and index(d7)['shelf'] == 2 and held(d7) == sorted(k for k in held(S[2]) if os.path.exists(os.path.join(topo, k + '.webp'))), [r7[1][-120:], len(held(d7)), len(held(S[2]))])
    d8 = os.path.join(tmp, 'nameless'); os.makedirs(d8); r8 = run(atlas, d8)
    ok('and one that cannot tell its number takes nothing and fails', r8[0] != 0 and not held(d8), r8[1][-160:])
    # more shelves later: the Atlas's file says eight; the first four keep everything and take only what is theirs of the new
    os.makedirs(os.path.join(atlas, 'source', 'src')); json.dump({'n': 8}, open(os.path.join(atlas, 'source', 'src', 'topo_shelves.json'), 'w'))
    for i in range(40): open(os.path.join(topo, 'later-%02d.webp' % i), 'wb').write(webp(('later %d' % i).encode() * 7))
    was = {n: held(S[n]) for n in S}; U = {n: run(atlas, S[n], {'SHELF': str(n)}) for n in S}; S5 = os.path.join(tmp, 'Lost-and-Hidden-Atlas-maps-5'); os.makedirs(S5); r5 = run(atlas, S5, {'SHELF': '5'})
    now = {n: held(S[n]) for n in S}
    ok('when there are more shelves, the older ones keep every picture they had', all(set(was[n]) <= set(now[n]) for n in S) and index(S[1])['of'] == 8, [len(was[n]) for n in S])
    ok('and a new shelf takes its share of what is in the Atlas\'s folder, by the new count', r5[0] == 0 and len(held(S5)) > 0 and all(SH.shelf_of(k, 8) == 5 for k in held(S5)), [r5[1][-120:], len(held(S5))])
    ok('a later picture is taken by the shelf the new count gives it', all(SH.shelf_of(k, 8) == n for n in S for k in now[n] if k.startswith('later-')) and sum(len([k for k in now[n] if k.startswith('later-')]) for n in S) > 0)
    json.dump({'n': 0}, open(os.path.join(atlas, 'source', 'src', 'topo_shelves.json'), 'w')); open(os.path.join(topo, 'while-off.webp'), 'wb').write(webp(b'off' * 30)); r9 = run(atlas, S[1], {'SHELF': '1'})
    ok('with the shelves switched off in the Atlas (n is 0) a shelf takes nothing and keeps what it has', r9[0] == 0 and held(S[1]) == now[1] and not any('while-off' in held(S[n]) for n in S), r9[1][-160:])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('\n' + ('%d FAILED' % len(fails) if fails else 'shelf test: all passed')); sys.exit(1 if fails else 0)
