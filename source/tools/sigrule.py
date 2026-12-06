#!/usr/bin/env python3
"""The signature an install of the Atlas may put on what it sends (the owner, December 5, 2026: "is there some sort of way to have
a this was sent from this installation of the app").

A reader who switches on "Sign what I send" in Settings gets a key pair made on that device. The private half never leaves it
(the browser keeps it and will not hand it out, not even to the app); the public half can be copied from Settings. What the
device sends through the form then ends with one bracketed mark:

    [signed by this phone k=<the key's short name> t=<minutes since 1970> s=<the signature>]

The signature is ECDSA on the curve P-256 with SHA-256, over the six answers of the form and the time (message()). A row whose
key is on the list in source/inbox/keys.txt, and whose words still match the signature, came from that device and was not
changed on the way. Anything else is what it always was: a stranger's tip. tools/inbox.py reads this; the page's half is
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

FIELDS = ('kind', 'place', 'where', 'text', 'source', 'access')
def norm(s):
    """An answer as it is signed: runs of spaces and line breaks made one space, the ends trimmed (the form and its sheet change those)."""
    return re.sub(r'[ \t\r\n ]+', ' ', str(s or '')).strip(' ')

def message(t, f):
    """The words that are signed: a first line, the time, then the six answers, one a line."""
    return '\n'.join(['atlas-sig-v1', str(int(t))] + [norm(f.get(k)) for k in FIELDS])

TAG = re.compile(r'\s*\[signed by this phone k=([0-9a-f]{8}) t=(\d{1,12}) s=([A-Za-z0-9_-]{86})\]\s*$')
def tag(k, t, sig):
    return '[signed by this phone k=%s t=%d s=%s]' % (k, int(t), sig)

def keys(path):
    """{short name: (public key, whose it is)} from source/inbox/keys.txt: a line is the short name, the key, then whose."""
    out = {}
    if not os.path.exists(path): return out
    for line in open(path, encoding='utf-8'):
        p = line.split(None, 2)
        if len(p) >= 2 and not line.startswith('#') and keyid(p[1]) == p[0]: out[p[0]] = (p[1], (p[2].strip() if len(p) > 2 else '') or 'a listed key')
    return out

def read(f, K):
    """What a row's mark says. f holds the six answers as they arrived (not cut short); K is keys().
    -> {tag, ok, who, k, t, sig, text (the words without the mark), why}"""
    text = str(f.get('text') or ''); m = TAG.search(text)
    if not m: return {'tag': False, 'ok': False, 'who': '', 'k': '', 't': 0, 'sig': '', 'text': text, 'why': 'not signed'}
    k, t, sig = m.group(1), int(m.group(2)), m.group(3); bare = text[:m.start()]
    out = {'tag': True, 'ok': False, 'who': '', 'k': k, 't': t, 'sig': sig, 'text': bare, 'why': ''}
    if k not in K:
        out['why'] = 'signed by a key that is not on the list (source/inbox/keys.txt): a stranger\'s tip like any other'; return out
    if not verify(K[k][0], sig, message(t, dict(f, text=bare))):
        out['why'] = 'it carries the mark of a listed key but its words do not match the signature: changed after it was signed, or a forgery'; return out
    out['ok'] = True; out['who'] = K[k][1]; return out

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'id':
        k = keyid(sys.argv[2]); ok = verify(sys.argv[2], 'A' * 86, '') is False and len(_raw(sys.argv[2])) == 65
        print(k if ok else 'That is not a public key from the Atlas (65 bytes, base64url).'); sys.exit(0 if ok else 1)
    if len(sys.argv) == 4 and sys.argv[1] == 'check':      # check <keys file> <the six answers as JSON>: what read() says, as JSON (tools/sign_test.js)
        import json; print(json.dumps(read(json.loads(sys.argv[3]), keys(sys.argv[2])))); sys.exit(0)
    print(__doc__)
