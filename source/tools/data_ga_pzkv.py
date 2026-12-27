#!/usr/bin/env python3
# Habersham County, Georgia (Clarkesville, Cornelia, Demorest, Mount Airy, Tallulah Falls and the country between), batch ga_pzkv,
# December 27, 2026. Sources: the National Register forms for the county's listings (Park Service copies), the Vanishing Georgia
# photographs and notes, the City of Clarkesville's walking tour and Mauldin House pages, the University of Georgia's 2014 county
# survey report, Now Georgia, AccessWDUN, The Northeast Georgian, Emory's Historic Rural Churches collection, the Georgia Trust,
# Habersham 200, Explore Georgia and the Department of Energy's 2025 assessment of the Tugalo works.
# Every pin was looked at on an aerial.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(a,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+a)
def VG(p,t): return L('Vanishing Georgia: '+t,'https://vanishinggeorgia.com/'+p+'/')
def TOUR(): return L('City of Clarkesville: historic walking tour (PDF)','https://www.clarkesvillega.com/sites/g/files/vyhlif6651/f/uploads/walking_tour_brochure.pdf')
def XG(p,t): return L('Explore Georgia: '+t,'https://exploregeorgia.org/'+p)

BATCH={'key':'ga_pzkv','label':'Georgia: Habersham County','added':'2026-12-27 13:36'}

