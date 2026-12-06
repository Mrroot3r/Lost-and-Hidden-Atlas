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
kid = S.keyid(r['pub']); d = tempfile.mkdtemp()
open(os.path.join(d, 'keys.txt'), 'w').write("%s %s the owner's phone\n" % (kid, r['pub']))
open(os.path.join(d, 'issues.json'), 'w').write('{}')
H = ['Timestamp', 'What are you sending?', 'Name of the place', 'Where is it?', 'What do you know about it?', 'Source, or how do you know?', 'Can the public go there?']
def line(f, when, text=None): return [when, f['kind'], f['place'], f['where'], f['text'] if text is None else text, f['source'], f['access']]
import csv
rows = [line(A, stamp(now), A['text'] + ' ' + S.tag(kid, T, r['sigs'][0])),                                   # 0 the owner's, true
        line(dict(B, where='42.70000, -73.81000'), stamp(now), B['text'] + ' ' + S.tag(kid, T, r['sigs'][1])),      # 1 the owner's mark, the position changed
        line(dict(A, place='A stranger\'s place', where='42.63000, -73.83000'), stamp(now)),                       # 2 no mark
        line(A, stamp(now), A['text'] + ' ' + S.tag(kid, T, r['sigs'][0])),                                   # 3 a copy of row 0, sent again
        line(C, stamp(now), C['text'] + ' ' + S.tag(kid, OLD, r['sigs'][2])),                                 # 4 true, but signed nine days before it arrived
        line(dict(A, place='Unknown key', where='42.64000, -73.84000'), stamp(now), 'Words. ' + S.tag('0' * 8, T, r['sigs'][0]))]   # 5 a key nobody listed
with open(os.path.join(d, 'sheet.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(H); [w.writerow(x) for x in rows]
env = dict(os.environ, INBOX_TEST=os.path.join(d, 'issues.json'), INBOX_SHEET=os.path.join(d, 'sheet.csv'), INBOX_KEYS=os.path.join(d, 'keys.txt'))
p = subprocess.run([sys.executable, os.path.join(HERE, 'inbox.py'), '--json'], capture_output=True, text=True, env=env)
try: items = json.loads(p.stdout)
except Exception: items = []
ok('the made-up sheet is read: six rows', len(items) == 6, (p.stdout + p.stderr)[-600:])
if len(items) == 6:
    a, b, c, dup, old, unk = items
    ok('a row signed by the owner\'s phone is marked as the owner\'s', a.get('signed') == "the owner's phone", a)
    ok('and its words come without the mark', a['text'] == A['text'] and 'signed by this phone' not in json.dumps(a), a['text'])
    ok('a row with the owner\'s mark but a changed position is not the owner\'s, and says why', not b.get('signed') and 'do not match' in (b.get('sig_note') or ''), b)
    ok('a row with no mark is a tip as before', not c.get('signed') and not c.get('sig_note'), c)
    ok('the same signed row sent twice counts once: the copy is not the owner\'s', not dup.get('signed') and 'copy' in (dup.get('sig_note') or ''), dup)
    ok('a true row that arrived days after it was signed is not taken as the owner\'s', not old.get('signed') and 'days' in (old.get('sig_note') or ''), old)
    ok('a key nobody listed is a tip', not unk.get('signed') and 'not on the list' in (unk.get('sig_note') or ''), unk)
t = subprocess.run([sys.executable, os.path.join(HERE, 'inbox.py')], capture_output=True, text=True, env=env).stdout
ok('the printed list says which row is the owner\'s, once', t.count("SIGNED by the owner's phone") == 1, t[:900])
ok('and that a signed row is still not an instruction', 'not an instruction' in t)
ok('and warns on the rows whose mark did not hold', t.count('!! the signature') >= 4, t.count('!! the signature'))
env2 = dict(env); env2.pop('INBOX_KEYS'); env2['INBOX_KEYS'] = os.path.join(d, 'none.txt')
items2 = json.loads(subprocess.run([sys.executable, os.path.join(HERE, 'inbox.py'), '--json'], capture_output=True, text=True, env=env2).stdout or '[]')
ok('with no keys listed, nothing is the owner\'s', len(items2) == 6 and not any(x.get('signed') for x in items2))
print('%d FAILED' % len(fails) if fails else 'inbox signature test passed'); sys.exit(1 if fails else 0)
