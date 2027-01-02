#!/usr/bin/env python3
"""Checks the three files the Atlas gives away: its places as a spreadsheet, a map file and GeoJSON (tools/export.py).

The owner, January 2, 2027: "I want the data to be there forever ... I would love to share the info. Automatically publishing it
is a great idea." Every site build makes the files, and the site workflow puts them on the release tagged "data"
(tools/export_publish.py, tools/export_publish_test.py), so each has one address that does not change:
    https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/data/lost-hidden-atlas-places.csv   (.kml, .geojson)
Until then export.py wrote a spreadsheet and a map file that nothing published, with columns from the Atlas's first weeks
(minutes from Albany, Schenectady, Troy and Saratoga Springs) and no id, state, stars, brick or architect.

This test makes a small working folder with five places, one of them full of the characters that break such files, runs the real
export.py on it and reads the three files back.

    python3 tools/export_test.py
"""
import csv, json, os, shutil, subprocess, sys, tempfile
import xml.dom.minidom
HERE = os.path.dirname(os.path.abspath(__file__))
APPJS = os.path.join(HERE, '..', 'src', 'app.js')      # beside the tools, in the working folder and in the repository alike
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:400],)))
    if not cond: fails.append(what)
HARD = 'He said "wait", paused, and went on: a comma, a quote " and a line\nbreak; then <b>tags</b> & an ampersand, and ]]> too.'
P = [
 dict(id='bannerman', name="Bannerman's Castle", name2='Pollepel Island arsenal', town='Pollepel Island', reg='midh', cat='fort', st='ruins', prec='site', acc='boat', eff='boat', conf='verified',
      lat=41.4553, lon=-73.9889, years='1900–1969', story='Francis Bannerman bought the island in 1900.', look='The castle walls from the river.', hook='An arsenal dressed as a castle.',
      accn='Tours only, from Beacon.', pn='Pin is the coordinate given in the article.', links=[['Wikipedia: Bannerman\'s Castle', "https://en.wikipedia.org/wiki/Bannerman's_Castle"], ['The trust', 'https://bannermancastle.org/']],
      th=[41.5046, -73.9845], thn='Beacon dock', bk='s', bc='r', ar=['Francis Bannerman VI'], bb=['Somebody & Sons'], sx='ERECTED 1908', sr=5, hrs='May to October, by tour', now=False, new='first',
      pl=['Hudson Highlands State Park Preserve', 'State Park and Recreation', 'OA'], tags=[], dt={'alb': [95, 90]}, snap=563, tip='2026-12-01', fi=[[1969, 'u']], hrd='2026-11', hru='https://bannermancastle.org/tours', fb=1, lg='p', ln='2x7', tg=1,
      bd={'t': 'Built in 5 months: work begun January 2, 1908, opened June 15, 1908', 'w': 'An account of 1908.', 'f': '1908-06-15', 'k': 'opened', 'b': '1908-01-02', 'c': '1908-02', 'g': '1907-12-01', 'n': 'Another says July.', 'lo': 5, 'hi': 5, 'i': 1}),
 dict(id='hard-case', name='A "hard" case, with commas', name2='', town='Nowhere, really', reg='alb', cat='house', st='standing', prec='exact', acc='view', eff='drive', conf='lead',
      lat=42.65, lon=-73.75, years='', story=HARD, look='', hook='', accn='', pn='', links=[], sr=2, now=True, new='second', tags=[]),
 dict(id='plain-church', name='Plain Church', name2='', town='Troy', reg='troy', cat='worship', st='standing', prec='exact', acc='open', eff='drive', conf='mixed',
      lat=42.73, lon=-73.69, years='1850', story='A church.', look='', hook='', accn='', pn='', links=[['A page', 'https://example.org/a']], bk='y', bc='r', sr=1, now=False, new='second', tags=[], fi=[[1890, 'r'], [1920, 'd', 1]], fu='p'),
 dict(id='no-brick-mill', name='No Brick Mill', name2='', town='Cohoes', reg='conf', cat='mill', st='traces', prec='area', acc='public', eff='walk', conf='reference',
      lat=42.77, lon=-73.70, years='1830s', story='A mill site.', look='', hook='', accn='', pn='', links=[], bk='n', bc='x', sr=3, now=False, new='first', tags=[], tr=['Mill Trail', '1.6 mi', 'one way', '300 ft'], pl=['A Closed Tract', 'Private Conservation', 'XA']),
 dict(id='ile-d-orleans', name='Manoir Mauvide-Genest', name2='', town='Saint-Jean-de-l\'Île-d\'Orléans', reg='qc', cat='mansion', st='standing', prec='exact', acc='open', eff='drive', conf='verified',
      lat=46.92, lon=-70.90, years='1734', story='A manor house.', look='', hook='', accn='', pn='', links=[], sr=4, now=False, new='second', tags=[]),
]
tmp = tempfile.mkdtemp(prefix='atlas-export-')
try:
    W = os.path.join(tmp, 'w'); [os.makedirs(os.path.join(W, d)) for d in ('build/topo', 'src', 'dist')]
    import importlib.util
    sp = importlib.util.spec_from_file_location('states', os.path.join(HERE, 'states.py')); states = importlib.util.module_from_spec(sp); sp.loader.exec_module(states)
    REGS = {r[0]: (st['name'], r[1]) for st in states.STATES for r in st['regions']}
    have = [p for p in P if p['reg'] in REGS]
    ok('(the test\'s places are in regions the Atlas has: %d of %d)' % (len(have), len(P)), len(have) >= 4, [p['reg'] for p in P if p['reg'] not in REGS])
    P = have
    json.dump(P, open(os.path.join(W, 'build', 'sites.json'), 'w'))
    json.dump({'bannerman': {'b': [1, 2, 3, 4], 'y': 1902, 'q': 'West Point, NY 1902', 'sc': 62500}}, open(os.path.join(W, 'build', 'topo', 'meta.json'), 'w'))
    json.dump([{'key': 'first', 'label': 'First', 'added': '2026-11-14', 'n': 2, 'file': 'data_a'}, {'key': 'second', 'label': 'Second', 'added': '2027-01-01', 'n': 3, 'file': 'data_b'}], open(os.path.join(W, 'build', 'batches.json'), 'w'))
    shutil.copyfile(APPJS, os.path.join(W, 'src', 'app.js'))
    e = dict(os.environ); e['ATLAS'] = W
    r = subprocess.run([sys.executable, os.path.join(HERE, 'export.py')], env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)
    ok('export.py runs', r.returncode == 0, r.stdout[-400:])
    D = os.path.join(W, 'dist'); F = {x: os.path.join(D, 'lost-hidden-atlas-places.' + x) for x in ('csv', 'kml', 'geojson')}
    ok('it writes the three files', all(os.path.exists(f) and os.path.getsize(f) > 200 for f in F.values()), sorted(os.listdir(D)))
    LINK = 'https://mrroot3r.github.io/Lost-and-Hidden-Atlas/#'

    # ---- the spreadsheet
    rows = list(csv.DictReader(open(F['csv'], encoding='utf-8-sig', newline=''))) if os.path.exists(F['csv']) else []
    by = {x.get('Id'): x for x in rows}; b = by.get('bannerman', {}); h = by.get('hard-case', {})
    ok('the spreadsheet has one row for each place, each with its id', len(rows) == len(P) and set(by) == {p['id'] for p in P}, [len(rows), sorted(by)][:2])
    ok('a row says where the place is: town, state, region, and the pin', b.get('Town') == 'Pollepel Island' and b.get('State or province') == REGS['midh'][0] and b.get('Region') == REGS['midh'][1] and float(b.get('Latitude', 0)) == 41.4553 and float(b.get('Longitude', 0)) == -73.9889 and b.get('Pin accuracy') == 'On site', {k: b.get(k) for k in ('Town', 'State or province', 'Region', 'Latitude', 'Longitude', 'Pin accuracy')})
    ok('what it is: kind, what is left, years, stars, its second name', b.get('Kind') and b.get('What is left') == 'Ruins' and b.get('Years') == '1900–1969' and b.get('Stars') == '5' and b.get('Second name') == 'Pollepel Island arsenal', {k: b.get(k) for k in ('Kind', 'What is left', 'Years', 'Stars', 'Second name')})
    ok('how to see it: access, its note, hours, effort, where to park', b.get('Access') and b.get('Access notes') == 'Tours only, from Beacon.' and b.get('Hours') == 'May to October, by tour' and b.get('Effort') and b.get('Parking') == 'Beacon dock' and float(b.get('Parking latitude') or 0) == 41.5046 and float(b.get('Parking longitude') or 0) == -73.9845, {k: b.get(k) for k in ('Access', 'Access notes', 'Hours', 'Effort', 'Parking', 'Parking latitude', 'Parking longitude')})
    ok('the recorded facts in plain words: red brick, the brick\'s colour, architect, builder, the words on the building', b.get('Red brick') == 'Some' and b.get('Brick colour') == 'Red' and b.get('Architect') == 'Francis Bannerman VI' and b.get('Builder') == 'Somebody & Sons' and b.get('Words on the building') == 'ERECTED 1908' and by.get('plain-church', {}).get('Red brick') == 'Yes' and by.get('no-brick-mill', {}).get('Red brick') == 'No' and by.get('no-brick-mill', {}).get('Brick colour') == 'No brick' and h.get('Red brick') == '', {k: b.get(k) for k in ('Red brick', 'Brick colour', 'Architect', 'Builder', 'Words on the building')})
    ok('the write-up, what to look for, and the place in a sentence', b.get('What was here') == 'Francis Bannerman bought the island in 1900.' and b.get('Look for') == 'The castle walls from the river.' and b.get('In a sentence') == 'An arsenal dressed as a castle.')
    ok('when it was built, as recorded: ground broken, cornerstone, begun, finished and as what, in words, and how that is known', b.get('Ground broken') == '1907-12-01' and b.get('Cornerstone laid') == '1908-02' and b.get('Work began') == '1908-01-02' and b.get('Finished') == '1908-06-15' and b.get('Finished as') == 'opened' and b.get('Build time', '').startswith('Built in 5 months') and b.get('Build dates: how known') == 'An account of 1908.', {k: b.get(k) for k in ('Ground broken', 'Cornerstone laid', 'Work began', 'Finished', 'Finished as', 'Build time', 'Build dates: how known')})
    ok('the mark says "Seems impossible" and nothing more, and only where the build gave it', b.get('Seems impossible') == 'Seems impossible' and h.get('Seems impossible') == '', [b.get('Seems impossible'), h.get('Seems impossible')])
    ok('fires in the place page\'s words, dated and undated', b.get('Fires') == 'Burned 1969' and by.get('plain-church', {}).get('Fires') == 'Burned 1890, rebuilt; fire about 1920; earlier building burned' and h.get('Fires') == '', [b.get('Fires'), by.get('plain-church', {}).get('Fires')])
    ok('a hike\'s trail, fire brick, the Legos, and where and when the hours were read', by.get('no-brick-mill', {}).get('Trail') == 'Mill Trail, 1.6 mi one way, 300 ft climb' and b.get('Fire brick') == 'Yes' and b.get('Legos (mutules)') == 'Pegs 2x7, triglyphs' and b.get('Hours read') == '2026-11' and b.get('Hours source') == 'https://bannermancastle.org/tours', [by.get('no-brick-mill', {}).get('Trail'), b.get('Fire brick'), b.get('Legos (mutules)'), b.get('Hours read'), b.get('Hours source')])
    ok('its sources, each with its title and address', b.get('Sources') == "Wikipedia: Bannerman's Castle: https://en.wikipedia.org/wiki/Bannerman's_Castle | The trust: https://bannermancastle.org/", b.get('Sources'))
    ok('a link that opens the place in the Atlas, and one for a map app', b.get('Atlas link') == LINK + 'bannerman' and '41.4553,-73.9889' in (b.get('Google Maps') or ''), [b.get('Atlas link'), b.get('Google Maps')])
    ok('the old map\'s year and sheet, the mapped land it is on and whether that is open, how far it is verified, and when it was added', b.get('Old USGS map year') == '1902' and b.get('Old USGS map sheet') == 'West Point, NY 1902' and b.get('Land') == 'Hudson Highlands State Park Preserve' and b.get('Land access') == 'Open to the public' and by.get('no-brick-mill', {}).get('Land access') == 'Closed to the public' and b.get('Verified') == 'Verified' and b.get('Added') == '2026-11-14' and h.get('Verified') == 'Lead' and h.get('Changing now') == 'Yes' and h.get('Added') == '2027-01-01', {k: b.get(k) for k in ('Old USGS map year', 'Old USGS map sheet', 'Land', 'Land access', 'Verified', 'Added')})
    ok('text with commas, quotes, a line break and tags comes back as it was written', h.get('What was here') == HARD and h.get('Name') == 'A "hard" case, with commas' and h.get('Town') == 'Nowhere, really', h.get('What was here'))
    head = rows[0].keys() if rows else []
    ok('nothing local to the Atlas\'s first weeks, and nothing about who sent a place in', not any(('Minutes from' in c) or c in ('snap', 'tip', 'dt') for c in head) and '2026-12-01' not in open(F['csv'], encoding='utf-8-sig').read(), list(head))

    # ---- the map file
    k = open(F['kml'], encoding='utf-8').read() if os.path.exists(F['kml']) else ''
    try: dom = xml.dom.minidom.parseString(k.encode('utf-8')); marks = dom.getElementsByTagName('Placemark')
    except Exception as x: dom = None; marks = []; print('     the map file does not parse:', str(x)[:200])
    ok('the map file is well formed, with one placemark for each place', dom is not None and len(marks) == len(P), len(marks))
    names = sorted(m.getElementsByTagName('name')[0].firstChild.data for m in marks) if marks else []
    ok('each placemark has its name and its pin', names == sorted(p['name'] for p in P) and '-73.9889,41.4553,0' in k, names[:3])
    hard = next((m for m in marks if m.getElementsByTagName('name')[0].firstChild.data == 'A "hard" case, with commas'), None)
    desc = ''.join(n.data for n in hard.getElementsByTagName('description')[0].childNodes) if hard else ''
    ok('the hard text is all there in its placemark, the "]]>" too', 'He said' in desc and 'ampersand' in desc and ']]' in desc and 'too.' in desc, desc[:200])
    ok('a placemark links to the place in the Atlas', LINK + 'bannerman' in k)
    ok('the map file says what it is: the whole Atlas, not three states', 'upstate New York, Massachusetts and Rhode Island' not in k and 'CC BY 4.0' in k, k[:400])

    # ---- GeoJSON
    try: g = json.load(open(F['geojson'], encoding='utf-8'))
    except Exception as x: g = {}; print('     the GeoJSON does not load:', str(x)[:200])
    fs = g.get('features') or []; fb = {f['properties'].get('id'): f for f in fs}; gb = fb.get('bannerman', {}); gp = gb.get('properties', {})
    ok('the GeoJSON is a collection with one point for each place, longitude first', g.get('type') == 'FeatureCollection' and len(fs) == len(P) and gb.get('geometry') == {'type': 'Point', 'coordinates': [-73.9889, 41.4553]}, [g.get('type'), len(fs), gb.get('geometry')])
    ok('it says whose it is, its licence, how many places and when it was built', 'Lost & Hidden Atlas' in str(g.get('credit')) and 'CC BY 4.0' in str(g.get('licence')) and g.get('count') == len(P) and len(str(g.get('built') or '')) == 10, {x: g.get(x) for x in ('credit', 'licence', 'count', 'built')})
    ok('a place carries the same facts, as values a program can read', gp.get('name') == "Bannerman's Castle" and gp.get('stars') == 5 and gp.get('state') == REGS['midh'][0] and gp.get('red_brick') == 'some' and gp.get('architects') == ['Francis Bannerman VI'] and gp.get('sources') == [{'title': "Wikipedia: Bannerman's Castle", 'url': "https://en.wikipedia.org/wiki/Bannerman's_Castle"}, {'title': 'The trust', 'url': 'https://bannermancastle.org/'}] and gp.get('link') == LINK + 'bannerman' and gp.get('parking') == {'lat': 41.5046, 'lon': -73.9845, 'name': 'Beacon dock'}, {x: gp.get(x) for x in ('name', 'stars', 'state', 'red_brick', 'architects', 'link', 'parking')})
    ok('its build dates and fires too, and a legend that gives the words for the keys', (gp.get('construction') or {}).get('finished') == '1908-06-15' and (gp.get('construction') or {}).get('seems_impossible') is True and gp.get('fires') == 'Burned 1969' and gp.get('second_name') == 'Pollepel Island arsenal' and gp.get('left') == 'ruins' and (g.get('legend') or {}).get('left', {}).get('ruins') == 'Ruins' and gp.get('kind') in (g.get('legend') or {}).get('kind', {}), [gp.get('construction'), gp.get('left'), sorted((g.get('legend') or {}))])
    ok('what a place has nothing of is left out, not written as empty', 'architects' not in fb.get('hard-case', {}).get('properties', {}) and 'years' not in fb.get('hard-case', {}).get('properties', {}) and fb.get('hard-case', {}).get('properties', {}).get('story') == HARD, sorted(fb.get('hard-case', {}).get('properties', {})))
    ok('nothing about who sent a place in, and no drive times', not any(x in p for f in fs for p in [f['properties']] for x in ('tip', 'snap', 'dt')))

    # ---- the note for the release page
    n = os.path.join(D, 'lost-hidden-atlas-data.md'); note = open(n, encoding='utf-8').read() if os.path.exists(n) else ''
    ok('a note for the release page: how many places, the three files at their lasting addresses, the licence and the credit', ('**%d places**' % len(P)) in note and all(('releases/download/data/lost-hidden-atlas-places.' + x) in note for x in ('csv', 'kml', 'geojson')) and 'CC BY 4.0' in note and 'Lost & Hidden Atlas' in note and 'https://mrroot3r.github.io/Lost-and-Hidden-Atlas/' in note, note[:300])
    ok('the note says a pin is not permission, and that many stars are a first estimate', 'not permission' in note and 'first estimate' in note)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('\n' + ('%d FAILED' % len(fails) if fails else 'export test: all passed')); sys.exit(1 if fails else 0)
