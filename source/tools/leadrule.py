#!/usr/bin/env python3
"""The rules for the queue of leads (tools/leadq.py hands them out; tools/leadq_test.py tries them).

A lead is a place somebody read about and did not add, with what was missing. They are written down in three places:
  LEADS.md                         the table at the top of the repository
  notes/<batch>.md, "## Leads"     the same table in a session's note, until the tidy job folds it into LEADS.md
  source/videos/<date>_<id>.md     the names a video gave that no session got to: rows whose outcome begins "not checked"
A lead has no id of its own, so it gets a key from its name and where it is. What came of a lead is recorded by the session
that worked it, in its own tools/lead_<four letters>.py:   LEAD={key: (outcome, place id or '', name, where, why)}
  added     it is on the map now (the place id)            onmap     it was on the map already (the place id)
  gone      nothing is left to see                         dropped   not for the Atlas, or no lawful way to see it
  nosource  what there is was read and cannot carry an entry
  later     a page would not open: handed out again another day, twice at most (tools/lookrule.py)
Nobody edits LEADS.md for this: sessions run side by side and would collide. A closed lead is hidden from the briefing
(tools/start.py) and from the queue by its key; the tidy job takes its row out.
"""
import re, os, glob, hashlib
import lookrule as _L
CLOSING = ('added', 'onmap', 'gone', 'dropped', 'nosource')
NEEDS_PLACE = ('added', 'onmap')
_PARKED = re.compile(r'^\W*(left out|not added|nothing (?:is )?(?:known )?(?:to be )?left|not for the atlas|out of scope|add only)\b', re.I)
_COORD = re.compile(r'(-?\d{1,2}\.\d{3,}),\s*(-?\d{1,3}\.\d{3,})')


def fold(s):
    return re.sub(r'[^a-z0-9]+', ' ', str(s or '').lower()).strip()


def key(name, where):
    return 'L' + hashlib.sha1((fold(name) + '|' + fold(where)).encode()).hexdigest()[:10]


def _named(where):
    """the keys of the states a lead's words name: by their letters after a comma ("Johnson City, TN"), or in full after a comma or
    a bracket ("Johnson City, Tennessee"). A state's name that opens a town's name is not counted (Kansas City; Virginia, Illinois)."""
    from states import STATES
    w = str(where or ''); got = set(c.lower() for c in re.findall(r',\s*([A-Z]{2})\b', w))
    for s in STATES:
        if re.search(r'[,(]\s*' + re.escape(s['name']) + r'\b(?! (?:City|County|Avenue|Street|Road|Township|Beach|Springs))', w): got.add(s['k'])
    return got


def elsewhere(where, st, note=''):
    """Is this lead in another state than the one asked for (st, the state's key)? It is when its words name a state and not that
    one; and when they name none, by the state of the note that holds it (the note's "state:" line, a name in full or a key).
    The area briefing matched a town's name and looked only for two letters after a comma, so "Johnson City, Texas" was handed
    the leads of Johnson City, Tennessee (December 27, 2026)."""
    st = str(st or '').lower()
    if not st: return False
    named = _named(where)
    if named: return st not in named
    note = str(note or '').strip()
    if not note: return False
    from states import STATES
    nk = {note.lower()} if note.lower() in {s['k'] for s in STATES} else _named(', ' + note)
    return bool(nk) and st not in nk


def parked(missing):
    """a row somebody left out on purpose is a decision, not a lead to chase"""
    return bool(_PARKED.search(str(missing or '')))


def coord(where):
    m = _COORD.search(str(where or '')); return (float(m.group(1)), float(m.group(2))) if m else None


_VAGUE = re.compile(r'\b(not named|unnamed|no name|not identified|unidentified|name not (given|known|said))\b|^(not clear|unclear|not sure|unknown|not said)\b', re.I)
_ARTICLE = re.compile(r'^(an?|another|some|the other|one of)\s', re.I)


def vague(name):
    """True for a video's name that has no building to it: "a hotel, not named", "an armory", "another high school with
    the tower". A named guess ("Petroleum Building?") and a name that only begins like one ("A. T. Stewart store",
    "Another Chance Mission") are names: they can be looked up."""
    n = str(name or '').strip()
    if _VAGUE.search(n): return True
    if not _ARTICLE.match(n): return False
    last = re.findall(r"[A-Za-z][A-Za-z'.-]*", re.sub(r'\(.*?\)', '', n))
    return not last or last[-1][0].islower()


def rank(l):
    """0 the owner's own spots, 1 names from videos, 2 leads that miss one small thing, 3 leads with a position, 4 the rest,
    5 a video's name that he said was gone or that has no building to it: the least likely to end on the map"""
    if re.match(r'^Spot\b.*\(owner', l.get('name', '')): return 0
    if str(l.get('src', '')).startswith('video'):
        return 5 if re.search(r'he said: gone\b', str(l.get('known', '')), re.I) or vague(l.get('name', '')) else 1
    if len(str(l.get('missing', ''))) <= 40: return 2
    return 3 if coord(l.get('where')) else 4


