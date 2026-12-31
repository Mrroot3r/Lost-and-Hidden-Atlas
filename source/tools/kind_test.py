#!/usr/bin/env python3
"""The kinds that Civic and "Houses, bridges & landmarks" were split into (December 21, 2026).

  python3 tools/kind_test.py        (from the workspace)

What it guards:
- the list of kinds is the same in the rules (kindrule.KINDS), in the app (CAT and CATS in src/app.js) and in the families a filter
  chip stands for (FAMILY in both);
- a place is sorted only when its name, or the list it came in, plainly says one kind, and only into a kind its catch-all may give;
- the answer is kept as the fact "kind", and the build lays it over the place's cat;
- tools/kinds.py sorts the map in one go, lists what is left with the reason, and does not hand out a place that has an answer.
"""
import os,sys,re,json,subprocess,tempfile,shutil,ast
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import kindrule as K, factrule as R
n=bad=0
def ok(what,cond,more=''):
    global n,bad; n+=1
    if not cond: bad+=1; print('FAIL '+what+(('  ['+str(more)[:300]+']') if more!='' else ''))
S=lambda name,cat,new='': K.sort({'name':name,'cat':cat,'new':new})

# ---- one list of kinds ----
app=open(os.path.join(W,'src','app.js'),encoding='utf-8').read()
CAT=re.findall(r"(\w+):\['[^']+','#[0-9a-f]{6}'\]",re.search(r'const CAT=\{[^\n]*\};',app).group(0))
CATS=re.findall(r"(\w+):'",re.search(r'const CATS=\{[^\n]*\};',app).group(0))
ok('the rules and the app list the same kinds, in the same order',tuple(CAT)==K.KINDS and tuple(CATS)==K.KINDS,(CAT,CATS))
cols=re.findall(r"'(#[0-9a-f]{6})'\]",re.search(r'const CAT=\{[^\n]*\};',app).group(0))
ok('every kind has a colour of its own',len(set(cols))==len(K.KINDS),len(set(cols)))
fam=re.search(r'const FAMILY=(\{[^\n;]*\});',app)
ok('the families a filter chip stands for are the same in the app and the rules',bool(fam) and {k:tuple(v) for k,v in json.loads(re.sub(r"(\w+):",r'"\1":',fam.group(1).replace("'",'"'))).items()}==dict(K.FAMILY),fam.group(1) if fam else 'no FAMILY in app.js')
ok('every new kind has a place it is split from, and a name',all(any(k in v for v in K.FROM.values()) for k in K.NEW) and set(K.LABEL)==set(K.NEW))

# ---- sorting by name ----
for name,cat,want in (('Dubuque County Courthouse','civic','gov'),('Clearmont Jail','civic','jail'),('Old Town Hall','civic','gov'),
                      ('Napoleon Carnegie Library','civic','library'),('Fulton Opera House','civic','theatre'),('State Theatre','civic','theatre'),('Capitol Theatre, Port Hope','civic','theatre'),
                      ('Masonic Temple','civic','lodge'),('Odd Fellows Hall','civic','lodge'),('Gilman State Bank','civic','bank'),('Buck Creek School','civic','school'),('Octagonal Schoolhouse','civic','school'),
                      ('Rush Rhees Library, University of Rochester','civic','library'),('Recitation Hall, Wittenberg University','inst','school'),
                      ('Captain William Kennedy House','landmark','house'),('Arryl House ruins','landmark','house'),('Joslyn Castle','landmark','mansion'),('Victoria Mansion (Morse-Libby House)','landmark','mansion'),
                      ('Bunker Hill Covered Bridge','landmark','cbridge'),('1890 House Museum (Wickwire mansion)','landmark','mansion'),('Edgewood (Thomas House)','landmark','house'),('Idaho State Capitol','civic','gov')):
    k,why=S(name,cat); ok('%s, among %s, is sorted as %s'%(name,cat,want),k==want,(k,why))
ok('a place from a list of Carnegie libraries is a library whatever it is called now',S('Livermore History Center','civic','carnegie_cab_qmzt')==('library','it came in a list of Carnegie libraries'))
for name,cat,part in (('Town Hall and Library','civic','more than one'),('Wyoming State Training School','inst','needs a look'),
                      ('National Realty Building (Key Bank Center)','civic','brackets'),('Seward House Museum','civic','not often'),('Old Brick Store','landmark','not often'),
                      ('Alabama Power Building','civic','does not say'),('Francis Hebert Machine Shop','civic','does not say'),('St. Vincent Villa (orphanage)','inst','needs a look'),('The Magnolias','landmark','does not say'),('Carrie Tower, Brown University','landmark','not often')):
    k,why=S(name,cat); ok('%s is left where it is (%s)'%(name,part),k is None and part in why,(k,why))
