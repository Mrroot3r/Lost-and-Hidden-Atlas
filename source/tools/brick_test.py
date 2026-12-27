#!/usr/bin/env python3
"""Brick colour and fire brick (tools/brickrule.py, used by brick.py, check.py and build_sites.py).
   python3 tools/brick_test.py        run it after changing brickrule.py or how brick.py records an answer
The owner, November 26, 2026: painted brick is not red brick, and the brick's colour is worth recording beside the
red-brick answer; fire brick is marked only when a source says so, because a picture cannot tell it from buff face brick."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import brickrule as R
fails=[]
_N=0
def ok(name,cond,extra=''):
    global _N; _N+=1
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:170]+']') if extra!='' else ''))
    if not cond: fails.append(name)
H='a picture of the building, https://example.org/x.jpg'
ok('the colours',R.COLOURS==('red','buff','dark','glazed','painted','mixed'))
ok('an old row with only the red-brick answer still stands',R.row_problem(('yes',H)) is None and R.row_problem(('no',H)) is None)
ok('a row with a colour stands',R.row_problem(('no',H,'buff','')) is None and R.row_problem(('some',H,'mixed','')) is None and R.row_problem(('yes',H,'red','')) is None)
ok('a colour that is not one of the six is refused',R.row_problem(('no',H,'yellow','')) is not None)
ok('red brick as the main thing cannot be buff, painted or mixed',all(R.row_problem(('yes',H,c,'')) for c in ('buff','dark','glazed','painted','mixed')))
ok('no red brick cannot have the colour red, nor "mixed", which says some of it is red',R.row_problem(('no',H,'red','')) is not None and R.row_problem(('no',H,'mixed','')) is not None)
ok('some red brick goes with red or mixed, not with one other colour alone',R.row_problem(('some',H,'red','')) is None and R.row_problem(('some',H,'buff','')) is not None)
ok('painted brick is never red brick',R.row_problem(('some',H,'painted','')) is not None and R.row_problem(('no',H,'painted','')) is None)
ok('fire brick needs the source\'s words, twelve characters or more',R.row_problem(('no',H,'buff','yes')) is not None and R.row_problem(('no',H,'buff','the kiln is lined with fire brick (state park page)')) is None)
ok('fire brick may be marked with no colour seen',R.row_problem(('no',H,'','ovens of firebrick, per the Register form')) is None)
ok('how it is known is still wanted',R.row_problem(('no','x','buff','')) is not None)
ok('a row of the wrong shape is refused, not crashed on',R.row_problem(('no',H,'buff')) is not None and R.row_problem('yes') is not None)
ok('the letter the map carries for each colour',[R.code(c) for c in R.COLOURS]==['r','b','d','g','p','m'] and R.code('')=='' )
ok('in a place list: bcol and fireb are checked the same way',R.place_problem({'brick':'no','bcol':'buff'}) is None and R.place_problem({'brick':'yes','bcol':'buff'}) is not None and R.place_problem({'brick':'no','bcol':'puce'}) is not None and R.place_problem({'brick':'','bcol':'buff'}) is not None and R.place_problem({'brick':'no','fireb':'coke ovens lined with fire brick (park sign)'}) is None and R.place_problem({'brick':'no','fireb':'yes'}) is not None and R.place_problem({'brick':'yes'}) is None)
# A source says the stack is glazed brick; nobody has seen whether red brick shows. check.py refused bcol='glazed' beside brick='?', and the
# session wrote brick='no' to get past it (salida-smelter-smokestack, December 26, 2026): an answer nobody had. A colour that does not say
# red brick shows may now stand beside '?'.
ok('a colour a source or a picture gives may stand beside a red-brick answer nobody has yet: glazed, buff, dark or painted with brick=\'?\'',all(R.place_problem({'brick':'?','bcol':c}) is None for c in ('glazed','buff','dark','painted')),[R.place_problem({'brick':'?','bcol':c}) for c in ('glazed','buff','dark','painted')])
ok('but not one that itself says red brick shows, or that no brick does',all(R.place_problem({'brick':'?','bcol':c}) for c in ('red','mixed','none','maybe')) and 'some' in R.place_problem({'brick':'?','bcol':'red'}),[R.place_problem({'brick':'?','bcol':c}) for c in ('red','mixed','none','maybe')])
ok('and an entry that gives a colour and no red-brick answer at all is still asked for one',R.place_problem({'brick':'','bcol':'glazed'}) is not None and "'?'" in R.place_problem({'brick':'','bcol':'glazed'}),R.place_problem({'brick':'','bcol':'glazed'}))
ok('"none" says somebody looked and there is no brick at all: only with no red brick',R.row_problem(('no',H,'none','')) is None and R.row_problem(('some',H,'none','')) is not None and R.row_problem(('yes',H,'none','')) is not None)
ok('and the map carries it as x, so the place is not asked about again',R.code('none')=='x')

# ---- December 4, 2026: why pictures were refused, and places nobody can settle from a picture ----
# Every refusal in the brick runs' notes was a picture narrower than the 960 pixels the tool asked for: Commons then hands
# out the file itself, and it refuses a tool that fetches files ("use thumbnails"). So the tool asks for a small copy narrower
# than the picture.
ok('a small copy is always narrower than the picture: 960, 500, 330 or 250 wide',[R.step(w) for w in (3648,1021,961,960,700,501,472,331,300,251)]==[960,960,960,500,500,500,330,330,250,250],[R.step(w) for w in (3648,1021,961,960,700,501,472,331,300,251)])
ok('a picture 250 wide or less, or of no known width, has no small copy worth looking at',R.step(250) is None and R.step(120) is None and R.step(None) is None and R.step(0) is None)
L1='Looked: the article has one picture, black and white; the colour of the brick cannot be told'
ok('"looked, a picture cannot settle it" is a row of its own: ? and what was seen',R.row_problem(('?',L1,'','')) is None and R.row_problem(('?',L1)) is None)
ok('it must say what was looked at, beginning "Looked: "',R.row_problem(('?','could not tell from it','','')) is not None and R.row_problem(('?','Looked: x','','')) is not None)
ok('and it carries no colour and no fire brick',R.row_problem(('?',L1,'buff','')) is not None and R.row_problem(('?',L1,'','the kiln is lined with fire brick')) is not None)
ok('an answer cannot begin "Looked: " by accident and be taken for one',R.looked(('?',L1,'','')) and not R.looked(('no',H,'none','')) and not R.looked(('yes',H)))
A=('yes',H,'red',''); B=('no',H,'none','')
ok('an answer always beats a look, whichever file is named later',R.merge([('bricks_aaaa.py',{'x':A}),('bricks_zzzz.py',{'x':('?',L1,'','')})])['x']==A and R.merge([('bricks_aaaa.py',{'x':('?',L1,'','')}),('bricks_zzzz.py',{'x':A})])['x']==A)
ok('between two answers the later file name wins, as before',R.merge([('bricks_aaaa.py',{'x':A}),('bricks_zzzz.py',{'x':B})])['x']==B)
ok('the parked places are those somebody looked at and nobody answered',R.parked([('bricks_aaaa.py',{'x':A,'y':('?',L1,'','')}),('bricks_bbbb.py',{'x':('?',L1,'','')})])=={'y'})
ok('a picture that could not be fetched is not a look',R.unsure_problem('the picture was refused, HTTP 429') is not None and R.unsure_problem('The picture could not be fetched (timed out)') is not None and R.unsure_problem('the only picture is of the lake, not of the mill; no other picture in the article') is None)
ok('and a look says what was seen, in a few words at least',R.unsure_problem('b/w') is not None)

ok('a list article is told from a place\'s own',R.islist('List_of_Carnegie_libraries_in_Montana') and R.islist('National Register of Historic Places listings in Orleans County, New York') and R.islist('Lists of covered bridges') and not R.islist('Janesville Free Public Library') and not R.islist('Listowel station'))
W1=("{{Infobox NRHP\n| name = Old Mill\n| image = Old_Mill%2C_St._John%27s.jpg\n| caption = The mill in 2010\n}}\nText [[File:Mill &amp; dam.JPG|thumb|The dam, with [[Jones Creek|the creek]] behind]] more.\n"
    "[[Image:Old Mill, St. John's.jpg|thumb|again]]\n")
P1=R.pictures(W1)
ok('the pictures an article names, the infobox one first, each once, with its caption',[x[0] for x in P1]==["Old Mill, St. John's.jpg",'Mill & dam.JPG'] and P1[0][1]=='The mill in 2010' and 'The dam' in P1[1][1],P1)
ok('a name written with %27 or &amp; is the same name (one such picture answered 404)',R.cleanname('Basilica_of_St._John%27s.jpg')=="Basilica of St. John's.jpg" and R.cleanname(' Mill &amp; dam.JPG ')=='Mill & dam.JPG')
W2=("{| class=\"wikitable\"\n|-\n| [[File:Eufaula Carnegie Library.jpg|100px]]\n| [[Eufaula Carnegie Library|Eufaula]]\n| [[Eufaula, Alabama|Eufaula]]\n"
    "|-\n| [[File:Old library building.jpg|100px]]\n| Kalispell\n| [[Kalispell, Montana|Kalispell]]\n| near Eufaula Street\n"
    "|-\n| [[File:Fort Benton MT library.jpg|100px]]\n| Fort Benton\n|}\n")
P2=R.pictures(W2)
ok('in a list each picture carries its own row, not its neighbours\'',len(P2)==3 and 'Kalispell' in P2[1][2] and 'Kalispell' not in P2[0][2] and 'Fort Benton' not in P2[1][2],[(x[0],x[2][:60]) for x in P2])
ok('in a list, the picture is the one whose row or name says the town',R.for_town(P2,'Kalispell')==[1] and R.for_town(P2,'Fort Benton')==[2] and R.for_town(P2,'Helena')==[],(R.for_town(P2,'Kalispell'),R.for_town(P2,'Fort Benton')))
ok('where two rows say the town, the one named for it in the picture\'s own name comes first',R.for_town(P2,'Eufaula')==[0,1],R.for_town(P2,'Eufaula'))
W3="{{NRHP header}}\n{{NRHP row\n|pos=1\n|name=Hillside Cemetery\n|city=Clarendon\n|image=HillsideCem.jpg\n}}\n{{NRHP row\n|pos=2\n|name=Butterfield House\n|city=Holley\n|image=Butterfield cobblestone.jpg\n}}\n"
P3=R.pictures(W3)
ok('a Register county list: every row\'s picture, with its row',[x[0] for x in P3]==['HillsideCem.jpg','Butterfield cobblestone.jpg'] and R.for_town(P3,'Holley')==[1],[(x[0],x[2][:50]) for x in P3])

class _E(Exception):
    def __init__(self,code,ra=None): self.code=code; self.headers={'Retry-After':ra} if ra is not None else {}
def _run(answers):
    calls=[]; naps=[]
    def opener(u):
        calls.append(u); x=answers[len(calls)-1]
        if isinstance(x,Exception): raise x
        return x
    try: d=R.fetch('https://example.org/p.jpg',opener,naps.append)
    except R.Refused as ex: d=('refused',str(ex))
    return d,len(calls),naps
BIG=b'x'*5000
ok('a picture that comes at once is asked for once',_run([BIG])==(BIG,1,[]))
ok('refused once: wait as long as Commons says, ask ONE more time',_run([_E(429,'30'),BIG])==(BIG,2,[30]),_run([_E(429,'30'),BIG]))
ok('no wait named: a full minute',_run([_E(429),BIG])==(BIG,2,[60]) and _run([_E(503),BIG])==(BIG,2,[60]))
r=_run([_E(429,'20'),_E(429,'20'),BIG])
ok('refused twice: stop, never a third request (the old tool asked four times in a minute)',r[0][0]=='refused' and r[1]==2 and r[2]==[20],r)
r=_run([_E(429,'600'),BIG])
ok('told to wait ten minutes: do not sit there, and do not ask again',r[0][0]=='refused' and r[1]==1 and r[2]==[] and '600' in r[0][1],r)
r=_run([_E(404),BIG])
ok('a picture that is not there is not asked for twice',r[0][0]=='refused' and r[1]==1 and r[2]==[] and '404' in r[0][1],r)
r=_run([b'tiny',BIG])
ok('an answer too small to be a picture is not one',r[0][0]=='refused' and r[1]==1,r)

# ---- December 5, 2026: "may be brick" (the owner: "looks like brick or something ... I would like it to be recorded") ----
ok('"maybe" says the walls may be brick and a picture cannot tell: covered over, or a pale facing',R.row_problem(('no',H,'maybe','')) is None and R.place_problem({'brick':'no','bcol':'maybe'}) is None)
ok('it goes only with no red brick showing: a wall whose red brick shows is "some" or "yes"',R.row_problem(('some',H,'maybe','')) is not None and R.row_problem(('yes',H,'maybe','')) is not None and R.place_problem({'brick':'yes','bcol':'maybe'}) is not None)
ok('the map carries it as u',R.code('maybe')=='u')
ok('the six colours of brick that can be seen are the same six',R.COLOURS==('red','buff','dark','glazed','painted','mixed'))

# ---- the tool itself, on a made-up workspace (no network) ----
import tempfile,shutil,subprocess,json
T=tempfile.mkdtemp(prefix='bricktest_')
try:
    os.makedirs(T+'/tools'); os.makedirs(T+'/build')
    for f in ('steady.py','brick.py','brickrule.py','lookrule.py','states.py','facts.py','factrule.py'): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),f),T+'/tools/'+f)
    import states as _S
    reg=_S.STATES[0]['regions'][0][0]
    mk=lambda i,**k: dict(dict(id=i,name='Place '+i,town='Town',st='standing',reg=reg,links=[['w','https://en.wikipedia.org/wiki/'+i]]),**k)
    json.dump([mk('aa'),mk('bb'),mk('cc',bk='y',bc='r'),mk('dd',links=[['w','https://en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_Montana']]),mk('ee',links=[])],open(T+'/build/sites.json','w'))
    open(T+'/.brickkey','w').write('test')
    run=lambda *a: subprocess.run([sys.executable,T+'/tools/brick.py']+list(a),capture_output=True,text=True)
    o=run('unsure','aa','the only picture is black and white; the brick cannot be told red from buff')
    f=T+'/tools/bricks_test.py'
    import lookrule as _L
    rows=lambda: _L.read(f,'BRICK')[0][1] if os.path.exists(f) else {}
    ok('unsure records a look in the session\'s own file',o.returncode==0 and rows().get('aa',('',''))[0]=='?' and rows()['aa'][1].startswith('Looked: the only picture') and R.row_problem(rows()['aa']) is None,o.stdout+o.stderr)
    o=run('unsure','bb','HTTP 429, the picture was refused')
    ok('unsure refuses a picture that was never seen',o.returncode!=0 and 'bb' not in rows(),o.stdout+o.stderr)
    o=run('list','--n','10')
    ok('a parked place is not handed out again',o.returncode==0 and 'bb |' in o.stdout and 'aa |' not in o.stdout and o.stdout.startswith('3 places wait'),o.stdout+o.stderr)
    L=[l.split(' |')[0].strip() for l in o.stdout.split('\n') if ' | ' in l]
    ok('a place with its own article comes first, then one whose article is a list, then one with none',L==['bb','dd','ee'],L)
    o=run()
    ok('the count says how many wait and how many are parked',' 1 ' in o.stdout and 'parked' in o.stdout.lower() and __import__('re').search(r'^\s*all\s+1\s+0\s+0\s+3\s*$',o.stdout,__import__('re').M) is not None,o.stdout+o.stderr)
    o=run('list','--parked')
    ok('the parked can be listed, with why',o.returncode==0 and 'aa' in o.stdout and 'black and white' in o.stdout,o.stdout+o.stderr)
    o=run('set','bb','no','walls stuccoed white all over, brick or stone under it cannot be told; https://example.org/b.jpg','--colour','maybe')
    ok('the tool records "maybe" with no red brick',o.returncode==0 and rows().get('bb',('',))[0]=='no' and rows()['bb'][2]=='maybe' and 'may be brick' in o.stdout,o.stdout+o.stderr)
    o=run('set','ee','some','walls painted, chimney bare red brick; https://example.org/e.jpg','--colour','maybe')
    ok('and refuses it beside red brick that shows',o.returncode!=0 and 'ee' not in rows(),o.stdout+o.stderr)
    open(T+'/.factskey','w').write('test')
    o=run('set','ee','no','rough grey granite blocks, no brick; https://example.org/g.jpg','--colour','none','--fact','material','Granite')
    ff=T+'/tools/facts_test.py'
    ok('the walls\' material goes along with the brick answer in one command',o.returncode==0 and os.path.exists(ff) and _L.read(ff,'FACTS')[0][1].get('ee',{}).get('material')==('granite','rough grey granite blocks, no brick; https://example.org/g.jpg') and rows()['ee'][0]=='no',o.stdout+o.stderr)
    o=run('set','dd','no','pale blocks; https://example.org/d.jpg','--colour','none','--fact','material','masonry')
    ok('a material that is not on the list stops the whole command: no brick answer either',o.returncode!=0 and 'dd' not in rows(),o.stdout+o.stderr)
    o=run('set','aa','no','a colour photograph on the owner\'s page shows grey stone; https://example.org/a.jpg','--colour','none')
    ok('a later answer for a parked place is taken, and replaces the look',o.returncode==0 and rows()['aa'][0]=='no' and len(rows())==3,o.stdout+o.stderr)
finally: shutil.rmtree(T,ignore_errors=True)

# ---- on this workspace as built: a look parks a place and never undoes an answer ----
HERE=os.path.dirname(os.path.abspath(__file__)); WS=os.path.dirname(HERE)
if os.path.exists(WS+'/build/sites.json') and os.path.exists(HERE+'/build_sites.py'):
    import lookrule as _L2, waiting as _Q
    tf=HERE+'/bricks_zzzzzzzz.py'
    bs=lambda: subprocess.run([sys.executable,'tools/build_sites.py'],cwd=WS,capture_output=True,text=True)
    try:
        S0={x['id']:x for x in json.load(open(WS+'/build/sites.json',encoding='utf-8'))}
        real=R.merge(R.read(HERE))
        ans=next((k for k,v in sorted(real.items()) if not R.looked(v) and k in S0 and S0[k].get('bk')==v[0][0]),None)
        wt=next((x['id'] for x in S0.values() if x['st']=='standing' and 'bk' not in x and not x['id'].startswith('lm-') and x['id'] not in real),None)
        n0=_Q.counts(WS).get('brick')
        open(tf,'w').write('BRICK={\n %r:%r,\n %r:%r,\n}\n'%(ans,('?',L1,'',''),wt,('?',L1,'','')))
        o=bs(); S1={x['id']:x for x in json.load(open(WS+'/build/sites.json',encoding='utf-8'))}
        ok('built: a look in a later file leaves an earlier answer on the map',o.returncode==0 and S1[ans].get('bk')==S0[ans].get('bk') and S1[ans].get('bc')==S0[ans].get('bc'),(ans,S0[ans].get('bk'),S1[ans].get('bk'),o.stderr[-200:]))
        ok('built: a look puts nothing on the map',o.returncode==0 and 'bk' not in S1[wt] and 'bc' not in S1[wt],(wt,S1[wt].get('bk')))
        n1=_Q.counts(WS).get('brick')
        ok('the count of places waiting leaves the parked one out',isinstance(n0,int) and n1==n0-1,(n0,n1))
        o=subprocess.run([sys.executable,'tools/brick.py'],cwd=WS,capture_output=True,text=True); m=__import__('re').search(r'^\s*all\s+\d+\s+\d+\s+\d+\s+(\d+)',o.stdout,__import__('re').M)
        ok('and it is the count the tool prints',bool(m) and int(m.group(1))==n1,(n1,o.stdout[-300:]))
    finally:
        if os.path.exists(tf): os.remove(tf)
        bs()
print(f'{len(fails)} FAILED' if fails else 'brick test: %d checks passed'%_N); sys.exit(1 if fails else 0)
