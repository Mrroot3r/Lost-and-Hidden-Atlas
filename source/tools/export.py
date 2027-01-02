#!/usr/bin/env python3
"""The Atlas's places as files anybody can open: a spreadsheet (CSV), a map file (KML) and GeoJSON, and a note about them.

The owner, January 2, 2027: "I want the data to be there forever ... I want to put that in a link in any video that I have that
uses it, because I would love to share the info. Automatically publishing it is a great idea." Every build writes the files into
dist/, and the site workflow puts them on the release tagged "data" (tools/export_publish.py), where each has one address that
does not change:
    https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/data/lost-hidden-atlas-places.csv    (.kml, .geojson)

What goes in: every place on the map, with what the Atlas records about it and a link back to it. What stays out: places taken
off the map (build/off.json), the unchecked leads, pictures (each is its photographer's), the day a reader sent a place in, and
the drive times from four cities near Albany, which the first spreadsheet carried and which mean nothing for most of the map.
The spreadsheet says things in words; the GeoJSON says the same things as short keys, with a "legend" that gives the words.

Test: tools/export_test.py.
"""
import csv, datetime, html, json, os, re, sys
import xml.sax
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.environ.get('ATLAS','/home/claude/atlas').rstrip('/')+'/'
sys.path.insert(0,HERE)
import states
SITE='https://mrroot3r.github.io/Lost-and-Hidden-Atlas/'
FROM='https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/data/'
NAME='lost-hidden-atlas-places'
LICENCE='CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)'
CREDIT='Lost & Hidden Atlas, '+SITE
def load(p,d):
    try: return json.load(open(R+p,encoding='utf-8'))
    except FileNotFoundError: return d
S=load('build/sites.json',[])
TM=load('build/topo/meta.json',{})
ADDED={b['key']:b.get('added','') for b in load('build/batches.json',[])}
# the kinds of place with their names and colours, the ways in and the land's words: read from the one list of each in the app
APP=open(R+'src/app.js',encoding='utf-8').read()
_C=re.findall(r"(\w+):\['([^']+)','#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})'\]",re.search(r'const CAT=\{[^\n]*\};',APP).group(0))
CAT={k:n for k,n,r,g,b in _C}; COL={k:'ff'+b+g+r for k,n,r,g,b in _C}      # KML wants a colour as aabbggrr
ACC=dict(re.findall(r"(\w+):'([^']*)'",re.search(r'const ACC=\{[^\n]*?\};',APP).group(0)))
PADC=dict(re.findall(r"(\w+):\['([^']+)'",re.search(r'const PADC=\{[^\n]*?\};',APP).group(0)))
ST={'ruins':'Ruins','traces':'Traces','standing':'Standing','marker':'Marker only','gone':'Nothing visible','water':'Under water'}
PREC={'exact':'Exact','site':'On site','area':'Approximate'}
EFF={'drive':'Drive-up','walk':'Short walk','hike':'Hike','boat':'Boat or shore view'}
CONF={'verified':'Verified','lead':'Lead','mixed':'Partly verified','reference':'Reference'}
BK={'y':'yes','s':'some','n':'no'}
BC={'r':'red','b':'buff','d':'dark','g':'glazed','p':'painted','m':'mixed','x':'none','u':'maybe'}
BCW={'red':'Red','buff':'Buff','dark':'Dark','glazed':'Glazed','painted':'Painted','mixed':'Mixed','none':'No brick','maybe':'May be brick'}
LG={'p':'pegs','h':'holes','y':'yes','n':'no'}
REG={r[0]:(st['name'],r[1]) for st in states.STATES for r in st['regions']}

def fires(s):
    """a place's fires in words, as the place page says them (fireWords in app.js), without the flame"""
    f=[list(x) for x in (s.get('fi') or [])]+[[0,c] for c in (s.get('fu') or '')]
    both=lambda a: ', '.join(a[:-1])+' and '+a[-1] if len(a)>1 else a[0]
    out=[]
    for k,a,b in (('r','Burned',', rebuilt'),('u','Burned',''),('db','Fire',''),('p','Earlier building burned','')):
        e=[x for x in f if x and x[1] in k]
        if not e: continue
        y=[('about ' if len(x)>2 and x[2] else '')+str(x[0]) for x in e if x[0]]
        out.append(a+(' '+both(y) if y else '')+b)
    return '; '.join(t if not i else t[0].lower()+t[1:] for i,t in enumerate(out))

