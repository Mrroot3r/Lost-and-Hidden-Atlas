#!/usr/bin/env python3
"""A photograph from the Library of Congress for a place that has none: the federal building surveys (HABS, HAER, HALS).
(The owner, December 5, 2026: "prefer the Wikimedia Commons stuff, but a lot of the places aren't going to have it ... some
picture is better than nothing". Commons first, tools/photo_find.py; this is the second place to look.)

   python3 tools/loc_find.py sweep [--n 300]     ask the Library about places with no picture; remembers what it asked (cache/loc/)
   python3 tools/loc_find.py queue                write tools/loc_queue.json: the places it has candidates for
   python3 tools/loc_find.py next [5]             places to look at, from that list
   python3 tools/loc_find.py look <place id> [n]  fetch its candidates to research/loc/<id>/ : open each with the Read tool (ten at a time, from the nth)
   python3 tools/loc_find.py pick <place id> <n>  the nth candidate shows this place: write its picture row
   python3 tools/loc_find.py none <place id> "<why none of them fits>"

The survey photographs were made for the U.S. Government and the Library says of them "No known restrictions on images made
by the U.S. Government; images copied from other sources may be restricted" (loc.gov/rr/print/res/114_habs.html). So only
the surveys' own photographs are offered: never a "photocopy of", a "photograph of a drawing", or anything "in possession
of" somebody, never a measured drawing, never a view dated before the surveys began (1933: an old picture they copied) and
never one they call unidentified. The tool decides that, and that the picture's own words name this place in its
town and state; a person still LOOKS, because a survey of a works has views of every shed in it. The picture, its page and
the credit are copied from the Library by the tool, never typed. It waits four seconds between questions: the Library allows
20 a minute and blocks an address that goes over for an hour. A sweep is slow on purpose and can be stopped and run again; it remembers.
Test: tools/loc_find_test.py."""
import datetime, json, os, re, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(HERE); sys.path.insert(0, HERE)
import photo_find as pf
UA = {'User-Agent': 'lost-hidden-atlas-research/1.0 (personal research tool)'}
COPY = re.compile(r'photo ?cop|photograph of (an? |the )?(\w+ )?(drawing|plan|map|painting|engraving|lithograph|photograph|print|sketch|rendering|postcard)|copy of|copied from|in (the )?possession of|courtesy of|collection of|reproduc|from (an? )?(old|early|historic)', re.I)
PAUSE = float(os.environ.get('LOC_PAUSE') or 4)      # seconds between questions. The Library allows 20 a minute on this door and blocks an address that goes over for an hour (loc.gov/apis/json-and-yaml/working-within-limits, read December 6, 2026); four seconds and the answer's own time keeps well under
NAMES = {'HABS': 'Historic American Buildings Survey', 'HAER': 'Historic American Engineering Record', 'HALS': 'Historic American Landscapes Survey'}

def survey(call): return NAMES.get((call or '').strip()[:4].strip(), 'Historic American Buildings Survey')

def _abbr(s):
    """the two letters of the place's state, as the Library ends a title with them"""
    try:
        from states import STATES
        return next((st['k'].upper() for st in STATES for c, l in st['regions'] if c == s.get('reg')), None)
    except Exception: return None

CANADA = {'ab', 'bc', 'mb', 'nb', 'nl', 'ns', 'nt', 'nu', 'on', 'pe', 'qc', 'sk', 'yt'}      # the surveys are of the United States only
def query(s):
    """what the Library is asked: the place's name without "site", "ruins" and the like, and its town (it wants every word to match)"""
    q = (pf.queries(s) or [''])[0] or '%s %s' % (s.get('name') or '', pf._town(s))
    return re.sub(r'\s+', ' ', re.sub(r'[^\w\s\'&.-]', ' ', q)).strip()[:88]

def unfit(title):
    """why this view is not the survey's own photograph of the place, or ''. A survey also copies old photographs without saying "photocopy"
    (a bridge builder's album of 1896, a newspaper's picture of 1907) and files views of other, unnamed structures under a record's name."""
    view = title.rsplit(' - ', 1)[0]
    if COPY.search(view): return 'copied from somebody else\'s picture: may be restricted'
    if re.search(r'\bunidentified\b', view, re.I): return 'the survey itself calls it unidentified'
    ys = [int(y) for y in re.findall(r'\b(1[5-9]\d\d|20[0-2]\d)\b', view)]
    if ys and max(ys) < 1933: return 'dated before the surveys began (1933): somebody else\'s photograph, copied'
    return ''

