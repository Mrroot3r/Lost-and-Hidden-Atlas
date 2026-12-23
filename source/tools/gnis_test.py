#!/usr/bin/env python3
"""Checks for the federal place-name lookup (tools/gnis.py). Nothing here asks the network.
   python3 tools/gnis_test.py
Why (the rocks and caves pass, December 23, 2026): the tool was written for New York and asked for state_alpha='NY'
whatever it was told, so a rock in Illinois or a cave in Nevada was "not found" and a state given on the command line
was looked up as one more name."""
import sys,os,io,contextlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import gnis
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:220]+']') if detail!='' else ''))
    if not cond: fails.append(name)
# 1. what is asked of the service
w=gnis.where("Devil's Bake Oven",'IL')
ok('the state asked for is the state in the question, not New York',"state_alpha='IL'" in w and 'NY' not in w,w)
ok('an apostrophe in a name is doubled, so the question still reads',"DEVIL''S BAKE OVEN%" in w,w)
ok('with no state the question has no state in it: every state is searched','state_alpha' not in gnis.where('Tower Rock',None),gnis.where('Tower Rock',None))
# 2. how a state is given
ok('--state MD before the names',gnis.args(['--state','MD','Tudor Hall','Moll Dyer Rock'])==('MD',['Tudor Hall','Moll Dyer Rock']),gnis.args(['--state','MD','Tudor Hall','Moll Dyer Rock']))
ok('or after them, in small letters, or as -s, or --state=md',gnis.args(['Tudor Hall','--state','md'])==('MD',['Tudor Hall']) and gnis.args(['-s','il','Tower Rock'])==('IL',['Tower Rock']) and gnis.args(['--state=nv','Lovelock Cave'])==('NV',['Lovelock Cave']))
ok('a state\'s full name is taken too',gnis.args(['--state','North Carolina','Chimney Rock'])==('NC',['Chimney Rock']),gnis.args(['--state','North Carolina','Chimney Rock']))
ok('no state given: none assumed',gnis.args(['Tower Rock'])==(None,['Tower Rock']))
ok('a name may carry its own state after a comma, as two letters or in full',gnis.split('Cave-in-Rock, IL',None)==('Cave-in-Rock','IL') and gnis.split('Lovelock Cave, Nevada','IL')==('Lovelock Cave','NV'),[gnis.split('Cave-in-Rock, IL',None),gnis.split('Lovelock Cave, Nevada','IL')])
ok('a comma that is part of the name is left in it, and the state given for the whole command is used',gnis.split('Rock, The','IL')==('Rock, The','IL') and gnis.split('Tower Rock','MO')==('Tower Rock','MO'),gnis.split('Rock, The','IL'))
for bad in (['--state','ZZ','X'],['--state','Ontario','X'],['--state']):
    try: gnis.args(bad); r='taken'
    except SystemExit as e: r=str(e)
    ok('a state that is not one of the United States (%s) is refused with words, not searched as New York'%' '.join(bad[1:2] or ['none given']),r!='taken' and 'state' in r.lower(),r[:120])
# 3. a whole run against a stand-in for the service: the state reaches every layer, a layer that fails is said, and rows name their state
asked=[]
def fake(url):
    asked.append(url)
    if '/8/query' in url: raise OSError('timed out')
    if '/5/query' in url: return {'features':[{'attributes':{'gaz_name':"Devils Bake Oven",'gaz_featureclass':'Pillar','county_name':'Jackson','state_alpha':'IL'},'geometry':{'x':-89.5147,'y':37.6425}}]}
    return {'features':[]}
out=io.StringIO()
with contextlib.redirect_stdout(out): gnis.main(['--state','il',"Devils Bake Oven"],fetch=fake,layers=[(5,'Landforms'),(8,'Antarctica'),(12,'Historical Cultural-Political Points')])
t=out.getvalue()
ok('every layer is asked about the state given',len(asked)==3 and all('IL' in a and 'NY' not in a for a in asked),asked[:1])
ok('a find is printed with its kind, county, state and position','Devils Bake Oven' in t and 'Pillar' in t and 'Jackson' in t and 'IL' in t and '37.6425' in t and '-89.5147' in t,t[:300])
ok('a layer that did not answer is said, so "nothing" is not read as "not there"','did not answer' in t and 'Antarctica' in t,t[-300:])
asked.clear(); out=io.StringIO()
with contextlib.redirect_stdout(out): gnis.main(['No Such Rock Anywhere'],fetch=lambda u: {'features':[]},layers=[(5,'Landforms')])
ok('a name that finds nothing says so, and says the names file has no buildings','nothing' in out.getvalue().lower() and 'building' in out.getvalue().lower(),out.getvalue()[:300])
src=open(os.path.join(HERE,'gnis.py'),encoding='utf-8').read()
ok('New York is no longer written into the tool',"state_alpha='NY'" not in src)
print(f'{len(fails)} FAILED' if fails else 'gnis test passed'); sys.exit(1 if fails else 0)
