#!/usr/bin/env python3
# Luce County, Michigan (Newberry, McMillan, Dollarville, Helmer, the Lake Superior shore and the Upper Falls), batch mi_nlzg,
# December 27, 2026. Sources: The Newberry News history pieces, SAH Archipedia, the state historical marker files, Northern Michigan
# University's heritage pages, the U.S. Coast Guard history office, the U.S. Life-Saving Service Heritage Association, Grand Marais
# visitor pages, Michigan Railroads, the Michigan DNR, the Tahquamenon Logging Museum and Wikipedia. Every pin was looked at on Esri
# satellite pictures; three were placed with 1968 and 1973 USGS maps beside them.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NN(s,t): return L('The Newberry News: '+t,'https://mynewberrynews.com/'+s+'/')
def RR(s,t): return L('Michigan Railroads: '+t,'https://casite-773312.cloudaccess.net/stations-locations/112-luce-county-48/'+s)
NMU=L('Northern Michigan University: Luce County heritage sites','https://upheritage.nmu.edu/luce')

BATCH={'key':'mi_nlzg','label':'Michigan: Luce County','added':'2026-12-27 15:34'}

PLACES=[
N('luce-county-sheriffs-house-jail-newberry','Luce County Sheriff\'s House and Jail (Luce County Historical Museum)','Newberry','mi','jail','standing',46.35242,-85.51533,'exact','open','drive','','1894',
'A Queen Anne sheriff\'s house of 1894 with the county jail built onto it, on a site given by the Peninsular Land Company. It served for more '
'than seventy years. The matching Victorian courthouse of 1890 was torn down in 1975, and the county historical society saved the jail from '
'the same end and opened it as a museum in 1976.',
look='Rough-hewn brown and red sandstone, pressed brick and shingles, with horseshoe and round arches, recessed doorways and a corner tower '
'under a bell-shaped roof (the tower was restored about 2000). Inside are the sheriff\'s kitchen, dining room and bedrooms, the cell '
'block and one original cell. A fountain with a crane, moved from the lost courthouse, stands in the yard behind a wrought-iron fence.',
accn='411 West Harrie Street, beside the present county building. Run by the Luce County Historical Society. Two visitor guides give '
'Wednesday to Friday, 1 to 4 p.m., from late June to Labor Day, or by appointment. Check with the society before a special trip. '
'The outside can be seen from the street at any time.',
hours='?',
links=[L('SAH Archipedia: Luce County Historical Museum','https://sah-archipedia.org/node/15066'),L('State historical marker file (PDF)','https://www.dnr.state.mi.us/PUBLICATIONS/PDFS/ArcGISOnline/StoryMaps/mhc_historical_markers/pdfs/MHC481975014.pdf'),L('Northern Michigan History: jail and sheriff\'s residence','https://northernmichiganhistory.com/luce-county-jail-and-sheriffs-residence/'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/82002848'),L('Explore M-123: visiting the museum','https://explorem123.com/luce-county-historical-museum/'),NMU],
arch='Lovejoy and DeMar',archw='SAH Archipedia, the National Register record and the state marker file all name Lovejoy and DeMar of Marquette.',
brick='?',stars='4'),

N('falls-hotel-newberry','Falls Hotel (Newberry Hotel)','Newberry','mi','hotel','standing',46.35477,-85.50957,'exact','open','walk','','1914–1915',
'A brick hotel built on quicksand. When the McLeod House burned in 1914, just as the lumber trade was fading, the Houghton contractor '
'Herman Gundlach drove railroad ties under the footings to hold up its replacement. It was turned into a hospital '
'in the influenza epidemic of 1918 and took the name Falls Hotel in 1946.',
look='Three stories of brick on the corner, the only building of that height in the village according to the university\'s heritage page. The lobby, '
'reading room and dining room were finished in oak, with twelve-foot ceilings.',
accn='301 Newberry Avenue (M-123), at the corner. The heritage page lists the hotel, restaurant and lounge as open all year, but that '
'page has no date and nothing newer was found: check before counting on a room. The front can be seen from the sidewalk.',
hours='?',
links=[L('SAH Archipedia: Falls Hotel','https://sah-archipedia.org/buildings/MI-01-LC2'),NMU,NN('community/evolution-of-medical-care-and-hospitals-in-newberry','hospitals in Newberry')],
builder='Herman Gundlach',archw='SAH Archipedia names the contractor, Herman Gundlach of Houghton. No architect is named.',
brick='?',stars='3'),

N('newberry-state-bank-opera-house','Newberry State Bank and Opera House','Newberry','mi','bank','standing',46.35404,-85.51029,'exact','view','walk','','1890–1891',
'A bank with an opera house on top. It was planned at 30 by 80 feet and grew to 52 by 80 while it was going up, for $15,000. The hall upstairs '
'seated 500 for operas, vaudeville, minstrel shows and dances, and Newberry\'s first high school graduation in June 1895; it closed before 1920. The bank stayed until 1969.',
look='A red brick Romanesque Revival corner block trimmed with sandstone. The newspaper reported in December 2022 that a new owner '
'had begun repairs and uncovered the brick inside; the iron vault, a tin ceiling and the twenty-foot-high upper story were still there.',
accn='318 Newberry Avenue, at West Truman Boulevard. Private: look from the sidewalk. The repairs may still be under way.',
links=[NN('features/new-life-for-the-old-bank-building','new life for the old bank building'),NN('community/live-entertainment-popular-in-early-newberry','live entertainment in early Newberry'),NMU],
brick='yes',bcol='red',stars='3'),

N('newberry-news-building','Newberry News Building (first Methodist church)','Newberry','mi','worship','standing',46.35426,-85.51020,'exact','view','walk','','1883',
'One of the oldest buildings in the village, put up in 1883, a year after Newberry was founded, and used by the Methodists until they built '
'elsewhere in 1890. It then held a cigar factory, a dry goods store, the post office, a bakery, a tin shop and spare '
'schoolrooms. The Newberry News moved in in 1906 and was still published here when the paper told the story.',
look='A small building with a false front. Look in the front window for the Linotype typesetting machine installed there in 1918, which set the '
'newspaper until 1971. The paper says the hardwood floors and wainscoting are original.',
accn='316 Newberry Avenue, next to the old bank. A working newspaper office: look from the sidewalk.',
links=[NN('features/newberry-news-building-was-the-original-methodist-church','its building was the original Methodist church')],
brick='?',stars='3'),

N('newberry-community-building','McMillan Township Community Building','Newberry','mi','civic','standing',46.35358,-85.50939,'exact','view','walk','','1920',
'A veterans\' memorial and township hall that cost $100,000. Brick work began in May 1920 and it was finished that December. Fire gutted it on '
'May 22, 1926. The outer walls were judged sound, and a new interior went up inside them and was dedicated again in February 1927.',
look='A large brick hall on the corner, with the date 1920 on the north and west walls. The auditorium, which held 1,000 people, is '
'used as a gym.',
accn='405 Newberry Avenue, at the corner of Truman Boulevard. Still the township\'s headquarters: look from the street, or go in on township business.',
links=[NN('features/newberry-community-building-turns-100','the Community Building turns 100')],
builder='Marshal N. Hunt',archw='The Newberry News names Marshal N. Hunt of Sault Ste. Marie for the first construction and the Foster Construction Company of Milwaukee for the rebuilding.',
brick='?',stars='2'),

N('newberry-depot','Newberry Depot (Duluth, South Shore and Atlantic)','Newberry','mi','rail','standing',46.35663,-85.50922,'exact','view','walk','stations','1907–1908',
'The railroad\'s small station, begun in October 1907 after the wooden depot on the site burned in the early hours of May 10 that year, and opened in 1908. '
'The last passenger train, a single Budd car, called in January 1958. Freight trains still pass.',
look='A low building of about 20 by 60 feet under a red hipped roof, beside the main track. Sources disagree on the walls: the newspaper says cement '
'block, and the railroad history site says red sandstone on a stone foundation and calls that rare for a small station here.',
accn='Just east of Newberry Avenue at the north edge of the village. The newspaper says it is used for offices and storage. The line is '
'active: look from the street and stay off the tracks.',
links=[NN('community/when-newberrys-train-depot-burned','when the train depot burned'),RR('1296-newberry-mi','Newberry')],
conf='mixed',brick='no',stars='2'),

N('tahqua-land-theatre-newberry','Tahqua-Land Theatre (State Theater)','Newberry','mi','theatre','standing',46.35557,-85.51031,'exact','view','walk','','1929–1930',
'A village movie house built in 1929 and opened in 1930 as the State Theater, with 400 seats and a new show four times a week. It has closed and '
'come back again and again: in the 1970s, in 2001 and, after the pandemic, in July 2022.',
look='A single-screen theater on the main street. Craftsmen gave it stucco, hand-cast plaster moldings and murals from Greek myth in the '
'renovation of 2001; the front was redone about 2022.',
accn='212 Newberry Avenue. It may not be showing films now: a reader wrote to Cinema Treasures in November 2025 that its telephone was '
'cut off. Look from the sidewalk.',
links=[L('UP Word: the theatre reopens after a standstill','https://upwordmichigan.com/?p=2881'),L('Cinema Treasures: Tahqua Land Theater','https://www.cinematreasures.org/theaters/16071'),NN('features/tahqua-land-theatre-prepared-to-reopen','the theatre prepares to reopen (2022)')],
conf='mixed',brick='?',stars='2'),

N('newberry-high-school','Newberry High School (McMillan Township High School)','Newberry','mi','school','standing',46.35028,-85.51073,'exact','view','walk','','1926',
'The township high school of 1926, with an ornate front for a village this size. It is still the school of the Tahquamenon Area district, '
'which covers more ground than any other public school district in Michigan.',
look='Three stories of tan brick banded and trimmed in pale stone, with a deep arched entrance, carved panels around the windows and a curved, '
'crested gable breaking the roofline. Newer wings run north from it.',
accn='700 Newberry Avenue. A working school: look from the sidewalk, best outside school hours.',
links=[W('Newberry, Michigan')],
brick='no',bcol='buff',stars='3'),

N('tahquamenon-logging-museum-newberry','Tahquamenon Logging Museum','Newberry','mi','landmark','standing',46.37046,-85.51040,'site','open','drive','','',
'Civilian Conservation Corps buildings and old buildings from around Luce County, gathered on 29 acres by the Tahquamenon River. A local '
'restoration association took the ground on in 1982 to make an outdoor museum of the lumber years.',
look='Original CCC buildings with photographs, models and logging tools, the one-room Pratt Schoolhouse, a logging family\'s house, and a cook shack '
'where lumberjack breakfasts are made on a wood stove on certain weekends. A statue honoring the CCC\'s young men was dedicated in June 2002. A boardwalk and '
'nature trail lead to the river.',
accn='9663 M-123, about a mile north of Newberry, with parking at the entrance. The museum\'s page gives no admission price. Telephone 906-293-3700.',
hours='May 22 to Sep 30 (2026): Mon to Sat 10 to 5',
links=[L('Tahquamenon Logging Museum','https://www.loggingmuseum.com/'),L('Tahquamenon Logging Museum: our history','https://www.loggingmuseum.com/index.php?page=Our_History'),L('The Mining Journal: a visit to the museum (2023)','https://www.miningjournal.net/life/tuesday-health/2023/07/talk-with-the-doc-a-visit-to-the-tahquamenon-logging-museum/')],
brick='?',stars='3'),

N('dollarville-michigan','Dollarville','Dollarville','mi','town','ruins',46.35139,-85.54194,'area','view','drive','','1882–1909',
'A sawmill town of 1882 named for Robert Dollar, the manager of its lumber company, who later made a fortune in shipping. A second company took '
'over in 1896 and ran a twelve-mile logging railroad. The mill shut in 1909, and the post office closed for good in 1919. People still '
'live here, among what the mill town left.',
look='Northern Michigan University\'s photographs of the place show an empty white-sided building, a brick one boarded up and covered in ivy, '
'sheds and barns with their roofs falling in, and the Dam Site hunters\' lodge with its peeling blue paint. The photographs have no date, so some may have gone.',
accn='Two miles west of Newberry on County Road 405. The buildings are private and some houses are lived in: look from the road only.',
links=[L('Northern Michigan University: Dollarville ghost town','https://beaumier.nmu.edu/ghosttowns/towns/Dollarville'),RR('1293-dollarville-mi','Dollarville'),W('Dollarville, Michigan')],
brick='?',stars='2'),

N('lincoln-school-mcmillan','Lincoln School (McMillan School)','McMillan','mi','school','standing',46.33905,-85.68775,'area','view','drive','','c.1910; 1916',
'A village school of about 1910 with "blind walls": the front has no windows, which was meant to control the light in the corner '
'classrooms. It was enlarged in 1916, had no electricity until 1925 and took the name Lincoln School in 1932. It had closed by 1973, was '
'later a plant that bottled filtered river water, and now stands empty.',
look='An old school with no windows in its front wall.',
accn='In McMillan, a small village on M-28 ten miles west of Newberry. The pin is at the village crossroads and not on the building. Private and vacant: look '
'from the road and do not go in.',
links=[W('McMillan, Michigan')],
brick='?',stars='2'),

N('helmer-house-inn','Helmer House Inn','Helmer','mi','tavern','standing',46.27026,-85.71892,'exact','open','drive','','1881–1882',
'Built in 1881 and 1882 as a Presbyterian mission house. In 1888 the local sheriff, Gaylord Helmer, bought it and made it a general store and hotel, and in 1894 he '
'added a second building for travelers, with the post office inside. It was a stagecoach mail stop. The Fyvie family kept it from '
'1904 to 1950. Twice since then it has been left to decay and brought back, the second time from the edge of demolition in 2017.',
look='In a photograph of 2012, a white clapboard house of two and a half stories with a steep red roof and a long glazed porch on a stone base, behind a dry stone wall, with a '
'state historical marker. Helmer Creek runs beside the grounds.',
accn='2747 County Road 377 (Helmer Road), just north of Manistique Lake. Wikipedia says it reopened in 2020 as an inn and bakery cafe; its present hours were '
'not found, so call or write ahead. It can be seen from the road all year.',
hours='?',
links=[W('Helmer, Michigan'),NMU,L('Taste the Local Difference: Helmer House Inn','https://www.localdifference.org/partner/helmer-house-inn-bakery-cafe-mercantile-bed-breakfast/')],
brick='no',stars='3'),

N('upper-tahquamenon-falls','Upper Tahquamenon Falls','McMillan Township','mi','rock','standing',46.57484,-85.25654,'exact','public','walk','','',
'A brown river about 200 feet wide going over a sandstone ledge of nearly 50 feet. The state geologist Douglass Houghton came by canoe in 1840 and found the '
'portage trails already well worn. Loggers floated their pine down the river to the mill at Emerson. From 1927, before there was a highway, thousands of '
'visitors came by a small railroad and then a riverboat; one boat of 1938 held 400 people. The tours ended in 2024.',
look='The falls run the color of root beer from the cedar swamps upstream. An 1,100-foot boardwalk opened in May 2026 in place of the old stair of 94 '
'steps to the brink. The Lower Falls, five small ones around an island, are about four miles downstream.',
accn='In Tahquamenon Falls State Park, off M-123 between Newberry and Paradise. A Recreation Passport is required for vehicles. A paved path '
'runs from the parking lot to the viewing platforms. The park\'s opening hours were not found.',
th=[46.57913,-85.25268],thn='Upper Falls parking lot, off M-123',
links=[W('Tahquamenon Falls'),L('Michigan DNR: developing the Tahquamenon Falls','https://content.govdelivery.com/accounts/MIDNR/bulletins/2666ff0'),L('Michigan DNR: new boardwalk (May 2026)','https://content.govdelivery.com/accounts/MIDNR/bulletins/417d571'),L('Michigan DNR: Tahquamenon Falls State Park','https://www.michigan.gov/recsearch/parks/tahquamenonfalls'),NN('features/toonerville-trolley-iconic-business-for-sale','the Toonerville Trolley\'s history'),NN('editorial/farewell-to-the-toonerville-trolley-and-riverboat-tour','farewell to the trolley and riverboat tour (2024)')],
brick='no',stars='4'),

N('two-hearted-river-life-saving-station','Two-Hearted River Life-Saving Station site','McMillan Township','mi','landmark','traces',46.69944,-85.42230,'area','public','walk','','1876–1944',
'A federal rescue station of 1876 at the river mouth, two stories with a small lookout tower and a lifeboat, costing $4,790. Six to eight surfmen '
'went out from it to wrecks including the Satellite in 1879 and the Phineas S. Marsh in 1896. It closed in the 1930s and the buildings were pulled down in 1944.',
look='A state historical marker in the campground, a footbridge over the river, and an empty beach. Do not count on more: a Grand Marais page '
'says concrete remnants lie in the sand along the shore, and the Life-Saving Service heritage group says the site is under water. '
'The same Grand Marais pages put an old cemetery up the hill past the footbridge, now only shallow dips in the ground.',
accn='At the Mouth of Two-Hearted River State Forest Campground, about 38 miles north of Newberry by dirt and gravel county roads (H-37, then 410 and 412). '
'State forest land; the North Country Trail crosses the footbridge. One guide says day visitors are welcome and the campground closes from November 30 to May 1.',
th=[46.69873,-85.42135],thn='Parking at the river mouth campground',
links=[L('State historical marker file (PDF)','https://www2.dnr.state.mi.us/Publications/PDFS/ArcGISOnline/StoryMaps/mhc_historical_markers/pdfs/MHC481979067.pdf'),L('Grand Marais: lifesaving station tour','https://www.grandmaraismichigan.com/Daytrips/lifesavingtour.htm'),L('Grand Marais: Two-Hearted River station','https://www.grandmaraismichigan.com/Daytrips/twoheartedriverLSS.htm'),L('Life-Saving Service Heritage Association: station site','https://uslife-savingservice.org/station-sites/two-heart-river/'),L('U.S. Coast Guard history: Station Two Hearted River','https://www.history.uscg.mil/Browse-by-Topic/Assets/Land/All/Article/2679278/station-two-hearted-river-michigan/'),L('Northern Michigan History: Two Hearted River station','https://northernmichiganhistory.com/two-hearted-river-coast-guard-station/')],
conf='mixed',brick='?',stars='2'),

N('deer-park-life-saving-station','Deer Park: life-saving station and lumber town site','Deer Park','mi','town','traces',46.67750,-85.62152,'site','public','walk','','1876–1955',
'A lumber town of up to 400 people and a federal life-saving station shared this strip between Muskallonge Lake and Lake Superior. A lumber company bought the first sawmill in '
'1876, the year the station was built. The lake was the mill pond, with logs brought in by rail. The pine was gone by the early 1900s. Sources close '
'the station at different dates (1909 or 1922); the Coast Guard gave the property up in 1955.',
look='A path from the lot leads toward the beach, past the station\'s old cement sidewalks, and a display board tells its history. The '
'state says sawdust piles and sunken logs from the mill are still at Muskallonge Lake. The buildings are gone.',
accn='Beside County Road 407 (H-58), a short way east of the entrance to Muskallonge Lake State Park, on state park land. The park\'s page '
'says it closes for the winter and that vehicles need a Recreation Passport.',
th=[46.67698,-85.62210],thn='Roadside lot on County Road 407',
links=[L('Grand Marais: lifesaving station tour','https://www.grandmaraismichigan.com/Daytrips/lifesavingtour.htm'),W('Deer Park, Michigan'),L('U.S. Coast Guard history: Station Muskallonge Lake','https://www.history.uscg.mil/Browse-by-Topic/Assets/Land/All/Article/2667617/station-muskallonge-lake-michigan/'),L('Michigan DNR: Muskallonge Lake State Park','https://www.michigan.gov/recsearch/parks/muskallonge'),L('Life-Saving Service Heritage Association: Deer Park station house','https://uslife-savingservice.org/?p=10565')],
conf='mixed',brick='?',stars='2'),
]

PIN_NOTES={
'luce-county-sheriffs-house-jail-newberry':'On the tower-roofed building west of the county offices on the satellite picture; the street address point for number 411 falls on the county offices 55 m east.',
'falls-hotel-newberry':'On the corner building at the address point for 301 Newberry Avenue, satellite picture.',
'newberry-state-bank-opera-house':'Address point for 318 Newberry Avenue, on the corner block at Truman Boulevard, satellite picture.',
'newberry-news-building':'On the small roof just north of the bank, at the address point for 316 Newberry Avenue, satellite picture.',
'newberry-community-building':'On the large dark roof at the southeast corner of Newberry Avenue and Truman Boulevard, the township office address (405), satellite picture.',
'newberry-depot':'On the long red hipped roof beside the track, east of the crossing, satellite picture.',
'tahqua-land-theatre-newberry':'OpenStreetMap building for the theatre at 212 Newberry Avenue.',
'newberry-high-school':'On the south block of the school, behind the lawn and pines on Newberry Avenue, satellite picture. The front was known from a photograph.',
'tahquamenon-logging-museum-newberry':'On the entrance building beside the lot at 9663 M-123, satellite picture. The other buildings stand in the clearing to the west.',
'dollarville-michigan':'Federal names file point for the settlement, on County Road 405. The satellite picture shows a scatter of buildings along both sides; the ruined ones were not picked out.',
'lincoln-school-mcmillan':'The crossroads of M-28 and County Road 415 in the middle of McMillan. A large square flat-roofed building at the northwest corner may be the school, but nothing read confirms it.',
'helmer-house-inn':'Address point for 2747 County Road 377, on the house beside the road, satellite picture.',
'upper-tahquamenon-falls':'On the white line of the falls on the satellite picture. The parking point is in the lot east of the shop buildings, satellite picture.',
'two-hearted-river-life-saving-station':'The point the state gives for the marker, which falls on the sand between the river and the lake. Nothing of the station shows on the satellite picture.',
'deer-park-life-saving-station':'The group of buildings marked at the station on the 1968 USGS map, now a clearing on the satellite picture, with a path from the lot to the beach.',
}