def page(C, first):
    """the ten candidates look shows, starting at the one asked for: (its number, the ten)"""
    k = first if 1 <= first <= len(C) else 1; return k, C[k - 1:k + 9]

def candidates(results, s):
    """the Library's answers that may be offered for this place: [{pk, title, call, img, page, by}]"""
    out = []; ab = _abbr(s)
    for r in results or []:
        pk = str(r.get('pk') or ''); t = str(r.get('title') or '')
        if '.photos.' not in pk or ' - ' not in t: continue                      # a measured drawing or a data page, not a photograph
        view, where = t.rsplit(' - ', 1)
        if unfit(t): continue                                                    # a copy, an unidentified view, or older than the surveys
        if ab and not re.search(r',\s*%s\s*$' % ab, where): continue             # another state
        if pf.named(where, s) < 2: continue                                      # its own words must name this place and its town
        full = ((r.get('image') or {}).get('full') or '')
        if not re.search(r'r\.jpg$', full): continue
        out.append({'pk': pk, 'title': t, 'call': r.get('call_number') or '', 'img': re.sub(r'r\.jpg$', 'v.jpg', full), 'small': full,
                    'page': 'https://www.loc.gov/pictures/item/%s/' % pk, 'by': survey(r.get('call_number'))})
    return out

def row(c, w, h, day): return (c['img'], int(w), int(h), c['by'], 'Public domain', c['page'], day, 'loc')
def is_loc_none(v): return bool(v) and v[0] == '' and str(v[2]).startswith('Library of Congress:')

def waiting(S, have, pics, queue):
    """how many places on the queue still wait for somebody to look: on the map, with no picture, and no "none" for the Library"""
    ids = {x['id'] for x in S}
    return sum(1 for i in (queue or {}) if i in ids and not have.get(i) and not is_loc_none(pics.get(i)))

def _get(u, raw=False):
    b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
    return b if raw else json.loads(b.decode('utf-8', 'replace'))

def ask(s):
    c = os.path.join(W, 'cache', 'loc', s['id'] + '.json')
    if os.path.exists(c): return [x for x in json.load(open(c)) if not unfit(x['title'])]      # an answer remembered from before a rule was added still obeys it
    j = _get('https://www.loc.gov/pictures/search/?' + urllib.parse.urlencode({'q': query(s), 'co': 'hh', 'fo': 'json', 'c': 60})); time.sleep(PAUSE)
    C = candidates(j.get('results'), s); os.makedirs(os.path.dirname(c), exist_ok=True); json.dump(C, open(c, 'w')); return C

