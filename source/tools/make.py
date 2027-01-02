import json,re,base64,os,datetime,hashlib,shutil,sys
R=os.environ.get('ATLAS','/home/claude/atlas').rstrip('/')+'/'
S=json.load(open(R+'build/sites.json')); HUBS=json.load(open(R+'build/hubs.json')); TM=json.load(open(R+'build/topo/meta.json'))
# The old maps' shelves (tools/topo_shelf.py, which holds the rule and says why): a place whose picture a shelf holds is marked
# with the shelf's number (tm.s) and the page fetches it there; the Atlas keeps its own copy a day longer, then no more.
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import topo_shelf
SHELF=topo_shelf.config(R); SHELVED=json.load(open(R+'build/topo/shelved.json')) if os.path.exists(R+'build/topo/shelved.json') else {}; SHELFDAY=topo_shelf.today()
topo={}
for s in S:
    s.pop('snap',None)
    for k in ('name2','look','hook','accn','years'):
        if not s.get(k): s.pop(k,None)
    if not s.get('now'): s.pop('now',None)
    if not s.get('links'): s.pop('links',None)
    if not s.get('tags'): s.pop('tags',None)
    m=TM.get(s['id']); p=R+f"build/topo/{s['id']}.webp"; have=os.path.exists(p)
    tv=(hashlib.md5(open(p,'rb').read()).hexdigest()[:6] if have else m.get('v')) if m else None      # the picture's stamp: from the picture when it is on file, else from the record
    where=topo_shelf.plan(s['id'],tv,have,SHELVED,SHELF,SHELFDAY) if (m and tv) else None
    if where:
        s['tm']={'y':m['y'],'q':m['q'],'sc':m['sc'],'b':m['b'],'v':tv}
        if where[0]: s['tm']['s']=where[0]      # on a shelf: the page fetches it from that shelf's site
        topo[s['id']]=where[1]      # the places that have an old map; True: the picture is copied to the hosted copy's topo/ below (the Atlas still keeps it)
md=open(R+'src/catalogue.md').read()
tk=[]
for line in md.split('## Research toolkit')[1].split('**Five tells')[0].split('\n'):
    m=re.match(r'\| (.+?) \| (.+?) \| \[(.+?)\]\((.+?)\) \|',line)
    if m and m.group(1)!='Resource': tk.append([m.group(1),m.group(2),m.group(4)])
