#!/usr/bin/env python3
"""Ground with nothing left to add, and how a session finds that out before it spends its time (used by tools/choose.py
and tools/gaps.py; test tools/choose_test.py).

Why: on November 25, 2026 the hourly Kansas City sessions kept returning to counties that ten notes in a row had called
worked out. One spent 25 minutes and added two places. Nothing recorded that a region was used up, and each session
measured it afresh with a script of its own.

Two things here, both plain functions with no network:
  gaps(register, atlas, region)   National Register listings in a region that the Atlas does not have (has() says when it
                                  has one). Archaeological sites are left out (most are address-restricted).
  dry_regions(lines, now)         regions marked dry on the "claims" branch in the last 30 days and not taken back.
A region is dry when fewer than LIMIT listings are left (is_dry). A dry mark is one line in claims.txt:
  dry <region> <UTC time> <tag> <listings left>          and the owner or the maintainer takes one back with
  wet <region> <UTC time> <who>
An older copy of choose.py reads neither as a claim: it looks for a time in the second word and finds a region code."""
import os, re, math, datetime, unicodedata
LIMIT=8          # fewer Register listings left than this, and the region is dry
DAYS=30          # a dry mark lapses after this many days: places get listed, sources come back, a session may know better
REDRAWS=2        # how many times one session may give ground up and draw again
NEAR_M=300       # an Atlas place this close to a listing's point is that listing WHEN ITS NAME AGREES (agree() below). Nearness alone
                 # counted until December 23, 2026, and in a downtown it hid most of what was left: 320 listings in Alabama, 532 in Missouri
NAME_M=3000      # and so is one of the same name within this distance (Register points are often a few hundred metres off)
SPOT_M=15        # an Atlas place on the listing's own point is that listing whatever it is called: check.py refuses a second entry this close
CLOSE_M=50       # next door, where the two are one building: a single telling word in common is enough
# The words a building's name shares with every other building's. What is left of a name when these and the town's own name are
# taken out is what tells it from its neighbours: "Marine" in "U.S. Marine Hospital", nothing at all in "First National Bank".
PLAIN=frozenset('''house home homestead residence cottage cabin church chapel cathedral meetinghouse meeting building block row school schoolhouse hall hotel inn tavern bank store shop market
station depot mill farm farmstead barn bridge cemetery historic district site company co inc corporation street st avenue ave road rd lane place no number first second third fourth saint
mount mt north south east west end new city county town township village state united states us national american public library office post court courthouse jail lodge temple masonic memorial park
square commercial comercial residential downtown main boundary increase decrease methodist baptist presbyterian episcopal catholic lutheran christian congregational reformed ame zion african union trinity
hospital theatre theater opera club factory warehouse plant work apartment flat complex museum center centre college university academy institute campus high elementary grade fire firehouse
engine railroad railway passenger freight terminal federal government municipal community brother son mansion estate plantation ranch garage service gas filling exchange armory auditorium
dormitory gymnasium stadium tower water light lighthouse dam canal lock fort camp mission parish rectory parsonage manse convent monastery seminary synagogue congregation society association
room jr sr dr mr mrs gov governor general colonel col captain capt judge rev the and of at on in by for old former ruin remain'''.split())

def _t(s):
    try: return datetime.datetime.strptime(s,'%Y%m%dT%H%M%S').replace(tzinfo=datetime.timezone.utc)
    except ValueError: return None

CLAIM_HOURS=8    # a claim lapses by itself after this long
def live_claims(lines,now=None):
    """claims made in the last CLAIM_HOURS hours and not given up: ground -> ['claimed <time> (<tag>)']. Ground is a region's code
    ('al', 'alb') or, for a claim made by name on one county, '<state key>:<county>' as key() writes it ('al:barbour'). A line is
    '<ground> <UTC time> <tag>'; 'released <UTC time> <tag>' gives a claim up; dry, wet and skip lines are not claims."""
    now=now or datetime.datetime.now(datetime.timezone.utc); out={}; gone=set()
    for l in lines:
        p=l.split()
        if len(p)>=3 and p[0]=='released': gone.add(p[2])
    for l in lines:
        p=l.split()
        if len(p)<3 or p[0] in ('released','dry','wet','skip') or p[2] in gone: continue
        t=_t(p[1])
        if t is None: continue
        if (now-t).total_seconds()<CLAIM_HOURS*3600: out.setdefault(p[0],[]).append('claimed '+p[1]+' ('+p[2]+')')      # no lower bound: a claim stamped a few seconds ahead of this machine's clock is live
    return out
