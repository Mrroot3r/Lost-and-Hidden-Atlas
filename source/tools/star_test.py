#!/usr/bin/env python3
"""Checks for the star rating of places (tools/starrule.py; the fact "stars"; sr on every built place). No network.
   python3 tools/star_test.py      run it after changing starrule.py, the fact, or how the build lays it on a place"""
import sys,os,json,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True; W=os.path.dirname(HERE)
fails=[]; n=[0]
def ok(name,cond,detail=''):
    n[0]+=1; print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:240]+']') if detail!='' else ''))
    if not cond: fails.append(name)
try: import starrule as R
except Exception as e: R=None; ok('the rule for stars can be read',False,e)
import factrule
P=lambda **k: dict(dict(id='x',name='Old House',name2='',cat='house',st='standing',hook='A frame house of 1850.',story='Built in 1850 for a miller.',look='Two storeys, clapboard.'),**k)
if R:
    f=R.first
    ok('a plain old building of a common kind is a 2',f(P())==2 and f(P(name='First Baptist Church',cat='worship'))==2 and f(P(name='Carnegie Library',cat='library'))==2,(f(P()),f(P(name='First Baptist Church',cat='worship'))))
    ok('a place that is gone, a marker where one stood, and a lead in the woods are a 1',f(P(st='gone'))==1 and f(P(st='marker'))==1 and f(P(cat='lidar'))==1)
    ok('a plaque, a statue or a memorial is a 1',f(P(name='Soldiers\' Monument',cat='curio'))==1 and f(P(name='Site of the first meeting house',st='traces'))==1,(f(P(name='Soldiers\' Monument',cat='curio')),f(P(name='Site of the first meeting house',st='traces'))))
    ok('a mansion, a fort, a ghost town are worth a stop: 3',f(P(name='Bryn Du Mansion',cat='mansion'))==3 and f(P(name='Fort Hill',cat='fort'))==3,(f(P(name='Bryn Du Mansion',cat='mansion')),f(P(name='Fort Hill',cat='fort'))))
    ok('ruins lift a place, and the ruins of a castle are a 4',f(P(st='ruins'))==3 and f(P(name='Bannerman\'s Castle',cat='military',st='ruins'))==4,(f(P(st='ruins')),f(P(name='Bannerman\'s Castle',cat='military',st='ruins'))))
    ok('a National Historic Landmark is no step up: that is fame',f(P(story='It is a National Historic Landmark.'))==2)
    ok('a long write-up is no step up',f(P(story='x '*800))==2)
    ok('one feature that makes you look is a 3: a turret, a dome, battlements, stained glass',[f(P(look=w)) for w in ('A round turret on the corner.','A silver dome.','Battlements over the door.','Stained glass windows.')]==[3,3,3,3],[f(P(look=w)) for w in ('A round turret on the corner.','A silver dome.','Battlements over the door.','Stained glass windows.')])
    ok('two or more such features are a 4',f(P(look='Turrets and a dome.'))==4 and f(P(cat='mansion',hook='A chateau of stone.',look='Turrets and gargoyles.'))==4,f(P(look='Turrets and a dome.')))
    ok('columns lift a church, and a porch column does not lift a house',f(P(name='First Church',cat='worship',look='Four tall columns.'))==3 and f(P(look='Porch columns.'))==2,(f(P(name='First Church',cat='worship',look='Four tall columns.')),f(P(look='Porch columns.'))))
    ok('a steeple or a spire alone does not lift a church',f(P(name='First Church',cat='worship',look='A tall spire and steeple.'))==2)
    ok('a covered bridge, a mill, a theatre, a hotel or a lighthouse with nothing else is a 2',[f(P(name=n,cat=c)) for n,c in (('Red Covered Bridge','cbridge'),('Miller\'s Mill','mill'),('Town Playhouse','theatre'),('River Hotel','hotel'),('Point Light','light'))]==[2,2,2,2,2],[f(P(name=n,cat=c)) for n,c in (('Red Covered Bridge','cbridge'),('Miller\'s Mill','mill'),('Town Playhouse','theatre'),('River Hotel','hotel'),('Point Light','light'))])
    ok('a feature the story alone speaks of, which may be gone, does not lift',f(P(story='Its turret and dome burned in 1900.'))==2)
    most=P(name='Castle Cathedral Asylum',cat='mansion',st='ruins',story='A National Historic Landmark, the largest and the only surviving one, on an island. '+'x'*1000)
    ok('the first guess never gives a 5, whatever is on file',f(most)==4,f(most))
    ok('being famous, old or long written about does not by itself raise or lower it',f(P(story='The most famous house in America, known to everyone, visited by millions. Built 1702.'))==2)
    ok('traces of something grand are still traces: 3 at most',f(P(name='Fortress ruins site',cat='fort',st='traces',story='National Historic Landmark, the largest.'))<=3)
    ok('a rating somebody gave wins over the guess, up or down',R.stars(P(),'5')==5 and R.stars(most,'2')==2 and R.stars(P(),None)==2 and R.stars(P(),'')==2)
    ok('only 1 to 5 is a rating, written as a number or as its digit',[R.given(x) for x in ('1','5','0','6','five','3.5','',None,3,7,True)]==[1,5,None,None,None,None,None,None,3,None,None],[R.given(x) for x in ('1','5','0','6','five','3.5','',None,3,7,True)])
    # three places a rating can come from, and which wins: the fact (somebody rated the place after it was written), then the
    # place's own entry (the session that wrote it), then the first guess
    ok('a place\'s own stars= wins over the guess, and a fact wins over both',R.stars(P(),None,4)==4 and R.stars(P(),'1',4)==1 and R.stars(P(),'',None)==2 and R.stars(P(),None,'')==2)
    pp=getattr(R,'place_problem',lambda p:'(no place_problem)')
    ok('an entry with no stars=, or with 1 to 5, is in order',pp(P()) is None and pp(P(stars=3)) is None and pp(P(stars='4')) is None and pp(P(stars=5,starsw='A castle in ruins on an island in the Hudson'))is None,[pp(P()),pp(P(stars=3)),pp(P(stars='4'))])
    ok('stars= that is not 1 to 5 is refused, and the line says the scale',all(pp(P(stars=x)) and '1 to 5' in pp(P(stars=x)) for x in (0,6,'great','3.5')),pp(P(stars=6)))
    ok('a 5 has to say why (starsw=), in a few words and not one',bool(pp(P(stars=5))) and 'starsw' in pp(P(stars=5)) and bool(pp(P(stars=5,starsw='wow'))),pp(P(stars=5)))
    ok('a reason with no rating is refused',bool(pp(P(starsw='The best thing in the county'))),pp(P(starsw='The best thing in the county')))
