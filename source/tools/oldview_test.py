#!/usr/bin/env python3
"""Checks for old views of towns (tools/oldview.py; the owner, December 11, 2026: "for the historical towns, like the green
dots, if we could put like an old photo of them, like an early 1900s, mid 1800s photo, showing the old town"). Nothing
here asks the network.
   python3 tools/oldview_test.py"""
import sys,os,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
os.environ.pop('ATLAS_COMMONS_TOKEN',None)      # the tests make up their own settings; a real access key in this environment is not used
import oldview as O, photo_find as pf
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:220]+']') if detail!='' else ''))
    if not cond: fails.append(name)
# 1. when a photograph was taken, read from the words of its own record and never typed
for text,want in (('1890-06-01','1890'),('1890','1890'),('circa 1905','about 1905'),('c. 1905','about 1905'),('ca. 1905','about 1905'),('about 1905','about 1905'),
                  ('between 1900 and 1910','1900 to 1910'),('1900-1910','1900 to 1910'),('1900s','1900s'),('Taken on 4 July 1898','1898'),('1905 (published 1907)','1905'),
                  ('circa 1880-1890','about 1880 to 1890'),('1930','1930')):
    ok('a record that says "%s" is shown as "%s"'%(text,want),O.when(text)==want,O.when(text))
# the New York Public Library's records give a doubtful span and the day the scan was published; the span is the date, said as doubtful
for text,want in (('Coverage: 1870?-1900?. Source Imprint: 1870?-1900?. Digital item published 6-30-2010; updated 2-12-2020','about 1870 to 1900'),('Coverage: [1860?-1880?]. Source Imprint: [1860?-1880?]. Digital item published 6','about 1860 to 1880'),('1905?','about 1905'),('[ca. 1890]','about 1890')):
    ok('a record that says "%s" is shown as "%s"'%(text[:40],want),O.when(text)==want,O.when(text))
for text in ('2003-10-16 06:00','1931','1955-01-01','early 20th century','','unknown date','1750','taken 2015, building of 1890','1890 or 1990'):
    ok('a record that says "%s" gives no old view'%text,O.when(text) is None,O.when(text))
# Commons writes a date twice: the words, then the same date for machines ("date QS:P571,+1500-00-00T00:00:00Z/6,..."), in which a
# span carries its CENTURY as a year of its own (+1500, +1950). Only the words are the date: the first batch lost every Library of
# Congress photograph dated "between 1890 and 1900" to that second half (found December 12, 2026).
for text,want in (('between 1910 and 1920date QS:P,+1950-00-00T00:00:00Z/7,P1319,+1910-00-00T00:00:00Z/9,P1326,+1920-00-00T00:00:00Z/9','1910 to 1920'),
                  ('between 1890 and 1900date QS:P571,+1500-00-00T00:00:00Z/6,P1319,+1890-00-00T00:00:00Z/9,P1326,+1900-00-00T00:00:00Z/9','1890 to 1900'),
                  ('circa 1898date QS:P571,+1898-00-00T00:00:00Z/9,P1480,Q572790','about 1898'),('1890sdate QS:P,+1890-00-00T00:00:00Z/8','1890s'),
                  ('between circa 1898 and circa 1900date QS:P571,+1500-00-00T00:00:00Z/6,P1319,+1898-00-00T00:00:00Z/9','about 1898 to 1900')):
    ok('a record that says "%s" is shown as "%s"'%(text[:44],want),O.when(text)==want,O.when(text))
for text in ('between 1920 and 1950date QS:P,+1950-00-00T00:00:00Z/7,P1319,+1920-00-00T00:00:00Z/9','2011date QS:P571,+2011-00-00T00:00:00Z/9','date QS:P571,+1890-00-00T00:00:00Z/9'):
    ok('the machine half never makes a date: "%s" gives no old view'%text[:40],O.when(text) is None,O.when(text))
# "after 1898" is not 1898: the New York Public Library dates its Detroit Publishing postcards that way, and the label says what the record says
for text,want in (('after 1898date QS:P,+1898-00-00T00:00:00Z/7,P1319,+1898-00-00T00:00:00Z/9','after 1898'),('before 1900','before 1900'),('not before 1905','after 1905'),('after 1935',None),('before 1830',None)):
    ok('a record that says "%s" is shown as "%s"'%(text[:20],want),O.when(text)==want,O.when(text))
