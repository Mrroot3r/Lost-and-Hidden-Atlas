#!/usr/bin/env python3
"""Checks that the hosted page no longer holds the places: they are in a file beside it, data/sites.js (tools/make.py).

The owner, January 2, 2027, of a second sooner on a phone for every page opened: "Man, a second sooner is pretty good. I think
we should do that. Like, old app versions were mostly just me testing." Until then the page was 15 MB of which all but a
quarter of a megabyte was the list of places: the browser could show nothing, and fetch nothing else, until it had read it all.
Now the page is the page, and the places come beside it, at the same time as the app and the map library.

What must hold:
  - The page is small and holds no place; its d-sites block is empty and the script after it is data/sites.js, with the build's
    stamp in its address, before the base data and the app.
  - data/sites.js is one statement that fills the block, is a script a browser can run, and holds every place of the build.
  - version.json gives the build's stamp as "stamp" and the way the places are given out as "form"; "v" and "w" stay at "0",
    so an Android app built before this, which would look for the places in the page, sees nothing newer and keeps what it has.
  - The copy kept on the device for a visit with no signal includes the file (sw.js), and the Android app's start-up script
    takes newer places from it (boot.js).
The page in a browser is tools/sitesfile_test.js; the app taking newer places is tools/app_parts.js.

    python3 tools/sitesfile_test.py          (after a build: reads dist/web)
"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
W = os.environ.get('ATLAS', '/home/claude/atlas').rstrip('/'); WEB = os.path.join(W, 'dist', 'web')
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:300],)))
    if not cond: fails.append(what)
try: import sitesjs
except ImportError: sitesjs = None
ok('(tools/sitesjs.py, which reads and writes the file, is there)', sitesjs is not None)
if sitesjs:
    hard = '{"a":"q\\"uote \\\\ back \u2028 and \u2029 </script> <!-- `tick` ${x} \\n"}'
    w = sitesjs.wrap(hard)
    ok('the file is one statement that fills the block, and the text comes back out of it unchanged', w.startswith('document.getElementById("d-sites").textContent="') and w.endswith('";\n') and sitesjs.unwrap(w) == hard, w[:90])
    ok('the two marks an old WebView takes for the end of a line are written as escapes', '\u2028' not in w and '\u2029' not in w and '\\u2028' in w)
    try: sitesjs.unwrap('var x=1;'); bad = False
    except ValueError: bad = True
    ok('anything else is refused, not read as data', bad)
    with tempfile.TemporaryDirectory() as t:
        open(os.path.join(t, 'index.html'), 'w').write('<p>x</p><script type="application/json" id="d-sites">{"v":"7","sites":[{"id":"a<\\/b"}]}</script>')
        old = sitesjs.read(t)
        ok('a page built before this, which holds its places itself, is still read', old.get('v') == '7' and old['sites'][0]['id'] == 'a</b', old)
        json.dump({'v': '7'}, open(os.path.join(t, 'version.json'), 'w')); s1 = sitesjs.stamp(t)
        json.dump({'v': '0', 'w': '8'}, open(os.path.join(t, 'version.json'), 'w')); s2 = sitesjs.stamp(t)
        json.dump({'v': '0', 'w': '0', 'form': 3, 'stamp': '9'}, open(os.path.join(t, 'version.json'), 'w')); s3 = sitesjs.stamp(t)
        ok('the build\'s stamp is read from version.json as it is now and as it was', [s1, s2, s3] == ['7', '8', '9'], [s1, s2, s3])
page = open(os.path.join(WEB, 'index.html'), encoding='utf-8').read()
size = len(page.encode('utf-8'))
ok('the page is under 1.5 MB (it was 15 MB with the list of places in it)', size < 1.5e6, '%.1f MB' % (size / 1e6))
m = re.search(r'<script type="application/json" id="d-sites"></script>\n<script src="data/sites\.js\?v=(\d+)"></script>\n', page)
ok('its d-sites block is empty and the script after it is data/sites.js with the build\'s stamp', bool(m), re.findall(r'<script[^>]{0,80}>', page)[-6:])
V = m.group(1) if m else ''
at = [page.find(x) for x in ('<script src="leaflet.js', '<script type="application/json" id="d-sites">', '<script src="data/sites.js', '<script type="application/json" id="d-base">', '<script src="app.js?v=' + V)]
ok('in order: the map library, the places, the base data, the app', all(a >= 0 for a in at) and at == sorted(at), at)
pre = re.findall(r'<link rel="preload" as="script" href="([^"]+)">', page[:2000]); tags = re.findall(r'<script src="([^"]+)"></script>', page)
ok('the page asks for its three scripts from its first lines, each by the very address its script tag uses', len(pre) == 3 and sorted(pre) == sorted(tags) and page.find('rel="preload"') < page.find('<style'), [pre, tags])
f = os.path.join(WEB, 'data', 'sites.js'); js = open(f, encoding='utf-8').read() if os.path.exists(f) else ''
ok('data/sites.js is there, and is the one statement', js.startswith('document.getElementById("d-sites").textContent="') and js.endswith('";\n') and js.count('\n') == 1, js[:80])
D = {}
try: D = json.loads(sitesjs.unwrap(js))
except Exception as e: print('     ', str(e)[:200])
built = {s['id'] for s in json.load(open(os.path.join(W, 'build', 'sites.json'), encoding='utf-8'))}
ok('it holds every place of the build, the table of write-up files, and the build\'s stamp', len(D.get('sites', [])) == len(built) > 1000 and {s['id'] for s in D.get('sites', [])} == built and len(D.get('pb', '')) == 2048 and D.get('v') == V != '', [len(D.get('sites', [])), len(built), D.get('v'), V])
r = subprocess.run(['node', '--check', f], capture_output=True, text=True) if js else None
ok('a browser can run it: it is a script with nothing wrong in it', bool(r) and r.returncode == 0 and '\u2028' not in js and '\u2029' not in js, (r.stderr[-200:] if r else ''))
ok('it is under 50 MB (GitHub warns at 50 and refuses at 100)', 1e6 < len(js.encode('utf-8')) < 50e6, '%.1f MB' % (len(js.encode('utf-8')) / 1e6))
ver = json.load(open(os.path.join(WEB, 'version.json')))
ok('version.json gives the build\'s stamp as "stamp" and the way the places are given out as "form" 3', ver.get('stamp') == V != '' and ver.get('form') == 3, ver)
ok('... and keeps "v" and "w" at "0", so an app built before this sees nothing newer and keeps the places it has', ver.get('v') == '0' and ver.get('w') == '0', ver)
sw = open(os.path.join(WEB, 'sw.js'), encoding='utf-8').read()
ok('the copy kept on the device for a visit with no signal includes the file (sw.js)', re.search(r"addAll\(\[[^\]]*'data/sites\.js\?v='\+V[^\]]*\]\)", sw) is not None and ("const V='%s'" % V) in sw, re.findall(r'addAll\([^)]*\)', sw))
boot = open(os.path.join(WEB, 'boot.js'), encoding='utf-8').read()
ok('the Android app takes newer places from the file, and only from a site that gives them out this way (boot.js)', "'data/sites.js" in boot and 'ver.form' in boot and 'ver.stamp' in boot and "get(b+'index.html')" not in boot, [x in boot for x in ("'data/sites.js", 'ver.form', 'ver.stamp')])
print('\n' + ('%d FAILED' % len(fails) if fails else 'sites file test: all passed')); sys.exit(1 if fails else 0)
