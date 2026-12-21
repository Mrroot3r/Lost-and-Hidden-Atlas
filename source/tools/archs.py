#!/usr/bin/env python3
"""Record who designed or built places already on the map. Run from the workspace after tools/build_sites.py.
tools/archrule.py holds the rules and the list of spellings.
   python3 tools/archs.py set <id> "<architect>; <architect>" "<how it is known>" [--builder "<who built it>"]
                                      record it (give "" for the architect when only the builder is known). A place that
                                      already has a row keeps it in the same file; a new one goes in this workspace's own
                                      tools/archs_<four letters>.py, which goes out with tools/publish.sh
   python3 tools/archs.py rows <file.json>   many at once: {"<id>": ["<architects>", "<builder>", "<how it is known>"]}; a place that
                                      names somebody already is left alone
   python3 tools/archs.py next [N]     the architects job (PROMPTS.md, job 11): N places (20) that name nobody, in a different order
                                      each time, those whose write-up speaks of an architect or a builder first, with their sources
   python3 tools/archs.py none <id> "<what you read, and that it names nobody>"
                                      record that you looked and no source names anybody, so the place is not handed out again
   python3 tools/archs.py later <id> "<which page would not open, and what it answered>"
                                      a page failed (403, a reset, a timeout) and no other source named anybody: the place is NOT
                                      closed. It is handed out again another day; after two such tries it rests. Never use none for this.
   python3 tools/archs.py list [name]  everything recorded in the archs files, or the rows that name somebody
   python3 tools/archs.py count        how many places each name is on, most first (from build/sites.json)
   python3 tools/archs.py wikidata     fill in from Wikidata, in one question: every National Register listing's
                                      architect, matched to the Atlas's places by a Register link on the place or by
                                      the same name within 400 m. Writes rows only for places that name nobody yet.
                                      It asks a public copy of Wikidata ONCE and keeps the answer (cache/wd/nrhp_arch.json):
                                      never loop over it. Wikidata is in the public domain (CC0)."""
import sys,os,re,json,glob,ast,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import archrule as A, lookrule as L
HEAD='# Who designed or built a place, found out after it was written (tools/archs.py writes this file; tools/archrule.py holds\n# the rules). id: (architects separated by "; ", builder or \'\', how it is known)\n'
def read(f):
    s=open(f,encoding='utf-8').read(); return ast.literal_eval(s[s.index('ARCH=')+5:])
def files(): return sorted(glob.glob('tools/archs_*.py'))
def table(): return [(f,read(f)) for f in files()]
def allrows(): return A.merge(table())[0]      # a name wins over a look, whatever the file (tools/lookrule.py)
def myfile():
    kf='tools/.archs_key'
    import steady      # a helper named in ATLAS_HELPER keeps key files of its own (tools/steady.py)
    return 'tools/archs_%s.py'%steady.key(kf)
def write(f,d): open(f,'w',encoding='utf-8').write(HEAD+'ARCH={\n'+''.join(' %r:%r,\n'%(k,tuple(d[k])) for k in sorted(d))+'}\n')
def put(rows):
    """write rows {id: row}: a place that has a row keeps it in its file; the rest go in this workspace's own"""
    # A place whose row names somebody keeps that row's file (a correction). Anything else goes in this workspace's own file:
    # a second look at a place is a second row, so the failed tries can be counted and nobody's file is rewritten for it.
    held={}
    for f in files():
        for k,v in read(f).items():
            if A.cls(v)==2: held[k]=f
    by={}
    for k,v in rows.items(): by.setdefault(held.get(k) or myfile(),{})[k]=v
    for f,new in by.items():
        d=read(f) if os.path.exists(f) else {}; d.update(new); write(f,d)
    return by
def sites(): return json.load(open('build/sites.json',encoding='utf-8'))
a=sys.argv[1:]
import facts as _F
a,_FACTS=_F.take(a)      # --fact <key> "<value>": a fact the same source gives (its style, what it was built as) rides along
if a[:1]==['set']:
    b=''
    if '--builder' in a: i=a.index('--builder'); b=a[i+1] if i+1<len(a) else ''; a=a[:i]+a[i+2:]
    if len(a)!=4: sys.exit('python3 tools/archs.py set <id> "<architect>; <architect>" "<how it is known>" [--builder "<who built it>"]')
    pid=a[1]; row=('; '.join(A.names(a[2])),'; '.join(A.names(b)),a[3].strip())
    if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id (run tools/build_sites.py first if it is new)'%pid)
    p=A.row_problem((a[2],b,a[3]))
    if p: sys.exit('Not recorded: '+p)
    by=put({pid:row}); _F.put_facts(pid,_FACTS,a[3]); print('Recorded in %s: %s  %s%s. It goes out with your pull request (tools/publish.sh).'%(list(by)[0],pid,row[0] or '(no architect)',', built by '+row[1] if row[1] else '')); sys.exit(0)