def props(s):
    """everything the Atlas gives away about one place, as short keys; what a place has nothing of is left out"""
    p={'id':s['id'],'name':s['name']}
    def put(k,v):
        if v not in (None,'',[],{},False): p[k]=v
    put('second_name',s.get('name2')); put('town',s.get('town'))
    st,rg=REG.get(s.get('reg'),('','')); put('state',st); put('region',rg)
    p['kind']=s['cat']; p['left']=s['st']; put('years',s.get('years')); put('stars',s.get('sr'))
    p['pin']=s['prec']; put('pin_note',s.get('pn'))
    p['access']=s['acc']; put('access_note',s.get('accn'))
    put('hours',s.get('hrs')); put('hours_read',s.get('hrd')); put('hours_source',s.get('hru'))
    p['effort']=s['eff']
    if s.get('th'):
        p['parking']={'lat':s['th'][0],'lon':s['th'][1]}
        if s.get('thn'): p['parking']['name']=s['thn']
    if s.get('tr'): put('trail',{k:v for k,v in zip(('name','length','way','climb'),s['tr']) if v})
    put('red_brick',BK.get(s.get('bk'))); put('brick_colour',BC.get(s.get('bc')))
    if s.get('fb'): p['fire_brick']=True
    put('architects',s.get('ar')); put('builders',s.get('bb')); put('words_on_building',s.get('sx'))
    if s.get('lg'):
        p['legos']={'seen':LG.get(s['lg'],s['lg'])}
        if s.get('ln'): p['legos']['pegs']=s['ln']
        if s.get('tg'): p['legos']['triglyphs']=True
    b=s.get('bd') or {}
    c={k:b[x] for k,x in (('ground_broken','g'),('cornerstone','c'),('begun','b'),('finished','f'),('finished_as','k'),('in_words','t'),('how_known','w'),('note','n')) if b.get(x)}
    if b.get('i'): c['seems_impossible']=True
    put('construction',c); put('fires',fires(s))
    put('in_a_sentence',s.get('hook')); put('story',s.get('story')); put('look_for',s.get('look')); put('field_report',s.get('fr'))
    p['verified']=s['conf']
    if s.get('now'): p['changing_now']=True
    if s.get('pl'): put('land',{k:v for k,v in (('name',s['pl'][0]),('type',s['pl'][1] if len(s['pl'])>1 else ''),('access',PADC.get(s['pl'][2] if len(s['pl'])>2 else 'UK',''))) if v})
    t=TM.get(s['id']) or {}
    put('old_map',{k:t[x] for k,x in (('year','y'),('sheet','q'),('scale','sc')) if t.get(x)})
    put('added',ADDED.get(s.get('new')))
    p['link']=SITE+'#'+s['id']
    put('sources',[{'title':l[0],'url':l[1]} for l in (s.get('links') or []) if l and len(l)>1 and l[1]])
    return p

def trail(p):
    t=p.get('trail') or {}
    return ', '.join(x for x in (t.get('name',''),' '.join(x for x in (t.get('length',''),t.get('way','')) if x),(t['climb']+' climb') if t.get('climb') else '') if x)
def legos(p):
    l=p.get('legos')
    return '' if not l else {'pegs':'Pegs','holes':'Holes','yes':'Yes','no':'None'}.get(l['seen'],l['seen'])+(' '+l['pegs'] if l.get('pegs') else '')+(', triglyphs' if l.get('triglyphs') else '')
