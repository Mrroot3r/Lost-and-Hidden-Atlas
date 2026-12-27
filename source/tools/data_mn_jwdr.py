#!/usr/bin/env python3
# Koochiching County, Minnesota (International Falls, Ranier, Rainy Lake and the back country south of them), batch mn_jwdr,
# December 27, 2026. Sources: National Register forms and records, the National Park Service and Voyageurs Conservancy pages,
# MNopedia, SAH Archipedia, the Ernest Oberholtzer Foundation, the Rainy Lake visitor bureau, the county museum's walking
# tours, the Coast Guard's bridge notice, the state's 2010 fire tower worksheet and the lookout registers.
# Every pin was looked at on Esri satellite pictures; no state aerial is wired in for Minnesota.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(u): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+u)
def TOUR(n,t): return L('Koochiching County walking tour: '+t,'https://stqry.app/projects/1674/tour/%d/preview'%n)
def RL(s,t): return L('Rainy Lake visitor bureau: '+t,'https://rainylake.org/thing-to-do/%s/'%s)
TW=L('Minnesota DNR Forestry: fire tower worksheet, July 2010 (PDF)','https://www.tower.kjackson.us/PDF/FinalWorkingFireTowersJuly2010.pdf')
TF=L('Forest Fire Lookout Association: Minnesota','https://firelookout.org/lookouts/us/mn/mn-st/')
VOY=L('Voyageurs Conservancy: destinations','https://www.voyageurs.org/destinations')
DIST=FORM('02141324-9b19-4766-a45e-f48fc2f1cfcf')

BATCH={'key':'mn_jwdr','label':'Minnesota: Koochiching County','added':'2026-12-27 14:31'}

