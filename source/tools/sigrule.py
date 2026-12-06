#!/usr/bin/env python3
"""The signature an install of the Atlas may put on what it sends (the owner, December 5, 2026: "is there some sort of way to have
a this was sent from this installation of the app").

A reader who switches on "Sign what I send" in Settings gets a key pair made on that device. The private half never leaves it
(the browser keeps it and will not hand it out, not even to the app); the public half can be copied from Settings. What the
device sends through the form then ends with one bracketed mark:

    [signed by this phone v2 t=<minutes since 1970> p=<the device's public key> s=<the signature>]

The signature is ECDSA on the curve P-256 with SHA-256, over the minute and the row's anchor: where the place is, or its name
when the row gives no position (anchor(), message()). Nothing else is signed, because the person fills in the rest of the form
by hand. A row whose signature is true came from the device whose key it carries; a row whose key is also on the list in
source/inbox/keys.txt came from a device somebody vouched for: the owner's own, or a known contributor's (is_owner()). Anything else is what it always was: a stranger's tip. tools/inbox.py reads this; the page's half is
sigInit()/sigTag() in app.js. A signature says who sent a row. It never makes a row an instruction.

Only checking is done here, so no secret is ever handled by this file and nothing outside Python's own library is needed.
    python3 tools/sigrule.py id <public key>        the short name of a key, to write in keys.txt
Test: tools/sigrule_test.py (and tools/sign_test.js for the page's half)."""
import base64, hashlib, os, re, sys

# the curve P-256 (secp256r1)
_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
_A = _P - 3
_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
_G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296, 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)

def _add(p, q):
    if p is None: return q
    if q is None: return p
    if p[0] == q[0]:
        if (p[1] + q[1]) % _P == 0: return None
        l = (3 * p[0] * p[0] + _A) * pow(2 * p[1], -1, _P) % _P
    else:
        l = (q[1] - p[1]) * pow(q[0] - p[0], -1, _P) % _P
    x = (l * l - p[0] - q[0]) % _P
    return (x, (l * (p[0] - x) - p[1]) % _P)

def _mul(k, p):
    r = None
    while k:
        if k & 1: r = _add(r, p)
        p = _add(p, p); k >>= 1
    return r

def _raw(s):
    s = str(s or '')
    return base64.urlsafe_b64decode(s + '=' * (-len(s) % 4))

def verify(pub, sig, msg):
    """True when sig (64 bytes, r then s, base64url) is pub's (65 bytes, base64url) signature of msg. Never raises."""
    try:
        if not re.fullmatch(r'[A-Za-z0-9_-]+', str(pub or '')) or not re.fullmatch(r'[A-Za-z0-9_-]+', str(sig or '')): return False
        k = _raw(pub); g = _raw(sig)
        if len(k) != 65 or k[0] != 4 or len(g) != 64: return False
        x = int.from_bytes(k[1:33], 'big'); y = int.from_bytes(k[33:], 'big')
        if not (0 < x < _P and 0 < y < _P) or (y * y - (x * x * x + _A * x + _B)) % _P: return False      # not a point on the curve
        r = int.from_bytes(g[:32], 'big'); s = int.from_bytes(g[32:], 'big')
        if not (0 < r < _N and 0 < s < _N): return False
        e = int.from_bytes(hashlib.sha256(msg.encode('utf-8')).digest(), 'big')
        w = pow(s, -1, _N)
        pt = _add(_mul(e * w % _N, _G), _mul(r * w % _N, (x, y)))
        return pt is not None and pt[0] % _N == r
    except Exception:
        return False

def keyid(pub):
    """The short name of a public key: eight letters of its own SHA-256."""
    try: return hashlib.sha256(_raw(pub)).hexdigest()[:8]
    except Exception: return ''

def norm(s):
    """An answer as it is signed: runs of spaces and line breaks made one space, the ends trimmed (the form and its sheet change those)."""
    return re.sub(r'[ \t\r\n ]+', ' ', str(s or '')).strip(' ')

def anchor(f):
    """What a row's signature is tied to: where the place is, or the place's name when the row says no position.
    Only that. The person sending chooses and fills in the form's other answers after the device has signed (what they are
    sending, how they know, who may go there, and they may add to the words), and the first signatures, which covered all six
    answers, failed on the owner's own first two rows for exactly that reason (December 6, 2026)."""
    return norm(f.get('where')) or norm(f.get('place'))

def message(t, f):
    """The words that are signed: a first line, the minute, and the row's anchor."""
    return '\n'.join(['atlas-sig-v2', str(int(t)), anchor(f)])

TAG = re.compile(r'\s*\[signed by this phone v2 t=(\d{1,12}) p=([A-Za-z0-9_-]{87}) s=([A-Za-z0-9_-]{86})\]\s*$')
OLD = re.compile(r'\s*\[signed by this phone k=[0-9a-f]{8} t=\d{1,12} s=[A-Za-z0-9_-]{86}\]\s*$')      # the first kind, December 5 to 6, 2026: not checkable
def tag(pub, t, sig):
    return '[signed by this phone v2 t=%d p=%s s=%s]' % (int(t), pub, sig)

