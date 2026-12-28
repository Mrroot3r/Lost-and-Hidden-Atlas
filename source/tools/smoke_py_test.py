#!/usr/bin/env python3
"""Offline checks of tools/smoke.py, the one command for the phone-size smoke test.  python3 tools/smoke_py_test.py
A research run used to work the steps out every time: which folder to serve, on which port, where Playwright is, which place id to give,
and how to stop the server again; and smoke.js prints forty lines that every later step of the run then carries (measured on county
research runs, December 28, 2026). Node and the browser are stood in for here, so this runs anywhere. Run it after changing smoke.py."""
import os, sys, json, tempfile, shutil, socket, urllib.request, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import smoke as S
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    if not cond: bad += 1; print('FAIL: ' + what + ('' if got is None else '  [' + str(got)[:500] + ']'))
def closed(port):
    s = socket.socket(); s.settimeout(0.5)
    try: return s.connect_ex(('127.0.0.1', port)) != 0
    finally: s.close()
def get(u):
    try: return urllib.request.urlopen(u, timeout=5).read().decode('utf-8', 'replace')
    except Exception as e: return 'ERR ' + str(e)

GOOD = json.dumps({'places': 28362, 'lineShapes': 9, 'oldMap': 2, 'sheetOpens': True, 'sheetCloses': True, 'place': 'Made-up Mill', 'leafOff': '4 of 4', 'lidar': '4 of 4', 'placeOk': True}, indent=1) + '\nno page errors\n'
BADP = json.dumps({'places': 28362, 'lineShapes': 9, 'oldMap': 2, 'sheetOpens': True, 'sheetCloses': True, 'place': '', 'leafOff': '0 of 4', 'lidar': '0 of 4', 'placeOk': False}, indent=1) + '\nno page errors\n'
ERRS = json.dumps({'places': 28362, 'lineShapes': 9, 'oldMap': 2, 'sheetOpens': True, 'sheetCloses': False}, indent=1) + '\nPAGE ERRORS:\nTypeError: x is not a function\n'

# ---- what it says of smoke.js's forty lines
t = S.summary(GOOD, 0, 'zz-made-up-mill')
ok('a pass is one line, with the place and the count', len(t) == 1 and t[0].startswith('SMOKE OK') and 'zz-made-up-mill' in t[0] and '28,362' in t[0], t)
t = S.summary(BADP, 1, 'zz-made-up-mill')
ok('a place that did not open is said by name, with what its tiles answered', t[0].startswith('SMOKE FAILED') and any('zz-made-up-mill' in l and '0 of 4' in l for l in t), t)
t = S.summary(ERRS, 1, None)
ok('page errors and a sheet that does not close are both said', any('TypeError' in l for l in t) and any('close' in l for l in t), t)
ok('output that is no result at all fails, and its last lines are shown', S.summary('Error: Cannot find module playwright\n', 1, None)[0].startswith('SMOKE FAILED') and any('Cannot find module' in l for l in S.summary('Error: Cannot find module playwright\n', 1, None)))
ok('a result that reads well but ended badly is still a failure', S.summary(GOOD, 1, None)[0].startswith('SMOKE FAILED'))

