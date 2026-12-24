#!/usr/bin/env python3
"""Checks for ground claimed by name (tools/choose.py --claim <clone> --region <code> [--county "<County>"]; the rules are in
tools/dry.py). Nothing here asks the network: the command is run in a workspace of its own against a repository made for it.
   python3 tools/claim_test.py      run it after changing how ground is claimed
December 23, 2026: "choose.py can only draw a region at random. It can't claim one by name." A coordinator that hands each of
its threads a county could not have them say so: the draw gave other ground, and a state of one region could be held by one
session at a time. A region can now be claimed by its code, and one county of it by name beside whoever else works there."""
import sys,os,json,shutil,tempfile,subprocess,datetime,time,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import dry
fails=[]; n=[0]
def ok(name,cond,detail=''):
    n[0]+=1; print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:260]+']') if detail!='' else ''))
    if not cond: fails.append(name)
G=lambda name: getattr(dry,name,None)
NOW=datetime.datetime(2026,12,24,3,0,0,tzinfo=datetime.timezone.utc)
# 1. which claims are live
lc=G('live_claims'); ok('the rules can say which claims are live',callable(lc))
LINES=['mo 20261224T010000 aa11','al:barbour 20261224T020000 bb22','ks 20261223T100000 cc33','al:mobile 20261224T021500 dd44','released 20261224T021500 dd44',
       'dry mo:cass 20261220T100000 aa11 3 nothing_left','skip al:84000682 20261224T020000 bb22 gone pulled_down','wet mo:cass 20261221T100000 owner']
if callable(lc):
    L=lc(LINES,NOW)
    ok('a claim on a region and a claim on one county of a state are both live',set(L)=={'mo','al:barbour'},sorted(L))
    ok('a claim given up, one older than eight hours, and the lines that are no claims at all are not',not any(k in L for k in ('ks','al:mobile','dry','skip','wet','released','mo:cass')),sorted(L))
    ok('each says when it was made and by which session','20261224T020000' in L['al:barbour'][0] and 'bb22' in L['al:barbour'][0],L.get('al:barbour'))
    ok('a claim stamped a little ahead of this machine\'s clock is live: two sessions\' clocks are never quite the same',set(lc(['al 20261224T030020 ee55'],NOW))=={'al'},lc(['al 20261224T030020 ee55'],NOW))
else:
    for x in ('a claim on a region and a claim on one county of a state are both live','a claim given up, one older than eight hours, and the lines that are no claims at all are not','each says when it was made and by which session','a claim stamped a little ahead of this machine\'s clock is live: two sessions\' clocks are never quite the same'): ok(x,False)
# 2. what a claim made by name may take
cn=G('claim_by_name'); ok('the rules can weigh a claim made by name',callable(cn))
REGS={'al':('Alabama','Alabama','al'),'mo':('Missouri','Missouri','mo'),'alb':('Albany and the Capital District','New York','ny'),'adk':('Adirondacks','New York','ny')}
TK={'mo':['claimed 20261224T010000 (aa11)'],'al:barbour':['claimed 20261224T020000 (bb22)'],'adk':['open pull request #2801']}
if callable(cn):
    ok('a free region is taken by its code',cn(REGS,TK,'al',None,None)==('al',None),cn(REGS,TK,'al',None,None))
    g,why=cn(REGS,TK,'mo',None,None); ok('a region somebody holds is refused, with who holds it and the way to work beside them',g is None and 'aa11' in why and '--county' in why,why)
    g,why=cn(REGS,TK,'adk',None,None); ok('so is one named in an open pull request',g is None and '#2801' in why,why)
    g,why=cn(REGS,TK,'zz',None,None); ok('a code no region has is refused',g is None and 'zz' in why,why)
    g,why=cn(REGS,TK,'ny',None,None); ok('a state of several regions is not a region: its regions are named',g is None and 'alb' in why and 'adk' in why,why)
    ok('one county is claimed as state:county, whatever the capitals and with or without the word County',cn(REGS,TK,'al','Mobile',['Barbour','Mobile','St. Clair'])==('al:mobile',None) and cn(REGS,TK,'al','st. clair county',['Barbour','Mobile','St. Clair'])[0]=='al:st.clair',(cn(REGS,TK,'al','Mobile',['Barbour','Mobile']),cn(REGS,TK,'al','st. clair county',['Barbour','Mobile','St. Clair'])))
    g,why=cn(REGS,TK,'al','Barbour',['Barbour','Mobile']); ok('a county somebody holds is refused, with who holds it',g is None and 'bb22' in why,why)
    ok('a county may be claimed in a state whose region somebody holds: that is what naming a county is for',cn(REGS,TK,'mo','Pettis',['Pettis','Cass'])==('mo:pettis',None),cn(REGS,TK,'mo','Pettis',['Pettis','Cass']))
    g,why=cn(REGS,TK,'al','Barbor',['Barbour','Mobile','Baldwin']); ok('a county the Register does not know there is refused, and the near names are offered',g is None and 'Barbour' in why,why)
    ok('where the Register\'s list cannot be had, the county is taken on the session\'s word',cn(REGS,TK,'al','Barbour County',None)[0] is None and cn(REGS,{},'al','Henry',None)==('al:henry',None),cn(REGS,{},'al','Henry',None))
