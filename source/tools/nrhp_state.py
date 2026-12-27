#!/usr/bin/env python3
"""Download one state's National Register of Historic Places listings from the National Park Service, for the
historic-pockets layer (tools/pockets.py).

   python3 tools/nrhp_state.py "NEW YORK" ny        writes cache/nrhp/ny.json
   python3 tools/nrhp_state.py ny                   the same: the name is looked up from the key

The Park Service publishes two layers: points, and polygons for listings that have a mapped boundary (most historic
districts). Each listing is kept once, with its name, kind (building, district, site, structure, object), town,
the number of contributing buildings it counts, a centre point, and for districts a simplified outline.
The data is a work of the US government and in the public domain. The Park Service warns that positions are
approximate (many are a single coordinate from the nomination form) and that a listing may no longer stand."""
import sys,os,json,time,urllib.request,urllib.parse
if len(sys.argv)==2 and len(sys.argv[1])==2:      # the key alone: the name comes from tools/states.py
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from states import STATES as _ST
    _s=next((s for s in _ST if s['k']==sys.argv[1].lower()),None)
    if not _s: sys.exit('No state has the key "%s".'%sys.argv[1])
    sys.argv=[sys.argv[0],_s['name'],_s['k']]
if len(sys.argv)<3: sys.exit(__doc__)
STATE,KEY=sys.argv[1].upper(),sys.argv[2]
B=os.environ.get('ATLAS_NRHP_URL') or 'https://mapservices.nps.gov/arcgis/rest/services/cultural_resources/nrhp_locations/MapServer/'; UA={'User-Agent':'lost-hidden-atlas-research/1.0'}      # the test names a stand-in
# All the asking has a time budget (ATLAS_NRHP_BUDGET seconds, 600 unless set, 0 for no limit), and a page that is REFUSED (HTTP 401,
# 403, 404) is not asked for again: waiting does not cure a refusal. Until December 22, 2026 every page was allowed five tries of
# three minutes each, so a service that refused or crawled held the caller for a quarter of an hour a page, and form.py's search
# by name, which sends for the list, "hung" (tools/netsteps_test.py).
BUDGET=float(os.environ.get('ATLAS_NRHP_BUDGET','600') or 0); T0=time.time(); left=lambda: (BUDGET-(time.time()-T0)) if BUDGET>0 else 1e9
# A quick give-up (December 26, 2026: "choose.py --claim and gaps.py hang where the Register map service is refused"). From a cloud
# session the service is often not answered at all, and each of five tries then waited three minutes: ten minutes, and ten more for
# the next tool that asked. So: until a first page has come, a question waits ATLAS_NRHP_FIRST seconds (30) and is asked twice; a
# service that answers 500-something is asked three times; and a failure is remembered for half an hour in cache/nrhp/<state>.failed,
# so the next asker is told at once (ATLAS_NRHP_AGAIN=1 asks all the same). Every way out ends in words, never in a fault.
FIRST=float(os.environ.get('ATLAS_NRHP_FIRST','30') or 30); GOT=[False]; NOTE=f'cache/nrhp/{KEY}.failed'; AGAIN=1800
def fail(msg):
    try:
        os.makedirs('cache/nrhp',exist_ok=True); json.dump({'at':time.time(),'why':msg},open(NOTE,'w'))
    except OSError: pass
    sys.exit(msg)