ok('a place in a kind that was not split is never sorted',S('First Baptist Church','worship')[0] is None and S('Smith House Hotel','hotel')[0] is None)
ok('an opera house, a court house and a meeting house are not houses',K.says('Fulton Opera House')==['theatre'] and K.says('Old Court House')==['gov'] and 'house' not in K.says('Friends Meeting House'))

# ---- post offices, banks and shops (December 23, 2026) ----
# The owner, with the icons on his phone: post offices "have like the government building sign, which I think isn't the right fit ...
# you could just have a piece of mail as a post office"; and banks "could have the same symbol, but with like a $ sign". So a post
# office is a kind of its own, split from the courthouses and town halls, and a bank is split from the shops it shared a kind with.
for name,cat,want in (('Hudson Post Office','civic','post'),('US Post Office (Hudson)','gov','post'),('Old Post Office (Oneonta City Hall)','gov','post'),("Lee's Summit History Museum (1939 post office)",'gov','post'),
                      ('Ancien bureau de poste','gov','post'),('Old Brick Store','civic','shop'),('Gilligan and Stevens Block','bank','shop'),('Nickels Arcade','bank','shop'),('West Side Market','bank','shop'),
                      ('Gilman State Bank','civic','bank'),('Mercantile National Bank Building','civic','bank'),('Cedar Rapids Savings Bank Building (Guaranty Bank)','civic','bank')):
    k,why=S(name,cat); ok('%s, among %s, is sorted as %s'%(name,cat,want),k==want,(k,why))
for name,cat,part in (('Selkirk Post Office and Customs Building','civic','more than one'),('U.S. Post Office and Courthouse','gov','more than one'),('Farmers Bank Block','bank','more than one'),
                      ('Dubuque County Courthouse','gov','the kind it has'),('Gilman State Bank','bank','the kind it has'),('Searcy Municipal Courthouse (old Post Office)','gov','the kind it has'),
                      ('Tiffany and Company Building','bank','does not say')):
    k,why=S(name,cat); ok('%s, among %s, is left where it is (%s)'%(name,cat,part),k is None and part in why,(k,why))
ok('post offices and shops are kinds with a name, split from the government buildings and the banks, and both are in the civic family',
   K.LABEL.get('post')=='Post offices' and 'shop' in K.LABEL and K.LABEL.get('bank')=='Banks' and 'post' in K.FROM.get('gov',()) and 'shop' in K.FROM.get('bank',()) and K.family('post')=='civic' and K.family('shop')=='civic',[K.LABEL.get('post'),K.LABEL.get('shop'),K.LABEL.get('bank')])
ok('the catch-alls, whose places wait for a look, are still the three they were: a courthouse is not waiting to be sorted',tuple(getattr(K,'CATCHALL',()))==('civic','landmark','inst'))
ok('the fact "kind" takes the two new kinds',R.clean('kind','post')=='post' and R.clean('kind','shop')=='shop')

# ---- fire towers, barns, iron furnaces, taverns and jails (December 23, 2026) ----
# The owner, the same day, on the icons: "if there's anything else we need to split up, we can do that, because I think the icons make
# it so much clearer ... it doesn't matter if there's more types, because you can immediately tell what it is by looking at it"; and of
# the five put to him, "Yeah, I think those splits are good." Fire towers and barns come out of the landmarks, iron furnaces out of
# the mills, taverns out of the hotels, and jails out of the courthouses and town halls.
for name,cat,want in (('Bramley Mountain fire tower','landmark','tower'),('Hunter Mountain Fire Tower','landmark','tower'),('Carey Dome Fire Lookout, near Burgdorf','landmark','tower'),
                      ('Weed Lookout Tower','landmark','tower'),('Monte Vista Lookout Cabin','landmark','tower'),("Mount Adams Fire Tower and observer's cabin",'landmark','tower'),('First Thought fire lookout cab','landmark','tower'),
                      ('De Turk Round Barn','landmark','barn'),('The Wemp Barn','landmark','barn'),('Grange ronde de Mansonville','landmark','barn'),('Thomas Reburn Polygonal Barn','landmark','barn'),
                      ('Cornwall Furnace','industry','furnace'),('Colburn blast furnace ruins','industry','furnace'),('Sloss Furnaces','industry','furnace'),('Poole Forge','industry','furnace'),
                      ('Tannehill Ironworks','industry','furnace'),('Maramec Iron Works','industry','furnace'),('Clintonville bloomery forge site (Peru Steel and Iron Company)','industry','furnace'),
                      ('Black Horse Tavern','hotel','tavern'),('Old Talbott Tavern','hotel','tavern'),('Virginia Dale Stage Station','hotel','tavern'),('Kimball Stage Stop (Kimball Hotel)','hotel','tavern'),
                      ("Walloomsac Inn (Dewey's Tavern)",'hotel','tavern'),("Michie's Ordinary",'hotel','tavern'),('Halfway House, Wilderness Road','hotel','tavern'),
                      ('Newton County Jail','gov','jail'),('Old Greene County Gaol','gov','jail'),('Squirrel Cage Jail (Pottawattamie County Jail)','gov','jail'),("Lake County Sheriff's House and Jail",'gov','jail'),
                      ("Jackson County 1859 Jail and Marshal's Home",'gov','jail'),('Tombstone Calaboose','civic','jail'),('Village Lockup','gov','jail'),
                      # a tavern filed among the landmarks or the civic buildings, a county jail among the institutions, a barn with its hog house
                      ('Dragoon Springs Stage Station','landmark','tavern'),('Cady Tavern','civic','tavern'),('Huron Historic Gaol','inst','jail'),('Anderson Octagon Barn and Hog House','landmark','barn'),
                      ('Fire Barn No. 5','civic','fire'),      # a fire station has a kind of its own since December 26, 2026

                      # a tavern that was filed as a house is known by its name: Fraunces Tavern is a tavern
                      ('Fraunces Tavern','house','tavern'),('Jug Tavern (Davids-Garrison House)','house','tavern')):
    k,why=S(name,cat); ok('%s, among %s, is sorted as %s'%(name,cat,want),k==want,(k,why))