# ---- a made-up workspace and clone
T = tempfile.mkdtemp(prefix='smokepy-')
try:
    W = os.path.join(T, 'atlas'); R = os.path.join(T, 'clone')
    os.makedirs(os.path.join(W, 'tools')); os.makedirs(os.path.join(W, 'dist', 'web')); os.makedirs(os.path.join(W, 'research')); os.makedirs(os.path.join(R, 'source', 'tools')); os.makedirs(os.path.join(R, 'android-app', 'scripts')); os.makedirs(os.path.join(R, 'android-app', 'www'))
    open(os.path.join(W, 'dist', 'web', 'index.html'), 'w').write('<html>the web build</html>')
    open(os.path.join(R, 'android-app', 'www', 'index.html'), 'w').write('<html>the app copy</html>')
    open(os.path.join(W, '.repo'), 'w').write(R)
    old = "from data_b import N\nBATCH={'key':'old','label':'x','added':'2026-01-01 00:00'}\nPLACES=[\nN('zz-old-one','Old','Nowhere','alb','mill','standing',42.5,-73.9,'area','view','drive','','1890','a','b','c','d',[]),\n]\nPIN_NOTES={}\n"
    open(os.path.join(W, 'tools', 'data_old.py'), 'w').write(old); open(os.path.join(R, 'source', 'tools', 'data_old.py'), 'w').write(old)
    ok('with no new list in the workspace there is no place of its own to try', S.pick_id(W, R) is None)
    open(os.path.join(W, 'tools', 'data_new_abcd.py'), 'w').write(old.replace("'zz-old-one'", "'zz-new-one'").replace("'key':'old'", "'key':'new_abcd'") + "# N('zz-commented-out', ...)\n")
    ok('the place to try is the first of the workspace\'s own new list', S.pick_id(W, R) == 'zz-new-one', S.pick_id(W, R))

    def free():
        k = socket.socket(); k.bind(('127.0.0.1', 0)); q = k.getsockname()[1]; k.close(); return q
    PW, PA = free(), free()      # app_smoke.js looks for the web build at 8766, and smoke.py's own ports are 8766 and 8772; the long test holds both, so made-up ones here
    seen = []
    def runner(cmd, cwd, env):      # stands in for node: looks at what it was asked and whether the servers answer
        url = next((x for x in cmd if x.startswith('http://localhost:')), None)
        seen.append({'cmd': [os.path.basename(x) if os.sep in x else x for x in cmd], 'url': url, 'page': get(url + 'index.html') if url else None, 'web': get('http://localhost:%d/index.html' % PW) if any('app_smoke' in x for x in cmd) else None, 'cwd': cwd})
        if any('make-www' in x for x in cmd): return 0, 'www made'
        if any('-e' == x for x in cmd): return 0, ''
        return 0, GOOD
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=runner)
    out = b.getvalue(); web = [x for x in seen if any('smoke.js' in c for c in x['cmd'])]
    ok('one command: it checks the browser, starts a server on the build and runs smoke.js against it', rc == 0 and len(web) == 1 and web[0]['page'] == '<html>the web build</html>', seen)
    ok('with the workspace\'s own new place, unasked', web and 'zz-new-one' in web[0]['cmd'], web and web[0]['cmd'])
    ok('it prints a few lines, not forty', out.count('\n') <= 4 and 'SMOKE OK' in out and 'zz-new-one' in out, out)
    port = int(web[0]['url'].split(':')[2].strip('/')) if web else 0
    ok('the server it started is stopped again', port and closed(port), port)
    ok('the whole of what smoke.js said is kept in research/smoke.log', os.path.exists(os.path.join(W, 'research', 'smoke.log')) and '"lineShapes"' in open(os.path.join(W, 'research', 'smoke.log')).read())
    ok('a research run does not start the app\'s copy', not any('app_smoke' in c or 'make-www' in c for x in seen for c in x['cmd']))

    seen.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.run(W, R, ['zz-asked-for', '--app'], runner=runner, ports=(PW, PA))
    out = b.getvalue(); app = [x for x in seen if any('app_smoke' in c for c in x['cmd'])]; web = [x for x in seen if any(c == 'smoke.js' for c in x['cmd'])]
    ok('--app: the app\'s copy is made, and both servers are up while app_smoke.js runs', rc == 0 and any('make-www' in c for x in seen for c in x['cmd']) and len(app) == 1 and app[0]['page'] == '<html>the app copy</html>' and app[0]['web'] == '<html>the web build</html>', seen)
    ok('--app: the place asked for is the one tried, and both results are said', web and 'zz-asked-for' in web[0]['cmd'] and 'SMOKE OK' in out and 'APP SMOKE OK' in out and out.count('\n') <= 6, out)
    ok('--app: both servers are stopped again', closed(PW) and closed(PA))
    ok('the ports it uses by itself are the two app_smoke.js knows', S.PORTS == (8766, 8772))
    # a server somebody else left on the web port
    import subprocess, time
    other = os.path.join(T, 'other'); os.makedirs(other); open(os.path.join(other, 'index.html'), 'w').write('<html>another folder</html>')
    def serve(folder, port):
        q = subprocess.Popen([sys.executable, os.path.join(HERE, 'cors_server.py'), folder, str(port)])
        for _ in range(50):
            if not closed(port): break
            time.sleep(0.1)
        return q
    q = serve(other, PW)
    try:
        b = io.StringIO()
        with contextlib.redirect_stdout(b): rc = S.run(W, R, ['--app'], runner=runner, ports=(PW, PA))
        ok('--app with the web port held by a server of another folder: it stops with the port\'s number, and leaves that server alone', rc == 2 and str(PW) in b.getvalue() and not closed(PW) and get('http://localhost:%d/index.html' % PW) == '<html>another folder</html>', b.getvalue())
        seen.clear(); b = io.StringIO()
        with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=runner, ports=(PW, PA))
        web = [x for x in seen if any(c == 'smoke.js' for c in x['cmd'])]
        ok('without --app it takes another port and runs all the same', rc == 0 and web and web[0]['page'] == '<html>the web build</html>' and ':%d/' % PW not in web[0]['url'], (rc, web))
    finally: q.terminate(); q.wait()
    q = serve(os.path.join(W, 'dist', 'web'), PW)
    try:
        seen.clear(); b = io.StringIO()
        with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=runner, ports=(PW, PA))
        web = [x for x in seen if any(c == 'smoke.js' for c in x['cmd'])]
        ok('a server already serving this very build is used as it is, and left running', rc == 0 and web and ':%d/' % PW in web[0]['url'] and not closed(PW), (rc, web and web[0]['url']))
    finally: q.terminate(); q.wait()

    def failing(cmd, cwd, env):
        if any('-e' == x for x in cmd): return 0, ''
        return 1, BADP
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=failing)
    ok('a failed test gives a failing exit and says what failed', rc == 1 and 'SMOKE FAILED' in b.getvalue() and 'zz-new-one' in b.getvalue(), b.getvalue())

    def nobrowser(cmd, cwd, env):
        return (3, '') if any('-e' == x for x in cmd) else (0, GOOD)
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=nobrowser)
    ok('no browser: it says so in a few lines, with what to write in the pull request, and starts nothing', rc == 3 and 'pull request' in b.getvalue() and 'npx playwright install chromium' in b.getvalue() and b.getvalue().count('\n') <= 5, b.getvalue())

    shutil.rmtree(os.path.join(W, 'dist'))
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.run(W, R, [], runner=runner)
    ok('no build yet: it says which command makes one', rc == 2 and 'all.sh' in b.getvalue(), b.getvalue())
finally: shutil.rmtree(T, ignore_errors=True)
print('smoke.py test: %d checks %s' % (n, 'passed' if not bad else '(%d FAILED)' % bad)); sys.exit(1 if bad else 0)