if a[:1]==['rows']:      # many at once, from a file: {"<id>": ["<architects>", "<builder>", "<how it is known>"]}. A place that names somebody already is left alone.
    if len(a)!=2: sys.exit('python3 tools/archs.py rows <file.json>')
    S={s['id']:s for s in sites()}; have=allrows(); rows={}; bad=[]
    for pid,v in json.load(open(a[1],encoding='utf-8')).items():
        if pid not in S: bad.append('%s: not a place id'%pid); continue
        if S[pid].get('ar') or S[pid].get('bb') or pid in have: continue
        p=A.row_problem(tuple(v))
        if p: bad.append('%s: %s'%(pid,p)); continue
        rows[pid]=('; '.join(A.names(v[0])),'; '.join(A.names(v[1])),str(v[2]).strip())
    by=put(rows) if rows else {}
    for b in bad[:40]: print('  refused  '+b)
    print('%d row(s) recorded in %s; %d refused.'%(len(rows),', '.join(by) or 'no file',len(bad))); sys.exit(0)
if a[:1]==['none']:
    if len(a)!=3: sys.exit('python3 tools/archs.py none <id> "<what you read, and that it names nobody>"')
    pid=a[1]; row=('','',A.LOOKED+re.sub(r'^(?:\s*looked\s*:\s*)+','',a[2].strip(),flags=re.I))      # a session that types "Looked:" itself does not get it twice
    if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id'%pid)
    p=A.row_problem(row)
    if p: sys.exit('Not recorded: '+p)
    if L.failed(a[2]): sys.exit('Not recorded: this says a page would not open. A place is closed only when its sources were READ and name nobody; a page that failed is no reason to skip the place for good. Try its next source or a web search for another. If nothing can be read today:\n   python3 tools/archs.py later %s "<which page would not open, and what it answered>"'%pid)
    was=allrows().get(pid)
    if was and not A.looked(was): sys.exit('%s already names somebody on record; left as it is.'%pid)
    by=put({pid:row}); _F.put_facts(pid,_FACTS,a[2]); print('Recorded in %s: %s  looked, nobody named. It will not be handed out again.'%(list(by)[0],pid)); sys.exit(0)
if a[:1]==['later']:
    if len(a)!=3: sys.exit('python3 tools/archs.py later <id> "<which page would not open, and what it answered>"')
    pid=a[1]; row=('','',A.LATER+re.sub(r'^(?:\s*(?:later|looked)\s*:\s*)+','',a[2].strip(),flags=re.I))
    if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id'%pid)
    p=A.row_problem(row)
    if p: sys.exit('Not recorded: '+p)
    rows,tries=A.merge(table()); was=rows.get(pid)
    if was and A.cls(was)==2: sys.exit('%s already names somebody on record; left as it is.'%pid)
    if was and A.cls(was)==1: sys.exit('%s was read before and named nobody; left as it is.'%pid)
    by=put({pid:row}); n=A.merge(table())[1].get(pid,1)
    print('Recorded in %s: %s  a page would not open. %s'%(list(by)[0],pid,'It will be handed out again another day.' if n<L.TRIES else 'That is the second time, so it will not be handed out again.')); sys.exit(0)
if a[:1]==['next']:
    n=int(a[1]) if len(a)>1 and a[1].isdigit() else 20
    d=allrows(); only='--tried' in a      # --tried: only the places behind a page that would not open, the ones left to rest after two tries too
    W=A.tried(sites(),table()) if only else A.waiting(sites(),table()); random.shuffle(W); _tr=A.merge(table())[1] if only else {}
    W.sort(key=lambda s:(_tr.get(s['id'],0) if only else (s['id'] in d),A.rank(s)))      # the sort keeps the shuffle inside each rank; a place tried before comes after the fresh ones
    if only: print('%d place(s) wait behind a page that would not open. Here are %d:'%(len(W),min(n,len(W))))
    else: print('%d place(s) name no architect or builder; the write-up of %d of them speaks of one. Here are %d:'%(len(W),sum(1 for s in W if A.rank(s)==0),min(n,len(W))))
    for s in W[:n]:
        print('\n%s\n    %s, %s (%s; %s)'%(s['id'],s.get('name',''),s.get('town',''),s.get('years','') or 'no years',s.get('cat','')))
        if A.speaks(s): print('    the write-up: "%s"'%A.speaks(s)[:260])
        if s['id'] in d: print('    tried before, and a page would not open: "%s". Try another road to it, or another source.'%re.sub(r'^(?:Later|Looked): ','',d[s['id']][2])[:240])
        for l in (s.get('links') or [])[:6]:
            if isinstance(l,(list,tuple)) and len(l)>1: print('    - %s: %s'%(str(l[0])[:60],l[1]))
    if not W: print('Nothing waits.')
    else: print('\nWhile a source is open, what it says of the STYLE (as it names it) and of what the place was built as and is now can ride along with set or none:  --fact style "Greek Revival" --fact built_as "bank" --fact now "museum"  (python3 tools/facts.py keys). Only what the source says: never from the look.')
    sys.exit(0)
