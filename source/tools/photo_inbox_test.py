#!/usr/bin/env python3
"""Test of tools/photo_inbox.py: the maintainer's side of "Add your photo".
   python3 tools/photo_inbox_test.py
A stand-in receiver on this machine answers as the Google script does (a redirect to the answer), with made-up rows and pictures,
a made-up repository and a made-up key list: nothing of anybody's is read, and Google is not asked."""
import base64, hashlib, http.server, io, json, os, subprocess, sys, tempfile, threading
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
import photo_find as pf, sigrule as S
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)[:600]))
    if not cond: fails.append(name)

d = tempfile.mkdtemp(); repo = os.path.join(d, 'repo'); os.makedirs(os.path.join(repo, 'source', 'inbox')); tools = os.path.join(d, 'tools'); os.makedirs(tools); inn = os.path.join(d, 'in')
sites = os.path.join(d, 'sites.json'); json.dump([{'id': 'old-kiln-example', 'name': 'Old kiln'}, {'id': 'stone-arch-example', 'name': 'Stone arch'}, {'id': 'mill-race-example', 'name': 'Mill race'}], open(sites, 'w'))
def jpeg(col, w=1600, h=1200):
    b = io.BytesIO(); Image.new('RGB', (w, h), col).save(b, 'JPEG', quality=85); return b.getvalue()
PICS = {'f-walker': jpeg((120, 90, 60)), 'f-owner': jpeg((60, 120, 90)), 'f-pin': jpeg((90, 60, 120), 1200, 1600), 'f-fake': jpeg((10, 10, 10)), 'f-name': jpeg((200, 30, 30))}
sha = lambda b: hashlib.sha256(b).hexdigest()
T = 29712345; WHEN = '2026-06-29T12:05:00Z'      # the minute 29712345 is that day
# two devices: the owner's phone (on the list) and a stranger's (not on it); Node signs, as a browser would
js = r"""
const c=require('crypto'); const out=[]; for(const msgs of JSON.parse(process.argv[1])){ const {publicKey,privateKey}=c.generateKeyPairSync('ec',{namedCurve:'P-256'});
const j=publicKey.export({format:'jwk'}); const raw=Buffer.concat([Buffer.from([4]),Buffer.from(j.x,'base64url'),Buffer.from(j.y,'base64url')]);
out.push({pub:raw.toString('base64url'),sigs:msgs.map(m=>c.sign('sha256',Buffer.from(m,'utf8'),{key:privateKey,dsaEncoding:'ieee-p1363'}).toString('base64url'))}); } console.log(JSON.stringify(out));"""
own, stranger = json.loads(subprocess.run(['node', '-e', js, json.dumps([[S.photo_message(T, 'stone-arch-example', 42.1, -73.9, sha(PICS['f-owner']))], [S.photo_message(T, '', 42.65, -73.76, sha(PICS['f-pin']))]])], capture_output=True, text=True).stdout)
open(os.path.join(repo, 'source', 'inbox', 'keys.txt'), 'w').write("%s %s the owner's phone\n" % (S.keyid(own['pub']), own['pub']))
COLS = ['When (UTC)', 'Place id', 'Name', 'Lat', 'Lon', 'Credit', 'Terms', 'App', 'Bytes', 'SHA-256', 'Drive file', 'Key', 'T', 'Sig']
def row(n, when, place, name, lat, lon, credit, f, key='', t='', sig='', shaof=None):
    return {'n': n, 'v': [when, place, name, lat, lon, credit, 'p1', 'android 2612062205', len(PICS[f]), sha(PICS[shaof or f]), f, key, t, sig]}
ROWS = [row(2, '2026-06-29T10:00:00Z', 'old-kiln-example', 'Old kiln', 42.0, -73.8, 'Example Walker', 'f-walker'),
        row(3, WHEN, 'stone-arch-example', 'Stone arch', 42.1, -73.9, 'mrrooterBOTG', 'f-owner', own['pub'], T, "'" + own['sigs'][0]),
        row(4, WHEN, '', "'1850", 42.65, -73.76, '', 'f-pin', stranger['pub'], T, stranger['sigs'][0]),
        row(6, '2026-06-29T14:00:00Z', 'mill-race-example', 'Mill race', 42.2, -73.7, 'mrrooterBOTG', 'f-name')]                  # the owner's name typed by somebody whose phone is not his
