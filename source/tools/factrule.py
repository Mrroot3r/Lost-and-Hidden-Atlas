#!/usr/bin/env python3
"""Facts a source gives about a place, kept in the data whether or not anything shows them yet (used by tools/facts.py
and tools/check.py; test tools/fact_test.py). No network, no files.

The owner, December 5, 2026: "anything ... that could be recorded that maybe we don't want to add as features that is in
the data". A session that has a source open, or a picture in front of it, writes down what it says while it is there;
going back for it later costs a whole second reading of every place.

In tools/facts_*.py a row is  id: {key: (value, how it is known)} . The keys:

  material   what the walls are built of, from the list below, several with '; ' (a picture that plainly shows it, or a
             source's words). 'stone' when the source does not say which stone.
  style      the style AS A SOURCE NAMES IT ('Greek Revival', 'Second Empire; Italianate'). Never judged from the look.
  built_as   what it was built as, in a few words ('county jail').
  now        what it is now ('museum', 'vacant', 'apartments').
  fire       each fire that touched it, oldest first, several with '; ':  '<when> <what came of it>'  with when as 1871,
             1871-10 or 1871-10-08 and what came of it one of
               rebuilt    this building burned and was rebuilt or repaired: it stands again
               damaged    this building was damaged and repaired
               replaced   an EARLIER building on the spot burned; this one took its place
               ruin       it burned and was left: what is there is the ruin
               burned     it burned, and the source does not say what came of it
             A source that gives only a rough year is written c1871, and one that gives no date at all ?  ('? rebuilt').
             This one is shown: a flame and a few words under the place's name (the owner: "a flame icon if the building
             has been burned and rebuilt"). Every kind gets the flame, in its own words; the map carries years and
             letters only (fires()).
  laid_by    who laid the cornerstone, in the source's words ('the Grand Lodge of Kansas, A.F. & A.M.').
  masonic    a source says Masons had a hand in it: 'cornerstone' (laid with Masonic ceremonies), 'lodge' (built for or
             housing a lodge) or 'both'.
  lost       for a place that is gone:  '<when> <how>'  with how one of demolished, fire, flood, storm, collapse, moved,
             other; 'c1960 demolished' when the source says only about when.
  cost       what it cost to build, as the source gives it, with its money ('$85,000', 'about $1.2 million').
  floors     how many storeys (a whole number).
  height     how tall, a number and ft or m ('120 ft').
  bricks     how many bricks a source says went into it.
  workers    how many people a source says built it.
  trail      the trail that leads to it: its name or its blazes, as whoever manages the land gives them
             (written like 'Spur Trail (red blazes)').
  trail_len  how long the walk is, a number and mi or km exactly as the managing agency's page gives it ('2.5 mi', '4 km').
             Never measured off a map and never worked out.
  trail_way  what that length measures: 'one way', 'round trip' or 'loop'.
  trail_gain how much it climbs, a number and ft or m ('1400 ft'), only when the page gives it.
             These four are shown: a hike's page gives its length and climb in the line under the name (the owner,
             December 20, 2026: "a quick way to see the effort"). The map carries them as tr=[name, length, way, climb] (trail()).

The numbers are kept raw. No arithmetic is done on them here, and nothing on the map explains a build time with them."""
import re
MATERIALS=('brick','limestone','sandstone','brownstone','granite','marble','slate','fieldstone','cobblestone','stone','wood','log','canvas',
           'adobe','tabby','coquina','earth','concrete','concrete block','cast iron','iron','steel','metal','terracotta','stucco','tile','glass','bluestone')
