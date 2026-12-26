#!/usr/bin/env python3
"""Facts kept about a place and (mostly) not shown yet (tools/factrule.py, tools/facts.py).
   python3 tools/fact_test.py        run it after changing factrule.py or facts.py
(Not facts_test.py: a file named facts_<something>.py is taken for a list of facts, by the vetting and by publish.sh.)
The owner, December 5, 2026: wall material, style and use "definitely"; fires ("I'd add fires as a feature"); Masonic
involvement ("a good marker"); for a lost place the year and how; cost and size as raw numbers, the arithmetic later.
"If there's anything ... that could be recorded that maybe we don't want to add as features that is in the data"."""
import sys,os,json,shutil,subprocess,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import factrule as R
fails=[]; N=0
def ok(name,cond,extra=''):
    global N; N+=1
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:200]+']') if extra!='' else ''))
    if not cond: fails.append(name)
H='the Register form, section 7: "a two-storey limestone block"'
P=lambda k,v,h=H: R.problem(k,(v,h))

ok('the keys',set(R.KEYS)=={'material','style','built_as','now','fire','laid_by','masonic','lost','cost','floors','height','bricks','workers','trail','trail_len','trail_way','trail_gain','trail_look','kind','off','stars'},sorted(R.KEYS))      # 'off': a place taken off the map (tools/off.py, tools/off_test.py; December 23, 2026)
ok('every fact says how it is known',P('material','limestone') is None and P('material','limestone','seen') is not None and R.problem('material','limestone') is not None)
ok('a key nobody knows is refused',P('colour','red') is not None)

# wall material: from a list, so that "lime stone", "Limestone" and "limestone ashlar" are one thing
ok('material: one or several from the list',P('material','limestone') is None and P('material','brick; brownstone') is None and P('material','wood') is None)
ok('material: written as the list has it, whatever the capitals or spaces',R.clean('material',' Limestone;  Brick ')=='limestone; brick' and R.clean('material','cast iron')=='cast iron')
ok('material: a word that is not on the list is refused, and the list is named',P('material','masonry') is not None and 'limestone' in P('material','masonry') and P('material','limestone; nice') is not None)
ok('material: "stone" is there for a source that does not say which',P('material','stone') is None)
# (December 22, 2026: a research pass found these refused, with nothing to say what to write instead)
ok('material: "terra cotta" in two words is terracotta, and wood shingles are wood',R.clean('material','Terra Cotta; brick')=='terracotta; brick' and R.clean('material','wood shingle')=='wood' and R.clean('material','wood shingles; wood')=='wood')
ok('material: bluestone and metal are materials',P('material','bluestone') is None and P('material','metal') is None)
ok('a how that is too short says so, with its length: a bare "Wikipedia" used to be told only to "say how it is known"',all(w in str(P('material','limestone','Wikipedia')) for w in ('too short','9 ','Wikipedia')),P('material','limestone','Wikipedia'))
ok('material: the same one twice is one',R.clean('material','brick; Brick; granite')=='brick; granite')

# style and use: the source's words, short
ok('style: as the source names it, several with a semicolon',P('style','Greek Revival') is None and P('style','Second Empire; Italianate') is None and R.clean('style','  Greek   Revival ')=='Greek Revival')
ok('style: not a sentence, and not "unknown"',P('style','x'*81) is not None and P('style','unknown') is not None and P('style','') is not None)
ok('built as, and now: a few words',P('built_as','county jail') is None and P('now','museum') is None and P('now','y'*61) is not None and P('built_as','?') is not None)

# fires
ok('fire: the year and what came of it',P('fire','1871 rebuilt') is None and P('fire','1904 replaced') is None and P('fire','1936 ruin') is None and P('fire','1920 damaged') is None)
ok('fire: several, oldest first whatever order they were given in',P('fire','1871 rebuilt; 1904 damaged') is None and R.clean('fire','1904 damaged; 1871 rebuilt')=='1871 rebuilt; 1904 damaged')
ok('fire: a full date is kept',P('fire','1871-10-08 rebuilt') is None and P('fire','1871-10 rebuilt') is None)
ok('fire: no year, a year that cannot be, or no outcome is refused',P('fire','rebuilt') is not None and P('fire','1871') is not None and P('fire','3871 rebuilt') is not None and P('fire','1871 exploded') is not None and P('fire','1871-13 rebuilt') is not None)