PLACES=[
N('mallard-island-oberholtzer-rainy-lake','Mallard Island: the Oberholtzer islands','Ranier','mn','house','standing',48.61968,-93.20482,'exact','ask','boat','','1920s–1940',
'Ernest Oberholtzer, who spent his life arguing for the wild border lakes, built himself a tiny village on a sliver of rock in Rainy '
'Lake. From about 1922 to 1940 he filled Mallard Island with odd little houses, most of them put up by the local craftsman Emil Johnson, '
'and he brought two old houseboats ashore to live in as well. He bought Crow and Hawk islands on either side in 1950. The National '
'Register form (1999) counts nine historic buildings on the three islands.',
look='A long narrow island crowded with small houses, no two alike. The Bird House stacks its rooms one on top of another. Cedarbark House is a '
'houseboat set ashore in 1926, and the Kitchen Boat was a floating lumber camp cookhouse. The Big House has a great room, a '
'fieldstone fireplace and split cedar log walls with the bark still on. The form says about 11,000 of his books were in the houses and his '
'coat still hung on its peg.',
accn='About seven miles east of Ranier, reached only by boat. Owned by the Ernest Oberholtzer Foundation, which takes small groups for '
'week-long stays in summer, by application and for a fee, and has volunteer weeks. Its pages mention no day visits: look from the '
'water and do not land without an invitation.',
links=[FORM('ee0dbcf3-38d7-45eb-85c2-61e96b9b56e3'),L('Ernest Oberholtzer Foundation: summer programs','https://eober.org/mallard-island/generalsummerprograms/'),
L('Ernest Oberholtzer Foundation: Mallard Island booklet (PDF)','https://eober.org/wp-content/uploads/2024/03/FINAL-Mallard-Island-booklet-2024-web.pdf')],
arch='Ernest C. Oberholtzer',builder='Emil Johnson',
archw='The National Register form: designed by Oberholtzer and built largely by Emil Johnson to his instructions.',
brick='some',bcol='red',stars='4'),

N('bramble-russian-orthodox-church','Sts. Peter and Paul Russian Orthodox Church','Bramble','mn','worship','standing',47.90644,-93.16673,'exact','view','drive','','1915–1918',
'An onion-domed church alone among the fields and woods of a place called Bramble. Homesteaders from the Carpathians and Russia formed a '
'congregation in 1910 and built it between 1915 and 1918 on land given by one of them. It never had a priest of its own and was never '
'consecrated. It closed in 1932, and neighbors of several churches joined to repair it in 1968. It was restored again in 2010 and '
'2011, and in 2018.',
look='A small white frame church with a square entrance tower. The tower carries a double onion dome of bent sheet metal, and the windows are pointed. '
'Inside, benches run along the walls, and the screen of icons was made in 1926 by Alex Terebenetz (the form spells it Tarabenez).',
accn='In Bramble, on Highway 65 (the National Register form of 1982 calls the road Highway 6). A local family cares for it, and a '
'service is held now and then. Look from the road; no opening times were found.',
links=[FORM('78b3a6bb-20a2-485c-88ec-e3d997c8c308'),L('MNopedia: St. Peter and St. Paul Russian Orthodox Church, Bramble','https://www.mnhs.org/mnopedia/search/index/structure/st.-peter-and-st.-paul-russian-orthodox-church-bramble')],
brick='no',stars='4'),

N('little-american-mine-rainy-lake','Little American Mine','Island View','mn','mine','ruins',48.60236,-93.16834,'exact','boat','boat','','1893–1897',
'A gold mine on an island of about three acres, and the start of the Rainy Lake gold rush. George Davis found gold here in 1893 and sold out to businessmen from '
'Duluth, who began digging in 1894. It shut around the end of 1897, and later tries came to nothing. '
'The Voyageurs Conservancy calls it the only gold mine in Minnesota known to have produced a profit. The sources disagree on '
'how deep the shaft goes: about 100 feet or 210.',
look='A vertical shaft lined with timber and a second opening partly full of water. Old machinery, a big '
'metal wheel and waste rock lie about, with signs along the path.',
accn='National Park Service land in Voyageurs National Park, open to all with a boat. It is about two miles by water from the Rainy Lake '
'Visitor Center. A dock on the northwest side leads to a crushed gravel path, a quarter mile round trip. Pets are not allowed on '
'it. Keep out of the mine openings.',
links=[L('National Park Service: Visit Little American Island','https://www.nps.gov/thingstodo/visit-little-american-island.htm'),VOY,FORM('d4232cb1-832a-47e8-a465-52f8dd2d43c7'),DIST],
brick='?',stars='3',conf='mixed',th=[48.58496,-93.16308],thn='Rainy Lake Visitor Center parking and boat ramp'),

N('rainy-lake-city-ghost-town','Rainy Lake City','Island View','mn','town','traces',48.59784,-93.15073,'site','boat','boat','','1894–1901',
'The boom town of the Rainy Lake gold rush. It was incorporated in 1894 with the stamp mill that crushed ore from the Little '
'American Mine, and it soon had a bank, a school, a newspaper, hotels and saloons. By 1901 it was a ghost town. Some of its '
'buildings were moved across to what is now International Falls.',
look='A grassy line where a street ran, a dock, and two old buildings that came after the boom, one of them log. Visitors describe the log one as a 1920s '
'"blind pig", an illegal bar of Prohibition days; the Voyageurs Conservancy calls the building seen from the water a saloon built before 1910.',
accn='National Park Service land in Voyageurs National Park, on the roadless Kabetogama Peninsula. People paddle or motor over from the boat '
'ramp at the Rainy Lake Visitor Center. There are no services. Leave everything where it lies.',
links=[VOY,L('National Parks Traveler: Rainy Lake City','https://nationalparkstraveler.org/node/15959'),L('Quetico Superior Wilderness News: Paddling past Rainy Lake','https://queticosuperior.org/paddling-past-rainy-lake/'),DIST],
brick='?',stars='3',conf='mixed',th=[48.58496,-93.16308],thn='Rainy Lake Visitor Center parking and boat ramp'),

N('bushyhead-mine-tunnel-rainy-lake','Bushyhead Mine tunnel','Island View','mn','mine','traces',48.60632,-93.11785,'site','boat','boat','','1890s',
'One of the few gold rush diggings on Rainy Lake that lasted more than two years. The miners followed a vein of quartz straight '
'into the side of an island, just above the water.',
look='A square dark opening about six feet by four in the rock of the south shore of Bushyhead Island, seen from a boat.',
accn='Inside Voyageurs National Park, about eight miles by boat from the Rainy Lake Visitor Center. The visitor bureau '
'calls it an undeveloped historic site, so expect no dock or path. Look from the water and stay out of the tunnel.',
links=[RL('bushyhead-mine-tunnel','Bushyhead Mine tunnel'),DIST],
brick='?',stars='3',th=[48.58496,-93.16308],thn='Rainy Lake Visitor Center parking and boat ramp'),

N('ranier-lift-bridge-rainy-river','Ranier lift bridge','Ranier','mn','rail','standing',48.61488,-93.3531,'site','view','walk','','1907–1908',
'The railroad crosses into Canada here on a bridge that opens by rocking up and backward. It was built in 1907 and 1908 for the Canadian Northern '
'line with the Scherzer Rolling Lift Bridge Company of Chicago, and the first train crossed at the end of April 1908. In 2019 '
'more than 20 trains a day still used it.',
look='A steel truss on nine concrete piers across the mouth of the Rainy River. The moving span has triangles of steel braced by '
'uprights. It lifts to let boats through.',
accn='A working railroad and a border crossing: never walk on it. Look from the public shore in Ranier. In 2025 the Coast Guard gave notice '
'of a plan by the railroad to replace the moving span, so the old one may go.',
links=[L('MNopedia: Ranier Railroad Bridge','https://www.mnhs.org/mnopedia/search/index/structure/ranier-railroad-bridge'),RL('cantilever-bridge','the lift bridge'),
L('US Coast Guard public notice, 2025 (PDF)','https://navcen.uscg.gov/sites/default/files/pdf/bridges/publicNotices/D09_PN02-25_CanadianNationalRRBridge_KoochichingCounty_MN.pdf')],
builder='Scherzer Rolling Lift Bridge Company',archw='MNopedia: built by the Canadian Northern with the Scherzer Rolling Lift Bridge Company of Chicago.',
brick='?',stars='3'),

N('finstad-auto-marine-shop-ranier','Finstad\'s Auto-Marine Shop','Ranier','mn','industry','standing',48.61581,-93.34736,'site','view','walk','','1911',
'A boat works of 1911 with its belt-driven machine shop still in place. Jim Dionne built it. George Finstad came to work for him in '
'1922, bought the business with his brother in 1924, and his family kept it going until 1992. It looked after the wooden '
'yachts of the rich families who summered on Rainy Lake.',
look='A plain gabled building of concrete block between an alley and the bay, with a wide double door for boats. A track beside it let a rolling platform haul boats '
'out of the water. The shop is below and the owner\'s rooms are above.',
accn='3475 Finstad Lane. Private property. One architecture guide says it opens for tours, but no times were found, so look from the lane.',
links=[FORM('619a3f70-b05a-4ff0-897b-4f3eec10c9b2'),L('MNopedia: Finstad\'s Auto-Marine Shop, Ranier','https://www.mnhs.org/mnopedia/search/index/structure/finstad-s-auto-marine-shop-ranier'),
L('SAH Archipedia: Finstad\'s Auto-Marine Shop','https://sah-archipedia.org/node/15595')],
builder='Jim Dionne',archw='The National Register form: constructed by Jim Dionne in 1911.',brick='no',stars='3'),

N('ranier-community-building','Ranier Community Building','Ranier','mn','gov','standing',48.61329,-93.34907,'exact','view','walk','','1939',
'A whole town government under one small roof. The Works Progress Administration built it in 1939 to hold the city hall, the fire engine, the jail '
'and a hall with a stage. Nearly 400 people came to the dedication that October, and the hall has seen weddings, dances and town meetings since.',
look='A low white stucco building over concrete block, shaped roughly like a cross. The jail has kept its iron bars and two cells, although the '
'city crew now uses the room for storage.',
accn='2099 Spruce Street. A working city building: see the outside from the street. No times for going in were found.',
links=[FORM('c488f19a-f5ef-4c7c-bbff-1e4a81b7f023'),RL('ranier-community-building','Ranier Community Building')],
arch='Thomas J. Shefchik',builder='Works Progress Administration',
archw='The National Register form names Thomas J. Shefchik of Duluth as architect and the WPA as builder.',
brick='no',stars='2',th=[48.61321,-93.34949],thn='parking lot behind the building'),

N('ranier-railroad-village','Ranier old railroad village','Ranier','mn','town','standing',48.61498,-93.34842,'site','public','walk','','1907–1913',
'A border village platted in 1907, when the railroad came through on its way to the bridge into Canada. Saloons and hotels crowded in '
'and people called it Little Chicago. A streetcar once ran from here to International Falls.',
look='A few short streets by the lake with several early fronts: the American State Bank of 1913, the Bergstrom and Mallory hardware store and '
'the Pioneer Hotel, both of about 1908, the Erickson stores of 1907 and the railroad depot. The county tour has 22 stops.',
accn='Public city streets and sidewalks. The buildings are private or businesses. Long trains block the crossing at times.',
links=[TOUR(53013,'Ranier'),FORM('c488f19a-f5ef-4c7c-bbff-1e4a81b7f023')],
brick='?',stars='2'),

N('backus-community-center-international-falls','Alexander Baker School and Backus Junior High','International Falls','mn','school','standing',48.60113,-93.4136,'exact','view','walk','','1912–1914; 1936–1937',
'Two schools a generation apart, joined into one building. The classical Alexander Baker School was built in 1912 and 1913 and opened in January 1914. '
'The Art Deco junior high beside it, named for the paper mill owner Edward W. Backus, was added in 1936 and 1937 with federal money. '
'Pupils left in 1991, and local people bought it in 2002 to run as a community center.',
look='Dark brown brick on both halves. When the new school was built, its board could not agree on a color and in the end chose brick to match the old one. Mosaics of Native '
'American life by an unknown maker are set in the Baker School, and the junior high has a large theater.',
accn='900 Fifth Street. A community center with a theater and apartments. The outside shows from the street; opening times were not found.',
links=[FORM('8f4f282d-b213-4782-9db5-50ce7a2be78a'),L('Minnesota Legacy grant page','https://www.legacy.mn.gov/node/10012341')],
arch='Bell, Tyrie & Chapman; Nairne W. Fisher',builder='Gray Construction Company',
archw='The National Register form: Bell, Tyrie and Chapman designed the 1914 school, built by Gray Construction of Watertown, South Dakota; Nairne Fisher designed the 1936 school.',
brick='no',bcol='dark',stars='3'),

N('bronco-stadium-relief-international-falls','Bronco Stadium relief','International Falls','mn','curio','standing',48.6004,-93.41875,'exact','view','walk','','1940–1942',
'A huge concrete carving of athletes on the wall of a high school stadium. The Minneapolis sculptor Evelyn Raymond began it in 1940 for the '
'Federal Art Project, and it was put in place in January 1942.',
look='Seven larger than life athletes, each at a different sport, in a relief about 12 feet high and 18 feet wide on the back of the grandstand.',
accn='1263 Third Street, at the school sports field. Look from the street, and not during school hours or events unless you are there for them.',
links=[L('Living New Deal: Bronco Sports Stadium relief','https://livingnewdeal.org/sites/bronco-sports-stadium-relief-international-falls-mn/'),
L('MNopedia: Evelyn Raymond','https://www.mnhs.org/mnopedia/search/index/person/raymond-leona-evelyn-1908-1998')],
brick='?',stars='3'),

N('international-falls-post-office-mural','International Falls Post Office and logging fresco','International Falls','mn','post','standing',48.60191,-93.40549,'exact','open','walk','','1937',
'The post office of 1937, a federal relief project, has a true fresco inside, painted into the plaster itself. Lucia Wiley made "Early Logging at '
'Koochiching Falls" the same year.',
look='The painting is 12 feet by 8. The Smithsonian has the artist\'s small study for it, which shows a group of men and cattle at the logging in a snowy river landscape.',
accn='400 Fourth Street, at Fourth Avenue. A working post office: see the fresco when the lobby is open.',
links=[L('Early Logging mural','https://muralist.org/early-logging-mural.html'),L('Smithsonian American Art Museum: study for the mural','https://americanart.si.edu/node/36304'),TOUR(53011,'downtown International Falls')],
hours='?',brick='?',stars='3'),

N('st-thomas-aquinas-church-international-falls','St. Thomas Aquinas Church','International Falls','mn','worship','standing',48.60143,-93.41256,'exact','view','walk','','1916',
'A Catholic church finished in 1916, built partly with stone taken from the bed of the Rainy River while the dam was going up.',
look='A long church with a small tower rising from the roof at one end, close to the old Backus school.',
accn='810 Fifth Street. A parish church: see the outside from the street. Check service times with the parish.',
links=[TOUR(53012,'neighborhoods')],
brick='?',stars='2'),

N('downtown-international-falls','Downtown International Falls','International Falls','mn','town','standing',48.6028,-93.4071,'site','public','walk','','c.1910–1914',
'The old business streets of a paper mill town on the Canadian border. It was called Koochiching at first, and some of its earliest '
'buildings were hauled over from Rainy Lake City when the gold rush failed.',
look='The county tour points out the Oveson brick building of 1911, the Empress Theatre building of 1912, the Rauscher building of 1913, the '
'Viking Theatre and Masonic building of 1914 and the International State Bank of 1910. It also has the Iltis building, moved from Rainy Lake '
'City. Many fronts have been altered.',
accn='Public sidewalks and street parking. The buildings are businesses.',
links=[TOUR(53011,'downtown International Falls')],
brick='?',stars='2'),

N('smokey-bear-statue-international-falls','Smokey Bear statue','International Falls','mn','curio','standing',48.60305,-93.40863,'exact','public','walk','','c.1953',
'A Smokey Bear 26 feet tall, designed by Norman Anderson for the Keep Minnesota Green Committee. One source says it went up in 1953, and the county tour says '
'1954. It was called the largest Smokey anywhere until South Dakota put up a taller one in 2021. The bear who warns about fires was himself set '
'on fire in September 1970, and was repaired.',
look='Smokey in his ranger hat and blue jeans, shovel in hand, with a bear cub on each side. The town used to dress him up for the seasons and stopped in 2021. The '
'county tour gives his weight as 82 tons, while Atlas Obscura says he is fiberglass.',
accn='Smokey Bear Park, on Third Street downtown. Public park.',
links=[L('Wildfire Today: the largest Smokey Bear statue','https://wildfiretoday.com/2014/11/05/largest-smokey-bear-statue/'),TOUR(53011,'downtown International Falls'),
L('Atlas Obscura: Smokey Bear Park','https://www.atlasobscura.com/places/smokey-bear-park')],
arch='Norman Anderson',archw='The county walking tour names Norman Anderson as designer.',
brick='no',stars='3',conf='mixed'),

N('francis-white-homestead-forsythe','Francis White homestead and Forsythe Post Office','Littlefork','mn','house','standing',48.42567,-93.56859,'exact','view','drive','','c.1901',
'A log homestead on the Little Fork River that doubled as a post office. Francis White claimed the land in 1900, and mail was handled here '
'from 1904 to 1922 under the name Forsythe, his first wife Elizabeth\'s family name. A tall pole at the end of the house is said to have been a '
'signal to people on the river.',
look='A log house with dovetailed corners and a tall dormer faced in diamond-cut shingles. The National Register form of 1982 found it '
'empty and in need of work. The satellite picture shows a building with a metal roof at the spot; what state it is in now is not known.',
accn='Private farm land off Highway 71, on the north bank of the Little Fork River. The building stands in a field about 100 yards east of the highway, so look from the roadside.',
links=[FORM('fcb8dc37-043a-493c-b9fa-14b1618ed252')],
brick='?',stars='2',conf='mixed'),

N('williams-township-school-county-road-89','Williams Township School','Williams Township','mn','school','standing',48.70414,-94.40784,'exact','view','drive','','1909',
'A one-room school of 1909 that closed in 1928 and became the township hall. The National Register form says it is likely the only one left '
'whole in the county.',
look='A small white clapboard building with a metal roof, among trees beside a gravel road. The form describes the original blackboards and the big jacketed '
'stove still inside.',
accn='740 County Road 89, in the far northwest corner of the county. Township property: look from the road unless a meeting is on.',
links=[FORM('5ba2a017-97fc-4d09-aeb0-da7f5e270a50')],
brick='?',stars='2'),

N('big-falls-railroad-bridge-big-fork-river','Big Falls railroad bridge','Big Falls','mn','rail','standing',48.1953,-93.7977,'exact','public','walk','','early 1900s',
'The old railroad bridge over the Big Fork River, a little way from the falls that named the town. It was repaired in 2011 and 2012 and now '
'carries the Blue Ox State Trail.',
look='Two spans of overhead steel truss on piers in a broad dark river, with a deck for the trail.',
accn='Part of the Blue Ox State Trail, a state trail open to the public. A gravel lane reaches the south end; no parking place is on record here.',
links=[L('Minnesota Legacy grant page: Big Falls bridge','https://www.legacy.mn.gov/node/3866')],
brick='?',stars='2'),

N('birchdale-fire-tower','Birchdale Fire Tower','Birchdale','mn','tower','standing',48.62688,-94.08072,'site','view','drive','','1928',
'A fire tower close beside the highway instead of up on a hill. The Minnesota Forest Service put it up in 1928. In '
'2010 the state noted that it should be kept, and that it could be fenced and restored.',
look='An 81-foot steel tower with an outside ladder, among trees a few steps south of the road.',
accn='On the south side of Highway 11 at Birchdale, in the care of the state forestry division. Look from the roadside; do not climb.',
links=[TW,TF],
builder='Minnesota Forest Service',archw='The Minnesota DNR worksheet of 2010 names the Minnesota Forest Service, 1928.',
brick='no',stars='2'),

N('loman-fire-tower','Loman Fire Tower','Loman','mn','tower','standing',48.51283,-93.77955,'site','view','drive','','1927',
'A ladder tower of 1927 that once stood in the yard of a state forestry office. The ranger\'s house and garage went with it.',
look='An 80-foot steel tower beside a clearing just north of the highway.',
accn='On Highway 11 near Loman. Private land now: look from the highway.',
links=[L('National Historic Lookout Register: Loman Fire Tower','http://nhlr.org/lookouts/us/mn/loman-fire-tower/'),TF],
brick='no',stars='2'),

N('black-bay-fire-tower','Black Bay Fire Tower','Island View','mn','tower','standing',48.59925,-93.17366,'site','view','drive','','1939',
'The Civilian Conservation Corps built this tower in 1939 to watch over Rainy Lake and the roadless peninsula across the narrows. It stands on '
'the ridge at the very end of Highway 11.',
look='A 100-foot steel tower with a stairway inside the frame. It rises from the trees north of the road.',
accn='The state\'s 2010 list puts the tower in the care of its forestry division and says it is inside Voyageurs National Park, but the public land map does not '
'show park land at the spot. Until that is settled, look from Highway 11 and the water.',
links=[TW,TF],
builder='Civilian Conservation Corps',archw='The Minnesota DNR worksheet of 2010: built by the CCC in 1939.',
brick='no',stars='2',conf='mixed'),
]