PLACES=[
N('clarkesville-square-ga','Clarkesville square','Clarkesville','ga','town','standing',34.6154,-83.5264,'site','public','walk','','c.1875–1946',
'The square of the Habersham County seat. A fire in March 2014 destroyed four buildings, some more than a hundred years old, and the '
'square was rebuilt and dedicated again in 2017. Two store buildings of the 1800s are counted among the survivors: the Baron-York '
'Building and the Jackson Building, where the town telephone switchboard sat upstairs until the middle 1950s.',
look='The Baron-York Building is the one to find, a brick front with hood moldings over the windows and a corbeled cornice. Its age is '
'given as about 1875 by one source and as the turn of the century by the National Register form. Around it stand the E. P. West store '
'of 1898, kept by one family ever since, the Arrendale Building of 1907, which was the first Habersham Bank, an old drugstore of 1907 '
'and a pharmacy of the 1920s in grooved brick.',
accn='See it from the public sidewalks, with parking in the middle of the square. The buildings are shops and private property.',
links=[TOUR(),NR('61a87175-d0e7-41e3-b4a0-38b2e6e37ffb','Baron-York Building'),NR('c6b6a5a7-0805-4f8f-bcc9-04b89954b7a3','Jackson Building'),
VG('2022/08/13/baron-york-building-circa-1875-clarkesville','Baron-York Building'),VG('2019/08/10/e-p-west-company-1898-clarkesville','E. P. West & Company'),
L('UGA Today: Clarkesville after the fire','https://news.uga.edu/clarkesville-renaissance/')],
conf='mixed',brick='?',stars='2'),

N('grace-church-clarkesville-ga','Grace Church (Grace-Calvary Episcopal Church)','Clarkesville','ga','worship','standing',34.61670,-83.52348,'exact','open','drive','','1839–1842',
'A wooden Greek Revival church begun in 1839 and finished in 1842. Work stopped for a time because a drought left the Soque '
'River too low to turn the sawmills. Founding this parish gave Georgia enough Episcopal churches to elect a bishop of its own. MGM '
'used the building in the 1951 film "I\'d Climb the Highest Mountain".',
look='Four square columns under a two-story portico, and huge windows, 42 panes over 42, most still with their hand-blown glass. Inside '
'are the box pews of handhewn pine, a high pulpit in the center with a curving stair, and a rear gallery with a pipe organ by '
'Henry Erben of New York, said to be the oldest working one in Georgia. It came one foot too tall, so a pit was cut into the gallery '
'floor to fit it. Sources date the organ to 1845 or 1848.',
accn='295 East Green Street. An active parish, with free parking according to the state tourism listing. Services are on Sunday; the parish\'s own '
'page of times was not read, so check before you go.',
links=[NR('a3822e93-eaf4-45fa-aa25-a9a2a6e3968d','Grace Church'),L('Emory University, historic rural churches: Grace Episcopal','https://digital.pitts.emory.edu/s/digital-collections/item-set/32369'),
VG('2015/05/22/grace-episcopal-church-1842-clarkesville','Grace Episcopal Church'),
L('AccessWDUN: Grace-Calvary Episcopal Church','https://accesswdun.com/print/2021/4/997869/grace-calvary-episcopal-church-the-prayers-of-the-people-over-the-yearsstill-emanate-from-there'),
XG('node/71466','Grace-Calvary Episcopal Church'),W('Grace Church (Clarkesville, Georgia)')],
arch='Jarvis Van Buren',archw='The National Register form names Jarvis Van Buren as architect.',
brick='no',hours='?',stars='4'),

N('old-clarkesville-cemetery-ga','Old Clarkesville Cemetery','Clarkesville','ga','burial','standing',34.6147,-83.52365,'site','public','walk','','1831–',
'The town\'s first burying ground, on land Colonel James Brannon gave in 1831. A Methodist church stood in the middle of it until '
'1881. Jarvis Van Buren, the New Yorker who built the town\'s oldest churches, lies here, and so do the parents of W. H. Fuller, the conductor '
'who chased the stolen engine General in 1862.',
look='Shaded paths under old hemlocks. Look for the diamond-patterned grave fence Van Buren designed, the wooden marker of Moses '
'Harshaw, a box tomb for a preacher who drowned in Tallulah Gorge in 1837 and the ruined brick tomb of a photographer\'s family. '
'Amanda Deas, once enslaved and later a landowner who gave the town\'s Black Methodists their church lot, is here in an unmarked grave.',
accn='Between Jefferson, Wayne and Washington Streets, a short walk east of the square. Open from dawn to dusk according to a local news story, '
'and cared for by a volunteer group. A free audio tour with twelve stops can be followed on a phone.',
links=[XG('clarkesville/general/historic-sites-trails-tours/old-clarkesville-cemetery','Old Clarkesville Cemetery'),
L('Walking tour: History among the Hemlocks','https://stqry.app/projects/5756/tour/13962/preview'),
L('Now Georgia: Old Clarkesville Cemetery','https://nowgeorgia.com/?p=150307'),TOUR()],
brick='?',stars='3'),

N('mauldin-house-clarkesville-ga','Mauldin House, hat shop and Big Holly Cabin','Clarkesville','ga','house','standing',34.61558,-83.52532,'exact','open','walk','','c.1820s–1904',
'Three small wooden buildings beside the square. The pink cottage was built about 1880 and stayed in the Mauldin family until 1990. '
'Next to it is the little shop where a Mauldin daughter-in-law made and sold hats, the only wooden store of the 1800s left in town. '
'The log cabin belonged to the family of Haywood English, who lived in it until 1980; it was saved and moved here from the road west of town.',
look='The hat shop holds more than 200 old hats. The cabin has hand-hewn heart pine logs with full dovetail corners. There is a well '
'with a windlass on the back porch of the house, and a garden with a fish pond. The city dates the cabin to the 1820s; its National Register '
'form says about the 1840s.',
accn='458 Jefferson Street at East Waters Street. The city\'s visitor center, with a public restroom. The city page gives no opening '
'hours, so ask before counting on seeing the rooms; the garden and outsides can be seen any time.',
links=[L('City of Clarkesville: the Historic Mauldin House','https://www.clarkesvillega.com/main_street/historic_mauldin_house.php'),
NR('bd5769ac-fcc9-4934-aaaf-0aa3b1a1e3f6','Mauldin House'),NR('b9635e0a-963f-4eb4-afef-db0245153239','Haywood English Family Log House'),
VG('2019/08/08/mauldin-house-circa-1880-clarkesville','Mauldin House'),TOUR()],
conf='mixed',brick='no',hours='?',stars='3'),

N('first-presbyterian-church-clarkesville-ga','First Presbyterian Church','Clarkesville','ga','worship','standing',34.61239,-83.52260,'exact','view','walk','','1848',
'A Greek Revival church put up in 1848 by Jarvis Van Buren for a congregation organized in 1832. The dedication sermon was given '
'by Nathan Hoyt, grandfather of the First Lady Ellen Axson Wilson. Two United States attorneys general, John Berrien and Amos Akerman, '
'belonged to it.',
look='The whole building has been turned around. It faced Jefferson Street until 1907, when part of the lot was sold for the big house next '
'door and the church was swung about to face Washington Street.',
accn='On Washington Street a short walk southeast of the square, beside the Charm House. An active church: see it from the sidewalk. Service '
'times and the inside were not checked.',
links=[VG('2019/08/07/first-presbyterian-church-1848-clarkesville','First Presbyterian Church'),TOUR(),
L('Habersham County history pages: the churches','https://thegagenweb.com/gahabersham/history/basshist2.htm')],
builder='Jarvis Van Buren',archw='Vanishing Georgia and the city walking tour say Jarvis Van Buren built it.',
brick='?',stars='2'),

N('charm-house-clarkesville-ga','Charm House (Oak Heights)','Clarkesville','ga','mansion','standing',34.61196,-83.52183,'exact','view','walk','','1907',
'A big columned house built in 1907 by W. R. Asbury, who called it Oak Heights. It has since been the county '
'hospital, a boarding house called the Charm House, a bed and breakfast and a restaurant.',
look='A Neoclassical front set back behind trees. A quarter mile further out, at 855 Washington Street, is the Burns-Sutton '
'House of 1901, a fancier wooden house by the local carpenters Rusk and Cornelius Church.',
accn='1050 Washington Street. A private home now: look only from the public sidewalk.',
links=[VG('2019/08/08/the-charm-house-1907-clarkesville','the Charm House'),VG('2022/08/13/burns-sutton-house-1901-clarkesville','Burns-Sutton House'),TOUR(),
NR('39005be3-e6dc-422a-8659-f4dc546ee27e','Washington-Jefferson Street Historic District')],
brick='?',stars='2'),

N('habersham-theatre-clarkesville-ga','Habersham Theatre','Clarkesville','ga','theatre','standing',34.61495,-83.52560,'exact','open','walk','','1937',
'A small-town movie house opened in 1937, in a building that may go back to about 1920. A community theater company has it now. It took '
'much of the inside apart in 2004 to bring back a movie house layout, and says the building is free of debt.',
look='An Art Deco front, called Streamline Moderne in one theater list. The marquee with its hand-set letters, there since 1937, came down in '
'May 2020 and two screens took its place.',
accn='1370 Washington Street, just off the square. Go in for a show; the season is on the company\'s own page, which was not read.',
links=[VG('2019/08/10/habersham-theatre-1937-clarkesville','Habersham Theatre'),L('Now Georgia: new sign for the theater','https://nowgeorgia.com/?p=191238'),
L('Habersham 200: Habersham Community Theater','https://habersham200.com/habersham-community-theater/'),
L('Cinema Treasures: Habersham Community Theatre','https://www.cinematreasures.org/theaters/20915')],
conf='mixed',brick='?',hours='?',stars='2'),

N('porter-york-house-clarkesville-ga','Porter-York House','Clarkesville','ga','house','standing',34.61777,-83.52718,'exact','view','walk','','1850s or 1861–1863',
'The only large Greek Revival house left in Clarkesville. The National Register form puts it at 1861 to 1863 and credits the first owner, '
'a man named Porter, with building it; the city\'s walking tour says the early 1850s. In 1904 the merchant M. C. York ran a wire '
'from here to his store on the square, the town\'s first telephone line, and it grew into the Standard Telephone Company.',
look='A two-story porch set back into the front of the house, with square columns fluted by hand, smooth boards behind them and a small balcony with '
'cut-out woodwork.',
accn='299 Bridge Street (Highway 197). A private home: look only from the road.',
links=[NR('48e9a65e-a567-4b44-8176-189188f89906','Porter-York House'),TOUR()],
builder='John Porter',archw='The National Register form names John Porter as builder and believes he designed it.',
conf='mixed',brick='?',stars='2'),

N('deas-chapel-clarkesville-ga','Deas Chapel (Daes Chapel)','Clarkesville','ga','worship','standing',34.61686,-83.52790,'exact','view','walk','','1880s',
'A one-room wooden church on land given in the 1880s by Amanda Deas, who had been enslaved and later ran a restaurant on the square and '
'owned land all over the county. It was the church and gathering place of Clarkesville\'s African Methodist Episcopal congregation, and a local '
'writer calls it the last tangible remnant of early Black history in the town.',
look='A plain weatherboarded box on a rock foundation, with a gabled entry, tinted glass in the windows and rafter ends showing. '
'Inside are open benches, a plank ceiling and a Shipman pump organ, restored in 2024, that one member of the congregation played for nearly 50 years. '
'The building was moved here. The National Register form says that was in the early 1900s; newer accounts say the 1880s.',
accn='1547 Washington Street, next to Pitts Park. The city bought it in 2022, and a Methodist congregation has rented it since. See it from the '
'street or the park; service times were not found.',
links=[L('Now Georgia: Deas Chapel organ dedication','https://nowgeorgia.com/deas-chapel-organ-restoration-dedication-in-clarkesville-on-sunday/'),
L('The Northeast Georgian: Who was Amanda Deas?','https://www.thenortheastgeorgian.com/opinion-editorial-newsletter/village-reflections-who-was-amanda-deas'),
NR('df4a9300-5922-4f77-adb3-66b28ac79a9c','Daes Chapel'),TOUR()],
conf='mixed',brick='no',stars='3'),

N('downtown-cornelia-ga','Downtown Cornelia','Cornelia','ga','town','standing',34.51135,-83.52735,'site','public','walk','','c.1900–1940',
'A railroad town first called Blaine and chartered in 1887. Cornelia is where the Tallulah Falls Railway split off from the Southern '
'main line and climbed into the mountains. Its business blocks along the tracks went on the National Register in January 2022.',
look='Rows of brick stores close to the rails. The one with a file of its own is the Irvin store on Irvin Street, built about 1904, with corbeled '
'brick at the top and arched windows upstairs; it was later stretched through the block to Hodges Street and became a Belk. '
'An old painted wall sign for Tuxedo Tobacco shows on the Arnold drugstore.',
accn='See it from the public sidewalks. Park at the depot plaza. The buildings are shops and private property.',
links=[NR('cda7c1dd-9c44-473a-afee-b6c245acb2c1','Irvin General Merchandise Store'),VG('2014/05/13/irvin-street-storefronts-cornelia','Irvin Street storefronts')],
brick='?',stars='2'),

N('cornelia-depot-ga','Cornelia depot and train museum','Cornelia','ga','rail','standing',34.51189,-83.52632,'exact','open','walk','','1914',
'The Southern Railway depot of 1914. An earlier one burned, in 1902 by one account and 1910 by another. '
'The Tallulah Falls Railway, which began building here in 1871 and shut down in 1961, set off from Cornelia into the mountains.',
look='A long low depot with a deep red roof beside the tracks. Two cabooses stand by it, one of them the Tallulah '
'Falls line\'s own X-5. The museum inside keeps a train circuit board that a travel magazine calls one of only two in the country.',
accn='102 Grant Place, in the middle of town, with parking at the depot. The museum is run by the city and is free. A state tourism listing gave Monday to Thursday, 9 to 2; '
'the city\'s own page would not open, so check first.',
links=[VG('2014/05/13/southern-railway-depot-1914-cornelia','Southern Railway Depot'),VG('2014/05/13/tallulah-falls-railroad-caboose-cornelia','Tallulah Falls Railroad caboose'),
XG('cornelia/arts-culture/museums/cornelias-historic-train-museum','Cornelia\'s Historic Train Museum'),L('Blue Ridge Country: Cornelia','https://blueridgecountry.com/travel/cornelia-georgia/'),
L('Georgia Historical Society marker: Tallulah Falls Railway','https://dlg.usg.edu/record/dlg_ghm_tallulah-falls-railway-and-depot'),L('Now Georgia: Cornelia and the Big Red Apple','https://nowgeorgia.com/?p=214754')],
conf='mixed',brick='?',hours='?',stars='2'),

N('big-red-apple-cornelia-ga','Big Red Apple','Cornelia','ga','curio','standing',34.51167,-83.52661,'exact','public','walk','','1925–1926',
'A 5,200-pound apple of steel and concrete, cast in Winchester, Virginia, in 1925 and sent down by train as a gift from the Southern Railway. '
'The town dedicated it with a celebration in 1926. It honors the county\'s apple growers.',
look='A bright red apple seven feet high and 22 feet around, on an eight-foot concrete pedestal in front of the depot.',
accn='109 Grant Place, in the open on the depot plaza. Free, at any hour, with parking beside it.',
links=[XG('cornelia/general/historic-sites-trails-tours/the-big-red-apple-monument','the Big Red Apple'),VG('2014/05/13/big-red-apple-1926-cornelia','Big Red Apple'),
L('Now Georgia: Cornelia and the Big Red Apple','https://nowgeorgia.com/?p=214754')],
brick='no',stars='3'),

N('cornelia-community-house-ga','Cornelia Community House','Cornelia','ga','civic','standing',34.51338,-83.51870,'exact','view','drive','','1936–1937',
'A town hall for parties and meetings built like a national park lodge. The Kiwanis Club and the Works Progress Administration put it up in 1936 and '
'1937, paying local men to peel the bark off tree trunks for its beams, and it was dedicated on May 13, 1937.',
look='Brick above and rough stone below, with raised beads of mortar between the stones, log trim in the gables and two huge '
'chimneys. A stone arcade runs along the back, facing down a terraced bank to the swimming pool the same program built. The main '
'room, seen in the National Register form, has peeled log trusses hung with wagon wheel lamps.',
accn='601 Wyly Street, at US 123, in a 33-acre city park. The grounds are public; the house is rented for events, so ask the city about seeing inside.',
links=[NR('b04a3a0b-b57a-4467-b351-1518b75adaa8','Cornelia Community House'),VG('2019/07/30/cornelia-community-house-1936','Cornelia Community House')],
arch='David S. Cuttino Jr.',builder='Works Progress Administration; Cornelia Kiwanis Club',archw='The National Register form names David S. Cuttino, Jr. as architect and the Kiwanis Club and WPA as builders.',
brick='?',stars='3'),

N('loudermilk-boarding-house-cornelia-ga','Loudermilk Boarding House','Cornelia','ga','house','standing',34.51170,-83.52435,'exact','open','walk','','c.1907',
'A wooden boarding house of about 1907 that took in lodgers from 1916 until the late 1970s, some of whom stayed for decades. The artist Joni Mabe, a family '
'member, bought it in 1993 when it was threatened with demolition and filled the top floor with Everything Elvis, a museum of more than 30,000 Elvis Presley items.',
look='A tall square house with a wraparound porch and tracery in the first-floor windows. The museum\'s prizes are a wart said to have been removed from Elvis '
'and a toenail it calls the Maybe Elvis Toenail.',
accn='271 Foreacre Street, near the depot. A state tourism listing gave Friday and Saturday 10 to 4, $10; the city\'s page says to call '
'706-778-2001 first.',
links=[NR('cb212390-79c1-4865-a481-2d11b0e81d14','Loudermilk Boarding House'),
L('Cornelia: Loudermilk Boarding House and Elvis museum','https://cornelia.city/living-visiting/places-of-interest/loudermilk-boarding-house-elvis-museum/'),
L('Blue Ridge Country: Cornelia','https://blueridgecountry.com/travel/cornelia-georgia/'),
XG('cornelia/arts-culture/museums/loudermilk-boarding-house-everything-elvis-museum','Loudermilk Boarding House')],
brick='no',hours='?',stars='3'),

N('downtown-demorest-ga','Downtown Demorest','Demorest','ga','town','standing',34.56516,-83.54525,'site','public','walk','','1890–1934',
'A town laid out in 1889 as a colony for people who did not drink, named for the New York prohibitionist W. Jennings Demorest. Its company went '
'bankrupt in 1893, and what is left of the business street is a short row of stores beside Piedmont University.',
look='The Brick Block of 1890 is the oldest. Beside it are the Brown Building, burned in 1934 and rebuilt, the Chrisler Building of 1916, now the '
'university\'s art museum, and the Odd Fellows hall of 1901 next to a narrow wooden store of 1893, the last frame shop in town. '
'The bricks and the rough-faced concrete blocks were made at the town\'s own brick works.',
accn='Central Avenue and Georgia Street, seen from the public sidewalks. Shops, a museum and private buildings.',
links=[NR('33a4cc58-b3e5-4729-b5e5-ce4c5e945970','Demorest Commercial Historic District'),VG('2019/07/31/historic-storefronts-demorest','historic storefronts'),
VG('2022/08/13/central-avenue-demorest','Central Avenue')],
brick='?',stars='2'),

N('federated-church-demorest-ga','Demorest Federated Church','Demorest','ga','worship','standing',34.56615,-83.54587,'exact','view','walk','','1908',
'A church of concrete blocks molded to look like cut stone, made in the town\'s own brick works. The cornerstone was laid on June 29, 1908, for Congregationalists '
'from New England and the Midwest, and in 1947 they joined with the Methodists.',
look='A cross-shaped building in the manner of an English country church. The National Register form describes a beamed ceiling and pressed metal inside.',
accn='In the middle of Demorest, beside the business street. An active church: see it from the sidewalk. Service times were not checked.',
links=[NR('33a4cc58-b3e5-4729-b5e5-ce4c5e945970','Demorest Commercial Historic District'),
VG('2019/07/31/methodist-congregational-federated-church-1908-demorest','Methodist-Congregational Federated Church')],
brick='no',stars='2'),

N('demorest-womans-club-ga','Demorest Women\'s Club (Methodist Episcopal Church)','Demorest','ga','worship','standing',34.56645,-83.54427,'exact','view','walk','','1902',
'Built in 1902 as a Methodist church by the local carpenter George H. Cason. Soong Mei-ling, later Madame Chiang Kai-shek, came to services '
'and Sunday school here as a girl in 1909 and 1910. The women\'s club took the empty church in 1954, after the men\'s civic club had turned it down as too far gone.',
look='A long wooden hall on a slope, one story at the street and two behind, without the steeple and chimneys the club took off in the 1950s.',
accn='1035 Central Avenue, beside Piedmont University. A club building, not open at set times: see it from the sidewalk.',
links=[NR('8f80a234-a858-4f01-bbba-96741a0d9303','Demorest Women\'s Club'),VG('2019/07/30/demorest-womens-club-1902-1954','Demorest Women\'s Club')],
builder='George H. Cason',archw='Vanishing Georgia names the local carpenter George H. Cason; the Register record spells it Carson.',
brick='?',stars='2'),

N('demorest-depot-ga','Demorest depot','Demorest','ga','rail','standing',34.56679,-83.53689,'exact','view','drive','','c.1903',
'A country station of the Tallulah Falls Railway, put up about 1903 by the same carpenter who built the Methodist church in town. It outlived the line, '
'which shut down in 1961 and has mostly vanished under US 441, and spent years as a place of business.',
look='A small depot under a red roof on the far side of the old lake east of the university. Most of its fancy roof and porch trim is gone.',
accn='Private property on a public road. Look from the road.',
links=[VG('2019/07/30/tallulah-falls-railway-depot-circa-1903-demorest','Tallulah Falls Railway Depot'),L('Railroad stations of Georgia: Demorest','https://railga.com/depots/demorest.html')],
builder='George H. Cason',archw='Vanishing Georgia names the local carpenter George H. Cason.',
brick='?',stars='2'),

N('pyle-davis-house-demorest-ga','Pyle-Davis House','Demorest','ga','house','standing',34.56505,-83.54273,'exact','view','walk','','1891',
'One of six houses put up on the best street of the new dry town, finished in 1891, two years before the company that sold the lots went broke. '
'From 1939 the Davis family owned it and made its porch a gathering place for students.',
look='A Queen Anne house with bands of patterned boards, a spindled porch around two sides, windows edged with squares of colored glass and a red glass '
'diamond at the stairs. It stands on granite, with the university grown up all around it.',
accn='202 Massachusetts Boulevard, inside the Piedmont University campus. Look from the street.',
links=[NR('acbc36a9-3116-43b0-aaad-565fb48dfd8a','Pyle-Davis House'),VG('2019/07/30/pyle-davis-house-1891-demorest','Pyle-Davis House')],
builder='J. W. Watt; C. R. Pyle',archw='The National Register form lists J.W. Watt and C.R. Pyle as builders.',
brick='?',stars='2'),

N('lawton-place-mount-airy-ga','Lawton Place','Mount Airy','ga','house','standing',34.51694,-83.49949,'exact','view','drive','','1884–1885',
'The summer house of Alexander R. Lawton of Savannah, a Confederate general and lawyer whose praise helped turn Mount Airy into a mountain resort. The '
'baseball player Ty Cobb lived in it for a time in the 1950s while his own house was built nearby.',
look='Four slender Doric columns two stories high across the whole front, looking older than they are. The National Register form explains the trick: the '
'proportions are Greek, but the band above the columns is a plain paneled board where a Doric temple would have its grooved blocks.',
accn='136 Seventh Avenue. A private home, later rented for events: look only from the street.',
links=[NR('9d4f2474-301a-443b-bbc0-d8080154687e','Lawton Place'),VG('2019/07/30/lawton-place-circa-1884-mount-airy','Lawton Place')],
brick='?',trig='no',legow='The National Register form: instead of the canonical Doric frieze with triglyphs and metopes, the entablature has a plain paneled frieze.',stars='2'),

N('mount-airy-presbyterian-church-ga','Mount Airy Presbyterian Church','Mount Airy','ga','worship','standing',34.51505,-83.50106,'site','view','drive','','1907',
'A little chapel finished in 1907 for a congregation of ten, in a mountain resort whose grand hotel has gone. It stayed small because most '
'of the worshippers were summer people. The members joined with Cornelia\'s church in 1979, and the chapel is kept for special events.',
look='A small chapel among trees, with its old pump organ still inside.',
accn='On a side street in the middle of Mount Airy. Closed except for events: look from the street.',
links=[VG('2019/07/30/mount-airy-presbyterian-church-1907-habersham-county','Mount Airy Presbyterian Church')],
brick='?',stars='2'),

N('mount-airy-school-ga','Mount Airy School','Mount Airy','ga','school','standing',34.51870,-83.49827,'exact','view','drive','','1921',
'A tall red brick school of 1921 for grades one to eleven. The upstairs auditorium drew traveling shows, early Grand Ole Opry stars among them. '
'After it closed in the middle 1950s it held an egg business, a sewing shop, stored antique cars and a wood shop, until the town took it over for its offices.',
look='A three-story block standing alone in a field, with brick walls 22 inches thick.',
accn='1231 Dicks Hill Parkway. Town offices and the police department: look from the lot or the road.',
links=[VG('2019/07/30/mount-airy-school-1921','Mount Airy School'),L('Now Georgia: Mt. Airy School soon to become city hall','https://nowgeorgia.com/?p=102173')],
brick='yes',bcol='red',stars='2'),

N('tallulah-falls-school-ga','Tallulah Falls School','Tallulah Falls','ga','school','standing',34.73236,-83.39407,'site','view','drive','','1909–',
'A mountain school opened in 1909 by Georgia\'s federation of women\'s clubs, which still owns it. It was built and landscaped partly by its own '
'students and teachers, who laid up many of its stone walls, steps and named gates from 1917 on.',
look='The Gilbert Gate, 159 feet of stone pillars from 1939, is easy to see from the scenic loop road. Up the hill are Lipscomb Cottage of 1909, in cobblestone and '
'rough timber, a native stone bell tower, and an old clinic of 1930 that is now the school\'s museum.',
accn='A private boarding school on Campus Drive, west of US 441. See the gate from the public road; ask the school before going on to the campus or for the museum.',
links=[NR('a050c4b8-c0c0-49b6-af2e-6cbe091dc1b0','Tallulah Falls School'),L('Tallulah Falls School: history','https://tallulahfalls.org/about/history_of_tfs.cms'),W('Tallulah Falls School')],
arch='Fred Orr',builder='J. A. Saye',archw='The National Register form credits Lipscomb Cottage to Fred Orr, built by J. A. Saye of Athens.',
brick='?',stars='3'),

N('glen-ella-springs-ga','Glen-Ella Springs Inn','Clarkesville','ga','hotel','standing',34.72082,-83.44919,'exact','open','drive','','c.1870–1900',
'A mountain springs hotel that grew out of a farmhouse of about 1870. The family added a three-story hall in 1885 and joined the two about '
'1900, and summer guests came by train to Turnerville, three miles off, until 1939. It is an inn and restaurant again.',
look='Three wooden wings with porches on every floor, plain heart pine inside, and fireplaces held up by old rails from the Tallulah Falls line. The '
'National Register form also lists a log barn in four parts, a smokehouse, pieces of a water line made of hollow logs and a tree where the last hanging in '
'the area is supposed to have been.',
accn='1789 Bear Gap Road, down a country road. Open to overnight guests and to diners with a reservation; its page gives no hours, so call 706-754-7295.',
links=[NR('ab112dbe-38f8-4e2f-8ec1-957c5917f765','Glen-Ella Springs Hotel'),L('Glen-Ella Springs Inn','https://glenella.com/')],
brick='?',hours='?',stars='3'),

N('habersham-mills-ga','Habersham Mills','Demorest','ga','mill','standing',34.59085,-83.55992,'exact','view','drive','','1837–1999',
'An old factory village on the Soque River. An iron works was chartered here in 1837, and by local tradition it cast cannon for the Confederacy. Woolen mills followed, '
'then a cotton yarn mill from 1906 that ran until 1999, after which about 1,200 acres were sold off in parcels. Almost 200 families once lived in the village.',
look='Long mill buildings line the river above a rocky drop. Up the road a second dam makes a wide curtain of water beside a stone powerhouse of 1925. '
'The barbershop, post office and company store are being repaired as places to stay.',
accn='Private property: the owners ask people not to explore the mill or village unless they are staying there. Look from Habersham Mills Road and the connector road by the upper dam.',
links=[L('Georgia Trust: Habersham Mills','https://www.georgiatrust.org/preservation-awards/habersham-mills/'),L('Habersham 200: Habersham Mills','https://habersham200.com/habersham-mills/'),
L('Waymarking: Habersham Mills Dam','https://www.waymarking.com/waymarks/WM7DJA_Habersham_Mills_Dam_Demorest_GA'),L('Wander North Georgia: Habersham Mills','https://wandernorthgeorgia.com/habersham-mills-north-georgia-best-airbnb/'),W('Habersham, Georgia')],
brick='?',stars='3'),

N('mark-of-the-potter-grandpa-watts-mill-ga','Grandpa Watts Mill (Mark of the Potter)','Clarkesville','ga','mill','standing',34.72933,-83.58894,'exact','open','drive','','c.1930s',
'A corn mill hanging over the rapids of the Soque River, where an earlier one, Hill\'s Mill, is dated to 1821. Robert Watts put up this one in the 1930s on land his '
'family bought in 1928. A flood in the 1960s carried off part of the dam and the race, and since 1969 it has been a pottery shop.',
look='The old grinding machinery is still in place among the shelves of pots. You can throw feed to the big trout that wait in the river below, and the stone '
'footing of the first mill is under a building outside.',
accn='9982 Highway 197 North, with parking at the shop. Free to look.',
links=[L('Mark of the Potter','https://markofthepotter.com/'),L('Now Georgia: Mark of the Potter','https://nowgeorgia.com/?p=218708')],
builder='Robert Watts',archw='Now Georgia says Robert Watts built the present mill.',
brick='?',hours='Summer: daily 10 a.m. to 6 p.m. Winter hours were not given',stars='3'),

N('shorts-mill-hazel-creek-ga','Shorts Mill (Laudermilk Mill)','Clarkesville','ga','mill','standing',34.56854,-83.49214,'site','view','drive','','1860s or c.1880',
'A small wooden grist mill at the shoals of Hazel Creek, also called the Laudermilk and the Tumlin mill. A county survey in 2014 dated it to the 1860s; a mill '
'photographer who visited says about 1880, and that it ground until 1975.',
look='A weatherboarded mill on a stone foundation with a porch and an added side room. On the aerial a small red roof shows under the trees at the '
'creek\'s edge, close to a house.',
accn='Private property near 3240 Highway 197, south of Clarkesville. Look only from the highway; how much of the mill shows from there was not checked.',
links=[L('University of Georgia: Habersham County survey report, 2015 (PDF)','https://ced.uga.edu/pso/findit/images/reports/HabershamReport_3_2_15.pdf'),
L('Grist mills: Laudermilk Mill','https://be-roberts.com/se/local/local1a.htm')],
conf='mixed',brick='?',stars='2'),

N('old-batesville-general-store-ga','Old Batesville General Store','Batesville','ga','shop','standing',34.74800,-83.61186,'exact','view','drive','','1920s',
'A country store of the 1920s at the bend where Highways 197 and 255 meet, the center of the mountain settlement of Batesville. It has long been a '
'breakfast and lunch place under one operator or another.',
look='A front-gabled building in wood siding with a porch on stone piers, sheds added on, and a mural on the wall.',
accn='11801 Highway 197 North, right on the road, with room to pull in. Whether the restaurant is open now was not settled; call 706-947-3434.',
links=[L('University of Georgia: Habersham County survey report, 2015 (PDF)','https://ced.uga.edu/pso/findit/images/reports/HabershamReport_3_2_15.pdf'),
L('Roadtrippers: Old Batesville General Store','https://maps.roadtrippers.com/us/clarkesville-ga/food-drink/old-batesville-general-store-restaurant'),W('Batesville, Georgia')],
brick='?',stars='2'),

N('tugalo-dam-ga','Tugalo Dam and powerhouse','Tallulah Falls','ga','water','standing',34.71408,-83.35177,'exact','view','drive','','c.1918–1923',
'One of six dams that Georgia Power\'s forerunners strung down the Tallulah and Tugalo Rivers between 1911 and 1927 for electricity. This one, finished in 1923, '
'ponds the water where the Tallulah and Chattooga come together, with Georgia on one side and South Carolina on the other.',
look='A concrete wall about 150 feet high and more than 700 feet long, deep in a wooded gorge, with four big steel pipes feeding a brick powerhouse under a hipped roof.',
accn='Georgia Power land at the end of Tugalo Village Road, a long way from anything. The park below the dam closed in October 2021 for rebuilding of the powerhouse and was to '
'stay closed until October 2026 or the end of the work. Whether it has opened again was not found: ask Georgia Power before you drive in. Stay off the dam and out of the fenced works.',
links=[L('Department of Energy: assessment of the Tugalo works, 2025 (PDF)','https://www.energy.gov/sites/default/files/2025-08/ea-and-fonsi-ea-2298-non-capacity-amendment-of-license-north-georgia-hydroelectric-project-2025-08.pdf'),
W('Lake Tugalo')],
conf='mixed',brick='?',stars='3'),
]

