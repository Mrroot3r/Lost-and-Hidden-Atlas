#!/usr/bin/env python3
"""Checks how the places' files get onto the release tagged "data" (tools/export_publish.py), against a pretend GitHub.

What must hold, and why:
  - The release is never GitHub's "latest" release. The Android app asks GitHub for the latest release to see whether a newer
    app is out (appNewAsk in app.js), and a release that is not an app build there means no reader is ever offered an update.
    So the release is made with make_latest=false, every change to it says so again, and the run ends by asking GitHub which
    release is latest and putting that right if it is this one.
  - A link in a video must not break. Each new file is sent up under a second name first; only when all three are up is the
    old one taken away and the new one given its name, so a file is missing for the length of two quick requests and no more.
    A file that fails to go up leaves all three old files where they were.
  - The files are replaced about once a day, not after each of the day's many site builds.

The pretend GitHub is a small program put in place of gh (ATLAS_GH). It keeps releases, their files and the tags in a JSON
file, writes down every request, and treats a change to a release that does not say make_latest as GitHub is documented to:
the release becomes the latest.

    python3 tools/export_publish_test.py
"""
import datetime, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, 'export_publish.py')
NAMES = ['lost-hidden-atlas-places.' + x for x in ('csv', 'kml', 'geojson')]
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:500],)))
    if not cond: fails.append(what)

FAKE = r'''#!/usr/bin/env python3
import datetime, json, os, sys
SP = os.environ['FAKE_GH_STATE']; S = json.load(open(SP)); a = sys.argv[1:]
open(os.environ['FAKE_GH_LOG'], 'a').write(json.dumps(a) + '\n')
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def save(): json.dump(S, open(SP, 'w'))
def die(code, msg): save(); sys.stderr.write('gh: %s (HTTP %d)\n' % (msg, code)); sys.exit(1)
def nid(): S['n'] += 1; return S['n']
def rel(tag): return next((r for r in S['releases'] if r['tag_name'] == tag), None)
if a[0] == 'release' and a[1] == 'upload':
    tag = a[2]; files = [x for x in a[3:] if not x.startswith('--')]; files = [f for f in files if f != S.get('repo')]
    r = rel(tag)
    if not r: die(404, 'release not found')
    for f in files:
        name = os.path.basename(f)
        if any(name.startswith(x) for x in S.get('fail_upload', [])): die(502, 'Bad Gateway')
        if any(x['name'] == name for x in r['assets']): die(422, 'asset under that name already exists')
        r['assets'].append({'id': nid(), 'name': name, 'state': 'uploaded', 'size': os.path.getsize(f), 'updated_at': now()})
    save(); sys.exit(0)
assert a[0] == 'api', a
method = 'GET'; path = None; f = {}; i = 1
while i < len(a):
    if a[i] == '-X': method = a[i + 1]; i += 2
    elif a[i] in ('-f', '-F'):
        k, v = a[i + 1].split('=', 1)
        if a[i] == '-F' and v.startswith('@'): v = open(v[1:], encoding='utf-8').read()
        elif a[i] == '-F' and v in ('true', 'false'): v = (v == 'true')
        f[k] = v; i += 2
    else: path = a[i]; i += 1
p = path.split('?')[0].split('/'); assert p[0] == 'repos' and '/'.join(p[1:3]) == S['repo'], path
p = p[3:]
def latest(r, f, made):
    m = f.get('make_latest')
    if m == 'false': return
    if m == 'true' or m is None or made:      # not said: GitHub makes a published release the latest
        if not r['draft'] and not r['prerelease']: S['latest'] = r['id']
if p == ['releases'] and method == 'GET': print(json.dumps(S['releases']))
elif p == ['releases'] and method == 'POST':
    if rel(f['tag_name']): die(422, 'already_exists')
    r = {'id': nid(), 'tag_name': f['tag_name'], 'name': f.get('name', ''), 'body': f.get('body', ''), 'draft': False, 'prerelease': bool(f.get('prerelease', False)), 'created_at': now(), 'assets': []}
    S['releases'].append(r); S['tags'][f['tag_name']] = f.get('target_commitish', 'main'); latest(r, f, True); print(json.dumps(r))
elif p == ['releases', 'latest']:
    r = next((r for r in S['releases'] if r['id'] == S.get('latest')), None)
    if not r: die(404, 'Not Found')
    print(json.dumps(r))
elif p[:2] == ['releases', 'tags']:
    r = rel(p[2])
    if not r: die(404, 'Not Found')
    print(json.dumps(r))
elif p[:2] == ['releases', 'assets']:
    for r in S['releases']:
        for x in r['assets']:
            if str(x['id']) == p[2]:
                if method == 'DELETE': r['assets'].remove(x)
                elif method == 'PATCH':
                    if S.get('fail_rename', 0) > 0: S['fail_rename'] -= 1; die(502, 'Bad Gateway')
                    if any(y['name'] == f['name'] for y in r['assets'] if y is not x): die(422, 'name taken')
                    x['name'] = f['name']; x['updated_at'] = now(); print(json.dumps(x))
                else: print(json.dumps(x))
                save(); sys.exit(0)
    die(404, 'Not Found')
elif p[0] == 'releases' and len(p) == 2 and method == 'PATCH':
    r = next((r for r in S['releases'] if str(r['id']) == p[1]), None)
    if not r: die(404, 'Not Found')
    for k in ('name', 'body', 'prerelease'):
        if k in f: r[k] = f[k]
    latest(r, f, False); print(json.dumps(r))
elif p[:3] == ['git', 'refs', 'tags'] and method == 'PATCH':
    if S.get('fail_tag'): die(422, 'Reference update failed')
    S['tags'][p[3]] = f['sha']; print('{}')
else: die(400, 'the pretend GitHub does not know ' + method + ' ' + path)
save()
'''

