#!/usr/bin/env python3
"""Find a mapped feature by WHERE it is, not by its name: what OpenStreetMap has inside a box round a point.
   python3 tools/osmnear.py <lat> <lon> [metres=500] [layer ...] [-g pattern]      several layers in one call, apart or joined by commas
        layers: railways highways waterways buildings amenities tourism trails water landuse leisure shops pois educational medical
                (default: railways highways waterways tourism). Also: roads (highways), parking (amenities tagged parking).
        -g pattern   keep only features whose tags match, e.g. -g 'tunnel|bridge|ruins|abandoned|disused'
tools/nom.py finds a thing by name. This finds the unnamed tunnel, the abandoned rail bed or the ruin you know is near a
spot (the Steep Rock railroad tunnel in Connecticut was found this way, by its tunnel tag). It reads the copy of
OpenStreetMap that Esri hosts as feature layers for North America, which answers from cloud machines when the Overpass
servers do not. That copy lags OpenStreetMap by weeks and carries only the commoner tags. It has no layer of historic tags
and none of barriers: ask buildings, tourism or pois with -g 'historic|ruins|memorial'.

The point printed for a building or any other outline is its MIDDLE; for a line, the vertex half way along. Until
December 22, 2026 an outline gave the vertex half way round it, a corner, and a pin set from it landed 5 to 25 m off.
Test: tools/osmnear_test.py."""
import os,sys,math,re
BASE=os.environ.get('OSM_LAYERS_URL') or 'https://services6.arcgis.com/Do88DoK2xjTUCXd1/arcgis/rest/services/OSM_NA_%s/FeatureServer/0/query'      # the variable: for a test's stand-in
class Refused(RuntimeError):
    """the server answered, and the answer was an error"""
LAYERS=('Railways','Highways','Waterways','Buildings','Amenities','Tourism','Trails','Water','Landuse','Leisure','Shops','POIs','Educational','Medical')      # what the server has as OSM_NA_<name> (asked December 22, 2026)
ALIAS={'amenity':'Amenities','building':'Buildings','railway':'Railways','rail':'Railways','roads':'Highways','road':'Highways','highway':'Highways','waterway':'Waterways',
       'trail':'Trails','shop':'Shops','poi':'POIs','school':'Educational','schools':'Educational','education':'Educational'}
NONE={'historic':"there is no layer of historic tags: ask buildings, tourism or pois with  -g 'historic|ruins|memorial'",
      'barrier':'there is no layer of barriers (gates, fences, walls) in this copy of OpenStreetMap','barriers':'there is no layer of barriers (gates, fences, walls) in this copy of OpenStreetMap'}
def layer(word):
    """(the server's name for the layer a word means, a pattern the word implies or None, '') or (None, None, why not).
    A word used to be pasted into the service's address as it stood, and "amenity", "roads", "parking", "historic" and
    "barriers" each came back as "Invalid URL"."""
    w=str(word or '').strip().lower()
    for L in LAYERS:
        if w==L.lower(): return L,None,''
    if w in ALIAS: return ALIAS[w],None,''
    if w=='parking': return 'Amenities',re.compile(r'amenity=parking|parking=',re.I),''
    if w in NONE: return None,None,'no layer "%s": %s'%(w,NONE[w])
    return None,None,'no layer "%s". The layers are: %s (also roads, parking).'%(w,', '.join(L.lower() for L in LAYERS))
