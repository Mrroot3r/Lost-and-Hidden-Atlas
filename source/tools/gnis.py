#!/usr/bin/env python3
"""A named natural feature in the federal names file (GNIS, the U.S. Board on Geographic Names): where it is.
   python3 tools/gnis.py --state IL "Devils Bake Oven" "Tower Rock"      names that BEGIN with these words, in Illinois
   python3 tools/gnis.py "Lovelock Cave, Nevada" "Cave-in-Rock, IL"      or each name with its own state after a comma
   python3 tools/gnis.py "Chimney Rock"                                  no state: every state (the rows say which)
   python3 tools/gnis.py layers                                          the layers the service has
A state is its two letters or its name. The file covers the United States only. Since 2021 it holds NO buildings,
churches, schools or cemeteries: it is for rocks, caves, summits, falls, streams, lakes, crossings and places (towns
and vanished ones). For a building use tools/osmnear.py, tools/nom.py or tools/geo.py.
Until December 23, 2026 this tool asked for New York whatever it was told. Test: tools/gnis_test.py."""
import json,urllib.request,urllib.parse,sys,os,re
UA={'User-Agent':'lost-hidden-atlas-research/1.0'}
B='https://carto.nationalmap.gov/arcgis/rest/services/geonames/MapServer'
HERE=os.path.dirname(os.path.abspath(__file__))
US=None
CANADA={'ab','bc','mb','nb','nl','ns','nt','nu','on','pe','qc','sk','yt'}      # the names file is of the United States only
def states():
    """{two letters or full name, lower case: two letters, upper case} for the United States, D.C. and Puerto Rico"""
    global US
    if US is None:
        sys.path.insert(0,HERE)
        from states import STATES
        US={}
        for s in STATES:
            if s['k'] in CANADA or len(s['k'])!=2: continue
            US[s['k'].lower()]=s['k'].upper(); US[s['name'].lower()]=s['k'].upper()
    return US
def state(word):
    """the two letters for a state given as letters or a name, or None"""
    return states().get(str(word or '').strip().lower())
def where(name,st):
    w="upper(gaz_name) LIKE '%s%%'"%name.upper().replace("'","''")
    return w+(" AND state_alpha='%s'"%st if st else '')
def args(a):
    """(the state for the whole command or None, the names)"""
    a=list(a); st=None; i=0; names=[]
    while i<len(a):
        x=a[i]; v=None
        if x in ('--state','-s'):
            if i+1>=len(a): sys.exit('--state takes a state: its two letters or its name (--state IL)')
            v=a[i+1]; i+=2
        elif x.startswith('--state='): v=x.split('=',1)[1]; i+=1
        else: names.append(x); i+=1; continue
        st=state(v)
        if not st: sys.exit('"%s" is not a state the federal names file covers (the United States only): give its two letters or its name, such as --state IL'%v)
    return st,names
def split(arg,default):
    """(name, state) for one name: "Cave-in-Rock, IL" carries its own state; anything else takes the command's"""
    if ',' in arg:
        head,_,tail=arg.rpartition(','); st=state(tail)
        if st and head.strip(): return head.strip(),st
    return arg.strip(),default
def get(url): return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=30))
def layers(fetch=get):
    j=fetch(B+'?f=json')
    return [(l['id'],l['name']) for l in j['layers'] if not l.get('subLayerIds') and l['name']!='Antarctica']
def q(name,st,lyrs,fetch=get):
    """(rows, the layers that did not answer)"""
    out=[]; failed=[]
    for lid,ln in lyrs:
        u=f"{B}/{lid}/query?"+urllib.parse.urlencode({'where':where(name,st),'outFields':'gaz_name,gaz_featureclass,county_name,state_alpha','returnGeometry':'true','outSR':4326,'f':'json'})
        try:
            j=fetch(u)
            if not isinstance(j.get('features'),list): raise ValueError(str((j.get('error') or {}).get('message') or 'not an answer')[:60])
        except Exception as e: failed.append(ln); continue
        for f in j['features']:
            a=f['attributes']; g=f.get('geometry') or {}; p=(g.get('points') or [[g.get('x',0),g.get('y',0)]])[0]
            out.append((a.get('gaz_name'),a.get('gaz_featureclass'),a.get('county_name'),a.get('state_alpha'),round(p[1],5),round(p[0],5),ln))
    return out,failed
def main(a,fetch=get,layers=None):
    if not a or a[0] in ('-h','--help','help'): print(__doc__); return
    if a[0]=='layers' and layers is None:
        for l in globals()['layers'](fetch): print(l)
        return
    st,names=args(a)
    if not names: sys.exit(__doc__)
    L=layers if layers is not None else globals()['layers'](fetch)
    for n in names:
        nm,s=split(n,st); r,failed=q(nm,s,L,fetch)
        print('%s%s ->'%(nm,' (%s)'%s if s else ' (every state)'))
        for x in r[:12]: print('    %s | %s | %s County, %s | %s,%s | %s'%x)
        if len(r)>12: print('    ... and %d more: give more of the name, or a state'%(len(r)-12))
        if not r: print('    nothing by that name%s. The names file has no buildings; a rock or a cave may be filed under another spelling (try the first word alone).'%(' in '+s if s else ''))
        if failed: print('    !! %d of %d layers did not answer (%s): ask again before reading this as "not there".'%(len(failed),len(L),', '.join(failed)))
if __name__=='__main__': main(sys.argv[1:])