for name,cat,part in (('Aztec Peak Lookout','landmark','does not say'),('Old Pali Road below the Nu\u02bbuanu Pali Lookout','landmark','does not say'),('Carrie Tower, Brown University','landmark','not often'),
                      ('Heublein Tower','landmark','does not say'),('Round Barn Theatre','landmark','more than one'),
                      ('Park County Courthouse and Jail','gov','more than one'),('Magazine City Hall and Jail','gov','more than one'),('Stone Jail Building and Row House','gov','more than one'),
                      ('Grove Park Inn','hotel','does not say'),('Old Faithful Inn','hotel','does not say'),('Glover House and Tavern','hotel','more than one'),('Lookout Mountain Hotel','hotel','does not say'),
                      ('Lime City kilns','industry','does not say'),('Hibernia iron works and mansion','industry','more than one'),('Furnace Creek Borax Works','industry','does not say'),
('Strang Line car barn, Olathe (now a house)','industry','brackets'),('Ayers-Allen House (Allen House Tavern)','house','the kind it has'),('Captain William Kennedy House','house','the kind it has'),('O. D. Gunn Trade and Sale Barn','civic','not often'),
                      ('Valley Forge Rolling Mill','industry','does not say'),('Stafford Flint Furnace','industry','does not say'),('Halfway House hotel site, Mount Monadnock','hotel','does not say'),('Old Forge Hardware','industry','does not say'),('Eastern State Penitentiary','inst','does not say')):
    k,why=S(name,cat); ok('%s, among %s, is left where it is (%s)'%(name,cat,part),k is None and part in why,(k,why))
ok('a place from a list of fire lookouts is a fire lookout whatever it is called, as a Carnegie library is a library',S('Aztec Peak Lookout','landmark','lookout_az_ltaz')==('tower','it came in a list of fire lookouts') and S('Look See Tree','landmark','lookout_ar_ltar')[0]=='tower' and S('Aztec Peak Lookout','landmark','az_xxxx')[0] is None,[S('Aztec Peak Lookout','landmark','lookout_az_ltaz'),S('Aztec Peak Lookout','landmark','az_xxxx')])
ok('the five are kinds with a name',[K.LABEL.get(k) for k in ('tower','barn','furnace','tavern','jail')]==['Fire towers & lookouts','Barns','Iron furnaces & forges','Taverns, inns & stage stops','Jails & lockups'],[K.LABEL.get(k) for k in ('tower','barn','furnace','tavern','jail')])
ok('each is split from the kind it was in',all(k in K.FROM.get(c,()) for k,c in (('tower','landmark'),('barn','landmark'),('furnace','industry'),('tavern','hotel'),('jail','gov'),('jail','civic'))),{c:K.FROM.get(c) for c in ('landmark','industry','hotel','gov','civic')})
ok('and belongs to that kind\'s family, so one filter chip still stands for both',[K.family(k) for k in ('tower','barn','furnace','tavern','jail')]==['landmark','landmark','industry','hotel','civic'],[K.family(k) for k in ('tower','barn','furnace','tavern','jail')])
ok('a hotel and a mill that have not been split from anything are still kinds of their own',K.family('hotel')=='hotel' and K.family('industry')=='industry')
ok('the catch-alls are still the three they were: a hotel or a mill is not waiting to be sorted',tuple(K.CATCHALL)==('civic','landmark','inst'))
ok('the fact "kind" takes the five',all(R.clean('kind',k)==k for k in ('tower','barn','furnace','tavern','jail')))
ok('a jail is no longer read as a courthouse or town hall, and a courthouse still is',K.says('Newton County Jail')==['jail'] and K.says('Newton County Courthouse')==['gov'],[K.says('Newton County Jail'),K.says('Newton County Courthouse')])
ok('a house, a bank and a bridge are sorted as before',S('Captain William Kennedy House','landmark')[0]=='house' and S('Gilman State Bank','civic')[0]=='bank' and S('Old Stone Arch Bridge','landmark')[0]=='bridge')

