#!/usr/bin/env python3
"""The Atlas's side of the old maps' shelves (GUIDE.md section 3, "The old maps' shelves").

The old-map pictures (topo/<place id>.webp, one per place, about 30 KB each) were two thirds of the published site, which had
passed the 1 GB GitHub allows, and they grow with every place. Since January 2027 they live in a few repositories of their own,
the shelves, each with a site of its own. Every hour a shelf takes from the Atlas's topo/ folder the new pictures that belong
to it (source/shelf/shelve.py; which shelf is a sum over the place's id). This tool is what the Atlas's own build does about it:

    python3 tools/topo_shelf.py stamp     give every picture on file its stamp in build/topo/meta.json ("v": the first six
                                          letters of its md5, the stamp the page and the shelves use). Every build runs it.
    python3 tools/topo_shelf.py look      ask each shelf's published site what it holds (index.json) and write
                                          build/topo/shelved.json: {place id: [shelf, stamp, the day it was first seen there]}.
                                          Only the site build on main runs it (ATLAS_SHELVES=1 in tools/ci_build.sh).
    python3 tools/topo_shelf.py list      count what is where

make.py then builds by plan() below: a place whose picture a shelf holds, with the same stamp, is marked with the shelf's
number (tm.s) and the page fetches the picture there; the Atlas goes on keeping its own copy for "days" days after it first
saw the picture on the shelf (a page already open, or kept on a device, still asks the Atlas), and then keeps it no longer.
The pictures of the places listed under "keep" in src/topo_shelves.json always stay with the Atlas and are served from it:
the tests and the front page's screenshots use them, and they work with no network.

Nothing here can lose a picture: the Atlas drops its copy only after a shelf's published site has listed it with the same
stamp; a shelf that does not answer changes nothing; and a picture that turns out to be nowhere is forgotten in the record,
so the next build cuts it again. Set "n" to 0 in src/topo_shelves.json to switch the shelves off (the Atlas then serves what
it has on file; to go back to one host, copy every shelf's topo/ folder back first).
Tests: tools/topo_shelf_test.py, tools/shelf_test.py."""
import datetime, hashlib, json, os, sys, time, urllib.request
R = os.environ.get('ATLAS', '/home/claude/atlas').rstrip('/') + '/'
B = R + 'build/topo/'
UA = {'User-Agent': 'lost-hidden-atlas-build/1.0'}

def config(root=None):
    p = (root or R) + 'src/topo_shelves.json'
    c = json.load(open(p)) if os.path.exists(p) else {}
    return {'n': int(c.get('n') or 0), 'url': str(c.get('url') or ''), 'days': int(c.get('days', 1)), 'keep': list(c.get('keep') or [])}

def today():
    return os.environ.get('ATLAS_TODAY') or datetime.date.today().isoformat()

def _days(a, b):
    try: return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
    except Exception: return 0      # a day that cannot be read counts as today: the Atlas keeps its copy

def plan(pid, v, have, shelved, cfg, day):
    """Where the page fetches a place's old map, and whether the Atlas's build keeps its own copy of the picture.
    Returns None when the place has no old map to show (no picture on file and none on a shelf with this stamp), or
    (shelf, keep): shelf 0 is the Atlas's own topo/ folder, and keep says the build copies the picture into the site."""
    if have and pid in cfg.get('keep', ()): return (0, True)
    rec = shelved.get(pid) if cfg.get('n', 0) > 0 else None
    if rec and rec[1] == v:
        return (int(rec[0]), bool(have) and _days(rec[2], day) < cfg.get('days', 1))
    return (0, True) if have else None

def stamp_of(path):
    with open(path, 'rb') as f: return hashlib.md5(f.read()).hexdigest()[:6]

def _load(p, d):
    return json.load(open(p)) if os.path.exists(p) else d

