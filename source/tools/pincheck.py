#!/usr/bin/env python3
"""Contact sheets for checking pins against an aerial photo. Run after build_sites.py.
   python3 tools/pincheck.py --batch ri            every place in a batch
   python3 tools/pincheck.py id1 id2 ...           named places
   python3 tools/pincheck.py id@lat,lon ...        a named place drawn at another point (a trial: the title does not say how sure the pin is)
   add --lidar to either for a second sheet of the same squares as bare-ground LiDAR shading (research/pincheck_*_lidar_*.jpg).
   Use it for anything in woods: a cellar, a race or a wall shows there when the aerial shows only trees.
Each tile is a 300 m square centred on the pin, with a 30 m ring. A place with a parking or trailhead point (th=) gets a second
tile for that point, titled TRAILHEAD in blue: check it is a lot or a road shoulder and not somebody's house or yard. Sheets go to research/pincheck_*.jpg.
LOOK at every tile: is the ring on the structure, the ruin or the documented footprint? If not, move the pin
only when you can see the right spot; otherwise keep it, set prec='area', and say what you saw in the pin note."""
import sys
if any(x in('-h','--help') for x in sys.argv[1:]): print(__doc__); sys.exit(0)      # before anything is read or fetched; -h used to be taken for a place id
import sys,json,io,math,os,requests
from PIL import Image,ImageDraw
S={s['id']:s for s in json.load(open('build/sites.json'))}
a=sys.argv[1:]
LIDAR='--lidar' in a; DRY='--dry' in a; a=[x for x in a if x not in('--lidar','--ids','--dry')]          # ids are bare arguments; --ids is accepted because sessions type it
if a[:1]==['--batch']: ids=[i for i,s in S.items() if s.get('new')==a[1]]; tag=a[1]
else:
    # ids apart or joined by commas ("a,b" used to answer "unknown id a,b"). The sheet's name carries four letters made from the
    # ids, so two sessions or helpers checking different places in one workspace no longer write over each other's
    # pincheck_picked_1.jpg; the same ids always give the same name. Read the path the tool prints.
    import re,hashlib
    ids=[y for x in a for y in ([x] if '@' in x else re.split(r'[,\s]+',x)) if y]      # id@lat,lon keeps its own comma
    tag='picked_'+hashlib.md5(' '.join(sorted(ids)).encode()).hexdigest()[:4]
if not ids: sys.exit('no places matched')
if DRY:      # which places and which sheet, and nothing fetched
    bad=[i for i in ids if i.split('@')[0] not in S]
    print('would check',len(ids)-len(bad),'place(s):',' '.join(i for i in ids if i not in bad)); print('first sheet: research/pincheck_%s%s_1.jpg'%(tag,'_lidar' if LIDAR else ''))
    for i in bad: print('unknown id',i)
    sys.exit(1 if bad else 0)