def claim_by_name(regions,taken,region,county,known):
    """What a claim made by name may take: (ground, None), or (None, why not).
    regions: {code: (label, state name, state key)}. taken: ground -> [why], from the live claims and the open pull requests.
    county: None for the whole region, else one county of the region's state. known: the counties the Register has listings in
    there, or None when its list cannot be had (the county is then taken on the session's word).
    A county may be claimed in a state whose region another session holds: that is what naming a county is for. A region or a
    county that somebody holds is refused, with who holds it."""
    code=str(region or '').lower()
    if code not in regions:
        of=sorted(c for c,v in regions.items() if v[2]==code)
        if of: return None,'"%s" is a state with %d regions, not a region. Name one of them: %s.'%(code,len(of),', '.join(of))
        return None,'No region has the code "%s". Run  python3 tools/choose.py  with nothing after it to see the regions and their codes.'%code
    label,sname,st=regions[code]
    if not county:
        if code in taken: return None,'Region %s (%s, %s) is taken: %s. To work beside whoever has it, name a county of it:  --region %s --county "<County>"'%(code,label,sname,'; '.join(taken[code]),code)
        return code,None
    c=re.sub(r'(?i)\s+county$','',str(county).strip())
    if known is not None:
        byfold={re.sub(r'\s+','',k.lower()):k for k in known}
        if re.sub(r'\s+','',c.lower()) not in byfold:
            import difflib
            near=difflib.get_close_matches(c,sorted(known),n=4,cutoff=0.6)
            return None,'The National Register has no listings in a "%s" County of %s. %s'%(c,sname,('Did you mean: '+', '.join(near)+'?') if near else 'The counties it has there: '+', '.join(sorted(known))[:300])
        c=byfold[re.sub(r'\s+','',c.lower())]
    k=key(st,c)
    if k in taken: return None,'%s County, %s is taken: %s. Take another county.'%(c,sname,'; '.join(taken[k]))
    return k,None

def dry_regions(lines,now=None):
    """region -> why, for marks made in the last DAYS days and not taken back by a later 'wet' line"""
    now=now or datetime.datetime.now(datetime.timezone.utc); out={}; when={}
    for l in lines:
        p=l.split()
        if len(p)<3 or p[0] not in ('dry','wet'): continue      # (a 'skip' line is one listing set aside: skipped(), below)
        t=_t(p[2])
        if t is None: continue
        if p[0]=='wet':
            if p[1] in when and t>=when[p[1]]: out.pop(p[1],None); when.pop(p[1],None)
            continue
        if (now-t).total_seconds()>=DAYS*86400: continue
        if p[1] in when and when[p[1]]>t: continue
        left=p[4] if len(p)>4 else '?'
        when[p[1]]=t; out[p[1]]='marked dry %s, %s Register listing(s) left'%(t.strftime('%Y-%m-%d'),left)
    return out

def may_redraw(done): return done<REDRAWS
def is_dry(n): return n<LIMIT

def _words(name):
    """the words of a name, lower case, with accents, apostrophes of either kind and punctuation gone; 'Wilson, John, House'
    and 'John Wilson House' give the same set"""
    s=unicodedata.normalize('NFKD',name or '').encode('ascii','ignore').decode().lower()
    s=re.sub(r"\(.*?\)"," ",s).replace("'","")
    return frozenset(w for w in re.findall(r'[a-z0-9]+',s) if w not in ('the','and','of','a','at','old','former'))

def _m(a,b,c,d): return math.hypot((a-c)*111200,(b-d)*111200*math.cos(math.radians(a)))

def _telling(name,*towns):
    """what tells a name from its neighbours: its words (brackets and all, a plural as its singular, initials dropped) without the
    plain words and without the words of the towns given"""
    def tok(x):
        s=''.join(' ' if unicodedata.category(c)[0] in 'PZ' else c for c in re.sub('[\'\u2018\u2019]','',x or ''))      # a dash of any kind parts two words
        s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
        return frozenset(w[:-1] if len(w)>3 and w.endswith('s') and not w.endswith('ss') else w for w in re.findall(r'[a-z0-9]+',s) if len(w)>1 or w.isdigit())
    t=tok(name)-PLAIN
    for tn in towns: t=t-tok((tn or '').split(',')[0])
    return t
