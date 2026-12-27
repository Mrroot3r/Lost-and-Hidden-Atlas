#!/usr/bin/env python3
# Mississippi County, Arkansas (Osceola, Blytheville, Wilson, Keiser, Manila, Leachville and the roads between), batch ar_xbnj,
# December 27, 2026, with four old jails and a courthouse elsewhere in Arkansas that were waiting as leads, and the Lake City lift
# span in the next county. Sources: National Register records and forms from the Park Service and the state, the Encyclopedia of
# Arkansas, SAH Archipedia, the towns' and museums' own pages, the Arkansas Democrat-Gazette, Wikipedia. Every pin was looked at
# on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
HALE=FORM('f4ad965e-6a24-4b93-90cc-746804d58112','National Register form, Hale Avenue district (PDF)')

BATCH={'key':'ar_xbnj','label':'Arkansas: Mississippi County','added':'2026-12-27 10:29'}

PLACES=[
# ---- Osceola ----
N('hale-avenue-district-osceola-ar','Osceola: Hale Avenue downtown','Osceola','ar','town','standing',35.70288,-89.96800,'area','public','walk','','1900s–1930s',
'This downtown was built because the railroad missed the old one. Osceola grew up as a steamboat landing on the Mississippi, and at the '
'turn of the century its merchants moved west to be by the Frisco tracks, a move people called the new town. The brick stores along '
'five blocks of Hale Avenue, with the domed courthouse in the middle, are the result.',
look='One- and two-story brick stores with corbelled cornices, facing the courthouse. The Borum store of 1902 at 201 West Hale was one of the first '
'brick buildings in the new town. The two-story brick building of 1911 on the 100 block of Ash Street was put up by the attorney R. C. Rose and became '
'the Bell Telephone office; when it was surveyed in the 1980s it still had the brass slot by the door for paying the phone bill. '
'Some lots are empty now and some stores are closed.',
hook='A river town that picked itself up and moved to the railroad.',
accn='Ordinary town streets, always open, with street parking. The buildings are privately owned unless a sign says otherwise. The county museum at 209 West '
'Hale has had a walking-tour brochure.',
links=[REC('87001349'),HALE,FORM('b86f4fbb-a265-4dd4-8169-d38b671b336b','National Register form, Old Bell Telephone Building (PDF)'),
L('Wikipedia: Hale Avenue Historic District','https://en.wikipedia.org/wiki/Hale_Avenue_Historic_District')],
brick='yes',bcol='red',stars='3'),

N('patterson-stores-osceola-ar','Patterson stores (Mississippi County museum)','Osceola','ar','shop','standing',35.70271,-89.96935,'exact','open','drive','','1902–1904',
'Twin brick stores built by the Patterson family, one in 1902 and its near copy in 1904. Fred G. Patterson sold dry goods here for sixty years, and '
'the National Register form credits the family with a business that resisted change. Patterson’s daughter gave the store and the buildings beside it to the '
'county historical society in 1993, and volunteers run it as a museum.',
look='Two one-story storefronts with cast iron columns, wide plate glass and original wood fronts. A stone panel in the parapet of one reads "Patterson Building 1902" and in '
'the other "Fred Patterson 1904". The sidewalk in front still steps down to the street. Inside, the newspaper found a black pot-bellied stove that once '
'warmed Frisco freight crews. A shoe set outside means the museum is open.',
hook='Look for the shoe on the sidewalk: it means the old store is open.',
accn='At 209 West Hale Avenue, across from the courthouse, with street parking. Free, with donations welcome, when the newspaper visited in 2019.',
hours='Wednesday and Thursday 10 a.m. to 2 p.m., other times by appointment (museum page)',
links=[HALE,L('Mississippi County Historical Museum','https://www.mississippicountymuseum.org/'),
L('Arkansas Democrat-Gazette, 2019','https://www.pressreader.com/usa/arkansas-democrat-gazette/20190117/282595969091169')],
stone='Fred Patterson 1904',stonew='Quoted in the National Register form for the Hale Avenue district, from the stone panel under the parapet',
builder='Fred Patterson',archw='The National Register form says Fred Patterson built the 1904 store',brick='yes',bcol='red',stars='3'),

N('florida-brothers-building-osceola-ar','Florida Brothers Building','Osceola','ar','shop','standing',35.70259,-89.97120,'exact','view','drive','','1936',
'A small Art Deco office in cut stone among the brick stores of Hale Avenue. Thomas P. Florida built it in 1936 for the family’s real estate and loan business. '
'The Encyclopedia of Arkansas says the stone is Indiana limestone and that a law firm uses the building now.',
look='One story of smooth pale limestone, with a band of stone and cut lintels, and a doorway set in upright ribs of stone. The firm’s name, "FLORIDA BROS. & CO.", '
'is cut into the front.',
hook='FLORIDA, it says over the door, in Arkansas. It was the family’s name.',
accn='At 319 West Hale Avenue. A working law office, seen from the sidewalk; street parking.',
links=[REC('87001355'),FORM('85c0eaeb-4cf6-40e9-94bd-90645def3c4b'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/florida-brothers-building-8046/')],
stone='FLORIDA BROS. & CO.',stonew='Quoted in the National Register form',
builder='Thomas P. Florida',archw='The National Register form and the Encyclopedia of Arkansas name Thomas P. Florida as builder',brick='no',bcol='none',stars='2'),

N('osceola-post-office-city-hall-ar','Old Osceola post office (City Hall)','Osceola','ar','post','standing',35.70309,-89.97073,'exact','view','drive','','1936',
'Built as the post office by the Works Progress Administration for $55,000 and dedicated on May 29, 1936. In 1939 Orville Carroll painted a mural for it, '
'"Early Settlers of Osceola", paid for by the Treasury’s art program. The mail moved out in 1967 and the building became the city hall.',
look='One story of red brick with three arched openings under keystones. The mural is in the lobby.',
accn='At 316 West Hale Avenue, listed as City Hall when it was surveyed and on later pages. The outside can be seen at any time. Office hours, and whether '
'visitors may go in to see the mural, were not checked.',
links=[REC('87001350'),FORM('67a4e867-548b-4f49-9b8e-1cafefcfe456'),L('Wikipedia: City Hall (Osceola, Arkansas)','https://en.wikipedia.org/wiki/City_Hall_(Osceola,_Arkansas)')],
brick='yes',bcol='red',stars='2'),

N('bank-of-osceola-ar','Bank of Osceola','Osceola','ar','bank','standing',35.70313,-89.96669,'exact','view','drive','','1909',
'A big bank block from the town’s building boom, opened in 1909 with a bank and a grocery store below and offices above. Four stone panels across the front each '
'carried the same carved head in profile, said to be Osceola, the Seminole leader. They have been taken off and moved to a building at Osceola High School.',
look='Two stories of brick, 56 feet wide and 100 deep, with two great half-round arched windows and a scalloped band of stone. The Encyclopedia of Arkansas '
'describes mosaic floors, marble and mahogany inside, says most of the building is in poor shape, and says ground-floor offices are in use, the drainage '
'district’s among them.',
hook='Four stone faces of Chief Osceola once looked down from this bank.',
accn='At 207 East Hale Avenue, seen from the sidewalk, with street parking. The upper floors are not open.',
links=[REC('87001352'),FORM('04c04348-4936-40dc-8107-b6913710aa55'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/bank-of-osceola-8045/')],
brick='?',stars='3'),

N('planters-bank-osceola-ar','Planters Bank (Citizens Bank)','Osceola','ar','bank','standing',35.70271,-89.96690,'exact','view','drive','','1920',
'A small bank dressed as a temple, and hard on its owners. Uzell Branson, an architect from Missouri, designed it for Citizens Bank, which closed in 1928. '
'First State Bank moved in and closed in 1930. The city used it as a city hall from 1943, Planters Bank had it from 1944 to 1986, and a funeral home and a church followed.',
look='A two-story brick building behind fluted Doric columns, a triangular pediment and pilasters, with wreaths and garlands along a wooden cornice and '
'six big arched windows down the Pecan Avenue side. The Encyclopedia of Arkansas says it has stood empty for much of this century, with the arched '
'windows and side door boarded over.',
accn='At 200 East Hale Avenue, across from the Bank of Osceola. Closed; look from the sidewalk.',
links=[REC('87001354'),FORM('49b986cb-869b-48a2-8c19-e473c7429024'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/Planters-Bank-Building-8275'),
L('SAH Archipedia','https://archipediavm.upress.virginia.edu/buildings/AR-01-MS7')],
arch='Uzell Branson',archw='The National Register form, the Encyclopedia of Arkansas and SAH Archipedia name Uzell (Singleton) Branson',brick='?',stars='2'),

N('osceola-times-building-ar','Osceola Times Building','Osceola','ar','shop','standing',35.70335,-89.96874,'exact','view','drive','','1901',
'One of the first buildings of the new town by the railroad, put up in 1901 for the weekly paper that had argued for the move. Leon Roussan, its editor, had been the '
'town’s first mayor and lived upstairs. After Roussan died, Adah Roussan took over as owner and editor and pressed in print for drainage and flood control, which '
'turned the swamps round about into farmland.',
look='A narrow two-story brick front with three tall arched windows upstairs, three sunken brick panels above them and a toothed cornice. Two doors: the right one was the '
'newspaper’s, the left one led to the apartment.',
accn='At 112 North Poplar Street, a few steps from the courthouse. Privately owned; look from the sidewalk. Present use not checked.',
links=[REC('87001351'),FORM('099cdb13-a814-4c9e-81ce-f8e11c7105d8'),L('Wikipedia: Osceola Times Building','https://en.wikipedia.org/wiki/Osceola_Times_Building')],
brick='?',stars='2'),

N('violet-cemetery-osceola-ar','Violet Cemetery','Osceola','ar','burial','standing',35.70432,-89.96661,'exact','public','drive','','1831',
'The oldest landmark in Osceola, older than the town itself. The earliest stone is for Bladen Williamson, who died on October 9, 1831, when this was a landing on a wooded ridge above the '
'river. In the early 1900s a cemetery association planted violets on every grave, and the name stuck. When the town moved to the railroad, the graveyard '
'found itself near the middle of it.',
look='Two and a half flat, grassy acres of old carved stones: 634 marked graves and 66 without markers when they were counted for the National Register, 42 of them Civil War veterans.',
hook='Somebody once planted violets on every single grave.',
accn='Between Semmes and Johnson Avenues at Pecan Street, with the entrance on the south side. The city owns and looks after it. No hours were found, so go in daylight.',
links=[REC('04001108'),FORM('311cfdf9-e837-4065-80f8-99554b099964')],brick='no',stars='2'),

N('minaret-manor-osceola-ar','Minaret Manor','Osceola','ar','mansion','standing',35.70649,-89.98084,'exact','view','drive','','1948',
'A Tudor manor built in cotton country in 1948. Andrew J. Florida, a farmer, banker and real estate dealer, came home from years of travel abroad with ideas for a house, '
'and had this one built with about 10,000 square feet of room. The architects were Hanker and Heyer of Memphis with John F. Highberger.',
look='Red brick with pale limestone trim, half-timbered gables, a steep slate roof, 109 windows and a three-story tower, '
'behind low arched brick gates on five acres. Trees hide much of it.',
accn='At 844 West Semmes Avenue. A private house: look only from the street and do not go up the drive.',
links=[REC('100000554'),FORM('c73032c2-2b0f-49d9-aa80-6b37d8b36b24')],
arch='Hanker and Heyer; John F. Highberger',builder='Ben White Construction',archw='Named in the National Register form',brick='yes',bcol='red',stars='3',name2='Florida Mansion'),

# ---- Blytheville and the state line ----
N('us-61-arch-arkansas-missouri','Highway 61 arch at the state line','Blytheville','ar','landmark','standing',35.99955,-89.89828,'exact','public','drive','','1924',
'A concrete horseshoe standing over US 61 right at the Missouri line. '
'The National Register form dates it to 1924; the Register’s own record says 1922. The form calls it the only arch over a US highway in Arkansas. '
'A twin stood at the south end of the county until the road was widened in the late 1950s.',
look='A grooved arch about 15 feet high and 20 feet wide, with its square feet hard against the pavement, so the road can never be widened. Going south you pass under the words '
'"ENTERING ARKANSAS", and going north "ENTERING MISSOURI".',
hook='You can drive through it, one state on each side.',
accn='Over the road itself, about five miles north of Blytheville. The state owns it. Traffic goes under it, so pull well off before you stop, and do not stand in the lane for a picture. '
'No parking lot was found.',
links=[REC('01001177'),FORM('4a8525b5-c7ba-49a6-87a8-365b4c9c1dea')],
builder='H. H. Hall Construction Company',archw='The National Register form names the H. H. Hall Construction Company',brick='no',bcol='none',stars='4'),

N('greyhound-bus-station-blytheville-ar','Blytheville Greyhound bus station','Blytheville','ar','landmark','standing',35.92816,-89.90829,'exact','open','drive','','c. 1937',
'A bus station in blue and ivory glass, all curves, built to look as if it were already moving. Noland Van Powell designed it. SAH Archipedia dates it to about 1937, and the '
'National Register form says 1939 or after. It is the only Art Moderne Greyhound terminal left in Arkansas. It was built with '
'two sets of waiting rooms, lunch counters and restrooms, one for Black and one for white passengers, and lighted signs over the side doors once said which was which. '
'It was restored in 2010.',
look='Bands of glossy Vitrolux glass in two blues and ivory, alternating ten times up the front, with rounded corners and curved canopies, and a tall upright Greyhound sign with '
'the running dog on top. Main Street Blytheville has used it as an office, small museum and visitor center since 2010.',
hook='A blue glass bus station that looks as if it is leaving without you.',
accn='At 109 North 5th Street, just off Main Street, with street parking. The front can be seen from the sidewalk at any time.',
hours='?',links=[REC('87000447'),FORM('6c822382-a82f-43a1-b82b-fc22cc290418'),L('SAH Archipedia','https://sah-archipedia.org/node/49468'),
L('Wikipedia: Blytheville Greyhound Bus Station','https://en.wikipedia.org/wiki/Blytheville_Greyhound_Bus_Station')],
arch='Noland Van Powell',builder='Ben White Sr.',archw='The National Register form and SAH Archipedia name Powell; the form names the builder',brick='no',bcol='none',stars='4'),

N('kress-building-blytheville-ar','Kress Building (Delta Gateway Museum)','Blytheville','ar','shop','standing',35.92782,-89.90473,'exact','open','drive','','1938',
'A five-and-dime that dressed like a jewel box. S. H. Kress and Company built it in 1938 for about $100,000, and it was the first store in town with air conditioning throughout. '
'It closed by 1974. The city owns it now, and the Delta Gateway Museum opened in it in 2011, with displays on early peoples, logging, draining the swamps, cotton, '
'earthquakes and the river.',
look='An Art Deco front of cream brick set with glazed terra cotta in green, peach and ivory, with the name Kress in gold.',
hook='A dime store trimmed in green, peach and gold.',
accn='At 210 West Main Street, with street parking.',
hours='Tuesday to Friday 1 to 5 p.m., Saturday 10 a.m. to 4 p.m., other times by appointment (Mississippi River travel page; call ahead)',
links=[REC('97000555'),FORM('7142e6e4-ea72-4dbe-a487-cbc4cfe569fc'),L('City of Blytheville: Delta Gateway Museum','https://www.cityofblytheville.gov/departments/delta-gateway-museum'),
L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/delta-gateway-museum-7308/'),
L('Experience Mississippi River: hours','https://experiencemississippiriver.com/business/delta-gateway-museum/')],
arch='W. F. Holmes; Kress Architectural Department',builder='E. V. Bird Construction Company',archw='Named in the National Register form',brick='no',bcol='buff',stars='3'),

N('blytheville-main-street-ar','Blytheville: Main Street downtown','Blytheville','ar','town','standing',35.92758,-89.90530,'area','public','walk','','1890–1956',
'The trading center of the county’s cotton country, with buildings from 1890 on. The National Register district covers the lot, and most of its two oldest blocks '
'went up before 1920. The Ritz Theatre at 306 West Main opened about 1915 as the Gem, was renamed in 1925, and had a separate balcony and door for '
'Black patrons; Roy Rogers and Dale Evans played there.',
look='Brick store rows, then odd ones among them: the First National Bank at 201 West Main with two temple fronts, the Ingram building of 1926 at 101 East Main with green barrel '
'tiles, mosaics and little balconies, black and colored structural glass at 217 to 221 West Main, and the Ritz marquee. A later street plan made Main Street wind like a snake under three modern arches.',
accn='Town streets, always open, with street parking and public lots a block off Main. Some stores are empty.',
links=[REC('06000421'),FORM('3a5c06df-953c-4119-a382-74c84178ced3')],brick='yes',bcol='red',stars='2'),

# ---- Wilson ----
N('wilson-tudor-company-town-ar','Wilson: the Tudor cotton town','Wilson','ar','town','standing',35.56865,-90.04303,'area','public','walk','','1886–1960',
'A company town in the cotton fields that looks like an English village. Robert E. Lee Wilson began with a sawmill in 1886 and ended with tens of thousands of acres. '
'The story told is that the founder’s son Roy came home from a honeymoon in England in 1923 wanting a Tudor house, and the town then dressed to match: '
'new buildings went up in brick and half-timber and old ones got new fronts, some as late as 1968. The family sold out in 2010 and the town has been fixed up since.',
look='Steep gables, half-timbering and dark brick round a shady square: the old company store and office of 1925, now a hotel, the café of about 1935 with its marble soda fountain, '
'the theatre, bank and post office. Behind them stand the bare concrete works of the plantation: a five-story grist mill of 1922 and a cotton gin of 1930. A flagpole memorial in the park reads '
'"R. E. Lee Wilson, Pioneer, Builder, Leader."',
hook='An English village with a cotton gin, in the middle of the Delta.',
accn='Streets, square and park are open at any time, with parking round the square. The café, shops and hotel are businesses with their own hours. Hampson Archeological Museum State '
'Park at 33 Park Avenue, free, shows the pottery of the Nodena people who lived near here from about 1400 to 1650; the state gives its hours as Wednesday to Saturday 8 a.m. to 5 p.m. and '
'Sunday 1 to 5 p.m. The mills are working or private property.',
links=[REC('16000651'),FORM('d5ca7423-83d4-4607-a9a1-a54096627d86'),L('Encyclopedia of Arkansas: Wilson','https://encyclopediaofarkansas.net/entries/Wilson-Mississippi-County-4294'),
L('Arkansas Tourism: Wilson','https://www.arkansas.com/articles/trip-wilson'),L('Hampson Archeological Museum State Park','https://www.arkansas.com/state-parks/explore/parks/hampson-archeological-museum-state-park')],
arch='Charles O. Pfeil; George Awsumb; George Mahan Jr.',archw='The National Register form says Charles Pfeil (it spells the name Pfiel) and George Awsumb of Memphis planned the town center in 1922 and names Mahan among the architects',
brick='?',stars='4'),

N('roy-wilson-house-delta-school-ar','Roy Wilson House (The Delta School)','Wilson','ar','mansion','standing',35.57616,-90.03914,'exact','view','drive','','1925',
'The house that turned a whole town Tudor. Roy Wilson, son of the founder, had George Mahan Jr. of Memphis design it, finished in 1925, after a honeymoon in England. The mantels, '
'wall paneling and doors were bought in England and shipped up the Mississippi River. Since a rehabilitation in 2015 it has been the center of a private school.',
look='A long brick Tudor Revival house with a steep slate roof, tall chimneys with copper caps, and new one-story classrooms and greenhouses round it.',
hook='Its paneling came from England by riverboat.',
accn='At 5101 US 61, about half a mile northeast of the square. This is a working school with children on the grounds: look from the highway only.',
links=[REC('16000652'),FORM('33cb381f-aef9-4a9c-ba79-78973c319625','National Register form, Wilson residential district (PDF)')],
arch='George Mahan Jr.',archw='Named in the National Register form',brick='?',stars='3'),

N('wilson-community-house-ar','Wilson Community House','Wilson','ar','civic','standing',35.57026,-90.04124,'exact','view','drive','','1906',
'A plain wooden hall from before Wilson went Tudor. The company built it in 1906 as a school and church. When a new school opened in the 1920s the Ladies '
'Cooperative Club moved in, paid off the $1,000 debt in a year, and kept it as the town’s gathering place.',
look='A one-story weatherboarded hall with a small porch on paired square columns, and wooden shutters with quarter moons cut in them. The National Register form says the furniture inside includes a '
'massive walnut desk that once belonged to President Woodrow Wilson, and a Steinway piano bought in 1923.',
hook='Woodrow Wilson’s own desk ended up in Wilson, Arkansas.',
accn='At 10 Lake Drive, at the corner of Adams Street. It opens for events; no regular hours were found. Look from the street.',
links=[REC('15000285'),FORM('cd38dd28-587c-434b-a1e4-be67eb3be2b5')],brick='no',bcol='none',stars='2'),

# ---- the rest of the county ----
N('locomotive-34-victoria-ar','Locomotive 34 and its train','Victoria','ar','rail','standing',35.75623,-90.05630,'exact','view','drive','','1916',
'A steam engine still coupled to its cars on a scrap of track among the cotton fields. Baldwin built it in 1916 as No. 34 of the Jonesboro, Lake City and Eastern, the '
'swamp railroad that Robert E. Lee Wilson had bought. The Frisco took the line over in 1925 and made the engine No. 73, and in 1945 sold it to a Wilson family short line, the Delta Valley and Southern. '
'The engine and three pieces of rolling stock went on the National Register in 2022.',
look='A 2-6-0 engine, the kind called a Mogul, with its tender and cars, in line on what is left of the track. It is said to carry no number on the cab, but an old Frisco number board, shaped '
'like a stretched coonskin, and "73" on its nose.',
hook='A whole little train, parked for good in a farm yard.',
accn='On the south side of Highway 158 in Victoria, southwest of Park Avenue, on the grounds of a working plantation headquarters. Private farm land: look from the road and do not climb on it. '
'No page says whether visitors may walk up, so ask first.',
links=[L('National Register listing 100008168 (History Pointer)','https://historypointer.com/nris/resource/100008168'),
L('Wikipedia: Jonesboro, Lake City and Eastern Railroad','https://en.wikipedia.org/wiki/Jonesboro,_Lake_City_and_Eastern_Railroad'),
L('Preserved Frisco locomotives','https://locomotive.fandom.com/wiki/Preserved_Frisco_locomotives'),L('Only In Arkansas: trains','https://onlyinark.com/culture/trains-arkansas-locomotives-railcars/')],
builder='Baldwin Locomotive Works',archw='Named by the Wikipedia articles on both railroads',brick='no',bcol='none',stars='3',name2='Delta Valley and Southern No. 73'),

N('burdette-school-gymnasium-ar','Burdette School: site and Quonset gymnasium','Burdette','ar','school','traces',35.81297,-89.93719,'exact','view','drive','','1922–2015',
'What is left of a plantation town’s school. The stucco school of 1922 and the red brick one of 1939, built by the Works Progress Administration, closed in 2002 and burned in the '
'early hours of September 20, 2015, in a fire the paper called suspicious. The Encyclopedia of Arkansas says the 1940s gymnasium came through. '
'Preserve Arkansas says the complex was lost and then demolished.',
look='The gymnasium is three Quonset huts joined side by side behind a false front, and its triple-humped metal roof shows on the satellite picture among the trees behind the empty school ground. '
'When it was surveyed it had a curved wooden ceiling and built-in bleachers.',
hook='Three army huts joined together to make one basketball court.',
accn='At 153 East Park Lane, on the south side of Burdette. Who owns it now was not checked, and an old closed building is not safe: look from the road.',
conf='mixed',links=[REC('01001174'),FORM('55236a5e-6366-4ea3-9b38-c378403dd7e3'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/burdette-school-complex-historic-district-7463'),
L('Preserve Arkansas','https://preservearkansas.org/burdette-school-complex-historic-district/'),L('Arkansas Democrat-Gazette, 2015','https://www.arkansasonline.com/news/2015/sep/23/burdette-school-fire-deemed-suspicious-/')],
brick='no',bcol='none',stars='2'),

N('keiser-school-ar','Keiser School','Keiser','ar','school','standing',35.67426,-90.09515,'exact','view','drive','','1929',
'A castle-fronted school for a small cotton town, built in 1929 on land given by the Lee Wilson company. Uzzell Branson, who also drew the Planters Bank in Osceola, '
'was the architect. The Encyclopedia of Arkansas has it in use as an elementary school, but not in what year.',
look='Two stories of red brick patterned with blue-gray bricks in diamonds, a pointed concrete arch at the door with "Keiser School" in Gothic letters, and a stepped, battlemented '
'top with a shield for Consolidated School District No. 31. A short way north, off Water Street, stands the town’s water tower of 1936, a Public Works Administration job with a cone-shaped cap on four steel legs.',
accn='At Main and School Streets. School property: look from the street, and keep off the grounds when children are there. Whether it still holds classes was not settled.',
links=[REC('92001342'),FORM('44021b35-99ca-4dc6-84dc-64e4fa5fcada'),L('Encyclopedia of Arkansas: Keiser','https://encyclopediaofarkansas.net/?p=5820'),
FORM('aae0c021-aceb-41e5-b018-d9ed5d73e69b','National Register form, Keiser Water Tower (PDF)')],
arch='Uzell Branson',builder='S. W. Bliven and Son',archw='The National Register form names Uzzell Branson as architect and S. W. Bliven and Son of Dyersburg, Tennessee, as builder',brick='yes',bcol='red',stars='2'),

N('manila-depot-ar','Manila depot (depot museum)','Manila','ar','rail','standing',35.87882,-90.16696,'exact','open','drive','','c. 1910',
'The station of the Jonesboro, Lake City and Eastern Railroad. The town was named for Admiral Dewey’s victory at Manila Bay, and its streets for Dewey and his ships. The National '
'Register form says for a while forty tons of fish a day was shipped from here, with ducks and turtles. The first depot burned after a lightning strike, and this one followed about '
'1910. The last train ran on December 30, 1977, and the depot was restored in 1997.',
look='A long, low, white building of boards and battens with wide eaves and a three-sided bay where the telegraph operator sat. Inside, rooms are set up as they were between 1910 and 1925, with '
'a telegraph, ticket cabinet and stove, beside displays on wars from 1917 on.',
hook='Forty tons of fish a day once left town from this platform.',
accn='At Baltimore Avenue and Dewey Street, city-owned, with parking on the streets round it. A second town museum is on Baltimore Avenue.',
hours='Saturday noon to 2 p.m., or by appointment (Encyclopedia of Arkansas)',
links=[REC('97000206'),FORM('06ad1f17-413c-4fe9-b835-fdf7188458ca'),L('Encyclopedia of Arkansas: Manila museums','https://encyclopediaofarkansas.net/entries/manila-depot-museum-and-main-street-historical-museum-12889/')],
brick='no',bcol='none',stars='3'),

N('herman-davis-memorial-manila-ar','Herman Davis Memorial','Manila','ar','curio','standing',35.87310,-90.16605,'exact','public','drive','','1925',
'A monument to a quiet duck hunter who became one of the most decorated soldiers of the First World War. Herman Davis learned to shoot on Big Lake, reportedly bringing down as many as 400 ducks a day for market. '
'On October 10, 1918, near Verdun, with the company pinned down, Davis crawled forward alone to about 50 yards from a machine gun nest and shot its four gunners. General Pershing put Davis fourth on a list of the war’s 100 '
'greatest heroes. Davis kept the medals in a fishing tackle box and wore them in public only once. Davis died of tuberculosis in January 1923, and most of the money for this was raised in Mississippi County.',
look='A 25-foot shaft of Vermont granite with a life-sized granite figure of Davis before it, and the grave behind. A marble statue was ordered from Carrara, Italy; the National Register form says it never came. '
'On the back is cut "ERECTED BY THE PEOPLE OF MISSISSIPPI COUNTY", in memory of "THEIR HERO HERMAN DAVIS".',
hook='The hero who kept the medals in a tackle box.',
accn='In a small state park at Baltimore Avenue and Highway 18, on the south side of town. Open grass by the road, free. No posted hours were found.',
links=[REC('95000379'),FORM('57e24006-f439-4049-a4cc-e8cb454a02f2')],
builder='John C. McHaney Jr.',archw='The National Register form lists McHaney as architect or builder, with the contract to put up the shaft',brick='no',bcol='none',stars='3'),

N('leachville-depot-ar','Leachville depot','Leachville','ar','rail','standing',35.93710,-90.25950,'site','view','drive','','c. 1910',
'The station of the Blytheville, Leachville and Arkansas Southern, a small line that locals built to get their cotton out. The Cotton Belt took it over in 1929 and gave the '
'depot the name it goes by. It has been empty for decades. Volunteers tried to restore it in 2006 and again from 2012 with little money.',
look='A white, one-story wooden building with a hipped roof, wide eaves, and a three-sided bay for the telegraph operator on the west side. The pin marks the corner of 2nd and McNamee '
'Streets, not the building: a satellite picture alone did not settle which of the long roofs there is the depot.',
accn='By the corner of 2nd and McNamee Streets, a block west of Main Street. Privately owned and closed; look from the street. A tornado hit Leachville on December 10, 2021, and '
'no page read since says how the depot fared.',
conf='mixed',links=[REC('92000612'),FORM('7e7054ec-862a-4f21-98c3-49e89327c115'),L('Encyclopedia of Arkansas: Leachville','https://encyclopediaofarkansas.net/entries/leachville-mississippi-county-937/'),
L('Leachville "Cotton Belt" Depot','https://www.govserv.org/US/Leachville/293574914029546/Leachville-%22Cotton-Belt%22-Depot'),L('Arkansas depots still standing','https://trainweb.us/arkansastrains/ARdepotStanding.htm')],
brick='no',bcol='none',stars='2',name2='Cotton Belt depot'),

N('garden-point-cemetery-etowah-ar','Garden Point Cemetery','Etowah','ar','burial','standing',35.69990,-90.23910,'exact','public','drive','','1890s',
'A loggers’ graveyard on one of the few high spots in the flat county. People who came to cut the swamp forest for the Chapman and Dewey Lumber Company were buried here from about 1890, and '
'the oldest dated stone is from 1903. In the influenza of 1918 so many died that a funeral home sent three boxcars of coffins to the towns round here. People drew numbers, and when theirs was called they unloaded what their family needed.',
look='Seven and a half acres of stones under big walnuts, pecans and cypresses on a natural ridge, with a seven-foot marker, two oaks past a hundred years old at the entrance, and a bell for the Methodist church '
'that stood here.',
hook='In 1918 the coffins came by boxcar, and families drew numbers for them.',
accn='On the north side of Highway 140 just east of Highway 136, about five miles from the middle of Etowah. The town owns it, with drives through the grounds. Go in daylight.',
links=[REC('06000415'),FORM('48180e50-1b9b-40ef-b3c9-0d3b0b690b6b')],brick='no',stars='2'),

N('widner-magers-farm-dell-ar','Widner-Magers Farm','Dell','ar','farm','standing',35.87663,-90.04409,'exact','view','drive','','c. 1912–1939',
'A cotton farm’s working yard, kept almost whole. The big shed barn dates from about 1912, and most of the rest was built in the 1930s from rough cypress boards and sheets of tin, and painted '
'barn red, a trademark of the family’s farms. The shop still had its forge and brick chimney when it was surveyed in 2006.',
look='A U of low barns, sheds and a farm shop round a drive, with a barn 86 feet by 63 at the front. One has walls with no frame at all, only cypress boards nailed upright.',
accn='At 3398 North Highway 181, on the east side of the road about a mile and a half north of Dell. A private working farm and home: look from the highway.',
links=[REC('06001325'),FORM('9e853abd-ec88-46ce-8927-ed9cf9be54fc')],brick='?',stars='2'),

# ---- the next county, and leads elsewhere in Arkansas ----
N('lake-city-lift-span-st-francis-river-ar','Lake City lift span','Lake City','ar','bridge','standing',35.82107,-90.43191,'exact','view','drive','','1934',
'One small piece of a very long bridge, left standing in the river. The Vincennes Bridge Company built the St. Francis River bridge in 1934: 109 steel spans more than 3,400 feet long, with one that could be '
'lifted straight up for boats, by hand, by turning a hickory handle. Wikipedia’s page on the town says it was raised only once. The rest was taken down after the new '
'highway bridge was built, in 1998 by one account and 2002 by another, and the lift span was kept as a landmark.',
look='A short stretch of deck between four thin steel towers 37 feet high, with wheels and counterweights at the top, alone near the east bank just south of the Highway 18 bridge.',
hook='A drawbridge worked by a hickory stick, and raised just once.',
accn='In the river just south of the Highway 18 bridge at Lake City. Seen from the bridge or the bank; do not stop on the bridge. A gravel lane runs down to the bank by the west end of the bridge; whether it is public was not checked.',
conf='mixed',links=[REC('90000515'),FORM('7b89c8a3-4100-4a4f-8447-145296887aa8'),L('Wikipedia: St. Francis River Bridge','https://en.wikipedia.org/wiki/St._Francis_River_Bridge_(Lake_City,_Arkansas)'),
L('Wikipedia: Lake City','https://en.wikipedia.org/wiki/Lake_City,_Arkansas')],
builder='Vincennes Bridge Company',archw='Named in the National Register form as designer and builder',brick='no',bcol='none',stars='3'),

N('old-sharp-county-courthouse-hardy-ar','Old Sharp County Courthouse','Hardy','ar','gov','standing',36.31553,-91.48059,'site','view','drive','','1894',
'A courthouse hiding as a shop. Sharp County had two county seats, Hardy and Evening Shade, and Hardy’s stone courthouse was finished in 1894 with three stories. A fire in 1974 cost it its top. '
'The Encyclopedia of Arkansas says two floors were removed; the Democrat-Gazette counted two stories still standing in 2018. The county’s business had moved to Ash Flat in the 1960s.',
look='A native stone front in the row of old stores on Main Street. In 2018 it held a shop called Calaboose Trading, with the original jail at the back.',
hook='Hardy’s courthouse lost its top and became a store.',
accn='At 213 East Main Street, on the south side, with street parking. Privately owned: go in only if the shop is open. Its hours, and whether it still trades, were not checked.',
conf='mixed',links=[L('Arkansas Democrat-Gazette, 2018','https://www.pressreader.com/usa/arkansas-democrat-gazette/20180823/282737702687496'),
L('Democrat-Gazette postcard, 2021','https://www.nwaonline.com/news/2021/oct/20/arkansas-postcard-past/'),L('Encyclopedia of Arkansas: Hardy','https://encyclopediaofarkansas.net/?p=25629'),
FORM('12bcee28-37ed-48f9-a425-a4272feb5f76','National Register form, Hardy district (PDF)'),HM(65507,'Hardy marker')],brick='no',bcol='none',stars='2'),

N('old-sebastian-county-jail-greenwood-ar','Old Sebastian County Jail (Old Jail Museum)','Greenwood','ar','jail','standing',35.21186,-94.25433,'exact','open','drive','','1889–1891',
'A jail built like a cliff. Isaac Kunkel, who had settled at the foot of what is now Kunkel Mountain, laid it with a son and a son-in-law from blocks weighing several hundred pounds each. '
'Work began in 1889 and it was in use by April 1891, by the National Register form; the city’s page says 1892. In the Depression it was a cannery, and it was one of the few '
'buildings here that the tornado of April 19, 1968 left standing.',
look='Two stories of rough-faced stone with walls two feet thick and messages scratched into them by prisoners. The wooden porch and balcony are recent. Round it are a log cabin of 1848, a barn, a schoolhouse '
'and a granite wall with the names of coal miners.',
hook='The 1968 tornado took the courthouse and left the jail.',
accn='Just east of the courthouse, off Center Street (Highway 10), with parking beside it. Admission by donation.',
hours='May to October: Friday and Saturday 11 a.m. to 3 p.m. by the city’s page, Thursday to Saturday by the museum’s; or by appointment',
th=[35.21201,-94.25485],thn='lot beside the courthouse, 50 yards west',
links=[REC('94001413'),FORM('551090ac-683a-4572-bed3-0d5a59312651'),L('City of Greenwood: Old Jail Museum','https://www.greenwoodar.gov/Visitors/Greenwood-History/Old-Jail-Museum'),
L('Old Jail Museum','https://oldjailmuseum.blogspot.com/p/about-old-jail-museum-complex.html'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/old-jail-museum-complex-6380')],
builder='Isaac Kunkel',archw='The National Register form names Isaac Kunkel, with Henry Oliver Kunkel and George Williamson',brick='no',bcol='none',stars='3'),

N('old-huntington-jail-ar','Old Huntington Jail','Huntington','ar','jail','standing',35.08177,-94.26111,'exact','ask','drive','','1888',
'A coal camp’s lockup, built in 1888, the year Huntington’s paper complained that a miners’ street fight had "relieved the quiet monotony" of the town. The city kept it, put a new roof on in 2005, '
'and has shown it as a jail and miners’ museum.',
look='A one-story cut stone box, with walls a foot and a half thick and two small windows to the front. Inside, by the National Register form, are three rooms, cell walls of oak planks covered in graffiti, '
'heavy double doors of oak, and iron rings in the floor.',
hook='A coal town lockup with an oak-plank cell covered in graffiti.',
accn='Behind the city buildings at 223 East Broadway. The city owns it. No opening hours were found, so ask at City Hall; the outside can be seen from the side street.',
links=[REC('08000944'),FORM('b16d9c9f-d887-434f-884b-25675f89802b')],brick='no',bcol='none',stars='3',name2='Huntington Old Calaboose'),

N('old-scott-county-jail-waldron-ar','Old Scott County Jail','Waldron','ar','jail','standing',34.89935,-94.09294,'exact','open','drive','','1907–1908',
'A stone jail that became the town’s odd-job building. J. L. McCartney built it in 1907 and 1908. The prisoners left in 1935, and it was then a library, a scout hut, and since 1987 the home '
'of the county historical society. When the Works Progress Administration made it a library, the cell bars came out and the native stone was covered in concrete.',
look='A small, square, two-story block with a flat roof, painted concrete over stone, on a rise above the street. Ten stone posts stand round the lot, and one window still has its bars.',
hook='One barred window is left to say what it was.',
accn='At 125 West 2nd Street, a short walk from the old courthouse. Inside are the society’s records.',
hours='A few times during the week, or by appointment (Encyclopedia of Arkansas gives no days)',
links=[REC('02000486'),L('National Register form, state copy (PDF)','https://arkansasheritage.com/docs/default-source/national-registry/SC0040-pdf'),
L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/old-scott-county-jail-13789/')],
builder='J. L. McCartney',archw='Named in the National Register form',brick='no',bcol='none',stars='2'),

N('faulkner-county-jail-conway-ar','Old Faulkner County Jail (Faulkner County Museum)','Conway','ar','jail','standing',35.08923,-92.44360,'exact','open','drive','','1896',
'A jail with a pointed tower that later lent out books. The county built it in 1896 with A. N. Miller as architect, J. M. Courtney and T. B. Rice as builders at $2,300, and ironwork from the '
'Pauly Jail company of St. Louis. It was the county library from the late 1930s to 1995, and the museum opened in it in 1997.',
look='A two-story brick building with a hipped roof and a corner tower holding the original winding stair, on a rough stone base, all under stucco. The National Register form says it was stuccoed from the start; '
'SAH Archipedia says the Works Progress Administration covered the brick in 1938. Flat-roofed wings from the 1950s and 1960s are behind it.',
accn='On the courthouse square, just north of the courthouse at 801 Locust Avenue, with parking in front.',
hours='Monday to Thursday 9 a.m. to 4 p.m. (county page)',
links=[REC('78000585'),FORM('2acdeb6d-b576-4353-8ca0-bac07720adcb'),L('Faulkner County Museum','https://www.faulknercountyar.gov/museum/'),L('SAH Archipedia','https://sah-archipedia.org/node/49246')],
arch='A. N. Miller',builder='J. M. Courtney and T. B. Rice',archw='Named in the National Register form',brick='no',bcol='maybe',stars='3'),
]

PIN_NOTES={
'hale-avenue-district-osceola-ar':'Middle of Hale Avenue between the courthouse and Pecan Avenue.',
'patterson-stores-osceola-ar':'White roof across from the courthouse, at the address point for 209 West Hale.',
'florida-brothers-building-osceola-ar':'Pale flat roof at the address point for 319 West Hale.',
'osceola-post-office-city-hall-ar':'White roof at the address point for 316 West Hale.',
'bank-of-osceola-ar':'Dark roof, about 56 by 100 feet, at the address point for 207 East Hale.',
'planters-bank-osceola-ar':'White roof at the southeast corner of Hale and Pecan, at the address point.',
'osceola-times-building-ar':'Roof at the address point for 112 North Poplar.',
'violet-cemetery-osceola-ar':'Middle of the mapped cemetery; the Register’s point is a block north, in a yard.',
'minaret-manor-osceola-ar':'Long slate roof with a pale round-topped tower among trees.',
'us-61-arch-arkansas-missouri':'The arch and its shadow show over the road.',
'greyhound-bus-station-blytheville-ar':'Curved roof with canopies on both sides, on North 5th Street.',
'kress-building-blytheville-ar':'Large white roof at the address point for 210 West Main; the Register’s point is over half a mile east.',
'blytheville-main-street-ar':'Main Street near 3rd Street.',
'wilson-tudor-company-town-ar':'The square between the old company store and the café.',
'roy-wilson-house-delta-school-ar':'Dark steep roof of the house among newer school buildings.',
'wilson-community-house-ar':'Grey roof at the address point for 10 Lake Drive.',
'locomotive-34-victoria-ar':'Engine, tender and cars show in a line on the old track.',
'burdette-school-gymnasium-ar':'White roof of three humps side by side, where the form puts the school.',
'keiser-school-ar':'T-shaped roof at the end of School Street.',
'manila-depot-ar':'Long grey roof under trees, by Dewey and Baltimore.',
'herman-davis-memorial-manila-ar':'The monument where the paths meet.',
'leachville-depot-ar':'The street corner; which long roof is the depot was not settled.',
'garden-point-cemetery-etowah-ar':'Among the stones; the Register’s point is in a field to the north.',
'widner-magers-farm-dell-ar':'The big barn in the farm yard at the address; the Register’s point is in a field.',
'lake-city-lift-span-st-francis-river-ar':'Rust-colored span alone in the river, south of the highway bridge.',
'old-sharp-county-courthouse-hardy-ar':'At the address point for 213 East Main Street, in the south row.',
'old-sebastian-county-jail-greenwood-ar':'Small flat roof with a long shadow, east of the courthouse.',
'old-huntington-jail-ar':'Small square metal roof behind the city buildings.',
'old-scott-county-jail-waldron-ar':'Small square pale roof on a lawn, south side of West 2nd Street.',
'faulkner-county-jail-conway-ar':'Brown hipped roof with the white flat wings behind it.',
}
