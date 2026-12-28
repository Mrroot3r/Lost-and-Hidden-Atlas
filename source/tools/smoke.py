#!/usr/bin/env python3
"""The phone-size smoke test in one command: it starts the test server itself, picks a place, runs the test and stops the server.

    python3 tools/smoke.py [place id] [--app]          (run it from the workspace, after  bash tools/all.sh  has built dist/web)

A research run needs no more than `python3 tools/smoke.py`: with no place id it tries the first place of the workspace's own new
list (a data_*.py the clone does not have yet), so that a new place's page and its map tiles are what gets tested.
  --app   also makes the Android app's copy of the page (android-app/www in the clone), serves it, and runs app_smoke.js. Only a
          change to the app needs it (MAINTAINING.md); a pull request of places does not.
It prints a line or two: SMOKE OK or SMOKE FAILED with what failed. Everything smoke.js said is kept in research/smoke.log.
Exit: 0 passed, 1 failed, 2 could not start (no build, or a port held by another server), 3 no browser in this session.

Before this (December 28, 2026) every run worked out which folder to serve and on which port, where Playwright was and which id to
give, and then carried smoke.js's forty lines on every later step. tools/smoke.js and tools/app_smoke.js are unchanged; GitHub's
check and the long test call them as before. Test: tools/smoke_py_test.py."""
import os, sys, re, json, glob, socket, subprocess, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PORTS = (8766, 8772)        # the web build and the app's copy: app_smoke.js looks for the web build at 8766
NO_BROWSER = ('SMOKE NOT RUN: this session has no Playwright or no browser it can start.\n'
              '  Try once:  npm i playwright && npx playwright install chromium   and run this again.\n'
              '  If that download is refused, do not look for another way in: say in the pull request that the smoke test was not run here.\n'
              '  GitHub\'s check runs the same test on every pull request.')


def _closed(port):
    s = socket.socket(); s.settimeout(0.5)
    try: return s.connect_ex(('127.0.0.1', port)) != 0
    finally: s.close()


def _free():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


def _serves(port, folder):
    """does whatever answers on this port serve this very folder? (its index.html, byte for byte)"""
    try: got = urllib.request.urlopen('http://localhost:%d/index.html' % port, timeout=5).read()
    except Exception: return False
    try: return got == open(os.path.join(folder, 'index.html'), 'rb').read()
    except Exception: return False


