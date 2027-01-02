import json,urllib.request,urllib.parse,os,re,io,sys,time,base64,socket,zipfile,csv
sys.path.insert(0,'tools')
from kindrule import family      # houses, mansions and bridges were the kind 'landmark' until December 21, 2026 and are still left out here
UA={'User-Agent':'lost-hidden-atlas-research/1.0'}
# All the asking of one run has a time budget (ATLAS_TOPO_BUDGET seconds, 600 unless set, 0 for no limit), as drive.py and padus.py have
# (tools/netsteps_test.py). Until December 22, 2026 it had none: each place was allowed four waits of 60 seconds for the list of maps, and on
# a day the list answered 504 a pull request of 78 places sat in "Build the site" until the check's 30 minutes ran out (#2556). When the
# budget is spent, or three places in a row get no answer, the step stops asking; the places it did not get to have no old-map crop until
# the next build, which asks again, as it always has for a place whose question failed. The crops already on file are kept either way.
TNM=os.environ.get('ATLAS_TNM_URL','https://tnmaccess.nationalmap.gov/api/v1/products')
BUDGET=float(os.environ.get('ATLAS_TOPO_BUDGET','600') or 0); T0=time.time(); left=lambda: (BUDGET-(time.time()-T0)) if BUDGET>0 else 1e9
socket.setdefaulttimeout(120)      # a map that stops arriving half way is given up, not waited on for ever
S=json.load(open('build/sites.json'))
os.makedirs('cache/tnm',exist_ok=True); os.makedirs('cache/topo',exist_ok=True); os.makedirs('build/topo',exist_ok=True)
OVR=json.load(open('src/topo_override.json')) if os.path.exists('src/topo_override.json') else {}
# Which maps cover a place. Until January 2, 2027 the Geological Survey's map-list service (TNM above) was asked once for every place.
# That day it answered 504 after half a minute for most questions: a site build got about 12 old maps out of its ten minutes, 1,100
# new places were waiting for one, and every build took 15 to 20 minutes. The Survey also publishes the whole list of its historical
# maps as one file (historicaltopo.zip, 17 MB, renewed daily: every sheet with its corners, year, scale and the address of its
# GeoTIFF). The step now reads that file once a run and finds a place's maps in it by their corners, with no question per place. On
# 3,000 places that already had an old map, the list picked the same sheet for 99 in 100. The service is asked only when the file
# cannot be had or read (ATLAS_HTMC_URL empty switches the file off: tools/netsteps_test.py).
HTMC=os.environ.get('ATLAS_HTMC_URL','https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/Metadata/historicaltopo.zip')
_LIST=None      # None: not tried yet; False: could not be had; else (the maps, a grid of quarter-degree cells -> the maps that touch each)
def maplist():
    global _LIST
    if _LIST is not None: return _LIST
    _LIST=False
    if not HTMC: return _LIST
    os.makedirs('cache/htmc',exist_ok=True); p='cache/htmc/historicaltopo.zip'
    if not (os.path.exists(p) and time.time()-os.path.getmtime(p)<7*86400):      # a copy under a week old is used again (a session's working folder; GitHub starts with none)
        for a in range(2):
            if left()<=0: break
            try:
                with urllib.request.urlopen(urllib.request.Request(HTMC,headers=UA),timeout=max(1,min(15,left()))) as r, open(p+'.part','wb') as f:      # 15 s for each step of the fetch: the file comes in a second or two, and a host that is silent must not eat the budget
                    while True:
                        b=r.read(1<<20)
                        if not b: break
                        f.write(b)
                os.replace(p+'.part',p); break
            except Exception as e:
                if a==0 and left()>3: time.sleep(3)
    if not os.path.exists(p): print('the list of maps (one file) could not be fetched: asking the map-list service for each place instead'); return _LIST
    try:
        maps=[]; grid={}
        with zipfile.ZipFile(p) as z, z.open('historicaltopo.csv') as f:
            for row in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8',errors='replace')):
                u=row.get('geotiff_url') or ''; m=re.search(r'/([A-Z]{2})_([^/]*)_[^_/]+_(\d{4})_(\d+)_geo\.tif$',urllib.parse.unquote(u))
                if not m: continue
                try: w,e,n,s=float(row['westbc']),float(row['eastbc']),float(row['northbc']),float(row['southbc'])
                except (KeyError,ValueError): continue
                sc=int(m.group(4))
                if sc>63360 or not (w<e and s<n) or e-w>3 or n-s>3: continue      # coarser sheets are never used (pick); a sheet with corners that make no sense is left out
                k=len(maps); maps.append((w,e,s,n,{'url':u,'year':int(m.group(3)),'scale':sc,'title':'USGS 1:%d-scale Quadrangle for %s, %s %s'%(sc,m.group(2),m.group(1),m.group(3))}))
                for gy in range(int((s+90)*4),int((n+90)*4)+1):
                    for gx in range(int((w+180)*4),int((e+180)*4)+1): grid.setdefault((gx,gy),[]).append(k)
        if len(maps)<1: raise ValueError('no maps in it')
        _LIST=(maps,grid); print('the list of maps: %d sheets read from one file'%len(maps))
    except Exception as e:
        print('the list of maps (one file) could not be read (%s): asking the map-list service for each place instead'%str(e)[:80])
        try: os.remove(p)
        except OSError: pass
        _LIST=False
    return _LIST
