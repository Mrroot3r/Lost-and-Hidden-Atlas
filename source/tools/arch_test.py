#!/usr/bin/env python3
"""Who designed or built a place (tools/archrule.py, tools/archs.py, and their use in check.py and build_sites.py).
   python3 tools/arch_test.py      run it after changing archrule.py, archs.py or how a name is recorded or built
What it holds them to: a name is a person or a firm as a source gives it, with how it is known; one person or firm is one
name however it was spelled (the list of spellings in archrule.SAME, and '&' against 'and'); a builder is kept apart
from an architect; nothing is a guess."""
import sys,os,subprocess,tempfile,shutil,re,json
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(W,'tools')); sys.dont_write_bytecode=True
import archrule as A
fails=[]; n=[0]
def ok(name,cond,extra=''):
    n[0]+=1; print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:200]+']') if extra!='' else ''))
    if not cond: fails.append(name)
HOW="Wikidata's entry for National Register listing 78001234"
ok('names are split on semicolons, in order, without repeats',A.names('Wight and Wight; Louis Curtiss; Wight and Wight')==['Wight and Wight','Louis Curtiss'] and A.names(['Philip Hooker',' Louis Curtiss '])==['Philip Hooker','Louis Curtiss'] and A.names('')==[])
ok('"&" and "and", stops and spacing do not make two firms',A.key('McKim, Mead & White')==A.key('McKim, Mead and White')==A.key('McKim Mead  and White.') and A.key('H.H. Richardson')==A.key('H. H. Richardson'))
ok('a spelling in the list is the same person',A.canon('Frank Packard')==A.canon('Frank L. Packard')=='Frank L. Packard',A.canon('Frank Packard'))
ok('a name not in the list stays as written',A.canon('Louis Curtiss')=='Louis Curtiss')
ok('a place with a name and how it is known is fine',A.place_problem(dict(arch='Louis Curtiss',archw=HOW)) is None and A.place_problem({}) is None)
ok('a name with no word of how it is known is refused',bool(A.place_problem(dict(arch='Louis Curtiss'))) and bool(A.place_problem(dict(builder='W. H. Sternberg',archw='yes'))))
ok('"unknown", a question mark or a sentence is not a name',all(A.place_problem(dict(arch=x,archw=HOW)) for x in('Unknown','?','unknown architect','It was designed by a local man whose name the form does not give at all, sadly')))
ok('a guess is not how it is known',bool(A.place_problem(dict(arch='Louis Curtiss',archw='Probably his, from the look of it'))))
ok('a row in an archs file is (architects, builder, how)',A.row_problem(('Wight and Wight','',HOW)) is None and A.row_problem(('','W. H. Sternberg',HOW)) is None)
ok('a row says something and says how',bool(A.row_problem(('','',HOW))) and bool(A.row_problem(('Louis Curtiss','',''))) and bool(A.row_problem(('Louis Curtiss',HOW))))
LKA=('','','Looked: the Register form says the architect is unknown')
ok('a row that names nobody but says what was read is a record that somebody looked',A.row_problem(LKA) is None and A.looked(LKA) and not A.looked(('Louis Curtiss','',HOW)) and bool(A.row_problem(('','','Looked: x'))))
ok('the job asks about buildings that stand or are ruins and name nobody yet',A.wants(dict(id='a',st='standing',cat='civic')) and not A.wants(dict(id='a',st='standing',cat='civic',ar=['Louis Curtiss'])) and not A.wants(dict(id='a',st='standing',cat='civic',bb=['W. H. Sternberg']))
   and not A.wants(dict(id='lm-a',st='standing',cat='civic')) and not A.wants(dict(id='t',st='standing',cat='town')) and not A.wants(dict(id='g',st='gone',cat='civic')))
