#!/usr/bin/env python3
"""Checks the Atlas's side of the old maps' shelves (tools/topo_shelf.py; GUIDE.md section 3, "The old maps' shelves").

The old-map pictures are most of the Atlas's size and GitHub allows a published site 1 GB, so since January 2027 they live in
four repositories of their own ("shelves"), each with its own site, which take new pictures from the Atlas's topo/ folder every
hour (source/shelf/shelve.py, tools/shelf_test.py). The Atlas's build asks each shelf what it holds (its index.json), marks
those places so the page fetches the picture from the shelf, and a day later stops keeping its own copy.

This test makes a small working folder and four pretend shelves (folders read as file:// addresses) and checks:
  - stamp: every picture on file gets its stamp in the record (meta.json), the one the page and the shelves use
  - look:  what the shelves hold is written down with the day it was first seen; a later look keeps that day; a picture cut
           again is not counted until its shelf has the new one; a shelf that does not answer loses nothing; a picture that
           is neither on file nor on a shelf is forgotten, so the next build cuts it again; with the shelves off, nothing
  - plan:  which pictures the page is sent to a shelf for, and which the Atlas still keeps (the rule make.py builds by)

    python3 tools/topo_shelf_test.py
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (got,)))
    if not cond: fails.append(what)
def webp(seed): return b'RIFF' + (len(seed) + 4).to_bytes(4, 'little') + b'WEBP' + seed
def v6(b): return hashlib.md5(b).hexdigest()[:6]
tmp = tempfile.mkdtemp(prefix='atlas-topo-shelf-')
try:
    W = os.path.join(tmp, 'w'); os.makedirs(os.path.join(W, 'build', 'topo')); os.makedirs(os.path.join(W, 'src'))
    B = os.path.join(W, 'build', 'topo')
    ids = ['alpha-mill', 'beta-church', 'gamma-bridge', 'delta-house', 'epsilon-hall', 'kept-for-tests']
    pic = {i: webp(i.encode() * 11) for i in ids}
    meta = {i: {'b': [1, 2, 3, 4], 'y': 1900, 'q': 'Quad', 'sc': 62500} for i in ids}
    meta['zeta-lost'] = {'b': [1, 2, 3, 4], 'y': 1901, 'q': 'Quad', 'sc': 62500}                 # in the record, on no shelf, no picture on file
    meta['eta-away'] = {'b': [1, 2, 3, 4], 'y': 1902, 'q': 'Quad', 'sc': 62500, 'v': 'aaaaaa'}   # no picture on file, but a shelf has it
    for i in ids: open(os.path.join(B, i + '.webp'), 'wb').write(pic[i])
    json.dump(meta, open(os.path.join(B, 'meta.json'), 'w'))
    cfg = {'n': 4, 'url': 'https://example.invalid/maps-{n}/', 'days': 1, 'keep': ['kept-for-tests']}
    json.dump(cfg, open(os.path.join(W, 'src', 'topo_shelves.json'), 'w'))
    SH = os.path.join(tmp, 'shelves'); URL = 'file://' + SH + '/maps-{n}/'
    def shelf(n, v): os.makedirs(os.path.join(SH, 'maps-%d' % n), exist_ok=True); json.dump({'shelf': n, 'of': 4, 'count': len(v), 'v': v}, open(os.path.join(SH, 'maps-%d' % n, 'index.json'), 'w'))
    def run(*a, today='2027-01-10', url=URL):
        e = dict(os.environ); e.update({'ATLAS': W, 'ATLAS_SHELF_URL': url, 'ATLAS_TODAY': today})
        r = subprocess.run([sys.executable, os.path.join(T, 'topo_shelf.py')] + list(a), env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); return r.returncode, r.stdout
    rd = lambda f: json.load(open(os.path.join(B, f)))

    # ---- stamp
    rc, out = run('stamp'); m = rd('meta.json')
    ok('stamp: every picture on file gets its stamp in the record, the first six letters of its md5', rc == 0 and all(m[i].get('v') == v6(pic[i]) for i in ids), out[-200:])
    ok('stamp: a record with no picture on file is left as it is', 'v' not in m['zeta-lost'] and m['eta-away']['v'] == 'aaaaaa' and m['alpha-mill']['y'] == 1900)
    before = open(os.path.join(B, 'meta.json')).read(); run('stamp')
    ok('stamp: run again, it changes nothing', open(os.path.join(B, 'meta.json')).read() == before)

    # ---- look
    shelf(1, {'alpha-mill': v6(pic['alpha-mill']), 'eta-away': 'aaaaaa'}); shelf(2, {'beta-church': v6(pic['beta-church']), 'kept-for-tests': v6(pic['kept-for-tests'])})
    shelf(3, {'gamma-bridge': 'ffffff'}); shelf(4, {})      # shelf 3 has an older cut of gamma-bridge; delta-house and epsilon-hall are on no shelf yet
    rc, out = run('look'); s = rd('shelved.json'); m = rd('meta.json')
    ok('look: a picture a shelf holds, with the same stamp, is written down with its shelf and the day', rc == 0 and s.get('alpha-mill') == [1, v6(pic['alpha-mill']), '2027-01-10'] and s.get('beta-church') == [2, v6(pic['beta-church']), '2027-01-10'] and s.get('eta-away') == [1, 'aaaaaa', '2027-01-10'], [out[-300:], s])
    ok('look: a picture whose shelf has an older cut is not counted yet', 'gamma-bridge' not in s, s.get('gamma-bridge'))
    ok('look: a picture on no shelf is not counted', 'delta-house' not in s and 'epsilon-hall' not in s)
    ok('look: a picture that is neither on file nor on a shelf is forgotten, so the next build cuts it again', 'zeta-lost' not in m and 'eta-away' in m and all(i in m for i in ids), sorted(m))
    rc, out = run('look', today='2027-01-12'); s2 = rd('shelved.json')
    ok('look: a later look keeps the day a picture was first seen', s2.get('alpha-mill') == [1, v6(pic['alpha-mill']), '2027-01-10'], s2.get('alpha-mill'))
    shelf(3, {'gamma-bridge': v6(pic['gamma-bridge'])}); run('look', today='2027-01-12'); s3 = rd('shelved.json')
    ok('look: when the shelf has the new cut, it is counted from that day', s3.get('gamma-bridge') == [3, v6(pic['gamma-bridge']), '2027-01-12'], s3.get('gamma-bridge'))
    # a picture cut again after it was shelved
    open(os.path.join(B, 'alpha-mill.webp'), 'wb').write(webp(b'cut again' * 30)); run('stamp'); run('look', today='2027-01-13'); s4 = rd('shelved.json')
    ok('look: a picture cut again is no longer counted until its shelf has the new cut', 'alpha-mill' not in s4 and rd('meta.json')['alpha-mill']['v'] == v6(webp(b'cut again' * 30)), s4.get('alpha-mill'))
    # a shelf that does not answer
    shutil.rmtree(os.path.join(SH, 'maps-2')); rc, out = run('look', today='2027-01-14'); s5 = rd('shelved.json')
    ok('look: a shelf that does not answer loses nothing, and the tool says so', rc == 0 and s5.get('beta-church') == [2, v6(pic['beta-church']), '2027-01-10'] and 'did not answer' in out, [out[-200:], s5.get('beta-church')])
    # eta-away has no picture on file: while its shelf is unreachable its record must stay
    shutil.rmtree(os.path.join(SH, 'maps-1')); run('look', today='2027-01-14')
    ok('look: a picture kept only on a shelf that does not answer is not forgotten', 'eta-away' in rd('meta.json') and rd('shelved.json').get('eta-away') == [1, 'aaaaaa', '2027-01-10'])
    # shelves switched off
    json.dump(dict(cfg, n=0), open(os.path.join(W, 'src', 'topo_shelves.json'), 'w')); keep = open(os.path.join(B, 'shelved.json')).read(); rc, out = run('look', today='2027-01-15')
    ok('look: with the shelves switched off (n is 0) it asks nothing and changes nothing', rc == 0 and open(os.path.join(B, 'shelved.json')).read() == keep and 'off' in out, out[-160:])
    json.dump(cfg, open(os.path.join(W, 'src', 'topo_shelves.json'), 'w'))

    # ---- plan: what make.py builds by
    import topo_shelf as TS
    shelved = {'beta-church': [2, 'bbbbbb', '2027-01-10'], 'gamma-bridge': [3, 'cccccc', '2027-01-12'], 'kept-for-tests': [2, 'kkkkkk', '2027-01-01'], 'eta-away': [1, 'aaaaaa', '2027-01-10'], 'old-cut': [4, 'oooooo', '2027-01-01']}
    P = lambda i, v, have, today='2027-01-12', c=cfg: TS.plan(i, v, have, shelved, c, today)
    ok('plan: a picture on no shelf is the Atlas\'s to keep and to serve', P('delta-house', 'dddddd', True) == (0, True), P('delta-house', 'dddddd', True))
    ok('plan: one first seen on its shelf today is served from the shelf, and the Atlas keeps its copy for now', P('gamma-bridge', 'cccccc', True) == (3, True), P('gamma-bridge', 'cccccc', True))
    ok('plan: once it has been there the days the setting says, the Atlas keeps it no longer', P('beta-church', 'bbbbbb', True) == (2, False) and P('beta-church', 'bbbbbb', True, today='2027-01-10') == (2, True) and P('beta-church', 'bbbbbb', True, today='2027-01-11') == (2, False), [P('beta-church', 'bbbbbb', True), P('beta-church', 'bbbbbb', True, today='2027-01-11')])
    ok('plan: a picture the tests use stays with the Atlas and is served from it, whatever the shelves hold', P('kept-for-tests', 'kkkkkk', True) == (0, True))
    ok('plan: one that is only on a shelf is served from it', P('eta-away', 'aaaaaa', False) == (1, False))
    ok('plan: a shelf\'s older cut does not count: the Atlas serves its own newer one', P('old-cut', 'nnnnnn', True) == (0, True))
    ok('plan: a picture that is nowhere has no old map', P('nowhere', 'xxxxxx', False) is None and P('old-cut', 'nnnnnn', False) is None)
    ok('plan: with the shelves switched off everything on file is the Atlas\'s, and what is not on file has no old map', P('beta-church', 'bbbbbb', True, c=dict(cfg, n=0)) == (0, True) and P('eta-away', 'aaaaaa', False, c=dict(cfg, n=0)) is None)
    ok('plan: a longer wait in the setting is kept', P('beta-church', 'bbbbbb', True, today='2027-01-12', c=dict(cfg, days=7)) == (2, True) and P('beta-church', 'bbbbbb', True, today='2027-01-17', c=dict(cfg, days=7)) == (2, False))
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('\n' + ('%d FAILED' % len(fails) if fails else 'topo shelf test: all passed')); sys.exit(1 if fails else 0)