tells=[re.sub(r'^- ','',l) for l in md.split('**Five tells of a lost building**')[1].split('## ')[0].strip().split('\n') if l.startswith('- ')]
rules=[re.sub(r'^- ','',l) for l in md.split('**Access and legal notes**')[1].split('## ')[0].strip().split('\n') if l.startswith('- ')]
# The owner's early episode ideas. The app no longer shows them (November 21, 2026: the Guide tab's list and the filter went),
# but places still carry these tags and tools/check.py reads the allowed tags from this list, so it stays.
series=[
 ['now','Watch it disappear: 2026','Now. The Central Warehouse demolition runs through this winter.'],
 ['trolleyparks','Trolley parks','Summer, to match the old postcards. Scout the woods in leaf-off months first. Now includes Whalom, Norumbega, Mountain Park and Lincoln Park in Massachusetts.'],
 ['cemeteries',"The cemeteries that moved (and the ones that didn't)",'Any time. Be respectful filming at active cemeteries.'],
 ['burned','Burned on purpose','Fall for escarpment views; spring for the Laurel House foundations.'],
 ['inclines','Inclines and funiculars','Leaf-off for the Otis grade; summer for the Prospect Mountain road.'],
 ['canal','The canal you can still touch','Spring before leaf-out. Low water helps at the aqueducts.'],
 ['monitor','The Monitor trail',"Pair a Troy day with an Adirondack day."],
 ['stations','Stations they tore down','Any time. Albany\'s surviving station is the contrast.'],
 ['drowned','Drowned valleys','Late summer to fall droughts. Check DEP permit rules first.'],
 ['hotels','Hotels that ate the mountains','Fall color; Overlook any season.'],
 ['stove','Stove capital, iron city','Winter. Good indoor archive pairing at the Albany Institute.'],
 ['amusements','Dead amusements','Knox Cave by permit only, mid-May to September 30.'],
 ['renewal','Bulldozed downtowns','Any time. Bring 1950s photographs for then-and-now shots.'],
 ['forts','Forts under the streets','Any time. Early Sunday morning for empty streets.'],
]
aerial=[
 ['Historic Aerials','Air photos lined up on a modern map, with a year picker. Coverage varies by county. Free to browse with a watermark. Every place page opens its own spot there.','https://www.historicaerials.com/viewer'],
 ['USGS EarthExplorer','Free downloads of single government air-photo frames from the 1940s on. Needs a free account; choose "Aerial Photo Single Frames" and search by coordinates.','https://earthexplorer.usgs.gov/'],
 ['Cornell: New York aerial photographs','About 50,000 contact prints from 1936 to 1995 across 48 counties. Browse by county and year.','https://digital.library.cornell.edu/collections/aerialny'],
 ['Skidmore: Saratoga County air photos','1948, 1960, 1968 and 1986 flights from the county Soil and Water collection, chosen from a map. Worth checking for Luna Park, Forest Park and Kaydeross.','https://www.skidmore.edu/gis/visual-landscape/index.php'],
 ['Andy Arthur: 1952 Albany and Schenectady','Ready-made 1952-versus-today overlays for downtown Albany, the Stockade, the West Albany yards, the Pine Bush and more.','https://andyarthur.org/'],
 ['USGS topoView','Every edition of every USGS sheet, free, with a timeline. The Atlas old-map overlays are cut from these.','https://ngmdb.usgs.gov/topoview/viewer/'],
]
V=os.environ.get('ATLAS_V') or datetime.datetime.now().strftime('%y%m%d%H%M')     # ATLAS_V: build under a given version, to see whether anything but the stamp changed
import sys; sys.path.insert(0,R+'tools')
from states import STATES
data={'v':V,'states':[{'k':s['k'],'name':s['name'],'legal':s['legal'],'regions':[list(r) for r in s['regions']]} for s in STATES],'outlines':json.load(open(R+'build/states.json')),'batches':json.load(open(R+'build/batches.json')),'built':(os.environ.get('ATLAS_BUILT') or datetime.date.today().strftime('%B %-d, %Y')),'sites':S,'hubs':HUBS,'aerial':aerial,'toolkit':tk,'tells':tells,'rules':rules,'alias':(json.load(open(R+'build/alias.json')) if os.path.exists(R+'build/alias.json') else {})}
# where "Add your photo" sends (tools/sendto.py): with no address the button is not shown
import sendto as _sendto
if _sendto.photo_to(): data['pto']=_sendto.photo_to()
# what came of each photograph people sent (source/inbox/photos_done.txt in the repository this workspace was set up from, named in
# .repo): {the first twelve letters of its hash: the place it was taken for | 1 kept for later | 0 not used}. The app remembers the hash
# of what it sent and tells the sender where each one stands (tools/sentstatus_test.js). Left out when nothing has been dealt with.
try:
    import photo_inbox as _pin
    _phd=_pin.outcomes(open(R+'.repo').read().strip()) if os.path.exists(R+'.repo') else {}
