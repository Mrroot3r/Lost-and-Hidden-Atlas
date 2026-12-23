#!/usr/bin/env python3
"""The rules for when a building was begun and finished (used by tools/built.py, tools/check.py and tools/build_sites.py;
test tools/builtrule_test.py). No network, no files.

WHY (the owner, November 29, 2026): "some buildings really have extremely, extremely fast build times. Like a year or less,
especially when you consider they're in places where masonry can't cure in the winter ... I'd sort of like a way to see
those kinds of buildings", and "I'm skeptical. I don't know anything for sure ... the research is to have it all in one
place and judge it myself by looking at it."

Recorded, each from a source, in tools/built_*.py as a row (ground, stone, done, donek, how, note):
  ground  the day ground was broken                 '1892', '1892-04' or '1892-04-18' ('' when no source says)
  stone   the day the cornerstone was laid          the same
  done    the day it was finished                   the same
  donek   which kind of finish the source means     opened, dedicated, completed, occupied or consecrated
  how     HOW THE DATES ARE KNOWN                   the source and what it says; never worked out from the style or guessed
  note    where sources disagree, the other version and who gives it (both are shown; neither is picked)
  begun   (a seventh part, when given) the day a source says work or construction began, where it names no cornerstone and
          no groundbreaking. The clock starts there only when neither of those is known, and the page says it is a looser date.
A row may instead hold no date at all and a 'how' that begins "Looked: " and says what was read (built.py none): the record
that somebody looked and no source gives a date. It puts nothing on the place; it only keeps the hourly job from asking again.
Worked out here, never typed:
  the build time (span): from the cornerstone to the finish; with no cornerstone date, from the groundbreaking, and the
    page says which. A bare year at either end gives a range, not a number.
  fast: surely a year or less, whatever the size of the building. Twelve calendar months apart counts only when both
    days are known and prove it (June 14 to the next June 14); June to the next June without the days does not.
  the cold months (cold): the months from start to finish whose normal temperature at the nearest weather station is
    under 40 F, the masonry trade's own line for cold-weather work (TMS 602). Known only with a month at both ends.
  "Seems impossible" (seems): fast, with two or more cold building months. It is a JUDGEMENT and always says "seems":
    the temperatures are today's 30-year normals (tools/normals.py), not a record of that winter, and the mark says so.
    The mark is about mortar in the cold, so it is NOT put on a building whose walls are on record (the fact 'material',
    tools/facts_*.py) as wood, log, canvas or metal (cast iron, iron, steel) and nothing else (light()): the owner, December 8, 2026, of a sanatorium of
    tent cottages put up from July to December: "that was only applying for stone and masonry constructions, not wood
    cabins and cottages". Any masonry among the materials, or no material on record, is judged as before. The build
    time, "fast" and the cold months are worked out and shown either way; only the mark is left off."""
import re,datetime
DONE=('opened','dedicated','completed','occupied','consecrated')
COLD_F=40.0; FAST_MONTHS=12; COLD_NEEDED=2
LIGHT=('wood','log','canvas','cast iron','iron','steel','metal')      # walls with no mortar in them. Metal since December 22, 2026: iron lighthouses and a steel lightship were coming out "Seems impossible"
MON=('January','February','March','April','May','June','July','August','September','October','November','December')
_D=re.compile(r'^(1[5-9]\d\d|20[0-2]\d)(?:-(0[1-9]|1[0-2])(?:-(0[1-9]|[12]\d|3[01]))?)?$')
def parse(d):
    m=_D.match(str(d or '').strip())
    if not m: return None
    y,mo,da=int(m.group(1)),(int(m.group(2)) if m.group(2) else None),(int(m.group(3)) if m.group(3) else None)
    if da:
        try: datetime.date(y,mo,da)
        except ValueError: return None
    return (y,mo,da)
def date_ok(d): return parse(d) is not None
def _lohi(p):      # the earliest and latest month a date can mean, as a count of months
    y,m,_=p; return (y*12+(m or 1)-1, y*12+(m or 12)-1)
def _parts(row):
    """(ground, stone, done, donek, how, note, begun) as stripped strings, or None when the row is not six or seven parts"""
    if not isinstance(row,(tuple,list)) or len(row) not in (6,7): return None
    r=[str(x or '').strip() for x in row]
    return r+[''] if len(r)==6 else r