else:
    for x in ('a free region is taken by its code','a region somebody holds is refused, with who holds it and the way to work beside them','so is one named in an open pull request','a code no region has is refused','a state of several regions is not a region: its regions are named','one county is claimed as state:county, whatever the capitals and with or without the word County','a county somebody holds is refused, with who holds it','a county may be claimed in a state whose region somebody holds: that is what naming a county is for','a county the Register does not know there is refused, and the near names are offered','where the Register\'s list cannot be had, the county is taken on the session\'s word'): ok(x,False)
# 3. the command, in a workspace of its own
def workspace():
    w=tempfile.mkdtemp(prefix='atlas-claimws-'); os.makedirs(os.path.join(w,'tools')); os.makedirs(os.path.join(w,'build')); os.makedirs(os.path.join(w,'cache','nrhp')); os.makedirs(os.path.join(w,'bin'))
    for x in ('choose.py','dry.py','states.py','steady.py','claims_pr.py','gaps.py','safe_data.py'):
        if os.path.exists(os.path.join(HERE,x)): shutil.copy(os.path.join(HERE,x),os.path.join(w,'tools',x))
    json.dump([dict(id='a-place',name='A place',reg='al',lat=30.0,lon=-85.0,cat='house',st='standing')],open(os.path.join(w,'build','sites.json'),'w'))
    reg=[dict(ref='9%07d'%(100*ci+k),n='%s House %d'%(c,k),k='building',town=c+'ville',county=c,lat=31.5+ci+0.01*k,lon=-86.0-ci) for ci,c in enumerate(('Barbour','Mobile')) for k in range(9)]
    json.dump(reg,open(os.path.join(w,'cache','nrhp','al.json'),'w'))
    gh=os.path.join(w,'bin','gh'); open(gh,'w').write('#!/bin/sh\necho "[]"\n'); os.chmod(gh,0o755)      # the open pull requests: none, and nothing asked of GitHub
    return w
def repo(refuse=False,lines=()):
    b=tempfile.mkdtemp(prefix='atlas-claimbare-'); c=tempfile.mkdtemp(prefix='atlas-claimclone-'); q=dict(capture_output=True,text=True)
    subprocess.run(['git','init','-q','--bare',b],**q); subprocess.run(['git','init','-q',c],**q); subprocess.run(['git','-C',c,'remote','add','origin',b],**q)
    if lines:
        open(os.path.join(c,'claims.txt'),'w').write('\n'.join(lines)+'\n')
        for a in (['add','claims.txt'],['-c','user.name=t','-c','user.email=nobody','commit','-q','-m','claims'],['push','-q','origin','HEAD:refs/heads/claims']): subprocess.run(['git','-C',c]+a,**q)
    if refuse:
        h=os.path.join(b,'hooks','pre-receive'); open(h,'w').write('#!/bin/sh\necho "this session may not push to that branch" >&2\nexit 1\n'); os.chmod(h,0o755)
    return b,c
