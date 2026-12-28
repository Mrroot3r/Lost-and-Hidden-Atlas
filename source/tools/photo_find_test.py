#!/usr/bin/env python3
"""The photo finder's rules, without the network.   python3 tools/photo_find_test.py
Run it after changing tools/photo_find.py. What it holds the tool to: only a freely licensed photograph with a
photographer to credit is offered (never a map, a seal, a drawing file, a sliver of a panorama or a thumbnail-sized
picture); a credit carries no e-mail address; a choice is written to a pics_*.py file that tools/safe_data.py accepts;
and when the site is built a picture from a place's own Wikipedia article wins over a found one, a found one fills a
place that had none, and "looked, nothing fits" shows nothing."""
import sys,os,re,json,tempfile,importlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
os.environ.pop('ATLAS_COMMONS_TOKEN',None)      # the tests make up their own settings; a real access key in this environment is not used
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:150]+']') if extra!='' else ''))
    if not cond: fails.append(name)
try: pf=importlib.import_module('photo_find')
except Exception as e: print('FAIL photo_find.py can be imported without running anything  [%s]'%str(e)[:120]); print('1 FAILED'); sys.exit(1)
good=dict(src='x',title='File:Old mill, Exampleville.jpg',mime='image/jpeg',width=3000,height=2000,lic='CC BY-SA 4.0',artist='<a href="//commons.wikimedia.org/wiki/User:Pat">Pat Example</a>')
ok('a free photograph with a photographer is usable',pf.usable(good)=='' ,pf.usable(good))
for why,ch in (('a non-commercial licence',dict(lic='CC BY-NC 2.0')),('no licence',dict(lic='')),('no photographer',dict(artist='')),('a drawing file',dict(mime='image/svg+xml')),
               ('a small picture',dict(width=500,height=400)),('a map',dict(title='File:Map of Exampleville 1890.jpg')),('a seal',dict(title='File:Seal of Example County.png')),
               ('a sliver of a panorama',dict(width=9000,height=1200)),('a logo',dict(title='File:Exampleville Mill logo.jpg'))):
    c=dict(good,**ch); ok('not offered: '+why,pf.usable(c)!='',pf.usable(c))
ok('public domain and CC0 are free too',pf.usable(dict(good,lic='Public domain'))=='' and pf.usable(dict(good,lic='CC0'))=='')
ok('the credit is the name, with no e-mail address',pf.credit('Pat Example (pat'+chr(64)+'example.org)')=='Pat Example',pf.credit('Pat Example (pat'+chr(64)+'example.org)'))
nw=pf.name_words('Sag Harbor Custom House (Dering house)')
ok('the telling words of a name leave out "house", "church" and the like',nw==['sag','harbor','custom'],nw)
ok('a file that names the town and every telling word names the place',pf.names_it('File:Custom House, Sag Harbor, New York.jpg The old custom house',nw,'sag harbor'))
ok('one that names another town does not',not pf.names_it('File:Custom House, Salem.jpg The custom house',nw,'sag harbor'))
ok('nor one that names the town but not the place',not pf.names_it('File:Main Street, Sag Harbor.jpg',nw,'sag harbor'))
d=tempfile.mkdtemp(); f=os.path.join(d,'pics_test.py')
row=('https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/900px-Old_mill.jpg',900,600,"Pat O'Example",'CC BY-SA 4.0','https://commons.wikimedia.org/wiki/File:Old_mill.jpg','2026-11-20')
pf.write_pick(f,'old-mill-exampleville',row); pf.write_pick(f,'no-picture-place',('','2026-11-20','Only a street sign nearby'))
sys.path.insert(0,d); back=importlib.import_module('pics_test').PICS
ok('a choice and a "nothing fits" are written and read back as they were',back.get('old-mill-exampleville')==row and back.get('no-picture-place')[0]=='',str(back)[:120])
import subprocess
r=subprocess.run([sys.executable,os.path.join(HERE,'safe_data.py'),d],capture_output=True,text=True)
ok('safe_data.py reads the file and accepts it',r.returncode==0 and '1 place list' in (r.stdout+r.stderr),(r.stdout+r.stderr).strip()[-140:])
P={'has-wiki':['w.jpg',900,600,'A','CC BY 4.0','https://commons.wikimedia.org/wiki/File:W.jpg','Article'],'had-none':0}
out=pf.merge(P,{'has-wiki':row,'had-none':row,'new-place':row,'no-picture-place':('','2026-11-20','x'),'gone-id':row},{'has-wiki','had-none','new-place','no-picture-place'})
ok('a picture from the place\'s own article wins over a found one',out['has-wiki'][0]=='w.jpg')
ok('a found picture fills a place that had none, with no article title',out['had-none'][:6]==list(row[:6]) and out['had-none'][6]=='' and out['new-place'][6]=='',str(out.get('had-none'))[:100])
ok('"looked, nothing fits" shows nothing, and a place that no longer exists is left out','no-picture-place' not in out or not out['no-picture-place'],str({k:bool(v) for k,v in out.items()}))
ok('and a place that no longer exists is left out','gone-id' not in out)
# ---- the search was widened (November 20, 2026): photographs that name the place are always asked for, and come first ----
near=dict(title='File:Main Street.jpg',desc='A street in Sag Harbor',m=20); named_far=dict(title='File:Custom House, Sag Harbor.jpg',desc='',m=None,byname=True)
named_near=dict(title='File:Sag Harbor Custom House front.jpg',desc='',m=60)
r=[c['title'] for c in pf.rank([near,named_far,named_near],nw,'sag harbor')] if hasattr(pf,'rank') else []
ok('a photograph that names the place comes before a nearer one that does not, and among those the one taken at the pin first',r==[named_near['title'],named_far['title'],near['title']],r)
r=[c['title'] for c in pf.rank([dict(near,m=90,title='File:B.jpg'),dict(near,m=10,title='File:A.jpg')],nw,'sag harbor')] if hasattr(pf,'rank') else []
ok('the rest stay nearest first',r==['File:A.jpg','File:B.jpg'],r)
ag=getattr(pf,'asked_again',lambda v:None)
ok('a "none" recorded under an earlier, narrower search is asked again',ag(('','2026-11-19','nothing on Commons within 150 m'))is True and ag(('','2026-11-21','only a street sign'))is True and ag(('','2026-11-22','x'*9,1))is True)
ok('a "none" recorded under the search as it is now is not, and a chosen picture never is',ag(('','2026-11-22','only a street sign',getattr(pf,'SEARCH',0)))is False and ag(row)is False and ag(tuple(row)+('loose',))is False)
d2=tempfile.mkdtemp(); later=row[:6]+('2026-11-21',)
pf.write_pick(os.path.join(d2,'pics_zzzz.py'),'place-x',('','2026-11-19','nothing nearby')); pf.write_pick(os.path.join(d2,'pics_aaaa.py'),'place-x',later)
pf.write_pick(os.path.join(d2,'pics_aaaa.py'),'place-y',row); pf.write_pick(os.path.join(d2,'pics_zzzz.py'),'place-y',('','2026-11-22','the picture was of the house next door'))
A=pf.all_pics(d2)
ok('a picture chosen on a later day replaces an earlier "none", whichever file holds it',A.get('place-x')==later,str(A.get('place-x'))[:80])
ok('and a later "none" takes a wrong picture away',A.get('place-y',('x',))[0]=='',str(A.get('place-y'))[:80])
try: cw=pf.name_words('Charlottetown City Hall','charlottetown')
except TypeError: cw=None
ok('a name whose only telling word is its town keeps its plain words too, so "City Hall" is not every photograph of the town',cw==['charlottetown','city','hall'],cw)
ok('then a street view of the town does not name it, and the city hall does',bool(cw) and not pf.names_it('File:Kent St, Charlottetown (471351).jpg Kent St, Charlottetown',cw,'charlottetown') and pf.names_it('File:City Hall, Charlottetown, PEI.jpg',cw,'charlottetown'))
ok('a name with telling words of its own is left as it was',pf.name_words('Sag Harbor Custom House (Dering house)','sag harbor')==['custom'] or pf.name_words('Sag Harbor Custom House (Dering house)','sag harbor')==['sag','harbor','custom'])
ro=getattr(pf,'refused',lambda j:None)
ok('a reply from Commons that carries an error is a refusal, not "no photographs here"',ro({'error':{'code':'ratelimited'}})is True and ro({'batchcomplete':True})is False and ro({'query':{'pages':[]}})is False)
# ---- a research session looks for pictures for its own new places (November 20, 2026) ----
na=getattr(pf,'no_article',lambda p:None)
# A link to one of Wikipedia's lists ("List of Carnegie libraries in Wisconsin") is not the place's own article: the page takes no
# picture from a list (wikiTitle() in app.js), so such a place waits for a look like any place with no article. Until November 24,
# 2026 the finder counted the list as an article and 28 Wisconsin libraries were never offered a search.
ok('a place whose only Wikipedia link is a list has no article of its own',na({'links':[['Wikipedia: List of Carnegie libraries in Wisconsin','https://en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_Wisconsin']]}) is True and na({'links':[['Register listings','https://en.wikipedia.org/wiki/National_Register_of_Historic_Places_listings_in_Dane_County,_Wisconsin']]}) is True and na({'links':[['Category','https://en.wikipedia.org/wiki/Category:Carnegie_libraries']]}) is True)
ok('a place with its own article beside the list still has one',na({'links':[['list','https://en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_Wisconsin'],['own','https://en.wikipedia.org/wiki/Carnegie_Free_Library_(Sturgeon_Bay,_Wisconsin)']]}) is False)
ok('a new place with no Wikipedia article is one to look for a picture for',na({'links':[['Old mill (National Register nomination)','https://npgallery.nps.gov/x']]})is True and na({'links':[]})is True and na({})is True)
ok('one with an article is left to its article',na({'links':[['Wikipedia: Old Mill','https://en.wikipedia.org/wiki/Old_Mill'],['Other','https://example.org']]})is False)
pn=getattr(pf,'new_places',lambda P,done:None)
PL=[dict(id='a',st='standing',links=[]),dict(id='b',st='standing',links=[['Wikipedia: B','https://en.wikipedia.org/wiki/B']]),dict(id='c',st='gone',links=[]),dict(id='d',st='ruins',links=[]),dict(id='e',st='standing',links=[])]
got=pn(PL,{'d':row,'e':('','2026-11-22','only a street sign',getattr(pf,'SEARCH',0))})
ok('of a batch, the places listed are those with no article, still there, and not answered yet',got is not None and [p['id'] for p in got]==['a'],got and [p['id'] for p in got])
try: got=pn(PL,{},{'b'})
except TypeError: got=None
ok('and a place whose article turned out to have no usable picture is listed with them',got is not None and [p['id'] for p in got]==['a','b','d','e'],got and [p['id'] for p in got])
# the article lookup itself (tools/photos.py), with Wikipedia's answers canned: a session asks it about its own new places only
try:
    import photos
    A={'id':'with-pic','name':'Exampleville Old Mill','town':'Exampleville','lat':42.0,'lon':-73.0,'links':[['Wikipedia: Exampleville Old Mill','https://en.wikipedia.org/wiki/Exampleville_Old_Mill']]}
    B=dict(A,id='no-pic',name='Exampleville Depot',links=[['Wikipedia: Exampleville Depot','https://en.wikipedia.org/wiki/Exampleville_Depot']])
    def canned(params,tries=40):
        if params.get('prop','').startswith('pageimages'):
            return [{'query':{'pages':[{'title':'Exampleville Old Mill','coordinates':[{'lat':42.0005,'lon':-73.0}],'pageimage':'Old_mill.jpg','thumbnail':{'source':'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/900px-Old_mill.jpg','width':900,'height':600}},
                                       {'title':'Exampleville Depot','coordinates':[{'lat':42.0005,'lon':-73.0}]}]}}]
        return [{'query':{'pages':[{'title':'File:Old mill.jpg','imageinfo':[{'descriptionurl':'https://commons.wikimedia.org/wiki/File:Old_mill.jpg','extmetadata':{'Artist':{'value':'Pat Example'},'LicenseShortName':{'value':'CC BY-SA 4.0'}}}]}]}}]
    real=photos.ask; photos.ask=canned
    try: R=photos.lookup([(A,photos.title_of(A)),(B,photos.title_of(B))],{}) if hasattr(photos,'lookup') else None
    finally: photos.ask=real
    ok('the article lookup can be asked about a few places and writes no file: a picture where the article has one, 0 where it has none',R is not None and R.get('no-pic')==0 and bool(R.get('with-pic')) and R['with-pic'][3]=='Pat Example' and R['with-pic'][6]=='Exampleville Old Mill',str(R)[:140])