def _start(folder, port):
    q = subprocess.Popen([sys.executable, os.path.join(HERE, 'cors_server.py'), folder, str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(80):
        if not _closed(port): return q
        if q.poll() is not None: break
        time.sleep(0.1)
    try: q.terminate()
    except Exception: pass
    return None


def pick_id(W, repo):
    """the first place of the workspace's own new list: a tools/data_*.py the clone does not have (the newest, if there are several)"""
    new = [f for f in glob.glob(os.path.join(W, 'tools', 'data_*.py')) if not (repo and os.path.exists(os.path.join(repo, 'source', 'tools', os.path.basename(f))))] if repo else []
    for f in sorted(new, key=os.path.getmtime, reverse=True):
        m = re.search(r"^\s*N\(\s*['\"]([a-z0-9-]+)['\"]", open(f, encoding='utf-8').read(), re.M)
        if m: return m.group(1)
    return None


def summary(out, rc, pid, name='SMOKE'):
    """smoke.js's output in a line, or in a few when it failed"""
    r = None; m = re.search(r'^\{.*?^\}', out or '', re.M | re.S)
    if m:
        try: r = json.loads(m.group(0))
        except Exception: r = None
    errs = (out.split('PAGE ERRORS:', 1)[1].strip().split('\n') if 'PAGE ERRORS:' in (out or '') else [])
    if r is None:
        return [name + ' FAILED: the test gave no result. Its last lines:'] + ['  ' + l[:220] for l in (out or '').strip().split('\n')[-6:]]
    why = []
    if r.get('placeOk') is False: why.append('the place %s did not open with its tiles (leaf-off: %s; LiDAR: %s): is the id right, and was the site built after the list was written?' % (pid or '?', r.get('leafOff'), r.get('lidar')))
    if not (r.get('places') or 0) > 300: why.append('only %s places loaded' % r.get('places'))
    if not (r.get('lineShapes') or 0) > 3: why.append('the old rail lines did not draw')
    if not (r.get('oldMap') or 0) > 0: why.append('the old map did not load')
    if not r.get('sheetOpens'): why.append('the Map options sheet did not open')
    if not r.get('sheetCloses'): why.append('the Map options sheet did not close')
    if errs: why.append('errors on the page: ' + ' | '.join(e[:160] for e in errs[:4]))
    if rc == 0 and not why:
        return ['%s OK: %s%s places load, the lines, the old map and the sheets work, no page errors.' % (name, ('the place %s opens with its tiles; ' % pid) if pid and r.get('placeOk') else '', format(r.get('places') or 0, ','))]
    return [name + ' FAILED:'] + ['  ' + w for w in (why or ['the test ended with exit %s though its numbers read well' % rc])] + ['  (the whole of it: research/smoke.log)']


def _node(cmd, cwd, env):
    try:
        p = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=900)
        return p.returncode, p.stdout
    except FileNotFoundError: return 3, 'node is not installed'
    except subprocess.TimeoutExpired as e: return 1, (e.stdout or '') + '\nTIMED OUT after 15 minutes'


def run(W, repo, argv, runner=_node, ports=PORTS):
    app = '--app' in argv; ids = [x for x in argv if not x.startswith('--')]
    web = os.path.join(W, 'dist', 'web')
    if not os.path.exists(os.path.join(web, 'index.html')):
        print('SMOKE NOT RUN: there is no build at dist/web. Make one first:  bash tools/all.sh'); return 2
    env = dict(os.environ); env['NODE_PATH'] = os.pathsep.join([x for x in [env.get('NODE_PATH', ''), os.path.join(repo or W, 'node_modules'), os.path.join(W, 'node_modules'), '/opt/npm-tools/node_modules'] if x])
    rc, _ = runner(['node', '-e', "require('playwright').chromium.launch().then(b=>b.close()).then(()=>process.exit(0),()=>process.exit(3))"], W, env)
    if rc != 0: print(NO_BROWSER); return 3
    pid = ids[0] if ids else pick_id(W, repo)
    started = []; log = []
    try:
        wp = ports[0]
        if not _closed(wp) and not _serves(wp, web):
            if app:
                print('SMOKE NOT RUN: port %d is held by a server of another folder, and app_smoke.js looks for this build there. Stop that server (it is not stopped for you) and run this again.' % wp); return 2
            wp = _free()
        if _closed(wp):
            q = _start(web, wp)
            if not q: print('SMOKE NOT RUN: the test server would not start on port %d.' % wp); return 2
            started.append(q)
        rc, out = runner(['node', os.path.join(HERE, 'smoke.js'), 'http://localhost:%d/' % wp] + ([pid] if pid else []), W, env)
        log.append(out); lines = summary(out, rc, pid); print('\n'.join(lines)); bad = not lines[0].startswith('SMOKE OK')
        if app:
            if not repo or not os.path.isdir(os.path.join(repo, 'android-app')):
                print('APP SMOKE NOT RUN: the clone (and its android-app folder) was not found from here: set REPO=<clone>.'); return 2
            rc2, out2 = runner(['node', os.path.join('scripts', 'make-www.js'), web], os.path.join(repo, 'android-app'), env)
            log.append(out2)
            if rc2 != 0: print('APP SMOKE NOT RUN: the app\'s copy of the page could not be made:\n  ' + '\n  '.join((out2 or '').strip().split('\n')[-4:])); return 1
            www = os.path.join(repo, 'android-app', 'www'); ap = ports[1]
            if not _closed(ap) and not _serves(ap, www):
                print('APP SMOKE NOT RUN: port %d is held by a server of another folder. Stop that server (it is not stopped for you) and run this again.' % ap); return 2
            if _closed(ap):
                q = _start(www, ap)
                if not q: print('APP SMOKE NOT RUN: the test server would not start on port %d.' % ap); return 2
                started.append(q)
            rc3, out3 = runner(['node', os.path.join(HERE, 'app_smoke.js'), 'http://localhost:%d/' % ap], repo, env)
            log.append(out3); fails = [l for l in (out3 or '').split('\n') if l.startswith('FAIL')]
            if rc3 == 0 and not fails: print('APP SMOKE OK: %d checks of the page inside the app passed.' % len([l for l in (out3 or '').split('\n') if l.startswith('ok')]))
            else: print('APP SMOKE FAILED:\n  ' + '\n  '.join((fails or (out3 or '').strip().split('\n')[-5:])[:8])[:1200]); bad = True
        return 1 if bad else 0
    finally:
        for q in started:
            try: q.terminate(); q.wait(timeout=5)
            except Exception: pass
        try:
            os.makedirs(os.path.join(W, 'research'), exist_ok=True)
            open(os.path.join(W, 'research', 'smoke.log'), 'w', encoding='utf-8').write('\n\n=====\n\n'.join(x or '' for x in log))
        except Exception: pass


if __name__ == '__main__':
    if '-h' in sys.argv or '--help' in sys.argv: sys.exit(__doc__)
    W = os.path.dirname(HERE)
    repo = next((c for c in ([open(os.path.join(W, '.repo')).read().strip()] if os.path.exists(os.path.join(W, '.repo')) else []) + [os.environ.get('REPO', ''), '/home/claude/lost-and-hidden-atlas', os.path.join(W, '..', 'lost-and-hidden-atlas')] if c and os.path.isdir(os.path.join(c, 'source'))), None)
    sys.exit(run(W, repo, sys.argv[1:]))
