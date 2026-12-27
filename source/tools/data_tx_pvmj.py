#!/usr/bin/env python3
# Calhoun County, Texas (Port Lavaca, Indianola, Magnolia Beach, Olivia, Port O'Connor, Seadrift and Matagorda Island), batch
# tx_pvmj, December 27, 2026. Sources: Texas Historical Commission marker and cemetery records, the 2023 county historic
# resources survey, the Historical Marker Database, SAH Archipedia, the National Register form for the La Salle Monument,
# Tiny Texas Jails, The Dolphin Talk, the Port Lavaca Wave, Texas Escapes, Waymarking, Texas Parks and Wildlife and others
# linked on each place. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def TH(n,t='Texas Historical Commission marker text'): return L(t,'https://atlas.thc.texas.gov/Details/%d'%n)
def HM(n,t='Historical Marker Database'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
SV=L('Calhoun County Historic Resources Survey, 2023','https://www.thc.texas.gov/public/upload/preserve/harvey/HarveySurvey/FINAL_July-2023/FINAL%20Calhoun%20County%20Historic%20Resources%20Survey%20Report_2023-07-14.pdf')

BATCH={'key':'tx_pvmj','label':'Texas: Calhoun County','added':'2026-12-27 08:48'}

PLACES=[
N('indianola-courthouse-ruins','Indianola courthouse ruins in the bay','Indianola','tx','gov','water',28.51930,-96.49628,'site','view','drive','','1850s, abandoned 1886',
'What is left of the second Calhoun County courthouse lies under Matagorda Bay. People sheltered in its shell concrete walls through the hurricanes that '
'destroyed Indianola in 1875 and 1886. The county seat moved away in 1887, and the spot where the courthouse stood is now under water.',
look='Open water most of the time. A visitor report says remains show at low tide about 50 yards offshore. On the bank stands a pink granite marker that '
'names Edward Beaumont as architect and says that precious lives were saved within its walls of shell concrete and lime. The marker gives 1859 for the courthouse, another account 1857. '
'The pin is on the shore by the marker, not on the ruins.',
hook='A county courthouse that can be seen only when the tide is out.',
accn='Look from the gravel pullout on South Ocean Drive, Indianola. The ruins are in the bay.',
links=[L('Waymarking: courthouse ruins','https://www.waymarking.com/waymarks/WM108Q0_Calhoun_County_Courthouse_Ruins_Indianola_TX'),
L('Texas Escapes: Indianola','https://texasescapes.com/TexasGhostTowns/IndianolaTexas/IndianolaTx.htm')],
conf='mixed',arch='Edward Beaumont',archw='The granite marker on the shore names Edward Beaumont as architect, with the date 1859.',
apart='indianola-ghost-town: the courthouse ruins offshore, one building; the other entry is the town site as a whole',
brick='no',stars='3'),

N('indianola-ghost-town','Indianola','Indianola','tx','town','traces',28.51867,-96.49678,'site','public','drive','','1844–1886',
'A busy seaport that was wiped out twice. German colonists landed here in 1844 and called it Karlshafen. By 1875 about 5,000 people lived here. A hurricane that September killed '
'150 to 300 of them, and another in August 1886, followed by fire, ended the town. Sources differ by a day or two on the dates of both storms.',
look='Hardly a trace of the old town. A state marker of 1936 stands at the end of a small loop by the bay. About 20 more markers tell the '
'story at a pullout on North Ocean Drive, a mile north of where Highway 316 meets the bay (28.5457, -96.5207). Concrete foundations are from Camp Indianola, an '
'artillery base of the 1930s and 1940s, not from the old town.',
accn='At the end of Highway 316, southeast of Port Lavaca. The marker pullouts are by the road. Keep off the lots and houses around them.',
links=[HM(120706),HM(193287,'Historical Marker Database: the North Ocean Drive markers'),TH(5057002642),TH(5057004938),
L('Yahoo News: Indianola lives on','https://www.yahoo.com/news/twice-wiped-hurricanes-indianola-lives-120113464.html'),
L('Texas Escapes: Indianola','https://texasescapes.com/TexasGhostTowns/IndianolaTexas/IndianolaTx.htm'),W('Indianola, Texas')],
conf='mixed',apart='indianola-courthouse-ruins: the town site as a whole; the other entry is one building, now offshore',
brick='?',stars='3'),

N('la-salle-monument-indianola','La Salle Monument','Indianola','tx','curio','standing',28.52736,-96.50864,'exact','public','drive','','1936–1939',
'A 22-foot monument of pink Texas granite to the French explorer La Salle, who landed near here in 1685. Texas put it up for the 1936 centennial and dedicated it in 1939. Raoul Josset '
'designed the sculpture, Hugo Lavaggi carved it and Donald S. Nelson was the architect.',
look='A 14-foot figure of La Salle on a granite block, alone on a grassy teardrop of land at the edge of the bay. The National Register form of 2018 found it in good condition.',
accn='Where Highway 316 ends at the bay. State owned, on a small plot with a gravel turnout.',
links=[L('National Register form','https://npgallery.nps.gov/GetAsset/04c1fbc3-79cc-44e0-b20a-2d652a41cd3c')],
arch='Donald S. Nelson',builder='Hugo Lavaggi',archw='The National Register form names Nelson as architect, Raoul Josset as sculptor and Lavaggi as carver.',
brick='no',stars='3'),

N('indianola-cemetery','Indianola Cemetery','Indianola','tx','burial','standing',28.51949,-96.50968,'site','public','drive','','1852 and later',
'The burying ground of a town that is no longer there. The earliest marked grave is that of a child, William Woodward, from 1852. Soldiers of both sides of the Civil War and people killed in the storms of 1875 and 1886 lie here. A '
'ground radar survey in March 2022 found many graves without a marker.',
look='Old stones a short way back from the bay. One is the mausoleum of Captain Thomas Mainland. The worn remains of an older La Salle statue, from before the granite one on the bay, are here too.',
accn='Front entrance on Orleans Avenue, off Highway 316. A state Historic Texas Cemetery, looked after with the help of the county historical commission.',
links=[TH(5057002643),HM(182610),L('Calhoun County Historical Commission: cemetery work','https://www.calhouncountyhc.org/Cemetery_Preservation.html'),
L('Texas Escapes: Indianola','https://texasescapes.com/TexasGhostTowns/IndianolaTexas/IndianolaTx.htm')],
brick='?',stars='3'),

N('old-town-cemetery-indianola','Old Town Cemetery (Cemetery on the Ridge)','Magnolia Beach','tx','burial','standing',28.54444,-96.52266,'site','public','drive','','1840s and later',
'One of three cemeteries that served the port of Indianola, on a ridge behind the beach. Settlers who came in the German immigration of the 1840s are buried here. The oldest marker is for James Chilton Allan, 1851. Angelina Eberly, the heroine of the Texas '
'Archives War, died in 1860. One marker text says she was buried in this cemetery and her stone is lost, another that the 1875 flood destroyed her burial place.',
look='A few old stones inside a bird sanctuary. Many others were lost to storms and vandals. A survey found 20 graves with no marker.',
accn='On Zimmerman Road, off Highway 316 at Magnolia Beach.',
links=[TH(5057003825),HM(208261),HM(120710,'Historical Marker Database: Angelina Eberly'),L('Old Town Cemetery','https://www.indianolatx.com/oldtowncemetery.html')],
conf='mixed',brick='?',stars='2'),

N('zimmerman-cemetery-calhoun','Zimmerman Cemetery','Indianola','tx','burial','standing',28.54463,-96.53342,'site','ask','drive','','1852 and later',
'A burying ground for Indianola and Magnolia Beach, named for the family of August Zimmerman. The oldest marked grave is that of Georchim Wedig, 1852. Two natives of Spain buried here, John Gonzales and Joseph Mendez, came to Indianola in 1858 as caretakers of a shipload of '
'camels for the US Army.',
look='Old graves in pasture country. Cattle broke some of the stones. The state marker stands about half a mile west of the graves, near Highway 316, and tells the story.',
hook='Two of the men buried here came to Texas to look after the Army\'s camels.',
accn='Off Margie Tewmey Road, east of Highway 316. On private land with a county right of way, and still in use. Read the marker by the road, and ask before going to the graves.',
links=[TH(5057005952),HM(120713)],
conf='mixed',brick='?',stars='2'),

N('beach-hotel-port-lavaca','Beach Hotel','Port Lavaca','tx','hotel','standing',28.61611,-96.62401,'exact','view','drive','','1904',
'A bayfront hotel built in 1904 by C. U. Yancy, a merchant and land agent, when excursion trains brought crowds from San Antonio. It was the tallest building in town, had about 33 rooms and charged $2.00 a day in 1910. It came through Hurricane Carla in 1961.',
look='Galleries on two floors around the corner of Main and Commerce, with a three-story tower under a hipped roof where they meet. It has been divided into apartments.',
accn='320 East Main Street at Commerce. Private homes inside: look from the street.',
links=[TH(5057000345),HM(181308),L('SAH Archipedia: Beach Hotel','https://sah-archipedia.org/node/47770'),L('The Dolphin Talk on the hotel','https://thedolphintalk.com/?p=8250'),SV],
builder='C. U. Yancy',archw='The state marker text says Yancy built it in 1904.',
brick='?',stars='3'),

N('port-lavaca-storefront-park','Roemer and Louwien storefronts','Port Lavaca','tx','shop','standing',28.61560,-96.62520,'site','public','drive','','1911',
'Two brick store buildings of 1911 of which only the fronts are left. In 1994 they were restored as the street face of a small park, Fay Bauer Sterling Main Street Park, laid out where the shops used to be. SAH Archipedia '
'gives the design tentatively to Jules Leffland.',
look='Two-story brick fronts with open air behind them. Number 227 was the Roemer Building and 223 the A. C. Louwien Building. Across the street, 216 to 220 East Main is a two-story block of about 1910 with '
'molded brick pediments.',
hook='Two brick store fronts with a park behind them instead of a store.',
accn='223 to 227 East Main Street, downtown. The fronts are on the sidewalk. Who owns the park was not found.',
links=[L('SAH Archipedia: the storefronts','https://sah-archipedia.org/node/47771'),L('SAH Archipedia: 216 to 220 East Main','https://sah-archipedia.org/node/47772')],
brick='?',stars='3'),

N('port-lavaca-main-street-theatre','Port Lavaca Main Street Theatre','Port Lavaca','tx','theatre','standing',28.61612,-96.62468,'site','open','drive','','1938',
'A 1938 Art Deco movie house by the architect Ernest L. Shult. SAH Archipedia says 1936. It closed in the early 1950s, was donated for a community theater in 1992 and opened again as a playhouse on September 29, 1994. The Port Lavaca Wave has '
'told how Black patrons once had to enter by side doors and sit on the second floor.',
look='A Main Street movie house with 263 seats and a balcony inside. Hurricane Harvey blew out the marquee in 2017 and the house was dark for years. The first full show in almost five years was announced for August 2025.',
accn='315 East Main Street. Inside only for shows and events: check with the theater first.',
hours='?',
links=[L('Cinema Treasures','https://cinematreasures.org/theaters/15268'),L('Port Lavaca Main Street: the theatre','https://plmainstreet.org/main-street-theatre'),
L('SAH Archipedia: downtown Port Lavaca','https://sah-archipedia.org/node/47770')],
conf='mixed',arch='Ernest L. Shult',archw='Cinema Treasures names Shult as architect.',
brick='?',stars='2'),

N('port-lavaca-depot','Southern Pacific depot','Port Lavaca','tx','rail','standing',28.61562,-96.62647,'site','view','drive','','railroad chartered 1850',
'The town depot on a line with a long history. The San Antonio and Mexican Gulf Railroad was chartered in 1850 to run inland from Lavaca Bay. Confederate troops destroyed its track in 1863. The Southern Pacific '
'bought the line in 1884 and ran beach excursions here until the 1930s.',
look='A long low depot beside the old right of way, with the state marker in front. A visitor in 2022 found it in the middle of a large renovation. The date of the depot itself was not found, and the result of the work was not checked.',
accn='110 North Virginia Street at Railroad Street. Look from the street.',
links=[TH(5057004518),HM(181220),L('Waymarking: the depot and marker, 2022','https://waymarking.com/waymarks/wm161DD_San_Antonio_Mexican_Gulf_Railroad'),SV],
brick='?',stars='2'),

N('navidad-hotel-port-lavaca','Navidad Hotel','Port Lavaca','tx','hotel','standing',28.61765,-96.62421,'exact','view','drive','','c.1905',
'A railroad hotel of about 1905, a short walk from the depot. The county survey of 2023 calls it modest by urban standards but grand for rural coastal Texas, and judged it eligible for the National Register.',
look='A square two-story building that stands by itself near the end of East Railroad Street. Its present use was not found.',
accn='429 East Railroad Street. Look from the street.',
links=[SV],
brick='?',stars='2'),

N('ranger-cemetery-port-lavaca','Ranger Cemetery','Port Lavaca','tx','burial','standing',28.62203,-96.62503,'site','public','drive','','1840–1941',
'The oldest cemetery in Port Lavaca. Its oldest known grave is that of Major H. Oram Watts, the customs collector at Linnville, killed in the Comanche raid of August 8, 1840. It was named after the burial in 1850 of Margaret Peyton Lytle, whose husband, James T. Lytle, was the '
'poet of the Texas Rangers. At least ten Federal soldiers who died in an epidemic lie here too.',
look='An old burying ground near the bay. The last burial was in 1941. A marker at the entrance tells of the Alsatian families that Henri Castro brought through this port.',
accn='Harbor Street between Broadway and Fulton. The state record lists it as public.',
links=[TH(5057004197),HM(181211,'Historical Marker Database: the Alsatian marker'),L('Waymarking: Ranger Cemetery','https://www.waymarking.com/waymarks/wm161DC')],
brick='?',stars='3'),

N('grace-episcopal-port-lavaca','Grace Episcopal Church and the wreck barrels','Port Lavaca','tx','worship','standing',28.61359,-96.62291,'exact','view','drive','','organized 1853; built by 1949',
'In September 1875 a storm sank a ship at Indianola that was loaded with wooden barrels of cement. The cement hardened, and later storms washed some of the barrels ashore. The parish gathered them for the foundation of its chapel of about 1888. A storm in 1945 destroyed that chapel, and the present '
'church, in the Spanish Colonial Revival style, replaced it by 1949.',
look='A church on a downtown corner, with an orange roof when seen from above. Cement barrels from the wreck are displayed behind it with their own marker. Interior not checked.',
hook='The old chapel stood on barrels of cement from an 1875 shipwreck.',
accn='213 East Austin Street. An active church: be respectful of services.',
links=[TH(5057001247),HM(181312),HM(181316,'Historical Marker Database: the barrels of cement'),SV],
brick='?',stars='3'),

N('linnville-marker','Linnville town marker','Port Lavaca','tx','town','marker',28.64782,-96.65253,'exact','public','drive','','1831–1840',
'An early Texas port that grew around a warehouse John Joseph Linn, a merchant of Victoria, set up in 1831. Comanche raiders destroyed it on August 8, 1840. After that '
'Port Lavaca took over as the port.',
look='A state marker of 1936 by the road. Nothing of the town is known to be visible. It stood about a mile to the northeast on a bluff over the bay.',
accn='On the shoulder of FM 1090 north of Port Lavaca, across from the Masonic lodge. The town site itself is hard to reach.',
links=[TH(5057003091),HM(75088)],
brick='no',stars='1'),

N('olivia-cemetery','Olivia Cemetery','Olivia','tx','burial','standing',28.64828,-96.45031,'site','public','drive','','1892 colony',
'The cemetery of a Swedish Lutheran colony founded in 1892 by the pastor Carl J. E. Haterius and named for Olivia Haterius, his wife. The oldest marked grave is that of Christina B. Cavallin, 1897. Twelve families came at first. The Eden Lutheran church building of 1910 was not traced.',
look='A country cemetery by the road. One state marker tells of the cemetery and another, on Highway 172 at the edge of Olivia, of the town. The cemetery one was reported damaged in 2019 and due to be replaced.',
accn='County Road 317, just south of Highway 172, at Olivia. Gravel lanes lead in from the road. Who runs it was not found.',
links=[TH(5057003856),TH(5057003855,'Texas Historical Commission: the town of Olivia'),HM(120735)],
brick='?',stars='2'),

N('port-oconnor-calaboose','Port O\'Connor calaboose','Port O\'Connor','tx','jail','standing',28.44618,-96.40942,'site','view','drive','','c.1909',
'A one-room lockup of about 1909, ten feet wide and twelve feet along each side. Local people say a deputy once locked up 22 men in it at the same time. It stood through Hurricane Carla, which destroyed much of the town in 1961.',
look='A box 8 feet 6 inches tall with a concrete floor and a single window. The door it was built with is gone. The aerial shows a tiny square roof against a larger yellow building at the spot.',
hook='Ten feet by twelve, and 22 men are said to have been locked in it at once.',
accn='On city property near the Precinct 5 barn, on South 6th Street just north of Main. Look from the street.',
links=[L('Tiny Texas Jails: Calhoun County','https://www.tinytexasjails.com/?p=4807'),SV],
conf='mixed',brick='?',stars='3'),

N('port-oconnor-cemetery','Port O\'Connor Cemetery','Port O\'Connor','tx','burial','standing',28.43486,-96.44533,'site','public','drive','','1913 and later',
'The cemetery of a coast town platted in 1910, with the first known burial in 1913. Families who kept the lighthouses are buried here. Some graves were moved from Saluria, an older settlement on Matagorda Island, because of erosion.',
look='Grave markers of marble, wood, granite, plastic and concrete, many of them decorated with ships, anchors, shells and driftwood. Hurricanes in 1919, 1942 and 1945 moved many of the markers.',
accn='West Monroe Avenue at Cemetery Road, where the state marker stands by the entrance, west of Port O\'Connor.',
links=[TH(5507017476),HM(182668)],
brick='?',stars='2'),

N('seadrift-calaboose','Seadrift calaboose','Seadrift','tx','jail','standing',28.41198,-96.71001,'site','view','drive','','c.1914',
'A one-room lockup of about 1914. A sign says it was the first and only jail built in Seadrift. It measures 11 feet by 14 feet 8 inches.',
look='A small box with two barred windows and faded murals on its walls. The two cells of wood and chicken wire are recent additions. The aerial shows one small building at the end of the street by the ball fields, taken to be the jail.',
accn='City property at the end of East Houston Avenue, by the entrance to the city park. Look from outside.',
links=[L('Tiny Texas Jails: Calhoun County','https://www.tinytexasjails.com/?p=4807'),SV],
conf='mixed',brick='?',stars='2'),

N('seadrift-depot','Seadrift depot','Seadrift','tx','rail','standing',28.41367,-96.71030,'exact','view','drive','','1906 or c.1910',
'A small-town depot of the St. Louis, Brownsville and Mexico Railway that left and came back. It was moved away and used as a house, lost its gable roof to Hurricane Carla in 1961, and was returned to a spot about 100 feet from where it began. '
'One marker dates it to about 1906. A local history says the line opened on March 1, 1910 and carried passengers only until June 28, 1919.',
look='A small depot with a hipped roof in place of the gable that Carla took. It has been fitted out as a museum and visitor center.',
accn='201 South Main Street. Opening times were not found, so count on seeing the outside.',
links=[HM(182689),L('The Dolphin Talk: the depot comes home','https://thedolphintalk.com/?p=3277'),L('The Dolphin Talk: the railroad at Seadrift','https://thedolphintalk.com/?p=232')],
conf='mixed',brick='?',stars='2'),

N('matagorda-island-air-force-base','Matagorda Island Air Force Base','Matagorda Island','tx','fort','ruins',28.32855,-96.46328,'area','boat','boat','','1942–1975',
'An abandoned bombing and gunnery base on a barrier island with no road to it. The Army built it in 1942, the Air Force took it up again in 1949 and it closed in 1975. Six concrete runways are still on the island, one of them 8,000 feet long.',
look='Concrete runways, hangar foundations and a few decaying buildings on a wild island where birdwatchers look for whooping cranes and falcons. The 1852 metal lighthouse stands toward the north end.',
hook='An Air Force base left to the birds, 11 miles by water from the nearest town.',
accn='By boat or kayak only, about 11 miles by water from Port O\'Connor. The island is shared by the state and the US Fish and Wildlife Service, and Texas Parks and Wildlife runs public use. No motor vehicles. Day use needs no permit, and hiking and biking stop while public hunts are on. '
'There is no drinking water: bring all you need. Stay out of the buildings, and leave metal detectors at home, since they are not allowed.',
links=[L('Texas Parks and Wildlife: Matagorda Island','https://tpwd.texas.gov/huntwild/hunt/wma/find_a_wma/list/?id=48'),
L('Texas Parks and Wildlife Magazine, May 2025','https://tpwmagazine.com/archive/2025/may/backcountry/'),
L('Abandoned and Little-Known Airfields','https://airfields-freeman.com/TX/Airfields_TX_Corpus_NE.htm'),W('Matagorda Island')],
brick='?',stars='4'),

N('fort-esperanza','Fort Esperanza','Matagorda Island','tx','fort','traces',28.38750,-96.40100,'area','boat','boat','','1861–1864',
'A Confederate fort begun in December 1861 or in 1862, to keep Union boats from coming up the channel. Its garrison left on November 29, 1863, and Union troops held it until the next year. A storm in 1868 took the east walls and the rest had '
'washed away by 1878.',
look='Very little, and sources disagree on how much. Texas Parks and Wildlife Magazine wrote in 2025 that the walls are gone but the trenches the soldiers used still zigzag across the marshy ground. Another source puts the site of the fort itself under water. Its exact place was not '
'found, so the pin marks the general area at the east end of the island.',
accn='By boat only from Port O\'Connor. Part of the ground belongs to the Aransas National Wildlife Refuge and may be closed: ask Texas Parks and Wildlife before going. No motor vehicles, no drinking water, no digging or metal detecting.',
links=[L('Texas Parks and Wildlife Magazine, May 2025','https://tpwmagazine.com/archive/2025/may/backcountry/'),L('FortWiki: Fort Esperanza','https://fortwiki.com/Fort_Esperanza'),
L('Texas Parks and Wildlife: Matagorda Island','https://tpwd.texas.gov/huntwild/hunt/wma/find_a_wma/list/?id=48')],
conf='mixed',brick='?',stars='2'),
]

PIN_NOTES={
'indianola-courthouse-ruins':'On the shore pullout beside the granite marker, from a visitor\'s position checked on the aerial. The ruins are about 50 yards out in the water and do not show on it.',
'indianola-ghost-town':'On the 1936 state marker at the end of its loop, seen on the aerial.',
'la-salle-monument-indianola':'On the statue in the middle of its teardrop of land, seen on the aerial.',
'indianola-cemetery':'OpenStreetMap cemetery, checked on the aerial.',
'old-town-cemetery-indianola':'OpenStreetMap cemetery, checked on the aerial.',
'zimmerman-cemetery-calhoun':'OpenStreetMap cemetery. The state marker is about half a mile west, at 28.5435, -96.5442.',
'beach-hotel-port-lavaca':'On the corner building at Main and Commerce, seen on the aerial.',
'port-lavaca-storefront-park':'By street number along East Main, set on the aerial. The fronts cannot be told apart from above.',
'port-lavaca-main-street-theatre':'By street number on the 300 block of East Main, set on the aerial.',
'port-lavaca-depot':'On the long gray roof beside the old railroad at Virginia Street, seen on the aerial.',
'navidad-hotel-port-lavaca':'Street address, on the building seen there on the aerial.',
'ranger-cemetery-port-lavaca':'OpenStreetMap cemetery, checked on the aerial.',
'grace-episcopal-port-lavaca':'Street address, on the church seen on the aerial.',
'linnville-marker':'The marker\'s position from the Historical Marker Database.',
'olivia-cemetery':'OpenStreetMap cemetery, checked on the aerial.',
'port-oconnor-calaboose':'On a small square roof by the county yard at 6th and Main that fits the measured size of the jail. The aerial cannot prove that it is the one.',
'port-oconnor-cemetery':'OpenStreetMap cemetery, checked on the aerial.',
'seadrift-calaboose':'On a small building at the end of Houston Avenue by the ball fields that fits the size and description. The aerial cannot prove that it is the one.',
'seadrift-depot':'On the depot at 201 South Main, seen on the aerial.',
'matagorda-island-air-force-base':'On the big concrete apron near the boat basin, seen on the aerial. The runways run out about a mile and a half from there.',
'fort-esperanza':'A rough position from a source that itself calls it inaccurate. The aerial shows a sandbar and shallow water there.',
}
