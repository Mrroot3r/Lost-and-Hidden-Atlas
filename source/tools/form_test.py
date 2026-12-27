#!/usr/bin/env python3
"""The form finder (tools/form.py): what it reads out of the Park Service's record page and a state's own index.
   python3 tools/form_test.py        run it after changing tools/form.py
No network: the pages are short pieces of the real ones, kept here. On November 26, 2026 a night of Kansas City sessions
called 65 listings "no source": the Park Service's forms for them say "not yet digitized", Missouri had moved its copies,
and the fetch tool will not open the Internet Archive. Every one of them had a record page with its architect and years,
and most a full form at Missouri's new address."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import form
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:170]+']') if extra!='' else ''))
    if not cond: fails.append(name)
REC='''<div>DOWNLOAD THIS PDF</div><a href="/GetAsset/5c7387a8-4483-45cf-ac9c-652cb491763f">x</a><a href="/GetAsset/bb2423a2-fb32-40db-94b9-d8f38d663d17">y</a>
<b>Title:</b> Ivanhoe Masonic Temple <b>National Register Information System ID:</b> 85000942 <b>Applicable Criteria:</b> EVENT ARCHITECTURE/ENGINEERING
<b>Architectural Styles:</b> CLASSICAL REVIVAL <b>Architects:</b> Smith,Rea &amp; Lovitt <b>Areas Of Significance:</b> ARCHITECTURE SOCIAL HISTORY
<b>Periods Of Significance:</b> 1900-1924 <b>Significant Years:</b> 1920 1922 <b>Resource Type:</b> BUILDING <b>Keywords:</b> smith,rea &amp; lovitt ; 1920 ; 1922
<b>Note:</b> 2301 E. Linwood Blvd. and 3201 Park Ave. <b>Related Collections:</b> National Register of Historic Places Collection <b>Resource Format:</b> pdf
<b>File Size (bytes):</b> 22151 <b>Date Published:</b> 5/2/1985 <b>Parks:</b> National Register of Historic Places <b>Locations:</b> State: Missouri County: Jackson County Kansas City ; 2301 E. Linwood Blvd. and 3201 Park Ave. <b>Rating:</b>'''
r=form.parse_record(REC)
ok('the record page gives the name',r.get('Title')=='Ivanhoe Masonic Temple',r.get('Title'))
ok('the architects, with the ampersand read',r.get('Architects')=='Smith,Rea & Lovitt',r.get('Architects'))
ok('the style and the years',r.get('Architectural Styles')=='CLASSICAL REVIVAL' and r.get('Significant Years')=='1920 1922',[r.get('Architectural Styles'),r.get('Significant Years')])
ok('the address (the Note) and the day it was listed',r.get('Note','').startswith('2301 E. Linwood') and r.get('Date Published')=='5/2/1985',[r.get('Note'),r.get('Date Published')])
ok('and the files it offers',r.get('assets')==['5c7387a8-4483-45cf-ac9c-652cb491763f','bb2423a2-fb32-40db-94b9-d8f38d663d17'],r.get('assets'))
ok('a page with none of it gives nothing, not a crash',form.parse_record('<html>Error</html>').get('Title') is None)
ok('the placeholder is known for what it is',form.placeholder('The PDF file for this National Register record has not yet been digitized.  ') and form.placeholder('') and not form.placeholder('NPS Form 10-900 United States Department of the Interior '*40))
IDX='''<p><a href="/media/pdf/inter-state-building" data-entity-type="media" title="Inter-State Building">Inter-State Building</a>, 417 E. 13th St./1300 Locust St., Kansas City (6/12/08)</p>
<p><a href="/media/pdf/ivanhoe-masonic-temple" data-entity-type="media" title="Ivanhoe Masonic Temple">Ivanhoe Masonic Temple</a>, 2301 E. Linwood Blvd. and 3201 Park Ave., Kansas City (5/02/85)</p>
<p><a href="https://mostateparks.com/media/pdf/bixby-walter-e-house">Bixby, Walter E., House</a>, 6505 State Line Rd., Kansas City (11/14/78)</p>
<p><a href="/page/other">Not a form</a></p>'''
ix=form.parse_mo_index(IDX)
ok('Missouri\'s index: each listing with its address, its day and where its form is',len(ix)==3 and ix[1]['slug']=='ivanhoe-masonic-temple' and '2301 E. Linwood' in ix[1]['rest'] and ix[2]['slug']=='bixby-walter-e-house',ix)
ok('a listing is found by the Register\'s name for it',form.find_in_index(ix,'Ivanhoe Masonic Temple')['slug']=='ivanhoe-masonic-temple')
ok('with the surname first or last',form.find_in_index(ix,'Walter E. Bixby House')['slug']=='bixby-walter-e-house')
ix2=ix+form.parse_mo_index('<p><a href="/media/pdf/anderson-electric-car-co-building">Anderson Electric Car Co. Building</a>, 3240 Main St., Kansas City (12/12/2022)</p><p><a href="/media/pdf/anderson-elijah-teague-house">Anderson, Elijah Teague, House</a>, 406 N. Pine, Republic (11/14/80)</p>')
e=form.find_in_index(ix2,'Anderson Electric Car Company Building')
ok('"Co." in the state\'s index is "Company" in the Register',e is not None and e['slug']=='anderson-electric-car-co-building',e)
ok('a near name that could be two listings finds neither',form.find_in_index(ix2,'Anderson House') is None)
ok('and a name that is not there finds nothing',form.find_in_index(ix,'Temple Block Building') is None)
V='<iframe src="/themes/common-assets/pdf-viewer/viewer.html?file=https%3A%2F%2Fmostateparks.com%2Fsites%2Fg%2Ffiles%2Fzuston361%2Ffiles%2Fmedia%2Fpdf%2F2025%2F02%2Ftemple-block-building.pdf"></iframe>'
ok('the form\'s own address is read out of Missouri\'s viewer page',form.pdf_in_viewer(V)=='https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/temple-block-building.pdf',form.pdf_in_viewer(V))
ok('an old Missouri address is known as one that moved',form.moved('https://mostateparks.com/sites/mostateparks/files/Anderson-Electric-Car-Company-Building.pdf') and form.moved('https://dnr.mo.gov/shpo/nps-nr/85000942.pdf') and not form.moved('https://mostateparks.com/media/pdf/x') and not form.moved('https://example.org/a.pdf'))
ok('the ladder of what to try names the form finder first for a Register form and never stops at the archive',form.ladder('https://npgallery.nps.gov/NRHP/GetAsset/NRHP/85000942_text')[1].startswith('python3 tools/form.py') and len(form.ladder('https://example.org/history'))>=4)
# a site the shell cannot reach at all is not a dead page: the web fetch tool is another road to it (the asylum pass, November 28, 2026:
# ohio.edu, sah-archipedia.org, in.gov and seven more would not connect from page.py, and the web fetch tool read most of them)
ok('a refused connection is told from a dead page',form.unreachable("ERROR HTTPSConnectionPool(host='www.ohio.edu', port=443): Max retries exceeded with url: / (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))") and form.unreachable('ERROR [Errno -2] Name or service not known') and not form.unreachable('HTTP 404') and not form.unreachable('HTTP 403'))
L_=form.ladder('https://www.ohio.edu/athens/bldgs/ridges.html','ERROR ProxyError Tunnel connection failed: 403 Forbidden')
ok('for one, the web fetch tool is the first thing to try when a person is present, with the same address',L_[1].startswith('The web fetch tool') and 'same address' in L_[1] and 'ohio.edu' in L_[1],L_[1])
# A scheduled run must never call the web fetch tool: each call for an address it has not seen sends the owner a request to approve
# it, and the old advice ("try it once, then move on") sent him seven in a row from one architects run (December 11, 2026).
for _u,_w in (('https://www.ohio.edu/x','could not connect'),('https://example.org/gone.html','HTTP 404'),('https://abandonedonline.net/x','HTTP 403')):
    _L=form.ladder(_u,_w)
    ok('the advice after %s begins by telling a scheduled run not to call the web fetch tool, and to record "later"'%_w,'SCHEDULED RUN' in _L[0] and 'does not call the web fetch tool' in _L[0] and 'later' in _L[0],_L[0][:160])
    ok('and no line tells an unattended run to try it',not any('try it once' in l for l in _L),[l for l in _L if 'try it once' in l])
ok('and a dead page keeps the usual order',not form.ladder('https://example.org/gone.html','HTTP 404')[0].startswith('The web fetch tool, first'))
# New York (Alice, December 5, 2026: "form.py has no route for New York's own copies of Register forms"). Two roads were found:
# the state's own files for nominations of recent years, named after the listing, its town and its county; and Living Places,
# which prints the text of many nominations (districts above all) for every state.
ok('the record\'s line of where a listing is gives its county and its town',form.where('State: New York County: Albany County Albany ; 195 Washington Ave. Rating: Categories') == ('Albany County','Albany'),form.where('State: New York County: Albany County Albany ; 195 Washington Ave. Rating: Categories'))
ok('and nothing when the line is not like that',form.where('somewhere') == (None,None) and form.where('') == (None,None))
N=form.ny_names('Albany Industrial and Warehouse Historic District','Albany','Albany County')
ok('New York names a nomination\'s file after the listing, the town and the county, run together',N[0]=='AlbanyIndustrialandWarehouseHistoricDistrictAlbanyAlbanyCo.pdf',N)
ok('an ampersand or a full stop in the name does not break it',form.ny_names('St. Mark\'s Church & Rectory','Green Island','Albany County')[0]=='StMarksChurchandRectoryGreenIslandAlbanyCo.pdf',form.ny_names('St. Mark\'s Church & Rectory','Green Island','Albany County'))
U=form.lp_urls('ny','Clinton Avenue Historic District','Albany County','Albany')
ok('Living Places files a listing under its state, county, town and name',U[0]=='https://www.livingplaces.com/NY/Albany_County/Albany_City/Clinton_Avenue_Historic_District.html' and any('/Albany_Town/' in u for u in U) and any('/Albany_Village/' in u for u in U),U[:3])
ok('with no county or town it has no address to try',form.lp_urls('ny','X',None,None)==[] )
LP='<html><body><h1>Clinton Avenue Historic District</h1><p>Text, below, was adapted from a copy of the original National Register nomination document; National Park Service, National Register of Historic Places, Washington, D.C.</p><p>'+('The district is a mile of brick row houses. '*30)+'</p><p>HOME | NEW</p></body></html>'
t=form.lp_text(LP,'Clinton Avenue Historic District')
ok('its page is read from where it says the text was adapted from the nomination',bool(t) and t.startswith('Text, below, was adapted') and 'brick row houses' in t,(t or '')[:80])
ok('a page that is not about the listing, or has no nomination text, gives nothing',form.lp_text('<html><body>Page not found</body></html>','Clinton Avenue Historic District') is None and form.lp_text(LP,'Washington Avenue Armory') is None)
L2=form.ladder('https://example.org/gone.html','HTTP 404')
ok('the ladder says which of the other sources the shell cannot reach, so the web fetch tool is used for them',any('theclio.com' in l and 'web fetch tool' in l and 'cannot' in l for l in L2),[l for l in L2 if 'theclio' in l])
ok('the sites known not to connect from the shell are listed once',all(h in form.SHUT for h in ('theclio.com','hoxsie.org','evangelist.org','landmarkconsulting.net','museum.dmna.ny.gov','sah-archipedia.org')))
# A label and its value on separate lines (Alice's notes, December 2-3, 2026: on the Canadian Register's pages page.py -g showed
# "Architect / Designer" and "Builder" and not the names under them; 26 runs left the same workaround tip)
keep=lambda x: bool(__import__('re').search('architect|builder',x,__import__('re').I))
S1=['Construction Date(s)','1898/01/01 to 1899/12/31','Architect / Designer','Francis Mawson Rattenbury','Builder','Example Brothers','A long sentence about the building that does not mention either of them and runs on for a good while.','Location of Supporting Documentation']
J=form.with_labels(S1,keep)
ok('a label that matches is given with the value on the line under it','Architect / Designer: Francis Mawson Rattenbury' in J and 'Builder: Example Brothers' in J,J)
ok('and the value is not printed a second time by itself, nor are other lines changed',J.count('Francis Mawson Rattenbury')==0 and 'Construction Date(s)' in J and len(J)==len(S1)-2,J)
ok('a matching line that is a sentence, not a label, is left alone',form.with_labels(['The architect was Example and Son, who also built the hall.','Next line.'],keep)==['The architect was Example and Son, who also built the hall.','Next line.'])
ok('a label at the very end, or one followed by another label, takes nothing',form.with_labels(['Builder'],keep)==['Builder'] and form.with_labels(['Architect / Designer','Builder','Example Brothers'],keep)==['Architect / Designer','Builder: Example Brothers'],form.with_labels(['Architect / Designer','Builder','Example Brothers'],keep))
# the wrong listing (the same notes: 12000401 came back as a place in another state; a name search found another house)
ok('a record whose state is not the one asked for is caught',form.wrong_state('ny','State: District of Columbia County: District of Columbia Washington ; 1 Example St.')==True and form.wrong_state('ny','State: New York County: Albany County Albany ; 1 Example St.')==False and form.wrong_state('ny','')==False)
ok('and so is one whose title shares no telling word with the name asked for',form.wrong_name('Majors House','Alexander Majors House')==False and form.wrong_name('Majors House','Temperance Fountain')==True and form.wrong_name('','Anything')==False)
# Missouri's index: a machine that is not let through to the site is told so, not told to "try again in a few minutes"
# (the iron furnace passes, December 2026: the session's network refused mostateparks.com with a 403 every time).
_real_get=form._get; _real_w=form.W
import tempfile as _tf
form.W=_tf.mkdtemp()
class _R403: status_code=403; text='Forbidden'; content=b''
class _RTO: status_code=0; text=''; content=b''; err='HTTPSConnectionPool(host=\'mostateparks.com\', port=443): Read timed out.'
class _RPX: status_code=0; text=''; content=b''; err='ProxyError: Tunnel connection failed: 403 Forbidden'
for _r,_blocked,_what in ((_R403,True,'a 403'),(_RPX,True,'a refused tunnel'),(_RTO,False,'a timeout')):
    form._get=lambda u,timeout=90,_r=_r: _r
    _t,_why,_a=form.state_copy('mo','Anderson Electric Car Co. Building','12001234','/tmp/x.pdf')
    if _blocked: ok('Missouri after %s: says this machine is not let through, and to use the web fetch tool'%_what,_t is None and 'not let through' in _why and 'web fetch tool' in _why and 'few minutes' not in _why,_why)
    else: ok('Missouri after %s: says the index did not answer, try again'%_what,_t is None and 'did not answer' in _why and 'not let through' not in _why,_why)
# ---- which Park Service file is the nomination (December 22, 2026). A record page often lists two files, the nomination and the sheet of
#      photographs filed with it; the first one was taken, and where that was the photographs their captions were reported as "the form, read".
#      And when the listed files answer 504 or hold only the stand-in page, the same form is often to be had at four other addresses.
FORM=('NATIONAL REGISTER OF HISTORIC PLACES INVENTORY - NOMINATION FORM. 7. DESCRIPTION. The mill is a three-storey brick building of 1872 on a stone foundation. '
      '8. STATEMENT OF SIGNIFICANCE. The mill is significant in the industrial history of the county. ')*12
PHOTOS=('Smith Mill, Jones County. Photo 1 of 9: north front, camera facing south. Photo 2 of 9: east side, camera facing west. Photographer: J. Doe, 1984. Negative at the state office. ')*14
ok('a nomination reads as a form, and a sheet of photograph captions does not',form.is_form(FORM) and not form.is_form(PHOTOS) and not form.is_form('This document has not yet been digitized.'))
ok('of the files tried, the nomination is the one kept, wherever it comes in the list',form.best_file([('u1',PHOTOS,'pdf'),('u2',FORM,'pdf')])[0]=='u2' and form.best_file([('u2',FORM,'pdf'),('u1',PHOTOS,'pdf')])[0]=='u2',form.best_file([('u1',PHOTOS,'pdf'),('u2',FORM,'pdf')])[0])
b=form.best_file([('u1',PHOTOS,'pdf')])
ok('with only the photographs to be had they are kept, and marked as not the nomination',b[0]=='u1' and b[3] is False,b[0])
ok('nothing but stand-in pages: nothing kept',form.best_file([('u1','This document has not yet been digitized.','pdf'),('u2','','pdf')]) is None)
A=form.other_addresses('85000942')
ok('the other Park Service addresses for a number: the Register\'s text copy and its PDF, then the landmarks\' two',A==['https://npgallery.nps.gov/GetAsset/NRHP/85000942_text','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000942.pdf','https://npgallery.nps.gov/GetAsset/NHLS/85000942_text','https://npgallery.nps.gov/pdfhost/docs/NHLS/Text/85000942.pdf'],A)
ok('a file known to be better than the ones the record lists is tried first',form.known_files('98000251')==['https://npgallery.nps.gov/GetAsset/e466484d-b699-4bb3-8ee1-4d63ce3a6fac'] and form.known_files('85000942')==[])
ok('a number whose text copy is known to be of another place says so',bool(form.wrong_text('68000035')) and bool(form.wrong_text('72001173')) and form.wrong_text('85000942') is None,form.wrong_text('68000035'))
# a nomination with a long list of its photographs is still the nomination (96000525, Renick Farm, West Virginia: twenty-five form
# words, seventy photograph words, and it was kept as "photographs, captions only"; a research pass, December 22, 2026)
LONGLOG=('7. Description\nArchitectural Classification: Late 18th century colonial\nNarrative Description\nThe house is a two-story stone dwelling. '*3
         +'8. Statement of Significance\nThe farm is significant under Criterion C. '*3+'9. Major Bibliographical References\nCounty deed books.\n10. Geographical Data\nVerbal Boundary Description: the parcel.\n11. Form Prepared By\n'
         +''.join('Photograph No. %d. Photographer: a name. Original photograph furnished by owner. Negative with the state office. Camera facing southwest.\n'%k for k in range(1,26)))
ok('a nomination with a long log of its photographs still reads as the nomination',form.is_form(LONGLOG),len(LONGLOG))
ok('and a sheet of captions does not become one by being long',not form.is_form(PHOTOS*6))
ok('six more numbers that hand back another place are on the list',all(form.wrong_text(r) for r in ('71000078','74000917','75000286','80001682','79000358','79000009')) and 'Milwaukee' in form.wrong_text('79000009'),[r for r in ('71000078','74000917','75000286','80001682','79000358','79000009') if not form.wrong_text(r)])
ok('an Iowa form read from its text layer comes with a warning that the typed-in lines may be missing',bool(form.typed_warning('ia','text layer')) and 'page' in form.typed_warning('ia','text layer').lower() and not form.typed_warning('ny','text layer') and not form.typed_warning('ia','read from the page pictures (OCR)'),form.typed_warning('ia','text layer') if hasattr(form,'typed_warning') else 'no typed_warning')
# ---- the rocks and caves pass, December 23, 2026 ----
# 1. "Address Restricted". Lovelock Cave, Council Rocks, Burro Schmidt's Tunnel, Indian God Rock and Beaver Valley Rock Shelter each
#    sent a session round every address for a form the Park Service does not give out: the record says so in two words.
ok('a record that says "Address Restricted" is known as one whose form is kept back',form.restricted({'Title':'Lovelock Cave','Locations':'State: Nevada County: Churchill County Lovelock ; Address Restricted'}) and form.restricted({'Note':'Address Restricted'}) and not form.restricted({'Locations':"State: Illinois County: Jackson County Grand Tower ; Devil's Backbone Park"}) and not form.restricted({}))
import io as _io,contextlib as _cl,json as _json
RECR='<b>Title:</b> Lovelock Cave <b>National Register Information System ID:</b> 84002073 <b>Areas Of Significance:</b> PREHISTORIC <b>Resource Type:</b> SITE <b>Date Published:</b> 5/24/1984 <b>Parks:</b> National Register of Historic Places <b>Locations:</b> State: Nevada County: Churchill County Lovelock ; Address Restricted <b>Rating:</b>'
class _Rec: status_code=200; text=RECR; content=RECR.encode()
class _R404: status_code=404; text=''; content=b''
_asked=[]; _called=[]; _sc=form.state_copy
form._get=lambda u,timeout=90: (_asked.append(u) or (_Rec if 'AssetDetail' in u else _R404))
form.state_copy=lambda *a,**k: (_called.append(a) or (None,'x',None))
_b=_io.StringIO()
with _cl.redirect_stdout(_b): form.look('84002073')
_o=_b.getvalue(); form.state_copy=_sc
ok('for such a listing it says in one line that the form is kept back, and that this says nothing about visiting','Address Restricted' in _o and 'kept back' in _o and 'visit' in _o and 'is not the end' not in _o,_o[:700])
ok('it does not go to the state for a copy of a form no state gives out',_called==[],_called)
ok('and it still reads the record and tries the record\'s own files once',"Lovelock Cave" in _o and 'READ: the record' in _o and not any('pdfhost' in u for u in _asked),[u for u in _asked][:6])
# 1a. the record page that answers 504 (three of the day's numbers did, and each came back on a second asking): it is asked up to
#     three times, a pause between, before the tool says it did not answer
class _R504: status_code=504; text='Gateway Time-out'; content=b''
_n=[0]; _slept=[]; _pz=getattr(form,'_pause',None); form._pause=_slept.append
def _g504(u,timeout=90):
    if 'AssetDetail' in u:
        _n[0]+=1; return _R504 if _n[0]<3 else _Rec
    return _R404
form._get=_g504; _b=_io.StringIO()
with _cl.redirect_stdout(_b): form.look('84002073')
ok('a record page that answers 504 twice and then opens is read',_n[0]==3 and 'Lovelock Cave' in _b.getvalue() and 'did not answer' not in _b.getvalue(),[_n[0],_b.getvalue()[:200]])
ok('with a pause before each new asking',len(_slept)==2 and all(x>0 for x in _slept),_slept)
_n[0]=-99; del _slept[:]; _b=_io.StringIO()
with _cl.redirect_stdout(_b): form.look('84002073')
ok('one that answers 504 every time is said not to have answered, after three askings',_b.getvalue().count('did not answer (HTTP 504')==1 and 'three' in _b.getvalue() and len(_slept)==2,_b.getvalue()[:300])
if _pz is not None: form._pause=_pz
# 2. Illinois. The Park Service has scanned few Illinois forms; the state keeps its own, listed in the map service behind its
#    historic-resources viewer: one layer of properties (its own number, the name, the Register's number where it was typed in)
#    and one index of files by the state's number.
ILROWS=[{'REFNUM':'205544','SignificantName':'Cave-In-Rock','OtherName':'Big Cave; Rock and Cave','NRCertNo':'          ','RESTRICTED':'0'},
        {'REFNUM':'200166','SignificantName':'Grand Tower Mining, Manufacturing and Transportation Company Site','NRCertNo':'79000839','RESTRICTED':'0'},
        {'REFNUM':'123684','SignificantName':'Thompson, James S., House','NRCertNo':'02000846','RESTRICTED':'0'}]
ok('Illinois\'s row for a listing is found by the Register\'s number',(form.il_pick(ILROWS,'79000839','whatever it is called') or {}).get('REFNUM')=='200166')
ok('and by its name where the state left the number blank',(form.il_pick(ILROWS,'98000984','Cave-In-Rock') or {}).get('REFNUM')=='205544')
ok('a name that only shares a surname with another listing finds nothing',form.il_pick(ILROWS,'00000000','Thompson Brothers Rock Art') is None and form.il_pick([],'79000839','x') is None)
D='https://idnr.maps.arcgis.com/sharing/rest/content/items/34ae51293546453295c8a1a0b5d34a11/data'
ok('the file\'s address is taken out of the viewer the state wraps some of them in',form.il_file('https://docs.google.com/viewer?url='+D)==D and form.il_file(D)==D)
ok('an address that is not in the state\'s own file store is not fetched',form.il_file('https://example.org/x.pdf') is None and form.il_file('http://idnr.maps.arcgis.com.example.org/x') is None and form.il_file('') is None and form.il_file(None) is None)
class _J:
    def __init__(s,o): s.status_code=200; s.text=_json.dumps(o); s.content=s.text.encode()
class _PDF: status_code=200; text=''; content=b'%PDF-1.4 stand-in'; url=D
def _il(rows,files,log):
    def g(u,timeout=90):
        log.append(u)
        if '/FeatureServer/0/query' in u: return _J({'features':[{'attributes':r} for r in rows]})
        if '/FeatureServer/1/query' in u: return _J({'features':[{'attributes':{'refnum':'200166','url':f}} for f in files]})
        return _PDF if u==D else _R404
    return g
_pt=form._pdf_text; form._pdf_text=lambda b,path: (FORM,'text layer'); _log=[]
form._get=_il([ILROWS[1]],['https://docs.google.com/viewer?url='+D],_log)
_t,_how,_u=form.state_copy('il','Grand Tower Mining, Manufacturing and Transportation Company Site','79000839',form.W)
ok('Illinois: the state\'s own file is read, and the answer says whose it is',_t==FORM and 'Illinois' in (_how or '') and _u==D,[_how,_u])
ok('the question to the state names the Register\'s number',any('79000839' in u for u in _log),_log[:1])
_log=[]; form._get=_il([dict(ILROWS[1],RESTRICTED='1')],[D],_log)
_t,_how,_u=form.state_copy('il','Grand Tower Mining, Manufacturing and Transportation Company Site','79000839',form.W)
ok('a property Illinois marks restricted is not fetched, and the answer says so',_t is None and 'restricted' in _how.lower() and D not in _log,_how)
_log=[]; form._get=_il([ILROWS[1]],[],_log)
_t,_how,_u=form.state_copy('il','Grand Tower Mining, Manufacturing and Transportation Company Site','79000839',form.W)
ok('a property with no file in the state\'s index says that, with the state\'s own number for it',_t is None and '200166' in _how and 'no file' in _how,_how)
_log=[]; form._get=_il([],[],_log)
_t,_how,_u=form.state_copy('il','Thompson Brothers Rock Art','78003447',form.W)
ok('a listing the state\'s layer does not hold says so',_t is None and 'not' in _how.lower() and 'Illinois' in _how,_how)
form._get=lambda u,timeout=90: _R403
_t,_how,_u=form.state_copy('il','Cave-In-Rock','98000984',form.W)
ok('Illinois after a 403: says this machine is not let through, not "try again"',_t is None and 'not let through' in _how,_how)
form._pdf_text=_pt
# ---- notes from the first six unworked counties, December 26, 2026 ----
# 1. A sheet of captions headed "Description (1 of 11): Front view ..." was taken for the nomination, because the word Description came
#    eleven times, and the nomination filed after it was never opened (seven Georgia and other listings: 84001159, 84001156 ...).
CAPS=''.join('Description (%d of 11): %s view; photo- grapher facing northeast. MADE-UP BAPTIST CHURCH AND CEMETERY Near Nowhere, Some County, Georgia Photographer: A. Person Negative filed: Georgia Department of Natural Resources Date: February, 1983 '%(i,('Front','Rear','Side')[i%3]) for i in range(1,12))
ok('a sheet of captions headed "Description (1 of 11)" is not taken for the nomination',len(CAPS)>1500 and not form.is_form(CAPS))
ok('so the nomination filed after it is the one kept',form.best_file([('u1',CAPS,'pdf'),('u2',FORM,'pdf')])[0]=='u2' and form.best_file([('u1',CAPS,'pdf'),('u2',FORM,'pdf')])[3] is True)
ok('a real nomination is still one, whatever its list of photographs is headed',form.is_form(FORM+' '+CAPS) and form.is_form(LONGLOG))
# 1b. The Georgia courthouses of 1980 were filed as one thematic nomination with a one-page "architectural survey form" for each building.
#     That page is the whole of what was filed for its courthouse, and at 2,400 characters with none of a long form's headings it was
#     called "captions only" (80001268 Worth County, 80001113 Macon County).
SURVEY=('THEMATIC NATIONAL REGISTER NOMINATION - MADE-UP STATE COURTHOUSES ARCHITECTURAL SURVEY FORM Name of Structure: Made-up County Courthouse Location: Courthouse Square, Nowhere Cost: Unknown Date of Construction: 1894 Architect/builder: Unknown Contractor: Unknown DESCRIPTION: Style: Romanesque Facade Material: Brick Condition: Good '+'Sitting on its square, the two story courthouse has four corner pavilions and arched entries. '*20)
ok('the one-page survey form of a thematic nomination is the form for its building, short as it is',len(SURVEY)<4000 and form.is_form(SURVEY),len(SURVEY))
ok('a sheet of captions is not let in by that door, whatever it is headed',not form.is_form('THEMATIC NATIONAL REGISTER NOMINATION - MADE-UP STATE COURTHOUSES '+CAPS) and not form.is_form('ARCHITECTURAL SURVEY FORM '+PHOTOS))
# 2. The record page that is another listing's. 11000237 opened with Port Chicago's title over a place, an architect and years that
#    belong to a streetcar at Lakewood, Colorado. Asked by number alone, the tool had nothing to hold the page against. Where this
#    workspace has the Register's own list for a state (cache/nrhp), the number is looked up there first.
import tempfile as _tf,shutil as _sh
_T=_tf.mkdtemp(); _here=os.getcwd(); os.chdir(_T)
try:
    os.makedirs('cache/nrhp'); _json.dump([{'ref':'11000237','n':'Port Chicago Naval Magazine National Memorial','town':'Concord','county':'Contra Costa'},{'ref':'100007817','n':'Made-up Drive-In','town':'Nowhere','county':'Some'}],open('cache/nrhp/ca.json','w'))
    ok('a number is looked up in the Register lists this workspace holds',form.listed('11000237')==('ca','Port Chicago Naval Magazine National Memorial') and form.listed('99999999') is None,form.listed('11000237'))
    RECM='<b>Title:</b> Port Chicago Naval Magazine National Memorial <b>National Register Information System ID:</b> 11000237 <b>Architects:</b> Woeber Car Company <b>Significant Years:</b> 1911 1950 <b>Resource Type:</b> DISTRICT <b>Date Published:</b> 5/2/2011 <b>Parks:</b> National Register of Historic Places <b>Locations:</b> State: Colorado County: Jefferson County Lakewood'
    class _RecM: status_code=200; text=RECM; content=RECM.encode()
    _asked=[]; _called=[]; _sc=form.state_copy; _lp=form.living_places
    form._get=lambda u,timeout=90: (_asked.append(u) or (_RecM if 'AssetDetail' in u else _R404))
    form.state_copy=lambda *a,**k: (_called.append(a) or (None,'x',None)); form.living_places=lambda *a,**k:(None,'not found')
    _b=_io.StringIO()
    with _cl.redirect_stdout(_b): form.look('11000237')
    _o=_b.getvalue()
    ok('a record page that is in another state than the Register\'s own list says is not used, and the tool says so',"NOT TO BE USED" in _o and 'California' in _o and 'Colorado' in _o,_o[:500])
    ok('nothing from that page is printed as a fact about the place: not its architect, not its years','Woeber' not in _o and '1911' not in _o and 'READ: the record' not in _o,_o[:700])
    ok('its files are left alone too, and the state\'s copy is asked for by the list\'s name',not any('GetAsset' in u or 'pdfhost' in u for u in _asked) and _called and _called[0][0]=='ca' and 'Port Chicago' in _called[0][1],(_asked[:4],_called[:1]))
    del _asked[:]; del _called[:]; form._get=lambda u,timeout=90: (_asked.append(u) or _R404)
    class _R200: status_code=200; text='<html>no record</html>'; content=b'x'
    form._get=lambda u,timeout=90: (_asked.append(u) or (_R200 if 'AssetDetail' in u else _R404)); _b=_io.StringIO()
    with _cl.redirect_stdout(_b): form.look('100007817')
    _o=_b.getvalue()
    ok('a number with no record page is still named from the list, and the state\'s copy is tried by that name','Made-up Drive-In' in _o and _called and _called[0][0]=='ca' and 'not tried (the state or the name is not known' not in _o,_o[:600])
    os.remove('cache/nrhp/ca.json'); del _called[:]; form._get=lambda u,timeout=90: (_asked.append(u) or (_RecM if 'AssetDetail' in u else _R404)); _b=_io.StringIO()
    with _cl.redirect_stdout(_b): form.look('11000237')
    ok('with no list here the known bad number still carries its warning',"CHECK WHAT CAME BACK" in _b.getvalue() and 'Lakewood' in _b.getvalue(),_b.getvalue()[-600:])
    form.state_copy=_sc; form.living_places=_lp
finally: os.chdir(_here); _sh.rmtree(_T,ignore_errors=True)
# 3. Texas keeps its own copies, by the Register's number (atlas.thc.texas.gov/NR/pdfs/<number>/<number>.pdf); the Park Service's copies of
#    Texas forms met that day were blank stand-ins. From some sessions only the web fetch tool is let through to it.
class _RPdf: status_code=200; content=b'%PDF-1.4 made up'; text=''
_asked=[]; _pt2=form._pdf_text; form._pdf_text=lambda b,p:(FORM,'text layer')
form._get=lambda u,timeout=90: (_asked.append(u) or _RPdf)
_t,_how,_u=form.state_copy('tx','Old Maverick County Courthouse','80004138',_tf.gettempdir())
ok('Texas: the state\'s copy is asked for at its own address, by the number alone',_u=='https://atlas.thc.texas.gov/NR/pdfs/80004138/80004138.pdf' and _t==FORM and _asked==[_u],(_u,_asked))
form._get=lambda u,timeout=90: _R403
_t,_how,_u=form.state_copy('tx','Old Maverick County Courthouse','80004138',_tf.gettempdir())
ok('refused from this machine: it says so, names the web fetch tool and gives the address to open',_t is None and 'web fetch' in _how and 'not let through' in _how and str(_u).endswith('/80004138/80004138.pdf'),(_how,_u))
form._get=lambda u,timeout=90: _R404
_t,_how,_u=form.state_copy('tx','Old Maverick County Courthouse','80004138',_tf.gettempdir())
ok('no file there for that number: it says so, and does not call it refused',_t is None and '404' in _how and 'web fetch' not in _how,_how)
form._pdf_text=_pt2
# ---- from the whole list of the unworked counties pass, December 27, 2026 ----
# The Park Service hands out one 22,151-byte PDF for every form it has not scanned. Where the reader made any text of it, it was kept as
# the form (09000648, 05001090, 83000974). It is known by its size, whatever text comes out of it.
ok('the Park Service\'s stand-in file is known by its size',form.stand_in(b'%PDF-'+b'x'*(22151-5)) and not form.stand_in(b'%PDF-'+b'x'*30000) and not form.stand_in(b''))
GONE0='UNITED STATES DEPARTMENT OF THE INTERIOR NATIONAL PARK SERVICE. REQUEST FOR REMOVAL FROM THE NATIONAL REGISTER OF HISTORIC PLACES. The Made-up Log Barn was razed between 1995 and 1999. '+FORM
_T2=_tf.mkdtemp(); _h2=os.getcwd(); os.chdir(_T2)
try:
    class _RecP: status_code=200; text='<b>Title:</b> Made-up Mill <b>National Register Information System ID:</b> 09000648 <b>Locations:</b> State: Iowa County: Some County Nowhere <a href="/GetAsset/aaaaaaaa-1111-2222-3333-444444444444">x</a>'; content=text.encode()
    class _RStand: status_code=200; content=b'%PDF-'+b'x'*(22151-5); text=''
    _pt3=form._pdf_text; form._pdf_text=lambda b,p:(FORM,'text layer'); _sc3=form.state_copy; _lp3=form.living_places
    form._get=lambda u,timeout=90:(_RecP if 'AssetDetail' in u else _RStand if 'GetAsset' in u else _R404)
    form.state_copy=lambda *a,**k:(None,'x',None); form.living_places=lambda *a,**k:(None,'not found')
    _b=_io.StringIO()
    with _cl.redirect_stdout(_b): form.look('09000648')
    _o=_b.getvalue()
    ok('the stand-in is never kept as the form, whatever text was made of it','READ: the record, the form' not in _o and 'stand-in' in _o,_o[-500:])
    class _RGone: status_code=200; content=b'%PDF-'+b'x'*30000; text=''
    form._pdf_text=lambda b,p:(GONE0,'text layer'); form._get=lambda u,timeout=90:(_RecP if 'AssetDetail' in u else _RGone if 'GetAsset' in u else _R404)
    _b=_io.StringIO()
    with _cl.redirect_stdout(_b): form.look('09000648')
    _o=_b.getvalue()
    ok('a form that begins with the removal is read, and the reader is told loudly not to write the place up as standing','the form (Park Service)' in _o and 'REMOVAL FROM THE REGISTER' in _o and 'do NOT write it up as standing' in _o,_o[-700:])
    form._pdf_text=_pt3; form.state_copy=_sc3; form.living_places=_lp3
finally: os.chdir(_h2); _sh.rmtree(_T2,ignore_errors=True)
# A file that begins with the listing's removal: 79001191 (a log barn at Linwood, Minnesota) was razed between 1995 and 1999 and struck
# in 2016, and nearly went on the map as standing.
GONE='UNITED STATES DEPARTMENT OF THE INTERIOR NATIONAL PARK SERVICE. REQUEST FOR REMOVAL FROM THE NATIONAL REGISTER OF HISTORIC PLACES. The Made-up Log Barn was razed between 1995 and 1999. '+FORM
ok('a file that begins with a removal is flagged',form.removal(GONE) and form.removal('The property was removed from the National Register on March 3, 2016. '+FORM) and not form.removal(FORM) and not form.removal(LONGLOG))
ok('a state with no road yet is told which states have one, Illinois and Texas among them','Illinois' in form.state_copy('nv','Lovelock Cave','84002073',form.W)[1] and 'Texas' in form.state_copy('nv','Lovelock Cave','84002073',form.W)[1],form.state_copy('nv','Lovelock Cave','84002073',form.W)[1])
form._get=_real_get; form.W=_real_w
print(f'{len(fails)} FAILED' if fails else 'form test passed'); sys.exit(1 if fails else 0)