def _state(S):
    ids = {s['id'] for s in S}; ph = json.load(open(os.path.join(W, 'src', 'photos.json'), encoding='utf-8'))['p']; pics = pf.all_pics(os.path.join(W, 'tools'))
    have = pf.merge(ph, pics, ids); return have, pics

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    S = pf._sites(); by = {s['id']: s for s in S}; have, pics = _state(S); qf = os.path.join(W, 'tools', 'loc_queue.json')
    import hashlib
    todo = lambda: sorted((s for s in S if not have.get(s['id']) and not is_loc_none(pics.get(s['id'])) and not s['id'].startswith('lm-') and (_abbr(s) or '').lower() not in CANADA and _abbr(s)),
                          key=lambda s: hashlib.sha1(s['id'].encode()).hexdigest())      # a fixed shuffle: every state gets a share early
    if a[0] == 'sweep':
        n = int(a[a.index('--n') + 1]) if '--n' in a else 300; asked = hit = 0
        for s in todo():
            if os.path.exists(os.path.join(W, 'cache', 'loc', s['id'] + '.json')): continue
            if asked >= n: break
            try: C = ask(s)
            except Exception as e: print('the Library did not answer for %s (%s); stopping here, run it again later' % (s['id'], str(e)[:60])); break
            asked += 1; hit += 1 if C else 0
        left = sum(1 for s in todo() if not os.path.exists(os.path.join(W, 'cache', 'loc', s['id'] + '.json')))
        print('%d asked, %d of them have candidates; %d places still to ask.' % (asked, hit, left)); sys.exit(0)
    if a[0] == 'queue':
        Q = {}
        for s in todo():
            c = os.path.join(W, 'cache', 'loc', s['id'] + '.json')
            if os.path.exists(c):
                C = ask(s)
                if C: Q[s['id']] = len(C)
        json.dump({'asof': datetime.date.today().isoformat(), 'q': Q}, open(qf, 'w'), indent=0, sort_keys=True); print('%d places with candidates written to tools/loc_queue.json' % len(Q)); sys.exit(0)
    if a[0] == 'next':
        Q = json.load(open(qf))['q'] if os.path.exists(qf) else {}; n = int(a[1]) if len(a) > 1 else 5; W_ = [i for i in Q if i in by and not have.get(i) and not is_loc_none(pics.get(i))]
        import random; random.shuffle(W_)
        print('%d place(s) with Library of Congress candidates wait.' % len(W_))
        for i in W_[:n]: print('  %-44s %s, %s   (%d candidates)   python3 tools/loc_find.py look %s' % (i, by[i]['name'][:40], pf._town(by[i]), Q[i], i))
        sys.exit(0)
    if len(a) < 2 or a[1] not in by: sys.exit('Give a place id on the Atlas.')
    s = by[a[1]]; C = ask(s); d = os.path.join(W, 'research', 'loc', s['id'])
    if a[0] == 'look':
        if not C: print('The Library has no survey photograph whose words name %s in %s.' % (s['name'], pf._town(s))); sys.exit(0)
        os.makedirs(d, exist_ok=True); print('%s, %s: %d candidate(s). Open each picture with the Read tool and LOOK:' % (s['name'], pf._town(s), len(C)))
        k0, P = page(C, int(a[2]) if len(a) > 2 and a[2].isdigit() else 1)
        for k, c in enumerate(P, k0):
            f = os.path.join(d, '%02d_%s.jpg' % (k, c['pk'].split('.')[-1]))            # the picture's own number in the name: a list that changed never shows an old file under a new number
            try:
                if not os.path.exists(f): open(f, 'wb').write(_get(c['small'], raw=True)); time.sleep(0.5)
            except Exception as e: f = '(the picture did not download: %s)' % str(e)[:50]
            print(' %2d. %s\n     %s   %s\n     %s' % (k, c['title'][:200], c['call'], c['page'], f))
        if k0 + 9 < len(C): print('  ... and %d more of the same structure:  python3 tools/loc_find.py look %s %d' % (len(C) - k0 - 9, s['id'], k0 + 10))
        print('Then:  python3 tools/loc_find.py pick %s <n>    or    python3 tools/loc_find.py none %s "<why none fits>"' % (s['id'], s['id'])); sys.exit(0)
    day = datetime.date.today().isoformat()
    if a[0] == 'pick':
        k = int(a[2]) if len(a) > 2 and a[2].isdigit() else 0
        if not (1 <= k <= len(C)): sys.exit('Give the number of the candidate, 1 to %d (loc_find.py look %s lists them).' % (len(C), s['id']))
        c = C[k - 1]
        from PIL import Image; import io
        try: im = Image.open(io.BytesIO(_get(c['img'], raw=True)))
        except Exception:
            c = dict(c, img=c['small']); im = Image.open(io.BytesIO(_get(c['img'], raw=True)))      # no larger copy: the one that was looked at
        r = row(c, im.size[0], im.size[1], day); why = pf.row_problem(r)
        if why: sys.exit('That row would not pass the Atlas\'s own check: ' + why)
        pf.write_pick(pf._myfile(), s['id'], r); print('Recorded for %s: %s, %s, %dx%d. %s' % (s['id'], c['by'], 'Public domain', im.size[0], im.size[1], c['page'])); sys.exit(0)
    if a[0] == 'none':
        why = (a[2] if len(a) > 2 else '').strip()
        if len(why) < 8: sys.exit('Say in a few words why none of them fits.')
        pf.write_pick(pf._myfile(), s['id'], ('', day, ('Library of Congress: ' + why)[:160], pf.SEARCH)); print('Recorded: none of the Library\'s photographs fits %s.' % s['id']); sys.exit(0)
    sys.exit(__doc__)