ok('fire: what the map carries: the year and a letter for what came of it',R.fires('1871 rebuilt; 1904-03 damaged')==[[1871,'r'],[1904,'d']] and R.fires('1880 replaced')==[[1880,'p']] and R.fires('1936-07-04 ruin')==[[1936,'u']] and R.fires('')==[] and R.fires(None)==[])
# a fire a source dates only roughly, or not at all, or of which it does not say what came (a research pass, December 22, 2026: each was
# refused, and the owner: "A rough date for fires is interesting. That's fine.")
ok('fire: about a year, when the source says no more',P('fire','c1871 rebuilt') is None and R.clean('fire','c1871 rebuilt')=='c1871 rebuilt')
ok('fire: no date given at all is written ?',P('fire','? rebuilt') is None and P('fire','? damaged') is None)
ok('fire: a source that says it burned and not what came of it',P('fire','1890 burned') is None and P('fire','c1890 burned') is None and P('fire','? burned') is None)
ok('fire: oldest first, a rough year in its place, an undated one last',R.clean('fire','? damaged; 1904 rebuilt; c1871 burned')=='c1871 burned; 1904 rebuilt; ? damaged',R.clean('fire','? damaged; 1904 rebuilt; c1871 burned'))
ok('fire: what the map carries for the dated ones: a third number 1 for "about", b for burned',R.fires('c1871 rebuilt; 1890 burned; ? damaged')==[[1871,'r',1],[1890,'b']],R.fires('c1871 rebuilt; 1890 burned; ? damaged'))
# An undated fire is carried apart, as letters only. The Android app keeps the page code it was built with: one built before this
# change would have printed a year of 0 as "Burned 0, rebuilt". A key it has never heard of it simply does not show.
ok('fire: an undated fire is never among the dated ones, and is carried as its letter in a list of its own',all(x[0]>0 for x in R.fires('? rebuilt; ? damaged; 1904 rebuilt')) and R.fires('? rebuilt')==[] and R.fires_undated('c1871 rebuilt; ? damaged; ? rebuilt')=='dr' and R.fires_undated('1871 rebuilt')=='' and R.fires_undated(None)=='',(R.fires('? rebuilt; 1904 rebuilt'),getattr(R,'fires_undated',lambda v:'no fires_undated')('? damaged; ? rebuilt')))
ok('fire: other ways of writing a rough date are still refused, so one place has one form',all(P('fire',v) is not None for v in ('about 1871 rebuilt','1871? rebuilt','c 1871 rebuilt','circa 1871 rebuilt','c1871','?','c3871 rebuilt','c1871-05 rebuilt')),[v for v in ('about 1871 rebuilt','1871? rebuilt','c 1871 rebuilt','circa 1871 rebuilt','c1871','?','c3871 rebuilt','c1871-05 rebuilt') if P('fire',v) is None])
# Masons and the cornerstone
ok('who laid the cornerstone: the source\'s words',P('laid_by','the Grand Lodge of Kansas, A.F. & A.M.') is None and P('laid_by','x') is not None)
ok('Masonic involvement: at the cornerstone, as a lodge\'s building, or both',all(P('masonic',v) is None for v in ('cornerstone','lodge','both')) and P('masonic','yes') is not None)

# lost
ok('lost: the year and how',all(P('lost','1964 '+h) is None for h in ('demolished','fire','flood','storm','collapse','moved','other')) and P('lost','1964') is not None and P('lost','1964 gone') is not None and P('lost','demolished') is not None)
ok('lost: "about" a year when the source says no more',P('lost','c1960 demolished') is None and R.lost_parts('c1960 demolished')==(1960,True,'demolished') and R.lost_parts('1964-03 fire')==(1964,False,'fire'))