except Exception as _e: print('make.py: what came of the sent photographs could not be read (%s); left out'%str(_e)[:80]); _phd={}
if _phd: data['phd']=_phd
# The old rail and canal lines, cut up for the hosted copy: one file for each state, a thinned picture of them all, and
# the index of both, which goes in the page data (tools/lines_split.py). The app uses the index only on the hosted copy.
import lines_split
LSTATE,LWIDE,data['lx']=lines_split.split(json.load(open(R+'build/lines.json',encoding='utf-8')))
def js(o): return json.dumps(o,separators=(',',':'),ensure_ascii=False).replace('</','<\\/').replace('<!--','\\u003c!--')      # text in a place can never end the script element or open a comment in it
css=open(R+'src/app.css').read()
lcss=open(R+'cache/leaflet.min.css').read()
lcss=re.sub(r'url\([^)]*\)','none',lcss)
body=open(R+'src/app.body.html').read()
app=open(R+'src/app.js').read()
fonts='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Condensed:wght@500;600;700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap">'
head='<title>Lost &amp; Hidden Atlas</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'+fonts+'\n<style>\n'+lcss+'\n'+css+'\n</style>\n'
# The two single-file copies are written piece by piece, never held whole. Until December 5, 2026 each was built as one string and
# so were two more on the way to them: four strings of about 400 million characters, and because one character outside the basic
# plane makes Python keep four bytes for every character of a string, about 1.6 GB apiece. The build needed 6.2 GB, the sessions'
# memory limit is a little over that, and that evening it was killed with nothing changed but a few more places. Written in pieces
# the files are byte for byte what they were (tools/make_test.py holds the build to it) and the build needs a tenth of the memory.
def _raw(name): return open(R+name).read().replace('</','<\\/')
def put(path,parts):
    """write the parts to a file one after another; the number of characters written"""
    n=0
    with open(path,'w') as f:
        for p in parts: f.write(p); n+=len(p)
    return n
REST=['<script type="application/json" id="d-sites">',js(data),'</script>\n',
 '<script type="application/json" id="d-base">',_raw('build/base.json'),'</script>\n',
 '<script type="application/json" id="d-lines">',_raw('build/lines.json'),'</script>\n',
 # The single-file copies carry no old survey maps since January 1, 2027. They held every one as text: with 24,000 maps that was
 # 1 GB in each file and 2 GB more in memory, and the build passed the 3 GB it is held to (tools/make_test.py failed on main,
 # and sessions were being killed for memory). Nothing published reads these two files; the hosted copy has each map as a file.
 '<script type="application/json" id="d-topo">','{}','</script>\n',
 '<script type="application/json" id="d-leads">',_raw('build/leads.json'),'</script>\n',
 '<script>\n',app,'\n</script>\n']
os.makedirs(R+'dist',exist_ok=True)
put(R+'dist/atlas-artifact.html',[head,body,'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>\n']+REST)
NFULL=put(R+'dist/Lost-and-Hidden-Atlas.html',['<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n'
 '<style>:root{color-scheme:light}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n',head,'</head>\n<body>\n',body,
 '<script>',open(R+'cache/leaflet.min.js').read(),'</script>','\n']+REST+['</body>\n</html>\n'])
del REST
print(len(S),'sites',len(topo),'topo',len(tk),'toolkit',len(tells),len(rules),'bytes',NFULL)

# ---- hosted copy: a small page plus separate files that load when needed ----
WEB=R+'dist/web/'
for d in ('data','topo'):
    shutil.rmtree(WEB+d,ignore_errors=True); os.makedirs(WEB+d)
for i in topo:
    if topo[i]: shutil.copyfile(R+f'build/topo/{i}.webp',WEB+f'topo/{i}.webp')
# What each scheduled job still has waiting (tools/waiting.py), so a job can ask "is there anything for me?" from a bare clone,
# before it sets up, and the owner's morning watch can say when a job has run dry (December 1, 2026). No date in it: the file
# must stay the same when the places have not changed, or every build would look like a new version.
import waiting as _wq
json.dump(_wq.build(os.path.abspath(R or '.')),open(WEB+'data/waiting.json','w',encoding='utf-8'),separators=(',',':'),sort_keys=True)
# Drive times leave the hosted page (November 22, 2026). Each place carried its routed time and distance from every start city in
# reach, about 29 of them: a fifth of the page, 0.64 MB of the 3.3 MB a first visit downloads, and wanted only once a reader has
# chosen a start city. They go out as one file per start city, data/dt/<city>-<stamp>.json = {place id: [minutes, miles]}, and the
# page lists the stamps (dtx). app.js fetches the chosen city's file (dtLoad) and shows estimates until it has it. The single-file
# copies written above keep the times inside: they cannot fetch.
os.makedirs(WEB+'data/dt'); _dth={}
for s in S:
    for h,v in (s.pop('dt',None) or {}).items(): _dth.setdefault(h,{})[s['id']]=v
