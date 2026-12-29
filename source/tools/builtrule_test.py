#!/usr/bin/env python3
"""Checks tools/builtrule.py: the dates a building was begun and finished, how long it took, and the "Seems impossible" mark.
   python3 tools/builtrule_test.py
Run it after changing builtrule.py, built.py or how build_sites.py builds 'bd'. Every place here is made up."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import builtrule as R
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)+']') if extra!='' else ''))
    if not cond: fails.append(name)
ALB=[24.4,26.8,35.7,48.1,59.6,68.4,73.1,71.4,63.5,51.4,40.5,30.4]      # Albany's normals, January first
HOW='The county history, page 212, gives both dates.'
row=lambda g='',c='',f='',k='dedicated',how=HOW,note='':(g,c,f,k,how,note)
# ---- what a date may be
ok('a date is a year, a year and month, or a day',all(R.date_ok(d) for d in ('1892','1892-06','1892-06-14')))
ok('and nothing else',not any(R.date_ok(d) for d in ('June 1892','92','1892-13','1892-02-31','1892-6','18920614','c.1892')))
# ---- a row
ok('a full row is accepted',R.row_problem(row('1892-04','1892-06-14','1893-02'))is None,R.row_problem(row('1892-04','1892-06-14','1893-02')))
ok('one date alone is accepted',R.row_problem(row(c='1892-06-14'))is None)
ok('no date at all is refused',bool(R.row_problem(row())))
ok('dates that run backwards are refused',bool(R.row_problem(row(c='1893-06',f='1892-02'))) and bool(R.row_problem(row(g='1892-08',c='1892-06'))))
ok('a bare year at one end and a month at the other in the same year is not "backwards"',R.row_problem(row(c='1892',f='1892-11'))is None)
ok('it must say how the dates are known',bool(R.row_problem(row(c='1892-06',f='1893-02',how='a book'))))
ok('and a how that is too short is told so, with its length (a bare "Wikipedia")','too short' in str(R.row_problem(row(c='1892-06',f='1893-02',how='Wikipedia'))) and '9 ' in str(R.row_problem(row(c='1892-06',f='1893-02',how='Wikipedia'))),R.row_problem(row(c='1892-06',f='1893-02',how='Wikipedia')))
ok('the finish must be one of the known kinds',bool(R.row_problem(row(c='1892-06',f='1893-02',k='ended'))) and R.row_problem(row(c='1892-06',f='1893-02',k='opened'))is None)
ok('a guess is refused',bool(R.row_problem(row(c='1892-06',f='1893-02',how='Probably about then, judging by the style of it.'))))
# ---- how long
s=R.span(row('1892-04','1892-06-14','1893-02'))
ok('the clock runs from the cornerstone when there is one',s['from']=='stone' and s['lo']==8 and s['hi']==8,s)
s=R.span(row(g='1892-04',f='1893-02'))
ok('and from the groundbreaking when there is not, and says so',s['from']=='ground' and s['lo']==10 and s['hi']==10,s)
s=R.span(row(c='1892',f='1893'))
ok('bare years give a range, not a false number',s['lo']==1 and s['hi']==23,s)
s=R.span(row(c='1892-06',f='1893'))
ok('a month at one end narrows it',s['lo']==7 and s['hi']==18,s)
ok('with no finish, or no start, there is no build time',R.span(row(c='1892-06'))is None and R.span(row(f='1893-02'))is None)
ok('the same month is under a month, counted as one',R.span(row(c='1892-06-01',f='1892-06-28'))['hi']==1)
# ---- fast
ok('eight months is fast',R.fast(row(c='1892-06',f='1893-02')))
ok('eleven months is fast; thirteen is not',R.fast(row(c='1892-06',f='1893-05')) and not R.fast(row(c='1892-06',f='1893-07')))
ok('June to the next June, days not known, is not SURELY a year or less (it can be the 1st to the 30th)',not R.fast(row(c='1892-06',f='1893-06')))
ok('a year to the day is fast',R.fast(row(c='1892-06-14',f='1893-06-14')) and R.fast(row(c='1892-06-14',f='1893-06-02')))
ok('a year and a day is not',not R.fast(row(c='1903-07-16',f='1904-07-17')))
ok('a day at one end only, twelve months apart, is not surely fast',not R.fast(row(c='1888-12-05',f='1889-12')) and not R.fast(row(c='1888-12',f='1889-12-05')))
ok('a bare year, then the next January, is not surely fast',not R.fast(row(c='1892',f='1893-01')))
ok('twelve months apart without the days carries no mark',not R.seems(row(c='1892-06',f='1893-06'),ALB))
ok('two bare years in a row are not surely fast',not R.fast(row(c='1892',f='1893')))
ok('a bare year at both ends, the same year, is fast',R.fast(row(c='1892',f='1892')))
# ---- cold months and the mark
ok('June to February in Albany crosses three cold months: December, January, February',R.cold(row(c='1892-06',f='1893-02'),ALB)==[12,1,2],R.cold(row(c='1892-06',f='1893-02'),ALB))
ok('April to November crosses none (November is 40.5)',R.cold(row(c='1892-04',f='1892-11'),ALB)==[])
ok('March to October has one, at its start',R.cold(row(c='1892-03',f='1892-10'),ALB)==[3])
ok('without months at both ends the cold months are not known',R.cold(row(c='1892',f='1893-02'),ALB) is None)
ok('"Seems impossible": fast, with two or more cold building months',R.seems(row(c='1892-06',f='1893-02'),ALB))
ok('not for one cold month at the edge',not R.seems(row(c='1892-03',f='1892-10'),ALB))
ok('not for a slow build, however cold',not R.seems(row(c='1892-06',f='1894-02'),ALB))
ok('not where it is warm',not R.seems(row(c='1892-06',f='1893-02'),[60]*12))
ok('and not with no station to go by',not R.seems(row(c='1892-06',f='1893-02'),None))
# The mark is about mortar in the cold, so it is not for a building a source says is wood, log or canvas (the owner, December 8,
# 2026, of the Modern Woodmen Sanatorium's tent cottages: "that was only applying for stone and masonry constructions, not wood
# cabins and cottages"). A wall with any masonry in it, or no material on record, is judged as before.
_W=row(c='1892-06',f='1893-02')
ok('walls on record as wood, log or canvas and nothing else are light',all(R.light(m) for m in ('wood','log','log; wood','wood; canvas','canvas')))
ok('any masonry among them, or nothing on record, is not',not any(R.light(m) for m in ('stone; wood','brick','wood; brick','concrete block','',None)))
# metal walls have no mortar in them either (a research pass, December 22, 2026: iron lighthouses and even a steel lightship came out "Seems impossible")
ok('walls on record as iron, cast iron, steel or metal and nothing else are light too',all(R.light(m) for m in ('cast iron','iron','steel','metal','steel; wood','cast iron; iron')),[m for m in ('cast iron','iron','steel','metal','steel; wood','cast iron; iron') if not R.light(m)])
ok('metal with any masonry beside it is judged as before: a brick-lined iron tower, a steel frame with stone walls',not any(R.light(m) for m in ('cast iron; brick','steel; stone','metal; concrete','iron; granite')))
ok('coquina is laid in mortar: it is masonry',not R.light('coquina'))
ok('no mark for a fast winter build that is all wood',not R.seems(_W,ALB,'wood') and not R.seems(_W,ALB,'wood; canvas'))
ok('the mark stays where the walls have stone or brick in them',R.seems(_W,ALB,'stone; wood') and R.seems(_W,ALB,'brick'))
ok('and stays where no material is on record',R.seems(_W,ALB,'') and R.seems(_W,ALB))
_bw=R.site(_W,ALB,'Albany Ap, NY','wood'); _bb=R.site(_W,ALB,'Albany Ap, NY','brick')
ok('a wooden building still shows its build time, that it was fast, and the cold months; only the mark is left off',_bw.get('q')==1 and len(_bw.get('cm') or [])>=2 and _bw.get('i') is None and _bw['t']==_bb['t'],_bw)
ok('the same dates on a brick building carry the mark',_bb.get('i')==1)
import factrule as _FR
ok('canvas can be recorded as a wall material, and tent is not a word for it',_FR.clean('material','wood; canvas')=='wood; canvas' and _FR.clean('material','tent') is None and R.light(_FR.clean('material','canvas; wood')))
ok('iron and coquina can be recorded as wall materials (St. Augustine is built of coquina; a wrought-iron light is not cast iron)',_FR.clean('material','iron')=='iron' and _FR.clean('material','coquina')=='coquina' and _FR.clean('material','Coquina; wood')=='coquina; wood',(_FR.clean('material','iron'),_FR.clean('material','coquina')))
# ---- what the site carries
b=R.site(row('1892-04','1892-06-14','1893-02',note='A marker gives 1894.'),ALB,'Albany Ap, NY')
ok('the site record has the dates, the finish word, how it is known and the note',b['g']=='1892-04' and b['c']=='1892-06-14' and b['f']=='1893-02' and b['k']=='dedicated' and b['w']==HOW and b['n']=='A marker gives 1894.',b)
ok('and the build time, the mark, the cold months and the station',b['lo']==8 and b['hi']==8 and b['s']=='stone' and b['q']==1 and b['i']==1 and b['cm']==[12,1,2] and b['st']=='Albany Ap, NY',b)
b=R.site(row(c='1892',f='1893'),ALB,'Albany Ap, NY')
ok('a build that is not surely fast carries no mark',b.get('q') is None and b.get('i') is None and b['lo']==1 and b['hi']==23,b)
# ---- "work began": a third kind of start, for a source that says construction began on a date and names no cornerstone or groundbreaking
#      (the owner, November 30, 2026: "it's better to have the information on there and have it just say that it's not the same quality")
BG=('','','1886-12-15','completed',HOW,'','1886-07-05')
ok('a row may carry a seventh part, the day work began, and the old six-part rows still stand',R.row_problem(BG) is None and R.row_problem(row(c='1892-06',f='1893-02')) is None)
ok('with no cornerstone and no groundbreaking the clock starts when work began',(R.span(BG) or {}).get('from')=='begun' and R.span(BG)['hi']==5 and R.fast(BG),R.span(BG))
ok('the line says so in plain words',R.words(BG)=='Built in 5 months: work begun July 5, 1886, completed December 15, 1886',R.words(BG))
ok('a cornerstone or a groundbreaking is still the start when there is one',R.span(('','1886-09','1886-12-15','completed',HOW,'','1886-07-05'))['from']=='stone' and R.span(('1886-08','','1886-12-15','completed',HOW,'','1886-07-05'))['from']=='ground')
ok('work that began after the finish is refused, and so is a begun that is not a date',bool(R.row_problem(('','','1886-12-15','completed',HOW,'','1887-01'))) and bool(R.row_problem(('','','1886-12-15','completed',HOW,'','summer 1886'))))
ok('a start alone is worth a row',R.row_problem(('','','','',HOW,'','1908-06')) is None and R.words(('','','','',HOW,'','1908-06'))=='Work begun June 1908',R.words(('','','','',HOW,'','1908-06')))
_bd=R.site(('','','1887-03-15','completed',HOW,'','1886-10-05'),ALB,'Albany Ap, NY')
ok('the place is told where the clock starts, so the page can say a "began" is a looser date; such a build can be fast and can earn the mark',_bd.get('s')=='begun' and _bd.get('b')=='1886-10-05' and _bd.get('q')==1 and _bd.get('i')==1 and R.site(BG,ALB,'Albany Ap, NY').get('i') is None,_bd)
ok('a looked row may have seven parts too',R.looked(('','','','','Looked: a year only, by Wikipedia and the form','','')) and not R.looked(BG))
# ---- a place somebody looked at and found no date for (so the hourly job does not look again), and which places the job asks about
LK=('','','','','Looked: Wikipedia and the Register form give only the year 1904','')
ok('a row with no date that says what was read is a record that somebody looked',R.row_problem(LK) is None and R.looked(LK) and not R.looked(row(c='1892-06',f='1893-02')))
ok('no date and no "Looked:" is still refused',bool(R.row_problem(('','','','','Wikipedia gives only the year 1904',''))) and bool(R.row_problem(('','','','','Looked: x',''))))
ok('a looked row puts nothing on the place',R.site(LK,ALB,'Albany Ap, NY') is None)
ok('the job asks about buildings that stand or are ruins, not thin landmark pins, towns, LiDAR finds or places that are gone',
   R.wants(dict(id='a',st='standing',cat='civic')) and R.wants(dict(id='b',st='ruins',cat='industry')) and not R.wants(dict(id='lm-x',st='standing',cat='landmark'))
   and not R.wants(dict(id='c',st='standing',cat='town')) and not R.wants(dict(id='d',st='traces',cat='lidar')) and not R.wants(dict(id='e',st='gone',cat='civic')) and not R.wants(dict(id='f',st='standing',cat='civic',bd={'t':'x'})))
ok('built over one to three calendar years, with a source to read, comes first',R.rank(dict(years='1903–1904',links=[['w','u']]))==0 and R.rank(dict(years='1904',links=[['w','u']]))==0
   and R.rank(dict(years='1888–1897',links=[['w','u']]))==1 and R.rank(dict(years='1904',links=[]))==2,[R.rank(dict(years='1903–1904',links=[['w','u']])),R.rank(dict(years='1888–1897',links=[['w','u']])),R.rank(dict(years='1904',links=[]))])
# ---- a page that would not open is not "looked, nothing found" (the owner, December 3, 2026: "I don't want to skip over places for no reason")
import lookrule as L
ok('a look that read its sources is not a failed page',not L.failed('Wikipedia and the county history give only the year 1894'))
ok('an error code, a page that would not open, a reset, a timeout and a rate limit are failed pages',all(L.failed(t) for t in ('The library page answered 403; nothing else was read','the state museum page would not open','Wikipedia would not load from here','the connection was reset','the request timed out',"the county page couldn't be reached",'Wikipedia did not answer (rate-limited)','the page refused the reader','HTTP 429 from the archive','SAH Archipedia could not be opened')))
# "leadq.py done refuses an outcome whose words hold a number such as 500, taking it for a web error" (a research pass, December 27, 2026)
ok('a count, a distance, a price, a house number or a survey number is not a failed page',not any(L.failed(t) for t in ('The hall seats 500 and stands on Main Street','About 500 feet north of the bridge, gone by 1960','Sold for $500 in 1901 and razed','It stood at 500 Main and burned in 1922','Some 403 acres of the farm remain','No. 403 in the county survey; demolished 1975','a mill of 502 spindles, taken down in 1930','The hall seated 500. It burned in 1931','on Route 403, north of the village','It stands beside NY 403.','over the door, 403; the stone is gone')),[t for t in ('The hall seats 500 and stands on Main Street','About 500 feet north of the bridge, gone by 1960','Sold for $500 in 1901 and razed','It stood at 500 Main and burned in 1922','Some 403 acres of the farm remain','No. 403 in the county survey; demolished 1975','a mill of 502 spindles, taken down in 1930','The hall seated 500. It burned in 1931','on Route 403, north of the village','It stands beside NY 403.','over the door, 403; the stone is gone') if L.failed(t)])
ok('an error code said as one is still a failed page',all(L.failed(t) for t in ('The page answered 500','courthouses.co gave 403','got a 403 from the society page','403 Forbidden','the site returned 502 twice','The archive: 503.','Wikipedia 429; the record gave no text','dailyorange.com 403; Wikipedia gives only 1911','Wikipedia has no dates; NPS 503; HMdb not tried','NPS form 504','nh.gov bridge page 403; other pages read give only the year','the county page refused, 403')),[t for t in ('The page answered 500','courthouses.co gave 403','got a 403 from the society page','403 Forbidden','the site returned 502 twice','The archive: 503.','Wikipedia 429; the record gave no text','dailyorange.com 403; Wikipedia gives only 1911','Wikipedia has no dates; NPS 503; HMdb not tried','NPS form 504','nh.gov bridge page 403; other pages read give only the year','the county page refused, 403') if not L.failed(t)])
ok('a block of shops, a blockhouse, a year and a street number are not failed pages',not any(L.failed(t) for t in ('HMdb says the block dates to 1894','the first cabins and blockhouses','built in 1403 by the abbey','at 4031 Main Street, opened 1904','5021 places in the county list')))
LK=row(k='',how='Looked: the county history gives only the year 1894'); LF=row(k='',how='Looked: the library page refused the reader (403); nothing else was read'); LT=row(k='',how='Later: the parish page would not open, twice')
ok('a row that says its page failed is to be tried again, whichever word it begins with',R.later(LF) and R.later(LT) and not R.later(LK) and not R.later(row(c='1892-06')))
ok('a "Later:" row is a valid row with no date',R.row_problem(LT) is None and bool(R.row_problem(row(k='',how='Later: x'))) and R.site(LT,ALB,'Albany Ap') is None)
DT=row(c='1892-06-14',f='1893-02')
_m=lambda fr:R.merge(fr)
ok('a row with dates wins over a look, whichever file comes first',_m([('tools/built_aaaa.py',{'x':DT}),('tools/built_zzzz.py',{'x':LT})])[0]['x']==DT and _m([('tools/built_aaaa.py',{'x':LT}),('tools/built_zzzz.py',{'x':DT})])[0]['x']==DT and _m([('tools/built_aaaa.py',{'x':LK}),('tools/built_zzzz.py',{'x':DT})])[0]['x']==DT and _m([('tools/built_aaaa.py',{'x':DT}),('tools/built_zzzz.py',{'x':LK})])[0]['x']==DT)
ok('a look that read its sources wins over a failed page',_m([('tools/built_aaaa.py',{'x':LK}),('tools/built_zzzz.py',{'x':LT})])[0]['x']==LK and _m([('tools/built_aaaa.py',{'x':LF}),('tools/built_zzzz.py',{'x':LK})])[0]['x']==LK)
ok('the tries are counted across files',_m([('tools/built_aaaa.py',{'x':LF,'y':LK}),('tools/built_zzzz.py',{'x':LT})])[1]=={'x':2})
_S=[dict(id=i,st='standing',cat='civic') for i in 'pqrst']
_W=[s['id'] for s in R.waiting(_S,[('tools/built_aaaa.py',{'q':LK,'r':LF,'s':LF,'t':DT}),('tools/built_zzzz.py',{'s':LT})])]
ok('handed out: a place nobody looked at, and one whose page failed once; not one that was read, one that failed twice, or one with dates',sorted(_W)==['p','r'],_W)
# ---- the tool's two commands for the hourly job, in a scratch copy
import tempfile,shutil,subprocess,json,re as _re
_d=tempfile.mkdtemp(); _T=os.path.join(_d,'tools'); os.makedirs(_T); os.makedirs(os.path.join(_d,'build')); os.makedirs(os.path.join(_d,'src'))
for _f in('steady.py','built.py','builtrule.py','normals.py','lookrule.py','facts.py','factrule.py'): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),_f),_T)
json.dump([],open(os.path.join(_d,'src','normals.json'),'w'))
json.dump([dict(id='a-library',name='A Library',town='X',st='standing',cat='civic',years='1903–1904',lat=42,lon=-73,links=[['Wikipedia: A Library','https://example.org/a']],story='The cornerstone was laid in 1903.'),
           dict(id='b-mill',name='B Mill',town='X',st='ruins',cat='industry',years='1850–1890',lat=42,lon=-73,links=[['A page','https://example.org/b']]),
           dict(id='c-town',name='C Town',town='X',st='gone',cat='town',years='1800',lat=42,lon=-73,links=[]),
           dict(id='d-hall',name='D Hall',town='X',st='standing',cat='civic',years='1910',lat=42,lon=-73,links=[['p','https://example.org/d']],bd={'t':'Cornerstone 1910'}),
           dict(id='e-church',name='E Church',town='X',st='standing',cat='worship',years='1850–1890',lat=42,lon=-73,links=[['The parish','https://example.org/e']]),
           dict(id='f-store',name='F Store',town='X',st='standing',cat='landmark',years='1850–1890',lat=42,lon=-73,links=[['p','https://example.org/f']])],open(os.path.join(_d,'build','sites.json'),'w'))
def _run(*a): return subprocess.run([sys.executable,os.path.join(_T,'built.py')]+list(a),capture_output=True,text=True,cwd=_d)
_r=_run('next','5'); _o=_r.stdout
ok('next lists the places that wait, short builds first, with their sources, and leaves out towns and places that have dates',_r.returncode==0 and _o.find('a-library')>=0 and _o.find('b-mill')>_o.find('a-library') and 'c-town' not in _o and 'd-hall' not in _o and 'https://example.org/a' in _o,(_o+_r.stderr)[-300:])
_r=_run('none','b-mill','The page gives 1850 for the first mill and nothing closer'); _fs=[f for f in os.listdir(_T) if _re.fullmatch(r'built_[a-z]{4}\.py',f)]
ok('none records that somebody looked, in this workspace\'s own file',_r.returncode==0 and len(_fs)==1 and 'Looked: The page gives 1850' in open(os.path.join(_T,_fs[0])).read() if _fs else False,(_r.stdout+_r.stderr)[-200:])
_r=_run('set','a-library','--begun','1903-04-02','--done','1904-01','--kind','opened','--how','The library history page says construction began on April 2, 1903 and it opened in January 1904')
_txt=open(os.path.join(_T,_fs[0])).read() if _fs else ''
ok('set takes --begun and writes it as the seventh part',_r.returncode==0 and "'1903-04-02')" in _txt and 'work begun April 2, 1903' in _r.stdout,(_r.stdout+_r.stderr)[-300:])
_r=_run('none','b-mill','Looked: looked: the page gives 1850 for the first mill and nothing closer'); _txt=open(os.path.join(_T,_fs[0])).read() if _fs else ''
ok('a session that types "Looked:" itself does not get it twice',_r.returncode==0 and "'Looked: the page gives 1850" in _txt and 'Looked: Looked' not in _txt and 'Looked: looked' not in _txt,_txt[-260:])
_r=_run('next','5'); ok('a place somebody looked at, or that has dates now, is not handed out again',_r.returncode==0 and 'b-mill' not in _r.stdout and 'a-library' not in _r.stdout,_r.stdout[-200:])
_r=_run('none','no-such-place','nothing found anywhere at all'); ok('none refuses an id that is not a place',_r.returncode!=0)
_r=_run('none','e-church','The parish page answered 403 and nothing else was read'); ok('none refuses to close a place whose page did not open, and names the other command',_r.returncode!=0 and 'built.py later' in (_r.stdout+_r.stderr) and 'e-church' not in open(os.path.join(_T,_fs[0])).read(),(_r.stdout+_r.stderr)[-300:])
_r=_run('later','e-church','The parish page answered 403; no other source'); ok('later records the failed page',_r.returncode==0 and "'Later: The parish page answered 403" in open(os.path.join(_T,_fs[0])).read() and 'again' in _r.stdout,(_r.stdout+_r.stderr)[-300:])
_r=_run('next','9'); ok('a place whose page failed once is handed out again, after the fresh ones, with what failed',_r.returncode==0 and 'e-church' in _r.stdout and 'tried before' in _r.stdout and _r.stdout.find('f-store')<_r.stdout.find('e-church'),_r.stdout[-400:])
_r=_run('list'); ok('list says which places are to be tried again',_r.returncode==0 and _re.search(r'e-church\s+to try again',_r.stdout) is not None and _re.search(r'b-mill\s+looked, no date found',_r.stdout) is not None,_r.stdout[-300:])
open(os.path.join(_T,'.built_key'),'w').write('zzzz')      # another session, another day
_r=_run('later','e-church','The parish page timed out again and the diocese page gives no date'); _two=[f for f in sorted(os.listdir(_T)) if _re.fullmatch(r'built_[a-z]{4}\.py',f) and 'e-church' in open(os.path.join(_T,f)).read()]
ok('the second failure goes in that session\'s own file, beside the first',_r.returncode==0 and len(_two)==2 and 'built_zzzz.py' in _two,(_two,(_r.stdout+_r.stderr)[-200:]))
ok('and the tool says the place has been tried twice and will rest',_re.search(r'twice|second',_r.stdout) is not None and 'not be handed out' in _r.stdout,_r.stdout[-200:])
_r=_run('next','9'); ok('a place whose page failed twice is not handed out a third time',_r.returncode==0 and 'e-church' not in _r.stdout,_r.stdout[-300:])
open(os.path.join(_T,'built_oldx.py'),'w').write("BUILT={\n 'f-store':('','','','','Looked: the county page refused the reader (403); nothing else read',''),\n}\n")
_r=_run('next','9'); ok('an older record that says its page failed puts the place back in the queue',_r.returncode==0 and 'f-store' in _r.stdout and 'tried before' in _r.stdout,_r.stdout[-300:])
# `next N --tried`: only the places behind a page that would not open, the ones left to rest after two tries among them. It is for a session
# that has another road to those pages (the owner's own browser, December 2026), so the count of earlier tries does not shut them out.
_r=_run('next','9','--tried'); _o=_r.stdout
ok('next --tried lists the places whose page failed, the one tried twice too, and none that nobody has tried',_r.returncode==0 and 'e-church' in _o and 'f-store' in _o and 'tried before' in _o and 'a-library' not in _o and 'b-mill' not in _o and 'c-town' not in _o,_o[-500:]+_r.stderr[-200:])
ok('and its first line says what the list is',_re.search(r'^2 place\(s\) wait behind a page that would not open',_o) is not None,_o[:160])
_r=_run('next','1','--tried'); ok('next 1 --tried hands out one',_r.returncode==0 and len(_re.findall(r'(?m)^[a-z][a-z0-9-]+$',_r.stdout))==1,_r.stdout[-300:])
# The fewest failed tries first, and four failures in all is the end (December 21, 2026, the day the owner set the browser job to run
# every hour). The list came in a random order and held every failed place for ever, so a page behind a robot check, which no run may
# pass, was drawn again and again while places nobody had tried a second road to waited, and the pile could never run dry.
_firsts={(_re.findall(r'(?m)^[a-z][a-z0-9-]+$',_run('next','1','--tried').stdout) or ['?'])[0] for _i in range(8)}
ok('next --tried hands out the place with the fewest failed tries first, every time',_firsts=={'f-store'},_firsts)
for _k in ('tryc','tryd'): open(os.path.join(_T,'built_%s.py'%_k),'w').write("BUILT={\n 'e-church':('','','','','Later: the parish page showed a robot check in the browser too',''),\n}\n")
_r=_run('next','9','--tried'); _o=_r.stdout
ok('a place whose page has failed four times in all is left out of the --tried list',_r.returncode==0 and 'e-church' not in _o and 'f-store' in _o and _re.search(r'^1 place\(s\) wait behind a page that would not open',_o) is not None,_o[:300])
open(os.path.join(_T,'.built_key'),'w').write('aaab')      # a file that sorts before the others
_r=_run('set','e-church','--stone','1889-05-04','--done','1890-06','--kind','dedicated','--how','The diocese history, page 40, gives both dates'); _r2=_run('list')
ok('dates found on a later try win over the failed looks, whichever file they are in',_r.returncode==0 and os.path.exists(os.path.join(_T,'built_aaab.py')) and _re.search(r'e-church\s+Built in',_r2.stdout) is not None,(_r.stdout+_r.stderr)[-200:]+_r2.stdout[-200:])
_r=_run('later','a-library','the page would not open this time'); ok('later leaves alone a place that has dates',_r.returncode!=0)
# a fact the same source gives rides along with the dates (December 5, 2026)
open(os.path.join(_d,'.factskey'),'w').write('test'); import lookrule as _LF
_r=_run('none','f-store','The town history gives 1850 only; it says the store burned in 1871 and was rebuilt','--fact','fire','1871 rebuilt')
_ff=os.path.join(_T,'facts_test.py'); _fr=_LF.read(_ff,'FACTS')[0][1] if os.path.exists(_ff) else {}
ok('none takes a fire along, with the same source',_r.returncode==0 and _fr.get('f-store',{}).get('fire',('',))[0]=='1871 rebuilt',(_r.stdout+_r.stderr)[-300:])
_r=_run('set','e-church','--stone','1850-06-01','--how','The parish history: cornerstone laid June 1, 1850 by the Grand Lodge','--fact','laid_by','the Grand Lodge of New York','--fact','masonic','cornerstone')
_fr=_LF.read(_ff,'FACTS')[0][1] if os.path.exists(_ff) else {}
ok('set takes who laid the cornerstone along',_r.returncode==0 and _fr.get('e-church',{}).get('laid_by',('',))[0]=='the Grand Lodge of New York' and _fr['e-church']['masonic'][0]=='cornerstone',(_r.stdout+_r.stderr)[-300:])
shutil.rmtree(_d)
# ---- how many `next` hands out: 25 when a run asks for 25, and never more. It was cut to 12 for a day on a stale note; the runs' own records
#      showed they finished 25, and at 12 they asked twice (December 7, 2026)
_d=tempfile.mkdtemp(); _T=os.path.join(_d,'tools'); os.makedirs(_T); os.makedirs(os.path.join(_d,'build')); os.makedirs(os.path.join(_d,'src'))
for _f in('steady.py','built.py','builtrule.py','normals.py','lookrule.py','facts.py','factrule.py'): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),_f),_T)
json.dump([],open(os.path.join(_d,'src','normals.json'),'w'))
json.dump([dict(id='w-%02d'%i,name='W %d'%i,town='X',st='standing',cat='civic',years='1903–1904',lat=42,lon=-73,links=[['p','https://example.org/w%d'%i]]) for i in range(40)],open(os.path.join(_d,'build','sites.json'),'w'))
_n=lambda o:len(_re.findall(r'^w-\d\d$',o,_re.M))
_r=_run('next','25'); ok('next 25 hands out 25 places',_r.returncode==0 and _n(_r.stdout)==25 and 'Here are 25:' in _r.stdout,(_n(_r.stdout),_r.stderr[-200:]))
_r=_run('next','40'); ok('next never hands out more than 25, whatever is asked',_r.returncode==0 and _n(_r.stdout)==25,(_n(_r.stdout),_r.stderr[-200:]))
_r=_run('next','8'); ok('next hands out fewer when fewer are asked for',_r.returncode==0 and _n(_r.stdout)==8,(_n(_r.stdout),_r.stderr[-200:]))
shutil.rmtree(_d)
# ---- the weather station: none is better than one far away (the owner, November 30, 2026: "60 miles seems about good")
import normals as NMt
_N=[['Near Ap',42.0,-73.0,ALB],['Far Ap',45.0,-67.0,ALB]]
ok('the nearest station is used when it is within 60 miles',(NMt.nearest(_N,42.3,-73.2) or [''])[0]=='Near Ap')
ok('a place more than 60 miles from every station gets none, so no cold months and no mark are worked out for it',NMt.nearest(_N,45.6,-62.0) is None and NMt.nearest(_N,43.8,-66.1) is None,NMt.nearest(_N,45.6,-62.0))
ok('with no station a fast winter build has its build time and no mark',(lambda b:b.get('q')==1 and 'cm' not in b and b.get('i') is None)(R.site(row(c='1892-06',f='1893-02'),None,'')))
# ---- the words
ok('months in words',R.words(row('1892-04','1892-06-14','1893-02'))=='Built in 8 months: cornerstone June 14, 1892, dedicated February 1893',R.words(row('1892-04','1892-06-14','1893-02')))
ok('from the groundbreaking',R.words(row(g='1892-04',f='1893-02',k='opened'))=='Built in 10 months: ground broken April 1892, opened February 1893',R.words(row(g='1892-04',f='1893-02',k='opened')))
ok('bare years',R.words(row(c='1892',f='1893',k='completed'))=='Built in under 2 years: cornerstone 1892, completed 1893',R.words(row(c='1892',f='1893',k='completed')))
ok('one date only',R.words(row(c='1892-06-14'))=='Cornerstone June 14, 1892')
ok('over a year',R.words(row(c='1892-06',f='1894-09'))=='Built in 2 years 3 months: cornerstone June 1892, dedicated September 1894',R.words(row(c='1892-06',f='1894-09')))
print('\n%d FAILED'%len(fails) if fails else '\nbuilt test passed'); sys.exit(1 if fails else 0)
