#!/usr/bin/env python3
"""Checks a repository clone before a change is proposed. No network, standard library only.
   python3 source/tools/check.py [path-to-repo] [--sources]
   python3 tools/check.py --workspace                (from the workspace, before publish.sh)
--sources: check the place lists, the ledger and the privacy rule only, and skip "the built site matches the sources".
That is for a branch that carries sources alone; GitHub builds the site and runs the full check (tools/ci_build.sh).
--workspace: the same checks on the lists where a session writes them (the workspace's tools/ and src/), so a mistake shows
before publish.sh has copied anything into the clone and made a branch. The note file and the built site are not checked
there: publish.sh and GitHub do that.
Exit code 1 on any error. Warnings are for a person to read."""
import sys,os,re,json,glob,importlib,math
import brickrule, dupes, legorule, archrule, stonerule, builtrule, leadrule, factrule, starrule
import kindrule
import agerule
SRC_ONLY='--sources' in sys.argv; _args=[a for a in sys.argv[1:] if not a.startswith('--')]
# --workspace (December 21, 2026; test: tools/check_ws_test.py). A workspace keeps the files a clone has under source/ in
# folders of its own (tools/, src/, build/, lidar/), so a folder of links is laid out the way a clone is, checked as
# "sources only" and cleared away. Until then a mistake showed only after publish.sh had made the branch.
WS=None
if '--workspace' in sys.argv:
    import tempfile,atexit,shutil
    WS=os.path.abspath(_args[0]) if _args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not (os.path.isdir(os.path.join(WS,'tools')) and os.path.isdir(os.path.join(WS,'src'))): sys.exit('check.py --workspace checks a workspace, a folder with tools/ and src/ in it (setup.sh makes one); %s is not one'%WS)
    REPO=tempfile.mkdtemp(prefix='atlas-check-'); atexit.register(shutil.rmtree,REPO,True); SRC_ONLY=True
    os.makedirs(os.path.join(REPO,'source')); os.makedirs(os.path.join(REPO,'data'))
    for _a in ('tools','src','build','lidar'):
        if os.path.isdir(os.path.join(WS,_a)): os.symlink(os.path.join(WS,_a),os.path.join(REPO,'source',_a))
    if os.path.exists(os.path.join(WS,'build','lines.json')): os.symlink(os.path.join(WS,'build','lines.json'),os.path.join(REPO,'data','lines.json'))
    try: _cl=open(os.path.join(WS,'.repo'),encoding='utf-8').read().strip()      # the clone this workspace was set up from: its notes are the ones on main
    except OSError: _cl=''
    if _cl and os.path.isdir(os.path.join(_cl,'notes')): os.symlink(os.path.join(_cl,'notes'),os.path.join(REPO,'notes'))
    if _cl and os.path.isdir(os.path.join(_cl,'source','photos')): os.symlink(os.path.join(_cl,'source','photos'),os.path.join(REPO,'source','photos'))      # the owner's own photographs are kept in the clone only
else: REPO=os.path.abspath(_args[0] if _args else os.path.join(os.path.dirname(__file__),'..','..'))
T=os.path.join(REPO,'source','tools'); sys.path.insert(0,T); sys.dont_write_bytecode=True
if not os.path.isdir(T): sys.exit('check.py checks a clone of the repository: give its path, e.g.  python3 tools/check.py /home/claude/<clone> --sources ; or, from a workspace, check its own lists before publishing with  python3 tools/check.py --workspace  (%s has no source/tools)'%REPO)
# Before a single place list is run: prove that each one is only data. A list that holds anything else stops the check here.
import safe_data; safe_data.must(T)
err=[]; warn=[]
ST='ruins traces standing marker gone water'.split(); PREC='exact site area'.split()
EFF='drive walk hike boat'.split(); CONF=('', 'verified','mixed','lead')
app=open(os.path.join(REPO,'source','src','app.js'),encoding='utf-8').read()
CAT=re.findall(r"(\w+):\['[^']+','#[0-9a-f]{6}'\]",re.search(r'const CAT=\{[^\n]*\};',app).group(0))      # the kinds of place: app.js holds the one list
if len(CAT)<10: sys.exit('check.py could not read the kinds of place (const CAT) from app.js')
_acc=re.search(r'const ACC=\{[^\n]*?\};',app); ACC=re.findall(r"(\w+):'",_acc.group(0)) if _acc else []      # and the access types
if len(ACC)<5: sys.exit('check.py could not read the access types (const ACC) from app.js')
from states import REG,HUBS,REG_STATE
OUTL=json.load(open(os.path.join(REPO,'source','build','states.json'))) if os.path.exists(os.path.join(REPO,'source','build','states.json')) else {}
def _in(r,x,y):
    ins=False; n=len(r)//2; j=n-1
    for i in range(n):
        xi,yi,xj,yj=r[2*i],r[2*i+1],r[2*j],r[2*j+1]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: ins=not ins
        j=i
    return ins
def states_at(lat,lon):
    """every state whose outline holds the point: the outlines are coarse and overlap along shores and rivers"""
    return [k for k,rs in OUTL.items() if any(_in(r,lon,lat) for r in rs)]
def state_of(lat,lon):
    s=states_at(lat,lon); return s[0] if s else None