except ImportError as e: print('skip the article lookup check: '+str(e)[:60])
# ---- a trial: a session says what it would choose and nothing is recorded for the map (comparing two models on the same places) ----
tl=getattr(pf,'trial_line',None); tr=getattr(pf,'trial_read',None)
T=(tl('old-mill','https://commons.wikimedia.org/wiki/File:Old_mill.jpg','')+tl('depot','','only a street | sign')+tl('old-mill','https://commons.wikimedia.org/wiki/File:Old_mill_2.jpg','')) if tl else ''
R=tr(T) if tr else None
ok('a trial answer is one line a note file can carry, and reads back: the last answer for a place wins, "none" is an empty picture',R=={'old-mill':'https://commons.wikimedia.org/wiki/File:Old_mill_2.jpg','depot':''},R)
io=getattr(pf,'id_ok',lambda i,ids:None)
ok('a landmark pin (lm-...) may have a picture though it is in no place list; any other unknown id may not',io('lm-thomas-cole-house',{'a'})is True and io('a',{'a'})is True and io('no-such-place',{'a'})is False and io('lm-Bad Id',{'a'})is False)
# ---- the search was widened again (November 21, 2026): the owner found the finder passing over photographs that are on Commons ----
G=lambda n,d=None: getattr(pf,n,d)
ok('a TIFF photograph is offered (the Library of Congress building surveys are TIFF, and Commons serves a JPEG of each)',pf.usable(dict(good,mime='image/tiff'))=='',pf.usable(dict(good,mime='image/tiff')))
ok('a PDF or an SVG is still not a photograph',pf.usable(dict(good,mime='application/pdf'))!='' and pf.usable(dict(good,mime='image/svg+xml'))!='')
ok('a survey drawing sheet is not offered',pf.usable(dict(good,mime='image/tiff',title='File:Old Mill, Exampleville, Example County, NY HAER NY,1-EX,1- (sheet 2 of 6).tif'))!='')
ok('a survey credit reads as a name',pf.credit('<div class="fn value">\nLowe, Jet, creator</div>')=='Jet Lowe' and pf.credit('Historic American Buildings Survey, creator')=='Historic American Buildings Survey',[pf.credit('<div class="fn value">\nLowe, Jet, creator</div>'),pf.credit('Historic American Buildings Survey, creator')])
va=G('variants',lambda n:[])
V=va('Adirondac (Tahawus) and McIntyre furnace')
ok('a long title is also tried by its parts and by the name in brackets',V[:1]==['Adirondac and McIntyre furnace'] and 'McIntyre furnace' in V and 'Adirondac' in V and 'Tahawus' in V,V)
V=va("Brimmer Farm: George Brimmer's grave (1755)")
ok('a year in brackets is not a name',"George Brimmer's grave" in V and 'Brimmer Farm' in V and not any('1755' in v for v in V),V)
po=G('places_of',lambda s:[])
ok('the hamlet in brackets counts as the town too',po({'name':'Knox District School No. 5','town':"Knox (Thompson's Lake)"})[:2]==['knox','thompson s lake'],po({'name':'Knox District School No. 5','town':"Knox (Thompson's Lake)"}))
nm=G('named',lambda t,s:None)
ADK={'id':'adirondac','name':'Adirondac (Tahawus) and McIntyre furnace','town':'Newcomb','lat':44.0872,'lon':-74.0557,'prec':'site'}
LYN={'id':'lynde','name':'Lynde Point Light','town':'Old Saybrook','lat':41.2700,'lon':-72.3400,'prec':'exact'}
ok('a survey photograph that names one part of the title and the hamlet names the place',nm('File:Jet Lowe, Photographer, June, 1978. MCINTYRE IRON WORKS. EAST PORTAL FURNACE. - Adirondack Iron and Steel Company, New Furnace, Hudson River, Tahawus, Essex County, NY HAER NY,16-TAHA,1-28.tif',ADK)==2)
ok('a name one word short, with the town, half names it: offered, marked to look twice',nm('File:Lynde Lighthouse, Old Saybrook, Connecticut.jpg',LYN)==1,nm('File:Lynde Lighthouse, Old Saybrook, Connecticut.jpg',LYN))
ok('three telling words with no town half name it too',nm('File:Lynde Point Light 2019.jpg',LYN)==1)
ok('the town alone does not name it, nor does one word of a short name',nm('File:Main Street, Old Saybrook.jpg',LYN)==0 and nm('File:Custom House, Salem.jpg',{'name':'Sag Harbor Custom House','town':'Sag Harbor'})==0)
ok('the old rule still holds: every telling word and the town',nm('File:Custom House, Sag Harbor, New York.jpg',{'name':'Sag Harbor Custom House','town':'Sag Harbor'})==2)
qs=G('queries',lambda s:[])(ADK)
ok('Commons is asked under the whole title with the town, and under each telling part by itself, five questions at most',qs[:1]==['Adirondac and McIntyre furnace Newcomb'] and 'McIntyre furnace' in qs and len(qs)<=5,qs)
t3=G('thumb330',lambda u:u)
ok('the sheet asks for a small copy of a TIFF as of a JPEG',t3('https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d9/X.tif/lossy-page1-960px-thumbnail.tif.jpg')=='https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d9/X.tif/lossy-page1-330px-thumbnail.tif.jpg' and t3('https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/900px-Old_mill.jpg')=='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/330px-Old_mill.jpg',t3('https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d9/X.tif/lossy-page1-960px-thumbnail.tif.jpg'))
# gathering, with Commons' answers canned
def pg(title,dlat=None,mime='image/jpeg',desc='',cats=()):
    d={'title':title,'imageinfo':[{'mime':mime,'width':3000,'height':2000,'thumburl':'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/x.jpg/900px-x.jpg','thumbwidth':900,'thumbheight':600,'descriptionurl':'https://commons.wikimedia.org/wiki/'+title.replace(' ','_'),
       'extmetadata':{'LicenseShortName':{'value':'CC BY-SA 4.0'},'Artist':{'value':'Pat Example'},'ImageDescription':{'value':desc}}}],'categories':[{'title':c} for c in cats]}
    if dlat is not None: d['coordinates']=[{'lat':LYN['lat']+dlat,'lon':LYN['lon']}]
    return d