ok('a write-up that speaks of an architect or a builder comes first',A.rank(dict(story='Designed by the local architect M. F. Bell.',links=[]))==0 and A.rank(dict(story='A brick mill.',links=[['w','u']]))==1 and A.rank(dict(story='A brick mill.',links=[]))==2)
ok('the list of spellings does not chain: what a spelling leads to is not itself led elsewhere',all(A.key(v) not in A._SAME or A._SAME[A.key(v)]==v for v in A.SAME.values()),[v for v in A.SAME.values() if A.key(v) in A._SAME and A._SAME[A.key(v)]!=v][:3])
u=A.unify([['Holabird & Roche'],['Holabird and Roche','Louis Curtiss'],['Holabird and Roche'],['Wight & Wight']])
ok('across the map one firm has one spelling: the commoner, or the one in the list',u(['Holabird & Roche','Louis Curtiss'])==['Holabird and Roche','Louis Curtiss'] and u(['Wight & Wight'])==['Wight and Wight'],u(['Holabird & Roche','Louis Curtiss']))
# ---- a page that would not open is not "looked, nobody named" (tools/lookrule.py; December 3, 2026)
NM_=('Louis Curtiss','',HOW); LKr=('','','Looked: the page names the railroad and no architect or builder'); LFr=('','','Looked: the county clerk page refused the reader (403); nothing else read'); LTr=('','','Later: the parish page would not open, twice')
ok('a row that says its page failed is to be tried again, whichever word it begins with',A.later(LFr) and A.later(LTr) and not A.later(LKr) and not A.later(NM_) and A.row_problem(LTr) is None and bool(A.row_problem(('','','Later: x'))))
ok('a name wins over a look whichever file comes first, and a look that read its sources over a failed one',A.merge([('tools/archs_aaaa.py',{'x':NM_}),('tools/archs_zzzz.py',{'x':LTr})])[0]['x']==NM_ and A.merge([('tools/archs_aaaa.py',{'x':LKr}),('tools/archs_zzzz.py',{'x':NM_})])[0]['x']==NM_ and A.merge([('tools/archs_aaaa.py',{'x':LKr}),('tools/archs_zzzz.py',{'x':LFr})])[0]['x']==LKr)
_Wt=[x['id'] for x in A.waiting([dict(id=i,st='standing',cat='civic') for i in 'pqrst'],[('tools/archs_aaaa.py',{'q':LKr,'r':LFr,'s':LFr,'t':NM_}),('tools/archs_zzzz.py',{'s':LTr})])]
ok('handed out: a place nobody looked at and one whose page failed once; not one that was read, one that failed twice, or one with a name',sorted(_Wt)==['p','r'],_Wt)
ok('"maybe" inside a name is not a guess: Bernard Maybeck can be recorded',A.row_problem(('Bernard Maybeck','',"Wikipedia's article says Bernard Maybeck designed the house in 1907")) is None and bool(A.row_problem(('Louis Curtiss','','maybe Curtiss, from the look of it'))),A.row_problem(('Bernard Maybeck','',"Wikipedia's article says Bernard Maybeck designed the house in 1907")))
# ---- the tool, in a scratch copy
d=tempfile.mkdtemp(); T=os.path.join(d,'tools'); os.makedirs(T); os.makedirs(os.path.join(d,'build'))
for f in('steady.py','archs.py','archrule.py','lookrule.py','facts.py','factrule.py'): shutil.copy(os.path.join(W,'tools',f),T)
json.dump([dict(id='a-bank',name='A Bank',town='X',st='standing',cat='civic'),dict(id='b-house',name='B House',town='X',st='standing',cat='landmark'),dict(id='c-hall',name='C Hall',town='X',st='standing',cat='civic',ar=['Louis Curtiss']),
           dict(id='d-mill',name='D Mill',town='X',st='ruins',cat='industry',story='Built by the millwright Amos Reed in 1850.',links=[['A page','https://example.org/d']]),dict(id='e-depot',name='E Depot',town='X',st='standing',cat='rail',links=[['A page','https://example.org/e']])],open(os.path.join(d,'build','sites.json'),'w'))
