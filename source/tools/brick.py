#!/usr/bin/env python3
"""Red brick: which places have it. The channel looks for red brick buildings and ruins, so every place says
yes (mostly brick), some (part brick: a chimney, an arch, brick over stone), no, or is not checked yet.

   python3 tools/brick.py                       how many places are settled, and how many wait, state by state
   python3 tools/brick.py list [state|region]   the standing places, ruins and traces nobody has looked at, with their links
                                                (--n 40 for how many; in a different order each time, those with an encyclopedia article first)
   python3 tools/brick.py look <id> [--pic N] [picture address]
                                                fetch a picture of the place into research/brick/<id>.jpg and say where it
                                                came from: a picture of its Wikipedia article (it lists them all with their captions
                                                and widths; --pic 2 takes the second), or the address you give. Where the article is
                                                a list (of Carnegie libraries, of a county's Register listings) it takes the picture
                                                whose row says the place's town, and says so when there is none.
                                                Open that file and LOOK at it.
   python3 tools/brick.py unsure <id> "<what the picture showed, and why that does not settle it>"
                                                a look that settled nothing: a black-and-white photograph, the lake and not the
                                                mill, a whole village. (Covered walls or a pale facing are an answer now: no,
                                                with --colour maybe.) The place is parked: not handed out
                                                again, and nothing goes on the map. NOT for a picture that could not be fetched.
   python3 tools/brick.py list --parked         the parked places and why (a later  set  with a better picture replaces the look)
   python3 tools/brick.py set <id> yes|some|no "<what you saw, and the picture's address or the source's words>" --colour <colour>
                                                with the colour of the brick itself: red, buff (yellow, cream, tan), dark, glazed,
                                                painted, mixed (red with another), none (no brick at all), or maybe (it may be
                                                brick and the picture cannot tell: covered walls, a pale facing). For "yes" the
                                                colour is red and may be left off. Add  --fire "<the source's words>"  ONLY when a source
                                                says fire brick (refractory brick) is there: a kiln, a furnace, coke ovens.
   python3 tools/brick.py list --colour [state|region]
                                                places whose red-brick answer (some or no) was recorded before colours were: look again
                                                record it in tools/bricks_<four letters>.py (this workspace's own file, so
                                                sessions working side by side do not collide)

The rule: a value is a fact like any other, so it comes from something you opened in this session: a picture that
plainly shows this building or ruin, or a source that says what it is built of. A picture of the town, of a sign, or of
a building you cannot tell is this one settles nothing: leave the place unset. Red or red-brown brick counts; yellow or
buff brick, painted brick (even painted red: the owner, November 26, 2026) and brick-coloured stone do not ('no', and say so).
The colour is recorded beside that answer, and fire brick only from a source: a picture cannot tell it from buff face brick
(tools/brickrule.py holds the rules; test tools/brick_test.py). A place that is gone, a marker or under
water is not asked.

Pictures come from Wikimedia as a small copy NARROWER than the picture itself (960, 500, 330 or 250 pixels wide): asked for
a copy as wide as the picture or wider, Commons hands out the file itself and refuses a tool that fetches files. That was
every "HTTP 429" the brick runs met up to December 2026; it was never about asking too fast. A refused picture is asked
for once more after the wait Commons names, never a third time, and it is not a look."""
import sys,os,re,json,glob,random,importlib,hashlib,shutil,time,urllib.request,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); os.chdir(W); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
UA={'User-Agent':'lost-hidden-atlas-research/1.0 (https://github.com/Mrroot3r/Lost-and-Hidden-Atlas)'}
if not os.path.exists('build/sites.json'): os.system(sys.executable+' tools/build_sites.py > /dev/null')
S=json.load(open('build/sites.json',encoding='utf-8')); BY={s['id']:s for s in S}
from states import STATES
import brickrule as R, lookrule as L
ROWS=R.merge(R.read('tools')); PARK={k for k,v in ROWS.items() if R.looked(v)}      # places somebody looked at and no picture could settle
REGST={c:st['k'] for st in STATES for c,l in st['regions']}; STNAME={st['k']:st['name'] for st in STATES}
ASK=('standing','ruins','traces')
def wiki(s):
    for l in s.get('links') or []:
        u=l[1] if isinstance(l,(list,tuple)) else str(l)
        m=re.search(r'en\.wikipedia\.org/wiki/([^#?]+)',u)
        if m: return m.group(1)
