#!/usr/bin/env python3
# Marion County, Florida (Ocala, Dunnellon, McIntosh, Belleview, Citra, Silver Springs, Ocklawaha, Orange Springs, Fort McCoy
# and the Ocala National Forest), batch fl_qjqt, December 27, 2026. Sources: the National Register forms, the Historical
# Marker Database, Florida State Parks, the Forest Service, the City of Ocala, the Ocala Gazette, Ocala Style, WUFT, 352today,
# the American Canal Society, two scout trail guides to Ocala and Dunnellon, Wikipedia and others linked on each place.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def H(n,t='Historical Marker Database'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def NP(u,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+u)

BATCH={'key':'fl_qjqt','label':'Florida: Marion County','added':'2026-12-27 16:35'}

PLACES=[
N('ma-barker-house-carney-island','Ma Barker House (moved to Carney Island)','Ocklawaha','fl','house','standing',29.02706,-81.95903,'exact','open','walk','','1930',
'The lake house where Kate "Ma" Barker and her son Fred were killed by the FBI on January 16, 1935. Carson Bradford had bought the '
'land on Lake Weir in 1892, and his son built the house in 1930. Members of the Barker-Karpis gang were hiding there when the agents came. '
'In 2016 the house was given to the county and in October of that year it was floated across the lake on a barge to this park.',
look='A two-story wooden Florida Cracker house with porches facing the lake, alone in a clearing. The county says bullet holes still riddle the walls and the furniture.',
accn='In Carney Island Recreation and Conservation Area, 13279 SE 115th Avenue, a county park. The house is shut except on booked tours: ask through the house\'s own website or the county parks office, (352) 671-8560. The tourist office says there is a waiting list.',
hours='By booked tour only, on dates the county sets',
links=[L('Ma Barker House: tours and history','https://mabarkerhouse.org/'),L('Ocala Gazette: 90 years on','https://www.ocalagazette.com/90-year-milestone/')],
brick='no',stars='4'),

N('santos-ship-canal-piers','Santos bridge piers of the 1935 ship canal ("The Island")','Santos','fl','canal','ruins',29.1016,-82.0888,'area','public','walk','canal','1936',
'Four huge concrete piers standing in the woods between the two halves of US 441, meant to carry the road over a ship canal that never came. '
'Digging on the Atlantic-Gulf Ship Canal began in 1935, the piers went up in 1936, and that year Congress stopped the money. The Black community of '
'Santos, founded in 1882 with stores, churches, a moss gin and a Negro League ball team, had been cleared out for it.',
look='Four massive steel-reinforced concrete bridge piers among the trees, with roadway on both sides and no water anywhere. Signs along the path tell the story of the canal.',
accn='Part of the Marjorie Harris Carr Cross Florida Greenway, a state recreation area. Park behind the sheriff\'s station at 3260 SE 80th Street and follow the signs. The path is a little under half a mile and ends at the piers, so you come back the same way. The Greenway is open from dawn to dusk.',
th=[29.10555,-82.09140],thn='Lot beside the sheriff\'s station at 3260 SE 80th Street',
links=[H(166900,'Historical Marker Database: The Canal Story'),H(166911,'Historical Marker Database: Port Santos'),L('Hike through the history of the canal at The Island','https://finance.yahoo.com/news/hike-history-ill-fated-cross-103000233.html'),L('Ocala Style: On the Trail','https://www.ocalastyle.com/?p=23351')],
brick='no',stars='4'),

N('ship-canal-diggings-shangri-la','Ship canal diggings of 1935 at Shangri-La','Ocala vicinity','fl','canal','traces',29.0425,-82.2390,'exact','public','walk','canal','1935–1936',
'A length of the sea-level ship canal that was going to cut Florida in two, dug in 1935 and 1936 and then dropped. A state marker says men and machines moved about 13 million '
'cubic yards of earth along this ridge, for pay of $7.80 a week. State Parks says the banks they threw up still stand.',
look='A long trough and high earth banks grown over with pine and oak. The trails from the trailhead wind through them.',
accn='Shangri-La Trailhead of the Cross Florida Greenway, 12788 SW 69th Court. State Parks gives 8 a.m. to sunset every day, with no fee for a day visit. The diggings lie just north of the trailhead.',
th=[29.0389,-82.2390],thn='Shangri-La Trailhead and Campground, 12788 SW 69th Court',
links=[L('Florida State Parks: Shangri-La Trailhead','https://floridastateparks.org/parks-and-trails/shangri-la-trailhead-campground'),H(167504,'Historical Marker Database: Shangri-La Diggings'),H(166699,'Historical Marker Database: Landbridge West')],
brick='no',stars='3'),

N('eureka-lock-and-dam','Eureka Lock and Dam (never used)','Fort McCoy','fl','canal','ruins',29.37682,-81.90034,'exact','view','walk','canal','1965–1970',
'A barge lock and dam that never held back water or passed a boat. They were built for the Cross Florida Barge Canal between 1965 and 1970 and were complete, but for a small piece of the dam, '
'when the president stopped the project in 1971. The dam was to flood the Ocklawaha valley for miles. The river still runs past in its own bed.',
look='A concrete lock chamber 84 feet wide and 600 feet long with its steel gates, in an empty clearing, and an earth dam running east from it to a gated spillway.',
accn='State land used as a county highway yard: the American Canal Society says there is no public access to the lock. The Eureka West Recreation Area, with a boat ramp and fishing pier, is just across the river, where a state sign says the lock is hidden by the trees. Look from there or from the river, and do not go onto the site.',
th=[29.3745,-81.9032],thn='Eureka West Recreation Area, boat ramp on the west bank',
links=[L('American Canal Society: Eureka Lock (PDF)','https://americancanalsociety.org/wp-content/uploads/2019/08/Eureka-Lock-FL.pdf'),H(167896,'Historical Marker Database: Eureka West Recreation Area')],
brick='no',stars='3'),

N('sharpes-ferry-swing-bridge','Sharpes Ferry swing bridge','Silver Springs vicinity','fl','bridge','standing',29.18364,-81.99266,'exact','public','walk','','1926',
'A steel bridge of 1926 that used to turn on its middle pier to let boats up the Ocklawaha. The Austin Brothers Bridge Company built it. It first stood at Eureka and was moved here later. '
'By the end one car at a time crept across it, and it took crews hours to turn it by hand. When the new road bridge was built beside it (a road guide says in 2011), the county\'s plan was to keep the old span as a footbridge.',
look='A narrow steel truss bridge, 237 feet long, close against the north side of the modern one. Its swing machinery stopped working long ago.',
accn='Beside County Road 314 where it crosses the Ocklawaha. A road guide with pictures of 2016 says the companion span carries a trail, and satellite pictures show it in place. There is no known parking place: do not stop on the bridge or its approaches.',
links=[L('Ocala Style: the old Sharpes Ferry bridge','https://www.ocalastyle.com/?p=2721'),L('AARoads: County Road 314','https://www.aaroads.com/guides/cr-314-fl'),L('Historic Highway Bridges of Florida, 2010 update (PDF)','https://www.fdot.gov/docs/default-source/environment/pubs/Historic-Highway-Bridges-of-Florida-2010-Update.pdf')],
builder='Austin Brothers Bridge Company',archw='Historic Highway Bridges of Florida, 2010 update, photo caption',
brick='no',stars='3'),

N('kerr-city','Kerr City','Salt Springs vicinity','fl','town','standing',29.3747,-81.7775,'area','ask','drive','','1884–1920s',
'A ghost town still owned by the family that stayed. Kerr City was laid out in 26 blocks beside Lake Kerr in 1884, with a hotel, a newspaper and orange groves, and had about 100 people. '
'The freezes of 1894 and 1895 killed the groves and nearly everyone left. The hotel burned in 1907. The post office lasted until the early 1940s.',
look='About a dozen wooden houses and barns under big oaks, tin roofed, along sand streets. The Willmott house of 1886 was the post office and has its mail slot under a window. A filling station of 1925 is a tin roof on pine trunks.',
accn='Private, and lived in. It is not open to the public without the owner\'s permission; visitors describe no-trespassing signs, and one says it is now fenced. Do not go in from County Road 316 without an invitation.',
links=[NP('1a2819f0-52ef-4f78-b7c1-29525e7bdc4b'),W('Kerr City, Florida'),L('352today: Kerr City','https://352today.com/?p=57318'),L('Ocala Style: Ghost Towns of Marion County','https://ocalastyle.com/?p=2823')],
brick='no',stars='3'),

N('juniper-springs-mill-house','Juniper Springs mill house','Ocala National Forest','fl','mill','standing',29.18394,-81.71216,'exact','public','walk','','1935–1936',
'A little water mill that ground nothing: it made the lights work. The Civilian Conservation Corps built this recreation area in the scrub in the 1930s, miles from any power line, '
'so in 1935 and 1936 its crews put a wheel at the foot of the spring pool to drive a generator. It made more than the place needed.',
look='A log and stone cabin with a big wooden wheel at its side, turned from below by water running out of a blue-green spring among palms. Inside, panels tell the story of the Corps.',
accn='Juniper Springs Recreation Area, 26701 East Highway 40, in the Ocala National Forest. A day visit costs $14.50 plus tax, children 5 and under free, and people are let in until it is full (tourist office). An older visitor page says it opens daily at 8 a.m. Call (352) 625-3147 to be sure of the day.',
th=[29.18268,-81.71291],thn='Lot in the recreation area',
links=[L('Explore Southern History: Juniper Springs mill','https://exploresouthernhistory.com/junipermillhouse.html'),L('Springs Eternal Project: Juniper Springs history','https://www.springseternalproject.org/juniper-springs-history'),L('Ocala/Marion County: Juniper Springs','https://ocalamarion.com/directory/juniper-springs-recreation-area-parks')],
builder='Civilian Conservation Corps',archw='Explore Southern History and the Springs Eternal Project',
brick='no',stars='3'),

N('pats-island-yearling-trail','Pat\'s Island homesteads (Yearling Trail)','Ocala National Forest','fl','farm','traces',29.24303,-81.65786,'area','public','hike','cemeteries','1800s',
'The remains of a farming settlement on an island of tall pines in the dry scrub, and the ground of "The Yearling". The Long family and their neighbors lived here before the national forest. '
'Marjorie Kinnan Rawlings set her novel of a boy and a fawn here, and parts of the film were shot here.',
look='A cattle-dipping vat, a cistern, a deep sinkhole, traces of several homesteads and the small Long family cemetery, along a sandy trail through scrub and longleaf pine.',
accn='National forest land. The trailhead lot is on State Road 19 across from the island. The Forest Service gives 5.5 miles for the outer loop, or 3.5 miles for a walk to the sinkhole and the cemetery alone. There is little shade: carry water. Leave everything where it lies.',
th=[29.24517,-81.64847],thn='Yearling Trail trailhead lot',
links=[L('Forest Service: Yearling Trail','https://www.fs.usda.gov/r08/florida/recreation/yearling-trail')],
brick='?',stars='3'),

N('rainbow-springs-attraction','Rainbow Springs: remains of the old attraction','Dunnellon','fl','amuse','ruins',29.1021,-82.43722,'site','public','walk','amusements','1930s–1970s',
'A state park with the bones of a roadside attraction in it. Phosphate was dug here from 1889. In the 1930s the spring was opened to tourists and given its present name, and in the 1960s it had boats you '
'looked out of under water, a zoo and an aviary. It closed in 1973 or 1974 (accounts differ), after the interstate passed it by and Disney World opened, and the state bought it in 1990.',
look='Tall waterfalls that look natural and are not: they run down heaps of waste from the phosphate pits. What is left of the aviary and the animal cages stands empty in the gardens, and a news report of 2025 saw rusted monorail track.',
accn='Rainbow Springs State Park, 19158 SW 81st Place Road. Open 8 a.m. to sunset every day. The park has asked for a day-use reservation since April 29, 2026, and gives September 9, 2026 to February 4, 2027 for work on its parking lot: read its page before you go.',
links=[L('Florida State Parks: History of Rainbow Springs','https://www.floridastateparks.org/index.php/learn/history-rainbow-springs'),L('Fox 13: what is left of the attraction (2025)','https://fox13news.com/news/rainbows-lost-luster-diving-deep-forgotten-magic-floridas-rainbow-springs'),L('Florida State Parks: Rainbow Springs history','https://www.floridastateparks.org/parks-and-trails/rainbow-springs-state-park/history'),W('Rainbow Springs State Park'),H(13618)],
brick='?',stars='3'),

N('silver-springs-glass-bottom-boats','Silver Springs and its glass-bottom boats','Silver Springs','fl','amuse','standing',29.21616,-82.05319,'site','public','walk','amusements','1870s–today',
'Often called Florida\'s first tourist attraction. Steamboats brought visitors up the Silver River after the Civil War, and in the late 1870s a man fixed a piece of glass into the bottom of a rowboat so they could see into the spring. '
'Tarzan films were shot here from the 1930s and "Creature from the Black Lagoon" in 1954. Until 1969 only white visitors were let in.',
look='A huge clear spring with boats still sliding over it, gardens and a round-edged row of 1950s shops put up after a fire in 1955. Wild rhesus monkeys, left by a boat operator in the 1930s, live along the river.',
accn='Silver Springs State Park, 5656 East Silver Springs Boulevard. Open 8 a.m. to sunset every day; $8 a car. The boat rides are extra. The Silver River Museum, also in the park, opens Saturday and Sunday 10 to 4.',
links=[L('Florida State Parks: Silver Springs','https://www.floridastateparks.org/parks-and-trails/silver-springs-state-park'),L('Florida State Parks: Silver Springs history','https://floridastateparks.org/parks-and-trails/silver-springs-state-park/history'),W('Silver Springs (attraction)')],
brick='?',stars='3'),

N('paradise-park-site','Site of Paradise Park','Silver Springs','fl','amuse','marker',29.21194,-82.05762,'site','public','drive','amusements','1949–1969',
'Where Black visitors went when Silver Springs would not let them in. The owners of Silver Springs opened Paradise Park in 1949 on the south bank of the same river, about half a mile off, with its own glass-bottom boats, '
'a crescent of white sand, a dance pavilion and an animal show. Eddie Leroy Vereen, a former boat captain, ran it for most of its life. About 100,000 people came a year. It closed in 1969, soon after Silver Springs was opened to all.',
look='A state historical marker by the road, outside the old entrance. The buildings were pulled down.',
accn='The marker is at the roadside. The Black History Museum in Ocala shows photographs and things from the park.',
links=[H(167987),L('Bay News 9: Revisiting Paradise Park','https://baynews9.com/fl/tampa/news/2023/01/24/revisiting-paradise-park-a-florida-attraction-for-black-people-during-segregation'),W('Paradise Park, Florida')],
brick='?',stars='2'),

N('ocala-caverns','Ocala Caverns (closed attraction)','Ocala vicinity','fl','amuse','traces',29.0840,-82.0775,'area','ask','drive','amusements','1930s–1970s',
'Caves in an old limestone quarry that were a tourist stop under a string of names: Magic Valley and Coral Caverns, then Uranium Valley and Caves, with water said to be good for the skin. '
'In 1965 a wrestler who fought as Mountain Man Dean Jr. bought it and gave boat rides under the ground, with colored lights, a caveman and Santa Claus Land. It closed after he died; one account gives 1972, another 1974.',
look='Little is left on top: the buildings have fallen or been pulled down. The caves are there behind gates, put up by cavers who cleaned out the rubbish and the paint.',
accn='Closed to the public and on private property. The caves are gated and only cavers and researchers with permission go in. There is nothing to see from US 441. The pin only shows the neighborhood.',
links=[L('352today: Ocala Caverns','https://352today.com/?p=57434'),L('Ocala Magazine: Gone but Not Forgotten','https://ocalamagazine.com/?p=9508'),L('Florida Speleological Society: cleanup','https://floridacaving.com/ocala-caverns-cleanup-and-trip/')],
brick='?',stars='2'),

N('dunnellon-boomtown-historic-district','Dunnellon "Boomtown" historic district','Dunnellon','fl','town','standing',29.05139,-82.46333,'site','public','walk','','1888–1920',
'A phosphate boomtown with its first streets still there. Hard rock phosphate was found just west of here at the end of the 1880s (the Register form says May 1, 1888, the marker 1889), and by 1890 Dunnellon was shipping it to Europe. '
'For a while it had more people than Ocala, with saloons and brothels by the river. The Register form calls it the most intact hard rock phosphate town in Florida.',
look='Oak-shaded blocks of wooden houses with deep porches. The Renfro Boarding House of 1888 is the oldest building; the Presbyterian church of 1895 on Chestnut Street is wooden Gothic; Beulah Baptist, of 1920, is concrete block with red brick arches.',
accn='Public streets of lived-in houses, west of Williams Street and north of Pennsylvania Avenue. Look from the sidewalk.',
links=[NP('84e4b50e-b9c3-47bc-b377-7f4635280dbf'),L('Dunnellon Historical Trail: list of buildings','https://www.oocities.org/yosemite/Rapids/8428/hikeplans/dunnellon/plandunnellon.html'),H(67058,'Historical Marker Database: discovery of phosphate')],
brick='some',bcol='mixed',stars='3'),

N('dunnellon-depot','Dunnellon depot','Dunnellon','fl','rail','standing',29.0479,-82.4622,'exact','open','drive','stations','1908',
'The Atlantic Coast Line built this station in 1908, when Dunnellon was shipping phosphate rock by the trainload. The Greater Dunnellon Historical Society bought it in 1992 and restored it with a grant of 2002.',
look='A long low station beside a track that is still there. Inside is the society\'s museum, with murals of the town\'s history painted by a past president.',
accn='12061 South Williams Street. Call (352) 465-5005 before a special trip.',
hours='Tuesday 9 a.m. to noon (tourist office calendar for 2026)',
links=[L('Greater Dunnellon Historical Society: history','https://www.ocalamarion.com/directory/greater-dunnellon-historical-society-history/'),L('Museum days','https://www.ocalamarion.com/events/greater-dunnellon-historical-society-train-depot-museum')],
builder='Atlantic Coast Line Railroad',archw='Greater Dunnellon Historical Society history page',
brick='?',stars='2'),

N('mcintosh-historic-district','McIntosh historic district and depot','McIntosh','fl','town','standing',29.44917,-82.21972,'area','public','walk','stations','1885–1930s',
'A Victorian orange town that stopped growing. McIntosh was laid out in 1885 and shipped citrus and vegetables until freezes and the end of the railroad; the last train went through in 1974. '
'Neighbors bought the depot in 1975 and saved it, and more than 60 old buildings stand on the lettered avenues around it.',
look='Wooden houses with Gothic and Queen Anne trim under moss-hung oaks, packing houses of the 1890s and a small wooden depot of about 1895 on Avenue G. The Civic Center in Van Ness Park is a WPA building of fieldstone.',
accn='Public streets of lived-in houses, off US 441. The depot is a museum of the railroad; ask in town about its hours. The town\'s 1890s Festival is held every fall.',
links=[NP('88d2033c-7120-48a7-820b-36375105f9e7'),L('Floridiana Magazine: McIntosh','https://www.floridianamagazine.com/a-step-back-in-time-mcintosh-florida/'),L('Ocala/Marion County: McIntosh','https://ocalamarion.com/plan-your-visit/area/mcintosh/')],
brick='?',stars='3'),

N('east-hall-marion-county-museum','East Hall, Florida Industrial School for Girls (Marion County Museum)','Ocala','fl','inst','standing',29.18442,-82.09983,'exact','open','drive','','1936',
'A county museum in what was the lockup of a reform school. The state opened its industrial school for girls in 1915 on what had been a county work farm and moved it to this place in 1917. East Hall went up in 1936 with federal New Deal money, with small locked isolation rooms and bedrooms for the '
'staff. The school closed in 1984 and the county bought the grounds in 1986.',
look='A one-story red brick building with a porch on four square brick columns. Concrete bed platforms from the cells can still be seen, and the Ocala Gazette says an "isolation box" is in the basement.',
accn='307 SE 26th Terrace, in the McPherson Government Complex. $3, children 13 and under free; cash only. Telephone (352) 236-5245.',
hours='10 a.m. to 3 p.m. except Wednesday and Sunday',
links=[NP('3f00deec-9219-455f-bd15-d83db3668ef4'),L('Ocala Gazette: the museum','https://www.ocalagazette.com/?p=84161'),L('WUFT: five historic places','https://www.wuft.org/art-and-culture/2026-05-27/five-must-see-historic-places-in-north-central-florida')],
arch='Frank Parzaile',archw='National Register record, which spells it Parzaile; the form and the newspaper spell it other ways',
brick='yes',bcol='red',stars='3'),

N('fort-king','Fort King (site and 2017 replica)','Ocala','fl','fort','gone',29.18723,-82.08286,'site','public','walk','forts','1827–1840s',
'Where the Second Seminole War began. The army built Fort King in 1827 beside the Seminole reservation. On December 28, 1835, Osceola\'s men killed the government\'s Indian agent, Wiley Thompson, outside it, on the same day as the Dade battle to the south. '
'The Seminole burned the empty fort in 1836 and the army rebuilt it in 1837. In 1844 it served as the first courthouse of Marion County, and then settlers took it apart for the lumber.',
look='Nothing standing here is old. A log stockade built in 2017 shows what the fort looked like, in woods with a trail, a small visitor center, and a stone put up by the Daughters of the American Revolution.',
accn='Fort King National Historic Landmark, a city park at 3925 East Fort King Street. The grounds are open daily from sunrise to sunset or 7 p.m., whichever comes first; the visitor center Friday and Saturday 10 to 5.',
links=[L('City of Ocala: Fort King','https://ocalafl.gov/government/city-departments-i-z/recreation-parks/fort-king-national-historic-landmark'),W('Fort King')],
brick='no',stars='2'),

N('downtown-ocala-square','Downtown Ocala, "the Brick City"','Ocala','fl','town','standing',29.1866,-82.13648,'exact','public','walk','','1884–1946',
'A public square rebuilt in brick after a fire. On Thanksgiving Day of 1883 most of wooden downtown Ocala burned. Within five years the state was calling it the Brick City. The courthouses that stood in the square have gone, and it is a park with old blocks around it.',
look='Low brick and stucco stores of the 1880s to the 1940s. The Marion Block of 1885, three stories of brick at 24 SE First Avenue, had an opera house on its top floor and Ocala\'s first elevator. The Agnew-Gary Block on South Magnolia is of 1884.',
accn='Public streets round the square, at Silver Springs Boulevard and Magnolia Avenue. Small plaques on the walls tell the buildings\' stories.',
links=[NP('dfb93354-eb9f-4aac-af3d-29136b55407f'),L('City of Ocala: downtown history','https://ocalafl.gov/our-city/live/historic-preservation/downtown-district/downtown-ocala-historic-context-and-history'),H(189538,'Historical Marker Database: The Marion Block'),H(189397,'Historical Marker Database: Agnew-Gary Block')],
brick='some',bcol='mixed',stars='2'),

N('ocala-fort-king-street-district','Fort King Street houses (Ocala Historic District)','Ocala','fl','town','standing',29.1859,-82.1294,'area','public','walk','','1880–1930',
'Fifty-five blocks of old houses under live oaks, along the military road that ran to Fort King in 1827. The money came from oranges, phosphate and the railroad, and then from the land boom of the 1920s.',
look='Queen Anne houses with turrets, fish-scale shingles and long porches on East Fort King Street, and big stucco and Tudor houses of the 1920s on Southeast Fifth Street. The house at 943 Fort King is said to have the iron fence of the old courthouse.',
accn='Public streets, starting two blocks east of the square. The houses are private homes and offices: look from the sidewalk.',
links=[NP('3103d49b-7116-49b0-a79d-a1d0523b47bb'),L('Ocala Historical Trail: list of buildings','https://www.oocities.org/yosemite/Rapids/8428/hikeplans/ocala/planocala.html')],
brick='?',stars='3'),

N('edwards-house-ocala','John L. Edwards House','Ocala','fl','house','standing',29.18228,-82.12943,'exact','view','walk','','1909',
'The odd one out among Ocala\'s old houses: a stone Romanesque ground floor under a shingled Queen Anne top. It was built about 1909 for John L. Edwards, a banker who also promoted cattle breeding in the county.',
look='Rough local stone below and wood shingle above, with a wide band of stained glass windows across the front. A carriage house in the same style stands on the lot.',
accn='810 SE Fifth Street. A private house: look from the sidewalk.',
links=[NP('3103d49b-7116-49b0-a79d-a1d0523b47bb','National Register form for the Ocala Historic District (PDF)')],
brick='no',stars='3',apart='ocala-fort-king-street-district: one house in the district, with a page of its own because of its stone and glass'),

N('grace-episcopal-church-ocala','Grace Episcopal Church','Ocala','fl','worship','standing',29.18646,-82.13325,'exact','view','drive','','1880s',
'A wooden Carpenter Gothic church that was taken apart and moved five blocks. The parish goes back to about 1850. Its plaque says the church was built in 1880 for $743 and put up again here in 1905; a scout trail guide gives 1890 for the building, and the Register form says it was consecrated in 1907.',
look='A steep-roofed church with a pointed wooden steeple, among gardens at the edge of downtown.',
accn='503 SE Broadway Street, a working Episcopal church. See the grounds from the sidewalk.',
links=[H(189463),NP('3103d49b-7116-49b0-a79d-a1d0523b47bb','National Register form for the Ocala Historic District (PDF)')],
brick='no',stars='2'),

N('united-hebrews-of-ocala','United Hebrews of Ocala synagogue','Ocala','fl','synagogue','standing',29.18861,-82.13056,'exact','view','drive','','1888',
'One of the first synagogues in Florida, and among the oldest synagogue buildings still standing in the country. The congregation built it in 1888 and worshiped here until 1976. '
'It was sold to a Bible chapel in 1978 and to a Baptist church in 2011.',
look='A small wooden building with decorative trusses in its front gable, like half-timbering, a bracketed hood over the door and arched stained glass windows.',
accn='729 NE Second Street, two blocks from Tuscawilla Park. A church has owned it since 2011 and has met elsewhere, so look from the sidewalk.',
links=[W('United Hebrews of Ocala'),NP('866509e2-c20f-4c2b-86b1-93fa3ec38eda','National Register form for the Tuscawilla Park district (PDF)'),L('American Jewish Historical Society: list of old synagogues','https://ajhs.org/?p=5134')],
brick='no',stars='3'),

N('mount-zion-ame-church-ocala','Mount Zion A.M.E. Church','Ocala','fl','worship','standing',29.18143,-82.13671,'exact','view','drive','','1891',
'The only brick church of the 1800s left in Ocala, and the first in the area that a Black congregation built for itself in brick. Levi Alexander Sr., a Black contractor born in Virginia in 1854, designed it and built it from 1891.',
look='A steep-roofed church with a square two-story tower, pointed windows and bands of stepped-out brick, painted light buff with white trim. The curved pews hold about 600.',
accn='623 South Magnolia Avenue, a few blocks south of the square. See it from the street.',
links=[NP('fc0c2c25-325c-496f-b300-2d571be70b00'),H(255988),W('Mount Zion A.M.E. Church (Ocala, Florida)')],
arch='Levi Alexander Sr.',builder='Levi Alexander Sr.',archw='National Register form: he designed it and built it',
brick='no',bcol='painted',stars='3'),

N('ocala-union-station','Ocala Union Station','Ocala','fl','rail','standing',29.19261,-82.13520,'exact','public','drive','stations','1917',
'Two rival railroads, the Atlantic Coast Line and the Seaboard Air Line, were made to share this station when the state railroad commission ordered one for the town. It opened in 1917, with a separate waiting room for Black passengers. '
'The last passenger train called in 2004.',
look='A long L-shaped station of red brick with flared eaves and a many-sided wooden tower where the telegraph man could see up both lines.',
accn='531 NE First Avenue. The city\'s bus station, with artists\' studios of the Magnolia Art Xchange in part of it (2021 and later pages). The outside and the platform side can be seen any time.',
links=[NP('6db13d49-92d1-46d9-bcab-b609fab84ab8'),L('Ocala Gazette: Then and Now','https://www.ocalagazette.com/?p=43080'),H(212099),W('Ocala Union Station')],
arch='Seaboard Air Line Railway',builder='A. M. Walkup Company',archw='National Register form: the railroad\'s engineer of buildings at Norfolk; contractor A. M. Walkup of Richmond',
brick='yes',bcol='red',stars='3'),

N('hotel-marion-ocala','Hotel Marion','Ocala','fl','hotel','standing',29.18803,-82.13722,'exact','view','drive','hotels','1927',
'Ocala\'s boom-time skyscraper, seven stories, put up in 1926 and 1927 just as the Florida land boom gave out. Norton Baskin managed it in the 1930s and met Marjorie Kinnan Rawlings, who wrote "The Yearling"; they married in 1941. W. C. Fields and Sinclair Lewis stayed here. '
'It was later a bank and offices and then stood mostly empty.',
look='A white tower with curving Spanish gables on all four sides, red tile, iron balconies and strips of many-colored tile at street level.',
accn='108 North Magnolia Avenue. Owners were working to make it a 59-room hotel, with the end of 2026 given as the date when the paper wrote in November 2025, so it may be open again. See it from the street.',
links=[NP('cd192d7f-5685-4c89-a882-9e98036a8747'),L('Ocala Gazette, November 2025','https://www.ocalagazette.com/?p=103139'),W('Marion Hotel (Ocala, Florida)')],
arch='Peebles & Ferguson',builder='Day & Zimmerman',archw='National Register form',
brick='?',stars='3'),

N('coca-cola-bottling-plant-ocala','Coca-Cola Bottling Plant','Ocala','fl','industry','standing',29.19678,-82.13630,'exact','view','drive','','1939',
'A bottling works dressed as a Spanish mission, with wide windows so that people on the sidewalk could watch the bottles go round. The plan is that of the plant in Fort Lauderdale, reversed. The Register form of 1979 said that one had been altered and this one had hardly changed.',
look='A white building with a three-story corner tower. Cast stone shields show crossed Coca-Cola bottles, a tiny model of the building and the words "The Pause that refreshes".',
accn='939 North Magnolia Avenue. It was an art gallery from 2020 and was listed for sale, vacant, in February 2026. See it from the street.',
links=[NP('05a0f610-6dde-4d8b-8dc9-0029b5b64ea9'),L('Washington Times, September 2020','https://www.washingtontimes.com/news/2020/sep/7/historic-coca-cola-building-opening-as-an-artist-h/'),L('Sale listing, 2026','https://www.loopnet.ca/Listing/939-N-Magnolia-Ave-Ocala-FL/39428717')],
arch='Courtney Stewart; Alexander Martin',archw='National Register form: Stewart, associated with Martin',
brick='no',stars='3'),

N('ritz-apartments-ocala','Ritz Apartments','Ocala','fl','house','standing',29.18737,-82.12333,'exact','view','drive','','1925',
'Sixteen grand apartments of the Florida boom, built in 1925 on the road to Silver Springs for a judge, Simeon Sistrunk, and his son-in-law Bert Acker, a former traveling actor. Each had a fireplace, a balcony and a sun porch. The architect lived here himself.',
look='Four cream stucco buildings round a court, with low tiled towers, arches, iron balconies and colored tiles set in the walls.',
accn='1205 East Silver Springs Boulevard. It was turned into homes for veterans in 2011. People live here: look from the street.',
links=[NP('846488cd-dd54-4faf-98e9-2aed46fc370d'),L('All Trades Historical Restoration: the Ritz','https://falcon-trout-hwn4.squarespace.com/projects/ritz'),L('WUFT, 2015','https://www.wuft.org/state-news/2015-09-11/on-national-day-of-service-construction-started-for-homeless-veterans-housing-center')],
arch='Frederick T. Uezzell',archw='National Register form',
brick='no',stars='2'),

N('marion-theatre-ocala','Marion Theatre','Ocala','fl','theatre','standing',29.18574,-82.13725,'site','open','drive','','1941',
'A streamlined movie house that opened in September 1941 as the first air-conditioned building in Ocala, with 900 seats at 39 cents. It was a science museum in the late 1980s and 1990s and came back as a theater in 2007.',
look='An Art Deco front with a tall sign and neon on South Magnolia Avenue.',
accn='50 South Magnolia Avenue, off the square. The Reilly Arts Center has run it since September 2020, with films and live shows.',
hours='For films and shows; see the theater\'s calendar',
links=[H(310748,'Historical Marker Database: The Show Goes On'),H(189541),L('The theater\'s history','https://www.savvyocala.com/blog/2024/08/historic-marion-theatre.html')],
arch='Frank L. Hope',archw='Savvy Ocala, August 2024',
brick='?',stars='2'),

N('howard-academy-ocala','Howard Academy (Black History Museum of Marion County)','Ocala','fl','school','standing',29.18913,-82.14568,'site','open','drive','','1936',
'The county\'s first school for Black children began in 1866, and its last building on this ground is still in use. The Register form for West Ocala dates the brick building to 1936; the Ocala Gazette says about 1916.',
look='A long plain brick building with a hipped roof and rafter ends showing under the eaves. One room is the museum, with things from Paradise Park and the old school.',
accn='306 NW Seventh Avenue, now the Howard Academy Community Center. Free.',
hours='Museum: Wednesday 3 to 6 p.m.',
links=[L('Black History Museum of Marion County','https://www.ocalamarion.com/directory/black-history-museum-of-marion-county/'),L('Ocala Gazette: the museum reopens','https://www.ocalagazette.com/?p=46147'),NP('3d6e3eac-261b-4d00-8c9e-9c42a849c561','National Register form for the West Ocala district (PDF)')],
brick='?',stars='2'),

N('evergreen-cemetery-ocala','Evergreen Cemetery','Ocala','fl','burial','standing',29.19335,-82.13896,'site','public','walk','cemeteries','1850',
'Ocala\'s first public burial ground, set aside on July 8, 1850. The town\'s founders are here, and men from both sides of the Civil War. Black residents, slave and free, were buried close by.',
look='Old stones in a grassy block just west of the railroad, with a marker of 1963 on the street.',
accn='On NW Eighth Street, off North Magnolia Avenue. Go by daylight.',
links=[H(66993),W('Evergreen Cemetery (Ocala, Florida)')],
brick='?',stars='2'),

N('fessenden-academy-stone-buildings','Fessenden Academy stone school buildings','Ocala vicinity','fl','school','standing',29.28084,-82.19260,'exact','view','drive','','1931–1946',
'Buildings of a school for Black children that began in a log cabin in 1868. Ferdinand Fessenden, a Boston businessman who had moved to the area, bought the materials for three buildings, the families gave the labor, and he is buried on the grounds. The two main halls of 1931 and an arts building of 1946 were built of stone quarried a mile away.',
look='Low halls of native stone round a green, one of them still roofed in clay tile when the Register form was written. Another, the old Union Elementary School, stood empty and decaying then, in the 1990s.',
accn='Now Fessenden Elementary School, a public school. Look from the road only, and not while children are there.',
links=[NP('852784d0-dadd-403f-be40-29a69a6c5fe6')],
brick='no',stars='2',apart='fessenden-academy-carnegie-hall-site: that entry is the lost Carnegie building on the same campus; these are the later stone halls that still stand'),

N('belleview-school-city-hall','Belleview School (City Hall)','Belleview','fl','school','standing',29.06058,-82.05936,'exact','view','drive','','1928',
'A small-town Spanish school of the land boom, built in 1928 and bought by the city in 1965. It has been the city hall since December 1995. An old railroad depot of about 1935 was moved here beside it in 1982.',
look='A one-story H of stuccoed brick with a square tile-roofed bell-tower front with curved gables over an open arcade.',
accn='5343 SE Abshier Boulevard, on US 441. See it from the street; it is a working city office.',
links=[NP('fbbf9c04-0877-4ffc-ac9b-178cf02d3bf0'),L('Belleview Historical Trail','https://www.geocities.ws/krdvry/hikeplans/belleview/planbelleview.html')],
arch='E. C. Hosford',builder='Alfred W. Smith',archw='National Register form',
brick='?',stars='2'),

N('citra-methodist-church','Citra Methodist Church','Citra','fl','worship','standing',29.41153,-82.11398,'exact','view','drive','','1881',
'A wooden church of 1881 in the village that gave its name to citrus: it was the Methodist Episcopal Church, South, of an orange-growing town that the freezes of the 1890s nearly finished.',
look='A white clapboard church with an open three-stage belfry over the porch. Some windows still have panes etched with a pattern like lace.',
accn='2010 NE 180th Street, a working Methodist church. See it from the street.',
links=[NP('92d980d2-8e5f-4842-aae9-108566f80d52')],
brick='no',stars='2'),

N('orange-springs-church-cemetery','Orange Springs church and cemetery','Orange Springs','fl','worship','standing',29.50356,-81.94477,'exact','view','drive','cemeteries','1852',
'The oldest church known in the county, built about 1852 when this was a mineral spring resort with cotton plantations round it. John W. Pearson, a planter from South Carolina, gave the land and the lumber. '
'He raised a company in the Civil War and is buried in Virginia; the cemetery has a stone to his memory.',
look='A plain white board church with amber glass in its tall windows, a small belfry, and a stair up the outside of the south wall to the gallery. The cemetery is across the road to the south.',
accn='On NE 243rd Street at County Road 315. Now the Orange Springs Community Church. See it from the road, and walk the cemetery quietly by day.',
links=[NP('8754c514-8112-4d65-9807-6ffe1f822c0f')],
brick='no',stars='3'),

N('lake-weir-yacht-club','Lake Weir Yacht Club','Eastlake Weir','fl','landmark','standing',29.02115,-81.91283,'site','boat','boat','','1913',
'A clubhouse for the orange growers and winter visitors of Lake Weir. They organized in 1909, and George MacKay\'s hardware firm in Ocala built it for them; it came into use in February 1913.',
look='A rustic wooden hall of rough boards on about fifty piers at the water\'s edge, with a two-story room lit by a row of high windows, porches round it and its own long pier.',
accn='A private club at the end of a private lane: do not go in without an invitation. Its lake side can be seen from the water; the county park at Carney Island, across the lake, has boat ramps.',
links=[NP('d565ca05-8284-4a9f-b359-84cd062b6181'),W('Lake Weir Yacht Club')],
builder='George MacKay',archw='National Register form',
brick='no',stars='2'),

N('morgan-townsend-house','Morgan-Townsend House','Salt Springs','fl','house','standing',29.34992,-81.73406,'exact','view','drive','','1890s',
'A big pioneer house in the forest, built about 1894 and moved across the road about 1919.',
look='Two stories of wood siding with porches running all the way round on both floors, three dormers on each side, and a separate kitchen house joined by a covered walk.',
accn='13535 North Highway 19. Private, and set back behind a store: look only from the road.',
links=[NP('323bdbf6-ebf6-4675-b1c2-a663d808fc2a')],
brick='no',stars='2'),
]