def agree(a,b):
    """two sets of telling words that name one place: all of one among the other's, or two in common"""
    return bool(a) and bool(b) and (a<=b or b<=a or len(a&b)>=2)
def has(r,near):
    """why the Atlas has listing r, given the Atlas places within NAME_M of it as (metres, place) pairs, or '' when it does not.
    Nearness alone is not having it: a place near a listing is that listing when it stands on its point, when its name agrees,
    when it is the town a district belongs to, or when it cites the listing's own reference number."""
    ref=str(r.get('ref','')); district=r.get('k')=='district'
    for d,s in sorted(near,key=lambda x:x[0]):
        if d<=SPOT_M: return 'on its point: '+str(s.get('name',''))
        if d<=NEAR_M:
            a=_telling(r.get('n',''),r.get('town'),s.get('town')); b=_telling('%s %s'%(s.get('name',''),s.get('name2','')),r.get('town'),s.get('town'))
            if agree(a,b) or (d<=CLOSE_M and a&b): return 'the name agrees: '+str(s.get('name',''))
            if district and s.get('cat')=='town': return 'the town is on the Atlas: '+str(s.get('name',''))
        # a building inside a district cites the district's form, so a cited number says nothing about a district
        if not district and len(ref)>=6 and any(re.search(r'(?<!\d)'+re.escape(ref)+r'(?!\d)',str(u)) for x in (s.get('links') or []) for u in x[1:2]): return 'cites its number: '+str(s.get('name',''))
    return ''

def gaps(register,atlas,region,skip=()):
    """Register listings (dicts with n, k, lat, lon, town, county) that fall in `region` and that the Atlas does not have.
    A listing falls in the region of the nearest Atlas place; with no Atlas place within 150 km it is in none."""
    out=[]
    for r in register:
        if r.get('k')=='site' or r.get('lat') is None or str(r.get('ref','')) in skip: continue
        best=None; bd=1e12; near=[]
        for s in atlas:
            if abs(s['lat']-r['lat'])>1.4: continue
            d=_m(r['lat'],r['lon'],s['lat'],s['lon'])
            if d<bd: bd=d; best=s
            if d<=NAME_M: near.append((d,s))
        if region is not None and (best is None or bd>150000 or best['reg']!=region): continue
        w=_words(r['n']); names=[n for n in [_words(s.get('name','')) for d,s in near]+[_words(s.get('name2','')) for d,s in near] if n]
        if w and any(w<=n or (len(n)>=2 and n<=w) for n in names): continue      # the same name within NAME_M: the Atlas has it, its pin is elsewhere
        if has(r,near): continue
        out.append(dict(r,far=int(min(bd,9e8))))
    return out

PLENTY=25        # a county with this many listings left is never called dry: the trouble is the sources, so try others

def key(st,county): return st.lower()+':'+re.sub(r'\s+','',(county or '?').lower())
def can_mark(left): return left<PLENTY

def county_table(g):
    """county -> {'left': listings left, 'lat','lon': their middle}, from gaps(register, atlas, None)"""
    t={}
    for r in g:
        c=r.get('county') or '?'; v=t.setdefault(c,{'left':0,'lat':0.0,'lon':0.0}); v['left']+=1; v['lat']+=r['lat']; v['lon']+=r['lon']
    for v in t.values(): v['lat']/=v['left']; v['lon']/=v['left']
    return t

def next_counties(table,st,dry_now,near=None,rnd=None,n=3):
    """up to n counties worth a batch: LIMIT or more listings left and not marked dry. Near a city (lat, lon): the nearest
    first, so a task tied to a city works outward. Otherwise drawn by lot, weighted by what is left, so sessions started
    together spread out."""
    import random
    c=[(k,v) for k,v in table.items() if k!='?' and v['left']>=LIMIT and key(st,k) not in dry_now]
    if near: return sorted(c,key=lambda kv:_m(near[0],near[1],kv[1]['lat'],kv[1]['lon']))[:n]
    rnd=rnd or random.SystemRandom(); out=[]
    while c and len(out)<n:
        i=rnd.choices(range(len(c)),weights=[v['left']**0.5 for k,v in c],k=1)[0]; out.append(c.pop(i))
    return out

