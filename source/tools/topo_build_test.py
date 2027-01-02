#!/usr/bin/env python3
"""Checks that the built site agrees with the old maps' shelves (tools/topo_shelf.py; GUIDE.md section 3, "The old maps' shelves").

It reads the working folder's record (build/topo/meta.json, build/topo/shelved.json, src/topo_shelves.json) and the build in
dist/web, and for every place asks the rule (topo_shelf.plan) what should have come out:
  - a place has an old map in the page exactly when its picture is on file or on a shelf with the same stamp
  - it carries a shelf's number (tm.s) exactly when the rule sends the page to a shelf, in the page and in its file of data/p/
  - the site's topo/ folder holds exactly the pictures the Atlas still keeps: those on no shelf yet, those first seen on a shelf
    less than "days" days ago, and those of the places the tests use
  - the page's data gives the shelves' address (tsh) exactly when the shelves are switched on
It passes on any state of the shelves, before the pictures moved and after, so it runs with every build.

    python3 tools/topo_build_test.py            (after tools/all.sh or tools/make.py)
"""
import glob, json, os, re, sys
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
R = os.environ.get('ATLAS', '/home/claude/atlas').rstrip('/') + '/'
import topo_shelf as TS
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:400],)))
    if not cond: fails.append(what)
WEB = R + 'dist/web/'; B = R + 'build/topo/'
html = open(WEB + 'index.html', encoding='utf-8').read()
D = json.loads(re.search(r'<script type="application/json" id="d-sites">([\s\S]*?)</script>', html).group(1))
cfg = TS.config(R); meta = json.load(open(B + 'meta.json')); shelved = json.load(open(B + 'shelved.json')) if os.path.exists(B + 'shelved.json') else {}
import datetime
built = json.load(open(WEB + 'version.json')).get('built', '')
try: day = datetime.datetime.strptime(built, '%B %d, %Y').date().isoformat()      # the day the build was made: the rule counts days from it
except Exception: day = TS.today()
day = os.environ.get('ATLAS_TODAY') or day
whole = {}
for f in glob.glob(WEB + 'data/p/*.json'): whole.update(json.load(open(f)))
site = {f[:-5] for f in os.listdir(WEB + 'topo') if f.endswith('.webp')}
want_tm = {}; want_file = set(); n_shelf = 0
for s in D['sites']:
    m = meta.get(s['id']); have = os.path.exists(B + s['id'] + '.webp')
    v = (TS.stamp_of(B + s['id'] + '.webp') if have else m.get('v')) if m else None
    p = TS.plan(s['id'], v, have, shelved, cfg, day) if (m and v) else None
    if p is None: continue
    want_tm[s['id']] = (v, p[0]); n_shelf += 1 if p[0] else 0
    if p[1]: want_file.add(s['id'])
got_tm = {s['id']: (s['tm'].get('v'), s['tm'].get('s', 0)) for s in D['sites'] if s.get('tm')}
bad = [i for i in set(want_tm) | set(got_tm) if want_tm.get(i) != got_tm.get(i)]
ok('every place has the old map the rule gives it, from the Atlas or from the shelf that holds it (%d places with one, %d of them on a shelf)' % (len(want_tm), n_shelf), not bad and len(want_tm) > 1000, [(i, want_tm.get(i), got_tm.get(i)) for i in bad[:5]])
bad2 = [i for i in got_tm if (whole.get(i, {}).get('tm') or {}).get('s', 0) != got_tm[i][1] or (whole.get(i, {}).get('tm') or {}).get('v') != got_tm[i][0] or not (whole.get(i, {}).get('tm') or {}).get('b')]
ok('a place\'s file of data/p/ says the same, with the map\'s year and corners', not bad2, bad2[:5])
ok('the site\'s topo/ folder holds exactly the pictures the Atlas still keeps (%d)' % len(want_file), site == want_file, [sorted(site - want_file)[:5], sorted(want_file - site)[:5]])
keep = [i for i in cfg['keep'] if i in got_tm]
ok('the places the tests use keep their pictures with the Atlas and are served from it (%d)' % len(keep), len(keep) >= 10 and all(i in site and got_tm[i][1] == 0 for i in keep), [i for i in keep if i not in site or got_tm[i][1]])
ok('no place is sent to a shelf whose number is not a whole number from 1 up', all(isinstance(x[1], int) and x[1] >= 0 for x in got_tm.values()))
on = cfg['n'] > 0 and '{n}' in cfg['url']
ok('the page\'s data gives the shelves\' address exactly when the shelves are on', (D.get('tsh') == cfg['url']) if on else ('tsh' not in D), D.get('tsh'))
ok('with the shelves off, no place is sent to one', on or not any(x[1] for x in got_tm.values()))
mb = sum(os.path.getsize(WEB + 'topo/' + f) for f in os.listdir(WEB + 'topo')) / 1e6
print('     the site\'s topo/ folder: %d pictures, %.0f MB' % (len(site), mb))
print('\n' + ('%d FAILED' % len(fails) if fails else 'topo build test: %d checks passed' % 7)); sys.exit(1 if fails else 0)
