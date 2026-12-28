#!/usr/bin/env python3
"""Does it still stand? The newest dated aerial of many points on one sheet.

    python3 tools/standing.py <point> [<point> ...] [--file points.txt] [--older N] [--half 60]

  a point      a place id of the Atlas, or  "Smith barn, Ytown@42.61234,-73.71234",  or a bare  42.61234,-73.71234
  --file F     one point a line: the position and then the name ("42.1,-73.1 Jones House"), or name@position
  --older N    also the N pictures before the newest (1 to 3), from the releases of Esri's archive in which that spot changed:
               one row a point, the newest on the left. Use it when the newest picture leaves a doubt, or to see roughly when
               something went.
  --half M     half the side of each square in metres (60: a square of 120 m with a 40 m ring at the point)

Twelve points go on a sheet (research/standing_<letters>_<n>.jpg); LOOK at the sheet. It prints one line a point: the day its
picture was taken, from Esri's own record for that spot at that zoom, and whose picture it is. An older picture is given by the
date of the release it came out in, and was taken before that day.

Before this (December 28, 2026) a research run fetched and looked at one aerial a point, up to forty steps for one county, and each
picture was carried on every later step. What the sheet can tell you is standing or gone on the day of the picture, no more: it is
never a source for a date, and a place written up as gone still needs a source that says so. A square that could not be fetched is
NOT a look. For a pin already written, the pin check (tools/pincheck.py) is still the check of where the pin sits.
Test: tools/standing_test.py."""
import os, sys, re, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)

UA = {'User-Agent': 'lost-hidden-atlas-research/1.0'}
LIVE = 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/%d/%d/%d'
IDENT = 'https://services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/identify'
WAYBACK = 'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/{rel}/%d/%d/%d'
WB_MAP = 'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/MapServer/tilemap/%d/%d/%d/%d'
WB_CFG = 'https://s3-us-west-2.amazonaws.com/config.maptiles.arcgis.com/waybackconfig.json'
PX = 320; PER_SHEET = 12; COLS = 4; ZMAX = 19
SITES_FILE = None        # build/sites.json of the workspace, unless a test names another


def _frame(tpl, la, lo, half, px):
    import ortho
    return ortho.tiles(tpl, la, lo, half, px, zmax=ZMAX)


def _identify(la, lo, z):
    import requests
    d = 0.0004
    return requests.get(IDENT, params={'geometry': '%f,%f' % (lo, la), 'geometryType': 'esriGeometryPoint', 'sr': 4326, 'layers': 'all', 'tolerance': 1, 'mapExtent': '%f,%f,%f,%f' % (lo - d, la - d, lo + d, la + d),
                                       'imageDisplay': '400,400,96', 'returnGeometry': 'false', 'f': 'json'}, headers=UA, timeout=30).json()


def _tilemap(rel, z, y, x):
    import requests
    return requests.get(WB_MAP % (rel, z, y, x), headers=UA, timeout=30).json()


def _config():
    import requests
    return requests.get(WB_CFG, headers=UA, timeout=40).json()


def flight_years(label):
    """('2021-23', 2023) from a state flight's label, or None when the label names no year (the last year is the one that counts)"""
    m = re.search(r'\b(20\d\d)(?:\s*-\s*(\d{2,4}))?\b', label or '')
    if not m: return None
    y2 = m.group(2); last = int(m.group(1)) if not y2 else (int(y2) if len(y2) == 4 else int(m.group(1)[:2] + y2))
    return m.group(0), last


def _state_info(la, lo):
    """(label, its years, the last year) of the state's own flight at this point, where one is wired in and its label names a year"""
    import ortho
    label = ortho.which(la, lo); fy = flight_years(label)
    return (label, fy[0], fy[1]) if fy and label != ortho.ESRI_LABEL else None


def _state_frame(la, lo, half, px):
    import ortho
    return ortho.ortho(la, lo, half, px)        # (picture, the label of what actually came: it falls back to Esri where the state's is blank)


FRAME, IDENTIFY, TILEMAP, CONFIG = _frame, _identify, _tilemap, _config        # the ways out to the network: a test puts its own here
STATE_INFO, STATE_FRAME = _state_info, _state_frame
OLD_AFTER = 5        # years: a newest picture older than this is said to be old