def tnm(lat,lon):
    L=maplist()
    if L:
        d=0.0005; maps,grid=L
        out=[it for (w,e,s,n,it) in (maps[k] for k in grid.get((int((lon+180)*4),int((lat+90)*4)),[])) if w-d<=lon<=e+d and s-d<=lat<=n+d]
        return sorted(out,key=lambda i:i['url'])      # the same order every run, so pick() chooses the same sheet among equals
    key=f"{lat:.3f}_{lon:.3f}"; p=f'cache/tnm/{key}.json'
    if os.path.exists(p): return json.load(open(p))
    d=0.0005
    u=TNM+'?'+urllib.parse.urlencode({'datasets':'Historical Topographic Maps','bbox':f'{lon-d},{lat-d},{lon+d},{lat+d}','prodFormats':'GeoTIFF','max':100})
    j=None
    for a in range(4):
        if left()<=0: break
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=max(1,min(60,left())))); break
        except Exception as e:
            j=None
            if a<3 and left()>3: time.sleep(3)
    if j is None: return None      # no answer: not the same as an answer with no maps in it, and not remembered
    items=[]
    for it in j.get('items',[]):
        m=re.search(r'_(\d{4})_(\d+)_geo\.tif$',it['downloadURL'])
        if not m: continue
        items.append({'url':it['downloadURL'],'year':int(m.group(1)),'scale':int(m.group(2)),'title':it['title']})
    json.dump(items,open(p,'w')); time.sleep(0.3); return items
def pick(items,site):
    c=[i for i in items if i['scale']<=63360]
    if not c: return None
    o=OVR.get(site['id'])
    if o:
        cc=[i for i in c if i['year']==o]
        if cc: return cc[0]
    if 'drowned' in site['tags'] or site['st']=='water':
        return sorted(c,key=lambda i:(i['year'],i['scale']))[0]
    pre=[i for i in c if i['year']<=1936]
    if pre: return sorted(pre,key=lambda i:(-i['year'],i['scale']))[0]
    return sorted(c,key=lambda i:(i['year'],i['scale']))[0]
# The maps fetched stay on disk for the other places of the same sheet, about 8 MB each. Since the list of maps is read from one file
# (maplist) a build can catch up on a thousand places in its ten minutes, which would be 9 GB: past CAPMB megabytes the oldest go.
CAPMB=float(os.environ.get('ATLAS_TOPO_CACHE_MB','2000') or 0)
def trim(keep):
    fs=[]
    for f in os.listdir('cache/topo'):
        p='cache/topo/'+f
        if not f.endswith('.part') and os.path.isfile(p): fs.append((os.path.getmtime(p),os.path.getsize(p),p))
    tot=sum(f[1] for f in fs)
    for mt,sz,p in sorted(fs):
        if tot<=CAPMB*1e6: break
        if p==keep: continue
        try: os.remove(p); tot-=sz
        except OSError: pass