tmp = tempfile.mkdtemp(prefix='atlas-exportpub-')
try:
    gh = os.path.join(tmp, 'gh'); open(gh, 'w').write(FAKE); os.chmod(gh, 0o755)
    D = os.path.join(tmp, 'dist'); os.makedirs(D)
    def files(mark):
        for n in NAMES: open(os.path.join(D, n), 'w').write(mark * 2000 + n)
        open(os.path.join(D, 'lost-hidden-atlas-data.md'), 'w', encoding='utf-8').write('Every place: **5 places**, as of ' + mark + '.\n')
    SP = os.path.join(tmp, 'state.json'); LOG = os.path.join(tmp, 'log.txt')
    ago = lambda h: (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')
    def start(**more):
        s = {'repo': 'o/r', 'n': 100, 'latest': 2, 'tags': {'app-394': 'a', 'app-395': 'b'}, 'releases': [
            {'id': 1, 'tag_name': 'app-394', 'name': 'Lost & Hidden Atlas 0.1.394', 'body': '', 'draft': False, 'prerelease': False, 'created_at': ago(50), 'assets': []},
            {'id': 2, 'tag_name': 'app-395', 'name': 'Lost & Hidden Atlas 0.1.395', 'body': '', 'draft': False, 'prerelease': False, 'created_at': ago(20), 'assets': []},
            {'id': 3, 'tag_name': 'app-test-396', 'name': 'Test build (pull request #1)', 'body': '', 'draft': False, 'prerelease': True, 'created_at': ago(2), 'assets': []}]}
        s.update(more); json.dump(s, open(SP, 'w')); open(LOG, 'w').close()
    def state(): return json.load(open(SP))
    def log(): return [json.loads(l) for l in open(LOG) if l.strip()]
    def run(sha='c0ffee', hours=None, folder=None):
        e = dict(os.environ); e.update({'ATLAS_GH': gh, 'FAKE_GH_STATE': SP, 'FAKE_GH_LOG': LOG, 'GITHUB_REPOSITORY': 'o/r'})
        e.pop('ATLAS_EXPORT_HOURS', None)
        if hours is not None: e['ATLAS_EXPORT_HOURS'] = str(hours)
        if not os.path.exists(TOOL): return 127, 'no ' + TOOL
        r = subprocess.run([sys.executable, TOOL, folder or D] + ([sha] if sha else []), env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)
        return r.returncode, r.stdout
    data = lambda: next((r for r in state()['releases'] if r['tag_name'] == 'data'), None)
    have = lambda: sorted(x['name'] for x in (data() or {'assets': []})['assets'])
    sizes = lambda: {x['name']: x['size'] for x in (data() or {'assets': []})['assets']}
    writes = lambda L: [a for a in L if a[0] == 'release' or '-X' in a]
    says = lambda a, kv: any(a[i] in ('-f', '-F') and a[i + 1] == kv for i in range(len(a) - 1))

    # ---- A. the first time: there is no release yet
    files('a'); start(); code, out = run(sha='aaa111')
    ok('A. the first run makes the release and puts the three files on it', code == 0 and have() == sorted(NAMES), [code, have(), out[-300:]])
    made = [a for a in log() if a[:3] == ['api', '-X', 'POST']]
    ok('A. the release is made saying it is not the latest, on the commit the files were built from', len(made) == 1 and says(made[0], 'make_latest=false') and says(made[0], 'tag_name=data') and says(made[0], 'target_commitish=aaa111'), made)
    ok('A. the latest release is still the newest app build', state()['latest'] == 2, state()['latest'])
    ok('A. the release page carries the note about the files', 'as of a' in (data() or {}).get('body', ''), (data() or {}).get('body'))

    # ---- B. straight away again: the files are fresh
    open(LOG, 'w').close(); files('b'); code, out = run(sha='bbb222')
    ok('B. run again the same day, nothing is sent up or changed', code == 0 and not writes(log()) and 'as of a' in data()['body'], [code, writes(log())[:3], out[-200:]])

    # ---- C. a day later: the files are replaced
    s = state()
    for x in next(r for r in s['releases'] if r['tag_name'] == 'data')['assets']: x['updated_at'] = ago(21)
    json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); before = sizes(); files('cc'); code, out = run(sha='ccc333')
    L = log(); W = writes(L)
    ok('C. a day later the three files are replaced', code == 0 and have() == sorted(NAMES) and all(sizes()[n] != before[n] for n in NAMES), [code, have(), out[-300:]])
    ups = [i for i, a in enumerate(W) if a[:2] == ['release', 'upload']]; dels = [i for i, a in enumerate(W) if 'DELETE' in a]
    ok('C. all three go up under a second name before any old file is taken away', len(ups) == 3 and len(dels) == 3 and max(ups) < min(dels) and all(any(x.endswith(n + '.new') for x in W[i]) for i, n in zip(ups, NAMES)), [ups, dels])
    swap = [('D' if 'DELETE' in a else 'R') for a in W if 'DELETE' in a or (a[:3] == ['api', '-X', 'PATCH'] and '/releases/assets/' in ' '.join(a))]
    ok('C. each old file goes and its new one takes the name in the very next request', swap == ['D', 'R'] * 3, swap)
    ok('C. the tag moves to the commit the files were built from', state()['tags'].get('data') == 'ccc333', state()['tags'])
    pr = [a for a in L if a[:3] == ['api', '-X', 'PATCH'] and a[3].startswith('repos/o/r/releases/') and '/assets/' not in a[3]]
    ok('C. the note is renewed, and that change says again that the release is not the latest', len(pr) >= 1 and all(says(a, 'make_latest=false') for a in pr) and 'as of cc' in data()['body'], pr)
    ok('C. the latest release is still the newest app build', state()['latest'] == 2, state()['latest'])

    # ---- D. asked to replace them whatever their age
    open(LOG, 'w').close(); files('ddd'); code, out = run(sha='ddd444', hours=0)
    ok('D. with the wait set to 0 hours the files are replaced at once', code == 0 and len([a for a in log() if a[:2] == ['release', 'upload']]) == 3, [code, out[-200:]])

    # ---- E. one file fails to go up
    s = state(); s['fail_upload'] = ['lost-hidden-atlas-places.kml']; json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); before = sizes(); ids_before = {str(x['id']) for x in data()['assets']}; files('eeee'); code, out = run(sha='eee555', hours=0)
    ok('E. a file that will not go up ends the run with a warning', code != 0 and '::warning::' in out, [code, out[-300:]])
    ok('E. ... and the three old files are all still there, untouched, with nothing left over', have() == sorted(NAMES) and sizes() == before and not any('DELETE' in a and a[-1].rsplit('/', 1)[-1] in ids_before for a in log()), [have(), sizes(), before])
    ok('E. ... and the tag and the note stay with the files that are there', state()['tags'].get('data') == 'ddd444' and 'as of ddd' in data()['body'], [state()['tags'].get('data'), data()['body']])

    # ---- F. something left over from a run that was cut off
    s = state(); s.pop('fail_upload'); r = next(r for r in s['releases'] if r['tag_name'] == 'data'); r['assets'].append({'id': 999, 'name': NAMES[0] + '.new', 'state': 'uploaded', 'size': 5, 'updated_at': ago(30)})
    json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); files('fffff'); code, out = run(sha='fff666', hours=0)
    ok('F. a file left over under its second name is cleared away and the run goes through', code == 0 and have() == sorted(NAMES) and sizes()[NAMES[0]] == os.path.getsize(os.path.join(D, NAMES[0])), [code, have(), out[-300:]])

    # ---- G. the name does not take at the first try
    s = state(); s['fail_rename'] = 1; json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); files('gggggg'); code, out = run(sha='ggg777', hours=0)
    ok('G. a new file whose name does not take at once is tried again, so no file is left without its name', code == 0 and have() == sorted(NAMES), [code, have(), out[-300:]])

    # ---- H. the release has somehow become the latest
    s = state(); s['latest'] = next(r for r in s['releases'] if r['tag_name'] == 'data')['id']; json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); code, out = run(sha='hhh888')
    ok('H. found as the latest release (even on a day the files are fresh), it is put right: the newest app build is the latest again', state()['latest'] == 2 and '::warning::' in out, [state()['latest'], out[-300:]])
    fix = [a for a in log() if a[:3] == ['api', '-X', 'PATCH'] and a[3] == 'repos/o/r/releases/2']
    ok('H. ... by telling GitHub that the app build is the latest, and never a test build', len(fix) == 1 and says(fix[0], 'make_latest=true'), [a for a in log() if '-X' in a])

    # ---- I. the folder lacks a file
    os.remove(os.path.join(D, NAMES[1])); open(LOG, 'w').close(); code, out = run(sha='iii999', hours=0)
    ok('I. with a file missing from the folder nothing on GitHub is touched', code != 0 and not writes(log()) and have() == sorted(NAMES), [code, writes(log())[:2], out[-200:]])

    # ---- J. the tag will not move
    files('j'); s = state(); s['fail_tag'] = 1; json.dump(s, open(SP, 'w')); open(LOG, 'w').close(); code, out = run(sha='jjj000', hours=0)
    ok('J. a tag that will not move is said, and the files are replaced all the same', code == 0 and have() == sorted(NAMES) and 'tag' in out.lower(), [code, out[-300:]])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('\n' + ('%d FAILED' % len(fails) if fails else 'export publish test: all passed')); sys.exit(1 if fails else 0)
