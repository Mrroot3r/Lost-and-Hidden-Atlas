#!/usr/bin/env python3
# Phillips County, Arkansas (Helena-West Helena, Marvell, Elaine, Lake View, Lexa, Poplar Grove), batch ar_bhup, December 27, 2026.
# Sources: National Register forms, the Arkansas Historic Preservation Program's walking tour scripts, the Encyclopedia of
# Arkansas, Phillips Community College, Delta Cultural Center, Helena Museum, Diocese of Little Rock and Arkansas State Parks
# pages. Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')
CHERRY_TOUR=L('Arkansas Historic Preservation Program walking tour of Cherry Street, 2013 (PDF)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/cherry-street-hd-helena-tour-script-20138ea1956b-e2c8-458d-99ac-309067b5bbed.pdf?sfvrsn=10c41dad_5')
COLUMBIA_TOUR=L('Arkansas Historic Preservation Program walking tour of Columbia Street, 2018 (PDF)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/helena-walking-tour_april_20180f881822-4725-4295-8114-47d6a23b6a74.pdf?sfvrsn=20481583_5')

BATCH={'key':'ar_bhup','label':'Arkansas: Phillips County','added':'2026-12-27 19:29'}

PLACES=[
N('pillow-thompson-house-helena','Pillow-Thompson House','Helena','ar','mansion','standing',34.52954,-90.59210,'exact','open','walk','','1896',
'Jerome B. Pillow built this Queen Anne house; Phillips Community College, which runs it, dates it to 1896 and says it is one of several '
'Helena homes designed by George Barber. The National Register form for the surrounding Beech Street district gives 1893 instead. The '
'house went to the college\'s foundation in 1992 and opened to the public in June 1997.',
look='A two-story frame house crowded with towers, turrets and dormers under a slate roof with metal finials, corbeled brick chimneys, a '
'brick foundation, a porch of spindle work wrapping around it and a wrought iron fence with gates.',
accn='718 Perry Street. Free, Wednesday to Saturday 10 a.m. to 4 p.m.; closed Easter, July 4, Thanksgiving, Christmas and New Year\'s Day. '
'The first floor is handicapped accessible.',
hours='Wed–Sat 10–4',
links=[L('Phillips Community College: Pillow-Thompson House','https://pccua.edu/pillow-thompson-house'),FORM('a6032b90-4caf-4b90-bd25-504f3da4efe1','Pillow-Thompson House')],
brick='some',arch='George F. Barber',archw='Phillips Community College, which runs the house, says George Barber designed it',conf='mixed',stars='4'),

N('james-c-tappan-house-helena','James C. Tappan House','Helena','ar','mansion','standing',34.52983,-90.59392,'exact','view','walk','','1858',
'J. C. Tappan bought a partly built frame here from Robert Maloney in October 1858 and finished the house. Tappan went on to command the '
'13th Arkansas Infantry and became a Confederate general, and Federal officers, William T. Sherman among them, used the house at times '
'during the war.',
look='A two-story Greek Revival house with a two-story porch on square paneled columns under a pediment, urn-shaped balusters on both '
'floors and a bracketed cornice. The Register form describes an original brick kitchen at the back.',
accn='717 Poplar Street. A private house: look from the street.',
links=[FORM('c00ecf4a-2d47-4b2e-83e3-2004f73f69fb','James C. Tappan House')],
brick='some',stars='2'),

N('moore-hornor-house-helena','Moore-Hornor House','Helena','ar','house','standing',34.52569,-90.59285,'exact','view','walk','','1859',
'A red brick house of 1859, also called the Arthur Thompson House. It stood in the line of fire at the Battle of Helena on July 4, 1863, '
'and came through. It is now one of the Delta Cultural Center\'s buildings.',
look='Two stories of red brick, five bays wide, with part of the front stepping forward, a mix of Greek Revival and Italianate, and a '
'wrought iron fence.',
accn='323 Beech Street. The Delta Cultural Center says it is being renovated; when open it is free, and tours are by appointment. Until '
'then look from the street.',
name2='Arthur Thompson House',
links=[L('Delta Cultural Center: venues','https://arkansasheritage.com/delta-cultural-center/about/venues'),FORM('1716dcd8-c585-4bbe-8ae0-b45b7e5ff589','Moore-Hornor House')],
brick='yes',bcol='red',stars='2'),

N('allin-house-helena','Allin House','Helena','ar','house','standing',34.52755,-90.59153,'exact','view','walk','','c.1856',
'A brick house built about 1856, a date the National Register form works out from tax records. From 1874 it belonged to Henderson B. '
'Robinson, a Black county assessor and then sheriff during Reconstruction; Robinson\'s widow sold it in 1889, and the Allin family had it '
'from 1907.',
look='A two-story brick house of five bays with a two-story front porch whose six posts carry curved wooden arches, under a bracketed '
'cornice. Tall windows with louvered shutters run down to the floor.',
accn='515 Columbia Street. A private house: look from the street.',
links=[NR('73000383')],
brick='yes',bcol='red',stars='2'),

N('helena-museum-of-phillips-county','Helena Museum of Phillips County','Helena','ar','library','standing',34.52865,-90.58874,'exact','open','walk','','1891, 1930',
'The Women\'s Library Association put up this library in 1891; the contractors were Raenhart and Simon. A museum wing designed by Andrew '
'Pomeroy Coolidge was finished in 1930. The National Register form calls it the oldest public building in Helena.',
look='The old library with its mansard roof, painted when the Register form was written, and inside the museum wing a large room with a '
'balcony.',
accn='623 Pecan Street. Free. Open Monday, Tuesday and Thursday to Saturday, 10 a.m. to 4 p.m.',
hours='Mon–Tue, Thu–Sat 10–4',
links=[L('Helena Museum of Phillips County','http://www.helenamuseum.com/'),EOA('helena-museum-of-phillips-county-7532','Helena Museum'),FORM('5dbcc9f1-5d44-4fb8-b83c-f001179b0c9b','Helena Library and Museum')],
brick='no',bcol='painted',arch='Andrew Pomeroy Coolidge',archw='Encyclopedia of Arkansas: Coolidge designed the museum wing',stars='3'),

N('richard-l-kitchens-legion-hut-helena','American Legion Hut, Post 41','Helena','ar','lodge','standing',34.52784,-90.58803,'exact','view','walk','','1922',
'The first log American Legion hut in Arkansas. The cypress logs came from Robert Gordon\'s farm, Legionnaire H. H. Walters designed it, '
'and E. T. Walker supervised the building. The cornerstone was laid on July 4, 1922, and the hut was finished that year.',
look='A cypress log lodge with porch posts on square-cut stone bases and a stone fireplace inside; a rear addition dates from 1949. A '
'military aircraft is displayed beside it.',
accn='409 Porter Street. A veterans\' post: look from the street.',
name2='Richard L. Kitchens Post No. 41',
links=[FORM('4f325301-ecdc-4e7a-b2a1-1401bc7c2245','American Legion Hut')],
brick='no',arch='H. H. Walters',builder='E. T. Walker',archw='National Register form: designed by H. H. Walters; E. T. Walker supervised the work',stars='3'),

N('st-marys-catholic-church-helena','St. Mary\'s Catholic Church','Helena','ar','worship','standing',34.52292,-90.59201,'exact','open','walk','','1935–1936',
'Built in 1935 and 1936 and designed by Charles Eames with Robert T. Walsh, years before Eames became famous for furniture. It is Late '
'Gothic Revival. The stained glass is by Emil Frei, the Madonna and Child by Caroline Risque Janis and the murals '
'behind the altar by Charles Quest.',
look='A brick church with a steeple covered in diamond-shaped copper shingles and a tile mosaic over the door. The cornerstone reads '
'MCMXXXV.',
accn='123 Columbia Street. A working parish: Mass Sunday at 10 a.m.; Tuesday, Wednesday and Friday at 8 a.m.; Thursday at noon.',
hours='Mass Sun 10; Tue, Wed, Fri 8 am; Thu noon',
links=[L('Diocese of Little Rock: St. Mary Church, Helena','https://dolr.org/parishes/st-mary-church-helena'),FORM('167a3009-0fd7-449f-9318-631a671a47fa','St. Mary\'s Catholic Church'),COLUMBIA_TOUR],
brick='yes',bcol='red',arch='Charles Eames; Robert T. Walsh',archw='National Register form: designed by Charles Eames and Robert T. Walsh',
stone='MCMXXXV',stonew='National Register form: the cornerstone carries it',stars='3'),

N('beth-el-heritage-hall-helena','Beth El Heritage Hall (Temple Beth El)','Helena','ar','synagogue','standing',34.52936,-90.58818,'exact','view','walk','','1913–1916',
'The second temple of Helena\'s Jewish community, given to the Delta Cultural Center in the 2000s and reopened after repairs as a hall for '
'lectures and concerts. Sources disagree on the year: the Register form for the Perry Street district says about 1913, the state '
'tourism page 1915 and the Delta Cultural Center 1916.',
look='A Classical Revival front like a Greek temple, in gray brick. Inside is a stained glass dome.',
accn='406 Perry Street. Used for events: look from the street unless something is on.',
links=[L('Arkansas Tourism: Beth El Heritage Hall','https://www.arkansas.com/helena-west-helena/landmarks/beth-el-heritage-hall'),L('Delta Cultural Center: venues','https://arkansasheritage.com/delta-cultural-center/about/venues'),FORM('bccf5117-50e8-4b11-9721-fdfb798053c0','Perry Street Historic District')],
brick='no',conf='mixed',stars='3'),

N('old-helena-high-school-ar','Old Helena High School','Helena','ar','school','standing',34.52098,-90.59209,'exact','view','walk','','1912',
'A Classical Revival high school finished in 1912 on the site of Thomas Hindman\'s house. It served as a junior high from the 1950s, '
'closed in the 1970s and fell into disrepair; in 2013 it was made into apartments for older people, keeping none of the old interior.',
look='A large brick school with terra cotta detail round the entrance and round windows.',
accn='Columbia Street. Now Helena Heights apartments: look from the street.',
links=[COLUMBIA_TOUR],
brick='?',stars='2'),

N('almer-store-helena','Almer Store','Helena','ar','shop','standing',34.53124,-90.59103,'exact','view','walk','','1870s',
'Ulrich Almer and his wife, immigrants from Switzerland, came down the Mississippi on a flatboat and built this little store out of its '
'wood in the 1870s. They used it for their milk and cheese business, and it later served as a neighborhood grocery.',
look='A one-story store about 20 by 27 feet, of cypress planks set between grooved posts, with a cypress shingle roof and a porch on '
'slender posts with brackets. Trees hide it from the air, so check what you can see from the street.',
accn='824 Columbia Street. Private: look from the street.',
links=[NR('74000488','National Register record')],
brick='no',builder='Ulrich Almer',archw='National Register record and form: Almer built it from the flatboat\'s wood',stars='3'),

N('cherry-street-helena','Cherry Street, downtown Helena','Helena','ar','town','standing',34.52640,-90.58650,'area','public','walk','','c.1880–1945',
'Helena\'s business moved to Cherry Street about 1880, and much of what was built then and after still lines it. The state\'s 2013 walking '
'tour also lists many empty lots and fires, so some of what it names may since have gone. The radio show King Biscuit Time has been '
'broadcast from Helena since 1941.',
look='At 509 an Italianate building of about 1880; at 306 glazed green brick with bay windows, about 1890; at 309 Romanesque arches of the '
'late 1890s; at 325 a Spanish Revival front with a Goddess of Liberty, made for Montgomery Ward about 1930; at 401 to 405 a pressed '
'metal front with columns; the Malco Theater of 1944 at 424 with its marquee; the Paramount (Jewell) Theater at 507; and the Cleburne '
'Hotel of 1905 at 530.',
accn='A city street: walk the public sidewalks. The buildings belong to many owners, and the Delta Cultural Center runs some of them.',
links=[CHERRY_TOUR,FORM('84015f86-2f9b-4aea-8463-cb1b45dc3ead','Cherry Street Historic District')],
brick='some',bcol='mixed',stars='3'),

N('maple-hill-cemetery-helena','Maple Hill and Confederate Cemetery','Helena','ar','burial','standing',34.54290,-90.59010,'site','public','walk','','1865, 1892',
'Maple Hill was founded in 1865 on the east side of Crowley\'s Ridge, laid out in terraces with views toward the Mississippi. The Helena '
'Confederate Cemetery sits in its southwest corner, with a 15-foot marble shaft topped by a flaming urn for General Patrick Cleburne, '
'unveiled in 1891, and a soldier on a granite shaft dedicated on Decoration Day 1892.',
look='Victorian monuments on the terraces, the Pillow Memorial Gates of 1914 with "MAPLE HILL CEMETERY 1865" in iron across them, and the '
'two Confederate monuments among the trees.',
accn='North of downtown off Holly Street. The Register forms list the Confederate section as public property and the cemetery around it as privately owned. Visit in daylight and stay on the drives.',
links=[FORM('ff78e8a5-c977-481a-87f8-0c48c20d35bf','Maple Hill Cemetery'),FORM('375744fe-5ef7-4405-a045-3b328e207bbc','Confederate Cemetery')],
brick='?',stars='3'),

N('helena-national-guard-armory','Helena National Guard Armory','Helena','ar','fort','standing',34.53111,-90.58896,'exact','view','walk','','1937',
'An Art Deco armory put up by the Works Progress Administration. Its foundation was in by December 1936, the steel roof trusses went up in '
'January 1937, and it was expected to be done that June.',
look='A front with two towers, four pilasters and a roofline in a pointed arch between two low wings, in dark red and buff brick.',
accn='511 Miller Street. Look from the street.',
links=[FORM('ad8ef43d-8874-4e32-a670-889b66148c76','Helena National Guard Armory')],
brick='yes',bcol='red',builder='Works Progress Administration',archw='National Register form: built by the WPA',stars='2'),

N('helena-aero-tech-hangars','Helena Aero Tech hangars','West Helena','ar','industry','standing',34.57110,-90.67215,'exact','view','walk','','1941',
'Helena Aero Tech opened on October 4, 1941, to give Army pilots their first flying lessons, and 3,985 students graduated before it closed '
'in 1944. The field was named for two local officers, Jerome Pillow Thompson and Jack Stewart Robbins. It is still a public airport.',
look='The school\'s hangars, listed on the National Register in 2021, standing in a row at Thompson-Robbins Airfield.',
accn='Thompson-Robbins Airfield, West Helena. A working airport: look from the road and public areas, and do not go onto the apron or '
'runways.',
links=[EOA('thompson-robbins-air-field-5762','Thompson-Robbins Air Field'),NR('100006577')],
brick='?',stars='2'),

N('phillips-county-penal-farm-ruins','Phillips County Penal Farm ruins','Poplar Grove','ar','jail','ruins',34.55030,-90.80311,'exact','view','walk','','c.1937',
'The county\'s prison farm, built about 1937 by the Works Progress Administration and long since abandoned. The National Register form '
'found it heavily overgrown, with the second floor of the main jail apparently lost to fire.',
look='A two-story concrete main jail with empty windows and a half-round concrete porch roof, two concrete block jail buildings and a '
'concrete water tower.',
accn='County Road 353 near Poplar Grove. Look from the road: the buildings are unsafe and the ground may be private.',
links=[FORM('62172c4b-4ce2-41e2-8fc0-0f00832d4342','Phillips County Penal Farm')],
brick='no',builder='Works Progress Administration',archw='National Register form: built by the WPA',stars='3'),

N('lee-grocery-store-elaine','Lee Grocery Store','Elaine','ar','shop','standing',34.30819,-90.85174,'exact','view','walk','','c.1915',
'A store probably built about 1915; it shows in photographs of the Elaine Massacre of 1919. The Lees, a Chinese American family of grocers, '
'ran it from the early 1950s until 2010. The Elaine Legacy Center owns it; the Encyclopedia of Arkansas reports that restoration stalled, '
'with a lawsuit filed in 2024 over a roof, and that the floor had partly fallen in.',
look='A one-story wedge-shaped store with its door set back at the corner behind an iron column, and faded painted signs and a mural on the '
'east side.',
accn='100 Main Street. Closed: look from the sidewalk.',
links=[EOA('lee-grocery-store-15113','Lee Grocery Store')],
brick='?',stars='2'),

N('lakeview-cotton-gin-ruins','Lake View cooperative gin ruins','Lake View','ar','industry','ruins',34.41727,-90.80150,'site','view','walk','','1938',
'Lake View began as a New Deal resettlement project for Black farm families: announced in 1935, opened in January 1938 and dedicated that '
'November, with 91 farms, a school, a church and this cooperative cotton gin. It was the first such project in the country set up '
'specifically for Black farmers. The National Register form describes the gin as a ruin.',
look='The long roofless shell of the gin, near where the cooperative store and office stood.',
accn='Market Street near Highway 44, Lake View. Look from the road. The homes of the project are private.',
links=[EOA('lakeview-resettlement-project-historic-district-15371','Lakeview Resettlement Project'),FORM('7d4b122f-6b65-413b-aa12-b508275a66cc','Lakeview Resettlement Project')],
brick='?',stars='2'),

N('louisiana-purchase-survey-monument','Louisiana Purchase survey monument','Blackton','ar','curio','standing',34.64568,-91.05204,'exact','public','walk','','1926',
'On November 10, 1815, surveyors set the starting point from which the lands of the Louisiana Purchase were measured off. The spot was '
'found again by its witness trees in 1921, and in 1926 the Daughters of the American Revolution dedicated a granite marker on it, deep in '
'a headwater swamp. The marker was raised and reset, and the walk reopened in 2021.',
look='A granite stone about 6 feet tall standing in the swamp at the end of a 950-foot boardwalk, a National Recreation Trail since 1981. '
'It usually stands in water.',
accn='Louisiana Purchase State Park, at the end of Highway 362. Free; open all year, 6 a.m. to 9 p.m.',
hours='Daily 6 am–9 pm',
links=[L('Arkansas State Parks: Louisiana Purchase State Park','https://www.arkansasstateparks.com/parks/louisiana-purchase-state-park'),EOA('louisiana-purchase-historic-state-park-1237','Louisiana Purchase Historic State Park')],
th=[34.64571,-91.05395],thn='Parking at the end of Highway 362, start of the boardwalk',
brick='no',stars='3'),

N('first-baptist-church-marvell','First Baptist Church, Marvell','Marvell','ar','worship','standing',34.55712,-90.91226,'exact','view','walk','','1925',
'The congregation formed in 1877, and this is its second building, put up in 1925. The National Register form says it is the only '
'Collegiate Gothic building in Marvell.',
look='A brick church with two square crenelated towers of unequal height and a large pointed-arch stained glass window between them.',
accn='Pine and Carruth streets. A church: look from the street.',
links=[FORM('e7d5491b-023b-4f33-83fb-04dcaf676795','First Baptist Church')],
brick='yes',bcol='red',stars='2'),

N('richardson-turner-house-lexa','Richardson-Turner House','Lexa','ar','house','standing',34.57657,-90.76667,'exact','view','walk','','c.1894',
'A Queen Anne farmhouse of about 1894, with its attic enlarged in the late 1930s. Its central barn section is as old as the house.',
look='A keyhole entry with rounded side windows, heavy turned spindle columns on the front porch and four gabled bays covered in fancy '
'shingle work, with cotton fields around.',
accn='1496 Highway 1 North, Lexa. A private home: look from the highway.',
links=[FORM('5652675f-98df-4bad-8c4f-a718f636dc21','Richardson-Turner House')],
brick='no',stars='2'),
]