data['dtx']={}
for h,t in sorted(_dth.items()):
    txt=json.dumps(t,separators=(',',':'),sort_keys=True); x=hashlib.md5(txt.encode()).hexdigest()[:8]
    open(WEB+f'data/dt/{h}-{x}.json','w',encoding='utf-8').write(txt); data['dtx'][h]=x
# Places outside the Atlas's rule (tools/off.py; build/off.json, which build_sites.py writes). They are not among the places: they
# go out as one more file, data/off/<stamp>.json, which the app fetches only for a reader who has switched "Show places outside
# the Atlas's rule" on under the gear (the owner, December 23, 2026: "still on the atlas, but they don't show up by default ...
# Make it a hard rule, but also make a toggle"). Each carries off, the reason (late, modern, notwanted, nearmiss); who asked and why stays
# in the repository. They get no old-map crop and no drive times. The page says how many there are and the stamp (off).
_OFF=json.load(open(R+'build/off.json',encoding='utf-8')) if os.path.exists(R+'build/off.json') else []
if _OFF:
    for s in _OFF:
        s.pop('snap',None); s.pop('dt',None); s['off']=s['off'][0]
        for k in ('name2','look','hook','accn','years','now','links','tags'):
            if not s.get(k): s.pop(k,None)
    _ob=json.dumps({'sites':_OFF},ensure_ascii=False,separators=(',',':'),sort_keys=True).encode('utf-8'); _oh=hashlib.md5(_ob).hexdigest()[:8]
    os.makedirs(WEB+'data/off'); open(WEB+'data/off/%s.json'%_oh,'wb').write(_ob); data['off']={'n':len(_OFF),'h':_oh}
open(WEB+'data/lines.json','w').write(open(R+'build/lines.json').read())      # every line in one file: what the Android app reads, and what the next build starts from
os.makedirs(WEB+'data/lines')
for k,txt in LSTATE.items(): open(WEB+f'data/lines/{k}.json','w',encoding='utf-8').write(txt)
open(WEB+'data/lines/wide.json','w',encoding='utf-8').write(LWIDE)
open(WEB+'data/leads.json','w').write(open(R+'build/leads.json').read())
# The leads' second file: Native American sites and leads on reservation land, which the app fetches only for a reader who
# switches them on under the gear (tools/leads.py). Its name carries the stamp that data/leads.json gives in x.native.h.
_lx=(json.load(open(R+'build/leads.json',encoding='utf-8')).get('x') or {}).get('native')
if _lx:
    _nb=open(R+'build/leads_native.json','rb').read()
    if hashlib.md5(_nb).hexdigest()[:8]!=_lx['h'] or len(json.loads(_nb)['p'])!=_lx['n']: sys.exit('make.py: build/leads_native.json does not match what build/leads.json says of it: run  python3 tools/leads.py  (or setup.sh again)')
    os.makedirs(WEB+'data/leads'); open(WEB+'data/leads/native-%s.json'%_lx['h'],'wb').write(_nb)