# another way of writing one of them (a research pass of December 22, 2026 found each of these refused): wood shingles are walls of wood
SAME_MATERIAL={'terra cotta':'terracotta','terra-cotta':'terracotta','wood shingle':'wood','wood shingles':'wood','shingle':'wood','shingles':'wood','wood frame':'wood','sheet metal':'metal','pressed metal':'metal','blue stone':'bluestone'}
FIRE=('rebuilt','damaged','replaced','ruin','burned')
LOST=('demolished','fire','flood','storm','collapse','moved','other')
MASONIC=('cornerstone','lodge','both')
TRAILWAY=('one way','round trip','loop')
# Why a place is off the map (tools/off.py; the owner, December 23, 2026): late, a standing building put up after the year
# line that is none of the kinds that stay (tools/agerule.py); modern, a modernist or brutalist one; notwanted, anything else
# that is "not what the Atlas is for". The place's entry and id stay in its list; the build leaves it out.
# nearmiss (the owner, December 26, 2026, on Pasaquan, painted concrete of 1957 to 1986: "ones that don't really fit ... can still
# go on, but they'll be filtered by default. I don't want stuff that's too far out to be in there, but like stuff that's kind of
# close, because it's still interesting"): a place that is close to what the Atlas is for and fits its rule oddly, written up all
# the same and taken off in the same batch, so that it shows only to a reader who switches the places outside the rule on. A near
# miss that is only late says late; nearmiss is for the one no other reason covers.
OFF=('late','modern','notwanted','nearmiss')
KEYS={'material':'walls: '+', '.join(MATERIALS)+" (several with '; ')",
      'style':"the style as a source names it, 80 characters at most (several with '; ')",
      'built_as':'what it was built as, 60 characters at most',
      'now':'what it is now, 60 characters at most',
      'fire':"'<1871 | 1871-10 | 1871-10-08 | c1871 (about) | ? (no date given)> <%s>' (several with '; ')"%'|'.join(FIRE),
      'laid_by':"who laid the cornerstone, in the source's words, 100 characters at most",
      'masonic':'|'.join(MASONIC),
      'kind':"the kind of place (cat), for a place sorted after it was written: one of the app's kinds, as tools/kindrule.py lists them ('library', 'gov', 'house' ...). The build lays it over the place's cat; a place that belongs where it is carries the kind it has. A new place is written with its kind and needs none",
      'lost':"'<1964 | c1960 | 1964-03> <%s>'"%'|'.join(LOST),
      'stars':"how exciting the place is to find, 1 to 5, given by somebody who has read about it (tools/starrule.py has the scale; 5: you would drive two hours for this alone). It wins over the place's own stars= and over the first guess the build works out. Most places are a 2 or a 3; say in the reason who rates it and why",
      'off':'|'.join(OFF)+": the place is taken off the map and why (late: put up after the year line and none of the kinds that stay; modern: modernist or brutalist; notwanted: not what the Atlas is for; nearmiss: close to what the Atlas is for but an odd fit, written up all the same and kept behind the reader's switch). The how says who asked and why. Written and taken back by tools/off.py, never by hand: the build leaves the place out, and its entry and id stay in its list",
      'cost':"what it cost, as the source gives it, with its money ('$85,000')",
      'floors':'a whole number, 1 to 150',
      'height':"a number and ft or m ('120 ft')",
      'bricks':'a whole number',
      'workers':'a whole number',
      'trail':"the trail's name or blazes, as the managing agency gives them, 80 characters at most",
      'trail_len':"how long the walk is, a number and mi or km as the agency's page gives it ('2.5 mi', '4 km')",
      'trail_way':'|'.join(TRAILWAY)+' (what trail_len measures)',
      'trail_gain':"how much it climbs, a number and ft or m ('1400 ft')",
      'trail_look':"for a hike with no length to record: what was read, beginning 'Looked: ' (the manager's page was read and gives none) or 'Later: ' (no page of the manager's could be read: a robot check, a page that would not open, no link to one). Never shown; it keeps the place from being handed out again by facts.py hikes"}
_WHEN=r'(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?'
_NOT=re.compile(r'^(unknown|not known|none|n/?a|\?+|-+|various|unclear)$',re.I)
def _sp(s): return re.sub(r'\s+',' ',str(s)).strip()
def _when_ok(y,m,d): return 1000<=int(y)<=2100 and (m is None or 1<=int(m)<=12) and (d is None or 1<=int(d)<=31)
def _int(v):
    s=re.sub(r'[,\s]','',str(v))
    return int(s) if re.fullmatch(r'\d+',s) else None