PIN_NOTES={
'clarkesville-square-ga':'The pin is in the street and parking in the middle of the square.',
'grace-church-clarkesville-ga':'From the street address, moved a few yards on to the roof showing among the trees.',
'old-clarkesville-cemetery-ga':'The mapped middle of the cemetery, under trees on the aerial.',
'mauldin-house-clarkesville-ga':'The street address; the aerial shows the red-roofed house there, with trees and garden around it.',
'first-presbyterian-church-clarkesville-ga':'On the cross-shaped light roof on the northeast side of Washington Street, next to the Charm House, close to the mapped church point.',
'charm-house-clarkesville-ga':'The street address, on the roof of the house seen on the aerial.',
'habersham-theatre-clarkesville-ga':'The street address, on the row of buildings just south of the square.',
'porter-york-house-clarkesville-ga':'On the house northeast of Bridge Street that fits the National Register position and its L-shaped plan.',
'deas-chapel-clarkesville-ga':'The street address, on the small gabled building beside Pitts Park. The position in the National Register form is about 150 m south of it.',
'downtown-cornelia-ga':'The pin is among the brick blocks on the north side of the tracks.',
'cornelia-depot-ga':'On the red roof of the depot beside the tracks.',
'big-red-apple-cornelia-ga':'On the round bed in the plaza in front of the depot.',
'cornelia-community-house-ga':'On the roof of the building at the edge of the city park.',
'loudermilk-boarding-house-cornelia-ga':'The street address, on the house roof.',
'downtown-demorest-ga':'The mapped point of the commercial historic district.',
'federated-church-demorest-ga':'The mapped church, on its roof.',
'demorest-womans-club-ga':'The street address, moved on to the gray roof beside Central Avenue.',
'demorest-depot-ga':'The mapped point of the old depot; the aerial shows a long red-roofed building there, in line with the old railroad.',
'pyle-davis-house-demorest-ga':'The street address, on the house roof.',
'lawton-place-mount-airy-ga':'The street address; the aerial shows the big house with a white-roofed front.',
'mount-airy-presbyterian-church-ga':'The mapped church point, on a small roof under trees. Which of the roofs is the chapel could not be made certain from above.',
'mount-airy-school-ga':'On the large square roof at 1231 Dicks Hill Parkway, which throws the long shadow of a tall building.',
'tallulah-falls-school-ga':'In the oldest part of the campus, not on a particular building. The Gilbert Gate is lower down, by the road.',
'glen-ella-springs-ga':'On the west end of the inn seen on the aerial.',
'habersham-mills-ga':'On the long mill building beside the river. The upper dam is about 250 m to the east.',
'mark-of-the-potter-grandpa-watts-mill-ga':'The street address, on the roof at the edge of the rapids.',
'shorts-mill-hazel-creek-ga':'The survey position is on the highway; the pin is on the small red roof beside the shoals of Hazel Creek, the only building at the water there.',
'old-batesville-general-store-ga':'The street address and the survey position agree; the aerial shows the red-roofed store at the road junction.',
'tugalo-dam-ga':'On the crest of the dam, seen plainly on the aerial.',
}