KEY = 'k' * 64; BIN = []; ANS = {}; ASKED = []
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        o = json.loads(self.rfile.read(int(self.headers.get('Content-Length') or 0)) or b'{}'); ASKED.append(o.get('do'))
        if o.get('key') != KEY: a = {'ok': False, 'why': 'key', 'say': 'That needs the review key.'}
        elif o.get('do') == 'list': a = {'ok': True, 'cols': COLS, 'rows': ROWS}
        elif o.get('do') == 'fetch': a = {'ok': True, 'name': 'x.jpg', 'b64': base64.b64encode(PICS[o['file']]).decode()} if o.get('file') in PICS and o['file'] not in BIN else {'ok': False, 'why': 'file', 'say': 'There is no such picture in the photo folder.'}
        elif o.get('do') == 'drop': BIN.append(o.get('file')); a = {'ok': True}
        else: a = {'ok': False, 'why': 'words'}
        k = str(len(ANS)); ANS[k] = a; self.send_response(302); self.send_header('Location', '/echo?' + k); self.end_headers()      # as Google does: the answer is somewhere else
    def do_GET(self):
        b = json.dumps(ANS.get(self.path.split('?')[-1], {'ok': False})).encode(); self.send_response(200); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
ENV = dict(os.environ, PHOTO_TO='http://127.0.0.1:%d/exec' % srv.server_address[1], PHOTO_IN=inn, OWNPHOTO_SITES=sites, OWNPHOTO_TOOLS=tools)
ENV.pop('PHOTO_KEY', None); OUT = []
def run(*a, key=KEY):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'photo_inbox.py')] + list(a) + ['--clone', repo], capture_output=True, text=True, env=dict(ENV, **({'PHOTO_KEY': key} if key else {})))
    r.all = r.stdout + r.stderr; OUT.append(r.all); return r
ID = {f: sha(PICS[f])[:12] for f in PICS}

r = run('list', key='')
ok('without the review key it asks for it, and says where the key is kept', r.returncode != 0 and 'PHOTO_KEY' in r.all and 'review key' in r.all and not ASKED, r.all)
r = run('list', key='wrong')
ok('with a wrong key the receiver says no, and nothing is listed', r.returncode != 0 and 'review key' in r.all and 'Example Walker' not in r.all, r.all)
r = run('list'); lines = [l for l in r.stdout.split('\n') if l.startswith('  ') and not l.startswith('      ')]
ok('with the key it lists what was sent', r.returncode == 0 and '4 waiting' in r.stdout and len(lines) == 4, r.all)
ok('the owner\'s own first (signed by his phone), then the rest, oldest first', lines and lines[0].strip().startswith(ID['f-owner']) and "SIGNED by the owner's phone" in r.stdout and lines[1].strip().startswith(ID['f-walker']), r.stdout)
ok('a stranger\'s signature is said to be a stranger\'s, and an unsigned photo unsigned', 'not on the list' in r.stdout and 'not signed' in r.stdout, r.stdout)
ok('a photo for a pin of the sender\'s own is listed by its position, and its name is given as plain words', "a pin of the sender's own" in r.stdout and '"1850"' in r.stdout, r.stdout)

r = run('take', ID['f-walker'], '--nobody')
ok('a photo cannot be taken before it has been fetched and looked at', r.returncode != 0 and 'etch it first' in r.all, r.all)
r = run('fetch', ID['f-walker']); got = os.path.join(inn, ID['f-walker'] + '.jpg')
ok('fetching brings the picture, byte for byte, and says the file is the one its row means', r.returncode == 0 and os.path.exists(got) and open(got, 'rb').read() == PICS['f-walker'] and 'hash matches' in r.stdout and 'not signed' in r.stdout and 'LOOK' in r.stdout, r.all)
r = run('fetch', ID['f-walker'])
ok('fetching the same one twice is harmless', r.returncode == 0)
r = run('take', ID['f-walker'])
ok('it is not taken until somebody says they looked and nobody is in it', r.returncode != 0 and 'nobody' in r.all.lower(), r.all)
r = run('take', ID['f-walker'], '--nobody'); out = os.path.join(repo, 'source', 'photos', 'own', 'old-kiln-example.jpg'); prow = pf.all_pics(tools).get('old-kiln-example')
ok('taken, it goes on its place: 1280 on its long side, credited to the name its sender gave, CC BY 4.0', r.returncode == 0 and os.path.exists(out) and max(Image.open(out).size) == 1280 and bool(prow) and prow[3] == 'Example Walker' and prow[4] == 'CC BY 4.0' and pf.row_problem(prow) == '', r.all)
L = json.load(open(os.path.join(repo, 'source', 'photos', 'own', 'sent.json'))) if os.path.exists(os.path.join(repo, 'source', 'photos', 'own', 'sent.json')) else {}
ok('with the record of what they agreed to: the name, the terms, the hash of the file they sent, when, and its row', L.get('old-kiln-example', {}).get('by') == 'Example Walker' and L['old-kiln-example'].get('terms') == 'p1' and L['old-kiln-example'].get('sha') == sha(PICS['f-walker']) and L['old-kiln-example'].get('row') == 2, L)
done = open(os.path.join(repo, 'source', 'inbox', 'photos_done.txt')).read()
ok('and it is written down as dealt with, by its id and its place, with nothing about the sender', ID['f-walker'] + ' taken ' in done and 'old-kiln-example' in done and 'Walker' not in done, done)
r = run('take', ID['f-walker'], '--nobody')
ok('it cannot be taken twice', r.returncode != 0 and 'lready dealt with' in r.all, r.all)
r = run('list')
ok('and is no longer listed as waiting', '3 waiting' in r.stdout and ID['f-walker'] not in r.stdout, r.stdout)

