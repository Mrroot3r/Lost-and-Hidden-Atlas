#!/usr/bin/env python3
"""Offline checks of tools/new_batch.py, which starts a batch's data file.  python3 tools/new_batch_test.py
A research run used to read an old data file, 12,000 characters and more, to learn the format, and carried it on every later step
(measured on county research runs, December 28, 2026). The file new_batch.py writes has one commented example entry with every part
named. This test un-comments that example and holds it to the rules the tools enforce, so the example cannot drift from them.
Run it after changing new_batch.py, the arguments of N() in data_b.py, the lists in check.py, or the kinds."""
import os, sys, re, subprocess, tempfile, shutil, inspect, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import new_batch as NB, data_b, kindrule, safe_data
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    if not cond: bad += 1; print('FAIL: ' + what + ('' if got is None else '  [' + str(got)[:500] + ']'))
def run(root, *a):
    p = subprocess.run([sys.executable, os.path.join(HERE, 'new_batch.py'), '--root', root] + list(a), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)
    return p.returncode, p.stdout
def load(path):
    ns = {}; sys.path.insert(0, HERE)
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), ns); return ns

T = tempfile.mkdtemp(prefix='newbatch-')
try:
    os.makedirs(os.path.join(T, 'tools'))
    rc, out = run(T, 'ms', 'Greene')
    made = [f for f in os.listdir(os.path.join(T, 'tools')) if f.startswith('data_')]
    ok('it writes one data file, named for the county, its state and the workspace\'s four letters', rc == 0 and len(made) == 1 and re.fullmatch(r'data_greene_ms_[a-z0-9]{4}\.py', made[0]) is not None, (rc, made, out[-200:]))
    path = os.path.join(T, 'tools', made[0]) if made else ''; src = open(path, encoding='utf-8').read() if made else ''
    key = made[0][5:-3] if made else ''
    ok('it prints the file\'s name and the whole of it, so the run reads nothing else', made and made[0] in out and '# ---- EXAMPLE' in out and 'END OF EXAMPLE' in out, out[:200])
    ok('and that is short: under 5,000 characters where an old list was 12,000 and more', 0 < len(out) < 5000, len(out))
    ok('the file is data and nothing else (safe_data.py lets it through)', made and not safe_data.check_file(path, also=HERE), made and safe_data.check_file(path, also=HERE))
    ns = load(path) if made else {}
    ok('it loads as it stands: a batch with its key, no places yet, no pin notes yet', ns.get('BATCH', {}).get('key') == key and ns.get('PLACES') == [] and ns.get('PIN_NOTES') == {}, ns.get('BATCH'))
    ok('the label names the state and the county', ns.get('BATCH', {}).get('label') == 'Mississippi: Greene County', ns.get('BATCH', {}).get('label'))
    now = datetime.datetime.now(datetime.timezone.utc)
    try: age = abs((now - datetime.datetime.strptime(ns['BATCH']['added'], '%Y-%m-%d %H:%M').replace(tzinfo=datetime.timezone.utc)).total_seconds())
    except Exception: age = 1e9
    ok('the batch time is this minute, in UTC, taken from the clock and not typed', age < 180, ns.get('BATCH', {}).get('added'))

    # ---- the example, un-commented, is an entry the tools would take
    m = re.search(r'^# ---- EXAMPLE[^\n]*\n(.*?)^# ---- END OF EXAMPLE', src, re.M | re.S)
    ex = '\n'.join(l[2:] if l.startswith('# ') else l[1:] for l in (m.group(1).split('\n') if m else []))
    ns2 = {'N': data_b.N, 'W': ns.get('W'), 'L': ns.get('L')}
    try: exec('E=[\n' + ex + '\n]', ns2); E = ns2['E']
    except Exception as e: E = []; ok('the example un-comments into Python', False, str(e) + ' :: ' + ex[:300])
    ok('the example is one entry', len(E) == 1, len(E))
    e = E[0] if E else {}
    chk = open(os.path.join(HERE, 'check.py'), encoding='utf-8').read()
    ST = re.search(r"^ST='([^']+)'\.split\(\)", chk, re.M).group(1).split(); PREC = re.search(r"PREC='([^']+)'\.split\(\)", chk).group(1).split(); EFF = re.search(r"^EFF='([^']+)'\.split\(\)", chk, re.M).group(1).split()
    ACC = re.findall(r'(\w+):\'', re.search(r'const ACC=\{(.*?)\};', open(os.path.join(HERE, '..', 'src', 'app.js'), encoding='utf-8').read()).group(1)) if os.path.exists(os.path.join(HERE, '..', 'src', 'app.js')) else ['public', 'open', 'view', 'ask', 'permit', 'boat']
    ok('its kind is one of the kinds, and its region is the state\'s own', e.get('cat') in kindrule.KINDS and e.get('reg') == 'ms', (e.get('cat'), e.get('reg')))
    ok('what is left, the precision, the access and the effort are words check.py takes', e.get('st') in ST and e.get('prec') in PREC and e.get('acc') in ACC and e.get('eff') in EFF, (e.get('st'), e.get('prec'), e.get('acc'), e.get('eff')))
    ok('it shows stars, the red-brick answer, a parking point and hours', e.get('stars') in (1, 2, 3, 4) and e.get('brick') in ('yes', 'some', 'no', '?') and isinstance(e.get('th'), list) and len(e['th']) == 2 and e.get('thn') and e.get('hours'), {k: e.get(k) for k in ('stars', 'brick', 'th', 'thn', 'hours')})
    ok('conf is one of the three check.py takes, and never "verified"', e.get('conf') in ('', None, 'mixed', 'lead'), e.get('conf'))
    ok('its links are a Wikipedia link made with W() and a plain one made with L()', isinstance(e.get('links'), list) and len(e['links']) == 2 and e['links'][0][0].startswith('Wikipedia: ') and e['links'][1][1].startswith('https://'), e.get('links'))
    ok('story, look, hook and the access note are each said', all(len(e.get(k) or '') > 30 for k in ('story', 'look', 'hook', 'accn')))
    pos = [p for p in inspect.signature(data_b.N).parameters][:18]
    named = [re.match(r"\s*'?[^#]*#\s*([a-z0-9, ]+?)(?::|$| \()", l) for l in ex.split('\n')]
    said = ' '.join(l for l in ex.split('\n'))
    ok('every argument N() takes by position is named in the example\'s notes, so its order can be read off', all(re.search(r'#[^\n]*\b' + p + r'\b', ex) for p in pos), [p for p in pos if not re.search(r'#[^\n]*\b' + p + r'\b', ex)])
    ok('the example names every word check.py takes for what is left, precision, access and effort', all(w in ex for w in ST + PREC + ACC + EFF), [w for w in ST + PREC + ACC + EFF if w not in ex])
    ok('the pin notes carry an example line too, commented out', re.search(r"^# '[a-z0-9-]+':'", src, re.M) is not None)

    # ---- it does not write over a file, and it knows its states
    rc2, out2 = run(T, 'ms', 'Greene')
    ok('asked again for the same county it stops and leaves the file as it is', rc2 != 0 and 'already' in out2 and open(path, encoding='utf-8').read() == src, (rc2, out2[:200]))
    rc3, out3 = run(T, 'Louisiana', 'Orleans Parish')
    f3 = [f for f in os.listdir(os.path.join(T, 'tools')) if f.startswith('data_orleans_la_')]
    ok('a state by its name, and a parish: the label says Parish once', rc3 == 0 and len(f3) == 1 and load(os.path.join(T, 'tools', f3[0]))['BATCH']['label'] == 'Louisiana: Orleans Parish', (rc3, f3, out3[-200:]))
    rc4, out4 = run(T, 'ny', 'Rockland County')
    f4 = [f for f in os.listdir(os.path.join(T, 'tools')) if f.startswith('data_rockland_ny_')]
    ok('a state with several regions lists their codes for reg=', rc4 == 0 and len(f4) == 1 and 'alb' in out4 and re.search(r'reg[^\n]*one of', out4) is not None, out4[:600])
    ok('all the files of one workspace carry the same four letters', len({f[-7:-3] for f in os.listdir(os.path.join(T, 'tools')) if f.startswith('data_')}) == 1)
    rc5, out5 = run(T, 'zz', 'Nowhere')
    ok('a state it does not know: it says so and writes nothing', rc5 != 0 and 'state' in out5.lower() and not [f for f in os.listdir(os.path.join(T, 'tools')) if 'nowhere' in f], out5[:200])
    rc6, out6 = run(T)
    ok('with no arguments it says how it is used', rc6 != 0 and 'new_batch.py' in out6 and '<County>' in out6)

    # ---- the batch time, taken again before publishing
    stale = src.replace(ns['BATCH']['added'], '2026-01-01 00:00'); open(path, 'w', encoding='utf-8').write(stale)
    rc7, out7 = run(T, '--now', made[0][:-3])
    ns7 = load(path)
    try: age7 = abs((datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.strptime(ns7['BATCH']['added'], '%Y-%m-%d %H:%M').replace(tzinfo=datetime.timezone.utc)).total_seconds())
    except Exception: age7 = 1e9
    ok('--now <file> sets the batch time to this minute and changes nothing else', rc7 == 0 and age7 < 180 and open(path, encoding='utf-8').read().replace(ns7['BATCH']['added'], 'T') == stale.replace('2026-01-01 00:00', 'T'), (rc7, out7[:200]))
    rc8, out8 = run(T, '--fields')
    ok('--fields prints what else an entry may say, from data_b.py itself', rc8 == 0 and 'arch' in out8 and 'stone' in out8 and 'apart' in out8 and len(out8) < 3500, len(out8))
finally: shutil.rmtree(T, ignore_errors=True)
print('new_batch test: %d checks %s' % (n, 'passed' if not bad else '(%d FAILED)' % bad)); sys.exit(1 if bad else 0)