# the raw numbers
ok('cost: as the source gives it, with its money',P('cost','$85,000') is None and P('cost','£12,000') is None and P('cost','about $1.2 million') is None and P('cost','85,000 dollars') is None)
ok('cost: a number with no money, or money with no number, is refused',P('cost','85000') is not None and P('cost','a lot of dollars') is not None)
ok('floors, bricks, workers: whole numbers',P('floors','3') is None and P('floors',3) is None and P('bricks','2000000') is None and R.clean('bricks','2,000,000')=='2000000' and P('workers','150') is None and P('floors','three') is not None and P('floors','0') is not None and P('floors','400') is not None)
ok('height: a number and its unit',P('height','120 ft') is None and P('height','36.5 m') is None and R.clean('height','120 feet')=='120 ft' and P('height','tall') is not None and P('height','120') is not None)

# a file's rows
# ---- the trail to a place, from the managing agency's page (the owner, December 20, 2026: hikes with ruins, effort seen at a glance) ----
ok('trail: the name or the blazes, in the agency\'s words',P('trail','Overlook Spur Trail (red blazes)') is None and P('trail','unknown') is not None and P('trail','x') is not None)
ok('trail_len: a number and mi or km, as the page gives it',P('trail_len','2.5 mi') is None and P('trail_len','4 km') is None and R.clean('trail_len','2.50 miles')=='2.5 mi' and R.clean('trail_len','4 kilometres')=='4 km' and R.clean('trail_len','0.3mi')=='0.3 mi',[R.clean('trail_len','2.50 miles'),R.clean('trail_len','4 kilometres'),R.clean('trail_len','0.3mi')])
ok('trail_len: not a bare number, not nothing, not a guess in words',all(R.clean('trail_len',x) is None for x in ('2.5','0 mi','about 2 mi','a few miles','250 mi','2-3 mi')),[x for x in ('2.5','0 mi','about 2 mi','a few miles','250 mi','2-3 mi') if R.clean('trail_len',x) is not None])
ok('trail_way: what the length measures, one spelling each',R.clean('trail_way','One way')=='one way' and R.clean('trail_way','round trip')=='round trip' and R.clean('trail_way','Out and back')=='round trip' and R.clean('trail_way','loop')=='loop' and R.clean('trail_way','there') is None)
ok('trail_gain: a number and ft or m',P('trail_gain','1400 ft') is None and R.clean('trail_gain','1,400 feet')=='1400 ft' and R.clean('trail_gain','430 m')=='430 m' and R.clean('trail_gain','steep') is None and R.clean('trail_gain','0 ft') is None)
ok('what the map carries of them: [name, length, way, climb], and nothing for a place with none',R.trail({'trail':('Red trail',H),'trail_len':('2.5 mi',H),'trail_way':('one way',H),'trail_gain':('1400 ft',H),'material':('stone',H)})==['Red trail','2.5 mi','one way','1400 ft'] and R.trail({'trail_len':('4 km',H)})==['','4 km','',''] and R.trail({'material':('stone',H)}) is None and R.trail({}) is None)
ok('a row is {key: (value, how)}',R.row_problem({'material':('limestone',H),'floors':('2',H)}) is None)
ok('a bad value is named with its key',R.row_problem({'material':('limestone',H),'fire':('long ago',H)}) is not None and 'fire' in R.row_problem({'material':('limestone',H),'fire':('long ago',H)}))
ok('a row of the wrong shape is refused, not crashed on',R.row_problem('limestone') is not None and R.row_problem({'material':'limestone'}) is not None and R.row_problem({}) is not None)
ok('a value must be written as clean() writes it, so one thing has one spelling',R.row_problem({'material':('Limestone',H)}) is not None and R.row_problem({'bricks':('2,000,000',H)}) is not None)
A=[('facts_aaaa.py',{'x':{'material':('wood',H),'floors':('2',H)}}),('facts_zzzz.py',{'x':{'material':('brick',H)},'y':{'now':('museum',H)}})]
M=R.merge(A)
ok('files are joined fact by fact: the later file name wins a fact, and the others stay',M['x']['material'][0]=='brick' and M['x']['floors'][0]=='2' and M['y']['now'][0]=='museum',M)