def clean(key,value):
    """the value as it is kept: one spelling for one thing. Returns None when it cannot be one for this key."""
    v=_sp(value)
    if key=='material':
        out=[]
        for p in (re.sub(r'\s+',' ',x.strip().lower()) for x in v.split(';')):
            p=SAME_MATERIAL.get(p,p)      # one spelling for one thing
            if p not in MATERIALS: return None
            if p not in out: out.append(p)
        return '; '.join(out) if out else None
    if key=='style':
        ps=[_sp(x) for x in v.split(';') if _sp(x)]
        return '; '.join(ps) if ps and len('; '.join(ps))<=80 and not any(_NOT.match(p) or len(p)<3 for p in ps) else None
    if key in ('built_as','now'): return v if 3<=len(v)<=60 and not _NOT.match(v) else None
    if key=='laid_by': return v if 6<=len(v)<=100 and not _NOT.match(v) else None
    if key=='masonic': return v.lower() if v.lower() in MASONIC else None
    if key=='kind':
        import kindrule      # the one list of kinds; asked for here and not at the top, so the tools that carry this file alone still load it
        return v.lower() if v.lower() in kindrule.KINDS else None
    if key=='off': return v.lower() if v.lower() in OFF else None
    if key=='stars': return v if v in ('1','2','3','4','5') else None
    if key=='fire':
        ev=[]
        for p in (x.strip().lower() for x in v.split(';') if x.strip()):
            if re.fullmatch(r'\? ('+'|'.join(FIRE)+')',p): ev.append(p); continue      # no date given
            m=re.fullmatch(r'(c?)'+_WHEN+r' ('+'|'.join(FIRE)+')',p)
            if not m or not _when_ok(m.group(2),m.group(3),m.group(4)) or (m.group(1) and m.group(3)): return None      # "about" goes with a year alone: about a month is nobody's rough date
            ev.append(p)
        ev=sorted(set(ev),key=lambda p:('9999' if p[0]=='?' else p.split(' ')[0].lstrip('c')))      # oldest first, an undated fire last
        return '; '.join(ev) if ev else None
    if key=='lost':
        m=re.fullmatch(r'(c?)'+_WHEN+r' ('+'|'.join(LOST)+')',v.lower())
        return v.lower() if m and _when_ok(m.group(2),m.group(3),m.group(4)) else None
    if key=='cost':
        return v if 2<=len(v)<=60 and re.search(r'\d',v) and re.search(r'[$£€]|dollars?|pounds?|cents?|francs?|pesos?',v,re.I) else None
    if key=='floors':
        n=_int(v); return str(n) if n is not None and 1<=n<=150 else None
    if key in ('bricks','workers'):
        n=_int(v); return str(n) if n is not None and n>=1 else None
    if key=='height':
        m=re.fullmatch(r'(\d+(?:\.\d+)?) ?(ft|feet|foot|m|metres?|meters?)',v.lower())
        return ('%s %s'%(m.group(1),'ft' if m.group(2)[0]=='f' else 'm')) if m else None
    if key=='trail': return v if 3<=len(v)<=80 and not _NOT.match(v) else None
    if key=='trail_len':
        m=re.fullmatch(r'(\d+(?:\.\d+)?) ?(mi|miles?|km|kilometres?|kilometers?)',v.lower())
        if not m or not 0<float(m.group(1))<=100: return None
        return '%s %s'%(('%.2f'%float(m.group(1))).rstrip('0').rstrip('.'),'mi' if m.group(2)[0]=='m' else 'km')
    if key=='trail_way':
        w={'out and back':'round trip','out-and-back':'round trip','roundtrip':'round trip','return':'round trip','one-way':'one way','each way':'one way'}.get(v.lower(),v.lower())
        return w if w in TRAILWAY else None
    if key=='trail_look': return v if re.match(r'(Looked|Later): \S',v) and 20<=len(v)<=240 else None
    if key=='trail_gain':
        m=re.fullmatch(r'(\d[\d,]*) ?(ft|feet|foot|m|metres?|meters?)',v.lower()); n=_int(m.group(1)) if m else None
        return ('%d %s'%(n,'ft' if m.group(2)[0]=='f' else 'm')) if n and n<=20000 else None
    return None

def problem(key,v):
    """what is wrong with one fact, (value, how it is known), or None"""
    if key not in KEYS: return "'%s' is not a fact the Atlas keeps (it keeps: %s)"%(key,', '.join(KEYS))
    if not isinstance(v,(list,tuple)) or len(v)!=2: return "%s must be (value, 'how it is known')"%key
    c=clean(key,v[0])
    if c is None: return "%s='%s' cannot be kept: it takes %s. The value is a short code, so give the nearest that fits, and keep the source's own words (a second stone, a lining, how the fire went) in the how, the last argument: they are kept with the fact"%(key,str(v[0])[:60],KEYS[key])
    if str(v[0])!=c: return "%s='%s' must be written '%s' (tools/facts.py writes it so)"%(key,v[0],c)
    if len(_sp(v[1]))<12: return "%s: how it is known is too short ('%s', %d characters; a dozen at least). Name the source and what it says, 'Wikipedia: built of local limestone', or give the picture's address"%(key,_sp(v[1]),len(_sp(v[1])))
    return None