asked=[]
def canned(params,tries=8):
    asked.append(params)
    g=params.get('generator')
    if g=='geosearch': return {'query':{'pages':[pg('File:Shore road.jpg',0.0009),pg('File:Lynde Point Lighthouse from the water, Old Saybrook.jpg',0.0045),pg('File:Yacht club.jpg',0.0045),pg('File:Keeper at the door.tif',0.0002,mime='image/tiff')]}}
    if g=='search': return {'query':{'pages':[pg('File:Lynde Point Light, Old Saybrook CT.jpg'),{'title':'Category:Lynde Point Light'},{'title':'Category:Lighthouses in Connecticut'},pg('File:Lynde Point Light replica at a fairground (namesake far away).jpg',0.3)]}}
    if g=='categorymembers' and params.get('gcmtitle')=='Category:Lynde Point Light': return {'query':{'pages':[pg('File:Inner Light 1905.jpg'),pg('File:Somewhere else entirely.jpg',0.3)]}}
    return {'query':{'pages':[]}}
def canned2(params,tries=8):
    # Commons answers in two parts when there is much to say: the second part carries what the first left out
    if params.get('generator')!='geosearch': return {'query':{'pages':[]}}
    if 'clcontinue' in params: return {'query':{'pages':[dict(pg('File:Tower by the river.jpg',0.0003),categories=[{'title':'Category:Lynde Point Light'},{'title':'Category:Old Saybrook, Connecticut'}])]}}
    return {'continue':{'clcontinue':'x|y','continue':'||'},'query':{'pages':[dict(pg('File:Tower by the river.jpg',0.0003),categories=[])]}}
if G('gather'):
    real=pf._get; pf._get=canned2
    try: C2=pf.gather(LYN)
    finally: pf._get=real
    ok('when Commons answers in two parts both are read: a file whose categories come in the second part is known by them',[c.get('how') for c in C2]==['pin+name'],[(c['title'],c.get('how')) for c in C2])
else: ok('when Commons answers in two parts both are read',False)
FEN={'id':'fendall','name':'Fendall Hall','town':'Eufaula','lat':41.27,'lon':-72.34,'prec':'exact'}
def canned3(params,tries=8):
    g=params.get('generator')
    if g=='search': return {'query':{'pages':[pg('File:Fendall Hall, Eufaula, Alabama.jpg',0.23),pg('File:Fendall Hall, Eufaula (other side of the world).jpg',9.0),{'title':'Category:Fendall Hall'},{'title':'Category:Halls in Alabama'}]}}
    if g=='categorymembers' and params.get('gcmtitle')=='Category:Fendall Hall': return {'query':{'pages':[pg('File:Front porch.jpg')]}}
    return {'query':{'pages':[]}}
if G('gather'):
    real=pf._get; pf._get=canned3
    try: C3=pf.gather(FEN)
    finally: pf._get=real
    H3={c['title']:c.get('how') for c in C3}
else: H3={}
ok('a file that names the place and its town but carries a position some miles off is kept, to look twice (the Register gives Fendall Hall a point 27 km out of town, and Commons copied it); one a thousand kilometres off is a namesake',H3.get('File:Fendall Hall, Eufaula, Alabama.jpg')=='loose' and not any('other side' in t for t in H3),H3)
ok('a category that bears exactly the place\'s name is opened though the name has one telling word',H3.get('File:Front porch.jpg')=='category',H3)
ga=G('gather')
if ga:
    real=pf._get; pf._get=canned; slp=pf.time.sleep; pf.time.sleep=lambda x:None
    try: C=ga(LYN)
    finally: pf._get=real; pf.time.sleep=slp
    H={c['title']:c.get('how') for c in C}
else: C=[]; H={}
ok('a photograph taken at the pin is offered whatever its name, a TIFF among them',H.get('File:Shore road.jpg')=='pin' and H.get('File:Keeper at the door.tif')=='pin',H)
ok('one taken further off is offered when it names the place, and not when it does not',H.get('File:Lynde Point Lighthouse from the water, Old Saybrook.jpg')=='far' and 'File:Yacht club.jpg' not in H,H)
ok('one found by its name is offered',H.get('File:Lynde Point Light, Old Saybrook CT.jpg')=='name',H)
ok('the photographs in a category named for the place are offered; a category of the whole state is not opened',H.get('File:Inner Light 1905.jpg')=='category' and sum(1 for a in asked if a.get('generator')=='categorymembers')==1,H)
ok('Commons is asked for pictures, not for the scanned books that hold the same words',all('-filemime:pdf' in a.get('gsrsearch','') for a in asked if a.get('generator')=='search') and any(a.get('generator')=='search' for a in asked))
ok('every question asks for the position of every file, not of the first ten (Commons gives ten unless asked; the first finder saw at most ten photographs near a pin)',bool(asked) and all(a.get('colimit')=='max' for a in asked if a.get('generator')),[a.get('colimit') for a in asked])
ok('a photograph whose own position is somewhere else is a namesake, by name or by category',not any('namesake' in t or 'Somewhere else' in t for t in H),H)
ok('those that name the place come first, the unnamed one at the pin last',[c['title'] for c in C][:1]==['File:Lynde Point Light, Old Saybrook CT.jpg'] and [c['title'] for c in C][-1:]==['File:Shore road.jpg'],[c['title'] for c in C])
MES={'name':'Mesier Homestead','town':'Wappingers Falls','lat':41.6,'lon':-73.9}
ok('a file name run together is read as its words',nm('File:MesierHomestead.JPG The house in Wappingers Falls, New York',MES)==2,nm('File:MesierHomestead.JPG The house in Wappingers Falls, New York',MES))
ok('both words of a two-word name with no town half name it (look twice); one of the two does not',nm('File:Mesier Homestead in winter.jpg',MES)==1 and nm('File:Homestead in winter.jpg',MES)==0)
qc=G('queries',lambda s:[])({'name':'Coxsackie Light site','town':'Coxsackie'})
ok('Commons is not asked for the word "site" or "ruins": no photograph is called that',qc and not any(' site' in q for q in qc) and 'Coxsackie Light' in qc,qc)
pk=G('pick',lambda C:[])
many=[dict(title='File:P%02d.jpg'%i,how='pin',m=i) for i in range(30)]+[dict(title='File:L%d.jpg'%i,how='loose',m=None) for i in range(6)]+[dict(title='File:N.jpg',how='name',m=None)]
got=pk(many)
ok('of many candidates sixteen are shown: those that name the place first, and room is kept for four that half name it',len(got)==16 and got[0]['title']=='File:N.jpg' and sum(1 for c in got if c['how']=='loose')==4,[c['title'] for c in got])
# a preview is always asked for as a small copy. For a picture under 900 pixels wide Commons gives the address of the file itself, and it refuses
# a tool that fetches files themselves ("Too many requests ... instead use thumbnails", wait ten minutes): one such candidate cost a place three
# minutes and left a grey tile on its sheet. That was the whole of the "slow round" (found November 23, 2026).
t3=G('thumb330',lambda u:u); O='https://upload.wikimedia.org/wikipedia/commons/8/89/Old_mill_-_panoramio.jpg'
ok('a preview of a picture whose address is the file itself is asked for as a small copy, never as the file',t3(O+'?utm_source=x')=='https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/Old_mill_-_panoramio.jpg/330px-Old_mill_-_panoramio.jpg',t3(O))
ok('a small copy\'s address is still only resized, a TIFF keeps its JPEG copy, and an address that is not a Commons file is left alone',t3('https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/900px-Old_mill.jpg')=='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/330px-Old_mill.jpg' and t3('https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old.tif/lossy-page1-960px-Old.tif.jpg').endswith('/lossy-page1-330px-Old.tif.jpg') and t3('https://upload.wikimedia.org/wikipedia/commons/a/ab/Old.tif').endswith('/thumb/a/ab/Old.tif/lossy-page1-330px-Old.tif.jpg') and t3('https://example.org/a.jpg')=='https://example.org/a.jpg',[t3('https://upload.wikimedia.org/wikipedia/commons/a/ab/Old.tif')])
os_=G('other_state',lambda t,st:None)
ok('a file that names another state and not this one is marked: the classic namesake',os_('File:Crawfordville Baptist Church, Crawfordville, Florida.jpg','Georgia') is True and os_('File:Crawfordville Baptist Church, Georgia.jpg','Georgia') is False and os_('File:Baptist church.jpg','Georgia') is False)
ok('"Washington" and "Georgia" in a name are not taken for the states, and a place with no known state is never marked',os_('File:Washington Park lake house, Albany.jpg','New York') is False and os_('File:Old mill, Florida.jpg',None) is False and os_('File:West Virginia Central depot, Virginia.jpg','Virginia') is False)
if G('gather'):
    import io,contextlib
    f3=os.path.join(tempfile.mkdtemp(),'pics_abcd.py'); real=pf._get; pf._get=lambda params,tries=8:{'query':{'pages':[]}}; cwd=os.getcwd(); os.chdir(tempfile.mkdtemp())
    try:
        with contextlib.redirect_stdout(io.StringIO()): n0=pf.look(dict(LYN,id='empty-place'),f3); n1=pf.look(dict(LYN,id='just-looking'))
    finally: pf._get=real; os.chdir(cwd)
    R3=pf.all_pics(os.path.dirname(f3))
    ok('a place Commons has nothing for is recorded as none by the tool, under today\'s search, so nobody looks at an empty sheet and it is not asked again',n0==0 and R3.get('empty-place',('x',))[0]=='' and pf.asked_again(R3['empty-place']) is False and pf.row_problem(R3['empty-place'])=='',str(R3)[:160])
    ok('but only when a file to record in is given: a bare look records nothing',n1==0 and 'just-looking' not in R3)