# How far over a state line a pin may sit and only be warned about. The outlines are the Census Bureau's 1:20,000,000 file, cut down
# again (Ohio is 98 points), and along a big river they wander: downtown East Liverpool, Ohio is 1.1 km inside "West Virginia" and
# downtown Steubenville 0.8 km. At 1 km a researched place was refused (November 24, 2026); 3 km clears every river town tried.
EDGE=3000
# Out on a lake or a bay the outlines follow no boundary at all: Lake St. Clair Light stands in Michigan's half of the lake, more
# than 3 km from either shore, the coarse outline of Ontario covers the spot, and the light was refused and left off the map
# (December 22, 2026). A place of the kind 'light' up to WATER metres from its own state's outline is warned about, to be looked at
# and accepted like any state-line pin; anything else there, and a light further off, is still an error (tools/check_ok_test.py).
WATER=25000
CITY_REG={'kcmo':(39.10,-94.58,60,'Kansas City, Missouri','mo')}      # region: (lat, lon, km, what it is, the region for everything further out)
def near_state(lat,lon,k,m=1000):
    """is the point within m metres of state k's outline? The outlines are simplified to about a kilometre and run a few
    hundred metres off border rivers (the Salmon Falls at South Berwick, the Connecticut), so a pin on the right bank can
    fall just outside its own state."""
    import math
    kx=math.cos(math.radians(lat))*111320; ky=110540
    for r in OUTL.get(k,[]):
        n=len(r)//2
        for i in range(n):
            ax,ay,bx,by=(r[2*i]-lon)*kx,(r[2*i+1]-lat)*ky,(r[2*((i+1)%n)]-lon)*kx,(r[2*((i+1)%n)+1]-lat)*ky
            dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy; t=max(0,min(1,-(ax*dx+ay*dy)/L)) if L else 0
            if (ax+t*dx)**2+(ay+t*dy)**2<=m*m: return True
    return False
_SORTED=[None]
def _sorted():
    """the ids of the places whose kind is on file as a fact (tools/facts_*.py): read once, as text, before any list is run"""
    if _SORTED[0] is None:
        import lookrule
        try: _SORTED[0]={i for f,d in lookrule.read(os.path.join(T,'facts_*.py'),'FACTS') for i,row in d.items() if isinstance(row,dict) and row.get('kind')}
        except Exception: _SORTED[0]=set()
    return _SORTED[0]
_RATED=[None]
def _rated():
    """the ids a facts file gives stars (tools/starrule.py): read once, as text, like the kinds above"""
    if _RATED[0] is None:
        import lookrule
        try: _RATED[0]={i for f,d in lookrule.read(os.path.join(T,'facts_*.py'),'FACTS') for i,row in d.items() if isinstance(row,dict) and row.get('stars')}
        except Exception: _RATED[0]=set()
    return _RATED[0]
_OFFS=[None]
def _offs():
    """{id: why} for the places a facts file says are off the map (tools/off.py): read once, as text, like the kinds above"""
    if _OFFS[0] is None:
        import lookrule, factrule
        try: _OFFS[0]={i:factrule.off(row) for i,row in factrule.merge(lookrule.read(os.path.join(T,'facts_*.py'),'FACTS')).items() if factrule.off(row)}
        except Exception: _OFFS[0]={}
    return _OFFS[0]
mk=open(os.path.join(T,'make.py'),encoding='utf-8').read()
TAGS=set(re.findall(r"^ \['(\w+)',",mk,re.M))|{'now'}
BOUNDS=[float(x) for x in re.search(r"MAXB=\[\[([\d.,\-\[\]]+)\]\]",app).group(1).replace('[','').replace(']','').split(',')]
# ---- place lists ----
# python3 tools/check.py <clone> --where <lat> <lon> <region> [kind]: what the state-line check would say of one pin, for a session
# that wants to know before it writes the place up
if '--where' in sys.argv:
    _i=sys.argv.index('--where'); _la,_lo,_rg=float(sys.argv[_i+1]),float(sys.argv[_i+2]),sys.argv[_i+3]; _w=REG_STATE.get(_rg); _s=states_at(_la,_lo)
    if _rg not in REG: print(f"error: region '{_rg}' is not listed in tools/states.py")
    elif not _w or _w in _s: print(f"ok: the pin is in {_w or 'a region with no state'}")
    elif near_state(_la,_lo,_w,EDGE): print(f"warning: the outlines put the pin in {_s[0] if _s else 'no state'}, within {EDGE//1000} km of {_w}'s line: fine if it is on the {_w} side on the aerial")
    elif sys.argv[_i+4:_i+5]==['light'] and near_state(_la,_lo,_w,WATER): print(f"warning: the pin is just outside {_w}'s outline, out on the water where the coarse outlines follow no boundary (they put it in {_s[0] if _s else 'no state'}): fine if the light stands in {_w}'s waters on the chart or the aerial")
    elif not _s and near_state(_la,_lo,_w,150000): print(f"warning: the pin is outside every state's outline, as an island or a shore can be: fine if it is on {_w}'s shore")
    else: print(f"error: the pin is in {_s[0] if _s else 'no listed state'} but region '{_rg}' belongs to {_w}")
    sys.exit(0)
ids={}; WAS={}      # WAS: old id -> the place that says it replaces it (was=)
def seen(i,where):
    if i in ids: err.append(f"duplicate id '{i}' in {where} and {ids[i]}: add a town or state suffix to the new one")
    ids[i]=where
