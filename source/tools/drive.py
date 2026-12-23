"""Drive times from start cities to every place, from the public OSRM server (needs network).
Each place gets times only from the start cities within RANGE miles in a straight line; beyond that the app
shows its own rough estimate (marked ~). That keeps the place list small now that start cities span the
continent. A pair with no road between them (an island, Hawaii from the mainland) is left out the same way."""
import json,urllib.request,time,math,os,hashlib
S=json.load(open('build/sites.json'))
from states import HUBS   # start cities live in tools/states.py
RANGE=450
# What the routing server said last time is kept in build/drive.json (in the repository as source/build/drive.json), so a
# build asks only about places it has not seen, and a build while the server is down still has every older place's
# times. A place it could not ask about goes without (the app then shows its own rough estimate, marked ~) and is asked
# about again by the next build.
# When the list of start cities changes, only what changed is asked about again (December 22, 2026; before that the whole
# file was thrown away, and adding three cities in the far north would have left most of the map with estimates until
# several builds had asked about every place again). The file names the cities it was made with ('list': key and
# position). A city taken off the list or moved: its times go from every place. A city added or moved: the places within
# range of where it is now are asked about again. A file from before the list was kept has only a signature of it
# ('hubs'); if that is the signature of today's list without some cities no saved place has a time from, those are the
# cities added since. A file whose cities cannot be worked out is thrown away whole. Test: tools/netsteps_test.py.
import itertools
CF='build/drive.json'; sig=lambda L:hashlib.md5(json.dumps(L).encode()).hexdigest()[:10]; SIG=sig(HUBS); sig2=lambda text:hashlib.md5(text.encode()).hexdigest()[:10]
NOW=[[h[0],h[2],h[3]] for h in HUBS]
def madewith(C):
    """The start cities (key, lat, lon) a saved file was made with, or None when that cannot be known."""
    if isinstance(C.get('list'),list): return C['list']
    if C.get('hubs')==SIG: return NOW
    seen={k for v in C.get('t',{}).values() for k in v[0]}
    new=[i for i,h in enumerate(HUBS) if h[0] not in seen]; part=[json.dumps(h) for h in HUBS]; tries=0
    assert '['+', '.join(part)+']'==json.dumps(HUBS)
    for n in range(1,len(new)+1):
        for sub in itertools.combinations(new,n):
            tries+=1
            if tries>200000: return None                                      # not worth more: ask about everything
            if sig2('['+', '.join(x for i,x in enumerate(part) if i not in sub)+']')==C.get('hubs'): return [[h[0],h[2],h[3]] for i,h in enumerate(HUBS) if i not in sub]
    return None
def saved():
    try: C=json.load(open(CF)); t=C['t']; was=madewith(C)
    except Exception: return {}
    if was is None: return {}
    was={h[0]:(h[1],h[2]) for h in was}; now={h[0]:(h[1],h[2]) for h in NOW}
    gone={k for k in was if now.get(k)!=was[k]}; new=[now[k] for k in now if was.get(k)!=now[k]]
    if not gone and not new: return t
    keep={}
    for k,v in t.items():
        la,lo=map(float,k.split(','))
        if any(mi(la,lo,h[0],h[1])<=RANGE for h in new): continue          # asked about again, from every city in its range
        keep[k]=[{h:x for h,x in v[0].items() if h not in gone},v[1]]
    return keep
key=lambda s:'%.5f,%.5f'%tuple(dest(s))
def dest(s): return s.get('th') or [s['lat'],s['lon']]
def mi(a,b,c,d):
    p=math.pi/180; x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2
    return 3958.8*2*math.asin(math.sqrt(x))
def near(s): d=dest(s); return [hi for hi,h in enumerate(HUBS) if mi(d[0],d[1],h[2],h[3])<=RANGE]
C={'hubs':SIG,'list':NOW,'t':saved()}
for s in S:
    c=C['t'].get(key(s))
    if c: s['dt']=dict(c[0]); s['snap']=c[1]
    else: s['dt']={}; s['snap']=0
order=sorted([i for i in range(len(S)) if key(S[i]) not in C['t']],key=lambda i:(round(dest(S[i])[1]/4),dest(S[i])[0]))   # neighbours together, so a request needs few start cities
# ALL the asking of one run has a time budget (ATLAS_NET_BUDGET seconds, 240 unless set, 0 for no limit). When it is spent
# the rest go without, exactly as when the server is down. Before that each request was allowed four waits of two minutes,
# and a slow service could hold GitHub's check until the job was cancelled (December 11, 2026). Test: tools/netsteps_test.py.
OSRM=(os.environ.get('ATLAS_OSRM_URL') or 'https://router.project-osrm.org').rstrip('/')      # the test names a stand-in
BUDGET=float(os.environ.get('ATLAS_NET_BUDGET','240') or 0); T0=time.time(); left=lambda: (BUDGET-(time.time()-T0)) if BUDGET>0 else 1e9
k=0; reqs=0; failed=0
while k<len(order):
    chunk=[]; hubs=[]
    while k<len(order) and len(chunk)<60:
        s=S[order[k]]; hs=sorted(set(hubs)|set(near(s)))
        if chunk and len(hs)+len(chunk)+1>98: break
        chunk.append(s); hubs=hs; k+=1
    if not hubs:
        for s in chunk: C['t'][key(s)]=[{},0]
        continue
    coords=';'.join(f"{HUBS[h][3]},{HUBS[h][2]}" for h in hubs)+';'+';'.join(f"{dest(s)[1]},{dest(s)[0]}" for s in chunk)
    src=';'.join(str(i) for i in range(len(hubs))); dst=';'.join(str(i+len(hubs)) for i in range(len(chunk)))
    u=f"{OSRM}/table/v1/driving/{coords}?sources={src}&destinations={dst}&annotations=duration,distance"
    j=None
    for a in range(4):
        if left()<=0: break
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lost-hidden-atlas-research/1.0'}),timeout=max(1,min(90,left()))))
            if j.get('code')=='Ok': break
            j=None
        except Exception as e: j=None
        time.sleep(min(5,max(0,left())))
    if j is None: failed+=len(chunk); continue          # the server is down or refused: these places are asked about again next build
    for ci,s in enumerate(chunk):
        mine=set(near(s))
        for n,h in enumerate(hubs):
            du,di=j['durations'][n][ci],j['distances'][n][ci]
            if h in mine and du is not None and di is not None: s['dt'][HUBS[h][0]]=[round(du/60),round(di/1609.34,1)]
        s['snap']=round(j['destinations'][ci]['distance']); C['t'][key(s)]=[s['dt'],s['snap']]
    reqs+=1; time.sleep(1.2)
live={key(s) for s in S}; C['t']={k:v for k,v in sorted(C['t'].items()) if k in live}
json.dump(C,open(CF,'w'),separators=(',',':'))
if failed: print('WARNING:',failed,'places got no drive times because the routing server did not answer'+(' or the %d s for asking ran out'%BUDGET if left()<=0 else '')+'; the next build asks again')
json.dump(S,open('build/sites.json','w'),indent=1,ensure_ascii=False)
json.dump([dict(id=h[0],name=h[1],lat=h[2],lon=h[3],st=h[4]) for h in HUBS],open('build/hubs.json','w'))
far=sorted(S,key=lambda s:-s['snap'])[:12]
print(reqs,'requests;',sum(1 for s in S if not s['dt']),'places with no start city in range')
print([(s['id'],s['snap']) for s in far])