else: ok('a place Commons has nothing for is recorded as none by the tool',False)
if G('gather'):
    asked4=[]
    def canned4(params,tries=8):
        asked4.append(params)
        if params.get('generator')=='search': return {'query':{'pages':[pg('File:Lynde Point Light, Old Saybrook %d.jpg'%i) for i in range(3)]}}
        return {'query':{'pages':[]}}
    real=pf._get; pf._get=canned4
    try: C4=pf.gather(LYN)
    finally: pf._get=real
    ok('Commons allows about ten questions a minute, so none is wasted: once three photographs name the place no further name question is asked and no category opened',len(C4)==3 and sum(1 for a in asked4 if a.get('generator')=='search')==1 and not any(a.get('generator')=='categorymembers' for a in asked4),[a.get('generator') for a in asked4])
    ok('and the questions are spaced to stay under that allowance',6<=getattr(pf,'PACE',0)<=8,getattr(pf,'PACE',None))
# ---- logging in to Commons (November 22, 2026): a logged-in tool is allowed several thousand questions an hour where one known only
#      by its address gets a few hundred. The login is a bot password that lives outside the repository, in two environment
#      variables; without them the tool works as before.
import io,contextlib
class FakeResp:
    def __init__(s,j,code=200): s._j=j; s.status_code=code; s.headers={}
    def json(s): return s._j
    def raise_for_status(s): pass
class FakeSess:
    def __init__(s,result='Success'): s.calls=[]; s.result=result; s.headers={}
    def get(s,url,params=None,**k): s.calls.append(('get',dict(params or {}))); return FakeResp({'query':{'tokens':{'logintoken':'tok+\\'}}} if (params or {}).get('meta')=='tokens' else {'query':{'pages':[]}})
    def post(s,url,data=None,**k): s.calls.append(('post',dict(data or {}))); return FakeResp({'login':{'result':s.result,'reason':'nope'}})
lg=getattr(pf,'login',None); ok('the tool has a way to log in to Commons',callable(lg) and hasattr(pf,'new_session') and hasattr(pf,'pace'))
if callable(lg) and hasattr(pf,'new_session'):
    SECRET='s3cret-bot-pass-do-not-print'; fs=FakeSess(); buf=io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf): got=lg(fs,'Someone@atlas-pictures',SECRET)
    posts=[c[1] for c in fs.calls if c[0]=='post']
    ok('login: asks Commons for a login token, then sends the name, the password and the token in the body of a POST',got is True and fs.calls[0][0]=='get' and fs.calls[0][1].get('type')=='login' and len(posts)==1 and posts[0].get('lgname')=='Someone@atlas-pictures' and posts[0].get('lgpassword')==SECRET and posts[0].get('lgtoken')=='tok+\\' and posts[0].get('action')=='login',str([(c[0],sorted(c[1])) for c in fs.calls]))
    ok('login: the password is never in the address of a request',not any(SECRET in json.dumps(c[1]) for c in fs.calls if c[0]=='get'))
    fs2=FakeSess('Failed'); buf2=io.StringIO()
    with contextlib.redirect_stdout(buf2), contextlib.redirect_stderr(buf2): got2=lg(fs2,'Someone@atlas-pictures',SECRET)
    ok('login: a refused login says so and is not treated as logged in',got2 is False and 'not' in buf2.getvalue().lower(),buf2.getvalue()[:100])
    ok('login: nothing printed holds the password or the account name',SECRET not in buf.getvalue()+buf2.getvalue() and 'Someone' not in buf.getvalue()+buf2.getvalue(),(buf.getvalue()+buf2.getvalue())[:120])
    # the whole path: with the two variables set the first question logs in, later ones say "I am logged in" and are spaced closer; without them nothing changes
    real_new=pf.new_session; slp=pf.time.sleep; waits=[]; pf.time.sleep=lambda x:waits.append(x); env=dict(os.environ)
    try:
        for k in ('ATLAS_COMMONS_USER','ATLAS_COMMONS_PASS'): os.environ.pop(k,None)
        a=FakeSess(); pf.new_session=lambda:a; pf._S.clear(); pf._last[0]=0.0; pf._get({'action':'query','list':'search'}); pf._get({'action':'query','list':'search'})
        ok('with no login set: no login is tried, no question claims to be logged in, and the questions keep their old spacing',not any(c[0]=='post' for c in a.calls) and not any('assert' in c[1] for c in a.calls) and pf.pace()==pf.PACE and any(w>5 for w in waits),str(waits)[:80])
        os.environ['ATLAS_COMMONS_USER']='Someone@atlas-pictures'; os.environ['ATLAS_COMMONS_PASS']=SECRET; waits.clear()
        b=FakeSess(); pf.new_session=lambda:b; pf._S.clear(); pf._last[0]=0.0; pf._get({'action':'query','list':'search'}); pf._get({'action':'query','list':'search'})
        qs=[c[1] for c in b.calls if c[0]=='get' and c[1].get('meta')!='tokens']
        ok('with a login set: the tool logs in once, before its first question, and every question then says it is logged in',sum(1 for c in b.calls if c[0]=='post')==1 and len(qs)==2 and all(q.get('assert')=='user' for q in qs) and b.calls[0][1].get('meta')=='tokens',str([(c[0],c[1].get('assert'),c[1].get('meta')) for c in b.calls]))
        ok('logged in, the questions are spaced closer, but not closer than Commons allows a logged-in tool',1.5<=pf.pace()<=3 and pf.pace()<pf.PACE and not any(w>5 for w in waits),'%s %s'%(pf.pace(),str(waits)[:60]))
        c=FakeSess('Failed'); pf.new_session=lambda:c; pf._S.clear(); pf._last[0]=0.0
        with contextlib.redirect_stdout(io.StringIO()): pf._get({'action':'query','list':'search'})
        ok('a login that is refused: the tool carries on without it, at the old spacing',pf.pace()==pf.PACE and not any('assert' in x[1] for x in c.calls))
        note=getattr(pf,'login_note',lambda:'')
        pf._S.clear(); pf._S.update({'s':1,'in':True}); n1=note(); pf._S.update({'in':False}); n2=note(); os.environ.pop('ATLAS_COMMONS_PASS',None); n3=note()
        ok('the tool ends by saying, in one line, whether it is logged in, was refused, or found no login set, and never the name or the password','logged in' in n1.lower() and 'did not accept' in n2.lower() and 'none set' in n3.lower() and len({n1,n2,n3})==3 and not any(SECRET in n or 'Someone' in n for n in (n1,n2,n3)),[n1[:40],n2[:40],n3[:40]])
        tn=getattr(pf,'time_note',lambda:'')
        if hasattr(pf,'_T'): pf._T.update(dict(q=12,qs=30.0,qw=22.0,p=40,ps=310.0,pw=240.0,pr=5))
        ok('the tool also ends by saying where its time went: how many questions and how long, how many preview pictures and how long, and how many were refused','12 questions' in tn() and '40 preview pictures' in tn() and '5 refused' in tn() and '310' in tn(),tn()[:160])
    finally: pf.new_session=real_new; pf.time.sleep=slp; os.environ.clear(); os.environ.update(env); pf._S.clear()

