#!/usr/bin/env python3
"""Checks for old views of towns (tools/oldview.py; the owner, December 11, 2026: "for the historical towns, like the green
dots, if we could put like an old photo of them, like an early 1900s, mid 1800s photo, showing the old town"). Nothing
here asks the network.
   python3 tools/oldview_test.py"""
import sys,os,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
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
# 2. which candidates may be offered
S=dict(id='deadwood-sd',name='Deadwood Historic District',town='Deadwood, SD',lat=44.3767,lon=-103.7296,reg='sd',cat='town',st='standing')
def cand(**k):
    c=dict(title='File:Deadwood, South Dakota, circa 1890.jpg',mime='image/jpeg',width=3000,height=2000,lic='Public domain',artist='John C. H. Grabill',desc='Deadwood from Mt. Moriah',cats='Deadwood, South Dakota in the 19th century',
           date='1890-06-01',src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Deadwood.jpg/900px-Deadwood.jpg',page='https://commons.wikimedia.org/wiki/File:Deadwood.jpg',tw=900,th=600)
    c.update(k); return c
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
# 6. which places wait: towns only, and not one already looked at
SS=[S,dict(S,id='a-church',cat='worship'),dict(S,id='gone-town',name='Gone Town'),dict(S,id='new-town',name='New Town')]
ok('the queue is the green town dots that nobody has looked at yet',[s['id'] for s in O.waiting(SS,A)]==['new-town'],[s['id'] for s in O.waiting(SS,A)])
print('%d FAILED'%len(fails) if fails else 'old view test passed'); sys.exit(1 if fails else 0)