# ---- farms, covered bridges, mills, mines, breweries, fire stations and synagogues (December 26, 2026) ----
# The owner, of farmsteads drawn with the landmarks' obelisk: "a good placeholder", and "another pass ... to give those some new icons";
# then: "You can go ahead and work on the new kinds icons." Farms and ranches come out of the landmarks; covered bridges out of the
# bridges (most of them); mills, mines and quarries, and breweries, distilleries and wineries out of the works; fire stations out of
# the courthouses and town halls, where the name rule had put them; synagogues out of the places of worship, which are drawn with a cross.
for name,cat,want in (('Mink Hollow Covered Bridge','bridge','cbridge'),('Horton Mill Covered Bridge','bridge','cbridge'),('Pont couvert de Powerscourt','bridge','cbridge'),('Forge Covered Bridge','bridge','cbridge'),
                      ('Roseman Covered Bridge','landmark','cbridge'),
                      ('Old Stockbridge Grist Mill','industry','mill'),('Stanley Woolen Mill','industry','mill'),('Moulin L\u00e9gar\u00e9','industry','mill'),('Hook Windmill (Old Hook Mill)','industry','mill'),('Hagley Powder Mills','industry','mill'),
                      ('Empire Mine State Historic Park','industry','mine'),('Fisk Quarry','industry','mine'),('Quincy Mine No. 2 Shaft Hoist House','industry','mine'),
                      ('F.X. Matt Brewery (Saranac)','industry','brewery'),('George T. Stagg Distillery (Buffalo Trace)','industry','brewery'),('Schaefer & Brother Malt House','industry','brewery'),('Buena Vista Winery','industry','brewery'),
                      ('Craver Farmstead','landmark','farm'),('Faraway Ranch','landmark','farm'),('Colonel James Barrett Farm','landmark','farm'),('Rancho Camulos','landmark','farm'),
                      ('Fire Station No. 12 (old), Woodlawn','gov','fire'),('Tunxis Hose Firehouse','gov','fire'),('Engine House No. 3','gov','fire'),('Morgan Hook and Ladder Company building','civic','fire'),('Central Fire Station','civic','fire'),
                      ("Temple B'nai Sholom",'worship','synagogue'),('Touro Synagogue','worship','synagogue'),('Congregation Beth Jacob','worship','synagogue'),('Wilborn Temple (the old Temple Beth Emeth)','worship','synagogue')):
    k,why=S(name,cat); ok('%s, among %s, is sorted into %s'%(name,cat,want),k==want,(k,why))
for name,cat in (('Old Stone Arch Bridge','bridge'),('Barnes Mill Bridge','bridge'),      # a bridge at a mill is a bridge
                 ('Trenton Rolling Mill','industry'),('Mill Street Factory','industry'),('Kentucky Mine and stamp mill','industry'),('Mine Hill Preserve','industry'),      # heavy industry, a street, two things, a hill
                 ('Old City Hall and Fire Headquarters','gov'),('Newton County Courthouse','gov'),
                 ('Beth Eden Baptist Church','worship'),('First Church of Christ','worship'),('Masonic Temple','worship'),('Bethel African Methodist Episcopal Church','worship'),
                 ('County Poor Farm','landmark'),('Jenkins Farm House','landmark'),("Zane's Ranch Covered Bridge",'landmark'),('Farmers Market Building','landmark')):
    k,why=S(name,cat); ok('%s, among %s, is left where it is'%(name,cat),k is None,(k,why))