# ---- what the check asks of a facts file ----
ok('the check: a good file has nothing to say',R.file_problems('facts_aaaa',{'x':{'material':('wood',H)}},{'x','y'})==[])
e=R.file_problems('facts_aaaa',{'q':{'material':('wood',H)},'x':{'fire':('long ago',H)},'y':'wood'},{'x','y'})
ok('the check: a place that does not exist, a bad value and a bad row are each named',len(e)==3 and any('q is not a place id' in x for x in e) and any('x:' in x and 'fire' in x for x in e) and all(x.startswith('facts_aaaa: ') for x in e),e)
ok('the check: a file that is not a dict of rows is refused',len(R.file_problems('facts_aaaa',['x'],{'x'}))==1)
import safe_data as SD
T2=tempfile.mkdtemp(prefix='factsafe_')
try:
    open(T2+'/facts_good.py','w').write("FACTS={\n 'x':{'material':('wood','the form says a frame house')},\n}\n")
    open(T2+'/facts_evil.py','w').write("import os\nFACTS={'x':{'now':(os.getcwd(),'the form says so, section 8')}}\n")
    files,bad=SD.check_folder(T2)
    ok('a facts file is read before anything runs it, like every other list',any(f.endswith('facts_good.py') for f in files) and any('facts_evil.py' in b for b in bad) and not any('facts_good.py' in b for b in bad),(files,bad))
finally: shutil.rmtree(T2,ignore_errors=True)

