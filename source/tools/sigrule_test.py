#!/usr/bin/env python3
"""Test of tools/sigrule.py: the signature an install of the Atlas may put on what it sends.
   python3 tools/sigrule_test.py
The fixed signature below was made by Node's own P-256 (an implementation that shares nothing with sigrule.py)."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sigrule as S
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)))
    if not cond: fails.append(name)

PUB = 'BG5AWigY_vaTvZWQ_sKfDAWa6Clv-r4OflbTyuS3VfcY9xdKeumJfTa0-u3d6naA5u9ODVEKWgxzM8lSlUIP6j8'
SIG = 'ncBo7JvyjhCYMaedQUpjntn1ZSsjX_fszunIj_Q3gIPSkcDDdNd1Lta6dpWmUIoNMIZ9HoUKf53Sg3R_HLxVgA'
F = dict(kind='A place I know about', place='Old mill, Example Falls', where='42.10000, -73.90000', text='Stone walls stand to the eaves.', source='I was there', access='')
T = 29712345
MSG = 'atlas-sig-v1|29712345|A place I know about|Old mill, Example Falls|42.10000, -73.90000|Stone walls stand to the eaves.|I was there|'

ok('a true signature made elsewhere is accepted', S.verify(PUB, SIG, MSG))
ok('one changed letter in the words is refused', not S.verify(PUB, SIG, MSG.replace('eaves', 'eavez')))
ok('a changed signature is refused', not S.verify(PUB, SIG[:-2] + ('AA' if SIG[-2:] != 'AA' else 'BB'), MSG))
ok('another key is refused', not S.verify(PUB[:-3] + 'abc', SIG, MSG))
ok('rubbish is refused, not an error', not S.verify('!!', 'x', MSG) and not S.verify(PUB, '', MSG) and not S.verify('', SIG, MSG))
ok('a signature of all zeros is refused', not S.verify(PUB, 'A' * 86, MSG))
# RFC 6979, A.2.5: P-256, SHA-256, the message "sample"
import base64
b = lambda h: base64.urlsafe_b64encode(bytes.fromhex(h)).decode().rstrip('=')
ok('the standard\'s own example is accepted', S.verify(b('04' + '60FED4BA255A9D31C961EB74C6356D68C049B8923B61FA6CE669622E60F29FB6' + '7903FE1008B8BC99A41AE9E95628BC64F2F1B20C2D7E9F5177A3C294D4462299'),
   b('EFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716' + 'F7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8'), 'sample'))

ok('the key\'s short name is eight letters from the key itself', len(S.keyid(PUB)) == 8 and S.keyid(PUB) == S.keyid(PUB) and S.keyid(PUB) != S.keyid(b('04' + '60' * 64)))
m = S.message(T, F)
ok('the signed words are the six answers, each on its own line, spaces tidied', m == S.message(T, dict(F, text='  Stone walls\r\n stand   to the eaves. ')) and m.count('\n') == 7 and m.startswith('atlas-sig-v1\n29712345\n'), repr(m))
ok('a line break inside an answer cannot pass for the next answer', S.message(T, dict(F, place='a', where='b\nc')) != S.message(T, dict(F, place='a\nb', where='c')))

# the mark at the end of the words, and reading a row
tag = S.tag(S.keyid(PUB), T, SIG)
ok('the mark is one bracketed piece at the end', tag.startswith('[signed by this phone ') and tag.endswith(']') and len(tag) < 140, tag)
d = tempfile.mkdtemp(); kp = os.path.join(d, 'keys.txt')
open(kp, 'w').write('# the keys whose rows are the owner\'s own\n%s %s the owner\'s phone\n' % (S.keyid(PUB), PUB))
K = S.keys(kp)
ok('the list of keys is read', K.get(S.keyid(PUB), ('', ''))[1] == "the owner's phone", K)
ok('no file, no keys, no error', S.keys(os.path.join(d, 'none.txt')) == {})
# a row signed with a key made here: sign with Node, so the whole road is walked
import subprocess, json
js = r'''
const c=require('crypto'); const {publicKey,privateKey}=c.generateKeyPairSync('ec',{namedCurve:'P-256'});
const msg=process.argv[1]; const sig=c.sign('sha256',Buffer.from(msg,'utf8'),{key:privateKey,dsaEncoding:'ieee-p1363'});
const j=publicKey.export({format:'jwk'}); const raw=Buffer.concat([Buffer.from([4]),Buffer.from(j.x,'base64url'),Buffer.from(j.y,'base64url')]);
console.log(JSON.stringify({pub:raw.toString('base64url'),sig:sig.toString('base64url')}));'''
r = json.loads(subprocess.run(['node', '-e', js, S.message(T, F)], capture_output=True, text=True).stdout)
open(kp, 'a').write('%s %s a test phone\n' % (S.keyid(r['pub']), r['pub'])); K = S.keys(kp)
row = dict(F, text=F['text'] + ' ' + S.tag(S.keyid(r['pub']), T, r['sig']))
got = S.read(row, K)
ok('a row signed by a listed key is known for whose it is, and the mark is taken off the words', got['ok'] and got['who'] == 'a test phone' and got['text'] == F['text'] and got['t'] == T, got)
got = S.read(dict(row, where='42.2, -73.9'), K)
ok('the same row with its position changed is not', got['tag'] and not got['ok'] and 'do not match' in got['why'], got)
got = S.read(row, {})
ok('a good signature from a key nobody listed is not', got['tag'] and not got['ok'] and 'not on the list' in got['why'], got)
got = S.read(F, K)
ok('a row with no mark says so and keeps its words', not got['tag'] and not got['ok'] and got['text'] == F['text'], got)
long_row = dict(F, text='x' * 1300 + ' ' + S.tag(S.keyid(r['pub']), T, 'A' * 86))
ok('a mark is found at the end of long words too', S.read(long_row, K)['tag'])
print('%d FAILED' % len(fails) if fails else 'sigrule test passed'); sys.exit(1 if fails else 0)