# ---- one way in for every tool that asks Wikimedia (December 23, 2026). "look" asked its questions and fetched its previews through one
#      session, logged in when a login is set. "new" asked Wikipedia about articles with a bare request, and brick.py fetched its
#      pictures with another; when Wikimedia refused the network's address those two failed while "look" beside them worked.
class UrlSess:
    """a session that records where each request went"""
    def __init__(s,result='Success',code=200,body=b'x'*3000): s.calls=[]; s.result=result; s.headers={}; s.code=code; s.body=body
    def get(s,url,params=None,**k):
        s.calls.append(('get',url,dict(params or {})))
        if (params or {}).get('meta')=='tokens': return FakeResp({'query':{'tokens':{'logintoken':'tok+\\'}}})
        r=FakeResp({'query':{'pages':[]}},s.code); r.content=s.body; r.headers={'Retry-After':'7'} if s.code==429 else {}; return r
    def post(s,url,data=None,**k): s.calls.append(('post',url,dict(data or {}))); return FakeResp({'login':{'result':s.result,'reason':'nope'}})
WIKI='https://en.wikipedia.org/w/api.php'; COMMONS='https://commons.wikimedia.org/w/api.php'; SECRET5='s3cret-bot-pass-do-not-print'
import inspect as _insp
ok('a login can be made at Wikipedia as well as at Commons','api' in _insp.signature(pf.login).parameters,list(_insp.signature(pf.login).parameters))
real_new5=pf.new_session; slp5=pf.time.sleep; pf.time.sleep=lambda x: None; env5=dict(os.environ)
try:
    if 'api' in _insp.signature(pf.login).parameters:
        u1=UrlSess(); b5=io.StringIO()
        with contextlib.redirect_stdout(b5): g5=pf.login(u1,'Someone@atlas-pictures',SECRET5,api=WIKI)
        ok('both questions of that login go to the wiki named, and nowhere else',g5 is True and [c[1] for c in u1.calls]==[WIKI,WIKI] and u1.calls[1][0]=='post',[c[:2] for c in u1.calls])
    else: ok('both questions of that login go to the wiki named, and nowhere else',False)
    try: takes_host=len(_insp.signature(pf._sess).parameters)>=1
    except Exception: takes_host=False
    ok('the session can be asked for with the wiki it is wanted for',takes_host)
    if takes_host:
        os.environ['ATLAS_COMMONS_USER']='Someone@atlas-pictures'; os.environ['ATLAS_COMMONS_PASS']=SECRET5
        u2=UrlSess(); pf.new_session=lambda: u2; pf._S.clear(); b5=io.StringIO()
        with contextlib.redirect_stdout(b5): s1=pf._sess('en.wikipedia.org'); s2=pf._sess('en.wikipedia.org'); s3=pf._sess()
        posts=[c[1] for c in u2.calls if c[0]=='post']
        ok('wanted for Wikipedia with a login set, it logs in at Commons and at Wikipedia, once each, and is one session',posts==[COMMONS,WIKI] and s1 is u2 and s2 is u2 and s3 is u2,posts)
        ok('and says so without the name or the password','Wikipedia' in b5.getvalue() and SECRET5 not in b5.getvalue() and 'Someone' not in b5.getvalue(),b5.getvalue()[:160])
        u3=UrlSess(); pf.new_session=lambda: u3; pf._S.clear()
        with contextlib.redirect_stdout(io.StringIO()): pf._sess('files.example.org'); pf._sess('upload.wikimedia.org')
        ok('the password goes to Commons and Wikipedia only, whatever address is asked for',[c[1] for c in u3.calls if c[0]=='post']==[COMMONS],[c[1] for c in u3.calls if c[0]=='post'])
        for k in ('ATLAS_COMMONS_USER','ATLAS_COMMONS_PASS'): os.environ.pop(k,None)
        u4=UrlSess(); pf.new_session=lambda: u4; pf._S.clear(); pf._sess('en.wikipedia.org')
        ok('with no login set nothing is logged in to anywhere',not any(c[0]=='post' for c in u4.calls) and not any(c[2].get('meta')=='tokens' for c in u4.calls),[c[:2] for c in u4.calls])
    else:
        for x in ('wanted for Wikipedia with a login set, it logs in at Commons and at Wikipedia, once each, and is one session','and says so without the name or the password','the password goes to Commons and Wikipedia only, whatever address is asked for','with no login set nothing is logged in to anywhere'): ok(x,False)
    # a picture or an answer fetched for another tool (brick.py) goes through the same session, and a refusal comes back as one that tool can obey
    ft=getattr(pf,'fetch',None); ok('the picture tool fetches an address for another tool',callable(ft))
    if callable(ft):
        u5=UrlSess(body=b'JPEGDATA'*500); pf.new_session=lambda: u5; pf._S.clear(); d5=ft('https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Old_mill.jpg/330px-Old_mill.jpg')
        ok('it comes through the one session, as bytes',d5==b'JPEGDATA'*500 and [c[1] for c in u5.calls if c[0]=='get'][-1].startswith('https://upload.wikimedia.org/'),[c[:2] for c in u5.calls])
        u6=UrlSess(code=429); pf.new_session=lambda: u6; pf._S.clear(); e6=None
        try: ft('https://commons.wikimedia.org/w/api.php?action=query')
        except Exception as e: e6=e
        ok('a refusal is raised with its number and the wait it names, so the caller can obey it',e6 is not None and getattr(e6,'code',None)==429 and str((getattr(e6,'headers',None) or {}).get('Retry-After'))=='7',repr(e6))
    else:
        for x in ('it comes through the one session, as bytes','a refusal is raised with its number and the wait it names, so the caller can obey it'): ok(x,False)
    # Wikipedia's answer about articles' pictures ("new") is asked through the session it is given
    import photos as _ph
    if 'sess' in _insp.signature(_ph.ask).parameters and 'sess' in _insp.signature(_ph.lookup).parameters:
        u7=UrlSess(); slp7=_ph.time.sleep; _ph.time.sleep=lambda x: None
        try: _ph.ask({'titles':'Old Mill'},tries=1,sess=u7)
        finally: _ph.time.sleep=slp7
        ok('the question about articles\' pictures is asked through the session it is given',len(u7.calls)==1 and u7.calls[0][1]==WIKI,[c[:2] for c in u7.calls])
    else: ok('the question about articles\' pictures is asked through the session it is given',False,'photos.ask and photos.lookup take no session')
    src5=open(os.path.join(HERE,'photo_find.py'),encoding='utf-8').read(); bsrc=open(os.path.join(HERE,'brick.py'),encoding='utf-8').read()
    ok('"new" hands that question the session, logged in at Wikipedia',"photos.lookup(linked,{},tries=6,sess=_sess('en.wikipedia.org'))" in src5)
    ok('brick.py opens Wikimedia\'s addresses through the picture tool, not by itself',"pf.fetch(u)" in bsrc and 'import photo_find as pf' in bsrc)