import glob
# Four small letters or digits: tools/steady.py draws letters only, but a list named facts_rkn2.py, a real list of facts, merged by itself on
# December 23, 2026 (publish.sh lets a data file's name hold digits) and this check, which wanted letters only, failed the full run on main.
_odd=[os.path.basename(f) for f in glob.glob(HERE+'/facts_*.py') if not __import__('re').fullmatch(r'facts_[a-z0-9]{4}\.py',os.path.basename(f))]
ok('no tool or test is named facts_<something>.py, which would be read as a list of facts',not _odd,_odd)
# ---- the tool, on a made-up workspace ----
T=tempfile.mkdtemp(prefix='factstest_')
try:
    os.makedirs(T+'/tools'); os.makedirs(T+'/build')
    for f in ('steady.py','facts.py','factrule.py','lookrule.py','states.py'): shutil.copy(os.path.join(HERE,f),T+'/tools/'+f)
    json.dump([dict(id='aa',name='Old Jail',town='Town',st='standing',eff='drive',reg='alb'),dict(id='bb',name='Mill',town='Town',st='gone',eff='walk',reg='alb'),
               dict(id='cc',name='Hill House ruins',town='Woodstock',st='ruins',eff='hike',reg='cat',th=[42.07,-74.12],thn='Meads Mountain Road lot',links=[['State land page','https://example.org/overlook']]),
               dict(id='dd',name='Canyon mill',town='Jerome',st='ruins',eff='hike',reg='az')],open(T+'/build/sites.json','w'))
    open(T+'/.factskey','w').write('test')
    run=lambda *a: subprocess.run([sys.executable,T+'/tools/facts.py']+list(a),capture_output=True,text=True)
    f=T+'/tools/facts_test.py'
    import lookrule as L
    rows=lambda: L.read(f,'FACTS')[0][1] if os.path.exists(f) else {}
    o=run('set','aa','material','Limestone; brick',H)
    ok('set writes the session\'s own file, the value cleaned',o.returncode==0 and rows().get('aa',{}).get('material')==('limestone; brick',H),o.stdout+o.stderr)
    o=run('set','aa','fire','1904 damaged; 1871 rebuilt','the county history, page 212: burned October 1871 and rebuilt; a second fire in 1904 took the roof')
    ok('a second fact for the same place joins the first',o.returncode==0 and set(rows()['aa'])=={'material','fire'} and rows()['aa']['fire'][0]=='1871 rebuilt; 1904 damaged',o.stdout+o.stderr)
    o=run('set','aa','material','masonry',H)
    ok('a value that is not allowed is refused and nothing changes',o.returncode!=0 and rows()['aa']['material'][0]=='limestone; brick',o.stdout+o.stderr)
    o=run('set','zz','material','wood',H)
    ok('a place that does not exist is refused',o.returncode!=0 and 'zz' not in rows(),o.stdout+o.stderr)
    o=run('set','aa','now','museum','x')
    ok('a fact with no source is refused',o.returncode!=0 and 'now' not in rows()['aa'],o.stdout+o.stderr)
    o=run('set','aa','floors','2',H,'cost','$40,000','the same form: "erected at a cost of $40,000"')
    ok('several facts in one command, each with its own source',o.returncode==0 and rows()['aa']['floors'][0]=='2' and rows()['aa']['cost'][0]=='$40,000',o.stdout+o.stderr)
    o=run('show','aa')
    ok('show prints what is known of a place',o.returncode==0 and 'limestone; brick' in o.stdout and '1871 rebuilt' in o.stdout,o.stdout+o.stderr)
    o=run('keys')
    ok('keys prints the rules',o.returncode==0 and all(k in o.stdout for k in R.KEYS),o.stdout[:200])
    o=run()
    ok('with nothing asked it counts',o.returncode==0 and '1 place' in o.stdout,o.stdout+o.stderr)
    # the other tools take facts along with their own answer:  --fact <key> "<value>"  any number of times
    code=("import sys; sys.path.insert(0,%r); import facts as F\n"
          "a=['set','aa','yes','red brick walls; https://example.org/p.jpg','--fact','material','Brick; limestone','--colour','red','--fact','floors','3']\n"
          "rest,got=F.take(a); print(rest); print(got)\n"
          "F.put_facts('aa',got,'red brick walls; https://example.org/p.jpg'); print(F.take(['x','--fact','material','masonry']))\n")%(T+'/tools')
    o=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,cwd=T)
    ok('take() lifts the facts out of another tool\'s command and leaves the rest as it was',"['set', 'aa', 'yes', 'red brick walls; https://example.org/p.jpg', '--colour', 'red']" in o.stdout,o.stdout+o.stderr)
    ok('the values come back cleaned',"'material': 'brick; limestone'" in o.stdout and "'floors': '3'" in o.stdout,o.stdout+o.stderr)
    ok('a fact that cannot be kept stops the command before anything is written',o.returncode!=0 and 'masonry' in o.stderr and 'Nothing was recorded' in o.stderr,o.stdout+o.stderr)
    ok('the refusal says what to do with words that do not fit: the nearest listed value, and the source\'s words in the how','nearest' in o.stderr and 'how' in o.stderr,o.stderr[-260:])
    ok('put_facts writes them with the command\'s own source',rows()['aa']['material']==('brick; limestone','red brick walls; https://example.org/p.jpg') and rows()['aa']['floors'][0]=='3',rows().get('aa'))
    # the hikes with no trail length on file, for a pass that fills them in from the managing agency's pages
    o=run('hikes'); ok('hikes lists the places that are a hike and have no trail length on file, with where the walk starts and a source',o.returncode==0 and o.stdout.index('  cc ')<o.stdout.index('  dd ') and 'trail_look' in o.stdout and o.stdout.startswith('2 hike(s) have no trail length on file') and 'cc' in o.stdout and 'dd' in o.stdout and 'Meads Mountain Road lot' in o.stdout and 'https://example.org/overlook' in o.stdout and 'no parking point' in o.stdout and 'Old Jail' not in o.stdout,o.stdout+o.stderr)
    o=run('hikes','ny'); ok('hikes ny keeps to one state',o.returncode==0 and o.stdout.startswith('1 hike(s) in New York have no trail length on file') and 'cc' in o.stdout and 'dd ' not in o.stdout,o.stdout+o.stderr)
    o=run('hikes','zz'); ok('a state key nobody has is refused',o.returncode!=0 and 'zz' in o.stderr+o.stdout)
    run('set','cc','trail_len','2.5 miles','the state land page for the mountain: "2.5 miles one way to the ruins"','trail_way','one way','the same page')
    o=run('hikes'); ok('one whose length is recorded is no longer listed',o.returncode==0 and o.stdout.startswith('1 hike(s) have no trail length on file') and 'cc ' not in o.stdout and rows()['cc']['trail_len'][0]=='2.5 mi',o.stdout+o.stderr)
    # A hike that was looked at and has no length to record (December 21, 2026, when the job was put on a schedule through the owner's
    # Chrome): without a record of the look the list handed the same places out for ever, the ones nobody can settle first.
    ok('trail_look is what was read, and begins Looked: or Later:',R.clean('trail_look','Looked: the forest page names the trail and gives no length')=='Looked: the forest page names the trail and gives no length' and R.clean('trail_look','Later: the page showed a robot check')=='Later: the page showed a robot check' and R.clean('trail_look','no idea') is None and R.clean('trail_look','Looked: x') is None)
    o=run('set','dd','trail_look','Looked: the forest page names the trail and gives no length','read in a browser')
    ok('a look that found no length is recorded',o.returncode==0 and rows()['dd']['trail_look'][0].startswith('Looked: '),o.stdout+o.stderr)
    o=run('hikes'); ok('and that hike is not handed out again',o.returncode==0 and o.stdout.startswith('0 hike(s) have no trail length on file') and 'dd' not in o.stdout,o.stdout+o.stderr)
    o=run('hikes','--looked'); ok('hikes --looked lists the ones looked at, with what was read',o.returncode==0 and 'dd' in o.stdout and 'gives no length' in o.stdout and 'cc ' not in o.stdout,o.stdout+o.stderr)
    ok('a look is kept in the data and never shown on the map',R.trail(rows()['dd']) is None and 'trail_look' in R.KEYS)
    import ast
    ok('the file it writes is data and nothing else',isinstance(ast.literal_eval(open(f).read().split('FACTS=',1)[1]),dict))