def run(w,*a):
    t=time.time(); r=subprocess.run([sys.executable,os.path.join(w,'tools','choose.py')]+list(a),capture_output=True,text=True,timeout=180,env=dict(os.environ,GIT_TERMINAL_PROMPT='0',PATH=os.path.join(w,'bin')+os.pathsep+os.environ.get('PATH','')))
    return r.returncode,r.stdout+r.stderr,time.time()-t
claims=lambda b: subprocess.run(['git','--git-dir',b,'show','claims:claims.txt'],capture_output=True,text=True).stdout
stamp=lambda d=0: (datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=d)).strftime('%Y%m%dT%H%M%S')
# a county by name
w=workspace(); b,c=repo(); code,out,took=run(w,'--claim',c,'--region','al','--county','Barbour')
ok('a county is claimed by name: the command says so and the claims branch holds one line for it',code==0 and 'CLAIMED BY NAME' in out and 'Barbour County' in out and re.search(r'^al:barbour \d{8}T\d{6} [0-9a-f]{4}$',claims(b),re.M) is not None,(code,out[-300:],claims(b)))
ok('it says how many listings are left there and how to see them',re.search(r'9 (National Register )?listing',out) is not None and 'tools/gaps.py al "Barbour"' in out,out[-500:])
ok('the workspace remembers the claim, so it can be given up or the county left',os.path.exists(os.path.join(w,'.claim')) and open(os.path.join(w,'.claim')).read().split()[0]=='al',os.listdir(w))
code2,out2,_=run(w,'--release',c)
ok('and giving it up frees the county',code2==0 and 'released' in claims(b),(out2[-120:],claims(b)))
# a second session, the same county
w2=workspace(); b2,c2=repo(lines=['al:barbour %s bb22'%stamp(1)]); code,out,_=run(w2,'--claim',c2,'--region','al','--county','Barbour')
ok('a county another session holds is refused and nothing is written',code!=0 and 'bb22' in out and claims(b2).count('\n')==1 and not os.path.exists(os.path.join(w2,'.claim')),(code,out[-200:],claims(b2)))
code,out,_=run(w2,'--claim',c2,'--region','al','--county','Mobile')
ok('the next county of the same state is free to the second session',code==0 and 'al:mobile' in claims(b2),(code,out[-200:]))
# a region by name
w3=workspace(); b3,c3=repo(); code,out,_=run(w3,'--claim',c3,'--region','al')
ok('a region is claimed by its code with no draw, and the counties with enough left are named as after a draw',code==0 and 'CLAIMED BY NAME' in out and re.search(r'^al \d{8}T\d{6} [0-9a-f]{4}$',claims(b3),re.M) is not None and 'WHAT IS LEFT' in out and 'Barbour' in out,(code,out[-400:]))
w4=workspace(); b4,c4=repo(lines=['al %s aa11'%stamp(1)]); code,out,_=run(w4,'--claim',c4,'--region','al')
ok('a region another session holds is refused',code!=0 and 'aa11' in out and '--county' in out,(code,out[-200:]))
# a draw beside a county held by name
w5=workspace(); b5,c5=repo(lines=['al:barbour %s bb22'%stamp(1)]); code,out,_=run(w5,'--claim',c5,'--state','al')
take=[l for l in out.split('\n') if 'Counties to take' in l or 'Nearest counties' in l]
ok('a session that draws the state is not sent to the county held by name, and is told it is held',code==0 and take and 'Barbour' not in take[0] and 'Mobile' in take[0] and re.search(r'(?i)held.*Barbour',out) is not None,(take,out[-300:]))
# a session that may not push there
w6=workspace(); b6,c6=repo(refuse=True); code,out,took=run(w6,'--claim',c6,'--region','al','--county','Barbour')
ok('a session that may not push to the claims branch still gets its ground and its briefing, and is told nobody else can see the claim',code==0 and 'CLAIMED BY NAME' in out and 'tools/gaps.py al "Barbour"' in out and re.search(r'(?i)could not be (recorded|pushed)',out) is not None,(code,out[-400:]))
ok('and the refusal is not tried over and over',took<8,round(took,1))
print('%d FAILED'%len(fails) if fails else 'claim test: %d checks passed'%n[0]); sys.exit(1 if fails else 0)