ok('the fact "stars" is on the list of facts, with its rule','stars' in factrule.KEYS and factrule.clean('stars','4')=='4' and factrule.clean('stars',' 5 ')=='5' and factrule.clean('stars','6') is None and factrule.clean('stars','great') is None,factrule.KEYS.get('stars','')[:80])
# the real build
S=json.load(open(os.path.join(W,'build','sites.json'))); B={s['id']:s for s in S}
have=[s for s in S if s.get('sr') in (1,2,3,4,5)]
ok('every place on the map carries its stars, 1 to 5',len(have)==len(S),'%d of %d'%(len(have),len(S)))
if len(have)==len(S):
    import collections,glob,lookrule
    C=collections.Counter(s['sr'] for s in S); N=len(S)
    FACTS=factrule.merge(lookrule.read(os.path.join(HERE,'facts_*.py'),'FACTS'))
    by_hand={i for i,r in FACTS.items() if 'stars' in r}
    # A 5 may also be the place's own: the session that wrote the entry says stars=5 and why (starsw=), which check.py asks for. Until
    # December 27, 2026 this check knew only the fact, so the first entry to give a 5 (Pasaquan, in a research batch whose pull
    # request runs the short check and not this test) failed every long test run after it.
    import re
    def own5(text):
        """the ids of the entries in a place list's text that give themselves a 5 and say why"""
        out=set()
        for chunk in re.split(r"(?m)^N\(",text)[1:]:
            m=re.match(r"\s*'([^']+)'",chunk)
            if m and re.search(r"\bstars\s*=\s*'?5'?\s*[,)]",chunk) and re.search(r"\bstarsw\s*=\s*['\"]\s*\S",chunk): out.add(m.group(1))
        return out
    ok('an entry that gives itself a 5 and says why is known as rated by hand; one that does not say why is not',own5("N('made-up-castle','Made-up Castle','Nowhere',\n  'A castle.',stars=5,starsw='a castle in ruins on an island'),\nN('made-up-shed','Made-up Shed','Nowhere',\n  'A shed.',stars='5'),\nN('made-up-mill','Made-up Mill','Nowhere',stars=4),\n")=={'made-up-castle'})
    by_entry=set()
    for f in glob.glob(os.path.join(HERE,'data_*.py')): by_entry|=own5(open(f,encoding='utf-8').read())
    ok('most places are a 2 or a 3, and few are a 4: the top of the scale means something',0.35<=C[2]/N<=0.70 and 0.15<=C[3]/N<=0.45 and C[4]/N<=0.12 and C[1]/N>=0.02,{k:round(C[k]/N,3) for k in sorted(C)})
    ok('a 5 is only ever given by hand: by the fact, or by the place\'s own entry with its reason',all(s['id'] in by_hand or s['id'] in by_entry for s in S if s['sr']==5),[s['id'] for s in S if s['sr']==5 and s['id'] not in by_hand and s['id'] not in by_entry][:5])
    ok('a place rated by hand has that rating on the map',all(B[i]['sr']==int(FACTS[i]['stars'][0]) for i in by_hand if i in B),[(i,B[i]['sr'],FACTS[i]['stars'][0]) for i in by_hand if i in B and B[i]['sr']!=int(FACTS[i]['stars'][0])][:5])
    AIM={'bannerman':5,'white-house-dc':5,'crown-point-forts':4,'bryn-du-mansion-granville':3,'pig-rock-speculator':2,'barker-park':1}      # from the owner's aim check of December 25, 2026
    ok('the owner\'s aim check holds: the castle on the island is a 5',all(B.get(i,{}).get('sr')==v for i,v in AIM.items() if i in B) and sum(i in B for i in AIM)>=4,{i:B.get(i,{}).get('sr') for i in AIM})
    ok('the first 5s are on the map, and they are few',1<=C[5]<=N//200,C[5])
else:
    for x in ('most places are a 2 or a 3, and few are a 4: the top of the scale means something','a 5 is only ever given by hand: by the fact, or by the place\'s own entry with its reason','a place rated by hand has that rating on the map','the owner\'s aim check holds: the castle on the island is a 5','the first 5s are on the map, and they are few'): ok(x,False)
# ---- a build with a made-up list: an entry's own stars= reaches the map, and a fact wins over it ----
LIST='''from data_b import N
BATCH={'key':'zz_startest','label':'a made-up list for a test','added':'2026-12-26 00:00'}
PLACES=[
N('zz-startest-own','Made-up House','Nowhere','alb','house','standing',42.5011,-73.9011,'area','view','drive','','1850','A made-up place.','Nothing.','A test.','Nowhere.',[],brick='?',stars=4),
N('zz-startest-five','Made-up Castle','Nowhere','alb','mansion','ruins',42.5022,-73.9022,'area','view','drive','','1850','A made-up place.','Nothing.','A test.','Nowhere.',[],brick='?',stars=5,starsw='A made-up castle in ruins on an island'),
N('zz-startest-fact','Made-up Church','Nowhere','alb','worship','standing',42.5033,-73.9033,'area','view','drive','','1850','A made-up place.','Nothing.','A test.','Nowhere.',[],brick='?',stars=4),
N('zz-startest-none','Made-up Library','Nowhere','alb','library','standing',42.5044,-73.9044,'area','view','drive','','1850','A made-up place.','Nothing.','A test.','Nowhere.',[],brick='?'),
]
PIN_NOTES={'zz-startest-own':'A made-up point.','zz-startest-five':'A made-up point.','zz-startest-fact':'A made-up point.','zz-startest-none':'A made-up point.'}
'''
lf=os.path.join(HERE,'data_zz_startest.py'); ff=os.path.join(HERE,'facts_zzzy.py')
bs=lambda: subprocess.run([sys.executable,'tools/build_sites.py'],cwd=W,capture_output=True,text=True)
try:
    open(lf,'w').write(LIST); open(ff,'w').write("FACTS={\n 'zz-startest-fact':{'stars':('1','A test: somebody who went there says there is little to see')},\n}\n")
    o=bs(); T={s['id']:s for s in json.load(open(os.path.join(W,'build','sites.json'))) if s['id'].startswith('zz-startest-')} if o.returncode==0 else {}
    ok('built: a place whose entry says stars= carries that on the map, a 5 included',T.get('zz-startest-own',{}).get('sr')==4 and T.get('zz-startest-five',{}).get('sr')==5,(o.returncode,(o.stderr or o.stdout)[-300:],{i:t.get('sr') for i,t in T.items()}))
    ok('built: a rating recorded for it afterwards wins over the entry\'s own',T.get('zz-startest-fact',{}).get('sr')==1,T.get('zz-startest-fact',{}).get('sr'))
    ok('built: a place nobody rated carries the first guess',T.get('zz-startest-none',{}).get('sr')==2,T.get('zz-startest-none',{}).get('sr'))
    ok('built: why a place is a 5 is kept in its list and not shipped',all('starsw' not in t and 'stars' not in t for t in T.values()) and bool(T))
finally:
    for f in (lf,ff):
        if os.path.exists(f): os.remove(f)
    bs()
print('%d FAILED'%len(fails) if fails else 'star test: %d checks passed'%n[0]); sys.exit(1 if fails else 0)
