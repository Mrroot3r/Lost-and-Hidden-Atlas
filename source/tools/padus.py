"""Public-land status at each pin, from the PAD-US public-access map service (needs network for places not asked about before).
What the service said is kept in build/padus.json (in the repository as source/build/padus.json), so a build asks only
about new pins. ALL the asking of one run has a time budget (ATLAS_NET_BUDGET seconds, 240 unless set, 0 for no limit):
when it is spent the rest go without and are asked about by the next build. Before that a place was allowed three waits
of 40 seconds, and on December 11, 2026 a pull request with 35 new places and a slow service held GitHub's check for 29
minutes until the job was cancelled. An answer that is not the service's own (no 'features' in it) is not kept either:
kept, it would say "not public land" for good. The test is tools/netsteps_test.py."""
import json,requests,time,os
S=json.load(open('build/sites.json'))
P='build/padus.json'; C=json.load(open(P)) if os.path.exists(P) else {}
U=os.environ.get('ATLAS_PADUS_URL') or 'https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/PADUS_Public_Access/FeatureServer/0/query'      # the test names a stand-in
BUDGET=float(os.environ.get('ATLAS_NET_BUDGET','240') or 0); T0=time.time(); left=lambda: (BUDGET-(time.time()-T0)) if BUDGET>0 else 1e9
RANK={'OA':0,'RA':1,'UK':2,'XA':3}; skipped=0
for s in S:
    key=f"{s['lat']:.5f},{s['lon']:.5f}"
    if key in C: continue
    if left()<=0: skipped+=1; continue
    for a in range(3):
        if left()<=0: skipped+=1; break
        try:
            j=requests.get(U,params={'geometry':f"{s['lon']},{s['lat']}",'geometryType':'esriGeometryPoint','inSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'Unit_Nm,MngNm_Desc,Pub_Access,DesTp_Desc,GIS_Acres','returnGeometry':'false','f':'json'},timeout=max(1,min(30,left()))).json()
            if not isinstance(j,dict) or 'features' not in j: raise ValueError('not an answer from the service')
            fs=[f['attributes'] for f in j['features']]
            fs.sort(key=lambda a:(RANK.get(a['Pub_Access'],9),a.get('GIS_Acres') or 0))
            C[key]=[fs[0]['Unit_Nm'],fs[0]['MngNm_Desc'],fs[0]['Pub_Access']] if fs else None
            break
        except Exception as e:
            time.sleep(2)
    else: print('fail',s['id'],flush=True)
    if len(C)%40==0: json.dump(C,open(P,'w'))
json.dump(C,open(P,'w'))
n=0
for s in S:
    v=C.get(f"{s['lat']:.5f},{s['lon']:.5f}")
    if v: s['pl']=v; n+=1
    else: s.pop('pl',None)
json.dump(S,open('build/sites.json','w'),indent=1,ensure_ascii=False)
if skipped: print('WARNING:',skipped,'place(s) were not asked about: the land-status service was slow and the %d s for asking ran out. The next build asks again.'%BUDGET)
print(n,'of',len(S),'on mapped protected land')