G=lambda k,d='': (lambda s,p: p.get(k,d))
C=lambda k: (lambda s,p: (p.get('construction') or {}).get(k,''))
COLS=[('Id',G('id')),('Name',G('name')),('Second name',G('second_name')),('Town',G('town')),('State or province',G('state')),('Region',G('region')),
      ('Kind',lambda s,p: CAT.get(s['cat'],s['cat'])),('What is left',lambda s,p: ST.get(s['st'],s['st'])),('Years',G('years')),('Stars',G('stars')),
      ('Latitude',lambda s,p: s['lat']),('Longitude',lambda s,p: s['lon']),('Pin accuracy',lambda s,p: PREC.get(s['prec'],s['prec'])),('Pin evidence',G('pin_note')),
      ('Access',lambda s,p: ACC.get(s['acc'],s['acc'])),('Access notes',G('access_note')),('Hours',G('hours')),('Hours read',G('hours_read')),('Hours source',G('hours_source')),
      ('Effort',lambda s,p: EFF.get(s['eff'],s['eff'])),('Parking',lambda s,p: (p.get('parking') or {}).get('name','')),
      ('Parking latitude',lambda s,p: (p.get('parking') or {}).get('lat','')),('Parking longitude',lambda s,p: (p.get('parking') or {}).get('lon','')),('Trail',lambda s,p: trail(p)),
      ('Red brick',lambda s,p: p.get('red_brick','').capitalize()),('Brick colour',lambda s,p: BCW.get(p.get('brick_colour'),'')),('Fire brick',lambda s,p: 'Yes' if p.get('fire_brick') else ''),
      ('Architect',lambda s,p: '; '.join(p.get('architects',[]))),('Builder',lambda s,p: '; '.join(p.get('builders',[]))),('Words on the building',G('words_on_building')),
      ('Legos (mutules)',lambda s,p: legos(p)),('Ground broken',C('ground_broken')),('Cornerstone laid',C('cornerstone')),('Work began',C('begun')),('Finished',C('finished')),
      ('Finished as',C('finished_as')),('Build time',C('in_words')),('Seems impossible',lambda s,p: 'Seems impossible' if (p.get('construction') or {}).get('seems_impossible') else ''),
      ('Build dates: how known',C('how_known')),('Fires',G('fires')),
      ('In a sentence',G('in_a_sentence')),('What was here',G('story')),('Look for',G('look_for')),
      ('Verified',lambda s,p: CONF.get(s['conf'],s['conf'])),('Changing now',lambda s,p: 'Yes' if p.get('changing_now') else ''),
      ('Land',lambda s,p: (p.get('land') or {}).get('name','')),('Land access',lambda s,p: (p.get('land') or {}).get('access','')),
      ('Old USGS map year',lambda s,p: (p.get('old_map') or {}).get('year','')),('Old USGS map sheet',lambda s,p: (p.get('old_map') or {}).get('sheet','')),('Added',G('added')),
      ('Atlas link',G('link')),('Google Maps',lambda s,p: 'https://www.google.com/maps/search/?api=1&query=%s,%s'%(s['lat'],s['lon'])),
      ('Sources',lambda s,p: ' | '.join(x['title']+': '+x['url'] for x in p.get('sources',[])))]

TODAY=datetime.date.today(); DAY=TODAY.isoformat(); DAYW=TODAY.strftime('%B ')+str(TODAY.day)+TODAY.strftime(', %Y')
P=[(s,props(s)) for s in S]
os.makedirs(R+'dist',exist_ok=True)
OUT=R+'dist/'+NAME