ok('"after 1898" is a time a row may carry',O.WHEN.fullmatch('after 1898') and O.WHEN.fullmatch('before 1900') and not O.WHEN.fullmatch('after about 1898') and not O.WHEN.fullmatch('sometime'))
# what Commons is asked, in order: the place's own name, then the town and state as one phrase (a village that shares a great
# city's name, Antwerp or Hamburg, was drowned by that city's pictures when asked for word by word), then the looser asks
AN=dict(id='antwerp-ny',name='Village of Antwerp Historic District',town='Antwerp, NY',lat=44.2,lon=-75.6,reg='alb',cat='town',st='standing')
Q=O.asks(AN)
ok('a district is asked for by its own name first',Q[0].startswith('"Village of Antwerp" New York'),Q[0][:60])
ok('then the town and the state as one phrase, in full or by its letters',Q[1].startswith('"Antwerp, New York" OR "Antwerp, NY"'),Q[1][:70])
ok('a place with no name of its own begins with that phrase',O.asks(dict(AN,name='Antwerp'))[0].startswith('"Antwerp, New York" OR "Antwerp, NY"'),O.asks(dict(AN,name='Antwerp'))[0][:60])
ok('no ask is made twice',len(set(Q))==len(Q) and len(Q)<=5,len(Q))
# ---- how a state is spelled on an old card (December 23, 2026, from research threads looking for old views in Washington, New Hampshire and New Jersey)
from states import STATES as _ST
_R={st['k']:[c for c,l in st['regions']][0] for st in _ST}
# (a) "Washington, D.C." is how nearly every photograph names the District, and it was neither asked for nor taken as naming the state
GT=dict(id='georgetown-historic-district-dc',name='Georgetown Historic District',town='Washington',lat=38.905,lon=-77.063,reg=_R['dc'],cat='town',st='standing')
ok('"D.C." after a comma names the District of Columbia, with or without a space or the last stop',all(O.state_named(x,'District of Columbia') for x in ('Georgetown, Washington, D.C., about 1900','Pennsylvania Avenue, Washington, D. C.','View of Washington, D.C','Georgetown, DC')),[x for x in ('Georgetown, Washington, D.C., about 1900','Pennsylvania Avenue, Washington, D. C.','View of Washington, D.C','Georgetown, DC') if not O.state_named(x,'District of Columbia')])
ok('and a file that names no state still does not',not O.state_named('Washington Street, looking north','District of Columbia') and not O.state_named('Washington, Dc Comics','District of Columbia'))
QG=O.asks(GT)
ok('the town-and-state ask includes "Washington, D.C."',any('"Washington, D.C."' in q and '"Washington, District of Columbia"' in q for q in QG),QG[:2])
# (c) the stereograph and postcard publishers printed "Keene, N.H." and "Salem, N.J."; those spellings were recognised on a file and never asked for
KE=dict(AN,id='keene-nh',name='Keene',town='Keene, NH',reg=_R['nh']); SA=dict(AN,id='salem-nj',name='Salem',town='Salem, NJ',reg=_R['nj']); NO=dict(AN,id='northampton-ma',name='Northampton',town='Northampton, MA',reg=_R['ma']); OH=dict(AN,id='marietta-oh',name='Marietta',town='Marietta, OH',reg=_R['oh'])
ok('New Hampshire and New Jersey are asked for as the old cards print them',O.asks(KE)[0].startswith('"Keene, New Hampshire" OR "Keene, NH" OR "Keene, N.H."') and O.asks(SA)[0].startswith('"Salem, New Jersey" OR "Salem, NJ" OR "Salem, N.J."'),(O.asks(KE)[0][:70],O.asks(SA)[0][:70]))
ok('and so is every state with an old short form: "Northampton, Mass."',O.asks(NO)[0].startswith('"Northampton, Massachusetts" OR "Northampton, MA" OR "Northampton, Mass."'),O.asks(NO)[0][:80])
ok('a state with no old short form is asked for as before',O.asks(OH)[0].startswith('"Marietta, Ohio" OR "Marietta, OH" -'),O.asks(OH)[0][:60])
ok('no ask is longer than Commons takes (300 letters), and none is made twice',all(len(q)<=300 for s in (GT,KE,SA,NO,OH,AN) for q in O.asks(s)) and all(len(set(O.asks(s)))==len(O.asks(s)) for s in (GT,KE)),max(len(q) for s in (GT,KE,SA,NO,OH,AN) for q in O.asks(s)))
# ---- a place asked for by a name of one word (December 23, 2026)
# (b) a district of one word (Georgetown, Pullman, Gastown) or a vanished hamlet (Dyea, Jayville) was never asked for by its own name,
#     and a photograph that named only it ("Georgetown, D.C.") was turned away for not naming the town
ok('a one-word district is asked for by its own name first, as a phrase with its state or its town',QG[0].startswith('"Georgetown, District of Columbia" OR "Georgetown, DC" OR "Georgetown, D.C." OR "Georgetown, Washington"'),QG[0][:120])
DY=dict(id='dyea-townsite',name='Dyea townsite',town='Skagway, AK',lat=59.5,lon=-135.36,reg=_R['ak'],cat='town',st='trace')
ok('so is a vanished hamlet in another town\'s ground',O.asks(DY)[0].startswith('"Dyea, Alaska" OR "Dyea, AK" OR "Dyea, Skagway"'),O.asks(DY)[0][:90])
_gc=dict(title='File:Georgetown, D.C., from the Aqueduct Bridge.jpg',mime='image/jpeg',width=3000,height=2000,lic='Public domain',artist='George N. Barnard',desc='View of Georgetown, D.C.',cats='1860s photographs',date='1865',src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Georgetown.jpg/900px-Georgetown.jpg',page='https://commons.wikimedia.org/wiki/File:Georgetown.jpg',tw=900,th=600)
ok('a photograph that names the district and the state, and not the city, may be offered',O.unfit(_gc,GT,'District of Columbia')=='',O.unfit(_gc,GT,'District of Columbia'))
ok('but one that names neither the district nor the city is still turned away',O.unfit(dict(_gc,title='File:Aqueduct Bridge, D.C.jpg',desc='The Aqueduct Bridge, D.C.'),GT,'District of Columbia')!='')
ok('a place that is the town itself, a direction and a plain word are no name to ask by',all(len(O.asks(dict(AN,name=n,town=tn)))==len(O.asks(dict(AN,name='Antwerp'))) for n,tn in (('Antwerp Historic District','Antwerp, NY'),('West Main Street Historic District','Antwerp, NY'),('Downtown Historic District','Antwerp, NY'))),[O.asks(dict(AN,name=n,town=tn))[0][:50] for n,tn in (('West Main Street Historic District','Antwerp, NY'),('Downtown Historic District','Antwerp, NY'))])
ok('a name of two words is asked for as before',O.asks(dict(AN,name='Gaslamp Quarter Historic District',town='San Diego, CA',reg=_R['ca']))[0].startswith('"Gaslamp Quarter" California'),O.asks(dict(AN,name='Gaslamp Quarter Historic District',town='San Diego, CA',reg=_R['ca']))[0][:60])
ok('with a name of one word the asks are still short enough for Commons, and none is made twice',all(len(q)<=300 for s in (GT,DY) for q in O.asks(s)) and all(len(set(O.asks(s)))==len(O.asks(s)) for s in (GT,DY)),max(len(q) for s in (GT,DY) for q in O.asks(s)))
# a district inside a larger town may take a view of that town's main street (the owner, December 12, 2026: "maybe we're being too
# strict on it" ... "I definitely think you could make it less strict"); the words must then say which street, so nobody takes it for the district
OWL=dict(AN,id='old-west-lawrence',name='Old West Lawrence Historic District',town='Lawrence, KS',reg='ks')
ok('for a district inside a town the tool says a view of the town counts, and what the words must say',"Lawrence" in O.wider(OWL) and 'street' in O.wider(OWL).lower() and 'name' in O.wider(OWL).lower(),O.wider(OWL))
ok('nor does a place that is no part of a town\'s streets: a homestead ruin in the woods is not stood for by the village\'s main street',O.wider(dict(AN,name='Williams Homestead ruins, Swift River Reservation',town='Petersham'))=='' and O.wider(dict(AN,name='Elkhorn Fraternity Hall',town='Boulder'))=='',O.wider(dict(AN,name='Williams Homestead ruins, Swift River Reservation',town='Petersham')))
ok('a square, a streetscape, a quarter and a hill district all get it',all(O.wider(dict(AN,name=n,town=tn))!='' for n,tn in (('Franklin Square','Saratoga Springs'),('Prince William Streetscape (the "Wall Street of Saint John")','Saint John'),('Gaslamp Quarter Historic District','San Diego'),('Quality Hill historic district, Kansas City','Kansas City'),('Hall of Waters Commercial East Historic District, Excelsior Springs','Excelsior Springs'))),[n for n,tn in (('Franklin Square','Saratoga Springs'),('Prince William Streetscape (the "Wall Street of Saint John")','Saint John'),('Gaslamp Quarter Historic District','San Diego'),('Quality Hill historic district, Kansas City','Kansas City'),('Hall of Waters Commercial East Historic District, Excelsior Springs','Excelsior Springs')) if O.wider(dict(AN,name=n,town=tn))==''])
ok('a place that is the town itself gets no such line',O.wider(dict(AN,name='Antwerp'))=='' and O.wider(dict(AN,name='Antwerp Historic District'))=='',O.wider(dict(AN,name='Antwerp Historic District')))
# 2. which candidates may be offered
S=dict(id='deadwood-sd',name='Deadwood Historic District',town='Deadwood, SD',lat=44.3767,lon=-103.7296,reg='sd',cat='town',st='standing')
def cand(**k):
    c=dict(title='File:Deadwood, South Dakota, circa 1890.jpg',mime='image/jpeg',width=3000,height=2000,lic='Public domain',artist='John C. H. Grabill',desc='Deadwood from Mt. Moriah',cats='Deadwood, South Dakota in the 19th century',
           date='1890-06-01',src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Deadwood.jpg/900px-Deadwood.jpg',page='https://commons.wikimedia.org/wiki/File:Deadwood.jpg',tw=900,th=600)
    c.update(k); return c
# a drawn bird's-eye view (the lithographs towns had made of themselves) may stand in when no photograph is there, and its words must say it is drawn
LITHO=cand(title="File:Bird's-eye view of Deadwood, S.D. LOC 75694745.jpg",desc='Perspective map not drawn to scale. LC Panoramic maps (2nd ed.), 536',date='1888',artist='Burleigh Litho')
ok('a drawn bird\'s-eye view is offered',O.unfit(LITHO,S,'South Dakota')=='',O.unfit(LITHO,S,'South Dakota'))
ok('its words must begin "Drawn"',O.words_problem(LITHO,"Bird's-eye view of the town")!='' and O.words_problem(LITHO,"Drawn bird's-eye view of the town")=='',O.words_problem(LITHO,"Bird's-eye view of the town"))
ok('a photograph from a hill that its record calls a bird\'s-eye view needs no such word',O.words_problem(cand(title="File:Bird's-eye view of Deadwood, South Dakota, from Mt. Moriah.jpg"),'The town from Mount Moriah')=='')
ok('an old, free photograph whose words name the town is offered',O.unfit(cand(),S,'South Dakota')=='',O.unfit(cand(),S,'South Dakota'))
ok('one taken in 2003 is not',O.unfit(cand(date='2003-10-16'),S,'South Dakota')!='')
ok('one with no free licence is not',O.unfit(cand(lic='All rights reserved'),S,'South Dakota')!='')
ok('one whose words never name the town is not',O.unfit(cand(title='File:Main street view.jpg',desc='A western town',cats=''),S,'South Dakota')!='')
ok('one of the same name in another state is not',O.unfit(cand(title='File:Deadwood, Oregon, 1900.jpg',desc='Deadwood, Oregon',cats='Deadwood, Oregon'),S,'South Dakota')!='')
# a town's name alone is not enough: "Cuba" is also an island and "Custer" a general (the first live look, December 11, 2026)
CU=dict(S,id='cuba-mo',name='Cuba Main Street Historic District',town='Cuba, MO',reg='mo'); CI=dict(S,id='custer-id',name='Custer ghost town',town='Custer',reg='id'); SA=dict(S,id='sar',name='Franklin Square',town='Saratoga Springs',reg='cap')
ok('a file that names the town but never the state is not offered',O.unfit(cand(title='File:Havana - Obispo Street (1905).jpg',desc='Postcard, Cuba',cats='Havana in the 1900s',date='1905'),CU,'Missouri')!='' and O.unfit(cand(title='File:George Armstrong Custer in Suit.jpg',desc='Custer, bust view',cats='',date='circa 1873'),CI,'Idaho')!='')
ok('the state may be named in full, by its postal letters after a comma, or the old way',all(O.state_named(t,'New York') for t in ('Broadway, Saratoga, N.Y, from the Dennis collection','Broadway, Saratoga Springs, NY','Saratoga Springs, N. Y.','Saratoga, New York')) and O.state_named('Main St., Cuba, Mo.','Missouri') and O.state_named('Custer, Idaho','Idaho'))
ok('letters that only look like a state do not count',not O.state_named('Havana, Cuba, in the morning','Indiana') and not O.state_named('Come to Cuba or stay','Oregon') and not O.state_named('Me and my town','Maine'))
ok('Saratoga for Saratoga Springs: a file naming the town\'s short name and the state is offered',O.unfit(cand(title='File:Broadway, Looking North, Saratoga, N.Y, from Robert N. Dennis collection.jpg',desc='',cats='',date='1865'),dict(SA,town='Saratoga, NY'),'New York')=='')
ok('a painting, a poster or an engraving is not offered: its own words say what it is',all(O.unfit(cand(title='File:%s of Deadwood South Dakota 1890.jpg'%w),S,'South Dakota')!='' for w in ('An allegorical painting','Poster','Engraving','Lithograph')))
ok('a credit is the name alone: no doubled words, no "-- Publisher"',O.by('Unknown artistUnknown artist')=='Unknown photographer' and O.by('Union View Co. -- Publisher')=='Union View Co.' and O.by('Woodward, C. W. (Charles Warren) -- Photographer')=='Woodward, C. W. (Charles Warren)' and O.by('Lawrence & Houseworth, publisher')=='Lawrence & Houseworth' and O.by('Irish, George S. -- Photographer')=='George S. Irish' and O.by('John C. H. Grabill')=='John C. H. Grabill' and O.by('<a href="x">Detroit Publishing Co.</a>')=='Detroit Publishing Co.')
ok('a district inside a city has a name of its own to ask by; a place that is the town has none',O.own_name(dict(name='Gaslamp Quarter Historic District, San Diego'))=='Gaslamp Quarter' and O.own_name(dict(name='Quality Hill historic district, Kansas City'))=='Quality Hill' and O.own_name(dict(name='Old Sacramento and its raised streets'))=='Old Sacramento' and O.own_name(dict(name='Deadwood Historic District'))=='' and O.own_name(dict(name='Custer ghost town'))=='')
ok('a file that names the district and the state, and not the city, is offered',O.unfit(cand(title='File:Gaslamp Quarter, California, Fifth Avenue 1912.jpg',desc='',cats='',date='1912'),dict(S,name='Gaslamp Quarter Historic District, San Diego',town='San Diego',reg='ca'),'California')=='')
ok('a picture out of a scanned book is not offered',O.unfit(cand(desc='Identifier: 1910tripofhmmbat00jame (find matches) Title: The 1910 trip to Deadwood, South Dakota'),S,'South Dakota')!='')
ok('the same picture kept as .jpg, .png and .tif is one candidate',O.stem('File:Congress Hall, Saratoga, N.Y, by Union View Co..png')==O.stem('File:Congress Hall, Saratoga, N.Y, by Union View Co..jpg')==O.stem('File:Congress Hall, Saratoga, N.Y, by Union View Co..tif'))
ok('a map or a plan is not',O.unfit(cand(title='File:Sanborn map of Deadwood South Dakota 1891.jpg'),S,'South Dakota')!='')
ok('a portrait is not: the words of its record say so',O.unfit(cand(title='File:Portrait of Seth Bullock, Deadwood South Dakota 1893.jpg',desc='Studio portrait of Sheriff Seth Bullock'),S,'South Dakota')!='')
# 3. the row a chosen view is kept as
row=('https://upload.wikimedia.org/wikipedia/commons/a/ab/Deadwood.jpg',3000,2000,'John C. H. Grabill','Public domain','https://commons.wikimedia.org/wiki/File:Deadwood.jpg','2026-12-11','old','about 1890','The town from the hill above it')
ok('a well-formed row is accepted',O.row_problem(row)=='',O.row_problem(row))
ok('a "none" row is accepted',O.row_problem(('','2026-12-11','Looked: the three old photographs are portraits'))=='')
bad=lambda k: O.row_problem(tuple(k.get(i,row[i]) for i in range(10)))
ok('a picture from anywhere but Wikimedia Commons is refused',bad({0:'https://example.com/a.jpg'})!='' and bad({5:'https://example.com/page'})!='')
ok('a licence that is not free is refused',bad({4:'All rights reserved'})!='')
ok('a time that is not one the tool writes is refused',bad({8:'long ago'})!='' and bad({8:'1975'})!='' and bad({8:'about 1890'})=='')
ok('words over 90 letters, or with a link in them, are refused',bad({9:'x'*91})!='' and bad({9:'see https://example.com'})!='' and bad({9:''})=='')
ok('how it was found must be "old"',bad({7:'name'})!='')
# 4. kept in a pics file beside the place's other pictures, and neither tool drops the other's rows
T=tempfile.mkdtemp(); f=os.path.join(T,'pics_abcd.py')
pic=('https://upload.wikimedia.org/wikipedia/commons/c/cd/Now.jpg',2000,1500,'A Photographer','CC BY-SA 4.0','https://commons.wikimedia.org/wiki/File:Now.jpg','2026-12-01','name')
pf.write_pick(f,'deadwood-sd',pic); O.write_old(f,'deadwood-sd',row); pf.write_pick(f,'other-place',pic)
P,M=pf._read(f); ok('writing a first picture afterwards keeps the old view',O.read_old(f).get('deadwood-sd')==row and set(P)=={'deadwood-sd','other-place'},O.read_old(f))
import safe_data
ok('the file is still data and nothing else',safe_data.check_file(f)==[],safe_data.check_file(f))
f2=os.path.join(T,'pics_wxyz.py'); newer=row[:6]+('2026-12-12','old','1895','')
O.write_old(f2,'deadwood-sd',newer); O.write_old(f2,'gone-town',('','2026-12-12','Looked: nothing old on Commons under its name'))
A=O.all_old(T)
ok('of two sessions\' choices for one town the later day stands',A.get('deadwood-sd')==newer,A.get('deadwood-sd'))
# 5. what the app is given: the old view goes into the place's gallery, after the first picture, with its time
own=('source/photos/own/deadwood-sd--abcdefabcdef.jpg',1600,1200,'mrrooterBOTG','CC BY 4.0','source/photos/own/deadwood-sd--abcdefabcdef.jpg','2026-12-07','own','A railing',1,44.37,-103.72)
X=pf.merge_more({'deadwood-sd':[own]},{'deadwood-sd','bare-town'},dict(A,**{'bare-town':row,'not-a-place':row}))
ok('a town with other photographs gets the old view first among them, with its time',X['deadwood-sd'][0][:6]==list(newer[:6]) and X['deadwood-sd'][0][10]=='1895' and X['deadwood-sd'][1][6]=='A railing' and len(X['deadwood-sd'][1])==10,X.get('deadwood-sd'))
ok('a town with no other photograph gets a gallery of the old view alone',X.get('bare-town')==[[row[0],3000,2000,row[3],row[4],row[5],'The town from the hill above it',0,None,None,'about 1890']],X.get('bare-town'))
ok('a "none" and a place that does not exist give nothing','gone-town' not in X and 'not-a-place' not in X)
ok('with no old views the gallery list is as it was',pf.merge_more({'deadwood-sd':[own]},{'deadwood-sd'})=={'deadwood-sd':[[own[0],1600,1200,own[3],own[4],own[5],'A railing',1,44.37,-103.72]]})
ok('several names filed the library way are each turned round, and none is said twice',O.by('Fausel, C. (Christian); Burleigh Litho; Fausel, C.')=='C. Fausel; Burleigh Litho',O.by('Fausel, C. (Christian); Burleigh Litho; Fausel, C.'))
ok('one name is as before',O.by('Irish, George S.')=='George S. Irish' and O.by('Alexander Gardner')=='Alexander Gardner' and O.by('Detroit Publishing Co.')=='Detroit Publishing Co.',(O.by('Irish, George S.'),O.by('Detroit Publishing Co.')))
# 6. which places wait: towns only, and not one already looked at
SS=[S,dict(S,id='a-church',cat='worship'),dict(S,id='gone-town',name='Gone Town'),dict(S,id='new-town',name='New Town')]
ok('the queue is the green town dots that nobody has looked at yet',[s['id'] for s in O.waiting(SS,A)]==['new-town'],[s['id'] for s in O.waiting(SS,A)])
# 7. a look ends by saying which allowance at Wikimedia it had (December 22, 2026: the job stopped three days running after
#    "three refusals in a row", and nothing in its report said that the run was not logged in to Commons)
import io,contextlib
if os.path.exists('build/sites.json'):
    q0=pf._T['q']; buf=io.StringIO(); env0=dict(os.environ)
    try:
        for k in ('ATLAS_COMMONS_USER','ATLAS_COMMONS_PASS'): os.environ.pop(k,None)
        pf._S.clear()
        with contextlib.redirect_stdout(buf): O.main(['look','zzz-not-a-place-on-the-map'])
    finally: os.environ.clear(); os.environ.update(env0)
    last=[l for l in buf.getvalue().split('\n') if l.strip()][-1:]
    ok('a look ends with one line saying whether it was logged in to Commons',bool(last) and last[0].startswith('Commons login:') and 'none set' in last[0],buf.getvalue()[-200:])
    ok('and the line before it says where the time went',any(l.startswith('Time:') for l in buf.getvalue().split('\n')),buf.getvalue()[-300:])
    ok('a look at an id that is no town asks Commons nothing',pf._T['q']==q0,pf._T['q']-q0)
# 8. the sheet a session LOOKS at: one tile for every candidate (December 23, 2026: "look" stopped with "cannot write empty image"
#    as soon as it found a picture. The call that keeps a finished tile had slid into the comment at the end of its line, so no
#    tile was kept and the sheet had no size)
from PIL import Image
class _Shot:
    def __init__(self,colour): b=io.BytesIO(); Image.new('RGB',(600,400),colour).save(b,'JPEG'); self.content=b.getvalue()
    def raise_for_status(self): pass
class _Sess:
    def __init__(self): self.asked=[]
    def get(self,u,**k):
        self.asked.append(u)
        if 'Refused' in u: raise OSError('429: refused')
        return _Shot((200,30,30))
_keep=(O.gather,pf._sess,O.time.sleep,os.getcwd()); _se=_Sess(); _tmp=tempfile.mkdtemp(prefix='atlas-oldview-')
try:
    os.chdir(_tmp); O.gather=lambda s:[dict(cand(),when='1890'),dict(cand(title='File:Main Street, Deadwood.jpg',src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Main.jpg/900px-Main.jpg'),when='about 1905'),
                                       dict(cand(title='File:Refused.jpg',src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Refused.jpg/900px-Refused.jpg'),when='1899')]
    pf._sess=lambda: _se; O.time.sleep=lambda n: None; buf=io.StringIO(); err=''; n=None
    try:
        with contextlib.redirect_stdout(buf): n=O.look(S)
    except Exception as e: err='%s: %s'%(type(e).__name__,e)
    out=os.path.join(_tmp,'research','oldview_deadwood-sd.jpg')
    ok('a look that found three pictures ends without an error',err=='' and n==3,err or n)
    ok('and writes the sheet to look at',os.path.exists(out),os.listdir(_tmp))
    if os.path.exists(out):
        sh=Image.open(out).convert('RGB'); red=lambda x,y: (lambda p: p[0]>150 and p[1]<90 and p[2]<90)(sh.getpixel((x,y)))
        ok('the sheet is one row of four tiles wide',sh.size==(4*340,286),sh.size)
        ok('the first two tiles hold their pictures',red(170,150) and red(340+170,150),(sh.getpixel((170,150)),sh.getpixel((510,150))))
        ok('a preview that was refused is a grey tile, not a missing one',(lambda p: abs(p[0]-90)<25 and abs(p[1]-90)<25 and abs(p[2]-90)<25)(sh.getpixel((680+170,150))),sh.getpixel((850,150)))
        ok('each tile has its number and date written over it',any(sum(sh.getpixel((x,y)))<200 for x in range(4,120) for y in range(3,16)),'no dark writing found at the head of the first tile')
    ok('the last line says how to record the choice',buf.getvalue().strip().split('\n')[-1].strip().startswith('LOOK at research/oldview_deadwood-sd.jpg'),buf.getvalue()[-200:])
finally:
    O.gather,pf._sess,O.time.sleep=_keep[:3]; os.chdir(_keep[3])
print('%d FAILED'%len(fails) if fails else 'old view test passed'); sys.exit(1 if fails else 0)