if os.path.exists(NOTE) and not os.environ.get('ATLAS_NRHP_AGAIN'):
    try: _n=json.load(open(NOTE))
    except Exception: _n={}
    if isinstance(_n,dict) and 0<=time.time()-float(_n.get('at') or 0)<AGAIN:
        sys.exit('%s  (That was %d minutes ago. It is not asked again for half an hour; to ask now:  ATLAS_NRHP_AGAIN=1 python3 tools/nrhp_state.py %s)'%(_n.get('why') or 'The Park Service\'s list could not be had.',(time.time()-float(_n['at']))//60,KEY))
F='NRIS_Refnum,RESNAME,ResType,City,County,NumCBldg,Is_NHL,CertDate'
def pull(layer):
    out=[]; off=0
    while True:
        q=urllib.parse.urlencode({'where':f"State='{STATE}'",'outFields':F,'outSR':4326,'geometryPrecision':5,'orderByFields':'OBJECTID','resultOffset':off,'resultRecordCount':1000,'f':'json'})
        for k in range(5):
            if left()<=0: fail('The Park Service\'s list for %s did not come in the %d seconds allowed: nothing was written. Try again later, or work from reference numbers.'%(STATE,BUDGET))
            try:
                j=json.loads(urllib.request.urlopen(urllib.request.Request(B+f'{layer}/query?'+q,headers=UA),timeout=max(1,min(180 if GOT[0] else FIRST,left()))).read())
                if 'error' in j: raise ValueError(str(j['error'])[:100])
                GOT[0]=True; break
            except Exception as e:
                code=getattr(e,'code',0) or 0
                if code in (401,403,404): fail('The Park Service\'s map service refused the list for %s (HTTP %s): nothing was written. Asking again does not cure a refusal; try later, or work from reference numbers.'%(STATE,code))
                if code>=500 and k>=2: fail('The Park Service\'s map service answered HTTP %s three times running for %s: nothing was written. It is seldom down for long; try later, or work from reference numbers (python3 tools/form.py <number>).'%(code,STATE))
                if not code and isinstance(e,OSError) and not GOT[0] and k>=1: fail('The Park Service\'s map service did not answer the first question for %s, asked twice and waited %d seconds each time (%s): nothing was written. From a cloud session that usually means it cannot be reached from here. Work from reference numbers (python3 tools/form.py <number>), tools/start.py and the open leads.'%(STATE,FIRST,str(e)[:60]))
                if k==4: fail('The Park Service\'s list for %s could not be read after five tries (%s): nothing was written. Try again later, or work from reference numbers.'%(STATE,str(e)[:80]))
                print('  retry',str(e)[:70],flush=True); time.sleep(min(8*(k+1),max(0,left())))
        fs=j.get('features',[]); out+=fs; off+=len(fs); print('  layer',layer,off,flush=True)
        if len(fs)<1000: break
    return out
def simp(ring,tol=0.0002):
    """Thin a ring to points at least tol degrees apart (about 20 m); enough for an outline on a phone."""
    o=[ring[0]]
    for p in ring[1:]:
        if abs(p[0]-o[-1][0])>tol or abs(p[1]-o[-1][1])>tol: o.append(p)
    if o[-1]!=ring[-1]: o.append(ring[-1])
    return [[round(y,5),round(x,5)] for x,y in o]
L={}
for f in pull(0):
    a=f['attributes']; g=f.get('geometry')
    if not g or g.get('x') is None: continue
    L[a['NRIS_Refnum']]={'ref':a['NRIS_Refnum'],'n':(a['RESNAME'] or '').strip(),'k':(a['ResType'] or '').lower(),'town':a['City'] or '','county':a['County'] or '','cb':a['NumCBldg'] or 0,'nhl':bool(a['Is_NHL']),'y':(a['CertDate'] or '')[:4],'lat':round(g['y'],5),'lon':round(g['x'],5)}
for f in pull(1):
    a=f['attributes']; g=f.get('geometry')
    if not g or not g.get('rings'): continue
    ring=max(g['rings'],key=len); xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
    e=L.get(a['NRIS_Refnum']) or {'ref':a['NRIS_Refnum'],'n':(a['RESNAME'] or '').strip(),'k':(a['ResType'] or '').lower(),'town':a['City'] or '','county':a['County'] or '','cb':a['NumCBldg'] or 0,'nhl':bool(a['Is_NHL']),'y':(a['CertDate'] or '')[:4]}
    e['lat']=round((min(ys)+max(ys))/2,5); e['lon']=round((min(xs)+max(xs))/2,5)
    e['w']=round(max(max(xs)-min(xs),(max(ys)-min(ys))*1.35)*82000)        # widest extent in metres, roughly
    if e['k']=='district' and len(ring)>3: e['poly']=simp(ring)
    L[a['NRIS_Refnum']]=e
if not L: sys.exit('The Park Service returned no listings for %s: nothing was written. Check the state\'s name (as the Register writes it, e.g. "NEW YORK") or try again later.'%STATE)
os.makedirs('cache/nrhp',exist_ok=True)
json.dump(list(L.values()),open(f'cache/nrhp/{KEY}.json','w'),separators=(',',':'),ensure_ascii=False)
if os.path.exists(NOTE): os.remove(NOTE)
from collections import Counter
print('wrote',f'cache/nrhp/{KEY}.json',len(L),'listings',dict(Counter(e['k'] for e in L.values())),'districts with an outline',sum(1 for e in L.values() if e.get('poly')))