ok('a farmhouse and a homestead are houses, as before, and a fire tower is a fire tower',S('Smith Farmhouse','landmark')[0]=='house' and S('Brown Homestead','landmark')[0]=='house' and S('Hunter Mountain Fire Tower','landmark')[0]=='tower',[S('Smith Farmhouse','landmark'),S('Brown Homestead','landmark'),S('Hunter Mountain Fire Tower','landmark')])
ok('a fire house is no longer read as a courthouse or town hall, and a police station still is',K.says('Central Fire Station')==['fire'] and K.says('Old Police Station')==['gov'],[K.says('Central Fire Station'),K.says('Old Police Station')])
_seven=('farm','cbridge','mill','mine','brewery','fire','synagogue')
ok('the seven are kinds with a name',[K.LABEL.get(k) for k in _seven]==['Farms & ranches','Covered bridges','Mills','Mines & quarries','Breweries & distilleries','Fire stations','Synagogues'],[K.LABEL.get(k) for k in _seven])
ok('each is split from the kind it was in',all(k in K.FROM.get(c,()) for k,c in (('farm','landmark'),('cbridge','bridge'),('cbridge','landmark'),('mill','industry'),('mine','industry'),('brewery','industry'),('fire','gov'),('fire','civic'),('synagogue','worship'))),{c:K.FROM.get(c) for c in ('landmark','bridge','industry','gov','civic','worship')})
ok('and belongs to that kind\'s family, so one filter chip still stands for both',[K.family(k) for k in _seven]==['landmark','landmark','industry','industry','industry','civic','worship'],[K.family(k) for k in _seven])
ok('the fact "kind" takes the seven',all(R.clean('kind',k)==k for k in _seven))
ok('the catch-alls are still the three they were: a bridge, a mill or a church is not waiting for a look',tuple(K.CATCHALL)==('civic','landmark','inst'))
import agerule as _A, starrule as _ST
ok('a covered bridge is still let through the year line, by its kind or by its name',_A.stays({'cat':'cbridge','name':'Smith Bridge','st':'standing'})=='covered bridge' and _A.stays({'cat':'bridge','name':'Smith Covered Bridge','st':'standing'})=='covered bridge' and _A.stays({'cat':'bridge','name':'Smith Bridge','st':'standing'})=='',[_A.stays({'cat':'cbridge','name':'Smith Bridge','st':'standing'}),_A.stays({'cat':'bridge','name':'Smith Bridge','st':'standing'})])
_p=lambda cat:{'name':'Smith Works','cat':cat,'st':'standing','story':'','hook':'','look':''}
# A plain mill is a 2 since December 30, 2026 (the owner's ratings: "most covered bridges and mills"; MORE in starrule.py leaves mills out), so a mill no longer gets what the works get.
ok('a mine and a brewery get the first guess at their stars that the works they were among get, and a plain mill gets a 2',_ST.first(_p('mine'))==_ST.first(_p('industry')) and _ST.first(_p('brewery'))==_ST.first(_p('industry')) and _ST.first(_p('mill'))==2,[_ST.first(_p(c)) for c in ('industry','mill','mine','brewery')])

# ---- kept as a fact ----
ok('the fact "kind" takes a kind on the list and nothing else',R.clean('kind','library')=='library' and R.clean('kind','civic')=='civic' and R.clean('kind','Library')=='library' and R.clean('kind','castle') is None,sorted(R.KEYS))

# ---- mistakes found by reading what the first sort did (December 21, 2026), each a rule now ----
_s=lambda name,cat: K.sort({'name':name,'cat':cat})[0]
ok('Moose Jaw is a city, not a Moose lodge',_s('Land Titles Building, Moose Jaw (Yvette Moore Gallery)','civic') is None and _s('Old CPR Station, Moose Jaw','civic') is None and _s('Moose Lodge No. 12','civic')=='lodge' and _s('Loyal Order of Moose Building','civic')=='lodge',
   [_s('Land Titles Building, Moose Jaw (Yvette Moore Gallery)','civic'),_s('Old CPR Station, Moose Jaw','civic'),_s('Moose Lodge No. 12','civic'),_s('Loyal Order of Moose Building','civic')])
ok('a state institution called a school stays among the institutions',all(_s(x,'inst') is None for x in ('Belchertown State School','Enid State School (Oklahoma Institution for the Feeble-Minded)','Dixon State School (Illinois State Colony for Epileptics)','Rainier School (Western State Custodial School)','Fernald School','Ladd School site','Stewart Indian School','Kansas School for the Deaf, Roth Building')),
   [x for x in ('Belchertown State School','Enid State School (Oklahoma Institution for the Feeble-Minded)','Dixon State School (Illinois State Colony for Epileptics)','Rainier School (Western State Custodial School)','Fernald School','Ladd School site','Stewart Indian School','Kansas School for the Deaf, Roth Building') if _s(x,'inst')])
ok('a college, university, academy or seminary among the institutions is still a school',all(_s(x,'inst')=='school' for x in ('Main Building, Vassar College','Wentworth Military Academy campus','Wartburg Theological Seminary','Healy Hall, Georgetown University','Albion State Normal School campus')),
   [(x,_s(x,'inst')) for x in ('Main Building, Vassar College','Wentworth Military Academy campus','Wartburg Theological Seminary','Healy Hall, Georgetown University','Albion State Normal School campus')])
ok('and a plain school among the civic buildings is one',_s('Union Free School, Downsville','civic')=='school' and _s('Dill School','civic')=='school')
ok('a college of physicians is a society, and buildings "at" a university were not built as its',_s('College of Physicians of Philadelphia (Mütter Museum)','inst') is None and _s("Lomaland: the Theosophists' buildings at Point Loma Nazarene University",'inst') is None)
ok('a hall named Castle at a university is a school building',_s('Old Castle Hall, Baker University','inst')=='school',_s('Old Castle Hall, Baker University','inst'))
ok('words in brackets make a house a mansion only when they end in the word',_s('Hammond House (Philipsburg Manor tenant farmhouse)','landmark')=='house' and _s('Rose Hill (Gist mansion)','landmark')=='mansion' and _s("Yates House (Yates Mansion, the Governor's Inn)",'landmark')=='mansion' and _s('1890 House Museum (Wickwire mansion)','landmark')=='mansion',
   [_s('Hammond House (Philipsburg Manor tenant farmhouse)','landmark'),_s('Rose Hill (Gist mansion)','landmark'),_s("Yates House (Yates Mansion, the Governor's Inn)",'landmark'),_s('1890 House Museum (Wickwire mansion)','landmark')])
