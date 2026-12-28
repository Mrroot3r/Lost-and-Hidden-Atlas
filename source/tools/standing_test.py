#!/usr/bin/env python3
"""Offline checks of tools/standing.py, the "does it still stand?" sheet.  python3 tools/standing_test.py
A research run used to fetch and look at one aerial a point, up to forty steps for one county (measured December 28, 2026). The sheet
puts the newest dated picture of up to twelve points on one page. The map services are stood in for here. Run it after changing
standing.py."""
import os, sys, io, re, json, tempfile, shutil, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
import standing as S
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    if not cond: bad += 1; print('FAIL: ' + what + ('' if got is None else '  [' + str(got)[:500] + ']'))

# ---- the points asked for
SITES = {'old-mill-x': {'id': 'old-mill-x', 'name': 'Old Mill', 'town': 'Xtown', 'lat': 42.5, 'lon': -73.5}}
P, errs = S.parse(['old-mill-x', 'Smith barn@42.61234,-73.71234', '42.7,-73.8', 'First Church, Ytown@42.8,-73.9'], SITES)
ok('a point is a place of the Atlas by its id, a label with a position, or a bare position', errs == [] and [(p[0], round(p[1], 4), round(p[2], 4)) for p in P] == [('Old Mill, Xtown', 42.5, -73.5), ('Smith barn', 42.6123, -73.7123), ('42.70000,-73.80000', 42.7, -73.8), ('First Church, Ytown', 42.8, -73.9)], (P, errs))
P2, e2 = S.parse(['no-such-place', 'x@91,10', 'y@abc'], SITES)
ok('what is no point is said by name and not guessed at', P2 == [] and len(e2) == 3 and 'no-such-place' in e2[0], e2)
T = tempfile.mkdtemp(prefix='standing-')
try:
    f = os.path.join(T, 'pts.txt'); open(f, 'w').write('# a county\'s candidates\n42.1,-73.1 Jones House, Ztown\nBrick Store@42.2,-73.2\n\n42.3,-73.3\tDepot\n')
    P3, e3 = S.parse(['--file', f], SITES)
    ok('a file gives one point a line: the position and then the name, or name@position', e3 == [] and [p[0] for p in P3] == ['Jones House, Ztown', 'Brick Store', 'Depot'] and abs(P3[2][1] - 42.3) < 1e-9, (P3, e3))

    # ---- the date of the newest picture
    ID = {'results': [{'attributes': {'DATE (YYYYMMDD)': '20140612', 'RESOLUTION (M)': '1', 'SOURCE': 'USDA', 'MinMapLevel': '12', 'MaxMapLevel': '16'}},
                      {'attributes': {'DATE (YYYYMMDD)': '20250930', 'RESOLUTION (M)': '0.34', 'SOURCE': 'Vantor', 'MinMapLevel': '17', 'MaxMapLevel': '19'}}]}
    ok('the date is the one for the zoom the picture is drawn at, not the first the service names', S.esri_date(ID, 19) == ('2025-09-30', 'Vantor 0.34 m') and S.esri_date(ID, 14) == ('2014-06-12', 'USDA 1 m'), (S.esri_date(ID, 19), S.esri_date(ID, 14)))
    ok('no date on record gives none, never a guess', S.esri_date({'results': []}, 19) == (None, '') and S.esri_date({'results': [{'attributes': {'DATE (YYYYMMDD)': 'Null', 'MinMapLevel': '1', 'MaxMapLevel': '23'}}]}, 19)[0] is None and S.esri_date({'error': {}}, 19) == (None, ''))

    # ---- older pictures: the releases of Esri's archive in which this spot changed
    CFG = {'900': {'itemTitle': 'World Imagery (Wayback 2026-12-17)'}, '800': {'itemTitle': 'World Imagery (Wayback 2026-02-26)'}, '700': {'itemTitle': 'World Imagery (Wayback 2024-11-18)'},
           '600': {'itemTitle': 'World Imagery (Wayback 2023-06-13)'}, '500': {'itemTitle': 'World Imagery (Wayback 2020-07-01)'}, '10': {'itemTitle': 'World Imagery (Wayback 2014-02-20)'}}
    SEL = {900: 800, 700: 700, 600: 500, 10: 10}      # asked at a release, the archive names the release this spot last changed in
    asked = []
    def tilemap(rel, z, y, x):
        asked.append(rel); return {'data': [1], 'select': [SEL[rel]]} if rel in SEL else {'data': [0]}
    ch = S.changes(CFG, 19, 1, 1, tilemap)
    ok('it walks back through the releases in which the spot changed, newest first', ch == [(800, '2026-02-26'), (700, '2024-11-18'), (500, '2020-07-01'), (10, '2014-02-20')] and asked == [900, 700, 600, 10], (ch, asked))
    ok('a spot the archive has no tile for gives no older pictures', S.changes(CFG, 19, 1, 1, lambda *a: {'data': [0]}) == [])

    # ---- the sheet
    calls = []
    def frame(tpl, la, lo, half, px):
        calls.append((tpl, round(la, 4), round(lo, 4), half, px))
        if abs(la - 42.99) < 1e-6: raise ValueError('no tiles')
        return Image.new('RGB', (px, px), (40 + int(la * 10) % 100, 90, 60))
    def ident(la, lo, z): return ID if la < 42.95 else {'results': []}
    S.FRAME, S.IDENTIFY, S.TILEMAP, S.CONFIG = frame, ident, tilemap, (lambda: CFG)
    S.STATE_INFO = lambda la, lo: None      # no state flight, until the checks of one below
    os.makedirs(os.path.join(T, 'research'))
    pts = [('Place %d' % i, 42.0 + i * 0.01, -73.0 - i * 0.01) for i in range(1, 6)]
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run(pts, T, older=0)
    out = b.getvalue()
    ok('five points make ONE sheet, a picture file in research/', rc == 0 and len(sheets) == 1 and os.path.exists(sheets[0]) and sheets[0].startswith(os.path.join(T, 'research', 'standing_')) and sheets[0].endswith('.jpg'), sheets)
    im = Image.open(sheets[0]) if sheets else None
    ok('the sheet is one page a reader can take in: no wider than 1,400 pixels, a square a point with its caption under it', im is not None and im.size[0] <= 1400 and im.size[1] >= 2 * 300, im and im.size)
    ok('one frame a point is asked for, a 120 m square by itself', len(calls) == 5 and all(c[3] == 60 for c in calls), calls[:2])
    ok('it prints one line a point with its date and whose picture it is, and the sheet\'s path: nothing more', all(('Place %d' % i) in out for i in range(1, 6)) and out.count('2025-09-30') == 5 and 'Vantor' in out and sheets[0].replace(T + os.sep, '') in out and out.count('\n') <= 5 + 4, out)
    ok('it says the date is the day the picture was taken', 'taken' in out)

    calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run([('Place %d' % i, 42.0 + i * 0.01, -73.0 - i * 0.01) for i in range(1, 14)], T, older=0)
    ok('thirteen points make two sheets: twelve to a sheet', rc == 0 and len(sheets) == 2 and len(calls) == 13, sheets)

    calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run(pts[:2], T, older=2)
    out = b.getvalue()
    ok('--older 2: three frames a point, the newest and the two releases before it in which the spot changed', len(calls) == 6 and sum('/700/' in c[0] for c in calls) == 2 and sum('/500/' in c[0] for c in calls) == 2 and not any('/800/' in c[0] for c in calls), [c[0][-40:] for c in calls])
    ok('--older: each older picture is given by its release date, and said to be taken before it', out.count('2024-11-18') == 2 and out.count('2020-07-01') == 2 and 'before' in out, out)
    ok('--older: one row a point', len(sheets) == 1 and Image.open(sheets[0]).size[0] <= 1400)

    calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run([('Gone astray', 42.99, -73.5), ('No date here', 42.96, -73.5)], T, older=0)
    out = b.getvalue()
    ok('a picture that could not be fetched is said to be NO LOOK, by name, and the run ends with a failing exit', rc == 1 and re.search(r'Gone astray[^\n]*NO PICTURE', out) is not None and 'not a look' in out.lower(), out)
    ok('a picture with no date on record is drawn and said to have none', re.search(r'No date here[^\n]*no date', out, re.I) is not None, out)

    # ---- a state's own flight that is newer than Esri's picture (Altoona, Pennsylvania: Esri's is of 2015, the state's of 2021 to 2023)
    OLD = {'results': [{'attributes': {'DATE (YYYYMMDD)': '20150412', 'RESOLUTION (M)': '0.5', 'SOURCE': 'Vantor', 'MinMapLevel': '12', 'MaxMapLevel': '19'}}]}
    ok('a flight\'s years are read from its label: the last one counts', S.flight_years('Pennsylvania leaf-off aerial, 2021-23') == ('2021-23', 2023) and S.flight_years('Rhode Island aerial, March 2026') == ('2026', 2026) and S.flight_years('New York leaf-off aerial') is None and S.flight_years('New Hampshire aerial, spring 2021-22') == ('2021-22', 2022))
    S.IDENTIFY = lambda la, lo, z: OLD if la < 42.5 else ID
    S.STATE_INFO = lambda la, lo: ('Pennsylvania leaf-off aerial, 2021-23', '2021-23', 2023)
    st_calls = []
    def state_frame(la, lo, half, px):
        st_calls.append(round(la, 4)); return Image.new('RGB', (px, px), (10, 120, 10)), 'Pennsylvania leaf-off aerial, 2021-23'
    S.STATE_FRAME = state_frame
    calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run([('Old picture town', 42.1, -73.1), ('New picture town', 42.6, -73.1)], T, older=0)
    out = b.getvalue()
    ok('where the state\'s own flight is newer than Esri\'s picture, the state\'s is the one shown, with its years and Esri\'s date beside it', rc == 0 and st_calls == [42.1] and re.search(r'Old picture town[^\n]*2021-23[^\n]*Pennsylvania[^\n]*2015-04-12', out) is not None, out)
    ok('and where Esri\'s is the newer, Esri\'s is shown and the state\'s is not fetched', re.search(r'New picture town[^\n]*2025-09-30', out) is not None and len(calls) == 1 and abs(calls[0][1] - 42.6) < 1e-6, (out, calls))
    st_calls.clear(); calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run([('Old picture town', 42.1, -73.1)], T, older=1)
    ok('--older with a state flight shown: the first older picture is Esri\'s own, by its real date', '2015-04-12' in b.getvalue() and len(calls) == 1 and '/tile/%d' in calls[0][0] and 'wayback' not in calls[0][0], (b.getvalue(), calls))
    def falls_through(la, lo, half, px): return Image.new('RGB', (px, px), (9, 9, 9)), 'Esri satellite (leaves may be on)'
    S.STATE_FRAME = falls_through; calls.clear(); b = io.StringIO()
    with contextlib.redirect_stdout(b): rc, sheets = S.run([('Old picture town', 42.1, -73.1)], T, older=0)
    ok('a state flight that did not come (the service fell back to another picture) is not passed off as the state\'s: Esri\'s is shown with its own date', re.search(r'Old picture town  2015-04-12', b.getvalue()) is not None and '2021-23' not in b.getvalue() and len(calls) == 1, b.getvalue())
    ok('a picture more than five years old is said to be old', re.search(r'Old picture town[^\n]*OLD', b.getvalue()) is not None, b.getvalue())
    S.IDENTIFY = ident; S.STATE_INFO = lambda la, lo: None

    # ---- as typed
    S.SITES_FILE = os.path.join(T, 'sites.json'); json.dump(list(SITES.values()), open(S.SITES_FILE, 'w'))
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.main(['old-mill-x', 'Smith barn@42.61234,-73.71234', '--older', '1', '--root', T])
    ok('the command takes ids and positions together, with --older', rc == 0 and 'Old Mill, Xtown' in b.getvalue() and 'Smith barn' in b.getvalue(), b.getvalue())
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.main(['--root', T])
    ok('with nothing asked it says how it is used', rc == 2 and 'standing.py' in b.getvalue() and '--older' in b.getvalue())
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = S.main(['no-such-place', '--root', T])
    ok('a point it cannot read stops it before anything is fetched', rc == 2 and 'no-such-place' in b.getvalue())
finally: shutil.rmtree(T, ignore_errors=True)
print('standing test: %d checks %s' % (n, 'passed' if not bad else '(%d FAILED)' % bad)); sys.exit(1 if bad else 0)