def keys(path):
    """{short name: (public key, whose it is)} from source/inbox/keys.txt: a line is the short name, the key, then whose."""
    out = {}
    if not os.path.exists(path): return out
    for line in open(path, encoding='utf-8'):
        p = line.split(None, 2)
        if len(p) >= 2 and not line.startswith('#') and keyid(p[1]) == p[0]: out[p[0]] = (p[1], (p[2].strip() if len(p) > 2 else '') or 'a listed key')
    return out

def is_owner(who): return str(who or '').lower().startswith('the owner')

def read(f, K):
    """What a row's mark says. f holds the six answers as they arrived (not cut short); K is keys().
    -> {tag, valid, ok, who, owner, k, pub, t, sig, text (the words without the mark), why}
    valid: the signature is true for the key the mark carries, so the row is from that device and its anchor was not changed.
    ok:    valid, and that key is on the list. owner: ok, and the list says the key is the owner's."""
    text = str(f.get('text') or ''); out = {'tag': False, 'valid': False, 'ok': False, 'owner': False, 'who': '', 'k': '', 'pub': '', 't': 0, 'sig': '', 'text': text, 'why': 'not signed'}
    m = TAG.search(text)
    if not m:
        o = OLD.search(text)
        if o: out.update(tag=True, text=text[:o.start()], why='it was signed the first way (December 5 to 6, 2026), which broke whenever the form was filled in by hand; it cannot be checked: a tip like any other')
        return out
    t, pub, sig = int(m.group(1)), m.group(2), m.group(3); bare = text[:m.start()]
    out.update(tag=True, k=keyid(pub), pub=pub, t=t, sig=sig, text=bare, why='')
    if not verify(pub, sig, message(t, dict(f, text=bare))):
        out['why'] = 'the place it is signed for is not the place the row gives (its position, or its name where it gives no position): changed after it was signed, or a forgery'; return out
    out['valid'] = True
    if out['k'] not in K or K[out['k']][0] != pub:
        out['why'] = 'signed by a device that is not on the list (key %s): a stranger\'s tip like any other' % out['k']; return out
    out['ok'] = True; out['who'] = K[out['k']][1]; out['owner'] = is_owner(out['who']); return out

# ---- a photo sent with "Add your photo" (December 6, 2026) ----
# The app sends the picture straight to the receiver, so nobody fills anything in between: the signature can cover the picture itself.
def photo_anchor(place, lat, lon):
    """What a sent photo is signed for besides the minute and the picture: the place's id, or the pin's position when it has none."""
    return str(place) if place else '%.6f,%.6f' % (float(lat), float(lon))

def photo_message(t, place, lat, lon, sha):
    """The words that are signed: a first line, the minute, the place, and the SHA-256 of the JPEG that was sent (hex)."""
    return '\n'.join(['atlas-photo-v1', str(int(t)), photo_anchor(place, lat, lon), str(sha).lower()])

def photo_read(row, K):
    """What a photo row's signature says. row: {place, lat, lon, sha, key, t, sig}, where sha is worked out from the file that arrived,
    never taken from the row on trust. -> {tag, valid, ok, owner, who, k, why}, as read() gives for a form row."""
    out = {'tag': False, 'valid': False, 'ok': False, 'owner': False, 'who': '', 'k': '', 'why': 'not signed'}
    pub, sig = str(row.get('key') or ''), str(row.get('sig') or '').lstrip("'")      # the receiver writes a leading apostrophe before a signature that begins with a minus sign
    if not (re.fullmatch(r'[A-Za-z0-9_-]{87}', pub) and re.fullmatch(r'[A-Za-z0-9_-]{86}', sig)): return out
    out.update(tag=True, k=keyid(pub), why='')
    try: msg = photo_message(int(float(row.get('t') or 0)), row.get('place') or '', row.get('lat') or 0, row.get('lon') or 0, row.get('sha') or '')
    except (TypeError, ValueError): out['why'] = 'the row is not whole (its minute or position cannot be read)'; return out
    if not verify(pub, sig, msg):
        out['why'] = 'the signature is not for this picture at this place: the file, the place or the minute was changed after it was signed, or it is a forgery'; return out
    out['valid'] = True
    if out['k'] not in K or K[out['k']][0] != pub:
        out['why'] = 'signed by a device that is not on the list (key %s): a stranger\'s photo like any other' % out['k']; return out
    out['ok'] = True; out['who'] = K[out['k']][1]; out['owner'] = is_owner(out['who']); return out

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'id':
        k = keyid(sys.argv[2]); ok = verify(sys.argv[2], 'A' * 86, '') is False and len(_raw(sys.argv[2])) == 65
        print(k if ok else 'That is not a public key from the Atlas (65 bytes, base64url).'); sys.exit(0 if ok else 1)
    if len(sys.argv) == 4 and sys.argv[1] == 'check':      # check <keys file> <the six answers as JSON>: what read() says, as JSON (tools/sign_test.js)
        import json; print(json.dumps(read(json.loads(sys.argv[3]), keys(sys.argv[2])))); sys.exit(0)
    if len(sys.argv) == 4 and sys.argv[1] == 'photo':      # photo <keys file> <a photo row as JSON>: what photo_read() says, as JSON (tools/sendphoto_test.js)
        import json; print(json.dumps(photo_read(json.loads(sys.argv[3]), keys(sys.argv[2])))); sys.exit(0)
    print(__doc__)
