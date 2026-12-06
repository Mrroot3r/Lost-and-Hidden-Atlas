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
ok('what is signed is the minute and where the place is, spaces tidied, and nothing else', m == 'atlas-sig-v2\n29712345\n42.10000, -73.90000' and m == S.message(T, dict(F, kind='A visit report', place='Renamed', text='More words', source='I was there, twice', access='Yes', where='  42.10000,   -73.90000 ')), repr(m))
ok('a row with no position is signed for the place\'s name instead', S.message(T, dict(F, where='')) == 'atlas-sig-v2\n29712345\nOld mill, Example Falls')

# the mark at the end of the words, and reading a row. A key made here signs with Node, so the whole road is walked.
import subprocess, json
js = r"""
const c=require('crypto'); const {publicKey,privateKey}=c.generateKeyPairSync('ec',{namedCurve:'P-256'});
const j=publicKey.export({format:'jwk'}); const raw=Buffer.concat([Buffer.from([4]),Buffer.from(j.x,'base64url'),Buffer.from(j.y,'base64url')]);
console.log(JSON.stringify({pub:raw.toString('base64url'),sigs:JSON.parse(process.argv[1]).map(m=>c.sign('sha256',Buffer.from(m,'utf8'),{key:privateKey,dsaEncoding:'ieee-p1363'}).toString('base64url'))}));"""
NAMEONLY = dict(F, where='', kind='A problem with a place', place='Old mill, Example Falls (old-mill-example-falls)')
r = json.loads(subprocess.run(['node', '-e', js, json.dumps([S.message(T, F), S.message(T, NAMEONLY)])], capture_output=True, text=True).stdout)
tag = S.tag(r['pub'], T, r['sigs'][0])
ok('the mark is one bracketed piece that carries the device\'s public key', tag.startswith('[signed by this phone v2 ') and tag.endswith(']') and r['pub'] in tag and len(tag) < 230, tag)
d = tempfile.mkdtemp(); kp = os.path.join(d, 'keys.txt')
open(kp, 'w').write("# the keys\n%s %s the owner's phone\n" % (S.keyid(r['pub']), r['pub']))
K = S.keys(kp)
ok('the list of keys is read', K.get(S.keyid(r['pub']), ('', ''))[1] == "the owner's phone", K)
ok('no file, no keys, no error', S.keys(os.path.join(d, 'none.txt')) == {})
row = dict(F, text=F['text'] + ' ' + tag)
got = S.read(row, K)
ok('a row signed by the owner\'s listed key is the owner\'s, and the mark is taken off the words', got['ok'] and got['owner'] and got['valid'] and got['who'] == "the owner's phone" and got['text'] == F['text'] and got['t'] == T, got)
got = S.read(dict(row, kind='A visit report', source='I was there', access='View from the public way', place='A better name', text='I added a sentence on the form. ' + tag), K)
ok('it is still the owner\'s when he chose and filled in the form\'s other answers by hand (what broke his first two rows)', got['ok'] and got['owner'], got)
got = S.read(dict(row, where='42.2, -73.9'), K)
ok('the same row with its position changed is not', got['tag'] and not got['valid'] and not got['ok'] and 'not the place' in got['why'], got)
got = S.read(row, {})
ok('a true signature from a key nobody listed is known to be true, and is still nobody\'s', got['tag'] and got['valid'] and not got['ok'] and 'not on the list' in got['why'] and got['k'] == S.keyid(r['pub']) and got['pub'] == r['pub'], got)
open(kp, 'w').write("%s %s contributor: Example Walker\n" % (S.keyid(r['pub']), r['pub']))
got = S.read(row, S.keys(kp))
ok('a listed key that is not the owner\'s is a known contributor, not the owner', got['ok'] and not got['owner'] and got['who'] == 'contributor: Example Walker', got)
got = S.read(dict(NAMEONLY, text='Problem: the pin is across the road. ' + S.tag(r['pub'], T, r['sigs'][1])), K)
ok('a row with no position holds while its place\'s name is as signed', got['valid'], got)
got = S.read(dict(NAMEONLY, place='Another place (another-place)', text='Problem. ' + S.tag(r['pub'], T, r['sigs'][1])), K)
ok('and not when the name is changed', got['tag'] and not got['valid'], got)
got = S.read(F, K)
ok('a row with no mark says so and keeps its words', not got['tag'] and not got['ok'] and got['text'] == F['text'], got)
old = dict(F, text=F['text'] + ' [signed by this phone k=d35472d4 t=29712345 s=' + 'A' * 86 + ']')
got = S.read(old, K)
ok('a mark of the first kind is taken off the words and said to be uncheckable', got['tag'] and not got['valid'] and got['text'] == F['text'] and 'first way' in got['why'], got)
ok('a mark is found at the end of long words too', S.read(dict(F, text='x' * 1200 + ' ' + tag), K)['valid'])
# a photo sent with "Add your photo": signed for the minute, the place and the picture's own hash
SHA = 'ab' * 32
ok('a photo is signed for the minute, the place\'s id and the hash of the picture', S.photo_message(T, 'joliet-iron-works', 41.5383, -88.0811, SHA.upper()) == 'atlas-photo-v1\n29712345\njoliet-iron-works\n' + SHA)
ok('and for the pin\'s position, to six places, when it has no place id', S.photo_message(T, '', 42.65, -73.76, SHA) == 'atlas-photo-v1\n29712345\n42.650000,-73.760000\n' + SHA)
r2 = json.loads(subprocess.run(['node', '-e', js, json.dumps([S.photo_message(T, 'joliet-iron-works', 41.5383, -88.0811, SHA), S.photo_message(T, '', 42.65, -73.76, SHA)])], capture_output=True, text=True).stdout)
open(kp, 'w').write("%s %s the owner's phone\n" % (S.keyid(r2['pub']), r2['pub'])); K2 = S.keys(kp)
P = {'place': 'joliet-iron-works', 'lat': 41.5383, 'lon': -88.0811, 'sha': SHA, 'key': r2['pub'], 't': T, 'sig': r2['sigs'][0]}
got = S.photo_read(P, K2)
ok('a photo signed by the owner\'s listed key is the owner\'s', got['ok'] and got['owner'] and got['valid'] and got['who'] == "the owner's phone", got)
got = S.photo_read(dict(P, t='29712345.0', lat='41.5383', lon='-88.0811', sig="'" + P['sig']), K2)
ok('as a sheet hands it back: numbers as words, and an apostrophe before the signature', got['ok'], got)
got = S.photo_read(dict(P, sha='cd' * 32), K2)
ok('another picture under the same signature is not', got['tag'] and not got['valid'] and 'not for this picture' in got['why'], got)
got = S.photo_read(dict(P, place='another-place'), K2)
ok('nor the same picture at another place', got['tag'] and not got['valid'], got)
got = S.photo_read(P, {})
ok('a true signature from a key nobody listed is true, and still a stranger\'s', got['valid'] and not got['ok'] and 'not on the list' in got['why'], got)
got = S.photo_read({'place': '', 'lat': 42.65, 'lon': -73.76, 'sha': SHA, 'key': r2['pub'], 't': T, 'sig': r2['sigs'][1]}, K2)
ok('a photo for a pin with no place id holds by its position', got['ok'], got)
got = S.photo_read(dict(P, key='', sig=''), K2)
ok('an unsigned photo says so, with no error', not got['tag'] and not got['ok'] and got['why'] == 'not signed', got)
got = S.photo_read(dict(P, t='soon'), K2)
ok('a row whose minute cannot be read is refused, not an error', got['tag'] and not got['valid'], got)
print('%d FAILED' % len(fails) if fails else 'sigrule test passed'); sys.exit(1 if fails else 0)