from data_a import A
ALLP=[]      # every entry with the list it is in, for the guard against one place entered twice (tools/dupes.py)
for r in A: seen(r[1],'data_a'); ALLP.append(('data_a',dict(id=r[1],name=r[2],town=r[3],lat=r[7],lon=r[8],apart=r[13].get('apart',''))))
from data_b import B
for b in B: seen(b['id'],'data_b'); ALLP.append(('data_b',b))
keys=set(); stamps=[]
for f in sorted(glob.glob(os.path.join(T,'data_*.py'))):
    name=os.path.basename(f)[:-3]
    if name in('data_a','data_b'): continue
    if not os.path.exists(f): continue      # gone since the folder was listed (tools/safe_data.py)
    m=importlib.import_module(name)
    for need in('BATCH','PLACES','PIN_NOTES'):
        if not hasattr(m,need): err.append(f'{name}: missing {need}')
    if not hasattr(m,'PLACES'): continue
    k=getattr(m,'BATCH',{}).get('key')
    if 'TODO' in str(getattr(m,'BATCH',{}).get('label','')): err.append(f'{name}: the batch label still says TODO')
    if k in keys: err.append(f'{name}: batch key {k} is already used')
    _ad=str(getattr(m,'BATCH',{}).get('added',''))
    if _ad:
        import datetime as _dt
        _now=_dt.datetime.now(_dt.timezone.utc).replace(tzinfo=None)
        try:
            _t=_dt.datetime.strptime(_ad,'%Y-%m-%d %H:%M' if len(_ad)>10 else '%Y-%m-%d')
            if _t>_now+_dt.timedelta(minutes=10): err.append(f"{name}: BATCH 'added' is {_ad}, which is in the future (it is {_now:%Y-%m-%d %H:%M} UTC now). Use the time printed by: date -u '+%Y-%m-%d %H:%M'")
            stamps.append((_ad if len(_ad)>10 else _ad+' 00:00',name))
        except ValueError: err.append(f"{name}: BATCH 'added' must look like '2026-11-17 06:27' (UTC), not '{_ad}'")
    keys.add(k)
    for p in m.PLACES:
        i=p['id']; w=f'{name}:{i}'; seen(i,name)
        ALLP.append((name,p))
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',i): err.append(f'{w}: id must be lowercase words joined by hyphens')
        # red brick (GUIDE.md section 4): every place written since November 19, 2026 says yes, some, no, or ? for not checked
        for _o in ([p['was']] if isinstance(p.get('was'),str) and p.get('was') else list(p.get('was') or [])):      # this entry replaces an older, thinner one for the same place
            if not isinstance(_o,str) or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',_o) or _o==i: err.append(f"{w}: was='{_o}' must be the id of the older entry this one replaces")
            elif _o in WAS: err.append(f"{w}: was='{_o}', but {WAS[_o]} already replaces it")
            else: WAS[_o]=w
        # the kind of place: a church filed as a civic building, or a road bridge as one, is the commonest slip (GUIDE.md section 4 says what each kind holds)
        if p['cat'] in('civic','landmark','inst') and re.search(r'\b(church|meeting ?house|synagogue|cathedral|basilica|chapel)\b',p['name'],re.I) and not re.search(r'\b(park|street|centre|center|grange|academy|courthouse|museum of|hall, )\b',p['name'],re.I) and _ad[:10]>='2026-11-19': warn.append(f"{w}: the name reads as a place of worship but cat='{p['cat']}'. A church, meeting house, synagogue or chapel is cat='worship', standing or not; keep '{p['cat']}' only if the entry is really about something else")
        if p['cat']=='civic' and re.search(r'\bbridge\b',p['name'],re.I) and _ad[:10]>='2026-11-19': warn.append(f"{w}: a road bridge is cat='bridge' and a covered bridge cat='cbridge' (a railway bridge is 'rail'), not 'civic'")
        # Civic and "Houses, bridges & landmarks" were split on December 21, 2026 (tools/kindrule.py): a place written after that whose
        # name plainly says one of the new kinds is written with it, not left for the sorting tool
        if _ad[:10]>='2026-12-23' and p['cat'] in kindrule.FROM and p['id'] not in _sorted():      # a place the sorting tool has since given its kind (the fact "kind") has been answered
            _kk=kindrule.sort({'name':p['name'],'cat':p['cat'],'new':k})
            if _kk[0]: warn.append(f"{w}: the name reads as cat='{_kk[0]}' ({kindrule.LABEL[_kk[0]]}), not '{p['cat']}' (GUIDE.md section 4, the kinds of place)")
        # The year line (tools/agerule.py; the owner, December 23, 2026, on a diner of 1953: "a lot of post-World War II stuff"): a
        # standing place whose every date is after 1945 is warned about unless it is a fire tower or a covered bridge. A late building
        # in an old style, or an abandoned one still standing, is spoken for with tools/unchecked.py --ok; anything else is left out.
        if _ad[:10]>='2026-12-24' and p['id'] not in _offs():      # one that has been taken off the map has had its answer
            _lw=agerule.warning(p)
            if _lw: warn.append(f"{w}: {_lw}")
        _tip=p.get('tip') or ''      # a place that began as a reader's lead carries the day it was sent (GUIDE.md section 15)
        if _tip and not(re.fullmatch(r'20\d\d-[01]\d-[0-3]\d',_tip) and _tip<=_ad[:10]): err.append(f"{w}: tip='{_tip}' must be the day the reader sent it, as YYYY-MM-DD, and not after the batch's own date")
        _bk=p.get('brick') or ''
        if _bk not in ('','yes','some','no','?'): err.append(f"{w}: brick='{_bk}' must be yes, some, no or ? (not checked)")
        # A region named for one city is for that city and the country close round it. Missouri began as Kansas City alone (region
        # kcmo), so sessions filed St. Louis, Hannibal and the capitol under it; 66 places were refiled on November 27, 2026.
        if p.get('reg') in CITY_REG and math.hypot((p['lat']-CITY_REG[p['reg']][0])*111.2,(p['lon']-CITY_REG[p['reg']][1])*111.2*math.cos(math.radians(p['lat'])))>CITY_REG[p['reg']][2]:
            err.append(f"{w}: reg='{p['reg']}' is the region for {CITY_REG[p['reg']][3]} and the country within {CITY_REG[p['reg']][2]} km of it, and this pin is further off: use reg='{CITY_REG[p['reg']][4]}'")
        _sp2=stonerule.place_problem(p)      # the words cut on the building, where given (tools/stonerule.py)
        if _sp2: err.append(f"{w}: {_sp2}")
        _ap2=archrule.place_problem(p)      # who designed or built it, where given (tools/archrule.py)
        if _ap2: err.append(f"{w}: {_ap2}")
        _lp2=legorule.place_problem(p)      # "Legos" and triglyphs, where given (tools/legorule.py)
        if _lp2: err.append(f"{w}: {_lp2}")
        # Stars: how exciting the place is to find, 1 to 5 (tools/starrule.py; the owner, December 25, 2026). The session that
        # read about a place judges it better than the build's first guess, so a new place that gives none is warned about.
        _st2=starrule.place_problem(p)
        if _st2: err.append(f"{w}: {_st2}")
        if p.get('stars') in (None,'') and _ad[:10]>='2026-12-27' and p['id'] not in _rated() and p['id'] not in _offs():
            warn.append(f"{w}: no stars=. Say how exciting it is to find, 1 to 5: {starrule.SCALE}. Most places are a 2 or a 3")
        _bp=brickrule.place_problem(p)      # the brick's colour and a fire-brick source, where given (tools/brickrule.py)
        if _bp: err.append(f"{w}: {_bp}")
        if not _bk and _ad[:10]>='2026-11-19': err.append(f"{w}: no brick=. Say whether red brick can be seen there: brick='yes' (mostly brick), 'some' (part brick), 'no', or '?' if no source or picture settles it")
        for fld,ok in(('cat',CAT),('st',ST),('prec',PREC),('acc',ACC),('eff',EFF)):
            if p[fld] not in ok: err.append(f"{w}: {fld}='{p[fld]}' is not one of {' '.join(ok)}")
        if p['reg'] not in REG: err.append(f"{w}: region '{p['reg']}' is not listed in tools/states.py")
        if (p.get('conf') or '').lower() not in CONF: err.append(f"{w}: conf='{p['conf']}' must be empty, 'mixed' or 'lead'")
        # 'verified' is what an empty conf means (build_sites.py writes it), and the guide asks for empty: it was taken without a word
        # until the Schoharie County pass of December 26, 2026 said so, by when fifty entries had it. Harmless, so a warning.
        elif (p.get('conf') or '').lower()=='verified' and _ad[:10]>='2026-12-27': warn.append(f"{w}: conf='verified' says nothing: leave conf empty for an entry that is sourced (it then counts as verified), and write 'mixed' or 'lead' when it is not")
        for t in [x for x in p['tags'].split(',') if x]:
            if t not in TAGS: err.append(f"{w}: tag '{t}' is not a series tag ({' '.join(sorted(TAGS))})"+(" (a burial ground's series tag is cemeteries; burial is a category)" if t=='burial' else " (a railroad building's series tag is stations; a freight house or a line fits none: leave tags empty)" if t=='rail' else " ('"+t+"' is a category, cat=, not a tag)" if t in CAT else ''))
        if not(BOUNDS[0]<=p['lat']<=BOUNDS[2] and BOUNDS[1]<=p['lon']<=BOUNDS[3]): err.append(f"{w}: pin {p['lat']},{p['lon']} is outside the map bounds; widen maxBounds in app.js if this is a new area")
        sts=states_at(p['lat'],p['lon']); stt=sts[0] if sts else None; want=REG_STATE.get(p['reg'])
        if want and want not in sts and near_state(p['lat'],p['lon'],want,EDGE): warn.append(f"{w}: the pin is just outside {want}'s outline, which is coarse along borders; fine if the pin is on the {want} side on the aerial")
        # a pin in no state's outline at all is at sea by the outlines' reckoning: an island or a shore they leave out (the Dry Tortugas, Ship
        # Island, Dauphin Island and Mobile Point all stopped a session). If its own state's outline is within 150 km it is taken for that
        # state's island or shore and only warned about; a pin inside ANOTHER state's outline is still an error.
        elif want and not sts and near_state(p['lat'],p['lon'],want,150000): warn.append(f"{w}: the pin is outside every state's outline, as an island or a stretch of coast can be (the outlines are coarse); fine if it is on {want}'s shore or one of its islands on the aerial")
        elif want and want not in sts and p['cat']=='light' and near_state(p['lat'],p['lon'],want,WATER): warn.append(f"{w}: the pin is just outside {want}'s outline, out on the water where the coarse outlines follow no boundary (they put it in {stt or 'no state'}); fine if the light stands in {want}'s waters on the chart or the aerial")
        elif p['reg'] in REG_STATE and want not in sts: err.append(f"{w}: the pin is in {stt or 'no listed state'} but region '{p['reg']}' belongs to {REG_STATE[p['reg']]}; check the coordinate and the region")
        if p.get('th') and not(isinstance(p['th'],(list,tuple)) and len(p['th'])==2): err.append(f'{w}: th must be [lat, lon]')
        if not p['story'].strip(): err.append(f'{w}: empty story')
        # a drafted place (tools/lidar.py draft) is not finished while any of its text still says TODO
        if any('TODO' in str(p.get(k) or '') for k in ('id','name','town','reg','years','story','look','hook','accn')) or 'TODO' in str(m.PIN_NOTES.get(i) or ''): err.append(f'{w}: a text still says TODO; finish the draft (LIDAR.md step 6)')
        if not m.PIN_NOTES.get(i): err.append(f'{w}: no pin note saying where the coordinate came from')
        if not p.get('links') and (p.get('conf') or '')!='lead': err.append(f"{w}: no source link (allowed only when conf='lead')")
        for l in p.get('links') or []:      # a link is [label, address]; the address opens in the reader's browser, so it must be a web address and nothing else
            if not(isinstance(l,(list,tuple)) and len(l)==2 and all(isinstance(x,str) for x in l) and l[0].strip()): err.append(f"{w}: a link must be [label, address], both text: {str(l)[:80]}"); continue
            if not re.match(r'https?://[^\s<>"]+$',l[1]) and not re.match(r'https?://[^<>"\n\r\t]+$',l[1]): err.append(f"{w}: the link '{l[0][:40]}' is not a web address (it must begin http:// or https:// and hold no < > or quote marks): {l[1][:80]}")
            elif ' ' in l[1]: warn.append(f"{w}: the link '{l[0][:40]}' has a space in its address; write %20")
            # W() of data_ma.py turns a title into an address, so a title handed to it already encoded ("B%27Nai") comes out with %2527 and
            # names a page that does not exist (December 27, 2026). Only the path is looked at: a query may hold %25 honestly (a LIKE '%25...').
            elif re.search(r'%25[0-9A-Fa-f]{2}',l[1].split('?')[0]) and _ad[:10]>='2026-12-27': warn.append(f"{w}: the link '{l[0][:40]}' has %25 before another code in its address ({re.search(r'%25[0-9A-Fa-f]{2}',l[1]).group(0)}): it looks encoded twice, and such an address names a page that is not there. Give W() the title as it is written (W(\"B'Nai Israel\")), or write the address with the one code; open it to be sure")
        if p['acc'] in('ask','view','permit','boat') and not p.get('accn'): warn.append(f'{w}: access is {p["acc"]} but there is no access note')
        # when it is open (GUIDE.md section 4, "Access and hours"): a place you go into at set times is acc='open' and says its hours
        _h=(p.get('hours') or '').strip()
        if len(_h)>180: err.append(f"{w}: hours= is {len(_h)} characters; it is one row on the page, so keep it to the days and times (180 at most) and put the rest in the access note")
        if p['acc']=='open' and p['st']=='standing' and not _h and _ad[:10]>='2026-11-20': warn.append(f"{w}: open to visitors but no hours=. Give them as the place's own page does (hours='Thu to Sun 11 to 4, May to October'), or hours='?' when no page you read gives any")
        if p['acc']=='public' and p['st']=='standing' and _ad[:10]>='2026-11-20' and re.search(r"\b(museum|inn|tavern|theat(?:er|re)|opera house|playhouse|library|brewery|diner|restaurant)\b",p['name'],re.I) and not re.search(r'\b(site|ruins?|park|street|district|village|museums)\b',p['name'],re.I): warn.append(f"{w}: the name reads as a place you go into at set times; that is acc='open', not 'public' (which is open ground: a park, a street, a trail), unless it is shut")