ok('among the institutions only a mansion or an estate is taken for one: a manor may be a home for the aged and a castle a college',all(_s(x,'inst') is None for x in ('Utah State Hospital (Territorial Insane Asylum) and its Castle','Menands Manor (Home for Aged Men)','Westminster Castle (Westminster University)','Camp Bothin: Manor House and the Arequipa Sanatorium','Sage Estate Trails (the Fern Brook estate woods)')) and _s('Kearney Mansion','inst')=='mansion' and _s('Glensheen, the Congdon estate','inst')=='mansion',
   [(x,_s(x,'inst')) for x in ('Utah State Hospital (Territorial Insane Asylum) and its Castle','Menands Manor (Home for Aged Men)','Westminster Castle (Westminster University)','Camp Bothin: Manor House and the Arequipa Sanatorium','Sage Estate Trails (the Fern Brook estate woods)','Kearney Mansion','Glensheen, the Congdon estate')])
ok('a castle that is a hill, a fort or the end of a road is not a mansion',_s('Castle Hill National Historic Site','landmark') is None and _s('Whiteface Veterans Memorial Highway and the Castle','landmark') is None and _s('Castle Clinton','landmark') is None and _s('Singer Castle, Dark Island','landmark')=='mansion' and _s('Ha Ha Tonka castle ruins','landmark')=='mansion',
   [_s('Castle Hill National Historic Site','landmark'),_s('Whiteface Veterans Memorial Highway and the Castle','landmark'),_s('Castle Clinton','landmark'),_s('Singer Castle, Dark Island','landmark'),_s('Ha Ha Tonka castle ruins','landmark')])
ok('trails on an old estate are not the mansion, and Trail End is one',_s('Sage Estate Trails (the Fern Brook estate woods)','inst') is None and _s('Trail End (Kendrick Mansion)','landmark')=='mansion',[_s('Trail End (Kendrick Mansion)','landmark')])
ok('a funeral home, a memorial building and a park\'s lake house are not houses (a fire tower with its cabin is a fire tower: below)',all(_s(x,'landmark') is None for x in ('H. W. Gates Funeral Home','Lincoln Birthplace Memorial Building','Washington Park Lake House','Henry Draper Observatory (Draper Cottage)')) and _s('J. Stuart Wells House (Parsons Funeral Home)','landmark')=='house' and _s('Elvis Presley Birthplace','landmark')=='house' and _s("Grey Owl's Cabin, Ajawaan Lake",'landmark')=='house',
   [(x,_s(x,'landmark')) for x in ('H. W. Gates Funeral Home',"Mount Adams Fire Tower and observer's cabin",'Lincoln Birthplace Memorial Building','Washington Park Lake House','Henry Draper Observatory (Draper Cottage)','J. Stuart Wells House (Parsons Funeral Home)','Elvis Presley Birthplace',"Grey Owl's Cabin, Ajawaan Lake")])
ok('a fire department\'s shops are not shops',_s('Rochester Fire Department Headquarters and Shops','civic') not in ('bank','shop') and _s('Sackville Harness Shop','civic')=='shop',_s('Rochester Fire Department Headquarters and Shops','civic'))
ok('a battle site or a farm named for a bridge is not a bridge',_s("Quinton's Bridge battle site",'landmark') is None and _s('Hopkins Covered Bridge Farm, near Lewes','landmark') is None and _s('Roseman Covered Bridge','landmark')=='cbridge' and _s('Old Stone Arch Bridge','landmark')=='bridge' and _s('Old North Bridge and Battle Monument','landmark')=='bridge',
   [_s("Quinton's Bridge battle site",'landmark'),_s('Hopkins Covered Bridge Farm, near Lewes','landmark'),_s('Roseman Covered Bridge','landmark'),_s('Old North Bridge and Battle Monument','landmark')])
# ---- every kind has an icon (the pins are icons since December 22, 2026: GLYPH in app.js)
_gi=app.index('const GLYPH={'); _g=app[_gi:app.index('\n};',_gi)]
_keys=re.findall(r"^\s*([a-z]+):\s*\{[fs]:'",_g,re.M)
ok('every kind has an icon, and there is no icon for a kind that is not there',sorted(_keys)==sorted(K.KINDS),sorted(set(K.KINDS)^set(_keys)))
ok('an icon is a path on the 24 by 24 grid: nothing in it but a path\'s own letters and numbers',all(re.fullmatch(r"[MmLlHhVvCcSsQqAaZz0-9 .,\-]+",d) for d in re.findall(r"[fs]:'([^']+)'",_g)) and len(re.findall(r"[fs]:'([^']+)'",_g))==len(_keys))
ok('a kind split out of another knows its family, and any other kind is its own',K.family('house')=='landmark' and K.family('bridge')=='landmark' and K.family('library')=='civic' and K.family('civic')=='civic' and K.family('worship')=='worship')