PX=420; HALF=150
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import landunit
from sheettext import say      # a name with a letter the sheet's letters lack (é) is written with the plain letter, not as an empty box
from ortho import ortho            # each state's own leaf-off aerial where it publishes one, Esri satellite elsewhere (tools/ortho.py has the list)
def merc(la,lo): return lo*20037508.34/180, math.log(math.tan((90+la)*math.pi/360))*20037508.34/math.pi
PADQ='https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/PADUS_Public_Access/FeatureServer/0/query'
def land(s):
    """The public-land unit under a pin, from the place itself if the build looked it up, else asked for now (tools/landunit.py
    says how the answer is read: a reply that is not the service's own is "lookup failed", never "no public land", and a unit
    with no public access is not named)."""
    if s.get('pl'): return landunit.words(s['pl'])
    # asked up to three times: from a session's network the service drops about one question in three (December 23, 2026)
    return landunit.ask(lambda: requests.get(PADQ,params={'geometry':'%s,%s'%(s['lon'],s['lat']),'geometryType':'esriGeometryPoint','inSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'Unit_Nm,Pub_Access,MngNm_Desc','returnGeometry':'false','f':'json'},timeout=25).json())
WARN=[]
tiles=[]; ltiles=[]
def lidar_tile(s,i,asked):
    """The same 300 m square as shaded bare ground, from the elevation service lidar_dem picks for the spot. `asked` is the
    waiting answer for this place: every tile of the run was asked for at the start, four at a time (lidar_dem.start)."""
    from lidar_dem import shade,coarse,empty
    import numpy as np
    note='LiDAR bare ground'
    try:
        g,sc=asked.result()
        if empty(g): raise ValueError('no elevation here')
        if coarse(g,sc): note='NO 1 m LiDAR HERE: coarse model, shows nothing small'
        g=np.where(np.isfinite(g)&(g>-1000),g,np.nan); g=np.nan_to_num(g,nan=float(np.nanmin(g)))
        im=Image.fromarray(shade(g,sc)).convert('RGB')
    except Exception as e: im=Image.new('RGB',(PX,PX),'#444'); note='no LiDAR picture: '+str(e)[:60]; LFAIL.append(i)
    d=ImageDraw.Draw(im); c=PX//2; r=30/(2*HALF)*PX
    d.ellipse([c-r,c-r,c+r,c+r],outline='#ff2d95',width=2); d.line([c-8,c,c+8,c],fill='#ff2d95',width=2); d.line([c,c-8,c,c+8],fill='#ff2d95',width=2)
    d.rectangle([0,0,PX,34],fill='#000000'); d.text((5,3),say(f"{i}  [{s['prec']}/{s['st']}]"),fill='#ffffff'); d.text((5,18),say(note),fill='#ffb347' if note.startswith('NO') else '#bbbbbb')
    return im,note
todo=[]
for i in ids:
    if '@' in i:                                           # id@lat,lon: this place's tile drawn at another point, with nothing in the title to say whether it is right.
        i,_,at=i.partition('@'); s=S.get(i)                # For trying a model on pins whose answer is known (GUIDE.md section 14).
        if s:
            s=dict(s); s['lat'],s['lon']=[float(x) for x in at.split(',')]; s['prec']='?'; s.pop('th',None); s.pop('pl',None)
    else: s=S.get(i)
    if not s: print('unknown id',i); continue
    todo.append((i,s))
    if s.get('th'):                                        # the parking or trailhead point gets its own tile: it can land on a house too
        t=dict(s); t['lat'],t['lon']=s['th'][0],s['th'][1]; t['_th']=s.get('thn') or 'trailhead'; todo.append((i+' TRAILHEAD',t))
FAILED=[]; NOLAND=[]; LFAIL=[]
if LIDAR:      # asked for now, four at a time, while the aerials below are fetched: the LiDAR sheet used to wait for each tile in turn
    import time,lidar_dem
    _lt=time.time(); LASK=lidar_dem.start([(s['lat'],s['lon']) for i,s in todo],HALF,PX)
for _n,(i,s) in enumerate(todo):
    im=None; src=''
    for k in range(2):                                     # the state's aerial, then Esri, are both tried inside ortho(); a second go after a pause is for a dead moment on the network
        try: im,src=ortho(s['lat'],s['lon'],HALF,PX)
        except Exception: im=None
        if im is not None and not src.startswith('no aerial'): break
        im=None
        if k==0:
            import time; time.sleep(5)
    if im is None: im=Image.new('RGB',(PX,PX),'#7a1010'); src='DOWNLOAD FAILED: not a picture of the ground'; FAILED.append(i)
    ld=land(s)
    if landunit.failed(ld): NOLAND.append(i)      # not an answer about the land: no access warning can be drawn from it either way
    elif s.get('_th'):
        if not ld or landunit.closed(ld): WARN.append('%s (%s) is not on mapped public land: look at its tile and make sure it is a lot or a road shoulder, not a house or a yard'%(i,s['_th']))
    elif s.get('acc')=='public' and (not ld or landunit.closed(ld)): WARN.append('%s is marked public, but the pin is %s'%(i,('on land the public-land map calls closed: '+ld) if ld else 'not on mapped public land: say in the access note who owns it and how you know, or change the access type'))
    d=ImageDraw.Draw(im); c=PX//2; r=30/(2*HALF)*PX
    d.ellipse([c-r,c-r,c+r,c+r],outline='#ff2d95',width=3); d.line([c-8,c,c+8,c],fill='#ff2d95',width=2); d.line([c,c-8,c,c+8],fill='#ff2d95',width=2)
    d.rectangle([0,0,PX,34],fill='#000000'); d.text((5,3),say(f"{i}  [{s['prec']}/{s['st']}]" if not s.get('_th') else f"{i}: {s['_th']}"[:66]),fill='#ffffff' if not s.get('_th') else '#8fd3ff'); d.text((5,18),say(f"{s['lat']},{s['lon']}  {src}"),fill='#bbbbbb')
    d.rectangle([0,PX-16,PX,PX],fill='#000000'); d.text((5,PX-14),say(('land at the pin: '+ld) if ld else 'land at the pin: not on mapped public land'),fill='#7CFC98' if ld and not landunit.closed(ld) and not landunit.failed(ld) else '#ffb347')
    tiles.append(im); print(i,'|',src,'| land at the pin:',ld or 'not on mapped public land')
    if LIDAR:
        lim,note=lidar_tile(s,i,LASK[_n]); ltiles.append(lim); print(' ',note)
os.makedirs('research',exist_ok=True); PER=12
for T,suf in ((tiles,''),(ltiles,'_lidar')):
    for n in range(0,len(T),PER):
        part=T[n:n+PER]; cols=4; rows=math.ceil(len(part)/cols); sh=Image.new('RGB',(cols*PX,rows*PX),'#222')
        for k,im in enumerate(part): sh.paste(im,((k%cols)*PX,(k//cols)*PX))
        p=f'research/pincheck_{tag}{suf}_{n//PER+1}.jpg'; sh.save(p,quality=82); print('wrote',p)
if LIDAR: print('LiDAR: %d tile(s), asked for %d at a time while the aerials were fetched; the whole run took %d s.%s'%(len(ltiles),lidar_dem.AT_ONCE,time.time()-_lt,(' NO LiDAR PICTURE for '+', '.join(LFAIL)+': a grey tile is a failed download, not flat ground. Run the pin check again for these.') if LFAIL else ''))
for w in WARN: print('CHECK ACCESS:',w)
if NOLAND: print('LAND NOT CHECKED for',', '.join(NOLAND)+': the public-land service did not answer in three tries. That says nothing about the land. Run the pin check again for these before calling a place public.')
for f in FAILED: print('WARNING: no aerial came back for',f,'(red tile). That is a failed download, NOT empty ground: run the pin check again for it.')
print('To move a pin onto something you can see: python3 tools/pix.py pin <lat> <lon> <x> <y>   (lat,lon = the pin over the tile; x,y = the pixel in the sheet)')