def stamp():
    meta = _load(B + 'meta.json', {}); n = 0
    for pid, m in meta.items():
        p = B + pid + '.webp'
        if not os.path.exists(p): continue
        v = stamp_of(p)
        if m.get('v') != v: m['v'] = v; n += 1
    if n: json.dump(meta, open(B + 'meta.json', 'w'))
    print('old maps: %d stamped anew, %d in the record' % (n, len(meta))); return 0

def _index(url):
    for a in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: j = json.load(r)
            v = j.get('v')
            if isinstance(v, dict): return v
        except Exception: pass
        if a == 0: time.sleep(2)
    return None

def look():
    cfg = config()
    if cfg['n'] <= 0: print('old maps: the shelves are switched off (n is 0 in src/topo_shelves.json): nothing asked'); return 0
    pat = os.environ.get('ATLAS_SHELF_URL') or cfg['url']
    if '{n}' not in pat: print('old maps: the shelves\' address in src/topo_shelves.json has no {n}: nothing asked'); return 0
    old = _load(B + 'shelved.json', {}); meta = _load(B + 'meta.json', {}); day = today()
    top = max([cfg['n']] + [int(r[0]) for r in old.values()])
    idx = {}; dead = []
    for k in range(1, top + 1):
        v = _index(pat.replace('{n}', str(k)) + 'index.json')
        if v is None: dead.append(k); print('old maps: shelf %d did not answer: what was known of it is kept' % k)
        else: idx[k] = v
    new = {}
    for pid, m in meta.items():
        v = m.get('v'); was = old.get(pid)
        if not v: continue
        on = next((k for k in sorted(idx) if idx[k].get(pid) == v), 0)
        if on: new[pid] = was if (was and int(was[0]) == on and was[1] == v) else [on, v, day]
        elif was and int(was[0]) in dead and was[1] == v: new[pid] = was
    lost = []
    if not dead:      # every shelf answered, so a picture that is not on file and not on a shelf is nowhere
        lost = [pid for pid in meta if pid not in new and not os.path.exists(B + pid + '.webp')]
        for pid in lost: del meta[pid]
        if lost: json.dump(meta, open(B + 'meta.json', 'w'))
    text = json.dumps(dict(sorted(new.items())), separators=(',', ':'))
    if text != (open(B + 'shelved.json').read() if os.path.exists(B + 'shelved.json') else ''):
        with open(B + 'shelved.json', 'w') as f: f.write(text)
    per = {}
    for r in new.values(): per[int(r[0])] = per.get(int(r[0]), 0) + 1
    fresh = sum(1 for pid, r in new.items() if not (was := old.get(pid)) or was != r)
    print('old maps: %d on the shelves (%s), %d of them first seen there today, %d not yet on a shelf%s' % (len(new), ', '.join('%d on %d' % (per[k], k) for k in sorted(per)) or 'none', fresh, sum(1 for pid, m in meta.items() if pid not in new), ('; forgot %d that are nowhere, to be cut again: %s' % (len(lost), ' '.join(lost[:8]))) if lost else ''))
    return 0

def listing():
    cfg = config(); sh = _load(B + 'shelved.json', {}); meta = _load(B + 'meta.json', {}); day = today(); c = {'shelf': 0, 'both': 0, 'atlas': 0, 'none': 0}
    for pid, m in meta.items():
        p = plan(pid, m.get('v'), os.path.exists(B + pid + '.webp'), sh, cfg, day)
        c['none' if p is None else 'atlas' if p[0] == 0 else 'both' if p[1] else 'shelf'] += 1
    print('old maps: %d served from a shelf only, %d from a shelf with the Atlas still keeping its copy, %d from the Atlas, %d nowhere; %d shelves, the Atlas keeps a copy %d day(s)' % (c['shelf'], c['both'], c['atlas'], c['none'], cfg['n'], cfg['days']))
    return 0

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    sys.exit(stamp() if cmd == 'stamp' else look() if cmd == 'look' else listing() if cmd == 'list' else (print(__doc__) or 2))