if not SRC_ONLY:
    # ---- built site matches the sources ----
    def rd(*p): return open(os.path.join(REPO,*p),encoding='utf-8').read()
    # The places are in data/sites.js, beside the page, since January 2, 2027 (tools/make.py, tools/sitesjs.py): the page holds an
    # empty d-sites block and the script that fills it.
    import sitesjs as _sj
    idx=rd('index.html'); mm=None
    try: D=_sj.read(REPO); mm=bool(D.get('sites'))
    except Exception: D={}
    if not mm: err.append('the built site has no places: data/sites.js is missing or cannot be read (rebuild needed)')
    elif '<script type="application/json" id="d-sites"></script>\n<script src="data/sites.js?v=%s"></script>'%D.get('v','') not in idx: err.append('index.html does not hold the empty d-sites block followed by this build of data/sites.js (rebuild needed)')
    elif len(idx.encode('utf-8'))>1.5e6: err.append('index.html is %.1f MB: the places belong in data/sites.js, not in the page'%(len(idx.encode('utf-8'))/1e6))
    if mm:
        built={s['id'] for s in D['sites']}
        import factrule as _fr      # a place taken off the map (tools/off.py) is in its list and not in the site, and that is right
        err.extend(_fr.built_problems(ids,built,_offs()))
        for s in D['sites']:
            # a place whose old map is on a shelf (tm.s, tools/topo_shelf.py) need not have the picture here; any other must
            if s.get('tm') and not s['tm'].get('s') and not os.path.exists(os.path.join(REPO,'topo',s['id']+'.webp')): err.append(f"topo/{s['id']}.webp is missing")
        v=D.get('v','')
        if f"const V='{v}'" not in rd('sw.js'): err.append('sw.js version does not match index.html (rebuild needed)')
        if f'app.js?v={v}' not in idx: err.append('index.html does not reference this build of app.js')
    if rd('app.js')!=rd('source','src','app.js'): err.append('app.js in the root differs from source/src/app.js: edit the source and rebuild, never the root file')
    # the Android app reads boot.js and version.json from the built site
    if os.path.exists(os.path.join(REPO,'source','src','boot.js')):
        if not os.path.exists(os.path.join(REPO,'boot.js')) or rd('boot.js')!=rd('source','src','boot.js'): err.append('boot.js in the root differs from source/src/boot.js (rebuild needed)')
        try:
            _vj=json.loads(rd('version.json'))
            if mm and _vj.get('stamp')!=D.get('v'): err.append('version.json does not match data/sites.js (rebuild needed); the Android app would never see the new places')
            if _vj.get('v')!='0' or _vj.get('w')!='0' or _vj.get('form')!=_sj.FORM: err.append('version.json must keep "v" and "w" at "0" and give "form" %d: an Android app built for another form of the data would take places it cannot read'%_sj.FORM)
        except Exception: err.append('version.json is missing or unreadable (rebuild needed)')
    for need in('data/lines.json','data/leads.json','data/pockets.json','leaflet.js','GUIDE.md','CLAUDE.md','source/build/states.json'):
        if not os.path.exists(os.path.join(REPO,need)): err.append('missing '+need)
    # the historic-pockets layer: every state it lists needs its detail file, or zooming in there shows nothing
    try:
        pj=json.loads(rd('data','pockets.json'))
        for k in pj.get('s',{}):
            if not os.path.exists(os.path.join(REPO,'data','pock',k+'.json')): err.append(f'data/pockets.json lists {k} but data/pock/{k}.json is missing (the workspace lost build/pock: run setup.sh again, or tools/pockets.py)')
        if not pj.get('k'): err.append('data/pockets.json holds no pockets')
    except Exception: pass
    # the old rail and canal lines: the hosted copy fetches them a state at a time (tools/lines_split.py), so every state the
    # page lists needs its file, and the file must be the one the page's stamp was made from
    if mm:
        import hashlib
        lx=D.get('lx') or {}
        if not lx.get('s'): err.append('the page data has no index of the old lines ("lx"): rebuild with tools/make.py')
        for k,v in (lx.get('s') or {}).items():
            pth=os.path.join(REPO,'data','lines',k+'.json')
            if not os.path.exists(pth): err.append(f'the page lists old lines for {k} but data/lines/{k}.json is missing (rebuild needed)')
            elif hashlib.md5(open(pth,'rb').read()).hexdigest()[:8]!=v.get('h'): err.append(f'data/lines/{k}.json is not the file the page was built with (rebuild needed)')
        if lx.get('s') and not os.path.exists(os.path.join(REPO,'data','lines','wide.json')): err.append('data/lines/wide.json is missing (rebuild needed)')
