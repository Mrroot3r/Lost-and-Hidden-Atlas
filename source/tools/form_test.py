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
form._get=_real_get; form.W=_real_w
print(f'{len(fails)} FAILED' if fails else 'form test passed'); sys.exit(1 if fails else 0)