def _start(row):
    # the cornerstone first, then the groundbreaking; only with neither, the day a source says work began (a looser date:
    # sources use "began" for anything from clearing the site to the first wall, and the page says so)
    g,c=str(row[0] or '').strip(),str(row[1] or '').strip(); b=str(row[6] or '').strip() if len(row)>6 else ''
    return ('stone',c) if c else (('ground',g) if g else (('begun',b) if b else (None,'')))
def row_problem(row):
    if _parts(row) is None: return 'a row is (ground, stone, done, donek, how, note) with, when a source gives it, a seventh part: the day work began'
    g,c,f,k,how,note,bg=_parts(row)
    if not (g or c or f or bg):
        # no date at all is allowed for one thing only: the record that somebody read the sources and found none (built.py none)
        if how.startswith(LOOKED): return None if len(how)>=len(LOOKED)+12 else 'say what you read and that it gives no date (a dozen characters at least)'
        if how.startswith(LATER): return None if len(how)>=len(LATER)+12 else 'say which page would not open and what it answered (a dozen characters at least)'
        return 'give a date: when ground was broken, when the cornerstone was laid or when it was finished'
    for nm,d in (('ground',g),('stone',c),('done',f),('begun',bg)):
        if d and not date_ok(d): return "%s '%s' is not a date: write 1892, 1892-06 or 1892-06-14"%(nm,d)
    if f and k not in DONE: return "say which finish the source means (donek): "+', '.join(DONE)
    seq=[(nm,parse(d)) for nm,d in (('ground',g),('stone',c),('done',f)) if d]
    for (n1,a),(n2,b) in zip(seq,seq[1:]):
        if _lohi(b)[1]<_lohi(a)[0]: return 'the dates run backwards: %s is after %s'%(n1,n2)
    if bg and f and _lohi(parse(f))[1]<_lohi(parse(bg))[0]: return 'the dates run backwards: work began after it was finished'
    if len(how)<12: return "how the dates are known is too short ('%s', %d characters; a dozen at least): name the source and what it says, 'Wikipedia: cornerstone laid June 14, 1892'"%(how,len(how))
    if re.search(r'\b(probably|perhaps|presumably|likely|i think|guess|judging by|from the style|about then|must have)\b',how,re.I): return 'how the dates are known reads as a guess: give the source, or leave the date out'
    if len(note)>300: return 'the note is too long (300 characters at most)'
    return None
import lookrule as _L
LOOKED=_L.LOOKED      # how a row begins that records only that somebody looked: the hourly job does not hand that place out again
LATER=_L.LATER        # ... and one that records a page that would not open: the place is handed out again (tools/lookrule.py)
NOT_ASKED=('town','lidar','burial','canal')      # kinds the job does not ask about: not one building with a first stone and a finish
def looked(row):
    """a row with no date, written by built.py none: the sources were read and give no date"""
    if _parts(row) is None: return False
    g,c,f,k,how,note,b=_parts(row)
    return not (g or c or f or b) and (how.startswith(LOOKED) or how.startswith(LATER))
def later(row):
    """a row with no date whose words say a page would not open: the look was never really made (tools/lookrule.py)"""
    return looked(row) and _L.kind(_parts(row)[4])=='later'
def cls(row):
    """2 a row with dates, 1 a look that read its sources, 0 a look that met a shut page"""
    return 0 if later(row) else (1 if looked(row) else 2)
def merge(files_rows):
    """({id: the row that counts}, {id: failed tries}) from [(file, rows)]: dates win over any look, whatever the file"""
    return _L.merge(files_rows,cls)
def waiting(S,files_rows):
    """the places the dates job may hand out: nobody has looked, or the page failed fewer than lookrule.TRIES times"""
    rows,tries=merge(files_rows)
    return [s for s in S if wants(s) and _L.handout(s['id'],rows,tries,cls)]
def tried(S,files_rows):
    """the places behind a page that would not open, resting ones too, until it has failed lookrule.LAST times in all: for a session with another road to the page (the owner's own browser)"""
    rows,tries=merge(files_rows)
    return [s for s in S if wants(s) and s['id'] in rows and cls(rows[s['id']])==0 and tries.get(s['id'],0)<_L.LAST]
def wants(s):
    """is this place one the dates job asks about? A building that stands or is a ruin, with no dates yet"""
    return not str(s.get('id','')).startswith('lm-') and s.get('st') in ('standing','ruins') and s.get('cat') not in NOT_ASKED and not s.get('bd')