finally: pf.new_session=real_new5; pf.time.sleep=slp5; os.environ.clear(); os.environ.update(env5); pf._S.clear()

# ---- a login that Wikimedia refuses before it can be tried (December 22, 2026). The login's own two questions are asked before the
#      tool is logged in, so they count against the allowance of the network's address, which a cloud session shares with every
#      other session on it. That evening fourteen of fourteen questions from a cloud session were answered 429, and a login that
#      gave up at the first refusal left the whole run on the allowance it was meant to get away from.
class Busy:
    def __init__(s,ra='7',code=429): s.status_code=code; s.headers={'Retry-After':ra} if ra else {}
    def json(s): raise ValueError('You are making too many requests to the API')
    def raise_for_status(s): raise RuntimeError(str(s.status_code))
class SlowSess(FakeSess):
    def __init__(s,busy_get=0,busy_post=0,ra='7',result='Success'): FakeSess.__init__(s,result); s.bg=busy_get; s.bp=busy_post; s.ra=ra
    def get(s,url,params=None,**k):
        if (params or {}).get('meta')=='tokens' and s.bg>0: s.bg-=1; s.calls.append(('get',dict(params or {}))); return Busy(s.ra)
        return FakeSess.get(s,url,params,**k)
    def post(s,url,data=None,**k):
        if s.bp>0: s.bp-=1; s.calls.append(('post',dict(data or {}))); return Busy(s.ra)
        return FakeSess.post(s,url,data,**k)
if callable(lg):
    slp2=pf.time.sleep; waits2=[]; pf.time.sleep=lambda x:waits2.append(x); SECRET2='s3cret-bot-pass-do-not-print'
    try:
        a1=SlowSess(busy_get=2); b1=io.StringIO()
        with contextlib.redirect_stdout(b1), contextlib.redirect_stderr(b1): g1=lg(a1,'Someone@atlas-pictures',SECRET2)
        ok('login: the token question refused twice with a wait named: the tool waits as long as it was told, asks again, and logs in',g1 is True and len(waits2)==2 and all(7<=w<=9 for w in waits2) and sum(1 for c in a1.calls if c[0]=='post')==1,'%s %s %s'%(g1,waits2,b1.getvalue()[:80]))
        waits2.clear(); a2=SlowSess(busy_post=1); b2=io.StringIO()
        with contextlib.redirect_stdout(b2), contextlib.redirect_stderr(b2): g2=lg(a2,'Someone@atlas-pictures',SECRET2)
        posts2=[c[1] for c in a2.calls if c[0]=='post']
        ok('login: the login itself refused once: it is sent again after the wait, and the tool is logged in',g2 is True and len(posts2)==2 and len(waits2)==1 and all(x.get('lgpassword')==SECRET2 for x in posts2),'%s %s'%(g2,waits2))
        waits2.clear(); a3=SlowSess(busy_get=999); b3=io.StringIO()
        with contextlib.redirect_stdout(b3), contextlib.redirect_stderr(b3): g3=lg(a3,'Someone@atlas-pictures',SECRET2)
        n3=sum(1 for c in a3.calls if c[0]=='get')
        ok('login: refused every time: the tool gives up after a few tries and a few minutes, not at the first and not for ever',g3 is False and 3<=n3<=8 and 20<=sum(waits2)<=600,'%s tries, %s s'%(n3,sum(waits2)))
        ok('and says that Wikimedia would not let it ask, which is not the same as a password that was not accepted','too many' in b3.getvalue().lower() and 'did not accept' not in b3.getvalue().lower(),b3.getvalue()[:160])
        waits2.clear(); a4=SlowSess(busy_get=999,ra=''); b4=io.StringIO()
        with contextlib.redirect_stdout(b4), contextlib.redirect_stderr(b4): lg(a4,'Someone@atlas-pictures',SECRET2)
        ok('a refusal that names no wait is waited out a little longer each time',len(waits2)>=3 and waits2==sorted(waits2) and waits2[0]>=5 and waits2[-1]>waits2[0],waits2)
        waits2.clear(); a5=SlowSess(busy_get=1,ra='3600'); b5=io.StringIO()
        with contextlib.redirect_stdout(b5), contextlib.redirect_stderr(b5): lg(a5,'Someone@atlas-pictures',SECRET2)
        ok('and no single wait is longer than a minute and a half, whatever the refusal names',waits2 and max(waits2)<=90,waits2)
        ok('nothing printed on the way holds the password or the account name',not any(SECRET2 in b.getvalue() or 'Someone' in b.getvalue() for b in (b1,b2,b3,b4,b5)))
        envk=dict(os.environ); os.environ['ATLAS_COMMONS_USER']='Someone@atlas-pictures'; os.environ['ATLAS_COMMONS_PASS']=SECRET2
        realn=pf.new_session
        try:
            a6=SlowSess(busy_get=999); pf.new_session=lambda:a6; pf._S.clear()
            with contextlib.redirect_stdout(io.StringIO()): pf._sess()
            n6=pf.login_note()
            ok('the last line of such a run says the login is set and Wikimedia would not let it log in, in words of its own','set' in n6.lower() and 'too many' in n6.lower() and 'did not accept' not in n6.lower() and SECRET2 not in n6 and 'Someone' not in n6,n6[:200])
            a7=FakeSess('Failed'); pf.new_session=lambda:a7; pf._S.clear()
            with contextlib.redirect_stdout(io.StringIO()): pf._sess()
            ok('and a password that was not accepted still says so','did not accept' in pf.login_note().lower(),pf.login_note()[:120])
        finally:
            pf.new_session=realn; pf._S.clear(); os.environ.clear(); os.environ.update(envk)
    finally: pf.time.sleep=slp2

# ---- a second look (November 23, 2026). Until then a candidate whose address was the file itself came out as a grey box on the sheet,
#      so some places were given "none" by a session that never saw the one picture that fitted. Those are offered once more, and
#      only those: a "none" given after a look, under the search before this one, at a place that has such a candidate.
aa=G('asked_again',lambda v:None); sw=getattr(pf,'seen_whole',None); N=getattr(pf,'NOTHING','')
ok('the search has a new number, so that a none recorded from now on is not asked again',getattr(pf,'SEARCH',0)==3)
ok('offered again: a none given after a look under the search before this one, and any none from before the searches were numbered',aa(('','2026-11-22','only a street sign',2)) is True and aa(('','2026-11-20','only a street sign')) is True and aa(('','2026-11-21','x',1)) is True)
ok('not offered again: a none from now on, a place Commons had nothing for, and a place that has its picture',aa(('','2026-11-23','only a street sign',3)) is False and aa(('','2026-11-22',N,2)) is False and aa(tuple(row)) is False,[aa(('','2026-11-22',N,2))])
thumb=dict(src='https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/A.jpg/900px-A.jpg'); whole=dict(src='https://upload.wikimedia.org/wikipedia/commons/a/ab/Small.jpg?utm=x')
ok('the tool can tell whether a place\'s candidates were all shown at the earlier look',callable(sw))
if callable(sw):
    ok('every candidate was a small copy then, so the session saw them all: the none stands and nobody looks again',sw(('','2026-11-22','only a street sign',2),[thumb,thumb]) is True)
    ok('one candidate\'s address is the file itself, which was a grey box then: the place gets its second look',sw(('','2026-11-22','only a street sign',2),[thumb,whole]) is False)
    ok('a place never looked at, or a none from before the searches were numbered, is simply shown',sw(None,[thumb]) is False and sw(('','2026-11-20','x'),[thumb]) is False and sw(tuple(row),[thumb]) is False)