def raw(t,hop=0):
    """An article's wikitext, kept under research/wikiraw/ as tools/wiki_raw.py keeps it; follows a redirect."""
    import time,requests
    p='research/wikiraw/'+re.sub(r'[^\w]+','_',t)+'.txt'
    if os.path.exists(p): w=open(p,encoding='utf-8').read()
    else:
        for k in range(4):
            r=requests.get('https://en.wikipedia.org/w/index.php',params={'title':t,'action':'raw'},headers=UA,timeout=40)
            if r.status_code in(200,404): break
            time.sleep(8*(k+1))
        if r.status_code==404: return None,t
        if r.status_code!=200: return 'HTTP %d'%r.status_code,t
        os.makedirs('research/wikiraw',exist_ok=True); w=r.text; open(p,'w',encoding='utf-8').write(w); time.sleep(1.5)
    m=re.match(r'\s*#REDIRECT\s*\[\[([^\]|#]+)',w,re.I)
    return raw(m.group(1).strip(),hop+1) if m and hop<3 else (w,t)
def waiting(): return [s for s in S if s['st'] in ASK and 'bk' not in s and not s['id'].startswith('lm-') and s['id'] not in PARK]
def parked(): return [s for s in S if s['st'] in ASK and 'bk' not in s and not s['id'].startswith('lm-') and s['id'] in PARK]
def colourless(): return [s for s in S if s['st'] in ASK and s.get('bk') in ('s','n') and 'bc' not in s and not s['id'].startswith('lm-')]      # red brick settled before colours were recorded (November 26, 2026): 'some' may be red or mixed, 'no' may be buff, dark, glazed, painted or no brick at all
def myfile():
    kf=os.path.join(W,'.brickkey')
    import steady      # a helper named in ATLAS_HELPER keeps key files of its own (tools/steady.py)
    return 'tools/bricks_%s.py'%steady.key(kf)
def put(pid,row):
    """write one row into this workspace's own file; returns (file, how many rows it holds)"""
    f=myfile(); cur={}
    if os.path.exists(f): cur=dict([d for n,d in R.read('tools') if n==os.path.basename(f)][0])
    cur[pid]=row
    open(f,'w',encoding='utf-8').write('# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).\n# id: (red brick yes|some|no, how it is known, the brick\'s colour or \'\', the words of a source that says fire brick or \'\')\n# or (\'?\', \'Looked: <what was seen>\', \'\', \'\') for a look that settled nothing (tools/brick.py unsure)\nBRICK={\n'+''.join(' %r:%r,\n'%(k,tuple(v)) for k,v in sorted(cur.items()))+'}\n')
    return f,len(cur)
# ---- pictures from Wikimedia ----
def _open(u):
    # Wikimedia's own addresses go through the picture tool's one session, which is logged in when a login is set. Until
    # December 23, 2026 this tool asked with a bare request of its own and was refused where photo_find.py look, beside it, was not.
    if re.match(r'https://[a-z0-9.-]+\.(wikimedia|wikipedia)\.org/',u):
        import photo_find as pf
        return pf.fetch(u)
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def _nap(x):
    print('  (Wikimedia is busy: waiting %d seconds, then asking once more)'%x,flush=True); time.sleep(x)