def run(*a): return subprocess.run([sys.executable,os.path.join(T,'archs.py')]+list(a),capture_output=True,text=True,cwd=d)
r=run('set','a-bank','Frank Packard; Wight & Wight',HOW,'--builder','W. H. Sternberg')
fs=[f for f in os.listdir(T) if re.fullmatch(r'archs_[a-z]{4}\.py',f)]
ok('set writes this workspace\'s own archs_<four letters>.py',r.returncode==0 and len(fs)==1,(r.stdout+r.stderr)[-200:])
if fs:
    ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
    ok('the row holds the names as one spelling each, the builder and how it is known',ns.get('ARCH',{}).get('a-bank')==('Frank L. Packard; Wight and Wight','W. H. Sternberg',HOW),ns.get('ARCH'))
    r=run('set','a-bank','Louis Curtiss',HOW)
    ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
    ok('a second answer for the same place replaces the row, in the same file',len([f for f in os.listdir(T) if f.startswith('archs_')])==1 and ns['ARCH']['a-bank'][0]=='Louis Curtiss',ns.get('ARCH'))
r=run('set','no-such-place','Louis Curtiss',HOW); ok('set refuses an id that is not a place',r.returncode!=0)
r=run('set','b-house','Unknown',HOW); ok('set refuses "Unknown"',r.returncode!=0,(r.stdout+r.stderr)[-120:])
json.dump({'b-house':['Philip Hooker','',HOW],'c-hall':['Somebody Else','',HOW],'zz-nowhere':['Philip Hooker','',HOW],'a-bank':['Unknown','',HOW]},open(os.path.join(d,'rows.json'),'w'))
r=run('rows',os.path.join(d,'rows.json')); ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
ok('rows takes many at once: good ones in, a place that names somebody already left alone, bad ones refused and said',r.returncode==0 and ns['ARCH'].get('b-house',('',))[0]=='Philip Hooker' and 'c-hall' not in ns['ARCH'] and ns['ARCH']['a-bank'][0]=='Louis Curtiss' and 'zz-nowhere' in r.stdout,(r.stdout+r.stderr)[-300:])
r=run('list'); ok('list shows what is recorded',r.returncode==0 and 'a-bank' in r.stdout and 'Louis Curtiss' in r.stdout,r.stdout[-200:])
r=run('next','5'); o=r.stdout
ok('next lists the places that name nobody, a write-up that speaks of a builder first, with their sources',r.returncode==0 and 0<=o.find('d-mill')<o.find('e-depot') and 'c-hall' not in o and 'a-bank' not in o and 'https://example.org/d' in o and 'Amos Reed' in o,(o+r.stderr)[-300:])
r=run('none','e-depot','The page names the railroad and no architect or builder'); ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
ok('none records that somebody looked',r.returncode==0 and ns['ARCH'].get('e-depot')==('','','Looked: The page names the railroad and no architect or builder'),(r.stdout+r.stderr)[-200:])
r=run('none','e-depot','Looked: Looked: the page names the railroad and no architect or builder'); ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
ok('a session that types "Looked:" itself does not get it twice',r.returncode==0 and ns['ARCH'].get('e-depot')==('','','Looked: the page names the railroad and no architect or builder'),ns['ARCH'].get('e-depot'))
r=run('next','5'); ok('a place somebody looked at is not handed out again',r.returncode==0 and 'e-depot' not in r.stdout and 'd-mill' in r.stdout,r.stdout[-200:])
r=run('none','d-mill','The county page answered 403 and nothing else was read'); ok('none refuses to close a place whose page did not open, and names the other command',r.returncode!=0 and 'archs.py later' in (r.stdout+r.stderr),(r.stdout+r.stderr)[-300:])
r=run('later','d-mill','The county page answered 403; no other source'); ns={}; exec(open(os.path.join(T,fs[0])).read(),ns)
ok('later records the failed page',r.returncode==0 and ns['ARCH'].get('d-mill')==('','','Later: The county page answered 403; no other source') and 'again' in r.stdout,(r.stdout+r.stderr)[-300:])
r=run('next','5'); ok('a place whose page failed once is handed out again, with what failed',r.returncode==0 and 'd-mill' in r.stdout and 'tried before' in r.stdout,r.stdout[-300:])
open(os.path.join(T,'.archs_key'),'w').write('zzzz')
r=run('later','d-mill','The county page timed out again'); two=[f for f in sorted(os.listdir(T)) if re.fullmatch(r'archs_[a-z]{4}\.py',f) and "'d-mill'" in open(os.path.join(T,f)).read()]
ok('the second failure goes in that session\'s own file, and the place then rests',r.returncode==0 and len(two)==2 and 'not be handed out' in r.stdout and 'd-mill' not in run('next','5').stdout,(two,r.stdout[-200:]))
r=run('next','9','--tried'); o=r.stdout
ok('next --tried lists only places whose page failed, one tried twice among them',r.returncode==0 and 'd-mill' in o and 'tried before' in o and 'e-depot' not in o and 'a-bank' not in o and re.search(r'^1 place\(s\) wait behind a page that would not open',o) is not None,o[-400:]+r.stderr[-200:])
# the fewest failed tries first, and four failures in all is the end (December 21, 2026: tools/builtrule_test.py says why)
_S=json.load(open(os.path.join(d,'build','sites.json'))); _S.append(dict(id='f-shop',name='F Shop',town='X',st='standing',cat='landmark',links=[['A page','https://example.org/f']])); json.dump(_S,open(os.path.join(d,'build','sites.json'),'w'))
open(os.path.join(T,'archs_trya.py'),'w').write("ARCH={\n 'f-shop':('','','Later: the page would not open'),\n}\n")
firsts={(re.findall(r'(?m)^[a-z][a-z0-9-]+$',run('next','1','--tried').stdout) or ['?'])[0] for i in range(8)}
ok('next --tried hands out the place with the fewest failed tries first, every time',firsts=={'f-shop'},firsts)
for k in ('tryc','tryd'): open(os.path.join(T,'archs_%s.py'%k),'w').write("ARCH={\n 'd-mill':('','','Later: the county page showed a robot check in the browser too'),\n}\n")
r=run('next','9','--tried'); o=r.stdout
ok('a place whose page has failed four times in all is left out of the --tried list',r.returncode==0 and 'd-mill' not in o and 'f-shop' in o and re.search(r'^1 place\(s\) wait behind a page that would not open',o) is not None,o[:300])
open(os.path.join(T,'.archs_key'),'w').write('aaab')
r=run('set','d-mill','Amos Reed','The mill history page says the millwright Amos Reed built it'); r2=run('list','Amos Reed')
ok('a name found on a later try wins over the failed looks, whichever file it is in',r.returncode==0 and os.path.exists(os.path.join(T,'archs_aaab.py')) and 'd-mill' in r2.stdout,(r.stdout+r.stderr)[-200:]+r2.stdout[-200:])
r=run('later','a-bank','the page would not open this time'); ok('later leaves alone a place that names somebody',r.returncode!=0)
# a fact the same source gives rides along with the answer (December 5, 2026)
open(os.path.join(d,'.factskey'),'w').write('test'); import lookrule as _LF
r=run('none','c-hall','The Register record names no architect; it gives the style and the use','--fact','style','Greek Revival','--fact','built_as','town hall')
_ff=os.path.join(T,'facts_test.py'); _fr=_LF.read(_ff,'FACTS')[0][1] if os.path.exists(_ff) else {}
ok('none takes the style and the use along, with the same source',r.returncode==0 and _fr.get('c-hall',{}).get('style')==('Greek Revival','The Register record names no architect; it gives the style and the use') and _fr['c-hall']['built_as'][0]=='town hall',(r.stdout+r.stderr)[-300:])
r=run('none','b-house','The county page names no architect at all, only the owner','--fact','style','unknown')
ok('a fact that cannot be kept stops the command: the look is not recorded either',r.returncode!=0 and 'Nothing was recorded' in (r.stdout+r.stderr),(r.stdout+r.stderr)[-300:])
shutil.rmtree(d)
print(f'{len(fails)} FAILED' if fails else f'arch test: {n[0]} checks passed'); sys.exit(1 if fails else 0)
