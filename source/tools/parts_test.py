#!/usr/bin/env python3
"""The places go out in two parts, and the two parts make every place whole again.   python3 tools/parts_test.py   (in the workspace, after a build)

The page held every place with its whole write-up and was 62 MB on January 1, 2027: a first visit fetched and read all of it
before anything showed (the owner timed a direct link at two minutes), and at about 59,000 places it would have passed the
100 MB GitHub allows one file. tools/make.py now leaves in the page what the map, the list, the filters and the sorting read,
and writes the rest to dist/web/data/p/ in 256 files by a sum of the place's id, each named with a stamp of its content.
This reads the build and checks that nothing was lost or misfiled:
   - the page is small, and no file of the site is near GitHub's limit;
   - no place in the page still carries a write-up, and every place keeps what the filters read;
   - the 256 files are there under the names the page gives, each holds the places whose id sums to it, and between them
     they hold every place once, with the write-up the build had for it;
   - version.json keeps v at '0' for Android apps built before this, and gives the build's stamp (as "w" then, as "stamp" since
     the places left the page for data/sites.js on January 2, 2027: tools/sitesfile_test.py).
Run it after changing how make.py writes the places, or pbOf in app.js (tools/parts_test.js checks that the page asks for the
file this test says a place is in)."""
import sys, os, re, json, hashlib
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); WEB = os.path.join(W, 'dist', 'web')
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:200],)))
    if not cond: bad += 1
HEAVY = ('story', 'look', 'accn', 'hook', 'links', 'pn')
def pb_of(i):      # written out again here, not taken from make.py: the two must agree because they are the same sum, not the same code
    h = 0x811c9dc5
    for ch in i.encode('utf-8'): h = ((h ^ ch) * 0x01000193) & 0xffffffff
    return '%02x' % (h & 255)
# the short records: in the page until January 2, 2027, in data/sites.js beside it since (tools/sitesjs.py, tools/sitesfile_test.py)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sitesjs
page = sitesjs.text(WEB)
D = json.loads(page); S = D['sites']; built = {s['id']: s for s in json.load(open(os.path.join(W, 'build', 'sites.json'), encoding='utf-8'))}
size = len(page.encode('utf-8'))
ok('the list of places is under 25 MB (it was 62 MB with every write-up in it)', size < 25e6, '%.1f MB' % (size / 1e6))
big = max(((os.path.getsize(os.path.join(dp, f)), os.path.join(dp, f)) for dp, _, fs in os.walk(WEB) for f in fs))
ok('no file of the site is over 50 MB (GitHub warns at 50 and refuses at 100)', big[0] < 50e6, '%.1f MB %s' % (big[0] / 1e6, big[1][len(WEB):]))
ok('the page has every place the build has', len(S) == len(built) and {s['id'] for s in S} == set(built), '%d and %d' % (len(S), len(built)))
left = [s['id'] + ':' + k for s in S for k in HEAVY if k in s]
ok('no place in the page carries its write-up, its sources or its pin note', not left, left[:3])
ok('a place with an old map keeps in the page the map\'s stamp, and its shelf when it is on one (tools/topo_shelf.py), and nothing else of it', sum(1 for s in S if 'tm' in s) > 1000 and all(list(s['tm']) in (['v'], ['v', 's']) for s in S if 'tm' in s), [s['id'] for s in S if 'tm' in s and list(s['tm']) not in (['v'], ['v', 's'])][:3])
bdk = {'t', 'lo', 'hi', 'q', 'i'}
ok('a place with build dates keeps in the page what the filters, the sorting and a list row read', sum(1 for s in S if s.get('bd', {}).get('q')) > 100 and all(set(s['bd']) <= bdk for s in S if 'bd' in s), [s['id'] for s in S if 'bd' in s and not set(s['bd']) <= bdk][:3])
pb = D.get('pb', '')
ok('the page names 256 stamps', isinstance(pb, str) and len(pb) == 2048 and re.fullmatch(r'[0-9a-f]+', pb) is not None, len(pb))
names = ['%02x-%s.json' % (i, pb[i * 8:i * 8 + 8]) for i in range(256)]
have = sorted(os.listdir(os.path.join(WEB, 'data', 'p'))) if os.path.isdir(os.path.join(WEB, 'data', 'p')) else []
ok('data/p/ holds exactly the 256 files the page names', have == sorted(names), [x for x in have if x not in names][:3] + [x for x in names if x not in have][:3])
seen = {}; wrong = []; stale = []; sizes = []
for i, f in enumerate(names):
    p = os.path.join(WEB, 'data', 'p', f)
    if not os.path.exists(p): continue
    raw = open(p, 'rb').read(); sizes.append(len(raw))
    if hashlib.md5(raw).hexdigest()[:8] != pb[i * 8:i * 8 + 8]: stale.append(f)
    for k, v in json.loads(raw.decode('utf-8')).items():
        if pb_of(k) != '%02x' % i: wrong.append(k)
        if k in seen: wrong.append(k + ' twice')
        seen[k] = v
ok('each file is named with the stamp of what is in it', not stale, stale[:3])
ok('each place is in the file its id sums to, and in no other', not wrong, wrong[:3])
ok('between them the files hold every place', set(seen) == set(built), '%d of %d' % (len(seen), len(built)))
ok('no file is over 1 MB: a place opens after one small fetch', sizes and max(sizes) < 1e6, max(sizes) if sizes else 0)
lost = [k for k in built if any((built[k].get(f) or None) != (seen.get(k, {}).get(f) or None) for f in HEAVY)]
ok('every write-up, every list of sources and every pin note is what the build had', not lost, lost[:3])
keys = [k for k, v in seen.items() if not set(v) <= set(HEAVY) | {'tm', 'bd'}]
ok('the files hold the write-up, the sources, the pin note, the old map and the build dates, and nothing else', not keys, keys[:3])
short = {s['id']: s for s in S}
tmbad = [k for k, v in seen.items() if ('tm' in v) != ('tm' in short[k]) or ('tm' in v and v['tm'].get('v') != short[k]['tm'].get('v')) or ('bd' in v) != ('bd' in short[k]) or ('bd' in v and any(v['bd'].get(x) != y for x, y in short[k]['bd'].items()))]
ok('the old map and the build dates in a file agree with what the page kept of them', not tmbad, tmbad[:3])
ver = json.load(open(os.path.join(WEB, 'version.json')))
ok('version.json keeps v at "0" for older Android apps and gives the build\'s stamp (as "stamp", since the places left the page)', ver.get('v') == '0' and ver.get('stamp') == D.get('v') and bool(D.get('v')), ver)
one = open(os.path.join(W, 'dist', 'Lost-and-Hidden-Atlas.html'), encoding='utf-8').read(3000000)
ok('the single-file copy still holds its places whole (it has no files beside it to fetch)', '"story":' in one and '"pb":' not in one[:200000])
print('parts test: %d checks passed' % n if not bad else 'parts_test.py: %d checks passed, %d FAILED' % (n - bad, bad)); sys.exit(1 if bad else 0)