# ---- the old-map step of the site build: the split must not hand it 1,650 houses in one build ----
# tools/topo_all.py --missing cuts an old-map crop for every place that has none, except the kind 'landmark'. Houses,
# mansions and bridges were that kind until December 21, 2026: sorted out of it, they would all have been fetched in the
# next build, on a pull request's check too.
T2=tempfile.mkdtemp(prefix='atlas-kind-topo-')
try:
    os.makedirs(T2+'/tools'); os.makedirs(T2+'/build/topo'); os.makedirs(T2+'/src')
    for f in ('topo_all.py','topocrop.py','kindrule.py'): shutil.copy(os.path.join(HERE,f),T2+'/tools/'+f)
    json.dump([dict(id='h',name='Smith House',cat='house',st='standing',lat=42.1,lon=-73.1),dict(id='m',name='Jones Mansion',cat='mansion',st='standing',lat=42.2,lon=-73.2),
               dict(id='b',name='Mill Bridge',cat='bridge',st='standing',lat=42.3,lon=-73.3),dict(id='l',name='A Tower',cat='landmark',st='standing',lat=42.4,lon=-73.4),
               dict(id='c',name='A Church',cat='worship',st='standing',lat=42.5,lon=-73.5)],open(T2+'/build/sites.json','w'))
    json.dump({'c':{'y':1900}},open(T2+'/build/topo/meta.json','w')); json.dump({},open(T2+'/build/topo/none.json','w'))
    try:
        o=subprocess.run([sys.executable,'tools/topo_all.py','--missing'],cwd=T2,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=25); out=o.stdout+o.stderr; rc=o.returncode
    except subprocess.TimeoutExpired as e: out='it went to fetch maps: '+str(e.stdout or '')[:200]; rc=-1
    ok('the old-map step leaves houses, mansions and bridges alone, as it did when they were landmarks',rc==0 and out.startswith('0 places need'),out[:300])
finally:
    shutil.rmtree(T2,ignore_errors=True)

