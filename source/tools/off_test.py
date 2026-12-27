#!/usr/bin/env python3
"""Taking a place off the map, and calling it back (tools/off.py, the fact "off", tools/build_sites.py).

  python3 tools/off_test.py        (from the workspace)

The owner, December 23, 2026, asked what should happen to the post-war places already on the map: "Take them off, send
me the list", so that he can call any back. So a place is not cut out of its list: it is given the fact "off" with a
reason, the build leaves it out, and its entry, its id and everything recorded about it stay where they are.

What this guards:
- the fact takes one of four reasons (late, modern, notwanted, nearmiss) and nothing else. nearmiss came on December 26, 2026:
  the owner, on a painted concrete place of 1957 to 1986, "ones that don't really fit ... can still go on, but they'll be
  filtered by default". A session may write such a place up and take it off in the same batch;
- tools/off.py take records it for a place on the map, with who asked and why; back takes the fact out of whichever file
  holds it, and says so when the place was never off;
- the build leaves such a place out of the map and writes it to build/off.json, so that the tools that say what is
  already there (start.py) and what is left to add (gaps.py) still know of it;
- the real map, as built in this workspace, shows no place the fact files say is off.
"""
import os,sys,re,json,subprocess,tempfile,shutil,ast
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import factrule as R, lookrule as L
n=bad=0
def ok(what,cond,more=''):
    global n,bad; n+=1
    if not cond: bad+=1; print('FAIL '+what+(('  ['+str(more)[:400]+']') if more!='' else ''))
WHY='The owner, 2026-12-23: a diner of 1953, after the year line'
NEAR='A research session, 2026-12-26: a painted garden wall, old but an odd fit; worth finding'

# ---- the fact ----
ok('"off" is a fact the Atlas keeps','off' in R.KEYS)
ok('it takes late, modern, notwanted or nearmiss, in small letters',[R.clean('off',v) for v in ('late','Modern','NOTWANTED','NearMiss')]==['late','modern','notwanted','nearmiss'] and len(R.OFF)==4,[R.clean('off',v) for v in ('late','Modern','NOTWANTED','NearMiss')])
ok('and nothing else: not yes, not no, not a sentence',[R.clean('off',v) for v in ('yes','no','','built in 1953')]==[None]*4,[R.clean('off',v) for v in ('yes','no','','built in 1953')])
ok('a row says whether its place is off, and why',R.off({'off':('late',WHY)})=='late' and R.off({'kind':('gov','x')})=='' and R.off({})=='' and R.off(None)=='')
ok('a near miss is off the map like the rest, and the rule\'s own words say what one is',R.off({'off':('nearmiss',NEAR)})=='nearmiss' and R.problem('off',('nearmiss',NEAR)) is None and 'nearmiss' in R.KEYS['off'],R.KEYS['off'][:200])
ok('the fact needs a word on who asked and why, like any other',R.problem('off',('late',WHY)) is None and bool(R.problem('off',('late','x'))))
sites=[dict(id='a',name='A Diner',lat=42.1,lon=-73.1,reg='alb'),dict(id='b',name='B Church',lat=42.2,lon=-73.2,reg='alb'),dict(id='c',name='C Arena',lat=42.3,lon=-73.3,reg='alb')]
kept,off=R.split_off(sites,{'a':{'off':('late',WHY)},'b':{'kind':('worship','its name says what it was built as')},'c':{'off':('modern','The owner, 2026-12-23: a concrete arena of 1973')}})
ok('the places that are off are taken out of the map',[s['id'] for s in kept]==['b'],[s['id'] for s in kept])
ok('and kept beside it with the reason and who asked',[(s['id'],s['off']) for s in off]==[('a',['late',WHY]),('c',['modern','The owner, 2026-12-23: a concrete arena of 1973'])] and off[0]['name']=='A Diner' and off[0]['lat']==42.1,off)
ok('a map with nothing off is left as it is',R.split_off(sites,{})==(sites,[]))

# ---- the built site against the place lists (check.py, when it has a built site to look at) ----
# GitHub's check builds the site and then holds it to the lists: every place in a list must be in the site. A place that is off the
# map is in its list and NOT in the site, and that is right (the first pull request with places taken off failed on exactly this).
P=R.built_problems
ok('a site that has every place in the lists is fine',P(['a','b','c'],{'a','b','c','lm-x'},{})==[])
ok('a place in a list and not in the site is still an error',any('b' in l and 'rebuild' in l for l in P(['a','b','c'],{'a','c'},{})),P(['a','b','c'],{'a','c'},{}))
ok('unless it has been taken off the map',P(['a','b','c'],{'a','c'},{'b':'late'})==[],P(['a','b','c'],{'a','c'},{'b':'late'}))
ok('a place that is off and still in the site means the site was not rebuilt',any('b' in l and 'off' in l and 'rebuild' in l for l in P(['a','b','c'],{'a','b','c'},{'b':'late'})),P(['a','b','c'],{'a','b','c'},{'b':'late'}))
ok('a place in the site that is in no list is an error, a thin landmark pin excepted',any('zz' in l for l in P(['a'],{'a','zz','lm-x'},{})) and not any('lm-x' in l for l in P(['a'],{'a','zz','lm-x'},{})))

