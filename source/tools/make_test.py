#!/usr/bin/env python3
"""The site build fits in memory, and its two single-file copies are whole.  python3 tools/make_test.py     (in the workspace; about a minute)

tools/make.py used to hold each single-file copy as one string, and two more on the way: about 6.2 GB. On December 5, 2026 the
sessions' memory limit killed it with nothing changed but a few more places, and no session could build. It now writes them piece by
piece. This runs make.py with the memory it may use held to LIMIT_GB and then reads the two files it wrote:
   - the build ends well under that limit;
   - dist/Lost-and-Hidden-Atlas.html starts as a page and ends as one, with the data blocks in their order;
   - dist/atlas-artifact.html holds the same data and app, byte for byte, behind a different head.
Run it after changing how make.py writes dist/. It builds under the stamp the workspace already has, so nothing else changes."""
import sys, os, json, subprocess, hashlib, resource
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAKE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(W, 'tools', 'make.py')      # another make.py can be named, to see this test fail on it
LIMIT_GB = 3
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (got,)))
    if not cond: bad += 1
env = dict(os.environ)
try:
    v = json.load(open(os.path.join(W, 'dist', 'web', 'version.json')))
    env['ATLAS_V'] = str(v.get('stamp') or v.get('w') or v['v']); env['ATLAS_BUILT'] = str(v['built'])      # stamp: the build's stamp since the places left the page (v and w are kept at '0' for older Android apps)      # the stamp the workspace has, so the built site does not change under other tests
except Exception: pass
def cap(): resource.setrlimit(resource.RLIMIT_AS, (LIMIT_GB << 30, LIMIT_GB << 30))
r = subprocess.run([sys.executable, MAKE], cwd=W, env=env, preexec_fn=cap, capture_output=True, text=True)
ok('make.py builds with its memory held to %d GB (it once needed 6.2)' % LIMIT_GB, r.returncode == 0, (r.stderr or r.stdout).strip().split('\n')[-1][:160])
# where "Add your photo" sends (tools/sendto.py): the built page carries the address the file holds, and only a real one
sys.path.insert(0, os.path.join(W, 'tools')); import sendto, re
def stops(v):
    try: sendto.photo_to(v); return False
    except SystemExit: return True
ok('the receiver\'s address is taken only when it is a Google Apps Script web app\'s', sendto.photo_to('') == '' and sendto.photo_to('https://script.google.com/macros/s/AKfycbx_0123456789abcdefghij/exec').endswith('/exec')
   and stops('http://script.google.com/macros/s/AKfycbx_0123456789abcdefghij/exec') and stops('https://example.com/macros/s/AKfycbx_0123456789abcdefghij/exec') and stops('https://script.google.com/macros/s/AKfycbx_0123456789abcdefghij/exec?x=1') and stops('soon'))
if r.returncode == 0:
    import sitesjs
    page = sitesjs.text(os.path.join(W, 'dist', 'web'))      # the hosted copy's data: in data/sites.js, beside the page, since January 2, 2027
    got = re.search(r'"pto":\s*"([^"]*)"', page)
    ok('the built page carries the address the file holds, or none', (got.group(1) if got else '') == sendto.photo_to(), got.group(0)[:120] if got else 'no pto')
    # what came of the photographs people sent (source/inbox/photos_done.txt in the repository the workspace was set up from): the app
    # tells a sender whether a photo is on the Atlas, kept for later or not used, by the first twelve letters of its hash
    import photo_inbox as _pi
    _repo = open(os.path.join(W, '.repo')).read().strip() if os.path.exists(os.path.join(W, '.repo')) else ''
    _want = _pi.outcomes(_repo) if _repo else {}; _m = re.search(r'"phd":\s*(\{[^{}]*\})', page); _have = json.loads(_m.group(1)) if _m else {}
    ok('the built page says what came of each sent photograph, as the repository\'s record has it (%d of them)' % len(_want), _have == _want, (_have, _want))
    # a place's further photographs (its gallery): the photo list the app fetches carries them beside each place's first picture
    import photo_find as _pf
    _pj = json.load(open(os.path.join(W, 'dist', 'web', 'data', 'photos.json'), encoding='utf-8')); _ids = {x['id'] for x in json.load(open(os.path.join(W, 'build', 'sites.json'), encoding='utf-8'))}
    import oldview as _ov
    _wx = _pf.merge_more(_pf.all_more(os.path.join(W, 'tools')), _ids, _ov.all_old(os.path.join(W, 'tools')))      # and a town's old view, first among them
    ok('the photo list carries each place\'s further photographs (%d places with a gallery)' % len(_wx), 'x' in _pj and json.loads(json.dumps(_pj['x'])) == json.loads(json.dumps(_wx)), (list(_pj.get('x', {}))[:3], list(_wx)[:3]))
if r.returncode == 0:
    full, art = os.path.join(W, 'dist', 'Lost-and-Hidden-Atlas.html'), os.path.join(W, 'dist', 'atlas-artifact.html')
    MARK = b'<script type="application/json" id="d-sites">'; END = b'</body>\n</html>\n'
    def scan(path):
        """(where the data begins, md5 of everything from there, the first 300 bytes, the last 40, the order of the blocks)"""
        h = hashlib.md5(); at = -1; pos = 0; head = b''; tail = b''; order = []; keep = b''
        with open(path, 'rb') as f:
            while True:
                b = f.read(1 << 22)
                if not b: break
                if not head: head = b[:300]
                blk = keep + b
                for name in (b'd-sites', b'd-base', b'd-lines', b'd-topo', b'd-leads'):
                    if name not in order and (b'<script type="application/json" id="' + name + b'">') in blk: order.append(name)
                if at < 0:
                    i = blk.find(MARK)
                    if i >= 0: at = pos - len(keep) + i; h.update(blk[i:])
                else: h.update(b)
                keep = b[-64:]; pos += len(b); tail = (tail + b)[-40:]
        return at, h, head, tail, [x.decode() for x in order], pos
    fa, fh, fhead, ftail, forder, fsize = scan(full)
    aa, ah, ahead, atail, aorder, asize = scan(art)
    ok('the whole-file copy starts as a page', fhead.startswith(b'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">'), fhead[:60])
    ok('and ends as one', ftail.endswith(b'\n</script>\n' + END), ftail)
    ok('its data blocks are all there, in their order', forder == ['d-sites', 'd-base', 'd-lines', 'd-topo', 'd-leads'], forder)
    ok('the artifact copy has no page wrapper of its own and ends with the app', ahead.startswith(b'<title>Lost &amp; Hidden Atlas</title>') and atail.endswith(b'\n</script>\n'), [ahead[:40], atail])
    # the same data and app in both: the whole-file copy's tail is the artifact's plus the closing tags
    fh2 = ah.copy(); fh2.update(END)
    ok('both copies hold the same data and app, byte for byte', fa > 0 and aa > 0 and fh.hexdigest() == fh2.hexdigest() and fsize - fa == asize - aa + len(END), [fsize - fa, asize - aa])
    ok('the copy with its own Leaflet is the larger by about Leaflet\'s size', 100000 < fa - aa < 400000, fa - aa)
print('make_test.py: %d checks passed, %d failed' % (n - bad, bad)); sys.exit(1 if bad else 0)