PIN_NOTES={
'pillow-thompson-house-helena':'Pin on the house at 718 Perry Street, seen on a 2025 aerial picture.',
'james-c-tappan-house-helena':'Pin on the house at 717 Poplar Street, seen on a 2025 aerial picture.',
'moore-hornor-house-helena':'Pin on the house at 323 Beech Street, seen on a 2025 aerial picture.',
'allin-house-helena':'Pin on the house at 515 Columbia Street, seen on a 2025 aerial picture.',
'helena-museum-of-phillips-county':'Pin on the building at 623 Pecan Street, seen on a 2025 aerial picture.',
'richard-l-kitchens-legion-hut-helena':'Pin on the hut at 409 Porter Street, seen on a 2025 aerial picture.',
'st-marys-catholic-church-helena':'Pin on the church, seen on a 2025 aerial picture.',
'beth-el-heritage-hall-helena':'Pin on the building at 406 Perry Street, seen on a 2025 aerial picture.',
'old-helena-high-school-ar':'Pin on the school building, now apartments, seen on a 2025 aerial picture.',
'almer-store-helena':'Pin on a small building at 824 Columbia Street, seen on leaf-off aerial pictures of 2023 and 2025; trees hide it in summer.',
'cherry-street-helena':'Pin in the middle of the old business blocks on Cherry Street.',
'maple-hill-cemetery-helena':'Pin among the graves of Maple Hill; the Confederate section is in the southwest corner under trees.',
'helena-national-guard-armory':'Pin on the armory at 511 Miller Street, seen on a 2025 aerial picture.',
'helena-aero-tech-hangars':'Pin on the middle one of the hangars, seen on a 2025 aerial picture.',
'phillips-county-penal-farm-ruins':'Pin on the main jail building, seen on a 2025 aerial picture.',
'lee-grocery-store-elaine':'Pin on the wedge-shaped building at 100 Main Street, seen on a 2025 aerial picture.',
'lakeview-cotton-gin-ruins':'Pin on a long roofless structure by Market Street, seen on a 2025 aerial picture.',
'louisiana-purchase-survey-monument':'Pin on the monument as mapped in OpenStreetMap; the swamp canopy hides it from the air.',
'first-baptist-church-marvell':'Pin on the church, seen on a 2025 aerial picture.',
'richardson-turner-house-lexa':'Pin on the house, seen on a 2025 aerial picture; the Register coordinate falls in a field and was not used.',
}