if os.path.exists(R+'build/pockets.json'):       # historic pockets (tools/pockets.py); fetched only when the layer is turned on
    pj=json.load(open(R+'build/pockets.json',encoding='utf-8'))
    for part in ('m','r','d'): pj.setdefault(part,[])     # empty, for an Android app built before the detail moved to one file per state
    # The layer goes out in pieces since November 20, 2026, as the vanished places and mines do: data/pock/index.json (for
    # each state its counts, the stamp of its detail file h, the stamp of its discs kh and its box b), the discs of one state
    # in data/pock/<state>-k-<kh>.json, and its markers and listings in data/pock/<state>.json. The page fetches the index
    # when the layer is switched on and a state's discs when the map looks at it. data/pockets.json, the whole layer in one
    # file, is what copies of the Android app built before that read: it stays, frozen at the fifteen states it then held.
    PK_OLD=('ny','ma','vt','ct','nh','nj','pa','ri','me','md','de','dc','va','oh','wv')
    _old=dict(pj,s={k:v for k,v in pj.get('s',{}).items() if k in PK_OLD},k=[r for r in pj['k'] if r[8] in PK_OLD])
    open(WEB+'data/pockets.json','w',encoding='utf-8').write(json.dumps(_old,separators=(',',':'),ensure_ascii=False))
    os.makedirs(WEB+'data/pock'); _ix={}
    for k,v in pj.get('s',{}).items():
        shutil.copyfile(R+f'build/pock/{k}.json',WEB+f'data/pock/{k}.json')   # one state's markers and listings, fetched when the map is zoomed in there
        _rows=[r for r in pj['k'] if r[8]==k]
        if not _rows: continue
        _txt=json.dumps({'k':_rows},separators=(',',':'),ensure_ascii=False); _kh=hashlib.md5(_txt.encode('utf-8')).hexdigest()[:8]
        open(WEB+f'data/pock/{k}-k-{_kh}.json','w',encoding='utf-8').write(_txt)
        _ix[k]=dict(v,kh=_kh,n=len(_rows),b=[round(min(r[0]-r[2]/70000 for r in _rows),3),round(min(r[1]-r[2]/50000 for r in _rows),3),round(max(r[0]+r[2]/70000 for r in _rows),3),round(max(r[1]+r[2]/50000 for r in _rows),3)])
    open(WEB+'data/pock/index.json','w',encoding='utf-8').write(json.dumps({'v':4,'s':_ix},separators=(',',':'),ensure_ascii=False))
if os.path.exists(R+'build/walls.json'):         # stone walls found on LiDAR (tools/walls.py); the index when the layer is switched on, a cell when zoomed in there
    shutil.copyfile(R+'build/walls.json',WEB+'data/walls.json'); shutil.copytree(R+'build/walls',WEB+'data/walls')
if os.path.exists(R+'src/photos.json'):          # photo details gathered ahead of time (tools/photos.py): only for places that still exist
    _ph=json.load(open(R+'src/photos.json',encoding='utf-8')); _ids={s['id'] for s in S}|{s['id'] for s in _OFF}      # a place outside the rule keeps its pictures for the reader who switches it on
    import photo_find      # pictures found on Wikimedia Commons near a pin (tools/pics_*.py) fill the places whose own article gave none
    open(WEB+'data/photos.json','w',encoding='utf-8').write(json.dumps({'asof':_ph.get('asof',''),'p':photo_find.merge(_ph['p'],photo_find.all_pics(R+'tools'),_ids),'x':photo_find.merge_more(photo_find.all_more(R+'tools'),_ids,__import__('oldview').all_old(R+'tools'))},separators=(',',':'),ensure_ascii=False))      # x: a place's further photographs, its gallery (tools/ownphoto.py add --more)