def rank(s):
    """0 first: built within one to three calendar years by its 'years', with a source to read; then others with a source; last, none"""
    y=re.findall(r'(?<!\d)(1[5-9]\d\d|20[0-2]\d)(?!\d)',str(s.get('years') or '')[:40]); link=bool(s.get('links'))
    short=bool(y) and 0<=(int(y[1]) if len(y)>1 else int(y[0]))-int(y[0])<=2
    return 0 if short and link else (1 if link else 2)
def span(row):
    """{'from': 'stone' or 'ground', 'lo': the fewest months it can have taken, 'hi': the most}, or None with an end missing"""
    kind,st=_start(row); f=str(row[2] or '').strip()
    if not kind or not f: return None
    a,b=parse(st),parse(f)
    if not a or not b: return None
    lo=max(1,_lohi(b)[0]-_lohi(a)[1]); hi=max(1,_lohi(b)[1]-_lohi(a)[0])
    return {'from':kind,'lo':lo,'hi':hi}
def fast(row):
    # SURELY a year or less. Twelve calendar months apart is a year or less only when both days are known and the
    # finish is not later in its month than the start: June to the next June can be the 1st to the 30th, thirteen months
    # but a day, and July 16 to the next July 17 is a year and a day.
    s=span(row)
    if not s or s['hi']>FAST_MONTHS: return False
    if s['hi']<FAST_MONTHS: return True
    a,b=parse(_start(row)[1]),parse(str(row[2] or '').strip())
    return bool(a[2] and b[2] and b[2]<=a[2])
def cold(row,normals):
    """the building months, in order, whose normal is under 40 F; None when a month is missing at either end or there is no station"""
    kind,st=_start(row); a,b=parse(st) if kind else None,parse(str(row[2] or '').strip())
    if not a or not b or not a[1] or not b[1] or not normals or len(normals)!=12: return None
    out=[]; k=a[0]*12+a[1]-1; end=b[0]*12+b[1]-1
    if end-k>240: return None
    while k<=end:
        m=k%12+1
        if normals[m-1]<COLD_F and m not in out: out.append(m)
        k+=1
    return out
def light(material):
    """are the walls on record, and on record as nothing but wood, log, canvas or metal? (material: the fact's value, several with '; ')"""
    m=[x.strip() for x in str(material or '').split(';') if x.strip()]
    return bool(m) and all(x in LIGHT for x in m)
def seems(row,normals,material=None):
    c=cold(row,normals); return fast(row) and c is not None and len(c)>=COLD_NEEDED and not light(material)
def _date_words(d):
    y,m,da=parse(d); return ('%s %d, %d'%(MON[m-1],da,y)) if da else (('%s %d'%(MON[m-1],y)) if m else str(y))
def _long(s):
    lo,hi=s['lo'],s['hi']
    if lo==hi:
        y,m=divmod(lo,12)
        if y==0: return '%d month%s'%(m,'' if m==1 else 's')
        return ('%d year%s'%(y,'' if y==1 else 's'))+((' %d month%s'%(m,'' if m==1 else 's')) if m else '')
    n=-(-hi//12); return 'under a year' if n<=1 else 'under %d years'%n
def words(row):
    """the line the place page shows"""
    g,c,f,k=[str(x or '').strip() for x in row[:4]]; kind,st=_start(row)
    bits=[]
    if kind: bits.append({'stone':'cornerstone ','ground':'ground broken ','begun':'work begun '}[kind]+_date_words(st))
    if f: bits.append(k+' '+_date_words(f))
    s=span(row)
    if s: return 'Built in '+_long(s)+': '+', '.join(bits)
    t=', '.join(bits); return t[:1].upper()+t[1:]
def site(row,normals,station,material=None):
    """what build_sites.py puts on a place as 'bd' (the app shows it and filters by it); material is the place's wall-material fact, if it has one"""
    g,c,f,k,how,note,bg=_parts(row)
    if not (g or c or f or bg): return None      # somebody looked and found no date: nothing goes on the place
    b={'t':words(row),'w':how}
    for key,v in (('g',g),('c',c),('f',f),('n',note),('b',bg)):
        if v: b[key]=v
    if f: b['k']=k
    s=span(row)
    if s:
        b['lo'],b['hi'],b['s']=s['lo'],s['hi'],s['from']
        if fast(row): b['q']=1
        cm=cold(row,normals)
        if cm is not None:
            b['cm']=cm; b['st']=station or ''
            if seems(row,normals,material): b['i']=1
    return b