PIN_NOTES={
'ma-barker-house-carney-island':'On the roof with porches in a clearing beside the lake, the only house there on the satellite picture.',
'santos-ship-canal-piers':'Near the last history sign on the path, from its marker listing. The piers themselves are hidden by trees on the satellite picture, so follow the path: they may be a few dozen yards off.',
'ship-canal-diggings-shangri-la':'In the south bank of the cut. The great trench and its gullied sides are plain on bare-ground laser mapping, though trees hide them on the satellite picture.',
'eureka-lock-and-dam':'On the concrete lock chamber, plain on the satellite picture. The spillway of the dam is about 500 yards to the east.',
'sharpes-ferry-swing-bridge':'On the narrow span just north of the County Road 314 bridge, seen on the satellite picture.',
'kerr-city':'The middle of the old town grid, from the National Register form. The houses are under trees and scattered to either side.',
'juniper-springs-mill-house':'The small roof at the outlet of the spring pool, seen among the trees on the satellite picture.',
'pats-island-yearling-trail':'A point on the scrub plateau west of the trailhead. The homesteads, sinkhole and cemetery are spread along the trail and were not located one by one.',
'rainbow-springs-attraction':'At the main spring. The waterfalls and the old cages are along the garden paths near it.',
'silver-springs-glass-bottom-boats':'On the boat dock at the main spring, with boats lying at it on the satellite picture.',
'paradise-park-site':'The historical marker at the roadside, from its marker listing. The park itself was farther in, on the river.',
'ocala-caverns':'Only the neighborhood, from the address of the old attraction. The entrance was not found.',
'dunnellon-boomtown-historic-district':'The middle of the district as the National Register form maps it.',
'dunnellon-depot':'On the long roof beside the track, seen on the satellite picture.',
'mcintosh-historic-district':'The middle of the district, from its National Register listing.',
'east-hall-marion-county-museum':'On the long building with a hipped roof at the end of the drive, matched to the street address and the plan on the National Register form.',
'fort-king':'On the square log stockade of 2017, plain on the satellite picture in the clearing north of East Fort King Street.',
'downtown-ocala-square':'The middle of the square.',
'ocala-fort-king-street-district':'A point on the main street of a wide district; the houses run for blocks either way.',
'edwards-house-ocala':'On the roof with the round tower at the street address, on the satellite picture.',
'grace-episcopal-church-ocala':'On the church roof at the street address, on the satellite picture.',
'united-hebrews-of-ocala':"On the narrow roof at the street address, on the satellite picture, close to the National Register's own point.",
'mount-zion-ame-church-ocala':'On the long church roof at the street address, on the satellite picture.',
'ocala-union-station':'On the red roof in the corner where the two railroads cross, on the satellite picture.',
'hotel-marion-ocala':'On the tall building at the corner of North Magnolia Avenue and NE First Street, from the address and the satellite picture.',
'coca-cola-bottling-plant-ocala':'On the building at the corner, with its small tiled tower roof, on the satellite picture.',
'ritz-apartments-ocala':'On the group of white roofs round a court at the street address, on the satellite picture.',
'marion-theatre-ocala':'On the block at its street address. Which of the joined roofs is the theater was not settled.',
'howard-academy-ocala':'On the school grounds at the street address. Which parts of the buildings are the oldest was not settled.',
'evergreen-cemetery-ocala':'The middle of the cemetery, seen on the satellite picture.',
'fessenden-academy-stone-buildings':'On the northern of the red-roofed halls, on the satellite picture.',
'belleview-school-city-hall':'On the building at the street address, on the satellite picture.',
'citra-methodist-church':'On the white roof with a tower at the crossroads, on the satellite picture.',
'orange-springs-church-cemetery':'On the small church roof beside NE 243rd Street, on the satellite picture.',
'lake-weir-yacht-club':'On the building by the shore with a long pier. It lies within about 45 yards of the point on the National Register form, but no sign or name was seen to confirm it.',
'morgan-townsend-house':'On the house behind the store, with three dormers on each side and a covered walk to a small building, just as the National Register form describes it.',
}