# The optional lead layers (tools/vanished.py, tools/mines.py), fetched only when switched on. Each goes out in pieces:
# data/<layer>/index.json (the kinds of point, and for each state its count, a stamp and its box) and one file per state,
# data/<layer>/<state>-<stamp>.json, which the app fetches when the map is zoomed in there or the reader stands there.
# data/<layer>.json, the whole layer in one file, is still written for copies of the Android app built before November 20, 2026,
# which read nothing else; it holds only the eleven states it held then, so it grows no further. Drop it when those are gone.
XL_OLD=('ny','ma','vt','ct','nh','nj','pa','ri','me','mo','ks')
for extra in ('vanished','mines'):
    if not os.path.exists(R+f'build/{extra}.json'): continue
    _d=json.load(open(R+f'build/{extra}.json',encoding='utf-8')); _by={}
    for _r in _d['p']: _by.setdefault(_r[-1],[]).append(_r)
    os.makedirs(WEB+f'data/{extra}'); _s={}
    for _k in sorted(_by):
        _txt=json.dumps({'p':_by[_k]},separators=(',',':'),ensure_ascii=False); _h=hashlib.md5(_txt.encode('utf-8')).hexdigest()[:8]
        open(WEB+f'data/{extra}/{_k}-{_h}.json','w',encoding='utf-8').write(_txt)
        _la=[r[0] for r in _by[_k]]; _lo=[r[1] for r in _by[_k]]
        if min(_lo)<0<max(_lo): _lo=[x for x in _lo if x<0]      # Alaska's last islands lie past 180 degrees: left out of the box, or it would wrap the world
        _s[_k]={'n':len(_by[_k]),'h':_h,'b':[round(min(_la)-0.005,2),round(min(_lo)-0.005,2),round(max(_la)+0.005,2),round(max(_lo)+0.005,2)]}
    open(WEB+f'data/{extra}/index.json','w',encoding='utf-8').write(json.dumps({'v':2,'t':_d['t'],'s':_s},separators=(',',':'),ensure_ascii=False))
    _old=[r for r in _d['p'] if r[-1] in XL_OLD]
    open(WEB+f'data/{extra}.json','w',encoding='utf-8').write(json.dumps({'v':_d.get('v',1),'t':_d['t'],'p':_old,'s':{k:v for k,v in _d['s'].items() if k in XL_OLD}},separators=(',',':'),ensure_ascii=False))
open(WEB+'app.js','w').write(app)
open(WEB+'leaflet.js','w').write(open(R+'cache/leaflet.min.js').read())
# ---- The places go out in two parts (January 2027). The page held every place whole and was 62 MB, fetched and read before
# anything could show; at about 59,000 places it would also have passed the 100 MB GitHub allows one file. The page now
# carries, for every place, what the map, the list, the filters and the sorting read. The write-up (story, look, hook, accn),
# the sources (links), the pin note (pn) and the full records of its old map (tm) and its build dates (bd) are in data/p/, in
# 256 files by a sum of the place's id (pb_of: the same sum as pbOf in app.js), each named with a stamp of its content, so a
# file is fetched again only when one of its places changed. data['pb'] is the 256 stamps, eight letters each, in order.
# Of tm the page keeps only its stamp (the "Old map" filter and the saving of every old map read it), of bd what the
# filters, the sorting and a list row read. app.js puts a place together again when it is opened ("a place in two parts").
HEAVY=('story','look','accn','hook','links','pn')
BD_SHORT=('t','lo','hi','q','i')
def pb_of(i):
    h=0x811c9dc5
    for ch in i.encode('utf-8'): h=((h^ch)*0x01000193)&0xffffffff
    return '%02x'%(h&255)
# The places are taken apart where they lie (nothing after this reads a write-up): a second copy of them all does not fit in
# the 3 GB the build is held to (tools/make_test.py).
_parts={('%02x'%i):{} for i in range(256)}
for s in data['sites']:
    if any(ord(c)>127 for c in s['id']): raise SystemExit('a place id with a letter outside ASCII: '+s['id']+' (pb_of and pbOf would not agree on it)')
    rest={k:s.pop(k) for k in HEAVY if k in s}
    if 'tm' in s: rest['tm']=s['tm']; s['tm']={k:s['tm'][k] for k in ('v','s') if k in s['tm']}      # the page keeps the picture's stamp and its shelf: enough to fetch it
    if 'bd' in s: rest['bd']=s['bd']; s['bd']={k:s['bd'][k] for k in BD_SHORT if k in s['bd']}
    _parts[pb_of(s['id'])][s['id']]=rest
