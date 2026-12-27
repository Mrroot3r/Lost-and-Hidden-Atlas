#!/usr/bin/env python3
# Lafayette County, Florida (Mayo) and the counties touching it along the Suwannee River (Suwannee, Madison, Dixie, Taylor), with
# five courthouses left over from the state-wide courthouse work (three in Florida, two in Puerto Rico), batch fl_dkqh, December 27, 2026.
# Sources: National Register records and forms from the Park Service, the Historical Marker Database, the Florida State Parks pages and
# park plans, Abandoned Florida, the Valdosta Daily Times, Riverbend News, HistoricBridges.org, the University of North Florida's
# picture library, Courthouses.co and the owners' own pages. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
def UNF(n,t): return L(t+' (University of North Florida)','https://digitalcommons.unf.edu/historical_architecture_main/%d'%n)
AOF='https://www.atlasobscura.com/places/'

BATCH={'key':'fl_dkqh','label':'Florida: Lafayette County and the Suwannee River','added':'2026-12-27 09:37'}

PLACES=[
# ---- Lafayette County
N('drew-bridge-suwannee-river-mayo','Drew Bridge','Mayo','fl','rail','standing',30.10103,-83.11414,'exact','boat','boat','','about 1870, here since 1901',
'A railroad swing bridge left standing open in the middle of the Suwannee River. The Drew family bought the Suwannee and San Pedro Railroad in 1899 and '
'put the bridge here about 1901, second hand. The maker’s stamp is that of the Wadsworth works in Buffalo, New York, and it was probably made about 1870. '
'The Valdosta Daily Times says experts think it likely the oldest railroad swing bridge left in the country. The line closed in 1916. Local '
'stories say the span came by barge from Brazil, but no paper has been found to prove it.',
look='A rusted iron truss about 260 feet long, turned lengthwise to the river on a round pier in midstream, with the columns that carried the ends of the track on either '
'side. It ran on rollers, and one or two people could crank it round by hand.',
hook='An iron railroad bridge of about 1870, swung open and abandoned in the middle of the river.',
accn='In the river on the line between Lafayette and Suwannee counties, about five miles northeast of Mayo. The banks beside it hold private lots and no public path to it was '
'found, so see it from a boat. The nearest public launch found is at the Hal W. Adams Bridge upstream. Do not climb on it.',conf='mixed',
links=[L('Valdosta Daily Times, 2018','https://valdostadailytimes.com/2018/06/04/remembering-suwannee-drew-bridge-features-unique-design'),
L('HistoricBridges.org: Drew Bridge','https://historicbridges.org/bridges/browser/?bridgebrowser=florida/drewbridge/'),
L('Industrial Scenery: Drew Bridge','https://industrialscenery.blogspot.com/2018/08/drew-narrow-gauge-bridge-over-suwannee.html?m=0')],
builder='Wadsworth Iron Works',archw='The Valdosta Daily Times gives the stamp on the bridge as “Wadsworth Buffalo NY”',brick='no',stars='4'),

N('hal-w-adams-bridge-mayo','Hal W. Adams Bridge','Mayo','fl','bridge','standing',30.09928,-83.17175,'exact','public','drive','','1946–47',
'The first suspension bridge in Florida, and the only one that carries an ordinary highway. It was built just after the Second World War and named for Hal W. Adams of Mayo, a longtime circuit judge. '
'Accounts give July 4 of 1946 or July 4 of 1947 as its day of ceremony.',
look='Two riveted steel towers hold main cables, each of eight separate bare wire ropes, over a main span of 420 feet; the whole bridge is 687 feet long. At the ends the cables '
'come down to eyebars left open to view.',
hook='Florida’s first suspension bridge, on a two-lane road through the woods.',
accn='It carries State Road 51 over the Suwannee River, three miles north of Mayo. There is a boat launch and a turnout at the south end, under the bridge, which is the best place to look at it.',
th=[30.09808,-83.17151],thn='turnout and boat launch at the south end of the bridge',conf='mixed',
links=[W('Hal W. Adams Bridge'),L('Atlas Obscura','https://atlasobscura.com/places/hal-w-adams-bridge'),L('Riverbend News','https://riverbendnews.org/?p=1410')],
brick='no',stars='3'),

N('steamboat-madison-troy-spring','Steamboat Madison wreck, Troy Spring','Troy','fl','water','ruins',30.00648,-82.99657,'site','public','walk','','1850s–1863',
'The bottom of a steamboat lies in the run of a big clear spring. Captain James Tucker’s Madison was a floating trading post and mail boat on the Suwannee from the 1850s. '
'In the Civil War it served the South, and in 1863 it was sunk here so that Union troops could not take it. Its boilers, stacks and cabin were later carried off. '
'New Troy, the county seat until its courthouse burned at the end of 1892, was close by and is gone.',
look='Rib timbers of the keel and metal spikes in the shallow run between the spring and the river. The park says they can be seen by snorkeling. The spring itself is a deep blue-green pool, '
'reached by a boardwalk and steps.',
hook='The ribs of a Civil War steamboat at the bottom of a clear spring.',
accn='In Troy Spring State Park, 674 NE Troy Springs Road, off US 27 northwest of Branford. Open 8 a.m. to sunset every day, $5 a vehicle. The park’s page says '
'the spring is closed to swimming from December 15, 2026, so check before you bring a mask. There are no lifeguards. The wreck is protected: take nothing.',
th=[30.00520,-82.99832],thn='park parking lot, 170 yards southwest of the spring',
links=[L('Troy Spring State Park','https://www.floridastateparks.org/parks-and-trails/troy-spring-state-park'),
L('Troy Spring State Park: history','https://floridastateparks.org/parks-and-trails/troy-spring-state-park/history'),
L('Troy Spring State Park: things to do','https://www.floridastateparks.org/parks-and-trails/troy-spring-state-park/experiences-amenities-0'),
W('Madison (1855)'),W('Troy, Florida')],brick='no',stars='3'),

N('old-mayo-free-press-building','Old Mayo Free Press Building (House of Lydia)','Mayo','fl','shop','standing',30.05337,-83.17516,'exact','view','drive','','1888',
'A little wooden newspaper office of 1888, older than either of the courthouses beside it. The Mayo Free Press was made here. It was later Granny’s Country Store, and '
'then carried the sign House of Lydia.',
look='A plain gable-fronted frame building of only 20 by 40 feet, next to the old wooden courthouse and across the street from the present one.',
accn='At 124 North Fletcher Street in the middle of Mayo. Seen from the sidewalk. What is in it now was not confirmed.',
apart='old-lafayette-county-courthouse-mayo-fl: the courthouse is the big two-story building next door on the corner; lafayette-county-courthouse-mayo-fl: that is across the street',
links=[W('Old Mayo Free Press Building'),L('Florida Historical Marker: Mayo','https://markers.flheritage.com/home/details/395')],brick='no',stars='2'),

N('mayo-log-cabin','Log cabin of 1904, Veterans Memorial Park','Mayo','fl','house','standing',30.05257,-83.18014,'site','public','drive','','1904',
'A log cabin of 1904, restored in the early 1980s to be the town’s heritage center. It stands under the oaks of the park where Mayo holds its Pioneer Days each October.',
look='A small cabin among big live oaks beside the town water tower. The pin is on a building with a red roof that fits, but no source marks which building in the park is the cabin.',
accn='In Veterans Memorial Park beside the water tower, on the west side of town off US 27. It is a town park. Whether the cabin opens outside Pioneer Days was not found.',
links=[L('Visit Florida: Lafayette County','https://www.visitflorida.com/travel-ideas/articles/visiting-lafayette-county-florida/')],brick='no',stars='2'),

N('midway-fire-tower-lafayette-fl','Midway Fire Tower','Midway','fl','tower','standing',29.99883,-83.05727,'exact','view','drive','','20th century',
'A fire lookout in the flat pine country southeast of Mayo. The government’s list of map names has it as Midway Fire Tower, and the satellite picture still '
'shows it standing. The other lookouts mapped in the county, at Mayo, Crapps and Carbur, no longer show. No page read gives its date.',
look='A tall steel tower beside the county road, with a green-roofed building near its foot.',
accn='On County Road 405 at Midway. Look from the road: who owns the ground was not settled, and nothing says the tower may be climbed.',
links=[L('TopoZone: Midway Fire Tower','https://www.topozone.com/florida/lafayette-fl/tower/midway-fire-tower/'),
L('US Geological Survey station page','https://waterdata.usgs.gov/monitoring-location/USGS-295955083032901')],brick='no',stars='2'),

N('convict-spring-mayo','Convict Spring','Mayo','fl','water','standing',30.08843,-83.09583,'exact','permit','walk','','early 1900s',
'A small spring on the bank of the Suwannee with a hard name. The state housed chain gangs on this land in the early 1900s, and the prisoners are said to have bathed here. '
'Later it became a riverside resort. Under the pool runs a cave that divers have mapped for more than 1,600 feet.',
look='A round pool held in a curved concrete wall with steps, open on one side to the run that drops to the river. Some of the walls and steps are said to have been added later.',
accn='Inside the Suwannee River Rendezvous campground, off Primrose Road northeast of Mayo. It is private and for guests, so ask at the office first. The cave is not open to visitors.',
links=[L('Riverbend News: Convict Spring','https://riverbendnews.org/?p=741'),L('Cave survey page: Convict Spring','https://cavesurvey.com/convict_spring.htm'),
L('Visit Florida: Lafayette County','https://www.visitflorida.com/travel-ideas/articles/visiting-lafayette-county-florida/')],brick='no',stars='2'),

N('mosely-mill-allen-mill-pond','Mosely Mill (Allen Mill) remains','Mayo','fl','mill','traces',30.15514,-83.23796,'site','public','hike','','19th century',
'What is left of a gristmill of the 1800s on a spring run that falls into the Suwannee. The park’s own plan thinks the mill may have been the heart of a river settlement with a '
'ferry and a trading post. Later in the century William Hudson Allen may have run a sawmill here too, and the pond upstream still carries the Allen name.',
look='Mill timbers have been seen where the run meets the river. High water hides them.',
accn='In the northern part of Lafayette Blue Springs State Park, north entrance on County Road 292 (Blue Springs Road). Open 8 a.m. to sunset every day, $5 a vehicle. '
'The forest roads are open to walkers, but no marked trail to the mill was found. It is a protected site: look and leave it as it is.',
links=[L('Lafayette Blue Springs State Park plan (PDF)','https://floridadep.gov/sites/default/files/Lafayette%20Blue%20Springs%20-%20Park%20Chapter_2.pdf'),
L('Lafayette Blue Springs State Park','https://www.floridastateparks.org/parks-and-trails/lafayette-blue-springs-state-park'),W('Lafayette Blue Springs State Park'),
L('Suwannee River Water Management District: Allen Mill Pond','https://map.mysuwanneeriver.com/tracts/allen-mill-pond-lafayette-blue-spring-state-park-13/')],
name2='Allen Mill',brick='no',stars='1'),

# ---- Suwannee County
N('suwannee-springs-bathhouse-ruin','Suwannee Springs bathhouse walls','Live Oak','fl','water','ruins',30.39450,-82.93440,'exact','public','walk','','1830s–1925',
'The stone spring house of a lost health resort. People came to bathe in the sulphur water from the 1830s. A big hotel of 1883 burned in January 1884, the next one burned in 1901, and the last in '
'1925. In its best years the resort had cottages, a bathhouse and its own branch railroad. The marker dates the stone walls to about the Civil War; another account says the late 1890s.',
look='Limestone walls about 15 feet high and 3 feet thick stand round the spring at the edge of the river; river water comes up to their foot. White sand bars lie along the bend.',
hook='Castle-like stone walls round a sulphur spring, where four wooden hotels stood in turn.',
accn='Owned by the Suwannee River Water Management District and open free; the district’s page gives the address 9119 32nd Street, Live Oak, off US 129 north of town, and says visitors may swim. '
'The walls are old: do not climb them.',conf='mixed',
links=[HM(120485,'Suwannee Springs marker'),L('Abandoned Florida: Suwannee Springs','https://abandonedfl.com/suwannee-springs'),
L('Suwannee River Water Management District: Suwannee Springs','https://map.mysuwanneeriver.com/?p=2214'),W('Suwannee Springs')],brick='no',stars='3'),

N('suwannee-springs-bridge-live-oak','Suwannee Springs Bridge','Live Oak','fl','bridge','standing',30.39551,-82.93577,'exact','public','walk','','1931',
'The old highway bridge to Suwannee Springs, left behind in 1971 when US 129 was moved to a new one. Cars are kept off and walkers have it, along with several decades of painters.',
look='A steel truss with a curved top and a span of 160 feet, high over the river between limestone banks, covered end to end in graffiti.',
accn='At the end of 93rd Drive, off US 129 north of Live Oak. Open to people on foot. The deck is old, so mind where you step.',
links=[L('Atlas Obscura','https://www.atlasobscura.com/places/hillman-bridge'),L('Roadside America tip','https://www.roadsideamerica.com/tip/76068')],
builder='Austin Brothers Bridge Company',archw='The state’s bridge survey names the Austin Brothers Bridge Company of Dallas',brick='no',stars='3'),

N('columbus-earthworks-suwannee-river-state-park','Columbus earthworks','Ellaville','fl','fort','traces',30.38476,-83.17057,'exact','public','walk','','1863',
'Earth banks dug by Confederate soldiers in 1863 to guard the railroad bridge over the Suwannee. Union troops marched for the bridge in February 1864 and were turned back at Olustee. '
'The works stood at the edge of Columbus, a river town started in 1841 that once had more than 500 people. Not one of its buildings remains.',
look='Low banks that close into a ring about 80 yards across on the bluff, in a clearing with a boardwalk beside it. The ring is hard to make out from the air under the trees but stands out clearly on the bare-ground survey. Elsewhere in the park are the Columbus cemetery, with 23 graves from 1862 on, a '
'piece of the old stage road, and machinery from a sawmill.',
hook='A whole ring of Civil War earth walls above the river.',
accn='In Suwannee River State Park, on US 90 west of Live Oak. The Earthworks Trail is about a quarter of a mile. Open every day in daylight; an older account gives the fee as $5 a vehicle. Keep off the banks.',
links=[L('Suwannee River State Park: history','https://floridastateparks.org/parks-and-trails/suwannee-river-state-park/history'),
L('Suwannee River State Park: trails','https://www.floridastateparks.org/index.php/learn/trails-suwannee'),
L('Explore Southern History','https://exploresouthernhistory.com/suwannee1.html')],brick='no',stars='3'),

N('old-live-oak-city-hall','Old Live Oak City Hall','Live Oak','fl','gov','standing',30.29768,-82.98322,'exact','view','drive','','1908–09',
'A city hall dressed as an Italian villa. Live Oak had three thousand people and money from the railroads when it went up in 1908 and 1909 for $15,000. It held the '
'council, the jail and the fire engines. Paul Carson Walker, its architect, was 30 and had been born here the year the town was incorporated; the form calls it Walker’s only major building.',
look='Two stories of locally made brick on a stone base six feet high, with a square tower of 65 feet in the middle of the front. The tower has a big round panel on each side, like a '
'clock that was never put in, and slit windows. Interior not checked.',
hook='An Italian villa tower with four blank clock faces.',
accn='At 212 North Ohio Avenue (US 129). The county chamber of commerce was using it in 2025. The brick union depot and the long freight station of 1903, with the county museum, are a few steps south.',
links=[REC('86000862'),FORM('614965ff-21df-436c-8fa9-2b13edf47fa1'),L('Riverbend News, 2025','https://riverbendnews.org/live-oak-city-council-considers-renaming-building/'),
UNF(459,'Old Live Oak City Hall'),W('Live Oak Union Depot')],
arch='Paul Carson Walker',builder='Peavy and Walker',archw='The National Register form names Paul Carson Walker as architect and Peavy and Walker as contractors',brick='?',stars='3'),

# ---- Madison County
N('hillman-bridge-ellaville','Hillman Bridge','Ellaville','fl','bridge','standing',30.38472,-83.17466,'exact','public','walk','','1925–27',
'The old US 90 bridge over the Suwannee, now left to walkers. It was built in 1925 and 1926, opened with a ceremony in 1927, and named for W. J. Hillman. Officials '
'closed it to cars in 1983 after a truck struck it, and a new bridge took the traffic in 1986.',
look='Steel through trusses in a row, rusting and well painted by visitors, beside the railroad bridge and just below the place where the Withlacoochee comes in.',
hook='A closed highway bridge you can walk, beside a ghost town.',
accn='At the south end of the old road at Ellaville, off US 90 at the Madison and Suwannee county line. Open to people on foot and on bicycles.',
th=[30.38681,-83.17473],thn='state park lot at the north end of the old bridge',
links=[L('Abandoned Florida: Hillman Bridge','https://abandonedfl.com/hillman-bridge/'),L('Atlas Obscura','https://www.atlasobscura.com/places/hillman-bridge')],
builder='R. H. H. Blackwell Company',archw='Abandoned Florida names the R. H. H. Blackwell Company of East Aurora, New York',brick='no',stars='3'),

N('ellaville-ghost-town-florida','Ellaville ghost town','Ellaville','fl','town','ruins',30.38639,-83.17500,'area','public','walk','','1860s–1942',
'A sawmill town of about 1,000 people, all but vanished into the trees. George F. Drew started the mill in the mid 1860s and was governor of Florida from 1877 to 1881. The mill burned in 1898, the pine '
'ran out, and the post office closed in 1942. Drew’s mansion, with formal gardens and floors of matched oak, burned in 1970.',
look='A roadside marker, and a plain store building of 1928 by the old bridge. In the woods about half a mile northwest are brick foundations and steps of the mansion. '
'Ruins of the sawmill lie on the west bank of the Withlacoochee, close to where it meets the Suwannee.',
hook='A governor’s sawmill town, down to brick steps in the woods.',
accn='The pin is at the marker on old US 90. Whose land the mansion site and the mill ruins are on was not settled, so stay on the road and the Big Oak Trail unless a sign says otherwise.',
th=[30.38681,-83.17473],thn='parking for the Big Oak Trail',
links=[HM(19939,'Drew Mansion Site and Ellaville marker'),L('Abandoned Florida: the town of Ellaville','https://abandonedfl.com/the-town-of-ellaville/'),
L('Riverbend News: Ellaville','https://riverbendnews.org/?p=783'),W('Ellaville, Florida')],brick='?',stars='3'),

N('florida-manufacturing-steam-engine-madison','Florida Manufacturing Company steam engine','Madison','fl','industry','standing',30.46015,-83.41350,'site','public','drive','','1874–1919',
'A cotton gin engine of 500 horsepower, set up beside the street. It drove 65 gins at what its marker calls the largest plant in the world for sea island cotton, the '
'long-fibered kind used for thread and English broadcloth. The Florida Manufacturing Company began here in 1874, and the thread makers J. and P. Coats bought it in 1890. The boll weevil ended the cotton. '
'The engine worked until 1919, went to Taylor County to cut lumber, and came home as a gift.',
look='A big engine on a slab with a drive wheel of 16 feet. Its piston moved five feet at every stroke. One warehouse of the works is said to be left across the street.',
hook='An engine with a 16-foot wheel that once ran 65 cotton gins at a time.',
accn='On the west side of South Range Street (State Road 14), south of the middle of Madison. A recent satellite picture shows building work on the ground around it.',
links=[HM(17752,'Steam Engine marker'),HM(149433,'Florida Manufacturing Company marker')],brick='no',stars='3'),

N('first-baptist-church-1898-madison-fl','First Baptist Church, 1898 sanctuary','Madison','fl','worship','standing',30.46885,-83.41663,'exact','view','drive','','1898',
'A Queen Anne church, which is a rare thing in Florida. Its main room is eight-sided. The form gives the credit to Stephen Crockett, an English pastor '
'who served here when it was built. The whole church was moved on its block in 1956.',
look='Weatherboard walls with shingled panels, a tower at one corner, a half-octagon bay at another and a round one at a third. Large stained glass windows of three parts, with an arch in the middle, fill two of the gables. '
'Inside are curved pews of carved oak, a ceiling of longleaf pine and the original organ from St. Louis.',
accn='On the grounds of First Baptist Church in the middle of Madison. An active congregation: look from the street, and ask the church about seeing the inside.',
links=[REC('78000953'),FORM('e9accf38-3d2f-4016-ad3b-5f0be62934af')],builder='Stephen Crockett',archw='The National Register form names Stephen Crockett under builder or architect',brick='no',stars='3'),

# ---- Dixie County
N('putnam-lodge-cross-city','Putnam Lodge','Cross City','fl','hotel','standing',29.64108,-83.14198,'exact','open','drive','','1927–28',
'The hotel of a lumber company’s own town. The Putnam Lumber Company built it in 1927 and 1928 at Shamrock, where the company also had the houses, two schools, a store, a dairy '
'farm and two modern sawmills with hundreds of workers. It put up travelers on the old Dixie Highway and the company’s own guests. It was restored and opened again in 2014.',
look='A long lodge with green roofs in wide lawns. The lobby and dining room are lined all over in pecky cypress, a wood full of natural pits and pockets, painted with stenciled patterns. The old trees it came from are gone.',
hook='A lumber company’s lodge with a lobby of stenciled cypress.',
accn='At 15487 NW Highway 19, on US 19 at Cross City. It is a working hotel.',
hours='Hotel rooms by booking; it has a steakhouse, whose hours were not found.',
links=[HM(77791,'Putnam Lodge marker'),L('Putnam Lodge','https://putnamlodge.com'),L('Natural North Florida','https://www.naturalnorthflorida.com/blog/a-closer-look-at-cross-citys-historic-putnam-lodge/'),W('Putnam Lodge')],
builder='Putnam Lumber Company',archw='The state marker says the Putnam Lumber Company built it',brick='?',stars='3'),

N('city-of-hawkinsville-wreck-old-town','City of Hawkinsville steamboat wreck','Old Town','fl','water','ruins',29.60722,-82.97083,'site','boat','boat','','1896–1922',
'The last steamboat on the Suwannee lies where its captain left it. The sternwheeler was built in 1896 at Abbeville, Georgia, came to this river in 1900 and hauled lumber, and cedar for making pencils. '
'By local account it also helped build the railroad bridge just upstream, which took its trade away. The captain walked off on May 19, 1922, and the boat was left to sink slowly into the river.',
look='A hull 141 feet long, leaning over against the west bank in 3 to 20 feet of dark water. The engines, pumps and the iron and wooden parts of the paddlewheel are still in place, '
'with a bronze plaque in the boiler room. Buoys mark it. From the bank there is little to see.',
hook='The steamboat that helped build the bridge that put it out of business, sunk beside it.',
accn='About 100 yards south of the old railroad bridge, on the west bank. It is a state Underwater Archaeological Preserve, open to divers who come by boat. The water is dark and quick after rain. Touch and take nothing.',
apart='old-town-railroad-bridge-suwannee: the bridge is upstream and still stands, and this is the boat sunk below it',
links=[REC('01000533'),FORM('9afd8428-eea4-4f8d-838f-1421cbabf4f4')],brick='no',stars='3'),

N('old-town-railroad-bridge-suwannee','Old Town railroad bridge','Old Town','fl','rail','standing',29.60828,-82.97124,'exact','public','hike','','early 1900s',
'A railroad bridge of 1,335 feet over the Suwannee, now part of a state bicycle trail. The American Bridge Company made it with a span that turned to let steamboats by. The crew fitted a key into a '
'gear above the round pier and walked it round by hand, sometimes with horses or donkeys to help. No page read gives the year it was built.',
look='Long low trestle approaches and a steel swing span of 150 feet on a round pier, with a deck for walkers. The wreck of the steamboat City of Hawkinsville lies under water just downstream.',
hook='A swing bridge that was opened with a key and a donkey.',
accn='On the Nature Coast State Trail (paved, for feet, bicycles and horses) east of the trail’s Old Town trailhead; the trailhead’s exact spot was not checked. It joins Dixie and Gilchrist counties.',
links=[L('Nature Coast State Trail plan (PDF)','https://floridadep.gov/sites/default/files/Nature%20Coast%20Trail%20-%20Trail%20Chapter_1.pdf'),
L('Nature Coast State Trail: history','https://floridastateparks.org/parks-and-trails/nature-coast-state-trail/history')],
builder='American Bridge Company',archw='The state’s trail plan says the American Bridge Company designed and engineered it',brick='no',stars='3'),

N('old-town-school-dixie-county','Old Town School','Old Town','fl','school','standing',29.59044,-82.98109,'exact','open','drive','','1909–10',
'A country schoolhouse of 1909 made of bricks fired where it stands. It had two classrooms down and two up, and children were still being taught in it in 1999. It is called the oldest public building in Dixie County, '
'and the county historical society has its office, museum and library here.',
look='A tall brick block with a half story under the roof and a louvered dormer, which with the high windows was the only way to cool it. A long low auditorium of 1930 is joined to one side.',
accn='At 761 SE County Road 349 in Old Town. The museum’s days were not found: ask the Dixie County Historical Society before a special trip.',hours='?',
links=[HM(165868,'Old Town School marker'),L('Florida Historical Marker: Old Town School','https://markers.flheritage.com/home/details/156'),W('Old Town Elementary School (Old Town, Florida)')],
brick='?',stars='2'),

# ---- Taylor County
N('hampton-springs-hotel-ruins-perry','Hampton Springs Hotel ruins','Perry','fl','hotel','ruins',30.08150,-83.66294,'exact','public','walk','','1908–1954',
'What is left of a great sulphur spa in the pine woods. The hotel of 1908 had a covered pool, a casino, a ballroom, a dance pavilion, its own railroad depot and one of the first golf courses in this part of '
'Florida, and it shipped its water all over the country. Soldiers were lodged in it in the Second World War. Fire took it in 1954.',
look='Stone basins and foundations under the oaks: the spring pool by the creek, a round fountain on the path and the outline of a goldfish pond. In 2018 the county filled the pool with rock and broken cement, then '
'was made to undo it, and a fence now stands round it.',
hook='A round stone fountain and a sulphur pool, where a casino hotel used to be.',
accn='A free county park on Hampton Springs Road, about four miles southwest of Perry, off US 98. Open sunrise to sunset.',
th=[30.08143,-83.66095],thn='park parking lot, 200 yards east of the pool',
links=[HM(17720,'Hampton Springs Hotel marker'),L('Abandoned Florida: Hampton Springs Hotel','https://abandonedfl.com/hampton-springs-hotel'),
L('Islands, 2026','https://www.islands.com/2134652/florida-once-thriving-hampton-springs-hotel-wellness-anandoned-scenic-park'),W('Hampton Springs, Florida')],brick='?',stars='3'),

N('old-taylor-county-jail-perry-fl','Old Taylor County Jail','Perry','fl','jail','standing',30.12016,-83.58139,'exact','view','drive','','1912',
'In front, a handsome brick house; behind, a concrete jail with its own gallows. The sheriff’s family lived in the front rooms, and an upstairs door led from the bedrooms to the cells. John Henry Parker, elected at 27, '
'was sheriff here for eleven terms. Four people were hanged inside, two in 1912 and two in 1916. It was the jail until 1958 and then the county library.',
look='Red brick over reinforced concrete, two stories, with pale cast stone blocks at the corners and a stepped brick cornice. When it was surveyed in 1989 the trap door, steel gallery and holding cells were still there behind plywood.',
hook='A sheriff’s parlor in front and a trap-door gallows in back.',
accn='On North Washington Street at the 400 block, three blocks north of the courthouse. A law firm had it when last described. Look from the street.',
links=[REC('89000414'),FORM('c7a57cb8-0728-49df-8993-8bc3dde67590'),UNF(2814,'Former Taylor County Jail')],
arch='Benjamin Bosworth Smith',builder='Dobson and McKinnon',archw='The National Register form names Smith as architect and Dobson and McKinnon as contractors',brick='yes',bcol='red',stars='3'),

# ---- Courthouses left over from the state-wide work
N('franklin-county-courthouse-apalachicola','Franklin County Courthouse','Apalachicola','fl','gov','standing',29.72578,-84.98273,'exact','view','drive','','1939–40',
'A relief-work courthouse, built as a Works Progress Administration project in 1939 and 1940. It is the second courthouse in Apalachicola and part of the town’s National Register district, and it has been enlarged on the east side since.',
look='Two stories of buff brick with stone trim at the corners. A deep porch in the middle of the west front has two tall columns, which one description calls Doric. Interior not checked.',
accn='At 33 Market Street in the middle of town. A working courthouse: look from the street, or go in on business.',
links=[L('Courthouses.co: Franklin County','https://courthouses.co/?p=9533'),L('Courthouses of Florida','https://courthousesofflorida.com/?p=902'),UNF(5184,'Franklin County Courthouse')],
arch='Warren, Knight and Davis',builder='A. J. Honeycutt Company',archw='Courthouses.co names Warren, Knight and Davis of Birmingham and the A. J. Honeycutt Company',brick='no',bcol='buff',stars='2'),

N('putnam-county-courthouse-annex-palatka','East Florida Savings and Trust building (Courthouse Annex)','Palatka','fl','bank','standing',29.64669,-81.63210,'exact','view','drive','','1923–24',
'A small-town bank with a temple front, finished in 1924. The East Florida Savings and Trust Company was here, then the Palatka Atlantic National Bank, and later the county '
'took it over as an annex to the courthouse a block away.',
look='A two-story block on the corner with six big columns across the front, reaching to a flat heading at the top of the second story. The door is set back between them under a small pediment.',
accn='At 323 St. Johns Avenue, on the corner of South 4th Street. Seen from the sidewalk. What the county uses it for now was not checked.',
links=[L('Courthouses.co: Putnam County','https://courthouses.co/us-states/states-a-g/florida/punam-county/'),UNF(1931,'Putnam County Courthouse Annex')],brick='?',stars='2'),

N('yates-building-duval-courthouse-annex','Yates Building (Duval County Courthouse annex)','Jacksonville','fl','gov','standing',30.32664,-81.65463,'exact','open','drive','','1914',
'The surviving half of a lost courthouse. Jacksonville built a stone courthouse in 1902, after the fire of 1901, and added this annex behind it in 1914. The courthouse was pulled down and the annex stayed. '
'It was a bank from about 1960 to 1988, then became city offices, renamed for Claude Yates in 1989.',
look='The old front with its columns stands at the back of a small fountain court, between two newer wings with green roofs that hold the tax and property offices.',
accn='At 231 East Forsyth Street, downtown.',hours='City offices, Monday to Friday 8 a.m. to 5 p.m.',
links=[UNF(1860,'Former Duval County Courthouse Annex'),L('Jacksonville Daily Record: Duval County courthouses','https://www.jaxdailyrecord.com/article/duval-county-courthouse'),
L('Jacksonville Daily Record, 2009','https://www.jaxdailyrecord.com/news/2009/oct/08/duval-countys-fifth-courthouse/'),L('Downtown Jacksonville: Yates Building','https://dtjax.com/poi/yates-building/')],
brick='?',stars='2'),

N('old-district-courthouse-aguadilla','Old District Courthouse (Museo de Arte de Aguadilla)','Aguadilla','pr','gov','standing',18.42557,-67.15452,'exact','view','drive','','1925',
'A little Greek temple of a courthouse, designed by Rafael Carmoega, who also helped direct the building of Puerto Rico’s capitol. It served until the early 1970s, when a new judicial center went up next door, and the '
'upper floor became the Aguadilla Art Museum.',
look='Two stories of concrete with six Ionic columns set into the front, scrolls round the doors and windows, and the lamb of Puerto Rico’s arms on the parapet. The upper hall has an ornate ceiling of molded squares.',
accn='On Calle Progreso in the south part of the old town. Look from the street: whether the museum is open now was not confirmed.',
links=[REC('85000041'),FORM('f6ace2f5-9c8c-48cd-b4bf-6405ef05b4c1'),W('District Courthouse (Aguadilla, Puerto Rico)')],
arch='Rafael Carmoega',archw='The National Register form names Rafael Carmoega',brick='no',stars='2'),

N('humacao-district-courthouse','Humacao District Courthouse (Casa Alcaldía)','Humacao','pr','gov','standing',18.14959,-65.82408,'exact','view','drive','','1925',
'A courthouse of 1925 in the grand style that the island’s public works office gave its towns in those years, when Rafael Carmoega ran the buildings division. The court left in 1967 and the city hall moved in. A list of the '
'island’s historic places says it is now a museum of local art.',
look='Six fluted Ionic columns two stories high hold a pediment with the seal of Puerto Rico in colored terra cotta, between torches and garlands. Inside, the lobby has Doric pilasters under a frieze with an ornament the form calls triglyph-like, a terrazzo floor and a stair that divides in two.',
hook='Colored terra cotta torches over a temple front.',
accn='At Calle Dr. Vidal and Calle Antonio López, in the middle of town. Look from the street: opening days were not found.',
links=[REC('95000596'),FORM('1e7424a6-a8fa-4660-8cae-31e9c62a6129'),W('National Register of Historic Places listings in eastern Puerto Rico')],
arch='Rafael Carmoega; Fidel Sevillano',archw='The National Register form gives both names under architect or builder',
brick='no',stars='2'),
]

