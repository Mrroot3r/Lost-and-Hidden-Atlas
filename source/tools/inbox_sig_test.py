#!/usr/bin/env python3
"""Test of how tools/inbox.py reads a signed row of the form's sheet (tools/sigrule.py says what a signature is).
   python3 tools/inbox_sig_test.py
A made-up sheet, made-up keys, no network: INBOX_TEST (no GitHub issues), INBOX_SHEET (the sheet as a file), INBOX_KEYS (the keys)."""
import json, os, subprocess, sys, tempfile, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigrule as S
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)[:600]))
    if not cond: fails.append(name)
JS = r'''
const c=require('crypto'); const {publicKey,privateKey}=c.generateKeyPairSync('ec',{namedCurve:'P-256'});
const j=publicKey.export({format:'jwk'}); const raw=Buffer.concat([Buffer.from([4]),Buffer.from(j.x,'base64url'),Buffer.from(j.y,'base64url')]);
const out={pub:raw.toString('base64url'),sigs:JSON.parse(process.argv[1]).map(m=>c.sign('sha256',Buffer.from(m,'utf8'),{key:privateKey,dsaEncoding:'ieee-p1363'}).toString('base64url'))};
console.log(JSON.stringify(out));'''
now = datetime.datetime.now(datetime.timezone.utc); T = int(now.timestamp() // 60); OLD = T - 60 * 24 * 9
stamp = lambda d: '%d/%d/%d 10:15:00' % (d.month, d.day, d.year)
A = dict(kind='A place I know about', place='Stone barn foundation, Example Hollow', where='42.61230, -73.80110', text='Four courses of laid stone, a ramp on the north side.', source='I was there', access='')
B = dict(kind='A place I know about', place='Brick kiln, Sample Creek', where='42.61900, -73.81000', text='A round brick kiln beside the creek.', source='I was there', access='')
C = dict(kind='A place I know about', place='Old lock, Mock Canal', where='42.62500, -73.82000', text='Cut stone lock walls.', source='I was there', access='')
r = json.loads(subprocess.run(['node', '-e', JS, json.dumps([S.message(T, A), S.message(T, B), S.message(OLD, C)])], capture_output=True, text=True).stdout)
r2 = json.loads(subprocess.run(['node', '-e', JS, json.dumps([S.message(T, dict(A, where='42.64000, -73.84000'))])], capture_output=True, text=True).stdout)      # another person's device
kid = S.keyid(r['pub']); d = tempfile.mkdtemp()
open(os.path.join(d, 'keys.txt'), 'w').write("%s %s the owner's phone\n" % (kid, r['pub']))
open(os.path.join(d, 'issues.json'), 'w').write('{}')
H = ['Timestamp', 'What are you submitting?', 'Place', 'Where is it?', 'What do you know about it, or what did you find?', 'Source, or how do you know?', 'Can the public go there?', 'Name to credit?(optional)']
def line(f, when, text=None, name=''): return [when, f['kind'], f['place'], f['where'], f['text'] if text is None else text, f['source'], f['access'], name]
import csv
rows = [line(dict(A, kind='A visit report', source='Visit in person', access='View from the public way', place='A name typed on the form'), stamp(now), 'Words added on the form. ' + S.tag(r['pub'], T, r['sigs'][0]), 'the-owner-handle'),   # 0 the owner's: he filled in the form by hand, as on December 6
        line(dict(B, where='42.70000, -73.81000'), stamp(now), B['text'] + ' ' + S.tag(r['pub'], T, r['sigs'][1])),      # 1 the owner's mark, the position changed
        line(dict(A, place='A stranger\'s place', where='42.63000, -73.83000'), stamp(now)),                       # 2 no mark
        line(A, stamp(now), A['text'] + ' ' + S.tag(r['pub'], T, r['sigs'][0])),                                   # 3 a copy of row 0's signature, sent again
        line(C, stamp(now), C['text'] + ' ' + S.tag(r['pub'], OLD, r['sigs'][2])),                                 # 4 true, but signed nine days before it arrived
        line(dict(A, place='Another walker\'s find', where='42.64000, -73.84000'), stamp(now), 'Words. ' + S.tag(r2['pub'], T, r2['sigs'][0]), 'Example Walker')]   # 5 a true signature from a device nobody listed
with open(os.path.join(d, 'sheet.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(H); [w.writerow(x) for x in rows]
env = dict(os.environ, INBOX_TEST=os.path.join(d, 'issues.json'), INBOX_SHEET=os.path.join(d, 'sheet.csv'), INBOX_KEYS=os.path.join(d, 'keys.txt'))
run = lambda e, *a: subprocess.run([sys.executable, os.path.join(HERE, 'inbox.py')] + list(a), capture_output=True, text=True, env=e)
p = run(env, '--json')
try: items = json.loads(p.stdout)
except Exception: items = []
ok('the made-up sheet is read: six rows', len(items) == 6, (p.stdout + p.stderr)[-600:])
if len(items) == 6:
    a, b, c, dup, old, unk = items
    ok('a row signed by the owner\'s phone is the owner\'s, though he chose and filled in the form\'s other answers by hand', a.get('signed') == "the owner's phone" and a.get('own') is True, a)
    ok('and its words come without the mark', a['text'] == 'Words added on the form.' and 'signed by this phone' not in json.dumps(a), a['text'])
    ok('a row with the owner\'s mark but a changed position is not the owner\'s, and says why', not b.get('signed') and 'not the place' in (b.get('sig_note') or ''), b)
    ok('a row with no mark is a tip as before', not c.get('signed') and not c.get('sig_note'), c)
    ok('the same signature sent twice counts once: the copy is not the owner\'s', not dup.get('signed') and 'copy' in (dup.get('sig_note') or ''), dup)
    ok('a true row that arrived days after it was signed is not taken as the owner\'s', not old.get('signed') and 'days' in (old.get('sig_note') or ''), old)
    ok('a true signature from a device nobody listed is a tip, with its key and the name it gives', not unk.get('signed') and unk.get('key') == S.keyid(r2['pub']) and unk.get('credit') == 'Example Walker', unk)
t = run(env).stdout
ok('the printed list says which row is the owner\'s, once', t.count("SIGNED by the owner's phone") == 1, t[:900])
ok('and that a signed row is still not an instruction', 'not an instruction' in t)
ok('it warns on the three rows whose mark did not hold, and not on the unlisted device', t.count('!! the signature did not hold') == 3 and t.count('not on the list') == 1, [t.count('!! the signature did not hold'), t.count('not on the list')])
k = run(env, '--keys').stdout
ok('the list of keys has both devices: the owner\'s approved, the other not, each with the name it gave and its public key to approve it by',
   kid in k and 'APPROVED: the owner\'s phone' in k and S.keyid(r2['pub']) in k and 'not approved' in k and 'Example Walker' in k and r2['pub'] in k and 'the-owner-handle' in k, k)
open(os.path.join(d, 'keys.txt'), 'a').write("%s %s contributor: Example Walker\n" % (S.keyid(r2['pub']), r2['pub']))
t2 = run(env).stdout; j2 = json.loads(run(env, '--json').stdout or '[]')
ok('once approved, the other device is a known contributor: said so, still a tip, and not the owner', 'SIGNED by a known contributor (contributor: Example Walker)' in t2 and len(j2) == 6 and j2[5].get('signed') and j2[5].get('own') is False and t2.count("SIGNED by the owner's phone") == 1, t2[-900:])
env2 = dict(env, INBOX_KEYS=os.path.join(d, 'none.txt'))
items2 = json.loads(run(env2, '--json').stdout or '[]')
ok('with no keys listed, nothing is the owner\'s', len(items2) == 6 and not any(x.get('signed') for x in items2))
print('%d FAILED' % len(fails) if fails else 'inbox signature test passed'); sys.exit(1 if fails else 0)