# ---- tools/kinds.py on a made-up map ----
T=tempfile.mkdtemp(prefix='atlas-kind-test-')
try:
    os.makedirs(T+'/tools'); os.makedirs(T+'/build'); os.makedirs(T+'/src')
    for f in ('kinds.py','kindrule.py','facts.py','factrule.py','lookrule.py','steady.py','states.py'): shutil.copy(os.path.join(HERE,f),T+'/tools/'+f)
    sites=[dict(id='a-lib',name='Napoleon Carnegie Library',town='Napoleon',cat='civic',st='standing',story='A library.'),
           dict(id='b-court',name='Dubuque County Courthouse',town='Dubuque',cat='civic',st='standing',story='A courthouse.'),
           dict(id='c-both',name='Town Hall and Library',town='X',cat='civic',st='standing',story='Built in 1890 as the town hall, with the library upstairs.'),
           dict(id='d-plain',name='Alabama Power Building',town='Birmingham',cat='civic',st='standing',story='An office tower of 1925.'),
           dict(id='e-house',name='Smith House',town='X',cat='landmark',st='standing',story='A house.'),
           dict(id='f-church',name='First Church',town='X',cat='worship',st='standing',story='A church.'),
           dict(id='lm-thin-mansion',name='Schuyler Mansion',town='Albany',cat='landmark',st='standing',story=''),
           dict(id='g-cl',name='Livermore History Center',town='Livermore',cat='civic',st='standing',new='carnegie_cab_qmzt',story='The old library.'),
           dict(id='h-po',name='US Post Office (Hudson)',town='Hudson',cat='gov',st='standing',story='A post office of 1911.'),
           dict(id='i-court',name='Greene County Courthouse',town='Catskill',cat='gov',st='standing',story='A courthouse.'),
           dict(id='j-store',name='Pearce General Store',town='Pearce',cat='bank',st='standing',story='A store.'),
           dict(id='k-oldpo',name='Old Post Office',town='X',cat='gov',st='standing',story='Built as the post office in 1936.'),
           dict(id='l-hand',name='Federal Building (old post office)',town='X',cat='gov',st='standing',story='Built as a post office and courthouse.')]
    json.dump(sites,open(T+'/build/sites.json','w'))
    # what the first sort of December 21 left on file, before post offices were a kind: both called gov, one by the rule and one by a person
    open(T+'/tools/facts_zzzz.py','w').write("FACTS={\n 'k-oldpo':{'kind':('gov', 'its name says what it was built as')},\n 'l-hand':{'kind':('gov', 'the write-up: built as a post office and courthouse')},\n}\n")
    run=lambda *a: subprocess.run([sys.executable,T+'/tools/kinds.py']+list(a),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=dict(os.environ,ATLAS_HELPER='kindtest'))
    def rows():
        out={}
        for f in sorted(os.listdir(T+'/tools')):
            if f.startswith('facts_'):
                s=open(T+'/tools/'+f).read(); out.update(ast.literal_eval(s[s.index('FACTS=')+6:]))
        return out
    base=rows()
    o=run('sort','--dry'); ok('sort --dry says what it would do and writes nothing',o.returncode==0 and '6 place(s)' in o.stdout and rows()==base,o.stdout+o.stderr)
    o=run('sort'); r=rows()
    ok('sort records the places whose name or list says one kind',o.returncode==0 and {k:v['kind'][0] for k,v in r.items()}=={'a-lib':'library','b-court':'gov','e-house':'house','g-cl':'library','h-po':'post','j-store':'shop','k-oldpo':'gov','l-hand':'gov'},(o.stdout+o.stderr,r))
    ok('a post office among the government buildings and a store among the banks are sorted; a courthouse there is left as it is',r.get('h-po',{}).get('kind',('',))[0]=='post' and r.get('j-store',{}).get('kind',('',))[0]=='shop' and 'i-court' not in r,r)
    ok('each answer says how it is known',r.get('a-lib',{}).get('kind',('',''))[1]=='its name says what it was built as' and not R.problem('kind',r['a-lib']['kind']) and 'Carnegie' in r.get('g-cl',{}).get('kind',('',''))[1])
    o=run('sort'); ok('a second sort finds nothing new',o.returncode==0 and '0 place(s)' in o.stdout,o.stdout)
    o=run('next','9'); ok('next lists the places still in a catch-all, with the reason and the start of the write-up',o.returncode==0 and 'c-both' in o.stdout and 'd-plain' in o.stdout and 'more than one' in o.stdout and 'with the library upstairs' in o.stdout and 'a-lib' not in o.stdout and 'f-church' not in o.stdout,o.stdout+o.stderr)
    ok('next does not hand out a courthouse: the government buildings and the banks are kinds, not catch-alls',o.returncode==0 and 'i-court' not in o.stdout and 'Greene County' not in o.stdout,o.stdout)
    ok('and says how to record an answer',"facts.py set" in o.stdout and 'kind' in o.stdout)
    # a kind split a second time: a place the name rule had called gov is asked again, and one a person settled is left alone
    o=run('again','--dry'); ok('again --dry says which places the name rule would now move, and writes nothing',o.returncode==0 and '1 place(s)' in o.stdout and rows().get('k-oldpo',{}).get('kind',('',))[0]=='gov',o.stdout+o.stderr)
    o=run('again'); r2=rows()
    ok('again moves a place the name rule itself had sorted, when the rule now says another kind',o.returncode==0 and r2.get('k-oldpo',{}).get('kind',('',''))==('post','its name says what it was built as'),(o.stdout+o.stderr,r2.get('k-oldpo')))
    ok('and leaves alone a place a person settled, whatever its name says',r2.get('l-hand',{}).get('kind',('',''))==('gov','the write-up: built as a post office and courthouse'),r2.get('l-hand'))
    ok('the answer is changed in the file it was in, not written a second time in another',sum(1 for f in os.listdir(T+'/tools') if f.startswith('facts_') and 'k-oldpo' in open(T+'/tools/'+f).read())==1)
    subprocess.run([sys.executable,T+'/tools/facts.py','set','c-both','kind','gov','the write-up: built in 1890 as the town hall'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=dict(os.environ,ATLAS_HELPER='kindtest'))
    subprocess.run([sys.executable,T+'/tools/facts.py','set','d-plain','kind','civic','the write-up: an office tower, which is what Civic keeps'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=dict(os.environ,ATLAS_HELPER='kindtest'))
    o=run('next','9'); ok('a place somebody settled, into a new kind or as staying where it is, is not handed out again',o.returncode==0 and 'c-both' not in o.stdout and 'd-plain' not in o.stdout and o.stdout.startswith('0 place(s)'),o.stdout+o.stderr)
    o=run(); ok('with no command it counts: sorted, left to look at',o.returncode==0 and 'library' in o.stdout,o.stdout+o.stderr)
finally:
    shutil.rmtree(T,ignore_errors=True)
ok('a cement mill made cement: its name does not speak for a mill (the Round Top Cement Mill at Hancock, December 27, 2026)','mill' not in K.says('Round Top Cement Mill') and 'mill' in K.says('Round Top Grist Mill'),(K.says('Round Top Cement Mill'),K.says('Round Top Grist Mill')))
print('kind test: %d checks %s'%(n,'passed' if not bad else '(%d FAILED)'%bad)); sys.exit(1 if bad else 0)