rp=G('row_problem',lambda v:'missing')
ok('a chosen row may say how the picture was found, and a "none" under which search',rp(tuple(row)+('loose',))=='' and rp(tuple(row))=='' and rp(('','2026-11-22','nothing on Commons near the pin',2))=='' and rp(('','2026-11-22','only a street sign'))=='',[rp(tuple(row)+('loose',)),rp(('','2026-11-22','nothing on Commons near the pin',2))])
ok('a row with a picture from elsewhere, or no credit, is refused',rp(('https://example.org/a.jpg',900,600,'Pat','CC BY 4.0','https://commons.wikimedia.org/wiki/File:A.jpg','2026-11-22'))!='' and rp((row[0],900,600,'','CC BY 4.0',row[5],'2026-11-22'))!='' and rp(tuple(row)+('made up',))!='')
d2=tempfile.mkdtemp(); f2=os.path.join(d2,'pics_wxyz.py'); pf.write_pick(f2,'a-place',tuple(row)+('far',)); pf.write_pick(f2,'b-place',('','2026-11-22','nothing on Commons near the pin',2))
A2=pf.all_pics(d2); out2=pf.merge({},A2,{'a-place','b-place'})
ok('such rows are written, read back and built into the site like the others',A2.get('a-place')==tuple(row)+('far',) and A2.get('b-place')[0]=='' and out2.get('a-place',[None])[:6]==list(row[:6]) and not out2.get('b-place'),str(out2)[:120])
# ---- pictures from past Wikimedia Commons (the owner, December 5, 2026: "prefer the Wikimedia Commons stuff, but a lot of the places aren't
# going to have it ... some picture is better than nothing"; and his own photographs, credited mrrooterBOTG). The rule stays strict on
# licence: a source is one on the list, with its own addresses and its own licence words.
loc=('https://tile.loc.gov/storage-services/service/pnp/habshaer/ny/ny1500/ny1534/photos/114804pv.jpg',1024,819,'Historic American Buildings Survey','Public domain','https://www.loc.gov/pictures/item/ny1534.photos.114804p/','2026-12-05','loc')
ok('a Library of Congress survey photograph is a row the Atlas may show',rp(loc)=='',rp(loc))
ok('but not with a licence the Library does not give, or a page that is not its own',rp(loc[:4]+('CC BY 4.0',)+loc[5:])!='' and rp(loc[:5]+('https://example.org/item/1/',)+loc[6:])!='')
own=('source/photos/own/a-place.jpg',1280,960,'mrrooterBOTG','CC BY 4.0','source/photos/own/a-place.jpg','2026-12-05','own')
ok('the owner\'s own photograph is a row the Atlas may show',rp(own)=='',rp(own))
ok('only CC BY 4.0',rp(own[:4]+('CC BY-NC 4.0',)+own[5:])!='')
# December 6, 2026: photographs people send go in the same folder, each credited to the name its sender gave (the consent behind a name
# that is not the owner's is checked by tools/ownphoto.py against its record of what was sent, not here)
ok('a sent photograph is credited to the name its sender gave',rp(own[:3]+('Somebody Else',)+own[4:])=='' and rp(own[:3]+('a contributor to the Lost & Hidden Atlas',)+own[4:])=='',rp(own[:3]+('Somebody Else',)+own[4:]))
ok('but never to nobody, to a name over 60 letters, or to words that are markup or a web address',rp(own[:3]+('',)+own[4:])!='' and rp(own[:3]+('N'*61,)+own[4:])!='' and rp(own[:3]+('<b>Me</b>',)+own[4:])!='' and rp(own[:3]+('see http://x.example',)+own[4:])!='' and rp(own[:3]+('two\nlines',)+own[4:])!='')
ok('an own photograph must sit in the folder kept for them',rp(('source/photos/other/a.jpg',)+own[1:5]+('source/photos/other/a.jpg',)+own[6:])!='' and rp(('https://example.org/own/a.jpg',)+own[1:])!='')
ok('a picture address from one source with a page from another is refused',rp((loc[0],)+row_[1:5]+(row_[5],'2026-12-05','loc'))!='' if (row_:=tuple(row)) else False)
ok('every source has a name a reader is shown',pf.source_of(loc)=='Library of Congress' and pf.source_of(own)=='Lost & Hidden Atlas' and pf.source_of(tuple(row)+('far',))=='Wikimedia Commons',[pf.source_of(loc),pf.source_of(own)])
# what the site holds: an article's picture first, then a found one; the owner's own photograph goes before both, because he put it there for this place
m3=pf.merge({'a-place':[row[0],900,600,'Pat','CC BY 4.0',row[5],'Some article'],'c-place':[row[0],900,600,'Pat','CC BY 4.0',row[5],'']},{'a-place':own,'b-place':loc,'c-place':loc},{'a-place','b-place','c-place'})
ok('the owner\'s own photograph is shown in place of an article\'s picture',m3['a-place'][0]==own[0] and m3['a-place'][3]=='mrrooterBOTG',m3.get('a-place'))
ok('a Library of Congress picture fills a place that has none, and does not push out one that has',m3['b-place'][0]==loc[0] and m3['c-place'][0]==row[0],[m3.get('b-place'),m3.get('c-place')])
# ---- a look at a place the built place data does not have yet (December 23, 2026). After tools/resync.sh the workspace's build is main's,
#      and a session's own new places are in its list but not in build/sites.json until the data is built again. "look" answered
#      "<id> is not a place id" for each of them and found nothing; "new" had always built the data first.
il=getattr(pf,'in_lists',None); d5=tempfile.mkdtemp()
open(os.path.join(d5,'data_zz_abcd.py'),'w').write("BATCH={'key':'zz_abcd'}\nPLACES=[N('old-mill-somewhere','Old Mill'),dict(was='lm-old-mill')]\n")
ok('a place list that holds an id can be asked for it',callable(il) and il('old-mill-somewhere',d5) is True)
ok('an id no list holds, and one that is only the start of another, are not found',callable(il) and il('zzz-not-a-place',d5) is False and il('old-mill',d5) is False)
built=[]; looked=[]; keep=(pf._sites,getattr(pf,'rebuild',None),pf.look,il,pf._myfile)
NEWP=dict(LYN,id='old-mill-somewhere')
try:
    pf._sites=lambda: ([NEWP] if built else [])+[LYN]; pf.rebuild=lambda: built.append(1); pf.look=lambda s,record=None: looked.append(s['id']); pf._myfile=lambda: None
    pf.in_lists=lambda i,folder=None: i=='old-mill-somewhere'
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): pf.main(['look','old-mill-somewhere','lynde'])
    out5=buf.getvalue()
    ok('a look at a place that is in a list but not in the built data builds the data again, once, and then looks',built==[1] and looked==['old-mill-somewhere','lynde'],(built,looked,out5[-200:]))
    ok('and says why, so the half minute is not a mystery','build/sites.json' in out5 and 'resync' in out5 and 'is not a place id' not in out5,out5[-300:])
    built.clear(); looked.clear(); buf=io.StringIO()
    with contextlib.redirect_stdout(buf): pf.main(['look','zzz-not-a-place','lynde'])
    ok('an id that no list holds builds nothing: it is not a place id, and the others go on',built==[] and looked==['lynde'] and 'zzz-not-a-place is not a place id' in buf.getvalue(),(built,looked,buf.getvalue()[-200:]))
    pf._sites=lambda: [LYN]; built.clear(); looked.clear(); buf=io.StringIO()
    with contextlib.redirect_stdout(buf): pf.main(['look','old-mill-somewhere'])
    ok('a place the build still does not bring in is named, with what to run',built==[1] and looked==[] and 'old-mill-somewhere' in buf.getvalue() and 'all.sh' in buf.getvalue(),buf.getvalue()[-300:])
finally:
    pf._sites,pf.look,pf._myfile=keep[0],keep[2],keep[4]
    if keep[1] is not None: pf.rebuild=keep[1]
    if keep[3] is not None: pf.in_lists=keep[3]
# ---- signing in with an access key (December 26, 2026). The bot password needs two questions asked BEFORE the tool is known to Wikimedia, on
#      the allowance of an address every cloud session shares, and that sign-in was refused twice running. An access key (OAuth 2, owner-only,
#      ATLAS_COMMONS_TOKEN) goes with every question from the first, so there is no sign-in step to refuse.
class Prep:
    """as much of a prepared request as the key's hand is on"""
    def __init__(s,url): s.url=url; s.headers={}
class KeySess:
    def __init__(s,who='ok',code=200): s.calls=[]; s.headers={}; s.auth=None; s.who=who; s.code=code
    def get(s,url,params=None,**k):
        p=dict(params or {}); s.calls.append(('get',url,p))
        if s.who=='down': raise ConnectionError('no route')
        if p.get('meta')=='tokens': return FakeResp({'query':{'tokens':{'logintoken':'tok+\\'}}})
        if s.who=='busy': r=FakeResp({},429); r.headers={'Retry-After':'3'}; return r
        if p.get('meta')=='userinfo':
            if s.who=='bad': return FakeResp({'error':{'code':'mwoauth-invalid-authorization'}},401)
            return FakeResp({'query':{'userinfo':{'id':12,'name':'Someone'}}})
        return FakeResp({'query':{'pages':[]}},s.code)
    def post(s,url,data=None,**k): s.calls.append(('post',url,dict(data or {}))); return FakeResp({'login':{'result':'Success'}})
KEY='k3y-do-not-print'
def sends(sess,url):
    q=Prep(url)
    if callable(sess.auth): sess.auth(q)
    return q.headers.get('Authorization')
