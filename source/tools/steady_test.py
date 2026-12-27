#!/usr/bin/env python3
"""Checks for tools/steady.py: the small things that keep sessions and helpers working side by side in one workspace from
tripping over each other (the sanatorium pass, December 8, 2026: three research helpers in one workspace all wrote one
built_ file and one facts_ file; a tool reading build/sites.json while another build was writing it died on half a file;
a build died when a place list was moved while it read the folder; pincheck.py -h was read as a place id).
   python3 tools/steady_test.py        (from the workspace; it writes only in a temporary folder)"""
import sys,os,re,json,tempfile,subprocess,threading
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)+']') if detail!='' else ''))
    if not cond: fails.append(name)
import steady
T=tempfile.mkdtemp(); kf=os.path.join(T,'.built_key')
def key(helper=None):
    if helper is None: os.environ.pop('ATLAS_HELPER',None)
    else: os.environ['ATLAS_HELPER']=helper
    try: return steady.key(kf)
    finally: os.environ.pop('ATLAS_HELPER',None)

# 0. Letters are drawn by lot, and with a few thousand answer files on main a new draw now and then met letters in use ("ctybrooks" drew
#    ehtr, which facts_ehtr.py on main already carried, December 26, 2026): two sessions then write one file. A draw skips letters that
#    any list in tools/ carries.
_W=tempfile.mkdtemp(); os.makedirs(os.path.join(_W,'tools'))
_all=[a+b+c+d for a in 'ab' for b in 'ab' for c in 'ab' for d in 'ab']
for _i,_k in enumerate(_all[:-1]): open(os.path.join(_W,'tools',('facts_%s.py','built_%s.py','data_ny_%s.py','bricks_%s.py')[_i%4]%_k),'w').close()
ok('the letters the lists in tools/ already carry are known, a batch list\'s among them',callable(getattr(steady,'taken',None)) and steady.taken(_W)==set(_all[:-1]),sorted(getattr(steady,'taken',lambda r:set())(_W))[:6])
_L=steady.LETTERS; steady.LETTERS='ab'
try: _got={steady.shared(os.path.join(_W,'tools','.built_key'+str(_n)),'h%d'%_n)[0] for _n in range(12)}
finally: steady.LETTERS=_L
ok('a draw never lands on letters a list already carries',_got=={'bbbb'},_got)
open(os.path.join(_W,'tools','facts_bbbb.py'),'w').close(); steady.LETTERS='ab'
try: _k=steady.shared(os.path.join(_W,'tools','.built_keyz'),'hz')[0]
finally: steady.LETTERS=_L
ok('with every combination in use it still draws, and does not wait for ever',len(_k)==4 and set(_k)<=set('ab'),_k)
import shutil as _sh; _sh.rmtree(_W,ignore_errors=True)
# 1. a workspace's own four letters, as before
k=key()
ok('a workspace gets four letters of its own, kept in the key file',len(k)==4 and k.isalpha() and k.islower() and open(kf).read().strip()==k,k)
ok('asked again, the same letters',key()==k)
# 1a. the first time, the tool says the letters are the workspace's own and the file keeps its name (helpers renamed built_zpxd.py
#     by hand to match their batch, December 2026); after that it says nothing
import io as _io,contextlib as _cl
_kf=os.path.join(T,'.archs_key'); _e=_io.StringIO()
with _cl.redirect_stderr(_e): _k1=steady.key(_kf)
_first=_e.getvalue(); _e=_io.StringIO()
with _cl.redirect_stderr(_e): steady.key(_kf)
ok('the first time letters are drawn the tool says they need not match the batch and the file is not to be renamed',_k1 in _first and 'need not match' in _first and 'rename' in _first,_first[:200])
ok('and it says nothing the next time',_e.getvalue()=='',_e.getvalue()[:80])
# 2. a helper named in ATLAS_HELPER has letters of its own, and they stay its own
a=key('h1'); b=key('h2')
ok('two helpers in one workspace get different letters, and neither gets the workspace\'s',len({k,a,b})==3,[k,a,b])
ok('a helper asked again gets its own letters again',key('h1')==a and key('h2')==b)
ok('the workspace\'s own letters are untouched by the helpers',key()==k and open(kf).read().strip()==k)
ok('a helper\'s key file sits beside the workspace\'s and begins with a dot, so a resync keeps it',os.path.exists(kf+'.h1') and os.path.basename(kf+'.h1').startswith('.'))
for bad in ('Has Space','../x','UPPER','a'*13,'h_1'):
    try: key(bad); ok('a helper name like %r is refused'%bad,False)
    except SystemExit as e: ok('a helper name like %r is refused, with words'%bad,'ATLAS_HELPER' in str(e))
# 3. many at once asking for a key that does not exist yet all get the same one
kf2=os.path.join(T,'.facts_key'); got=[]
ts=[threading.Thread(target=lambda: got.append(steady.key(kf2))) for _ in range(24)]
[t.start() for t in ts]; [t.join() for t in ts]
ok('two dozen asking at once for a new key all get the same letters',len(set(got))==1 and len(got)==24,set(got))