r = run('fetch', ID['f-owner'])
ok('the owner\'s photo is known for his by the signature over the picture itself', r.returncode == 0 and "SIGNED by the owner's phone" in r.stdout, r.all)
r = run('take', ID['f-owner'], '--nobody'); prow = pf.all_pics(tools).get('stone-arch-example')
ok('and goes on under his own credit', r.returncode == 0 and bool(prow) and prow[3] == 'mrrooterBOTG', r.all)
r = run('fetch', ID['f-name']); r2 = run('take', ID['f-name'], '--nobody')
ok('the owner\'s name typed on a photo his phone did not sign is not taken as his', r2.returncode != 0 and 'owner' in r2.all.lower() and 'mill-race-example' not in pf.all_pics(tools), r2.all)

r = run('fetch', ID['f-pin'])
ok('a pin\'s photo says it needs a place', r.returncode == 0 and '--place' in r.stdout and 'not on the list' in r.stdout, r.all)
r = run('take', ID['f-pin'], '--nobody')
ok('and is not taken without one', r.returncode != 0 and '--place' in r.all, r.all)
r = run('take', ID['f-pin'], '--nobody', '--place', 'mill-race-example'); prow = pf.all_pics(tools).get('mill-race-example')
ok('with the place given it goes on, credited as the terms say a photo with no name is', r.returncode == 0 and bool(prow) and prow[3] == 'a contributor to the Lost & Hidden Atlas' and pf.row_problem(prow) == '', r.all)

