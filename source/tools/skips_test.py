#!/usr/bin/env python3
"""Checks for Register listings set aside (tools/choose.py --skip; the rules are in tools/dry.py). Nothing here asks the network.
   python3 tools/skips_test.py      run it after changing how a skipped listing is recorded or read
December 23, 2026: "choose.py --skip pushes to the claims branch, which project threads may not push to." A session whose
push was refused lost the record, and the next session read about the same demolished building again. A skip is now written
to the session's own tools/skip_<four letters>.py, a data-only list that goes out with its pull request, and is pushed to the
claims branch as well when the session may push there."""
import sys,os,json,shutil,tempfile,subprocess,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import dry
fails=[]; n=[0]
def ok(name,cond,detail=''):
    n[0]+=1; print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:240]+']') if detail!='' else ''))
    if not cond: fails.append(name)
G=lambda name: getattr(dry,name,None)
NOW=datetime.datetime(2026,12,24,3,0,0,tzinfo=datetime.timezone.utc)
# 1. what a row may be
rp=G('skip_problem')
ok('the rules know what a row of a skip file may be',callable(rp))
if callable(rp):
    good=('nosource','20261224T030000','The form would not open at the Park Service or the state; Living Places has no text')
    ok('a state, a reference number, one of the four reasons, a time and a why make a row',rp('al:84000682',good)=='',rp('al:84000682',good))
    bad=[('84000682',good),('al:8400',good),('alabama:84000682',good),('al:84000682',('demolished',)+good[1:]),('al:84000682',(good[0],'yesterday',good[2])),('al:84000682',(good[0],good[1],'')),('al:84000682',good[:2]),('al:84000682','nosource')]
    ok('a key that is not state:number, a reason that is not one of the four, a time that is no time and a missing why are each named',all(rp(k,v) for k,v in bad),[k for k,v in bad if not rp(k,v)])
else:
    for x in ('a state, a reference number, one of the four reasons, a time and a why make a row','a key that is not state:number, a reason that is not one of the four, a time that is no time and a missing why are each named'): ok(x,False)
# 2. writing and reading a session's own file
ws,rd,sf=G('write_skip'),G('read_skips'),G('skipped_files')
ok('the rules can write a skip to a file and read the files back',callable(ws) and callable(rd) and callable(sf))
d=tempfile.mkdtemp(prefix='atlas-skip-')
if callable(ws) and callable(rd) and callable(sf):
    f=os.path.join(d,'skip_abcd.py')
    ws(f,'al:84000682',('nosource','20261224T030000','The form would not open; it has "quotes" and an apostrophe\'s mark'))
    ws(f,'al:76000345',('gone','20261224T030500','Demolished 1998, says the state register'))
    ws(os.path.join(d,'skip_wxyz.py'),'mo:01000123',('onatlas','20251101T120000','fox-theater-st-louis'))
    R=rd(d)
    ok('two skips written to one file are both there, and another session\'s file is read beside it',set(R)=={'al:84000682','al:76000345','mo:01000123'} and R['al:76000345'][0]=='gone',sorted(R))
    ok('a why with quotes in it comes back as it was written',R.get('al:84000682',('','',''))[2].endswith('apostrophe\'s mark'),R.get('al:84000682'))
    import safe_data
    okf=[safe_data.problems(os.path.join(d,x)) if hasattr(safe_data,'problems') else None for x in ('skip_abcd.py','skip_wxyz.py')]
    src=open(f,encoding='utf-8').read()
    ok('the file is a data-only list: a comment that says what it is, one name, no import',src.startswith('#') and 'SKIP={' in src and 'import' not in src,src[:160])
    S=sf(d,NOW)
    ok('read for the count, a skip says its reason and why',S.get('al:84000682','').startswith('nosource ') and S.get('al:76000345','').startswith('gone '),S)
    ok('a skip is good for a year: one of thirteen months ago is not counted',('mo:01000123' in sf(d,datetime.datetime(2026,10,1,tzinfo=datetime.timezone.utc))) and ('mo:01000123' not in S),sorted(S))
    open(os.path.join(d,'skip_bad1.py'),'w').write('SKIP={"al:1":("nosource","x","y")}\n'); open(os.path.join(d,'skip_bad2.py'),'w').write('this is not python (\n')
    ok('a file that cannot be read, or a row that is wrong, costs the count nothing',set(sf(d,NOW))==set(S),sorted(sf(d,NOW)))
    os.remove(os.path.join(d,'skip_bad1.py')); os.remove(os.path.join(d,'skip_bad2.py'))
