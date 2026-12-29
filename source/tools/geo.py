#!/usr/bin/env python3
"""The ArcGIS world geocoder, for a street address or a named place anywhere the Atlas covers.
   python3 tools/geo.py "641 Sudderth Drive, Ruidoso, NM" ["another address, town, ST" ...]
       prints lat, lon, the kind of match (PointAddress lands on the building; StreetAddress is interpolated along the
       street; POI is a named place) and the score. A two-letter state or province at the end of the address keeps the
       search inside that state's box, so "Pine Street, Manchester, CT" is not taken for Manchester, England.
   python3 tools/geo.py queries.json [results.json]    the older batch form: {"id": "address", ...} or a plain list of
       addresses; each is kept inside the state named at its end, and an address with no state is searched in New York
Give a house number and a ZIP where you have them; nom.py (OpenStreetMap) is the other route, and often has the
building's own mapped name."""
import json,urllib.request,urllib.parse,time,sys,os,re,math
UA={'User-Agent':'lost-hidden-atlas-research/1.0'}
NYBOX='-75.2,41.6,-73.2,44.3'
def _state(q):
    """the key of the state or province an address ends in, by its two letters or its name spelled out ("Golden, CO", "Golden, Colorado 80401"), or None"""
    m=re.search(r',\s*([A-Za-z][A-Za-z .]*?)(?:\s+\d{5}(?:-\d{4})?)?\s*$',q)
    if not m: return None
    w=re.sub(r'\s+',' ',m.group(1).strip().lower())
    if len(w)==2: return w
    try:
        sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import states
        return {s['name'].lower():s['k'] for s in states.STATES}.get(w)
    except Exception: return None
def box(q):
    k=_state(q)
    if not k: return None
    try: rs=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build','states.json')))[k]
    except Exception: return None
    xs=[r[i] for r in rs for i in range(0,len(r),2)]; ys=[r[i] for r in rs for i in range(1,len(r),2)]
    return '%.3f,%.3f,%.3f,%.3f'%(min(xs)-0.05,min(ys)-0.05,max(xs)+0.05,max(ys)+0.05)
REVERSE=os.environ.get('REVERSE_URL') or 'https://geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/reverseGeocode'      # the variable: for a test's stand-in
def reverse(lat,lon,metres=60,timeout=30):
    """the street address nearest a point -> (address, metres off, (lat, lon) of the address), or None where there is none within reach; raises when it cannot be
    asked. Street addresses only: left to itself the service also names a business or a practice, which may be a person's name."""
    p={'location':'%s,%s'%(lon,lat),'f':'json','distance':int(metres),'featureTypes':'PointAddress,StreetAddress'}
    j=json.load(urllib.request.urlopen(urllib.request.Request(REVERSE+'?'+urllib.parse.urlencode(p),headers=UA),timeout=timeout))
    if 'error' in j:
        e=j['error']
        if 'Unable to find address' in ' '.join(e.get('details') or []): return None
        raise RuntimeError(e.get('message') or 'error')
    a=(j.get('address') or {}).get('Match_addr'); at=j.get('location') or {}
    if not a: return None
    return a,math.hypot((at.get('y',lat)-lat)*111320,(at.get('x',lon)-lon)*111320*math.cos(math.radians(lat))),(at.get('y',lat),at.get('x',lon))
def arc(q,ext=NYBOX,n=1):
    p={'SingleLine':q,'f':'json','maxLocations':n,'outFields':'Addr_type,Match_addr'}
    if ext: p['searchExtent']=ext
    j=json.load(urllib.request.urlopen(urllib.request.Request('https://geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/findAddressCandidates?'+urllib.parse.urlencode(p),headers=UA),timeout=30))
    c=j.get('candidates') or []
    if not c: return None
    if n>1: return [(round(x['location']['y'],5),round(x['location']['x'],5),x['attributes'].get('Addr_type'),x['score'],x['address']) for x in c]
    c=c[0]; return (round(c['location']['y'],5),round(c['location']['x'],5),c['attributes'].get('Addr_type'),c['score'],c['address'])
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0].endswith('.json'):
        qs=json.load(open(a[0]))
        if isinstance(qs,list): qs={str(i):q for i,q in enumerate(qs)}          # a plain list of addresses is taken too
        res=json.load(open(a[1])) if len(a)>1 and os.path.exists(a[1]) else {}
        ny=box('x, NY') or NYBOX                                               # the whole state: the old box stopped at 41.6 N and missed Westchester, the city and Long Island
        for k,q in qs.items():
            if k in res: continue
            try: res[k]=arc(q,box(q) or ny)                                     # an address ending in another state is no longer searched in New York
            except Exception as e: res[k]=['ERR',str(e)]
            print(k,'|',q,'->',res[k]); time.sleep(0.15)
        if len(a)>1: json.dump(res,open(a[1],'w'),indent=0)          # without a second argument the answers are only printed (it used to crash here)
        sys.exit(0)
    for q in a:
        b=box(q)
        try: r=arc(q,b,3)
        except Exception as e: print(q,'-> failed:',str(e)[:80]); continue
        print(q+('' if b else '   (no state at the end: searched the whole world)'))
        for x in r or []: print('   %.5f, %.5f  %-14s score %s  %s'%x)
        if not r: print('   nothing found')
        time.sleep(0.2)