# ---- the tool, in a scratch copy ----
T=tempfile.mkdtemp(prefix='atlas-off-test-')
try:
    os.makedirs(T+'/tools'); os.makedirs(T+'/build')
    for f in ('off.py','facts.py','factrule.py','lookrule.py','steady.py','kindrule.py'): shutil.copy(os.path.join(HERE,f),T+'/tools/'+f)
    json.dump(sites,open(T+'/build/sites.json','w')); json.dump([],open(T+'/build/off.json','w'))
    open(T+'/tools/facts_aaaa.py','w').write("FACTS={\n 'b':{'kind':('worship', 'its name says what it was built as')},\n}\n")
    run=lambda *a: subprocess.run([sys.executable,T+'/tools/off.py']+list(a),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=dict(os.environ,ATLAS_HELPER='offtest'))
    def rows():
        out={}
        for f in sorted(os.listdir(T+'/tools')):
            if f.startswith('facts_'):
                s=open(T+'/tools/'+f).read(); out[f]=ast.literal_eval(s[s.index('FACTS=')+6:])
        return out
    base=rows()
    o=run('take','no-such-place','late',WHY); ok('a place that is not on the map cannot be taken off',o.returncode!=0 and rows()==base,o.stdout+o.stderr)
    o=run('take','a','because',WHY); ok('nor one with a reason that is not one of the four, and the refusal names them',o.returncode!=0 and rows()==base and 'late' in (o.stdout+o.stderr) and 'nearmiss' in (o.stdout+o.stderr),o.stdout+o.stderr)
    o=run('take','a','late','x'); ok('nor one with no word on who asked and why',o.returncode!=0 and rows()==base,o.stdout+o.stderr)
    o=run('take','a','late',WHY); r=rows(); mine=[f for f in r if f not in base]
    ok('take records the fact in this workspace\'s own file',o.returncode==0 and len(mine)==1 and r[mine[0]]=={'a':{'off':('late',WHY)}},(o.stdout+o.stderr,r))
    ok('and says the map has to be built again to show it','build_sites.py' in o.stdout,o.stdout)
    ok('no other file is touched',r['facts_aaaa.py']==base['facts_aaaa.py'])
    o=run('take','b','notwanted','The owner, 2026-12-23: not what the Atlas is for'); r=rows()
    ok('a place with other facts keeps them',o.returncode==0 and any(x.get('b',{}).get('off',('',))[0]=='notwanted' for x in r.values()) and r['facts_aaaa.py']['b']['kind'][0]=='worship',r)
    o=run('list'); ok('list names what is off, with the reason',o.returncode==0 and 'a' in o.stdout and 'late' in o.stdout and 'notwanted' in o.stdout and '2 place' in o.stdout,o.stdout+o.stderr)
    o=run('take','c','nearmiss',NEAR); r=rows()
    ok('a near miss is taken off with its own reason',o.returncode==0 and any(x.get('c',{}).get('off',('',))[0]=='nearmiss' for x in r.values()),(o.stdout+o.stderr,r))
    o=run('list'); ok('and list names it as one','nearmiss' in o.stdout and '3 place' in o.stdout,o.stdout)
    o=run('back','c','A test: the near miss is called back'); ok('and it comes back like any other',o.returncode==0 and not any('off' in x.get('c',{}) for x in rows().values()),o.stdout+o.stderr)
    # the same place held off by another session's file as well: back clears every one
    open(T+'/tools/facts_zzzz.py','w').write("FACTS={\n 'a':{'off':('late', 'Another session, 2026-12-24: built 1953'), 'style':('Moderne', 'Wikipedia: a Moderne diner')},\n}\n")
    o=run('back','a','The owner, 2026-12-25: he wants the diner back'); r=rows()
    ok('back takes the fact out of every file that holds it',o.returncode==0 and not any('off' in x.get('a',{}) for x in r.values()),(o.stdout+o.stderr,r))
    ok('and leaves the place\'s other facts, and other places, as they were',r['facts_zzzz.py']=={'a':{'style':('Moderne','Wikipedia: a Moderne diner')}} and any(x.get('b',{}).get('off',('',))[0]=='notwanted' for x in r.values()),r)
    ok('a row left with nothing in it is taken out of its file',all(x.get('a')!={} for x in r.values()),r)
    o=run('back','c','The owner: back'); ok('back on a place that is not off says so and changes nothing',o.returncode!=0 and rows()==r,o.stdout+o.stderr)
    for f in rows(): ok('%s is still a list of facts and nothing else'%f,R.file_problems(f,rows()[f],{'a','b','c'})==[],R.file_problems(f,rows()[f],{'a','b','c'}))
    # ---- the tools that say what is already there, and what is left to add ----
    for f in ('nearby.py','gaps.py','dry.py','states.py'): shutil.copy(os.path.join(HERE,f),T+'/tools/'+f)
    S2=[dict(s,town='Nowhere',st='standing',acc='view') for s in sites]
    json.dump(S2[1:],open(T+'/build/sites.json','w')); json.dump([dict(S2[0],off=['late',WHY])],open(T+'/build/off.json','w'))
    o=subprocess.run([sys.executable,T+'/tools/nearby.py','42.1','-73.1','30'],cwd=T,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True); said=o.stdout
    ok('the briefing for an area names a place that was taken off there',o.returncode==0 and 'Taken off the map' in said and 'A Diner' in said,said[:600]+o.stderr[-300:])
    ok('and says not to add it again, and why it went',bool(re.search(r'[Dd]o not add',said)) and '1945' in said,said[:600])
    ok('it is not counted among the places on the map','Already in the Atlas within 30 km: 2' in said,said[:200])
    json.dump(S2[1:2],open(T+'/build/sites.json','w')); json.dump([dict(S2[0],off=['late',WHY]),dict(S2[2],off=['nearmiss',NEAR])],open(T+'/build/off.json','w'))
    o=subprocess.run([sys.executable,T+'/tools/nearby.py','42.1','-73.1','30'],cwd=T,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    ok('the briefing says in words that a near miss is one, and still not to add it again','C Arena' in o.stdout and 'near miss' in o.stdout.lower() and '[off: nearmiss]' not in o.stdout,o.stdout[:700]+o.stderr[-300:])
    json.dump(S2[1:],open(T+'/build/sites.json','w')); json.dump([dict(S2[0],off=['late',WHY])],open(T+'/build/off.json','w'))
    o=subprocess.run([sys.executable,'-c','import sys;sys.path.insert(0,"tools");import gaps;print(sorted(s["id"] for s in gaps.atlas()))'],cwd=T,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    ok('the count of what is left to add takes a place that was taken off as one the Atlas has',o.stdout.strip()=="['a', 'b', 'c']",o.stdout+o.stderr[-300:])
    import dry
    reg=[dict(n='A Diner',k='building',lat=42.1,lon=-73.1,town='Nowhere',county='X',ref='99000001')]
    ok('so its Register listing is not handed out as missing',dry.gaps(reg,S2[1:],None)!=[] and dry.gaps(reg,S2[1:]+[S2[0]],None)==[])
    json.dump(sites,open(T+'/build/sites.json','w')); json.dump([],open(T+'/build/off.json','w'))
    o=run(); ok('with no command it says how many are off and how to use it',o.returncode==0 and '1 place' in o.stdout and 'take' in o.stdout and 'back' in o.stdout,o.stdout+o.stderr)
finally:
    shutil.rmtree(T,ignore_errors=True)

# ---- the real map, as this workspace built it ----
F=R.merge(L.read(os.path.join(W,'tools','facts_*.py'),'FACTS')); want={i for i,row in F.items() if R.off(row)}
if os.path.exists(os.path.join(W,'build','sites.json')):
    S=json.load(open(os.path.join(W,'build','sites.json'),encoding='utf-8')); on={s['id'] for s in S}
    ok('no place the fact files say is off is on the built map',not(want&on),sorted(want&on)[:5])
    of=os.path.join(W,'build','off.json'); O=json.load(open(of,encoding='utf-8')) if os.path.exists(of) else None
    ok('the build writes what is off to build/off.json',O is not None)
    if O is not None:
        ok('every place that is off is there, with its name, its position and the reason',{s['id'] for s in O}==want and all(s.get('name') and isinstance(s.get('lat'),float) and s.get('off') and s['off'][0] in R.OFF for s in O),(len(O),len(want)))
else: ok('(no built map here: run tools/build_sites.py first)',False)
print('off_test.py: %d checks, %d failed'%(n,bad)); sys.exit(1 if bad else 0)