def zoom(la, half, px):
    """the zoom ortho.tiles() draws a frame of this size at (the date asked of Esri must be the date for that zoom)"""
    want = 2 * (half / math.cos(math.radians(la))) / px
    return max(0, min(ZMAX, int(round(math.log2(2 * 20037508.34 / 256 / want)))))


def tile_of(la, lo, z):
    n = 2 ** z
    return int((lo + 180) / 360 * n), int((1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * n)


def _pos(t):
    m = re.fullmatch(r'\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*', t or '')
    if not m: return None
    la, lo = float(m.group(1)), float(m.group(2))
    return (la, lo) if -90 <= la <= 90 and -180 <= lo <= 180 else None


def _one(tok, sites):
    """(label, lat, lon) for one point as typed, or a line saying why it is none"""
    t = tok.strip()
    if '@' in t:
        label, _, pos = t.rpartition('@'); p = _pos(pos)
        return (label.strip() or pos.strip(), p[0], p[1]) if p else '%s: "%s" is no position (give lat,lon in degrees: 42.61234,-73.71234)' % (t, pos)
    p = _pos(t)
    if p: return ('%.5f,%.5f' % p, p[0], p[1])
    m = re.match(r'\s*(-?\d+(?:\.\d+)?\s*,\s*-?\d+(?:\.\d+)?)[\s;|]+(.+)$', t)        # a file's line: the position, then the name
    if m and _pos(m.group(1)): p = _pos(m.group(1)); return (m.group(2).strip(), p[0], p[1])
    s = sites.get(t)
    if s: return ('%s, %s' % (s.get('name', t), s.get('town', '')) if s.get('town') else s.get('name', t), float(s['lat']), float(s['lon']))
    return '%s: not a place id of the Atlas, and not name@lat,lon' % t


def parse(args, sites):
    """([(label, lat, lon)], [what could not be read]) from the points typed and the lines of any --file"""
    toks = []; i = 0
    while i < len(args):
        if args[i] == '--file' and i + 1 < len(args):
            try: toks += [l.strip() for l in open(args[i + 1], encoding='utf-8') if l.strip() and not l.strip().startswith('#')]
            except OSError as e: toks.append('@@' + str(e))
            i += 2
        else: toks.append(args[i]); i += 1
    pts = []; errs = []
    for t in toks:
        r = ('could not read the file: ' + t[2:]) if t.startswith('@@') else _one(t, sites)
        (errs if isinstance(r, str) else pts).append(r)
    return pts, errs


def esri_date(j, z):
    """(the day the picture at this zoom was taken as YYYY-MM-DD, 'whose and how fine'), or (None, '') when the record has none"""
    res = [r.get('attributes') or {} for r in ((j or {}).get('results') or [])]
    def lvl(a, k, d):
        try: return int(a.get(k))
        except Exception: return d
    here = [a for a in res if lvl(a, 'MinMapLevel', 0) <= z <= lvl(a, 'MaxMapLevel', 99)] or res
    for a in here:
        d = re.fullmatch(r'(\d{4})(\d{2})(\d{2})', str(a.get('DATE (YYYYMMDD)') or '').strip())
        if not d:
            m = re.fullmatch(r'(\d{1,2})/(\d{1,2})/(\d{4})', str(a.get('SRC_DATE2') or '').strip())
            d = re.fullmatch(r'(\d{4})(\d{2})(\d{2})', '%s%02d%02d' % (m.group(3), int(m.group(1)), int(m.group(2)))) if m else None
        if d:
            r = str(a.get('RESOLUTION (M)') or '').strip()
            return '%s-%s-%s' % d.groups(), (str(a.get('SOURCE') or a.get('SOURCE_INFO') or '').strip() + ((' ' + r + ' m') if re.fullmatch(r'[\d.]+', r) else '')).strip()
    return None, ''


def changes(cfg, z, y, x, tilemap):
    """[(release number, its date)], newest first: the releases of Esri's archive in which this spot's picture changed. The first is
    the picture shown today. Asked at any release, the archive names the release the tile last changed in; the walk goes on from
    the release before that one."""
    rel = sorted(((int(k), m.group(1)) for k, v in (cfg or {}).items() for m in [re.search(r'(\d{4}-\d{2}-\d{2})', v.get('itemTitle', ''))] if m), key=lambda t: t[1], reverse=True)
    when = dict(rel); out = []; r = rel[0][0] if rel else None
    while r is not None and len(out) < 60:
        j = tilemap(r, z, y, x) or {}
        if not (j.get('data') or [0])[0]: break
        sel = int((j.get('select') or [r])[0])
        if sel not in when: break
        out.append((sel, when[sel]))
        older = [k for k, d in rel if d < when[sel]]
        r = older[0] if older else None
    return out


def _look(pt, older, half, cfg):
    """one point: [(picture or None, first caption line, second caption line)], its printed line, and whether the newest is missing.
    The newest picture is Esri's, by the day it was taken; or the state's own flight where that is the newer (Altoona, Pennsylvania:
    Esri's picture is of 2015, the state's flight of 2021 to 2023). A flight is known by its years, not by a day."""
    import datetime
    label, la, lo = pt; z = zoom(la, half, PX); tiles = []; this_year = datetime.datetime.now(datetime.timezone.utc).year
    try: day, who = esri_date(IDENTIFY(la, lo, z), z)
    except Exception: day, who = None, ''
    esri_cap = (day or 'no date on record', who); esri_txt = ('%s (%s)' % (day, who) if who else day) if day else 'no date on record for this picture'
    state = None
    try: si = STATE_INFO(la, lo)
    except Exception: si = None
    if si and (day is None or si[2] > int(day[:4])):
        try:
            sim, came = STATE_FRAME(la, lo, half, PX)
            if came == si[0]: state = sim        # what came is the state's flight, not a fall-back
        except Exception: state = None
    def esri_frame():
        try: return FRAME(LIVE, la, lo, half, PX)
        except Exception: return None
    if state is not None:
        tiles.append((state, si[1], si[0])); newest_year = si[2]; miss = False
        line = '%s  %s (%s: the state\'s own flight, known by its years; Esri\'s picture here is %s)' % (label, si[1], si[0], ('of ' + day) if day else 'undated')
    else:
        im = esri_frame(); miss = im is None; newest_year = int(day[:4]) if day else None
        if miss: tiles.append((None, 'NO PICTURE', '')); line = '%s  NO PICTURE (it could not be fetched): not a look, ask again' % label
        else: tiles.append((im,) + esri_cap); line = '%s  %s' % (label, esri_txt)
    if not miss and newest_year and this_year - newest_year > OLD_AFTER: line += '  OLD: %d years. It says nothing of the years since; look for a newer source before writing "standing"' % (this_year - newest_year)
    if older and cfg:
        got = []; left = older
        if state is not None:        # the first older picture is then Esri's own, by its real date
            im = esri_frame(); tiles.append((im,) + esri_cap if im is not None else (None, 'NO PICTURE', '')); got.append(day or 'Esri\'s, undated'); left -= 1
        try: ch = changes(cfg, z, tile_of(la, lo, z)[1], tile_of(la, lo, z)[0], TILEMAP)[1:1 + left] if left > 0 else []
        except Exception: ch = []
        for rel, d in ch:
            try: tiles.append((FRAME(WAYBACK.replace('{rel}', str(rel)), la, lo, half, PX), 'release of ' + d, 'taken before it')); got.append('the release of ' + d)
            except Exception: tiles.append((None, 'NO PICTURE', 'release of ' + d))
        line += ('; before it: ' + ', '.join(got)) if got else '; no older picture in the archive'
    return tiles, line, miss


def _sheet(rows, cols, path):
    """rows: [[(picture or None, number and name, caption 1, caption 2)]] laid out `cols` to a line"""
    from PIL import Image, ImageDraw
    cells = [c for r in rows for c in r] if cols else []
    gap, cap = 6, 34; w = cols * (PX + gap) + gap; nrow = (len(cells) + cols - 1) // cols; sh = Image.new('RGB', (w, nrow * (PX + cap + gap) + gap), 'white'); d = ImageDraw.Draw(sh)
    for i, (im, name, c1, c2) in enumerate(cells):
        x = gap + (i % cols) * (PX + gap); y = gap + (i // cols) * (PX + cap + gap)
        if im is None: d.rectangle([x, y, x + PX, y + PX], fill='#ddd'); d.text((x + 90, y + PX // 2 - 6), 'NO PICTURE: not a look', fill='#a00')
        elif im != 'skip':
            sh.paste(im, (x, y)); r = PX * 20 / 120.0        # a ring 40 m across at the point (for the usual 120 m square)
            d.ellipse([x + PX / 2 - r, y + PX / 2 - r, x + PX / 2 + r, y + PX / 2 + r], outline='#ffe14d', width=2)
        d.text((x + 2, y + PX + 3), name[:52], fill='black'); d.text((x + 2, y + PX + 18), (c1 + ('  ' + c2 if c2 else ''))[:52], fill='#333')
    sh.save(path, quality=88)


def run(points, root, older=0, half=60):
    """draw the sheets and print the lines; (0 or 1, [the sheets])"""
    from concurrent.futures import ThreadPoolExecutor
    older = max(0, min(3, int(older))); cfg = None
    if older:
        try: cfg = CONFIG()
        except Exception: print('Esri\'s archive of older pictures could not be reached: the newest picture only.'); older = 0
    with ThreadPoolExecutor(max_workers=4) as ex: got = list(ex.map(lambda p: _look(p, older, half, cfg), points))
    tag = hashlib.md5(json.dumps(points).encode()).hexdigest()[:4]; os.makedirs(os.path.join(root, 'research'), exist_ok=True)
    rows = []; missed = 0
    for i, (pt, (tiles, line, miss)) in enumerate(zip(points, got), 1):
        print('%2d. %s' % (i, line)); missed += 1 if miss else 0
        row = [(im, ('%d. %s' % (i, pt[0])) if k == 0 else '', c1, c2) for k, (im, c1, c2) in enumerate(tiles)]
        rows.append(row + [('skip', '', '', '')] * ((1 + older) - len(row)))
    cols = (1 + older) if older else COLS; per = 4 if older else PER_SHEET; sheets = []
    for k in range(0, len(rows), per):
        path = os.path.join(root, 'research', 'standing_%s_%d.jpg' % (tag, k // per + 1)); _sheet(rows[k:k + per], cols, path); sheets.append(path)
    print('Sheet%s: %s' % ('s' if len(sheets) > 1 else '', '  '.join(os.path.relpath(s, root) for s in sheets)))
    print('LOOK at %s. Each square is %d m across with a 40 m ring at the point; the date is the day the picture was taken (Esri\'s record for that spot)%s.' % ('it' if len(sheets) == 1 else 'them', 2 * half, '; an older picture was taken before its release date' if older else ''))
    if missed: print('%d point%s got NO PICTURE: that is not a look. Ask for %s again.' % (missed, '' if missed == 1 else 's', 'it' if missed == 1 else 'them'))
    return (1 if missed else 0), sheets


def main(a):
    root = os.path.dirname(HERE); older = 0; half = 60; rest = []; i = 0
    while i < len(a):
        if a[i] == '--root' and i + 1 < len(a): root = a[i + 1]; i += 2
        elif a[i] == '--older' and i + 1 < len(a) and a[i + 1].isdigit(): older = int(a[i + 1]); i += 2
        elif a[i] == '--older': older = 2; i += 1
        elif a[i] == '--half' and i + 1 < len(a) and a[i + 1].isdigit(): half = max(20, min(400, int(a[i + 1]))); i += 2
        elif a[i] in ('-h', '--help'): print(__doc__); return 0
        else: rest.append(a[i]); i += 1
    sf = SITES_FILE or os.path.join(root, 'build', 'sites.json'); sites = {}
    if os.path.exists(sf):
        try: sites = {s['id']: s for s in json.load(open(sf, encoding='utf-8'))}
        except Exception: sites = {}
    pts, errs = parse(rest, sites)
    if errs: print('Nothing was fetched. Not a point:\n  ' + '\n  '.join(errs)); return 2
    if not pts: print('Usage: python3 tools/standing.py <place id | "name@lat,lon" | lat,lon> ... [--file points.txt] [--older N] [--half 60]\n  One sheet of the newest dated aerial for up to twelve points; --older N adds the N pictures before it (1 to 3).'); return 2
    return run(pts, root, older, half)[0]


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