def row_problem(row):
    """what is wrong with one place's facts in a facts_*.py file, or None"""
    if not isinstance(row,dict) or not row: return "must be {key: (value, 'how it is known')}"
    for k,v in row.items():
        why=problem(k,v)
        if why: return why
    return None

def merge(files_rows):
    """{id: {key: (value, how)}} from [(file, {id: {...}})]: fact by fact, the later file name wins"""
    out={}
    for f,d in sorted(files_rows,key=lambda x:x[0]):
        for i,row in d.items():
            if isinstance(row,dict): out.setdefault(i,{}).update(row)
    return out

def trail(row):
    """what the map carries of one place's trail facts: [name, length, way, climb], '' for one not on record; None when none is"""
    t=[str((row.get(k) or ('',))[0] or '') for k in ('trail','trail_len','trail_way','trail_gain')]
    return t if any(t) else None
_FL={'rebuilt':'r','damaged':'d','replaced':'p','ruin':'u','burned':'b'}
def fires(value):
    """what the map carries for a fire fact: [[year, letter]] with r rebuilt, d damaged, p an earlier building burned and this
    one replaced it, u a ruin, b burned with nothing said of what came of it. A rough year carries a third number, 1. A fire with no
    date given is not here but in fires_undated(). The place page puts a flame and a few words in the line under the name (fireWords
    in app.js)."""
    out=[]
    for p in str(value or '').split('; '):
        w=p.split(' ')
        if w[-1] not in _FL: continue
        if w[0]=='?': continue                                                      # no date given: carried apart (fires_undated)
        elif w[0][:1]=='c': out.append([int(w[0][1:5]),_FL[w[-1]],1])               # about that year: a third number, 1
        else: out.append([int(w[0][:4]),_FL[w[-1]]])
    return out

def fires_undated(value):
    """the letters of the fires no source dates ('? rebuilt; ? damaged' gives 'dr'), which the map carries as 'fu'. They are kept out
    of fires(): the Android app runs the page code it was built with, and one built before December 23, 2026 would print a year of 0."""
    return ''.join(_FL[p.split(' ')[-1]] for p in str(value or '').split('; ') if p[:2]=='? ' and p.split(' ')[-1] in _FL)

def lost_parts(value):
    """(year, True when only about, how) of a lost value, or None"""
    m=re.fullmatch(r'(c?)'+_WHEN+r' (\w+)',str(value or ''))
    return (int(m.group(2)),bool(m.group(1)),m.group(5)) if m else None

def off(row):
    """why a place's facts say it is off the map ('late', 'modern', 'notwanted', 'nearmiss'), or '' when they do not"""
    v=(row or {}).get('off') if isinstance(row,dict) else None
    return v[0] if isinstance(v,(list,tuple)) and v and v[0] in OFF else ''

def split_off(sites,facts):
    """(the places that stay on the map, those that are off, each with off=[why, who asked and why]) from the built
    places and the merged facts. tools/build_sites.py writes the first to build/sites.json and the second to build/off.json."""
    kept=[]; gone=[]
    for s in sites:
        row=facts.get(s['id']) or {}
        if off(row): gone.append(dict(s,off=[row['off'][0],str(row['off'][1])]))
        else: kept.append(s)
    return (kept,gone) if gone else (sites,[])

def built_problems(ids,built,off):
    """the lines tools/check.py prints when the built site and the place lists disagree. ids: every id in the lists; built: the
    ids in the built site; off: {id: why} for the places taken off the map, which are in their lists and must NOT be in the site"""
    ids=set(ids); out=[]
    miss=sorted(ids-set(built)-set(off)); extra=sorted(i for i in set(built)-ids if not i.startswith('lm-')); still=sorted(set(off)&set(built))
    if miss: out.append('in the place lists but not in the built site (rebuild needed): '+', '.join(miss[:12]))
    if extra: out.append('in the built site but not in the place lists: '+', '.join(extra[:12]))
    if still: out.append('taken off the map (tools/off.py) but still in the built site (rebuild needed): '+', '.join(still[:12]))
    return out

def file_problems(name,facts,ids):
    """the lines tools/check.py prints for one facts_*.py file: a place that does not exist, a row or a value that cannot be kept"""
    if not isinstance(facts,dict): return ['%s: FACTS must be {id: {key: (value, how it is known)}}'%name]
    out=[]
    for i,row in facts.items():
        if i not in ids: out.append('%s: %s is not a place id'%(name,i))
        elif row_problem(row): out.append('%s: %s: %s'%(name,i,row_problem(row)))
    return out
