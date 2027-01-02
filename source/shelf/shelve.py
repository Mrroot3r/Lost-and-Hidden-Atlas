#!/usr/bin/env python3
"""A shelf of old-map pictures for the Lost & Hidden Atlas (https://github.com/Mrroot3r/Lost-and-Hidden-Atlas).

The Atlas cuts one small old survey map per place. They are most of its size, and GitHub allows a published site 1 GB, so the
pictures live on a few shelves like this one, each a repository with a site of its own. This script is the whole of a shelf's
work. Given a checkout of the Atlas's repository it takes, from the Atlas's topo/ folder, the pictures that belong on this shelf
and are new or changed, and writes index.json: which pictures the shelf holds and a stamp of each one's content. The Atlas's
build reads index.json from the shelf's published site, and once a picture has been there a day it stops keeping its own copy.

    python3 shelve.py <checkout of the Atlas> [<this shelf's folder>]

Which shelf a picture belongs on is a sum over the place's id (FNV-1a, the Atlas's own, bits 8 and up), so the shelves need no
list and never disagree. This shelf's number is the end of its repository's name (...-maps-3), or SHELF in the environment.
How many shelves there are is "n" in the Atlas's source/src/topo_shelves.json (4 when the file is not there). A shelf never
throws a picture away: if the number of shelves grows, each keeps what it has and the Atlas finds every picture by the indexes.
The canonical copy of this file is source/shelf/shelve.py in the Atlas's repository; its test is source/tools/shelf_test.py."""
import hashlib, json, os, re, shutil, sys

def fnv(text):
    h = 0x811c9dc5
    for c in text.encode('utf-8'):
        h ^= c
        h = (h * 0x01000193) & 0xffffffff
    return h

def shelf_of(place_id, n):
    return ((fnv(place_id) >> 8) % n) + 1

def stamp(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:6]

def is_webp(path):
    with open(path, 'rb') as f:
        head = f.read(12)
    return len(head) == 12 and head[:4] == b'RIFF' and head[8:12] == b'WEBP'

NAME = re.compile(r'^[a-z0-9][a-z0-9._-]*\.webp$')
BIG = 2 * 1024 * 1024      # a crop is about 30 KB; anything near this size is not one

def main(argv, env):
    if len(argv) < 2:
        print(__doc__); return 2
    atlas = argv[1]; here = argv[2] if len(argv) > 2 else os.path.dirname(os.path.abspath(__file__))
    m = re.search(r'-maps-(\d+)$', env.get('GITHUB_REPOSITORY', '') or os.path.basename(os.path.abspath(here)))
    me = int(env.get('SHELF') or (m.group(1) if m else 0))
    n = 4
    cfg = os.path.join(atlas, 'source', 'src', 'topo_shelves.json')
    if os.path.exists(cfg):
        try: n = int(json.load(open(cfg)).get('n') or 0)
        except Exception as e: print('could not read', cfg, e); return 1
    if n < 1:
        print('the Atlas says there are no shelves (n is 0): nothing taken'); return 0
    if not 1 <= me <= 64:
        print('this shelf does not know its number: name the repository ...-maps-<number> or set SHELF'); return 1
    src = os.path.join(atlas, 'topo'); dst = os.path.join(here, 'topo'); os.makedirs(dst, exist_ok=True)
    have = {}
    for f in sorted(os.listdir(dst)):
        if NAME.match(f): have[f[:-5]] = stamp(os.path.join(dst, f))
    took = []; refused = []
    for f in sorted(os.listdir(src)) if os.path.isdir(src) else []:
        if not f.endswith('.webp'): continue
        p = os.path.join(src, f); pid = f[:-5]
        if me <= n and shelf_of(pid, n) != me: continue
        if me > n: continue      # a shelf beyond the number in use takes nothing new
        if not NAME.match(f) or os.path.islink(p) or not os.path.isfile(p) or os.path.getsize(p) > BIG or not is_webp(p):
            refused.append(f); continue
        v = stamp(p)
        if have.get(pid) == v: continue
        shutil.copyfile(p, os.path.join(dst, f)); have[pid] = v; took.append(pid)
    index = {'shelf': me, 'of': n, 'count': len(have), 'v': dict(sorted(have.items()))}
    text = json.dumps(index, separators=(',', ':')) + '\n'; ip = os.path.join(here, 'index.json')
    old = open(ip, encoding='utf-8').read() if os.path.exists(ip) else ''
    if text != old:
        with open(ip, 'w', encoding='utf-8') as f: f.write(text)
    for f in refused[:20]: print('refused (not a small WebP picture with a plain name):', f)
    print('shelf %d of %d: took %d, holds %d' % (me, n, len(took), len(have)))
    out = env.get('GITHUB_OUTPUT')
    if out:
        with open(out, 'a') as f: f.write('changed=%s\ntook=%d\nholds=%d\n' % ('yes' if (took or text != old) else 'no', len(took), len(have)))
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv, os.environ))