r = run('skip', ID['f-name'], 'no')
ok('skipping needs a reason in a few words', r.returncode != 0, r.all)
r = run('skip', ID['f-name'], 'the credit is the owner\'s name and the photo is not signed by his phone')
ok('with one it is written down as not used', r.returncode == 0 and ID['f-name'] + ' skipped ' in open(os.path.join(repo, 'source', 'inbox', 'photos_done.txt')).read(), r.all)
r = run('drop', ID['f-name'])
ok('a photo that has been dealt with is put in the bin of the owner\'s Drive', r.returncode == 0 and 'f-name' in BIN, r.all)
n = len(BIN); ROWS.append(row(7, '2026-06-29T15:00:00Z', 'mill-race-example', 'Mill race', 42.2, -73.7, 'Late Comer', 'f-fake')); run('list'); r = run('drop', ID['f-fake'])
ok('one nobody has dealt with is not', r.returncode != 0 and len(BIN) == n, r.all)
# ---- kept for later (December 7, 2026: the owner sent five photographs of one house, and a place shows one). A photo that is good
#      and has no room yet is neither taken nor thrown out: it is held, its file stays in the folder, and the sender's phone can say so.
r = run('hold', ID['f-fake'], 'no')
ok('holding needs a reason in a few words', r.returncode != 0, r.all)
r = run('hold', ID['f-fake'], 'a close view of the same building; a place shows one photograph')
ok('a photo can be kept for later, written down as held', r.returncode == 0 and ID['f-fake'] + ' held ' in open(os.path.join(repo, 'source', 'inbox', 'photos_done.txt')).read(), r.all)
r = run('list')
ok('a held photo is not listed as waiting, and the list says how many are held', ID['f-fake'] not in '\n'.join(l for l in r.stdout.split('\n') if l.startswith('  ')) and '1 kept for later' in r.stdout, r.stdout)
r = run('list', '--held')
ok('list --held shows them, with why', r.returncode == 0 and ID['f-fake'] in r.stdout and 'close view' in r.stdout, r.stdout)
n = len(BIN); r = run('drop', ID['f-fake'])
ok('a held photo is not put in the bin: its file is what is being kept', r.returncode != 0 and len(BIN) == n, r.all)
import photo_inbox as PI
O = PI.outcomes(repo)
ok('what came of each photo, for the place data: the place it was taken for, 0 not used, 1 kept for later', O.get(ID['f-walker']) == 'old-kiln-example' and O.get(ID['f-name']) == 0 and O.get(ID['f-fake']) == 1 and ID['f-fake'][:12] in O and all(len(k) == 12 for k in O), O)
r = run('fetch', ID['f-fake']); r2 = run('take', ID['f-fake'], '--nobody', '--replace')
ok('a held photo can be taken later, and then counts as taken', r.returncode == 0 and r2.returncode == 0 and PI.outcomes(repo).get(ID['f-fake']) == 'mill-race-example', r2.all + str(PI.outcomes(repo)))
ok('with nothing dealt with there is nothing to say', PI.outcomes(os.path.join(d, 'no-such-repo')) == {})
# ---- a place's gallery, and an odd find sent for the landmark it stands beside (December 7, 2026). The app sends an odd find's photo
#      with the landmark's id, the words "Odd find: <its name>" and the pin's own position; taking it with --more puts it in the gallery.
PICS['f-odd'] = jpeg((40, 160, 90)); ROWS.append(row(9, '2026-06-30T09:00:00Z', 'old-kiln-example', 'Odd find: Iron door of the firebox', 42.00011, -73.80004, 'Example Walker', 'f-odd')); ID['f-odd'] = sha(PICS['f-odd'])[:12]
r = run('list')
ok('a photo sent as an odd find for a place is listed as one', ID['f-odd'] in r.stdout and 'odd find' in r.stdout.lower() and '--more' in r.stdout, r.stdout)
r = run('fetch', ID['f-odd']); r2 = run('take', ID['f-odd'], '--nobody')
ok('a place that has its photograph is not given another by accident: the tool names --replace and --more', r.returncode == 0 and r2.returncode != 0 and '--more' in r2.all and '--replace' in r2.all, r2.all)
r = run('take', ID['f-odd'], '--nobody', '--more', '--caption', 'Iron door of the firebox', '--odd', '--at', 'row')
M = pf.all_more(tools).get('old-kiln-example', []); L = json.load(open(os.path.join(repo, 'source', 'photos', 'own', 'sent.json')))
ok('taken with --more it joins the place\'s gallery, with its words, the odd-find mark and the position it was sent with', r.returncode == 0 and len(M) == 1 and M[0][3] == 'Example Walker' and M[0][8] == 'Iron door of the firebox' and M[0][9] == 1 and abs(M[0][10] - 42.00011) < 1e-9 and abs(M[0][11] + 73.80004) < 1e-9, r.all + str(M))
ok('the record of what its sender agreed to is kept under the photograph\'s own name', L.get('old-kiln-example--' + ID['f-odd'], {}).get('by') == 'Example Walker' and L.get('old-kiln-example', {}).get('by') == 'Example Walker', sorted(L))
ok('and the sender\'s phone will be told it is on the Atlas, at that place', PI.outcomes(repo).get(ID['f-odd']) == 'old-kiln-example', PI.outcomes(repo))
# ---- a photo marked as a sign or plaque: for reading, not (necessarily) for showing
PICS['f-sign'] = jpeg((90, 90, 30)); ROWS.append(row(10, '2026-06-30T10:00:00Z', 'old-kiln-example', 'Sign: The old kiln', 42.0, -73.8, 'Example Walker', 'f-sign')); ID['f-sign'] = sha(PICS['f-sign'])[:12]
r = run('list')
ok('a photo sent as a sign or plaque is listed as one, to be read for what it says', ID['f-sign'] in r.stdout and 'sign or plaque' in r.stdout.lower() and 'read' in r.stdout.lower(), r.stdout)
# a row that names one picture while the folder holds another under its file: the hash in the row is of a picture nobody sent
PICS['f-swap'] = jpeg((1, 2, 3)); ghost = sha(b'a picture that was never sent'); ROWS.append({'n': 8, 'v': ['2026-06-29T16:00:00Z', 'old-kiln-example', 'Old kiln', 42.0, -73.8, 'Swapper', 'p1', 'web 1', 5000, ghost, 'f-swap', '', '', '']})
bad = ghost[:12]; run('list'); r = run('fetch', bad)
ok('a file that is not the one its row means is refused, and nothing is saved', bool(bad) and r.returncode != 0 and 'NOT the one' in r.all and not os.path.exists(os.path.join(inn, bad + '.jpg')), r.all)
r = subprocess.run([sys.executable, os.path.join(HERE, 'ownphoto.py'), 'check', '--clone', repo], capture_output=True, text=True, env=ENV)
ok('the folder of photographs passes its own check after all that', r.returncode == 0, r.stdout + r.stderr)
leak = [p for root, _, fs in os.walk(d) for p in (os.path.join(root, f) for f in fs) if KEY.encode() in open(p, 'rb').read()]
ok('the review key is in nothing that was printed or written', not leak and not any(KEY in o for o in OUT), leak)
srv.shutdown()
print('%d FAILED' % len(fails) if fails else 'photo inbox test passed'); sys.exit(1 if fails else 0)