def sizes(names,width=960,host='commons.wikimedia.org'):
    """{name: (how wide the picture is, the address of a copy `width` wide; the file itself when the picture is narrower)}
    for up to 50 picture names, in ONE question"""
    q=urllib.parse.urlencode({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|size','iiurlwidth':str(width),'titles':'|'.join('File:'+n for n in names[:50])})
    j=json.loads(R.fetch('https://%s/w/api.php?%s'%(host,q),_open,_nap,small=20).decode('utf-8')); time.sleep(1)
    back={}
    for k in ('normalized','redirects'):
        for x in (j.get('query') or {}).get(k) or []: back[x['to']]=back.get(x['from'],x['from'])
    out={}
    for pg in ((j.get('query') or {}).get('pages') or {}).values():
        ii=(pg.get('imageinfo') or [None])[0]
        if not ii: continue
        t=back.get(pg['title'],pg['title']); out[R.cleanname(re.sub(r'^File:','',t))]=(ii.get('width'),ii.get('thumburl') or ii.get('url'))
    return out
def copy_of(name,known=None):
    """(the address of a small copy of this picture, its width, how wide the picture is) or (None, None, why not)"""
    for host in ('commons.wikimedia.org','en.wikipedia.org'):          # a few pictures are kept at Wikipedia itself
        got=known if (known and host.startswith('commons') and known.get(name)) else sizes([name],960,host)
        if name in got: break
    else: return None,None,'Wikimedia has no picture of that name'
    w,u=got[name]; st=R.step(w)
    if st is None: return None,None,'the picture is only %s pixels wide, too small to judge brick from'%(w or '?')
    if st!=960: u=sizes([name],st,host).get(name,(None,None))[1]      # narrower than 960: ask for the widest copy still narrower than the picture
    if not u or '/thumb/' not in u: return None,None,'Wikimedia gave no small copy of it'
    return u,st,w
a=sys.argv[1:]
import facts as _F
a,_FACTS=_F.take(a)      # --fact <key> "<value>": a fact the same picture or source gives (the walls' material, mostly) rides along with the answer
if not a:
    by={}
    for s in S:
        if s['st'] not in ASK or s['id'].startswith('lm-'): continue
        if 'bk' not in s and s['id'] in PARK: continue      # parked: looked at, and no picture could settle it
        r=by.setdefault(REGST.get(s['reg'],'?'),[0,0,0,0]); r[{'y':0,'s':1,'n':2}.get(s.get('bk'),3)]+=1
    print('Red brick, places that are standing, ruins or traces:  yes / some / no / not looked at')
    for k in sorted(by,key=lambda k:-by[k][3]):
        if sum(by[k])>1: print('  %-22s %3d %3d %3d %4d'%(STNAME.get(k,k),*by[k]))
    print('  (%d states and provinces with one place each are not listed)'%sum(1 for k in by if sum(by[k])==1))
    t=[sum(v[i] for v in by.values()) for i in range(4)]; print('  %-22s %3d %3d %3d %4d'%('all',*t))
    print('Parked: %d places somebody looked at and no picture could settle (list them:  python3 tools/brick.py list --parked ). They are not in the count above.'%len(parked()))
    print('Brick colour: %d places have one; %d with a red-brick answer of some or no still wait for a colour (list them:  python3 tools/brick.py list --colour ).'%(sum(1 for x in S if x.get('bc')),len(colourless())))
    sys.exit(0)
if a[0]=='list':
    n=40; rest=[]; COL=False; PK=False
    i=1
    while i<len(a):
        if a[i]=='--n': n=int(a[i+1]); i+=2
        elif a[i] in ('--colour','--color'): COL=True; i+=1
        elif a[i]=='--parked': PK=True; i+=1
        else: rest.append(a[i]); i+=1
    w=parked() if PK else colourless() if COL else waiting()
    if rest:
        q=' '.join(rest).lower(); st=[k for k,v in STNAME.items() if v.lower()==q or k==q]
        w=[s for s in w if (st and REGST.get(s['reg'])==st[0]) or s['reg']==q]
    random.SystemRandom().shuffle(w); w.sort(key=lambda s:2 if wiki(s) is None else 1 if R.islist(wiki(s)) else 0)      # in no fixed order, so sessions working side by side take different places; those with an article of their own first, then those whose article is a list, then those with none
    if PK:
        print(len(w),'places are parked'+(' there' if rest else '')+': somebody looked, and no picture could settle the brick. A better picture or a source settles one with  brick.py set .')
        for s in w[:n]: print('  %s | %s, %s | %s'%(s['id'],s['name'],s['town'],str(ROWS[s['id']][1])[:200]))
        sys.exit(0)
    print(len(w),'places wait'+(' there' if rest else '')+'; the first',min(n,len(w)),':')
    for s in w[:n]:
        links=[(l[1] if isinstance(l,(list,tuple)) else str(l)) for l in (s.get('links') or [])][:3]
        print('  %s | %s, %s | %s | %s%s'%(s['id'],s['name'],s['town'],s['st'],'  '.join(links) or 'no link',(' | red brick: '+{'s':'some','n':'no'}[s['bk']]) if COL else ''))
    if COL: print('Each of these has a red-brick answer (the last column) and no colour yet. Look at a picture and record the answer again with its colour; keep the answer unless the picture shows it was wrong.')
    print('Next:  python3 tools/brick.py look <id>   then open the picture, then   python3 tools/brick.py set <id> yes|some|no "<what you saw; where>" --colour red|buff|dark|glazed|painted|mixed|none|maybe')
    print('What the walls are built of, when the picture plainly shows it, rides along:  ... --fact material "<%s>"  (several with ; ).'%'|'.join(_F.R.MATERIALS))
    print('A picture that cannot settle it (black and white, another building, a whole village):  python3 tools/brick.py unsure <id> "<what it showed>"   so the place is not handed out again.')
    sys.exit(0)
if a[0]=='look':
    s=BY.get(a[1]) or sys.exit('No such place id: '+a[1])
    os.makedirs('research/brick/cache',exist_ok=True); out='research/brick/%s.jpg'%s['id']; src=None; n=None; name=None; known=None
    UNS='python3 tools/brick.py unsure %s "<what you saw, and why it does not settle it>"'%s['id']
    def stop(why):
        sys.exit(why)
    if '--pic' in a: k=a.index('--pic'); n=max(1,int(a[k+1])); del a[k:k+2]
    if len(a)>2:
        src=a[2]; page=a[2]
        m=re.search(r'wikimedia\.org/wikipedia/[a-z]+/(?:thumb/)?[0-9a-f]/[0-9a-f]{2}/([^/?#]+)',src) or re.search(r'wiki[mp]edia\.org/(?:wiki/|w/index\.php\?title=)(?:File:|Special:FilePath/|Special:Redirect/file/)([^?#&]+)',src)
        if m: name=R.cleanname(m.group(1)); src=None      # a Wikimedia picture, however its address was written: fetched as a small copy, never the file itself
    else:
        t=wiki(s)
        if not t: stop('%s has no Wikipedia link. Find a picture of it on one of its sources (%s) and run: brick.py look %s <picture address>'%(s['name'],'  '.join((l[1] if isinstance(l,(list,tuple)) else str(l)) for l in (s.get('links') or [])[:3]) or 'it has none',s['id']))
        # The article as raw text (the route tools/wiki_raw.py uses; Wikipedia's summary service answers 429 from cloud machines),
        # then the pictures it names, by file name, from Wikimedia Commons.
        t=urllib.parse.unquote(t).replace('_',' '); w,t2=raw(t)
        if not w or w.startswith('HTTP '): stop('The article "%s" could not be read (%s). Try again later, or give a picture address. This is not a look: record nothing.'%(t,w or 'no such article'))
        pics=R.pictures(w); page='https://en.wikipedia.org/wiki/'+t2.replace(' ','_')
        if not pics: stop('The article "%s" names no picture. Find one on the place\'s sources and give its address:  python3 tools/brick.py look %s <picture address> . If its sources show none either:  %s'%(t2,s['id'],UNS))
        show=list(range(len(pics)))[:8]
        if R.islist(t2):          # a list of many places: its first picture is some other town's
            mine=R.for_town(pics,s['town'])
            if not mine and n is None: stop('The article "%s" is a list of many places, and none of its %d pictures stands in a row that says %s. Find a picture on the place\'s own sources and give its address:  python3 tools/brick.py look %s <picture address> . If they show none:  %s'%(t2,len(pics),s['town'],s['id'],UNS))
            if n is None: n=mine[0]+1
            show=mine[:8] if mine else show
            print('Article: %s. It is a list with %d pictures; %d stand in a row that says %s:'%(t2,len(pics),len(mine),s['town']))
        else:
            if n is None: n=1
            print('Article: %s. It names %d picture(s):'%(t2,len(pics)))
        if n>len(pics): stop('The article "%s" names only %d picture(s).'%(t2,len(pics)))
        if n-1 not in show: show.append(n-1)
        try: known=sizes([pics[k][0] for k in show])
        except R.Refused as ex: stop('Wikimedia would not say how wide the pictures are (%s). This is not a look: record nothing for this place and go on to the next.'%ex)
        for k in show:
            f,c,row=pics[k]; wd=(known.get(f) or (None,))[0]
            print('  %s%d. %s%s%s'%('>' if k==n-1 else ' ',k+1,f,(' | '+c) if c else '',' | %s wide'%wd if wd else ' | not at Wikimedia Commons'))
        name=pics[n-1][0]
    step=None
    try:
        if name:
            src,step,wide=copy_of(name,known)
            if not src: stop('Picture %s: %s. Take another (--pic <number>) or a picture from the place\'s own sources. If no picture can settle it:  %s'%(name,wide,UNS))
        cf='research/brick/cache/'+hashlib.sha1(src.encode()).hexdigest()[:16]+'.jpg'
        if os.path.exists(cf): kept=True
        else: d=R.fetch(src,_open,_nap); open(cf,'wb').write(d); kept=False; time.sleep(1)
    except R.Refused as ex:
        rf='research/brick/.refused'; k=(int(open(rf).read() or 0) if os.path.exists(rf) else 0)+1; open(rf,'w').write(str(k))
        stop('The picture could not be fetched: %s. This is NOT a look: record nothing for this place (it stays in the queue) and go on to the next.%s'%(ex,' That is %d looks refused in a row: stop looking and publish what you have.'%k if k>=3 else ''))
    if os.path.exists('research/brick/.refused'): os.remove('research/brick/.refused')
    shutil.copyfile(cf,out)
    print('Saved %s (%d KB%s) from %s%s'%(os.path.join(W,out),os.path.getsize(out)//1024,', a copy %d wide of a picture %s wide'%(step,wide) if step else '',src,' (kept from an earlier look: not fetched again)' if kept else ''))
    if step and step<500: print('That copy is small. If the brick cannot be judged from it, take another picture rather than guess.')
    if len(a)<=2: print('That is picture %d of the article. The first is often a drawing, a map or an old postcard: only a photograph of the place as it stands settles brick. For another:  python3 tools/brick.py look %s --pic <number>'%(n,s['id']))
    print('Open it and decide:')
    print('is it plainly %s (%s)? Then:  python3 tools/brick.py set %s yes|some|no "<what you saw>; %s" --colour red|buff|dark|glazed|painted|mixed|none|maybe'%(s['name'],s['town'],s['id'],page))
    print('The colour is the brick\'s own: red or red-brown; buff (yellow, cream, tan); dark (brown or black by its own colour, not soot); glazed; painted (its colour cannot be seen: never red brick, even painted red); mixed (red with another); none (no brick); maybe (the walls are covered with stucco, render or paint with no courses to be seen, or faced in a pale smooth material that could be brick, terracotta or stone: it may be brick, no red brick shows, and the answer is no). Fire brick is never judged from a picture: add  --fire "<the source\'s words>"  only when a source says so.')
    print('If no picture of it can settle the brick (black and white, another building, the whole village):  %s'%UNS)
    sys.exit(0)
if a[0]=='unsure':
    if len(a)!=3: sys.exit('usage: brick.py unsure <id> "<what the picture showed, and why that does not settle it>"')
    if a[1] not in BY: sys.exit('No such place id: '+a[1])
    if 'bk' in BY[a[1]] or (a[1] in ROWS and not R.looked(ROWS[a[1]])): sys.exit('%s has an answer already; nothing to park.'%a[1])
    why=R.unsure_problem(a[2])
    if why: sys.exit('Not recorded: '+why)
    row=('?',R.LOOKED+a[2].strip(),'',''); why=R.row_problem(row)
    if why: sys.exit('Not recorded: '+why)
    f,k=put(a[1],row)
    print('Parked in %s: %s (%d in this file). It is not handed out again and nothing goes on the map; a later  set  with a better picture or a source replaces it.'%(f,a[1],k))
    sys.exit(0)
if a[0]=='set':
    brickrule=R
    col=None; fire=''
    if '--colour' in a or '--color' in a: k=a.index('--colour' if '--colour' in a else '--color'); col=a[k+1].lower(); del a[k:k+2]
    if '--fire' in a: k=a.index('--fire'); fire=a[k+1].strip(); del a[k:k+2]
    if len(a)<4 or a[2] not in ('yes','some','no'): sys.exit('usage: brick.py set <id> yes|some|no "<what you saw, and where>" --colour red|buff|dark|glazed|painted|mixed|none|maybe [--fire "<the source\'s words>"]')
    if a[1] not in BY: sys.exit('No such place id: '+a[1])
    if len(a[3].strip())<12: sys.exit('Say how it is known: what the picture shows and its address, or the words of the source.')
    if col is None:
        if a[2]=='yes': col='red'
        else: sys.exit('Say the colour of the brick you saw as well:  --colour red|buff|dark|glazed|painted|mixed , or  --colour none  when there is no brick at all (stone, wood, concrete, earth). "some" goes with red or mixed; "no" with buff, dark, glazed, painted, none or maybe (covered walls or a pale facing that may be brick).')
    row=(a[2],a[3].strip(),col,fire); why=brickrule.row_problem(row)
    if why: sys.exit('Not recorded: '+why)
    f,k=put(a[1],row); _F.put_facts(a[1],_FACTS,a[3])
    print('Recorded in %s: %s = %s%s%s (%d in this file). It reaches the map at the next build.'%(f,a[1],a[2],', no brick at all' if col=='none' else ', may be brick (covered or a pale facing)' if col=='maybe' else ', colour '+col,', fire brick per a source' if fire else '',k))
    sys.exit(0)
sys.exit(__doc__)