# 3a. one workspace, one set of letters (the rocks and caves pass, December 23, 2026: facts.py kept its letters in .factskey in the
#     workspace's root and built.py in tools/.built_key; a session that set one by hand found the other tool writing a file with
#     other letters). A tool with no key file of its own now takes the workspace's letters; one that has its own keeps them.
W2=tempfile.mkdtemp(); os.makedirs(os.path.join(W2,'tools'))
f1=os.path.join(W2,'.factskey'); f2=os.path.join(W2,'tools','.built_key'); f3=os.path.join(W2,'tools','.archs_key')
with _cl.redirect_stderr(_io.StringIO()): k1=steady.key(f1); k2=steady.key(f2); k3=steady.key(f3)
ok('the second and third tool to ask in a workspace get the letters the first one drew',k1==k2==k3 and len(k1)==4,[k1,k2,k3])
ok('the workspace\'s letters are kept in .atlaskey in its root, where a fresh setup of tools/ does not clear them',os.path.exists(os.path.join(W2,'.atlaskey')) and open(os.path.join(W2,'.atlaskey')).read().strip()==k1)
os.remove(f2); os.remove(f3)      # what setup.sh does to tools/
with _cl.redirect_stderr(_io.StringIO()): ok('after tools/ is wiped a tool asks again and gets the same letters, not new ones',steady.key(f2)==k1)
W3=tempfile.mkdtemp(); os.makedirs(os.path.join(W3,'tools')); open(os.path.join(W3,'.factskey'),'w').write('rkil')
with _cl.redirect_stderr(_io.StringIO()): k4=steady.key(os.path.join(W3,'tools','.built_key')); k5=steady.key(os.path.join(W3,'.brickkey'))
ok('letters set by hand in one key file are the letters every other tool in the workspace then uses',k4=='rkil' and k5=='rkil',[k4,k5])
W4=tempfile.mkdtemp(); os.makedirs(os.path.join(W4,'tools')); open(os.path.join(W4,'.factskey'),'w').write('aaaa'); open(os.path.join(W4,'tools','.built_key'),'w').write('bbbb')
with _cl.redirect_stderr(_io.StringIO()): ok('a tool that already has a key file of its own keeps its letters: no file changes its name in the middle of a session',steady.key(os.path.join(W4,'.factskey'))=='aaaa' and steady.key(os.path.join(W4,'tools','.built_key'))=='bbbb')
W5=tempfile.mkdtemp(); os.makedirs(os.path.join(W5,'tools')); open(os.path.join(W5,'.factskey'),'w').write('not letters')
with _cl.redirect_stderr(_io.StringIO()): k6=steady.key(os.path.join(W5,'tools','.built_key'))
ok('a key file that does not hold four letters or digits is not taken for the workspace\'s letters',k6!='not letters' and bool(re.fullmatch(r'[a-z0-9]{4}',k6)),k6)
os.environ['ATLAS_HELPER']='h7'
try:
    with _cl.redirect_stderr(_io.StringIO()): h1=steady.key(f1); h2=steady.key(f2)
finally: os.environ.pop('ATLAS_HELPER',None)
ok('a helper\'s tools share the helper\'s own letters, and not the workspace\'s',h1==h2 and h1!=k1,[h1,h2,k1])

# 4. a file written whole or not at all: a reader never sees half of it
p=os.path.join(T,'sites.json'); steady.dump([{'id':'first'}],p,indent=1)
big=[{'id':'place-%d'%i,'story':'x'*400} for i in range(20000)]; seen=[]; stop=[]
def reader():
    while not stop:
        try: seen.append(len(json.load(open(p,encoding='utf-8'))))
        except Exception as e: seen.append(repr(e)[:60])
r=threading.Thread(target=reader); r.start()
for i in range(6): steady.dump(big if i%2==0 else [{'id':'first'}],p,indent=1,ensure_ascii=False)
stop.append(1); r.join()
ok('a reader during six rewrites of a large file only ever reads a whole file',len(seen)>0 and all(x in (1,20000) for x in seen),sorted(set(map(str,seen)))[:4])
ok('nothing is left behind beside the file',sorted(os.listdir(T))==sorted(set(os.listdir(T))) and not [f for f in os.listdir(T) if 'sites.json' in f and f!='sites.json'],os.listdir(T))
ok('what is written is what json.dump would write',open(p,encoding='utf-8').read()==json.dumps([{'id':'first'}],indent=1,ensure_ascii=False))