def fetch(url):
    p='cache/topo/'+urllib.parse.unquote(url.split('/')[-1])
    if not os.path.exists(p):
        for a in range(3):
            if left()<=0: break
            try:
                urllib.request.urlretrieve(url,p+'.part'); os.rename(p+'.part',p); break
            except Exception as e: time.sleep(3)
    return p if os.path.exists(p) else None
meta={}
# "--missing": every place that has no crop yet and is not known to have no old map (build/topo/none.json). The site
# build on GitHub runs it this way, so a session need not cut or commit crops for the places it adds.
NF='build/topo/none.json'; NONE=json.load(open(NF)) if os.path.exists(NF) else {}
if sys.argv[1:2]==['--missing']:
    _old=json.load(open('build/topo/meta.json')) if os.path.exists('build/topo/meta.json') else {}
    only={s['id'] for s in S if family(s['cat'])!='landmark' and s['id'] not in _old and NONE.get(s['id'])!='%.5f,%.5f'%(s['lat'],s['lon'])}
    print(len(only),'places need an old-map crop')
    if not only: sys.exit(0)
else: only=set(sys.argv[1:])
def none(s,why): NONE[s['id']]='%.5f,%.5f'%(s['lat'],s['lon']); print(why,s['id'])
old=json.load(open('build/topo/meta.json')) if os.path.exists('build/topo/meta.json') else {}
stop=''; missed=0; quiet=0      # why the asking stopped; places left without a crop this time; places in a row that got no answer
for s in S:
    if family(s['cat'])=='landmark': continue
    if only and s['id'] not in only:
        if s['id'] in old: meta[s['id']]=old[s['id']]
        continue
    # the loop goes on to the end even after the asking has stopped: the places after this one keep the crops they have (the lines above)
    if not stop and left()<=0: stop='the %d s for asking ran out'%BUDGET
    if stop: missed+=1; continue
    items=tnm(s['lat'],s['lon'])
    if items is None:
        print('map list did not answer',s['id']); missed+=1; quiet+=1
        if quiet>=3: stop='the list of maps did not answer for three places in a row'
        elif left()<=0: stop='the %d s for asking ran out'%BUDGET
        continue
    quiet=0
    it=pick(items,s)
    if not it: none(s,'no map'); continue      # the map list answered and had nothing; a failed request is not remembered
    tif=fetch(it['url'])
    if not tif: print('dl fail',s['id']); missed+=1; continue
    trim(tif)
    hw=1200 if s['prec']=='area' else 800
    try:
        from topocrop import crop      # asked for here: it needs rasterio, which the steps above do not
        im,bb=crop(tif,s['lat'],s['lon'],hw,512)
    except Exception as e:
        print('crop fail',s['id'],e); continue
    import numpy as np
    a=np.asarray(im)
    if (a.max(axis=2)<8).mean()>0.5: none(s,'mostly empty'); continue
    im.save(f"build/topo/{s['id']}.webp",quality=52,method=6)
    quad=re.sub(r'^USGS 1:\d+-scale Quadrangle for ','',it['title'])
    # v: the picture's stamp, the first six letters of its md5. The page asks for the picture under it, and the shelves the pictures
    # move to are matched by it (tools/topo_shelf.py), so the record can answer for a picture the Atlas no longer keeps itself.
    import hashlib
    meta[s['id']]={'b':[round(v,6) for v in bb],'y':it['year'],'q':quad,'sc':it['scale'],'v':hashlib.md5(open(f"build/topo/{s['id']}.webp",'rb').read()).hexdigest()[:6]}
    print(s['id'],it['year'],quad,os.path.getsize(f"build/topo/{s['id']}.webp"))
json.dump(meta,open('build/topo/meta.json','w'))
json.dump(dict(sorted(NONE.items())),open(NF,'w'))
if missed: print('WARNING: %d place%s got no old-map crop this time (%s); the next build asks again'%(missed,'' if missed==1 else 's',stop or 'the list of maps or the map itself did not come'))
print('done',len(meta))
