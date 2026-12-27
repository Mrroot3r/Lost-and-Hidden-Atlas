#!/usr/bin/env python3
"""The year line: what the Atlas takes by date (GUIDE.md section 5, rule 8; test tools/age_test.py).

The owner, December 23, 2026, on seeing a diner of 1953 on the map: "we've sort of started to have a little bit of creep
with stuff that's kind of a little late. You've been getting a lot of post-World War II stuff. I feel like we need to
have a better defined rule." Asked where the line goes, he chose:

  - a standing building put up by 1945 (LINE);
  - before the line anything old is welcome, plain or grand;
  - four kinds of later place stay all the same:
      a fire tower or lookout,
      a covered bridge (many are late copies of a lost one),
      a late building in an old style (a stone church of 1950, a columned courthouse of 1949: built late, but the old way),
      an abandoned or vanished place (a lost ski area, a missile site, a drowned village: ruins of a later date).

A place is "late" here when it stands and EVERY date it gives is after the line. That is a plain test on purpose: a
rebuilt light on a station of 1784 gives an old date and passes, and so does a mill whose dates say when it closed as
well as when it was built. It catches the place that is post-war and nothing else, which is the one worth a second look.
Rocks, caves and LiDAR finds are not buildings and are not measured.

check.py prints warning() for a place in a batch written after the rule; a fire tower and a covered bridge are let
through by what they are (stays()); a late building in an old style or an abandoned one that still stands has to be
spoken for:  python3 tools/unchecked.py --ok <place id> "<which of the four it is, and what says so>".
A place that is none of them is left out, and one already on the map is taken off with tools/off.py."""
import re
LINE=1945
NOT_BUILT=('rock','lidar')      # kinds that are not buildings: a cave found in 1947 is not a building of 1947
LEFT=('ruins','traces','gone','water','marker')      # what is left of a place: abandoned and vanished places stay, whatever their date
_Y=re.compile(r'(?<!\d)(?<!\d[,.])(1[5-9]\d\d|20[0-2]\d)(?!\d|[,.]\d)')      # a year, not part of a count ('1,950 acres', '7,000 years'): a comma or a full stop after it is only punctuation unless a figure follows
_TOWER=re.compile(r'\bfire ?tower\b|\bfire lookout\b|\blookout tower\b|\blookout( cab)?$|\blookout \(',re.I)
_COVERED=re.compile(r'\bcovered\b|\bcouvert\b',re.I)

def years(text):
    """the years a place's dates name, in the order written ('1949–1950' -> [1949, 1950])"""
    return [int(y) for y in _Y.findall(str(text or ''))]

def late(p):
    """does the place stand, and is every date it gives after the line?"""
    if (p.get('st') or '')!='standing' or (p.get('cat') or '') in NOT_BUILT: return False
    ys=years(p.get('years'))
    return bool(ys) and min(ys)>LINE

def stays(p):
    """'fire tower' or 'covered bridge' for a place that is one by its kind, its name or its own words; '' otherwise"""
    name=str(p.get('name') or '')
    if (p.get('cat') or '')=='tower' or _TOWER.search(name.strip()): return 'fire tower'
    if (p.get('cat') or '')=='cbridge': return 'covered bridge'      # a kind of its own since December 26, 2026
    if (p.get('cat') or '')=='bridge':
        tags=p.get('tags') or ''
        words=' '.join([name,str(p.get('look') or ''),str(p.get('story') or ''),' '.join(tags) if isinstance(tags,(list,tuple)) else str(tags)])
        if _COVERED.search(words): return 'covered bridge'
    return ''

def warning(p):
    """the sentence check.py prints for a late place nothing lets through, or ''"""
    if not late(p) or stays(p): return ''
    return ("every date it gives (%s) is after %d. The Atlas takes standing buildings put up by %d (GUIDE.md section 5, rule 8). Four kinds of later place stay: "
            "a fire tower, a covered bridge, a late building in an old style, and an abandoned or vanished place. If it is one of those, record which and what says so: "
            "python3 tools/unchecked.py --ok %s \"<old style: Gothic Revival, says the nomination>\". If it is none of them but is a near miss, close to "
            "what the Atlas is for and still worth finding (rule 8, \"Near misses\"), write it up all the same and take it off the map in this batch, "
            "so that it shows only to a reader who asks for the places outside the rule: python3 tools/build_sites.py, then "
            "python3 tools/off.py take %s late \"<what it is, and why it is worth finding>\". Anything further from what the Atlas is for: leave it out"
            %(' '.join(str(p.get('years') or '').split())[:40],LINE,LINE,p.get('id') or '<place id>',p.get('id') or '<place id>'))