# 5. a list that went missing while the build read the folder is told apart from a real fault
try: open(os.path.join(T,'tools','data_gone_abcd.py'))
except FileNotFoundError as e: ok('a place list that is no longer there counts as moved away',steady.vanished(e))
try: __import__('facts_gone_wxyz')
except ModuleNotFoundError as e: ok('a facts list that cannot be imported any more counts as moved away',steady.vanished(e))
try: __import__('requestz_not_a_list')
except ModuleNotFoundError as e: ok('a missing library does not',not steady.vanished(e))
try: open(os.path.join(T,'src','normals.json'))
except FileNotFoundError as e: ok('a missing file that is not a list does not',not steady.vanished(e))
ok('nor does any other fault',not steady.vanished(ValueError('data_x.py is wrong')))

# 6. the tools that keep a key file ask steady.py for it, so a helper's name works in every one of them
for f in ('built','facts','archs','stones','legos','leadq','brick','hours','photo_find'):
    s=open(os.path.join(HERE,f+'.py'),encoding='utf-8').read()
    ok(f+'.py takes its letters from steady.key()','steady.key(' in s and "SystemRandom().choice('abcdefghjkmnpqrstvwxyz')" not in s)
s=open(os.path.join(HERE,'build_sites.py'),encoding='utf-8').read()
ok('build_sites.py writes sites.json and alias.json whole',"open('build/sites.json','w')" not in s and "open('build/alias.json','w')" not in s and s.count('steady.dump(')>=2)

# 7. pincheck.py -h prints how to use it and looks nothing up
W=os.path.dirname(HERE)
for flag in ('-h','--help'):
    r=subprocess.run([sys.executable,os.path.join(HERE,'pincheck.py'),flag],cwd=W,capture_output=True,text=True,timeout=60)
    ok('pincheck.py %s prints its help and stops'%flag,r.returncode==0 and 'Contact sheets' in r.stdout and '--lidar' in r.stdout and 'unknown id' not in (r.stdout+r.stderr),(r.stdout+r.stderr)[:80])
# 7a. the same for two more tools a session asks for help (December 23, 2026): unchecked.py --help went off to list every waiting
#     pull request and ran past two minutes, and page.py --help was fetched as a web address
for tool,word in (('unchecked.py','--sample'),('page.py','--all')):
    for flag in ('-h','--help'):
        try:
            r=subprocess.run([sys.executable,os.path.join(HERE,tool),flag],cwd=W,capture_output=True,text=True,timeout=20,env=dict(os.environ,PATH='/nonexistent'))      # no gh, no network tool on the path: help needs neither
            ok('%s %s prints its help and stops'%(tool,flag),r.returncode==0 and word in r.stdout and 'ERROR' not in r.stdout and 'gh could not' not in (r.stdout+r.stderr),(r.stdout+r.stderr)[:120])
        except subprocess.TimeoutExpired: ok('%s %s prints its help and stops'%(tool,flag),False,'still running after 20 seconds')
# 8. pincheck.py takes ids with commas as well as spaces, and two sets of ids never write the same sheet (the iron furnace
#    passes, December 2026: "a comma list gives unknown id"; "parallel sessions write the same sheet name and overwrite each other")
import json as _json
_S=_json.load(open(os.path.join(W,'build','sites.json'),encoding='utf-8')) if os.path.exists(os.path.join(W,'build','sites.json')) else []
if len(_S)>=4:
    a_,b_,c_,d_=[x['id'] for x in _S[:4]]
    def dry(*args):
        r=subprocess.run([sys.executable,os.path.join(HERE,'pincheck.py'),'--dry']+list(args),cwd=W,capture_output=True,text=True,timeout=60); return r.returncode,(r.stdout+r.stderr)
    rc1,o1=dry(a_,b_); rc2,o2=dry(a_+','+b_); rc3,o3=dry('--ids',a_+', '+b_); rc4,o4=dry(c_,d_)
    sheet=lambda o: (re.findall(r'research/pincheck_\S+\.jpg',o) or [''])[0]
    ok('--dry says which places and which sheet, and fetches nothing',rc1==0 and a_ in o1 and b_ in o1 and sheet(o1)!='',o1[:160])
    ok('ids joined by commas are the same places as ids apart',rc2==0 and rc3==0 and sheet(o2)==sheet(o1)==sheet(o3) and 'unknown id' not in o2+o3,(o2+o3)[:160])
    ok('another set of ids writes another sheet',rc4==0 and sheet(o4)!='' and sheet(o4)!=sheet(o1),[sheet(o1),sheet(o4)])
    rc6,o6=dry(a_+'@42.6500,-73.7500',b_)
    ok('a place drawn at another point (id@lat,lon) keeps its comma',rc6==0 and a_+'@42.6500,-73.7500' in o6 and 'unknown id' not in o6,o6[:160])
    rc5,o5=dry(a_+',no-such-place-zz')
    ok('an id that is not a place is still named as unknown',rc5!=0 and 'no-such-place-zz' in o5,o5[:120])
else: ok('pincheck --dry (needs the workspace build)',False,'no build/sites.json at '+W)
print('%d FAILED'%len(fails) if fails else 'steady test passed'); sys.exit(1 if fails else 0)
