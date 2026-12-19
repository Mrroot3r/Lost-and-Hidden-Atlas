#!/usr/bin/env python3
"""Which historic districts the towns job is handed (tools/gaps.py --districts, PROMPTS.md job 14).
   python3 tools/gaps_test.py      run it after changing gaps.py
The owner, December 19, 2026: "I'd like to cover more old towns because I feel like there's a lot that aren't actually on
the map." The National Register calls a town's old centre a district, and it calls a farm with four barns one too, and a
city suburb of four thousand houses. The list must put the first kind in front."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import gaps
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:200]+']') if extra!='' else ''))
    if not cond: fails.append(name)
def row(n,town,k='district',cb=40,county='Cooper',ref='1'): return dict(n=n,town=town,k=k,cb=cb,county=county,ref=ref,lat=38.9,lon=-92.7,far=5000.0)
G=[row('Boonville Historic District','Boonville',ref='10'),row('Downtown Sedalia Commercial Historic District','Sedalia',county='Pettis',ref='11'),
   row('Arrow Rock','Arrow Rock',county='Saline',cb=None,ref='12'),row('Courthouse Square Historic District','Marshall',county='Saline',cb=6,ref='13'),
   row('Gravois--Jefferson Streetcar Suburb Historic District','St. Louis (Independent City)',cb=4637,county='St. Louis',ref='14'),
   row('Hickory Street District','St. Louis (Independent City)',cb=49,county='St. Louis',ref='15'),
   row('Thompson Farm Historic District','Boonville',cb=4,ref='16'),row('State Hospital No. 2 Historic District','Fulton',cb=30,county='Callaway',ref='17'),
   row('Old Mill','Boonville',k='building',ref='18'),row('Sixth Street Historic District','Grandin',cb=6,county='Carter',ref='19'),
   row('Main Street Historic District','Rocheport',cb=22,county='Boone',ref='20')]
random.seed(4); D=gaps.districts(G); names=[r['n'] for r in D]
ok('only districts are listed, never a single building','Old Mill' not in names,names)
core=['Boonville Historic District','Downtown Sedalia Commercial Historic District','Arrow Rock','Courthouse Square Historic District','Main Street Historic District']
ok('a district named for its town, or for a downtown, a main street, a square, comes first',set(names[:5])==set(core),names[:6])
ok('a town-centre district is kept even when it is small or its size is not on record','Courthouse Square Historic District' in names and 'Arrow Rock' in names)
ok('a farm, and a street of six houses, are left out','Thompson Farm Historic District' not in names and 'Sixth Street Historic District' not in names,names)
ok('a city neighbourhood and a hospital campus come after the town centres, not before',all(n in names[5:] for n in ('Hickory Street District','Gravois--Jefferson Streetcar Suburb Historic District','State Hospital No. 2 Historic District')),names[5:])
a=[]; 
for s in range(6): random.seed(s); a.append(tuple(r['n'] for r in gaps.districts(G)[:5]))
ok('the order among the town centres is drawn afresh each time, so two runs seldom start on the same one',len(set(a))>1,len(set(a)))
G2=G+[row('Hermann Historic District (Boundary Increase)','Hermann',county='Gasconade',ref='30'),row('Kansas City Parks and Boulevards Historic District','Kansas City',cb=1,county='Jackson',ref='31')]
n2=[r['n'] for r in gaps.districts(G2)]
ok('a later change to a district\'s edge is not a second district, and a city\'s parks are not its centre',not any('Boundary' in n or 'Parks and Boulevards' in n for n in n2),n2)
ok('each row says whether it is a town centre',all(r.get('core') in (True,False) for r in D) and sum(1 for r in D if r['core'])==5)
L=gaps.district_lines('mo','Missouri',G,3)
ok('the printed list says how many there are, shows the number asked for, and gives each one\'s reference, town and county',L[0].startswith('Missouri: 8 historic district(s) the Atlas does not have, 5 of them a town\'s own centre. Here are 3:') and sum(1 for l in L if l.startswith('  ')and ' County' in l)==3,L[:2])
ok('and it ends by saying how to read about one and how to set one aside',any('tools/form.py' in l for l in L) and any('--skip' in l for l in L),L[-2:])
print('%d FAILED'%len(fails) if fails else 'gaps test: all passed'); sys.exit(1 if fails else 0)