PIN_NOTES={
'drew-bridge-suwannee-river-mayo':'On the open swing span in the middle of the river, plain on the satellite picture.',
'hal-w-adams-bridge-mayo':'On the main span, plain on the satellite picture.',
'steamboat-madison-troy-spring':'In the spring run near the river, where the park says the wreck lies; the timbers themselves do not show on the satellite picture.',
'old-mayo-free-press-building':'On the small gabled building at the street address, just south of the old courthouse.',
'midway-fire-tower-lafayette-fl':'On the tower’s foot, which shows with its shadow on the satellite picture about 30 yards from the mapped point.',
'convict-spring-mayo':'On the curved wall round the pool, which shows on the satellite picture.',
'suwannee-springs-bathhouse-ruin':'On the walls at the river’s edge, at the mapped position, matched on the satellite picture.',
'suwannee-springs-bridge-live-oak':'On the steel span, plain on the satellite picture.',
'columbus-earthworks-suwannee-river-state-park':'In the middle of the ring of banks, which shows clearly on the bare-ground survey.',
'old-live-oak-city-hall':'On the building with the tower at the corner of Ohio Avenue and Haines Street.',
'hillman-bridge-ellaville':'On the bridge over the river, plain on the satellite picture.',
'florida-manufacturing-steam-engine-madison':'On a slab with machinery beside the marker’s position, seen on the satellite picture.',
'first-baptist-church-1898-madison-fl':'On the cross-gabled church on the southwest corner of the block, next to the newer buildings.',
'putnam-lodge-cross-city':'On the long green-roofed lodge at the street address.',
'old-town-railroad-bridge-suwannee':'On the middle of the bridge over the river, plain on the satellite picture.',
'old-town-school-dixie-county':'On the school at the corner, matched to the marker’s position.',
'hampton-springs-hotel-ruins-perry':'On the rectangular spring pool by the creek, plain on the satellite picture.',
'old-taylor-county-jail-perry-fl':'On the brick building three blocks north of the courthouse, matched to the form.',
'franklin-county-courthouse-apalachicola':'On the courthouse at the street address, matched on the satellite picture.',
'putnam-county-courthouse-annex-palatka':'On the corner building at the street address, matched on the satellite picture.',
'yates-building-duval-courthouse-annex':'On the block behind the fountain court, between the two green-roofed wings.',
'old-district-courthouse-aguadilla':'On the building at the National Register position, matched on the satellite picture.',
'humacao-district-courthouse':'On the building at the National Register position, matched on the satellite picture.',
'mayo-log-cabin':'No source marks which building in the park is the cabin; the pin is on a red-roofed building by the water tower.',
'mosely-mill-allen-mill-pond':'The pin is where the mapped spring run meets the river; the mill remains are not marked on any map read.',
'ellaville-ghost-town-florida':'The pin is at the roadside marker, not at the mansion site or the mill.',
'city-of-hawkinsville-wreck-old-town':'The position is the one in the National Register form; the wreck is under dark water and does not show from above.',
}