os.makedirs(WEB+'data/p'); _pb=''
for _b in sorted(_parts):
    _txt=json.dumps(_parts.pop(_b),separators=(',',':'),ensure_ascii=False,sort_keys=True); _h=hashlib.md5(_txt.encode('utf-8')).hexdigest()[:8]
    open(WEB+f'data/p/{_b}-{_h}.json','w',encoding='utf-8').write(_txt); _pb+=_h
del _txt
data['pb']=_pb
if SHELF['n']>0 and '{n}' in SHELF['url']: data['tsh']=SHELF['url']      # where the old maps' shelves are: {n} is a place's tm.s (tools/topo_shelf.py)
# ---- The places leave the page (January 2, 2027; the owner, of a second sooner on a phone: "I think we should do that"). The page
# was 15 MB, all but a quarter of a megabyte of it the list of places, and a browser could show nothing and fetch nothing else
# until it had read its way through that. The list is now a file beside the page, data/sites.js: one statement that puts the
# text into the page's d-sites block, which is empty in the page (tools/sitesjs.py says how it is written and read). It is
# fetched while the page is read, at the same time as the app and the map library, and app.js reads the block as it always did.
# Its address carries the build's stamp, as app.js's does: the file's name never changes, so a page a moment older than the
# site still finds a file there. The single-file copies above keep their places in the block. Tests: tools/sitesfile_test.py
# (the build), tools/sitesfile_test.js (the page), tools/app_parts.js (the Android app taking newer places from the file).
import sitesjs
open(WEB+'data/sites.js','w',encoding='utf-8').write(sitesjs.wrap(json.dumps(data,separators=(',',':'),ensure_ascii=False)))
web_scripts=('<script src="leaflet.js?v=1.9.4"></script>\n'
 '<script type="application/json" id="d-sites"></script>\n<script src="data/sites.js?v='+V+'"></script>\n'
 '<script type="application/json" id="d-base">'+open(R+'build/base.json').read().replace('</','<\\/')+'</script>\n'
 '<script src="app.js?v='+V+'"></script>\n')
web=('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n<meta name="theme-color" content="#a33a24">\n'
 # The three scripts are named at the end of the page, after a hundred kilobytes of styles and markup. On a phone's connection
 # that much arrives over several round trips, and the browser would learn of the places' file only with the last of them. These
 # lines ask for all three from the first packet; each address is the very one its script tag uses, so nothing is fetched twice.
 '<link rel="preload" as="script" href="data/sites.js?v='+V+'"><link rel="preload" as="script" href="app.js?v='+V+'"><link rel="preload" as="script" href="leaflet.js?v=1.9.4">\n'
 '<style>:root{color-scheme:light}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'+head+'</head>\n<body>\n'+body+web_scripts+'</body>\n</html>\n')
open(WEB+'index.html','w').write(web)
open(WEB+'.nojekyll','w').write('')
# for the Android app: its start-up script, and a small file it reads to see whether the places have changed
open(WEB+'boot.js','w').write(open(R+'src/boot.js').read())
# stamp is the build's stamp, and form says which way this copy gives out its places (sitesjs.FORM): boot.js takes newer places
# only from a site whose form is the one it was built for, so the next change of form needs no new name here. v and w are what
# Android apps built before that compare, and both stay at '0' so that such an app sees nothing newer and keeps the places it
# has: one built before the places went out in two parts (v) would take the short records for whole ones, and one built before
# the places left the page (w, the first days of January 2027) would look for them in the page and find none.
open(WEB+'version.json','w').write(json.dumps({'v':'0','w':'0','form':sitesjs.FORM,'stamp':V,'places':len(S),'built':data['built']}))
open(WEB+'sw.js','w').write(open(R+'src/sw.js').read().replace('__V__',V))
tot=sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(WEB) for f in fs)
print('hosted copy: index',len(web)//1024,'KB, app',len(app)//1024,'KB, lines',os.path.getsize(WEB+'data/lines.json')//1024,'KB in',len(LSTATE),'state files,',len(topo),'old maps; total',tot//1024,'KB; version',V)