else:
    for x in ('two skips written to one file are both there, and another session\'s file is read beside it','a why with quotes in it comes back as it was written','the file is a data-only list: a comment that says what it is, one name, no import','read for the count, a skip says its reason and why','a skip is good for a year: one of thirteen months ago is not counted','a file that cannot be read, or a row that is wrong, costs the count nothing'): ok(x,False)
# 3. the count of what is left takes both: the claims branch's lines and the files
import gaps
sk=getattr(gaps,'set_aside',None)
ok('the count of what is left can be told which listings are set aside, from both places',callable(sk))
if callable(sk) and callable(ws):
    lines=['skip al:11111111 20261220T100000 ab12 gone pulled_down_in_1970','skip mo:22222222 20261220T100000 ab12 nosource nothing','al 20261224T020000 cd34']
    got=sk('al',lines,d,NOW)
    ok('for Alabama: the one on the claims branch and the two in the files, and none of Missouri\'s',got=={'11111111','84000682','76000345'},sorted(got))
else: ok('for Alabama: the one on the claims branch and the two in the files, and none of Missouri\'s',False)
# 4. safe_data reads the new family, and check.py reads its rows
import safe_data
sd=open(os.path.join(HERE,'safe_data.py'),encoding='utf-8').read(); ck=open(os.path.join(HERE,'check.py'),encoding='utf-8').read()
ok('skip files are among the lists read as data before anything runs them',"'skip_*.py'" in sd)
ok('and check.py refuses a skip file with a wrong row','skip_*.py' in ck and 'skip_problem' in ck)
# 5. the command itself, in a workspace of its own, against a repository that refuses the push and one that takes it
def workspace():
    w=tempfile.mkdtemp(prefix='atlas-skipws-'); os.makedirs(os.path.join(w,'tools')); os.makedirs(os.path.join(w,'build'))
    for x in ('choose.py','dry.py','states.py','steady.py','claims_pr.py','gaps.py','safe_data.py'):
        if os.path.exists(os.path.join(HERE,x)): shutil.copy(os.path.join(HERE,x),os.path.join(w,'tools',x))
    json.dump([dict(id='a-place',name='A place',reg='al',lat=32.4,lon=-86.4,cat='house',st='standing')],open(os.path.join(w,'build','sites.json'),'w'))
    return w
def repo(refuse):
    b=tempfile.mkdtemp(prefix='atlas-skipbare-'); c=tempfile.mkdtemp(prefix='atlas-skipclone-')
    q=dict(capture_output=True,text=True)
    subprocess.run(['git','init','-q','--bare',b],**q); subprocess.run(['git','init','-q',c],**q); subprocess.run(['git','-C',c,'remote','add','origin',b],**q)
    if refuse:
        h=os.path.join(b,'hooks','pre-receive'); open(h,'w').write('#!/bin/sh\necho "this session may not push to that branch" >&2\nexit 1\n'); os.chmod(h,0o755)
    return b,c
import time
for refuse in (True,False):
    w=workspace(); b,c=repo(refuse); t=time.time()
    r=subprocess.run([sys.executable,os.path.join(w,'tools','choose.py'),'--skip',c,'al','84000682','nosource','The form would not open anywhere'],capture_output=True,text=True,timeout=120,env=dict(os.environ,GIT_TERMINAL_PROMPT='0'))
    took=time.time()-t; out=r.stdout+r.stderr; files=[x for x in os.listdir(os.path.join(w,'tools')) if x.startswith('skip_')]
    R=rd(os.path.join(w,'tools')) if callable(rd) else {}
    if refuse:
        ok('a session that may not push to the claims branch still has its skip on record: in its own file',r.returncode==0 and len(files)==1 and R.get('al:84000682',('',))[0]=='nosource',(r.returncode,files,out[-300:]))
        ok('it is told where the record is, that it goes out with the pull request, and that the push was refused',files and files[0] in out and 'pull request' in out and ('could not' in out or 'refused' in out),out[-400:])
        ok('and a refusal is not tried five times over',took<12,round(took,1))
    else:
        log=subprocess.run(['git','--git-dir',b,'show','claims:claims.txt'],capture_output=True,text=True).stdout
        ok('a session that may push has it in both places: its own file and the claims branch',r.returncode==0 and len(files)==1 and 'skip al:84000682' in log and R.get('al:84000682',('',))[0]=='nosource',(r.returncode,files,log[:120],out[-300:]))
    ok('the session\'s count of skips goes up either way',os.path.exists(os.path.join(w,'.skips')) and open(os.path.join(w,'.skips')).read().strip()=='1',os.listdir(w))
print('%d FAILED'%len(fails) if fails else 'skip test: %d checks passed'%n[0]); sys.exit(1 if fails else 0)