# ---- hours looked up later (tools/hours_*.py, written by tools/hours.py) ----
def _lm_ok(i,ids): return i in ids or bool(re.fullmatch(r'lm-[a-z0-9-]+',str(i)))
for f in sorted(glob.glob(os.path.join(T,'hours_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: HR=importlib.import_module(nm).HOURS
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in HR.items():
        if not _lm_ok(i,ids): err.append(f'{nm}: {i} is not a place id')      # a landmark pin (lm-...) is in no place list; tools/hours.py offers them
        elif not(isinstance(v,(list,tuple)) and len(v) in (3,4) and isinstance(v[0],str) and 0<len(v[0].strip())<=180 and re.fullmatch(r'20\d\d-[01]\d-[0-3]\d',str(v[1])) and re.match(r'https?://[^\s<>"]+$',str(v[2])) and (len(v)==3 or isinstance(v[3],bool))): err.append(f"{nm}: {i} must be ('days and times, 180 characters at most, or ?', 'YYYY-MM-DD', 'https://the page they were read on'[, True if the place opens to visitors])")
# ---- pictures found on Wikimedia Commons (tools/pics_*.py, written by tools/photo_find.py): only Commons, only a free licence, a credit, no address of a person ----
import photo_find
for f in sorted(glob.glob(os.path.join(T,'pics_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: PC=importlib.import_module(nm).PICS
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in PC.items():
        if not photo_find.id_ok(i,ids): err.append(f'{nm}: {i} is not a place id'); continue      # a landmark pin (lm-...) is in no place list
        why=photo_find.row_problem(v)      # a picture only from Wikimedia, a free licence, a photographer's name with no address; or a well-formed "none"
        if why: err.append(f'{nm}: {i}: {why}')
# ---- a place's further photographs (MORE in the pics files, tools/ownphoto.py add --more): own-folder pictures only, a few words, a small number ----
for i,_rows in photo_find.all_more(T).items():
    if not photo_find.id_ok(i,ids): err.append(f'gallery: {i} is not a place id'); continue
    if len(_rows)>photo_find.MOST: err.append(f'gallery: {i} has {len(_rows)} further photographs; a place shows {photo_find.MOST} at most')
    for v in _rows:
        why=photo_find.more_problem(v)
        if why: err.append(f'gallery: {i}: {why}')
# ---- a town's old view (OLD in the pics files, tools/oldview.py): Commons only, a free licence, a time the tool wrote, for a town on the map ----
import oldview
for f in sorted(glob.glob(os.path.join(T,'pics_*.py'))):
    for i,v in oldview.read_old(f).items():
        nm=os.path.basename(f)[:-3]
        if not photo_find.id_ok(i,ids): err.append(f'{nm}: old view: {i} is not a place id'); continue
        why=oldview.row_problem(v)
        if why: err.append(f'{nm}: old view: {i}: {why}')
# ---- the owner's own photographs (source/photos/own/, tools/ownphoto.py): every row has its file, every file a row, and no file says where it was taken ----
try:
    import ownphoto; ownphoto.TOOLS=T
    for _x in (ownphoto.problems(REPO) if not WS or os.path.isdir(os.path.join(REPO,'source','photos')) else []): err.append('own photographs: '+_x)
except ImportError as ex: print('warning: the own photographs were not checked (%s)'%str(ex)[:60])
# ---- red brick found out later (tools/bricks_*.py, written by tools/brick.py) ----
for f in sorted(glob.glob(os.path.join(T,'bricks_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: BR=importlib.import_module(nm).BRICK
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in BR.items():
        if i not in ids: err.append(f'{nm}: {i} is not a place id')
        elif brickrule.row_problem(v): err.append(f"{nm}: {i}: {brickrule.row_problem(v)}")
# ---- the words cut on a building, found out later (tools/stones_*.py, written by tools/stones.py) ----
for f in sorted(glob.glob(os.path.join(T,'stones_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: SN=importlib.import_module(nm).STONE
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in SN.items():
        if i not in ids: err.append(f'{nm}: {i} is not a place id')
        elif stonerule.row_problem(v): err.append(f"{nm}: {i}: {stonerule.row_problem(v)}")
# ---- when a building was begun and finished (tools/built_*.py, written by tools/built.py) ----
for f in sorted(glob.glob(os.path.join(T,'built_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: BN=importlib.import_module(nm).BUILT
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in BN.items():
        if i not in ids: err.append(f'{nm}: {i} is not a place id')
        elif builtrule.row_problem(v): err.append(f"{nm}: {i}: {builtrule.row_problem(v)}")
# ---- what came of leads (tools/lead_*.py, written by tools/leadq.py) ----
for f in sorted(glob.glob(os.path.join(T,'lead_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: LD=importlib.import_module(nm).LEAD
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in LD.items():
        if leadrule.row_problem(v): err.append(f"{nm}: {i}: {leadrule.row_problem(v)}")
        elif v[0] in leadrule.NEEDS_PLACE and v[1] not in ids: err.append(f"{nm}: {i}: {v[1]} is not a place id")
# ---- Register listings set aside (tools/skip_*.py, written by tools/choose.py --skip; the rules are in tools/dry.py) ----
import dry as _dry
for f in sorted(glob.glob(os.path.join(T,'skip_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: SK=importlib.import_module(nm).SKIP
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    if not isinstance(SK,dict): err.append(f'{nm}: SKIP is not a list of listings'); continue
    for i,v in SK.items():
        if _dry.skip_problem(i,v): err.append(f"{nm}: {i}: {_dry.skip_problem(i,v)}")
# ---- facts a source gives, kept whether or not anything shows them (tools/facts_*.py, written by tools/facts.py) ----
for f in sorted(glob.glob(os.path.join(T,'facts_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: FA=importlib.import_module(nm).FACTS
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    err+=factrule.file_problems(nm,FA,ids)
# ---- who designed or built a place, found out later (tools/archs_*.py, written by tools/archs.py) ----
for f in sorted(glob.glob(os.path.join(T,'archs_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: AC=importlib.import_module(nm).ARCH
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in AC.items():
        if i not in ids: err.append(f'{nm}: {i} is not a place id')
        elif archrule.row_problem(v): err.append(f"{nm}: {i}: {archrule.row_problem(v)}")
# ---- "Legos" found out later (tools/legos_*.py, written by tools/legos.py) ----
for f in sorted(glob.glob(os.path.join(T,'legos_*.py'))):
    nm=os.path.basename(f)[:-3]
    try: LG=importlib.import_module(nm).LEGO
    except Exception as ex: err.append(f'{nm}: cannot be read ({str(ex)[:60]})'); continue
    for i,v in LG.items():
        if i not in ids: err.append(f'{nm}: {i} is not a place id')
        elif legorule.row_problem(v): err.append(f"{nm}: {i}: {legorule.row_problem(v)}")
# ---- the old lines: every feature says which state it is in, or the hosted copy cannot fetch them a state at a time ----
_lp=os.path.join(REPO,'data','lines.json')
if os.path.exists(_lp):
    try:
        _nos=sum(1 for f in json.load(open(_lp,encoding='utf-8')) if not f.get('s'))
        if _nos: err.append(f'data/lines.json: {_nos} lines carry no state ("s"). The file was not written by the current tools/lines.py: run it (GUIDE.md section 8, "Lines and leads for a new state")')
    except Exception as ex: err.append('data/lines.json cannot be read: '+str(ex)[:80])
# ---- the LiDAR ledger (source/lidar/units, kept by tools/lidar.py; LIDAR.md) ----
LSEEN={}
for f in sorted(glob.glob(os.path.join(REPO,'source','lidar','units','*.json'))):
    rel=os.path.relpath(f,REPO)
    try: u=json.load(open(f,encoding='utf-8'))
    except Exception as e: err.append(f'{rel}: not valid JSON ({str(e)[:60]}); it is written by tools/lidar.py, not by hand'); continue
    if not u.get('name') or not re.fullmatch(r'[a-z]+',u.get('code') or ''): err.append(f'{rel}: no unit name or letter code'); continue
    for c in u.get('cands',[]):
        ci=c.get('id','?')
        if ci in LSEEN: err.append(f'{rel}: candidate id {ci} is also in {LSEEN[ci]}')
        LSEEN[ci]=rel
        if not str(ci).startswith(u['code']): err.append(f'{rel}: candidate {ci} does not carry the unit code {u["code"]}')
        if c.get('status') not in('new','no','maybe','yes','published'): err.append(f'{rel}: {ci} has status {c.get("status")!r}')
        if c.get('status')=='published' and c.get('place') not in ids: err.append(f'{rel}: {ci} is marked published as {c.get("place")!r}, but no place list has that id (lost draft? run: python3 tools/lidar.py mark {ci} yes)')
        if c.get('status')=='no' and not c.get('why'): err.append(f'{rel}: {ci} is set aside with no reason word')
        if ((c.get('check') or {}).get('parcel') or {}).get('kind')=='PRIVATE' and c.get('status')=='published': err.append(f'{rel}: {ci} is published but its tax parcel is private')
# ---- nothing personal in a public repository ----
# A point written name@lat,lon (pincheck.py, standing.py: "Smith barn@42.61234,-73.71234") is not an address: a bare number is no
# mail domain, and MAIL passes over it. Anything with letters after the @ is still refused (December 28, 2026).
MAIL=re.compile(r'[\w.+-]+@(?!-?\d+\.\d+(?![\w.-]))[\w-]+\.[\w.]+'); OKMAIL=('noreply@anthropic.com','users.noreply.github.com','example.com','2x.png')
_rb=WS or REPO      # in a workspace: its own tools/ and src/, which is what publish.sh carries into the clone
for dp,dn,fn in (os.walk(REPO) if not WS else [x for _d in ('tools','src') for x in os.walk(os.path.join(WS,_d))]):
    if '.git' in dp.split(os.sep) or '__pycache__' in dp.split(os.sep): continue
    if os.path.relpath(dp,_rb).split(os.sep)[0]=='android-app':   # downloaded packages and build output of the Android app are not ours to check
        dn[:]=[d for d in dn if d not in('node_modules','www','build','.gradle','assets','capacitor-cordova-android-plugins')]
    for f in fn:
        if not f.endswith(('.md','.py','.js','.json','.html','.sh','.txt','.css','.yml','.java','.xml','.gradle','.properties')): continue
        p=os.path.join(dp,f)
        if not os.path.exists(p): continue      # gone since the folder was walked (another session sharing the workspace moved it)
        if os.path.getsize(p)>3_000_000: continue
        for a in set(MAIL.findall(open(p,encoding='utf-8',errors='ignore').read())):
            if not any(o in a for o in OKMAIL) and not re.search(r'\.(png|jpg|webp|js|css)$',a): err.append(f'{os.path.relpath(p,_rb)}: contains what looks like an email address ({a})')
# ---- a list started by tools/new_batch.py that still holds its example entry. The example is commented out, so nothing breaks;
#      it is only in the way of the next reader, and is deleted before publishing (December 28, 2026)
for st_,nm in stamps:
    if st_>='2026-12-28':
        try:
            if '# ---- EXAMPLE (new_batch.py)' in open(importlib.import_module(nm).__file__,encoding='utf-8').read(): warn.append(f"{nm}.py still holds new_batch.py's example entry: delete it, from the line '# ---- EXAMPLE' down to '# ---- END OF EXAMPLE', and the example line in PIN_NOTES")
        except Exception: pass
# ---- session notes (notes/<batch key>.md): every batch from November 19, 2026 on has one, and it is filled in
_nl=warn if SRC_ONLY else err      # publish.sh makes the empty note and checks sources: a warning there, an error on GitHub
for st_,nm in stamps:
    if st_<'2026-11-19' or (WS and not os.path.isdir(os.path.join(REPO,'notes'))): continue      # a workspace with no clone beside it has no notes to read
    m_=importlib.import_module(nm); k_=m_.BATCH['key']; np_=os.path.join(REPO,'notes',k_+'.md')
    if not os.path.exists(np_): _nl.append(f"{nm}: no note file notes/{k_}.md. Run  python3 tools/note.py {k_} <clone>  after publish.sh and fill it in (it replaces the lines sessions used to add to GUIDE.md and LEADS.md)"); continue
    t_=open(np_,encoding='utf-8').read()
    if 'Delete this bracketed text' in t_ or '| Example mill |' in t_: _nl.append(f'notes/{k_}.md still holds the template text: fill in "What this batch is", the leads and the tips, and delete the bracketed lines and the example row')
    for h_ in('## What this batch is','## Leads','## Tips'):
        if h_ not in t_: _nl.append(f'notes/{k_}.md: the heading "{h_}" is missing')
# ---- one place entered twice (tools/dupes.py has the rule and why). Two entries on one spot, or with the same name close by,
# are one place until an entry says otherwise with apart='<other id>: <why>'. A pair that involves the newest batch, the one
# being published, is an error; a pair between older entries is a warning, so that one which slipped in (two sessions adding
# the same building in the same hour) cannot stop every other session from publishing. The thin landmark pins (lm-...) are
# compared too: build_sites.py makes them from src/landmarks.json, and a full entry replaces one with was='lm-...'.
try:
    _bs=open(os.path.join(T,'build_sites.py'),encoding='utf-8').read(); import ast as _ast
    _FIX=_ast.literal_eval(re.search(r'^FIX=(\{.*\})\s*$',_bs,re.M).group(1)); _SKIP=_ast.literal_eval(re.search(r'^SKIP=(\{.*\})\s*$',_bs,re.M).group(1))
    _L=json.load(open(os.path.join(REPO,'source','src','landmarks.json'),encoding='utf-8')); _G2=json.load(open(os.path.join(REPO,'source','src','g2.json'),encoding='utf-8'))
    for _i,_r in enumerate(_L):
        if _i in _SKIP: continue
        _id='lm-'+re.sub(r'[^a-z0-9]+','-',_r['name'].lower()).strip('-')[:40]
        if _id in WAS: continue          # already replaced by a full entry
        _la,_lo=_FIX[_i] if _i in _FIX else _G2[f'L{_i}'][:2]
        ALLP.append(('the landmark list',dict(id=_id,name=_r['name'],town=_r['town'],lat=_la,lon=_lo)))
except Exception as _e: err.append(f'check.py could not read the landmark pins (src/landmarks.json, src/g2.json, FIX and SKIP in build_sites.py): {_e}')
_byid={p['id']:p for _,p in ALLP}; _file={p['id']:f for f,p in ALLP}
for _f,_p in ALLP:
    _ap=dupes.apart_problem(_p,_byid)
    if _ap: err.append(f"{_f}:{_p['id']}: {_ap}")
_newest=sorted(stamps)[-1][1] if stamps else None
for _x in dupes.find([p for _,p in ALLP]):
    _new=[i for i in (_x['b'],_x['a']) if _file[i]==_newest]      # the entry the sentence is written about: the one in the batch being published
    _n=_new[0] if _new else (_x['a'] if _x['b'].startswith('lm-') else _x['b'])
    _o=next((i for i in (_x['a'],_x['b']) if i in _offs()),None)      # one of the two has been taken off the map (tools/off.py)
    _was=(f" NOTE: {_o} was taken off the map ({_offs()[_o]}: tools/off.py list says who asked and why). Its entry is still in its list, and a reader who asks for the places outside the rule sees it: do not add it again under another id" if _o else '')
    (err if _new else warn).append(f"{_file[_n]}:{dupes.line(_x,_byid,_n)}{_was}")
# Warnings a session has looked at and accepted (tools/checked_ok.json: place id -> what was looked at and why it stands) are
# not printed again: the same seventeen warnings every day taught everyone to stop reading them. Only the kinds of warning
# that are judgement calls can be accepted this way: the kind of place, a pin just outside a coarse state outline, and (since
# December 23, 2026) a standing place later than the year line that is a late building in an old style or an abandoned one.
_okf=os.environ.get('CHECKED_OK') or os.path.join(REPO,'source','tools','checked_ok.json')
try: _OK=json.load(open(_okf,encoding='utf-8')) if os.path.exists(_okf) else {}
except ValueError: _OK={}; err.append('source/tools/checked_ok.json is not valid JSON')
_soft=lambda t:('reads as a place of worship' in t) or ('just outside' in t) or ("is cat='bridge'" in t) or ("the name reads as cat='" in t) or (') is after %d. '%agerule.LINE in t)      # the last two: the kinds split out of civic and landmark on December 21, 2026
_wid=lambda t:(re.match(r'\S+?:([a-z0-9-]+): ',t) or [None,None])[1]
_used={_wid(t) for t in warn if _soft(t) and _wid(t) in _OK}
_n0=len(warn); warn=[t for t in warn if not(_soft(t) and _wid(t) in _OK)]
if _n0-len(warn): print(f'{_n0-len(warn)} more warnings already looked at and accepted (source/tools/checked_ok.json), not repeated here.')
for _i in sorted(set(_OK)-_used): print(f'note: checked_ok.json lists {_i}, which raises no such warning now: take it out when you next edit the file.')
# (this ran after the errors were printed until November 22, 2026: the count rose by one and no line said why)
for _o,_w in WAS.items():      # an entry may replace a landmark pin (lm-...) or an id that is gone from every list; never a full entry that is still in one
    if _o in ids: err.append(f"{_w}: was='{_o}', but that place is still in {ids[_o]}. was= is for a landmark pin (lm-...) or an entry that has been taken out")
for w in warn: print('warning:',w)
for e in err: print('ERROR:',e)
if stamps:
    stamps.sort(); print(f'newest batch: {stamps[-1][1]} ({stamps[-1][0]} UTC). A new batch must be the newest, or the app will not mark its places as new.')
print(f'{len(ids)} place ids, {len(keys)} batches, {len(warn)} warnings, {len(err)} errors'+((" (the workspace's own lists: the note file and the built site are checked when you publish)" if WS else ' (sources only: the built site was not checked)') if SRC_ONLY else ''))
print('(The built site shows about 39 more places than this count: the Albany and Troy landmark pins, ids starting lm-, are made by build_sites.py from the landmark list and are not in a place list. That is expected.)')
sys.exit(1 if err else 0)