KINDS=('gone','nosource','notwanted','onatlas')      # why one listing is set aside: pulled down; nothing readable about it;
                                                      # not what the Atlas is after (a plain apartment block, a modernist
                                                      # building); already on the Atlas under another name (give its id)
SKIP_DAYS=365
SKIPS=40         # how many listings one session may set aside

def may_skip(done): return done<SKIPS

# A listing set aside is kept in two places since December 23, 2026: on the "claims" branch, as before, and in the session's own
# tools/skip_<four letters>.py, a data-only list that goes out with its pull request:
#   SKIP={'<state key>:<reference number>': (reason, 'YYYYMMDDTHHMMSS' in UTC, why)}
# Some sessions may not push to the claims branch (a thread of a project pushes to its own branch and no other); until then
# such a session lost the record, and the next one read about the same demolished building again.
def skip_problem(k,v):
    """'' when one row of a skip file is well made, else what is wrong with it (tools/check.py asks)"""
    if not re.fullmatch(r'[a-z]{2}:\d{8,9}',str(k)): return "the key must be '<two-letter state key>:<reference number>', such as 'al:84000682'"
    if not isinstance(v,(tuple,list)) or len(v)!=3 or not all(isinstance(x,str) for x in v): return 'is not (reason, time, why)'
    if v[0] not in KINDS: return 'the reason must be one of '+', '.join(KINDS)
    if _t(v[1]) is None: return 'the time must be UTC, written YYYYMMDDTHHMMSS'
    if len(v[2].strip())<4 or len(v[2])>200 or '\n' in v[2]: return 'the why must say something, on one line, in 200 letters at most'
    return ''
def _skip_file(path):
    """the SKIP of one file, read as data and never run; {} when there is none to read"""
    import ast
    try:
        tree=ast.parse(open(path,encoding='utf-8').read())
        d=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and getattr(n.targets[0],'id','')=='SKIP')
    except Exception: return {}
    return d if isinstance(d,dict) else {}
def read_skips(folder):
    """{key: (reason, time, why)} from every skip_*.py in the folder; of two rows for one listing the later stands. A file that
    cannot be read and a row that is wrong are passed over here: check.py is where they are refused."""
    import glob
    out={}
    for f in sorted(glob.glob(os.path.join(folder,'skip_*.py'))):
        for k,v in _skip_file(f).items():
            if skip_problem(k,v): continue
            if k not in out or str(v[1])>=str(out[k][1]): out[k]=tuple(v)
    return out
def skipped_files(folder,now=None):
    """'<state>:<reference number>' -> 'reason why', for listings set aside in a skip file in the last SKIP_DAYS days"""
    now=now or datetime.datetime.now(datetime.timezone.utc)
    return {k:v[0]+' '+v[2] for k,v in read_skips(folder).items() if (now-_t(v[1])).total_seconds()<SKIP_DAYS*86400}
def write_skip(path,key,row):
    """add or replace one listing in a session's own skip file, keeping the rest of it; written whole, then moved into place"""
    cur={k:tuple(v) for k,v in _skip_file(path).items() if not skip_problem(k,v)}; cur[key]=tuple(row)
    if skip_problem(key,cur[key]): raise ValueError('%s: %s'%(key,skip_problem(key,cur[key])))
    text=("# Register listings set aside (tools/choose.py --skip writes this file; the rules are in tools/dry.py).\n"
          "# '<state key>:<reference number>': (gone|nosource|notwanted|onatlas, when in UTC, why). Good for a year.\n"
          "SKIP={\n"+''.join(' %r:%r,\n'%(k,cur[k]) for k in sorted(cur))+"}\n")
    tmp=path+'.part'; open(tmp,'w',encoding='utf-8').write(text); os.replace(tmp,path)

def skipped(lines,now=None):
    """'<state>:<reference number>' -> 'kind why', for listings set aside in the last SKIP_DAYS days. A line is
       skip <state>:<number> <UTC time> <tag> <kind> <why_with_underscores>"""
    now=now or datetime.datetime.now(datetime.timezone.utc); out={}
    for l in lines:
        p=l.split()
        if len(p)<5 or p[0]!='skip' or p[4] not in KINDS: continue
        t=_t(p[2])
        if t is None or (now-t).total_seconds()>=SKIP_DAYS*86400: continue
        out[p[1]]=p[4]+' '+(p[5] if len(p)>5 else '')
    return out