PIN_NOTES={
'mallard-island-oberholtzer-rainy-lake':'The middle of the group of mapped buildings on Mallard, the narrow island between Crow and Hawk.',
'bramble-russian-orthodox-church':'On the church roof seen on the satellite picture.',
'little-american-mine-rainy-lake':'On Little American Island; the National Register position agrees.',
'rainy-lake-city-ghost-town':'On a small reddish roof in the trees, with a path down to a dock and a grassy clearing beside it. It fits the descriptions and lies about a mile east of the Little American Mine, as the National Register form says.',
'bushyhead-mine-tunnel-rainy-lake':'On the south shore of Bushyhead Island. The opening itself could not be made out from above.',
'ranier-lift-bridge-rainy-river':'On the bridge near the American shore; the satellite picture is too dark to tell which span lifts.',
'finstad-auto-marine-shop-ranier':'The street address point, on a long gabled roof between the lane and the bay. A green-roofed building stands next to it on the west.',
'ranier-community-building':'On the building\'s roof.',
'ranier-railroad-village':'At the street crossing beside the railroad, in the middle of the old village.',
'backus-community-center-international-falls':'On the roof of the joined school buildings.',
'bronco-stadium-relief-international-falls':'On the grandstand seen on the satellite picture.',
'international-falls-post-office-mural':'On the roof of the building at the corner of Fourth Street and Fourth Avenue.',
'st-thomas-aquinas-church-international-falls':'On the church roof, by the tower.',
'downtown-international-falls':'In the middle of the business blocks on Third Street.',
'smokey-bear-statue-international-falls':'On the round paved spot at the end of the park path.',
'francis-white-homestead-forsythe':'On a gray-roofed building on the river bluff that matches the grid position on the National Register form. The position in the Register\'s own list is wrong.',
'williams-township-school-county-road-89':'On the small roof just east of the road, at the address given.',
'big-falls-railroad-bridge-big-fork-river':'On the bridge, seen clearly over the river.',
'birchdale-fire-tower':'Position from the National Historic Lookout Register; pale footings or steel show in the trees at the pin.',
'loman-fire-tower':'Position from the National Historic Lookout Register, at the edge of a clearing north of the highway. The tower itself could not be told from the trees on the satellite picture.',
'black-bay-fire-tower':'Position from the National Historic Lookout Register, in a clearing on the ridge with a small shed and what looks like steel lattice. A map of 1969 marks a lookout tower here too.',
}