TURN = (1, 1, 2, 3)   # one round of a batch: two names from videos, one lead missing one small thing, one with a position


def pick(leads, n, tried=()):
    """the first n leads to hand out, in order. The owner's spots first; then in turns two video names, one lead that misses
    one small thing and one with a position, so a run is never all of one kind (the first run was half vague video names);
    then the rest, then the vague. A lead whose page would not open last time comes after every fresh one. The order the
    leads come in is kept inside each kind, so the caller shuffles first."""
    fresh = [l for l in leads if l['key'] not in tried]; q = {r: [l for l in fresh if rank(l) == r] for r in range(6)}
    out = q[0][:]
    while any(q[r] for r in set(TURN)):
        for r in TURN:
            if q[r]: out.append(q[r].pop(0))
    out += q[4] + q[5] + sorted((l for l in leads if l['key'] in tried), key=rank)
    return out[:n]


def _table(text):
    """the rows of the markdown tables in a text, as lists of cells (headers and rules left out)"""
    for l in text.split('\n'):
        if not l.startswith('|') or re.match(r'^\|\s*:?-{3,}', l): continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if c and c[0] in ('Place', 'Name as said'): continue
        yield c


def gather(repo):
    """every lead written down in the repository, one for each key, in the order found"""
    out, seen = [], set()
    def add(name, where, known, missing, src):
        k = key(name, where)
        if not name or k in seen: return
        seen.add(k); out.append(dict(key=k, name=name, where=where, known=known, missing=missing, src=src, parked=parked(missing)))
    p = os.path.join(repo, 'LEADS.md')
    if os.path.exists(p):
        for c in _table(open(p, encoding='utf-8').read()):
            if len(c) >= 4: add(c[0], c[1], c[2], c[3], 'leads')
    for f in sorted(glob.glob(os.path.join(repo, 'notes', '*.md'))):
        t = open(f, encoding='utf-8').read(); m = re.search(r'^## Leads[^\n]*\n(.*?)(?=^## |\Z)', t, re.M | re.S)
        for c in _table(m.group(1) if m else ''):
            if len(c) >= 4: add(c[0], c[1], c[2], c[3], 'note ' + os.path.basename(f)[:-3])
    for f in sorted(glob.glob(os.path.join(repo, 'source', 'videos', '*.md'))):
        if not re.match(r'^\d{8}_', os.path.basename(f)): continue
        t = open(f, encoding='utf-8').read(); m = re.search(r'^- Place:\s*(.+)$', t, re.M); town = m.group(1).strip() if m else ''
        for c in _table(t):
            if len(c) >= 5 and c[4].lower().startswith('not checked'):
                add(c[1] or c[0], town, 'A video named it ("%s"); he said: %s' % (c[0], c[2]), 'Everything: a video is a tip, never a source', 'video ' + os.path.basename(f))
    return out


def row_problem(v):
    """what is wrong with one row of a lead_*.py file, or None"""
    if not isinstance(v, (list, tuple)) or len(v) != 5 or not all(isinstance(x, str) for x in v): return "must be (outcome, place id or '', name, where, why)"
    o, pid, name, where, why = v
    if o == 'later': return None if len(why.strip()) >= 12 else 'say which page would not open and what it answered (a dozen characters at least)'
    if o not in CLOSING: return "the outcome is one of: %s, later" % ', '.join(CLOSING)
    if not name.strip(): return 'the lead\'s name is missing'
    if o in NEEDS_PLACE: return None if pid.strip() else "'%s' names the place: give its id" % o
    return None if len(why.strip()) >= 12 else 'say what you read and why (a dozen characters at least)'


def lost_head(value):
    """the words that head a gone lead's reason when the source says when the place was lost and how ('1964 demolished',
    'c1930 fire': tools/factrule.py, the fact "lost"), or None when the value cannot be read"""
    import factrule
    c = factrule.clean('lost', value)
    return 'Lost %s. ' % c if c else None


def lost(v):
    """(year, True when only about, how) for a lead closed as gone whose reason begins "Lost 1964 demolished. ", else None"""
    import factrule
    if not v or v[0] != 'gone': return None
    m = re.match(r'Lost (c?\d{4}(?:-\d{2}){0,2} \w+)\. ', str(v[4]))
    return factrule.lost_parts(m.group(1)) if m and factrule.clean('lost', m.group(1)) else None


def cls(v):
    """2 a lead that is closed, 0 one whose page would not open"""
    return 0 if v and v[0] == 'later' else 2


def merge(files_rows): return _L.merge(files_rows, cls)


def waiting(leads, files_rows):
    """the leads the job may hand out: not parked, and nobody has closed them or met a shut page twice"""
    rows, tries = merge(files_rows)
    return [l for l in leads if not l['parked'] and _L.handout(l['key'], rows, tries, cls)]


def closed(files_rows):
    """the keys of leads that are finished with, for the briefing to hide"""
    rows, tries = merge(files_rows)
    return {k for k, v in rows.items() if cls(v) == 2 or tries.get(k, 0) >= _L.TRIES}