real_new9=pf.new_session; slp9=pf.time.sleep; pf.time.sleep=lambda x: None; env9=dict(os.environ)
def fresh(sess,key=KEY,pw=False):
    for k in ('ATLAS_COMMONS_USER','ATLAS_COMMONS_PASS','ATLAS_COMMONS_TOKEN'): os.environ.pop(k,None)
    if key: os.environ['ATLAS_COMMONS_TOKEN']=key
    if pw: os.environ['ATLAS_COMMONS_USER']='Someone@atlas-pictures'; os.environ['ATLAS_COMMONS_PASS']=SECRET5
    pf.new_session=lambda: sess; pf._S.clear(); pf._last[0]=0.0
    b=io.StringIO()
    with contextlib.redirect_stdout(b): pf._sess('en.wikipedia.org')
    return b.getvalue()
try:
    k1=KeySess(); said=fresh(k1,pw=True)
    ok('an access key: no password is sent, one question checks the key, and the run is logged in at the faster pace',not any(c[0]=='post' for c in k1.calls) and len(k1.calls)==1 and k1.calls[0][2].get('meta')=='userinfo' and pf.pace()==pf.PACE_IN,[c[:3] for c in k1.calls])
    ok('the key goes with every question to Commons and to Wikipedia',sends(k1,'https://commons.wikimedia.org/w/api.php?action=query')=='Bearer '+KEY and sends(k1,'https://en.wikipedia.org/w/api.php')=='Bearer '+KEY,sends(k1,'https://commons.wikimedia.org/w/api.php'))
    other=['https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/x.jpg/330px-x.jpg','https://en.wikipedia.org/w/index.php?title=Old&action=raw','http://commons.wikimedia.org/w/api.php','https://files.example.org/w/api.php','https://commons.wikimedia.org.example.org/w/api.php']
    ok('and nowhere else: not to another address, not unencrypted, not with a picture or a page that is not a question',callable(k1.auth) and not any(sends(k1,u) for u in other),[u for u in other if sends(k1,u)])
    notes=said+pf.login_note()+pf.allowance()
    ok('nothing printed holds the key or the account name',KEY not in notes and 'Someone' not in notes and 'access key' in said.lower() and 'logged in' in pf.login_note().lower(),notes[:200])
    k2=KeySess('bad'); said=fresh(k2)
    ok('a key that is not accepted, and no password: the tool says so, drops the key and carries on at the old pace',k2.auth is None and pf.pace()==pf.PACE and 'did not accept the access key' in said and 'did not accept' in pf.login_note(),(said[:120],pf.login_note()[:120]))
    k3=KeySess('bad'); said=fresh(k3,pw=True)
    ok('a key that is not accepted, with a password set: the password is used, and the last line still says the key is no good',pf.pace()==pf.PACE_IN and any(c[0]=='post' for c in k3.calls) and k3.auth is None and 'access key' in pf.login_note(),pf.login_note())
    k4=KeySess('busy'); said=fresh(k4,pw=True)
    ok('Wikimedia too busy to check the key: said as that, never as a key or login not accepted, and no password is tried on the same crowded address',pf.pace()==pf.PACE and not any(c[0]=='post' for c in k4.calls) and 'too many requests' in pf.login_note() and 'did not accept' not in said+pf.login_note(),(said[:120],pf.login_note()[:160]))
    k5=KeySess('down'); said=fresh(k5,key=None,pw=True)
    ok('a sign-in that could not be asked at all is not reported as refused','did not accept' not in pf.login_note() and 'could not be reached' in pf.login_note(),pf.login_note())
    fresh(KeySess(),key=None)
    ok('with nothing set, the last line names the access key among the settings',"ATLAS_COMMONS_TOKEN" in pf.login_note() and 'none set' in pf.login_note(),pf.login_note())
finally: pf.new_session=real_new9; pf.time.sleep=slp9; os.environ.clear(); os.environ.update(env9); pf._S.clear()
# ---- Wikimedia asks every program to name itself with a way to reach whoever runs it; one that does not is "unidentified": ten questions a
#      minute for the whole address
import glob as _glob
nameless=[]
for f in sorted(_glob.glob(os.path.join(HERE,'*.py'))):
    n=os.path.basename(f)
    if n.endswith('_test.py') or re.match(r'(data|bricks|built|archs|pics|facts|lead|hours|legos|stones|skip|off|kinds)_',n): continue
    t=open(f,encoding='utf-8').read()
    if not re.search(r'(wikipedia|wikimedia)\.org/(w/|api/rest)',t) or 'User-Agent' not in t: continue
    for line in t.split('\n'):
        if line.startswith('UA=') and 'github.com/Mrroot3r/Lost-and-Hidden-Atlas' not in line: nameless.append(n)
ok('every tool that asks Wikimedia names itself with the Atlas\'s address',not nameless,nameless)
# ---- a search by the session's own words (December 28, 2026). Runs read this file's code and wrote their own searches of Commons for
# photographs filed under another name than the place's, or with no position: what the tool decides (a photograph, a free licence, a
# photographer to credit) was then decided by nobody.
def canned5(params,tries=8):
    if params.get('generator')=='search' and str(params.get('gsrsearch','')).startswith('Old Stone Tavern'):
        return {'query':{'pages':[pg('File:Old Stone Tavern front.jpg',desc='The tavern in 1975'),pg('File:Old Stone Tavern in another county.jpg',0.3),pg('File:Old Stone Tavern survey sheet.pdf',mime='application/pdf'),pg('File:Old Stone Tavern by the shore road.jpg',0.0009)]}}
    return {'query':{'pages':[]}}
if G('gather') and G('find_words'):
    real=pf._get; pf._get=canned5
    try: C5=pf.gather(LYN,words=['Old Stone Tavern']); C5b=pf.gather(LYN); F5=pf.find_words('Old Stone Tavern')
    finally: pf._get=real
    t5={c['title']:c for c in C5}; fr=t5.get('File:Old Stone Tavern front.jpg') or {}
    ok('look --words: a photograph Commons files under the session\'s own words is offered, though it has no position and does not name the place',fr.get('how')=='loose' and fr.get('m') is None,list(t5))
    ok('it is labelled as found by those words, to be looked at twice, with "no position"',fr and 'YOUR WORDS' in pf.label(fr) and 'LOOK TWICE' in pf.label(fr) and 'no position' in pf.label(fr),fr and pf.label(fr))
    ok('one whose own position is far from the pin is still never offered, and what is no photograph is still refused','File:Old Stone Tavern in another county.jpg' not in t5 and 'File:Old Stone Tavern survey sheet.pdf' not in t5,list(t5))
    nr=t5.get('File:Old Stone Tavern by the shore road.jpg') or {}
    ok('one that carries a position near the pin says how far it is',nr.get('m') is not None and nr['m']<=150 and '%d m'%nr['m'] in pf.label(nr),nr and pf.label(nr))
    ok('with no words given nothing changes: the same answers give no candidate',C5b==[],C5b)
    ok('a pick of one found by words counts as a partial match, so it comes up on the second-look sheet',fr.get('how') in pf.UNSURE)
    ok('find "<words>": short lines, one a file, with its year or "no year", its licence, and its position or "no position"',len(F5)>=4 and all(len(l)<=150 for l in F5) and any('Old Stone Tavern front' in l and 'no position' in l and 'CC BY-SA 4.0' in l for l in F5) and any(re.search(r'at -?\d+\.\d+,-?\d+\.\d+',l) for l in F5),F5)
    ok('find lists only what the Atlas may use, and a file far away is listed with its position: there is no pin to be far from',not any('survey sheet' in l for l in F5) and any('another county' in l for l in F5),F5)
    ok('find says how to put them on a place\'s sheet',any('look <place id> --words "Old Stone Tavern"' in l for l in F5),F5[-1:])
    real=pf._get; pf._get=lambda params,tries=8:{'query':{'pages':[]}}
    try: F0=pf.find_words('zzqq nothing')
    finally: pf._get=real
    ok('find with nothing found says so in two lines',len(F0)==2 and 'Nothing' in F0[1],F0)
    ok('look takes --words apart from the ids, more than once',pf.take_words(['look','a-place','--words','Old Stone Tavern','b-place','--words','Smith\'s Inn'])==(['look','a-place','b-place'],['Old Stone Tavern','Smith\'s Inn']) and pf.take_words(['look','a-place'])==(['look','a-place'],[]))
else: ok('photo_find.py has find_words() and gather(s, words)',False)
print(f'{len(fails)} FAILED' if fails else 'photo_find test: all checks passed'); sys.exit(1 if fails else 0)