# ---- the spreadsheet (with the mark that makes Excel read it as UTF-8)
with open(OUT+'.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow([h for h,_ in COLS])
    for s,p in P: w.writerow([fn(s,p) for _,fn in COLS])

# ---- GeoJSON: the same facts for a program
gj={'type':'FeatureCollection','name':'Lost & Hidden Atlas: places','credit':CREDIT,'licence':LICENCE,'built':DAY,'count':len(P),
    'legend':{'kind':CAT,'left':ST,'pin':PREC,'access':ACC,'effort':EFF,'verified':CONF},
    'features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[s['lon'],s['lat']]},'properties':p} for s,p in P]}
with open(OUT+'.geojson','w',encoding='utf-8') as f: json.dump(gj,f,ensure_ascii=False,separators=(',',':'))

# ---- the map file: a folder for each kind, a pin for each place
e=html.escape
cdata=lambda t: '<![CDATA['+t.replace(']]>',']]]]><![CDATA[>')+']]>'
k=['<?xml version="1.0" encoding="UTF-8"?>','<kml xmlns="http://www.opengis.net/kml/2.2"><Document>','<name>Lost &amp; Hidden Atlas</name>',
   '<description>'+e('Every place on the Lost & Hidden Atlas: %d places. Built %s. Free to use with credit, %s: %s'%(len(P),DAYW,LICENCE,CREDIT))+'</description>']
for c,col in COL.items():
    k.append(f'<Style id="c-{c}"><IconStyle><color>{col}</color><scale>1.0</scale><Icon><href>http://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle><LabelStyle><scale>0.8</scale></LabelStyle></Style>')
for c,label in CAT.items():
    here=[(s,p) for s,p in P if s['cat']==c]
    if not here: continue
    k.append(f'<Folder><name>{e(label)}</name>')
    for s,p in here:
        d=[f"<b>{e(', '.join(x for x in (p.get('town',''),p.get('state','')) if x))}</b>"+(f" · {e(p['years'])}" if p.get('years') else ''),
           ' · '.join(x for x in ('★'*int(p.get('stars') or 0),ST.get(s['st'],s['st']),'Pin: '+PREC.get(s['prec'],s['prec']).lower(),ACC.get(s['acc'],s['acc']),EFF.get(s['eff'],s['eff'])) if x),
           e(p.get('story',''))]
        for t,v in (('Look for',p.get('look_for')),('Hours',p.get('hours')),('Access',p.get('access_note')),('Pin',p.get('pin_note')),('Architect','; '.join(p.get('architects',[]))),('Fires',p.get('fires'))):
            if v: d.append(f'<b>{t}:</b> '+e(v))
        if p.get('parking'): d.append(f"<b>Park at:</b> {e(p['parking'].get('name',''))} ({p['parking']['lat']}, {p['parking']['lon']})")
        for x in p.get('sources',[])[:4]: d.append(f'<a href="{e(x["url"])}">{e(x["title"])}</a>')
        d.append(f'<a href="{e(p["link"])}">Open in the Lost &amp; Hidden Atlas</a>')
        k.append(f"<Placemark><name>{e(s['name'])}</name><styleUrl>#c-{c}</styleUrl><description>{cdata('<br><br>'.join(x for x in d if x))}</description><Point><coordinates>{s['lon']},{s['lat']},0</coordinates></Point></Placemark>")
    k.append('</Folder>')
k.append('</Document></kml>')
open(OUT+'.kml','w',encoding='utf-8').write('\n'.join(k))
xml.sax.parse(OUT+'.kml',xml.sax.ContentHandler())      # well formed, or the build stops here

# ---- what the release page says about the files (tools/export_publish.py puts it there)
mb=lambda x: '%d MB'%max(1,round(os.path.getsize(OUT+'.'+x)/1e6))
open(R+'dist/lost-hidden-atlas-data.md','w',encoding='utf-8').write(f"""Every place on the [Lost & Hidden Atlas]({SITE}): **{len(P):,} places**, as of {DAYW}. The files are replaced about once a day, and these addresses stay the same.

| File | What it is | Size |
|---|---|---|
| [{NAME}.csv]({FROM}{NAME}.csv) | A spreadsheet: one row for each place. Opens in Excel, Google Sheets, LibreOffice. | {mb('csv')} |
| [{NAME}.kml]({FROM}{NAME}.kml) | A map file: a pin for each place, in a folder for each kind. Opens in Google Earth and most map apps. | {mb('kml')} |
| [{NAME}.geojson]({FROM}{NAME}.geojson) | The same facts for a program or a GIS (QGIS, ArcGIS), as short keys with a legend. | {mb('geojson')} |

**Free to use, share and build on, with credit** ({LICENCE}). Credit it as *Lost & Hidden Atlas* with a link to {SITE}, and say if you changed anything. Each place keeps its `Id` for good, so records matched to it stay matched.

**What is in them:** the place's name, town, state and region; its kind, what is left and its years; the pin and how exact it is; how you get to see it (access, hours, parking, trail); what is recorded about the building (red brick and the brick's colour, architect and builder, the words cut on it, when it was begun and finished, fires); the write-up and what to look for; the old USGS map it is on; a link to the place in the Atlas; and the sources, each with its address.

**What is not:** photographs (each belongs to its photographer), the unchecked leads, and places outside the Atlas's rule.

**Some words.** *Stars* (1 to 5) are how exciting a place is to find; many are a first estimate worked out from what is on file, not yet a person's rating. *Verified* says how far the write-up was checked against sources. *Seems impossible* marks a building finished in a year or less through two or more months that average under 40 °F at the nearest weather station; the dates are in the file, for you to judge. *Legos* are the peg blocks under the eaves of a Doric building (mutules). *Land* is the public land unit the pin falls on, as mapped; always read the access notes before you go.

A pin is a research result, not permission: many of these places are private, and the access line on each says how it may be seen.
""")
print('%d places: csv %s, kml %s, geojson %s'%(len(P),mb('csv'),mb('kml'),mb('geojson')))