finally: shutil.rmtree(T,ignore_errors=True)
# ---- on this workspace as built: a fire reaches the map, and the other facts are not shipped ----
WS=os.path.dirname(HERE)
if os.path.exists(WS+'/build/sites.json') and os.path.exists(HERE+'/build_sites.py'):
    tf=HERE+'/facts_zzzz.py'
    bs=lambda: subprocess.run([sys.executable,'tools/build_sites.py'],cwd=WS,capture_output=True,text=True)
    try:
        bs()      # a plain build first, to compare like with like: straight after all.sh the places also carry drive times and public-land status, which a plain build does not put on
        S0=json.load(open(WS+'/build/sites.json',encoding='utf-8')); a_,b_=[x['id'] for x in S0 if x['st']=='standing' and 'fi' not in x and not x['id'].startswith('lm-')][:2]
        open(tf,'w').write('FACTS={\n %r:{\'fire\':(\'1871 rebuilt; 1904 damaged\',%r),\'material\':(\'brick\',%r),\'trail\':(\'Spur Trail (red blazes)\',%r),\'trail_len\':(\'2.5 mi\',%r),\'trail_way\':(\'one way\',%r),\'trail_gain\':(\'1400 ft\',%r)},\n %r:{\'material\':(\'wood\',%r),\'style\':(\'Greek Revival\',%r),\'kind\':(\'lodge\',%r)},\n}\n'%(a_,H,H,H,H,H,H,b_,H,H,H))
        o=bs(); S1={x['id']:x for x in json.load(open(WS+'/build/sites.json',encoding='utf-8'))}; B0={x['id']:x for x in S0}
        ok('built: a fire goes on the map as years and letters',o.returncode==0 and S1[a_].get('fi')==[[1871,'r'],[1904,'d']],(a_,S1[a_].get('fi'),o.stderr[-200:]))
        ok('built: a trail goes on the map as [name, length, way, climb]',S1[a_].get('tr')==['Spur Trail (red blazes)','2.5 mi','one way','1400 ft'],S1[a_].get('tr'))
        ok('built: a place sorted into a kind after it was written carries that kind on the map, and one that was not keeps its own',S1[b_].get('cat')=='lodge' and B0[b_].get('cat')!='lodge' and S1[a_].get('cat')==B0[a_].get('cat'),(B0[b_].get('cat'),S1[b_].get('cat')))
        ok('built: the facts nothing shows yet are not shipped',set(S1[b_])==set(B0[b_]) and set(S1[a_])-set(B0[a_])=={'fi','tr'},(set(S1[b_])-set(B0[b_]),set(S1[a_])-set(B0[a_])))
    finally:
        if os.path.exists(tf): os.remove(tf)
        bs()
print(f'{len(fails)} FAILED' if fails else 'facts test: %d checks passed'%N); sys.exit(1 if fails else 0)