def centre(g):
    """(lon, lat) to print for a feature's shape: the middle of an outline, the vertex half way along a line, the point itself; None for no shape"""
    g=g or {}
    if g.get('rings'):
        ring=max(g['rings'],key=len); A=cx=cy=0.0; ox,oy=ring[0][0],ring[0][1]      # measured from its first corner: at a longitude of -73 the products below lose their last digits otherwise
        for (x1,y1),(x2,y2) in zip(ring,ring[1:]+ring[:1]):      # the outline's own centre of area
            x1-=ox; x2-=ox; y1-=oy; y2-=oy; c=x1*y2-x2*y1; A+=c; cx+=(x1+x2)*c; cy+=(y1+y2)*c
        if abs(A)>1e-14:
            x,y=ox+cx/(3*A),oy+cy/(3*A)
            if min(p[0] for p in ring)<=x<=max(p[0] for p in ring) and min(p[1] for p in ring)<=y<=max(p[1] for p in ring): return (x,y)
        return ((min(p[0] for p in ring)+max(p[0] for p in ring))/2,(min(p[1] for p in ring)+max(p[1] for p in ring))/2)
    pts=[p for part in (g.get('paths') or []) for p in part]
    if pts: return tuple(pts[len(pts)//2])
    if 'x' in g and 'y' in g: return (g['x'],g['y'])
    return None
def words(rest):
    """the layers asked for: several may be given, apart or joined by commas ("buildings,tourism"); none means the usual four"""
    return [w for x in rest for w in re.split(r'[,\s]+',x) if w] or ['railways','highways','waterways','tourism']
SKIP={'OBJECTID','osm_id','osm_version','osm_timestamp','osm_uid','osm_user','osm_changeset','Shape__Length','Shape__Area','source_transform','source_date','source_ref','attribution'}
def features(la,lo,m,ly,timeout=60):
    """what the layer ly holds in the box m metres round a point, as [(metres off, (lat, lon), tags)]; raises when it cannot be asked"""
    import requests
    dla=m/111320; dlo=m/(111320*math.cos(math.radians(la)))
    r=requests.get(BASE%ly,params={'geometry':f'{lo-dlo},{la-dla},{lo+dlo},{la+dla}','geometryType':'esriGeometryEnvelope','inSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'*','returnGeometry':'true','outSR':4326,'geometryPrecision':5,'resultRecordCount':400,'f':'json'},timeout=timeout)
    r.raise_for_status(); j=r.json()
    if 'error' in j: raise Refused(j['error'].get('message') or 'error')
    out=[]
    for f in j.get('features',[]):
        mid=centre(f.get('geometry'))
        if not mid: continue
        t={k:v for k,v in f['attributes'].items() if v not in (None,'',' ') and k not in SKIP}
        out.append((math.hypot((mid[1]-la)*111320,(mid[0]-lo)*111320*math.cos(math.radians(la))),(mid[1],mid[0]),t))
    return out
def main(a):
    try:
        import signal; signal.signal(signal.SIGPIPE,signal.SIG_DFL)      # piped into head: stop quietly once the reader has enough, with no BrokenPipeError
    except Exception: pass
    pat=None
    if '-g' in a:
        i=a.index('-g')
        if i+1>=len(a): sys.exit("-g takes a pattern after it:  -g 'ruins|bunker|historic'")
        try: pat=re.compile(a[i+1],re.I)
        except re.error as e: sys.exit('-g: the pattern %r cannot be read (%s)'%(a[i+1],e))
        a=a[:i]+a[i+2:]
    if len(a)<2: sys.exit(__doc__)
    la,lo=float(a[0]),float(a[1]); rest=a[2:]; m=500.0
    if rest and re.match(r'^\d+(\.\d+)?$',rest[0]): m=float(rest[0]); rest=rest[1:]
    words=globals()['words'](rest)
    for word in words:
        ly,own,why=layer(word)
        if not ly: print('##',word,'->',why); continue
        try: found=features(la,lo,m,ly)
        except Refused as e: print('##',word,'->',e); continue
        except Exception as e: print('##',word,'-> ERROR',str(e)[:80]); continue
        out=[]
        for d,at,t in found:
            s=' '.join('%s=%s'%kv for kv in sorted(t.items()))
            if (pat and not pat.search(s)) or (own and not own.search(s)): continue
            out.append((d,'%.5f,%.5f'%at,s[:230]))
        print('##',word,':',len(out),'feature(s) within',int(m),'m'+(' matching' if pat or own else ''))
        for d,p,s in sorted(out)[:40]: print('  %4d m  %s  %s'%(d,p,s))
if __name__=='__main__': main(sys.argv[1:])