if a[:1]==['list']:
    d=allrows(); q=A.key(a[1]) if len(a)>1 else ''; n=0
    for k in sorted(d):
        if q and q not in A.key(d[k][0]+' '+d[k][1]): continue
        n+=1; print('%-50s %-40s %s'%(k[:50],(d[k][0]+(' / built by '+d[k][1] if d[k][1] else ''))[:40],d[k][2][:70]))
    print('%d place(s).'%n); sys.exit(0)
if a[:1]==['count']:
    import collections; c=collections.Counter(n for s in sites() for n in (s.get('ar') or [])+(s.get('bb') or []))
    for n,k in c.most_common(int(a[1]) if len(a)>1 else 40): print('%4d  %s'%(k,n))
    print('%d names on %d places; %d names are on two or more.'%(len(c),sum(1 for s in sites() if s.get('ar') or s.get('bb')),sum(1 for v in c.values() if v>1))); sys.exit(0)
if a[:1]==['wikidata']:
    import collections,urllib.request,urllib.parse,dupes
    f='cache/wd/nrhp_arch.json'
    if not os.path.exists(f):
        os.makedirs('cache/wd',exist_ok=True)
        q='PREFIX wdt: <http://www.wikidata.org/prop/direct/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> SELECT ?ref ?a ?al ?s ?sl WHERE { ?i wdt:P649 ?ref . OPTIONAL { ?i wdt:P84 ?a . ?a rdfs:label ?al . FILTER(LANG(?al)="en") } OPTIONAL { ?i wdt:P149 ?s . ?s rdfs:label ?sl . FILTER(LANG(?sl)="en") } FILTER(BOUND(?a)||BOUND(?s)) }'
        r=json.loads(urllib.request.urlopen(urllib.request.Request('https://qlever.dev/api/wikidata?'+urllib.parse.urlencode({'query':q,'format':'json'}),headers={'User-Agent':'lost-hidden-atlas-research/1.0 (personal research tool)','Accept':'application/sparql-results+json'}),timeout=280).read())['results']['bindings']
        json.dump([(b['ref']['value'],b.get('a',{}).get('value','').rsplit('/',1)[-1],b.get('al',{}).get('value',''),b.get('sl',{}).get('value','')) for b in r],open(f,'w'))
    AR=collections.defaultdict(list)
    for ref,qid,al,sl in json.load(open(f)):
        if al and not re.fullmatch(r'Q\d+',al) and al not in AR[ref]: AR[ref].append(al)
    reg={}
    for g in glob.glob('cache/nrhp/*.json'):
        for r in json.load(open(g)):
            if r.get('lat') is not None: reg.setdefault(r['ref'],r)
    if len(reg)<1000: sys.exit('The Register lists are not here (cache/nrhp/<state>.json; tools/nrhp_state.py downloads one). Nothing was written.')
    G=collections.defaultdict(list)
    for r in reg.values(): G[(int(r['lat']/0.01),int(r['lon']/0.01))].append(r)
    def regname(n):      # the Register writes a person's name surname first: "Long, R. A., House"
        m=re.match(r'^([^,]+), ([^,]+?)(, (?:Jr\.|Sr\.|II|III))?, (House|Farm|Building|Homestead|Farmstead|Block|Store|Mill|Barn|Cottage|Estate|School|Mansion|Residence|Hotel|Library)(.*)$',n)
        return ('%s %s %s%s'%(m.group(2),m.group(1),m.group(4),m.group(5))) if m else n
    have=allrows(); rows={}; nlink=0
    for s in sites():
        if s.get('ar') or s['id'] in have or s['id'].startswith('lm-'): continue
        refs={x for x in re.findall(r'(?:NRHP/|NRIS/)(\d{8,9})\b',json.dumps(s.get('links') or []).replace('_text','').replace('_photos','')) if x in reg}; hit=None
        if len(refs)==1: hit=reg[list(refs)[0]]; nlink+=1 if hit['ref'] in AR else 0
        else:
            ca,cb=int(s['lat']/0.01),int(s['lon']/0.01); best=None
            for da in(-1,0,1):
                for db in(-1,0,1):
                    for r in G.get((ca+da,cb+db),()):
                        dm=dupes._m(s['lat'],s['lon'],r['lat'],r['lon'])
                        if dm<=400 and dupes.same_name(dict(name=s['name'],town=s.get('town','')),dict(name=regname(r['n']),town=r.get('town') or '')) and (not best or dm<best[0]): best=(dm,r)
            hit=best and best[1]
        if not hit or hit['ref'] not in AR: continue
        nm=[n for n in A.names(AR[hit['ref']]) if not A._name_problem(n)]
        if nm: rows[s['id']]=('; '.join(nm),'',"Wikidata's entry for National Register listing %s (%s)"%(hit['ref'],hit['n']))
    by=put(rows) if rows else {}
    print('%d place(s) given an architect from Wikidata (%d matched by a Register link on the place, the rest by name within 400 m), in %s.'%(len(rows),nlink,', '.join(by) or 'no file')); sys.exit(0)
sys.exit(__doc__)
