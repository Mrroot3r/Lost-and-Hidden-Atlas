#!/usr/bin/env python3
# Bartholomew County, Indiana (Columbus, Hope, Hartsville, Azalia and the country between), batch in_qhrd, December 27, 2026,
# with three leads settled elsewhere in the state (Cannelton, Noblesville, Vevay). Sources: National Register forms, the
# Indiana Historical Bureau's marker pages, the county's Interim Report for Hope, The Republic, the Hope Star-Journal, the
# operators' own pages, bridgestunnels.com, the federal bridge list and Wikipedia. Every pin was looked at on satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(i,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+i)
def MK(s,t): return L('Indiana Historical Bureau: '+t+' marker','https://www.in.gov/history/state-historical-markers/find-a-marker/'+s)
def REP(n,t): return L('The Republic: '+t,'https://www.therepublic.com/?p=%d'%n)
DIST=NR('e77e6dff-18ef-4952-959c-128be685417c','National Register form, Columbus Historic District (PDF)')
HOPE=NR('ebaa3a9b-2fc5-417e-978a-8c9fcc00440a','National Register form, Hope Historic District (PDF)')
SPAR=L('Columbus Area Visitors Center: Charles Sparrell','https://columbus.in.us/charles-sparrell/')
HOPEIR=L('Bartholomew County Interim Report, Hope pages (PDF)','https://storrowkinsella.com/wp-content/uploads/2017/08/Bartholomew-County-Interim-Report_fromLandmarks.pdf')

BATCH={'key':'in_qhrd','label':'Indiana: Bartholomew County','added':'2026-12-27 16:35'}

PLACES=[
N('columbus-historic-district-indiana','Old downtown Columbus','Columbus','in','town','standing',39.20405,-85.92113,'site','public','walk','','1821–1930s',
'Columbus was laid out in 1821, called Tiptona for a few months, and grew once the Madison and Indianapolis Railroad came through in '
'July 1844. The town is known today for its modern architecture, but the National Register district of 1982 is about the older one: '
'648 structures, most of the business blocks put up between the Civil War and 1900, and streets of brick houses and small cottages '
'on Franklin and Lafayette.',
look='Look up. Many of the metal storefronts, cornices and window hoods were made in town by B. Busch, whose name is stamped on '
'some of them. On Washington Street look for the lion heads on the Mercantile Block at 525 to 531, the Odd Fellows Building of 1893 at '
'601 with its corner tower, and the old post office of 1897 at 548, a bookstore when the visitors center wrote about it, with a turret '
'hung on its corner. The Prall House at 605 Fifth Street is a Queen Anne house of the 1890s. The Irwin Block of about 1890 at 422 '
'Fifth Street burned in December 2022 and is gone.',
accn='See it from the public sidewalks. The Visitors Center at 506 Fifth Street is itself in an 1864 house and has maps. Shops, offices and homes are private.',
links=[DIST,SPAR,REP(560635,'the Irwin Block after the fire'),W('Columbus Historic District (Columbus, Indiana)')],
brick='some',bcol='mixed',stars='3'),

N('old-columbus-city-hall-indiana','Old Columbus City Hall','Columbus','in','gov','standing',39.20330,-85.91997,'exact','view','walk','','1895',
'City hall from 1895 until 1973, and the best known work of Charles F. Sparrell, whom the National Register form calls the only '
'architect practicing in Columbus in the nineteenth century. When it opened it held the police station and jail, a banquet hall, a dance hall, a '
'basketball court and a farmers market in the basement. It is now offices and apartments.',
look='Red brick on a base of rock-faced limestone, with a steep slate roof, parapet gables and eight-sided buttresses ending in stone cones. '
'A four-story tower stands on the north side over one big round arch. Under the spring of the arch are cut the date and the names '
'of the architect and builder, and a tablet lists the mayor and council.',
accn='445 Fifth Street, at Franklin Street. Look from the sidewalk; the offices and apartments inside are private.',
links=[NR('a3fe1898-4c06-4a5d-a228-96ced31fe635'),W('Columbus City Hall (Indiana)'),W('Charles Franklin Sparrell'),SPAR],
arch='Charles F. Sparrell',archw='The National Register form names Charles F. Sparrell.',
brick='yes',bcol='red',stars='3'),

N('irwins-bank-building-columbus-indiana',"Irwin's Bank Building",'Columbus','in','bank','standing',39.20156,-85.92061,'exact','view','walk','','1881',
'Joseph I. Irwin started a bank in 1871, and ten years later built this block for it. It was still the family\'s building '
'when his great-grandson J. Irwin Miller, who ran the Cummins engine company, kept his office here. Cummins sold it to a Columbus '
'firm for offices.',
look='Red brick with stone lintels, cast iron columns by the local founder B. Busch and an iron cornice under a broken pediment that reads '
'"IRWIN\'S BANK 1881." Behind the old iron columns the street level was given a set-back brass and smoked-glass entrance in the 1970s.',
accn='301 Washington Street, at Third Street. Private offices: look from the sidewalk.',
links=[DIST,L('Bartholomew County Public Library: 301 Washington Street','https://bcplarchives.omeka.net/exhibits/show/301'),REP(615191,'301 Washington sold')],
stone="IRWIN'S BANK 1881",stonew='Quoted by the county library\'s exhibit on the building.',
brick='yes',bcol='red',stars='3'),

N('zaharakos-columbus-indiana','Zaharakos Ice Cream Parlor','Columbus','in','shop','standing',39.20220,-85.92065,'exact','open','walk','','1900',
'Three brothers from Sparta in Greece opened a candy store here in 1900, then filled it over the next years with a soda fountain fit for '
'a palace. The family ran it until 2006, when it closed and its giant music machine was sold away. A new owner bought '
'the machine back, spent $3.5 million in all and reopened in 2009, with a museum of old soda fountains beside the parlor.',
look='Onyx counters, a carved mahogany back bar fifty feet long, stained glass and mirrors. The machine is a German Welte orchestrion of 1908, a '
'whole mechanical band in a cabinet, and visitors can hear it play.',
accn='329 Washington Street. An ice cream parlor and restaurant; the museum is free and you walk through it on your own.',
hours='Wed-Thu 11-8, Fri-Sat 11-9, Sun 11-8',
links=[L('Zaharakos','https://zaharakos.com/'),W('Zaharakos Ice Cream Parlor'),DIST],
brick='?',stars='4'),

N('crump-theatre-columbus-indiana','The Crump Theatre','Columbus','in','theatre','standing',39.20119,-85.92016,'exact','view','walk','','1889',
'John S. Crump bought a business block called Keith\'s Arcade at auction in 1889, after its owner was sent to an asylum in debt, and had Charles Sparrell build a theater '
'onto the back of it. It opened on October 30, 1889 and is called the oldest theater left in Indiana. Motion pictures came in 1905. '
'The fire chief kept it shut in 2014. It held some shows again in spring 2026, and is to be restored and enlarged, with '
'a grand reopening hoped for in late 2028.',
look='The front is Art Deco: metal panels, a marquee and a tall upright neon sign reading Crump. The National Register form dates that remodeling '
'to 1930, other accounts to 1941 under Alden Meranda. Behind it are the side walls of the 1889 auditorium. The old '
'Arcade front, with "Keith\'s Arcade A.D. 1871" in its arches, was taken off in 1920.',
accn='425 Third Street. Look from the sidewalk. It opens only for events while the restoration is planned; check with the theater before going.',
links=[W('The Crump Theatre'),L('City of Columbus: Crump Theatre project','https://www.columbus.in.gov/?p=15375'),
L('WKKG and Mojo 102.9: state grant for the Crump, July 2026','https://www.mojo1029.com/news/bartholomew-county-news/crump-theatre-receives-over-6m-grant/'),DIST],
arch='Charles F. Sparrell; Alden Meranda',builder='Keller & Brockman',archw='Wikipedia: Sparrell drew the 1889 theater, Keller and Brockman built it, and Alden Meranda did the 1941 remodeling.',
brick='?',stars='3'),

N('ulrich-bakery-columbus-indiana','Ulrich Bakery','Columbus','in','shop','standing',39.20266,-85.91995,'exact','view','walk','','c.1850–1891',
'One of a handful of downtown buildings older than the Civil War, and called the oldest commercial building in Columbus. Frederick Ulrich '
'bought it in 1856, and during the war his ovens baked bread for the Union Army on a government contract. It stayed a bakery '
'until about 1910.',
look='The older part is a plain two-story brick building in the Federal manner, six windows wide, with chimneys at the ends, stone sills and '
'an iron balcony. The Ulrich Block joined to it is later; parts of the group date from 1850 to 1891. It came close to falling into '
'Franklin Street before repairs in 1984 and has been restored again since.',
accn='Northwest corner of Fourth and Franklin Streets. Shops below and private apartments above: look from the sidewalk.',
links=[DIST,REP(541977,'the Ulrich Block restored')],
brick='?',stars='2'),

N('irwin-house-gardens-columbus-indiana','Irwin House and Gardens','Columbus','in','mansion','standing',39.20390,-85.91819,'exact','open','walk','','1864–1913',
'The banker Joseph I. Irwin built a house here in 1864. In 1910 the family had the architect Henry A. Phillips remake it '
'in brick and slate and lay out a garden after one uncovered at Pompeii. They have let the public walk in it since 1911. '
'Clessie Cummins began his diesel engine experiments in the garage. The house has been an inn since 2010.',
look='A house of tapestry brick under a roof of Vermont slate in many colors. In the garden: a tea house '
'painted with Pompeian scenes, busts of philosophers, an Italian wishing well said to be medieval, a small maze, and '
'a bronze elephant from the St. Louis World\'s Fair of 1904, recast in 1932.',
accn='608 Fifth Street. The garden is free to visit at set times in season; the visitors center\'s guide says Tuesday and Saturday afternoons. Call the inn first at '
'812-376-3663, since it closes for weddings. The house is for guests of the inn.',
hours='Set afternoons in season; call first',
links=[L('Inn at Irwin Gardens: history','https://www.irwingardens.com/history'),L('The Cultural Landscape Foundation: Irwin Garden','https://tclf.org/landscapes/irwin-garden'),
L('Columbus map guide: Irwin Gardens','https://columbus.in.us/mmap-downtown-07/'),DIST],
arch='Henry A. Phillips; Arthur Shurcliff',archw='The house\'s own history names Henry A. Phillips; The Cultural Landscape Foundation adds Arthur Shurcliff.',
brick='?',stars='4'),

N('mcewen-samuels-marr-house','McEwen-Samuels-Marr House','Columbus','in','house','standing',39.20176,-85.91893,'exact','open','walk','','1864, c.1875',
'William McEwen, a banker, built the back part in 1864. His Kentucky Stock Bank failed in 1872, the only bank failure the National Register form '
'knew of in the county. By then the house belonged to the Samuels family, Polish immigrants who ran a dry goods store called '
'the Trade Palace, and they doubled it with a new front about 1875. James Marr bought it in 1889. After years as a boarding house '
'it became the county historical museum.',
look='A two-story brick Italianate house on what is now a street of parking lots. The lot held the town\'s Liberty School and Meeting House in 1829.',
accn='524 Third Street. Run by the Bartholomew County Historical Society; free, donations welcome. It closed in 2026 for new exhibits and was due to reopen on July 21, '
'2026, so call 812-372-3541 before you go.',
hours='Tue-Fri 10-4',
links=[NR('37ec024e-d811-4474-9968-97c3e8744a9c'),L('Bartholomew County Historical Society: hours','https://bartholomewhistory.org/about/hours/'),
L('Clio: McEwen-Samuels-Marr House','https://theclio.com/entry/17621'),W('McEwen-Samuels-Marr House')],
brick='?',stars='2'),

N('cerealine-building-columbus-indiana','Cerealine Building','Columbus','in','mill','standing',39.20532,-85.92330,'exact','view','walk','','c.1880',
'The corn mill where Cerealine Flakes were made from about 1880, before anybody had heard of corn flakes. Brewers bought them, '
'and people ate them for breakfast. The company went to Indianapolis in 1892. Cummins later took the mill as its first '
'engine factory, and in 1983 the architect Kevin Roche built the company\'s headquarters around it instead of pulling it down.',
hook='A corn flake mill of about 1880, kept in the middle of an engine company\'s headquarters.',
look='The old mill stands on its own, set at an angle to everything else, in the garden court of the concrete office building. A state marker '
'about Cerealine is close by on Jackson Street.',
accn='500 Jackson Street. The lawn on the east side is open to the public, and the mill shows from there. The building is the company\'s dining and meeting rooms, not open to visitors.',
links=[MK('cerealine-manufacturing-co','Cerealine Manufacturing Co.'),W('Cummins Corporate Office Building'),
L('Woolpert: Cerealine building renovation','https://woolpert.com/?p=12230'),DIST],
brick='?',stars='3'),

N('columbus-pump-house-indiana','Columbus Pump House','Columbus','in','water','standing',39.19989,-85.92524,'exact','open','walk','','1901–1903',
'The city waterworks on the East Fork of the White River, finished in 1903 to the plans of Harrison Albright, who was building the great dome of the '
'West Baden Springs Hotel in the same years. It pumped river water until 1951, and its dynamos lit the street lamps. Later it was a machine '
'shop and then a senior center, and since 2016 it has been a brewpub. In the 1970s the sculptor Jean Tinguely had his machine '
'Chaos I put together here.',
look='A large hall of stone and brick right beside the river. It was built on top of the first waterworks of 1871, called '
'the Holly Works after the maker of its pumps.',
accn='148 Lindsey Street, at the foot of Second Street. A brewpub and restaurant: go in as a customer.',
hours='Sun-Thu 11-10, Fri-Sat 11-11',
links=[W('Columbus Pump House'),L('Upland Brewing: Columbus','https://uplandbrewing.com/visit/columbus'),
L('Indiana DNR: Columbus Pump House (PDF)','https://www.in.gov/dnr/historic-preservation/files/hp-columbus-house.pdf')],
arch='Harrison Albright',builder='Dunlap & Company',archw='Wikipedia, from the county history: designed by Harrison Albright, contract let in 1901 to Dunlap and Company of Columbus.',
brick='?',stars='3'),

N('haw-creek-leather-company','Haw Creek Leather Company','Columbus','in','industry','standing',39.19908,-85.92116,'exact','view','walk','','1914–1916',
'The last building left from the tanning trade in Columbus. The company was started in 1910 by Ernest D. Snider and Ed L. Voelz. In the First World War it made '
'leather for the harness of artillery horses. The tannery worked until 1955.',
look='A square two-story brick box on a high basement, built in two halves. One page of the National Register form says the west half went up in 1914 and the east in 1916; another '
'page says the other way round. Bits of wall from the vat house, where the hides soaked, were still there in 1998.',
accn='Southwest corner of First and Washington Streets. Turned into offices in the 1990s: look from the sidewalk.',
links=[NR('da54cf84-179f-4c20-9ecf-bc98d5fe5d19')],
brick='?',stars='2'),

N('first-presbyterian-church-columbus-indiana','First Presbyterian Church','Columbus','in','worship','standing',39.20580,-85.91959,'exact','open','walk','','1871–1885',
'The congregation was chartered in July 1824. Its church was begun in 1871 and took until 1885 to finish. Levi Levering drew it and the Columbus firm of Keller and Brockman '
'built it.',
look='A large brick Victorian Gothic church with a slate roof and a tall spire on the corner, twin pointed doors, round windows and stained glass. The 1980 survey '
'called it unaltered.',
accn='512 Seventh Street, at Franklin Street. An active church: look from the sidewalk, or go to a service.',
hours='?',
links=[DIST,REP(644012,'First Presbyterian at 200 years')],
arch='Levi Levering',builder='Keller & Brockman',archw='The National Register form for the district names both.',
brick='?',stars='2'),

N('old-st-pauls-episcopal-columbus-indiana',"Old St. Paul's Episcopal Church",'Columbus','in','worship','standing',39.20667,-85.92050,'exact','view','walk','','1876',
'A little wooden Gothic church of 1876. The National Register form calls it probably the most remarkable of the old churches in the district and one of the best examples of its style in the '
'state. The Episcopalians moved on, and other congregations have used it since 1960; it was a Unitarian church in 1980.',
look='Upright board-and-batten siding, pointed windows and doors under small roofs of their own, and arched wooden trim in the gables, all unaltered when it was surveyed.',
accn='423 Eighth Street. Look from the sidewalk.',
links=[DIST],brick='no',bcol='none',stars='3'),

N('second-baptist-church-columbus-indiana','Second Baptist Church','Columbus','in','worship','standing',39.20803,-85.90990,'exact','open','walk','','1879; here since 1913',
'A Black congregation founded in 1879 and reorganized in 1882 by the Reverend John R. Miller. In 1913 it bought this building, which had '
'been a theater. The state marker calls the church a social and educational foundation for its members as well as a religious one.',
look='A corner church with a state marker of 1998 beside it.',
accn='1328 Ninth Street, at Reed Street. An active church: look from the sidewalk, or go to a service.',
hours='?',
links=[MK('second-baptist-church','Second Baptist Church')],
brick='?',stars='2'),

N('mckinley-school-columbus-indiana','McKinley School','Columbus','in','school','standing',39.21612,-85.91246,'exact','view','walk','','1892',
'Built as the North Side School in 1892 for about $10,000, and renamed for President McKinley early in the 1900s. Charles F. Sparrell designed it '
'and W. F. Coats built it. It is now McKinley Apartments.',
look='Red brick on rough limestone, in the heavy round-arched manner called Richardsonian Romanesque. Names are cut on the stones that carry the '
'entrance arch, and a tablet over it gives the old name and date. A long wing of 1942 stands behind.',
accn='1198 17th Street, at Home Avenue. Private apartments: look from the sidewalk.',
links=[NR('a2e0be90-b5a3-47db-a813-e21177b11929'),W('McKinley School (Columbus, Indiana)'),SPAR],
arch='Charles F. Sparrell',builder='W. F. Coats',archw='The National Register form names both.',
stone='NORTH SIDE SCHOOL/ERECTED 1892',stonew='Quoted by the National Register form.',
brick='yes',bcol='red',stars='2'),

N('orinoco-furniture-factory','Orinoco Furniture factory','Columbus','in','industry','standing',39.21601,-85.90640,'site','view','walk','','1890',
'The Orinoco Furniture Company built its factory here in 1890. Under William H. Lincoln it sold parlor and library tables and ladies\' desks all over the country. '
'He started the Lincoln Chair Company in 1913. After he died in 1935 the two were joined, and in 1940 everything was sold at auction.',
look='A long old factory block along 17th Street, with a state marker of 2007 that says the buildings have had various uses. How '
'much of it goes back to 1890 is not known.',
accn='1720 17th Street. Private business property: read the marker and look from the sidewalk.',
links=[MK('orinoco-furniture-company','Orinoco Furniture Company')],
brick='?',stars='1'),

N('norbeck-memorial-chapel-atterbury-field','Norbeck Memorial Chapel, Atterbury Army Air Field','Columbus','in','fort','standing',39.25133,-85.89505,'exact','view','drive','','1942–1943',
'Atterbury Army Air Field was thrown up in a few months from the summer of 1942, more than 100 buildings that were not meant to last. It trained glider pilots '
'and the crews of B-25 and B-26 bombers, and by 1944 took in wounded men flown from Europe. Renamed Bakalar Air Force Base in 1954, it '
'closed in 1970 and is now the city airport. This barracks was made into a chapel in the early 1950s.',
look='A wartime barracks building turned chapel, repaired from 1995. It is named for Jeanne Lewellen Norbeck of Columbus, a Women Airforce '
'Service Pilot who died in October 1944 testing a plane that had been marked as unsafe. The state marker for the airfield stands in front.',
accn='2580 Grissom Street, at Middle Road, on the airport grounds. Look from outside. Volunteers from the Atterbury-Bakalar Air Museum, about a third of a mile away at 4742 Ray Boll Boulevard, look after it: ask '
'there about seeing the inside (812-372-4356). The museum is closed until March 4, 2027, then open Thursday to Saturday, 10 to 4.',
links=[MK('atterbury-army-air-field','Atterbury Army Air Field'),L('Atterbury-Bakalar Air Museum','https://www.atterburybakalarairmuseum.org/')],
brick='?',stars='2'),

N('newbern-bridge-columbus-people-trail','Newbern Bridge','Columbus','in','bridge','standing',39.22135,-85.89454,'exact','public','walk','','1910',
'An iron truss made by the Vincennes Bridge Company in 1910. It carried a county road over Clifty Creek near Newbern until November 2014, when it was closed. '
'Rather than scrap it, the county had it taken down in 2015 and set up here over Haw Creek, and walkers have used it since October 2017.',
look='A single span with a top chord bent like a camel\'s back, held together with pins at the joints. It is painted red and carries the paved People Trail.',
accn='On the Columbus People Trail, a public path, at the edge of Lincoln Park. Park in the lot just west of the bridge and walk a minute.',
th=[39.22158,-85.89527],thn='Lincoln Park lot',
links=[L('Bridges & Tunnels: the bridges of Bartholomew County','https://bridgestunnels.com/2025/12/16/the-bridges-of-bartholomew-county-indiana'),
L('INDOT: Bartholomew 26','https://secure.in.gov/indot/current-programs/green-initiatives/historic-bridges-marketing-program/bartholomew-26')],
builder='Vincennes Bridge Company',archw='Bridges & Tunnels names the maker.',
brick='no',bcol='none',stars='2'),

N('new-hope-bridge-columbus-indiana','New Hope Bridge','Columbus','in','bridge','standing',39.25950,-85.92239,'exact','public','drive','','1913',
'A two-span steel bridge on County Road 400 North over the Flatrock River. The National Register form thinks its steel most likely came from Caldwell and Drake of Columbus, the firm that '
'built the domed West Baden Springs Hotel, but found no contract to prove it. It shut in 1990, was repaired, and reopened on June 12, 1999.',
look='Two Pratt trusses end to end, one lane wide, meeting on a concrete pier in the river with 1913 raised on it.',
accn='An open one-lane county road about four miles north of downtown. There is no parking area beside it.',
links=[NR('6464bed6-c720-4059-9f46-978cab641a88'),L('Bridges & Tunnels: New Hope Bridge','https://bridgestunnels.com/location/new-hope-bridge')],
builder='Joseph T. Meredith',archw='The National Register form: Joseph T. Meredith won the contract of 1911 that covered the abutments and pier. The maker of the steel is not on record.',
brick='no',bcol='none',stars='2'),

N('pugh-ford-bridge-indiana','Pugh Ford Bridge','Clifford','in','bridge','standing',39.33373,-85.86422,'exact','view','drive','','1911',
'This bridge replaced a concrete arch bridge that lasted about a year. In February 1910 the Flatrock River washed out two spans of the new arches, and the trade paper Engineering News '
'looked into it: the piles that should have been under a pier had been left out. The county bought steel instead, $3,400 for the trusses and $1,050 for the '
'concrete, and hired a man to watch every step of the work.',
look='Two steel trusses of 128 feet each, joined with pins, on a concrete pier in the river, with fields all round.',
accn='County Road 900 North, northwest of Clifford. Closed since May 2025, with repairs put at over $6 million: look from the road at the barrier and do not go onto the bridge.',
links=[NR('2f8a6084-7a35-4c98-9bfd-b04611ed6dd1'),L('Bridges & Tunnels: Pugh Ford Bridge','https://bridgestunnels.com/location/pugh-ford-bridge')],
builder='Elkhart Bridge & Iron Company; National Concrete Company',archw='The National Register form: Elkhart made the steel, National Concrete of Indianapolis the abutments and pier.',
brick='no',bcol='none',stars='2'),

N('david-aikens-house','David Aikens House (The Old Manse)','Columbus','in','house','standing',39.17440,-85.92986,'exact','view','drive','','1877',
'A farmhouse with its paperwork. The contract and the builder\'s specifications survive, so we know that Keller and Brockman put it up between April and September 1877 '
'for $2,250. The farm ran 266 acres from the road back to the river.',
look='A two-story red brick Italianate house under old trees, facing the road and the railroad. The county fairground across the way was the county poor farm.',
accn='2325 Jonesville Road (State Road 11), about two miles southwest of downtown. A private home: look from the road.',
links=[NR('8e4bb659-6701-41af-b3f9-33d29b9aaf53')],
builder='Keller & Brockman',archw='The National Register form quotes the contract of 1877.',
brick='yes',bcol='red',stars='2'),

N('dw-heagy-farm','D. W. Heagy Farm','Columbus','in','farm','standing',39.17032,-85.95644,'exact','view','drive','','1879–1912',
'The house of a big farm that is now a wooded hill with a new subdivision next door. The brick house is from 1879 and the barn from 1912, when the farm was a dairy.',
look='A two-story brick house in the shape of a cross, with sawn wooden scrollwork on its porches. Behind it are a milk house, sheds, a large German bank barn, a silo '
'without its roof, and a concrete trough marked D.W.H. and 1930.',
accn='South side of County Road 200 South (the old Cox Crossing Road), southwest of Columbus. Private: look from the road. The trees hide most of it in summer, and the barn stands well back.',
links=[NR('db020648-b389-4616-967b-60e3b44962be'),W('D. W. Heagy Farm')],
brick='?',stars='2'),

N('elnora-daugherty-farm','Elnora Daugherty Farm','Columbus','in','farm','standing',39.12845,-85.86152,'exact','view','drive','','c.1890–1937',
'A fancy farmhouse of 1892 in open fields. The farm raised tobacco: the older barn, from about 1890, was made over for curing it about 1920 and a new tobacco '
'barn was built in 1937.',
look='A Queen Anne house of clapboards, fish-scale and diamond shingles under its original slate roof, with cast iron cresting along the gables. The National Register form of 1992 '
'also lists a gas pump of about 1920 and a row of old silver maples. The satellite picture shows the house and only small buildings near it now, so the big barns may be gone.',
accn='5541 East County Road 500 South, on the south side of the road. A private home: look from the road.',
links=[NR('004234cf-2c69-4613-9b40-6d764c8348f9')],
brick='no',bcol='none',stars='2'),

N('william-gant-farm','William R. Gant Farm','Columbus','in','farm','standing',39.14659,-85.87970,'exact','view','drive','','c.1864',
'A plain brick farmhouse of about 1864 in the Greek Revival style, still with its farm fields round it.',
look='Two stories of brick with a two-story gallery on the side wing, about 75 feet back from the road. Behind is a gambrel-roofed barn of about 1918, since covered in vinyl.',
accn='West side of County Road 175 East, south of Columbus. A private home: look from the road.',
links=[NR('098975c2-4cbe-499a-a57e-4e15d09a8a71')],
brick='?',stars='2'),

N('newsom-marr-farm','Newsom-Marr Farm','Columbus','in','farm','standing',39.15452,-85.88372,'exact','view','drive','','c.1860–1864',
'The Newsoms were Quakers from North Carolina who left because they were against slavery. They were starting this house in 1863 when word came that General Morgan\'s Confederate raiders were '
'on the way, and the family story is that they hid the building materials. The raiders turned east and never got here. The house was finished in 1864.',
look='A brick Italianate house alone in the fields, with a barn of hewn timber from about 1860 and other old farm buildings.',
accn='West side of County Road 150 East, just south of 300 South. Private, and the house is about 200 feet from the road: look from there.',
links=[NR('e8f8f909-051c-4742-94fd-042ac5f24952')],
brick='?',stars='2'),

N('james-marr-farm','James Marr House and Farm','Columbus','in','farm','standing',39.25621,-85.88070,'exact','view','drive','','1871',
'The bricks of this house were fired on the farm. It was finished in 1871 at a cost of $4,596.08, for the James Marr who later bought the house in town that is now the county museum. The barn and shed of hewn beams are '
'older than the house, and the big barn is from 1901.',
look='A square two-story brick house with walls 14 inches thick, a slate roof, a smokehouse and a wash house among a whole village of farm buildings. In 1980 busy Marr Road ran 25 feet from it; the road has since been moved away.',
accn='East of Marr Road, across from the airport, at the end of a private tree-lined lane. Private: the lane is not open, so all you get is the view across the fields from Marr Road.',
links=[NR('aff0bc73-1054-4a9e-b0cd-be13eee6d827'),W('James Marr Farm')],
brick='?',stars='2'),

N('lowell-mills-indiana','Lowell Mills','Columbus','in','town','gone',39.23953,-85.97257,'area','public','drive','','1830–1880',
'A mill village on the Driftwood River, with two grist mills, a sawmill, a woolen mill, a cooper\'s shop, a shoemaker, a distillery, an inn and a store. It did well from 1830 to 1880. When the mills '
'closed, the people left and the town was abandoned.',
look='A state marker of 1988, the river, and fields where the village was. No remains of it are known, and none show from the air.',
accn='At the Driftwood River public access site, Lowell Road at County Road 325 West, west of Columbus. The gravel lot by the river is public; the fields round it are private.',
links=[MK('lowell-mills','Lowell Mills')],
brick='?',stars='1'),

N('hope-historic-district-indiana','Hope','Hope','in','town','standing',39.30350,-85.77100,'site','public','walk','','1830–1930s',
'Martin Hauser brought a party of Moravians here from North Carolina in 1830. They called the place Goshen, and changed it to Hope in 1834 when it got a post office. '
'It is the only town in Indiana the Moravians settled. Its square was laid out in 1836, and the first rural mail route in Indiana, the second in the country, started from here.',
look='On the square are a bandstand, a tiny museum of rural mail carriers, and a log cabin with 1837 carved in one of its logs, found inside a farmhouse being torn down northeast of town in 1973 and rebuilt here from 1974. '
'Off the square, look for the Methodist church of 1887 at 430 Washington Street, built in a Swiss chalet manner from a catalog plan, the yellow brick school of 1906 at 541 Washington, and '
'the Spaugh Garage of 1915 at 313 Washington, home of the man who painted yellow bands on poles to mark the Yellow Trail for early drivers.',
accn='The square and sidewalks are open. The Yellow Trail Museum at 644 Main Street, in a hardware store of 1881, lists April to November, Tuesday and Thursday 1 to 5, Saturday 12 to 4, or by appointment at 812-546-8020. Houses are private.',
links=[HOPE,L('Town of Hope','https://www.townofhope.org/?p=1443'),HOPEIR],
brick='some',bcol='mixed',stars='3'),

N('hope-moravian-church-gods-acre',"Hope Moravian Church and God's Acre",'Hope','in','worship','standing',39.30003,-85.77220,'exact','public','walk','','1833, 1875',
'The church the town grew up round. This building is from 1875, by the contractor L. W. Weisner, with the parsonage of the same year beside it. A girls\' seminary stood here from 1866 to 1881. West of the church is God\'s Acre, the burial ground, laid out in 1833, or in 1843 by the '
'county survey. In the old part everybody has the same kind of flat stone.',
hook='A cemetery where people lie by age and calling, not by family, under stones that are all alike.',
look='A brick Gothic church with bands of stone and battlements on its tower. In the cemetery the dead lie in nine sections: bachelors, spinsters, married men, married women, young single men, young single women, boys, girls and '
'paupers. A double row of spruces begun in the 1870s leads in. At Easter the congregation walks out to it at dawn. The newer part of the cemetery has family plots and ordinary stones.',
accn='202 Main Street, at the south end of town. The cemetery is open ground by day: stay on the paths and off the stones. The church opens for services; the congregation listed worship at 10 on Easter Sunday 2026; ask the church for other times.',
links=[HOPE,L('Hope Star-Journal: Hope Moravian Church','https://hsjonline.org/news/2018/apr/04/hope-moravian-church/'),HOPEIR],
builder='L. W. Weisner',archw='The National Register form names L. W. Weisner as contractor.',
brick='?',stars='3'),

N('simmons-school-hope-indiana','Simmons School','Hope','in','school','standing',39.29308,-85.77002,'exact','ask','walk','','c.1879',
'A one-room brick school that ended up inside a modern one. The site was given for a log school in 1837, and this building went up about 1879 and closed in 1907. The high school was later built round it, and the little school was restored in the courtyard. '
'For over 25 years more than 1,500 pupils a year have come to spend a school day as it was in 1892.',
look='A small gabled brick schoolhouse with its old bell, given back by the Simmons family.',
accn='9273 North State Road 9, in the courtyard of Hauser Junior-Senior High School, south of Hope. You cannot walk in or see it from the road: ask through the school\'s website about a visit.',
links=[L('Simmons School','https://www.simmonsschool.org/'),HOPEIR],
brick='?',stars='3'),

N('hartsville-college-site','Hartsville College','Hartsville','in','school','gone',39.26791,-85.69848,'site','public','drive','','1850–1898',
'A college in a village, run by the United Brethren Church and open to women and men from its start as Hartsville Academy in 1850. Milton Wright taught theology here in 1868 and 1869. He had met Susan Koerner here in 1853, when both were students, and their sons Wilbur and Orville built the first airplane. The college closed in 1897. '
'At the end of January 1898 somebody poured coal oil on the floor and burned it down. Huntington University counts itself its successor.',
hook='The parents of the Wright brothers met at this college.',
look='Nothing of the college stands. It began at this square and moved about four blocks south around 1865. A state marker is at the southeast corner of the square. At the southwest corner another tells of Barton W. Mitchell of the 27th Indiana, buried in Hartsville, '
'who on September 13, 1862 found General Lee\'s lost orders in a Maryland field, just before the Battle of Antietam.',
accn='The Hartsville town square, on State Road 46. Open ground with street parking. The second campus is not marked on the ground.',
links=[MK('hartsville-college','Hartsville College'),W('Hartsville, Indiana'),MK('private-barton-w-mitchell','Private Barton W. Mitchell')],
brick='?',stars='2'),

N('clifty-creek-bridge-46-hartsville','Clifty Creek Bridge (County Bridge 46)','Hartsville','in','bridge','standing',39.26376,-85.70475,'exact','public','drive','','1911',
'An iron truss bridge of 1911 by the Brookville Bridge Company, called outstanding of its kind by the county\'s survey of old buildings. It was rebuilt in 1995 and still carries cars.',
look='A single Pratt truss, high enough that you drive through it, over a wooded bend of Clifty Creek at the edge of Hartsville.',
accn='County Road 410 North (400 North in the survey), just northwest of Hartsville. An open public road with a weight limit. The inspection of May 2024 rated the bridge poor, so expect repairs or a closing.',
links=[HOPEIR,L('Bridge Lookup: the federal inspection record','https://bridgelookup.com/bridge/147614')],
builder='Brookville Bridge Company',archw='The county Interim Report names the maker.',
brick='no',bcol='none',stars='2'),

N('clifty-creek-bridge-47-newbern','Clifty Creek Bridge (County Bridge 47)','Hope','in','bridge','standing',39.29215,-85.69570,'exact','view','drive','','c.1910–1920',
'A small truss bridge with riveted joints where most of its age used pins, which the county survey calls rare in Indiana. The survey dates it 1916 to 1920 and names two makers, the Caldwell and Drake Iron Works of Columbus and the Brookville Bridge Company; a federal list says 1910.',
look='A Pratt truss over Clifty Creek in the woods.',
accn='County Road 1150 East, between Hope and Hartsville. One map shows it closed to cars and another source as open with a weight limit, so look from the road and obey any barrier.',
links=[HOPEIR],
builder='Caldwell & Drake Iron Works; Brookville Bridge Company',archw='The county Interim Report credits both.',
brick='no',bcol='none',stars='2'),

N('sand-creek-friends-church-azalia','Sand Creek-Azalia Friends Church','Azalia','in','worship','standing',39.08600,-85.84455,'site','open','drive','','late 1800s',
'Quakers laid out Azalia in 1831, and The Republic says the village was a secret stop on the Underground Railroad. Its Friends church had stood nearly 150 years when the paper wrote about it in 2024. A fire in the annex, reported in March 2025, filled the '
'sanctuary with smoke; services moved to the rebuilt annex while the rest was repaired.',
look='A country church with stained glass windows, in a village of a few streets.',
accn='13275 South County Road 350 East, Azalia. Look from the road, or go to a service.',
hours='?',
links=[REP(666549,'Sand Creek-Azalia Friends'),L('Hope Star-Journal, March 2025: fire at the church','https://hsjonline.org/news/2025/mar/11/ghosts-of-sundays-past/')],
brick='?',stars='2'),

N('old-perry-county-courthouse-cannelton','Old Perry County Courthouse','Cannelton','in','gov','standing',37.91222,-86.74083,'exact','open','walk','','1896',
'A courthouse built as a move in a fight. Tell City wanted the county seat and had put up a building of its own for it, while Cannelton was still using a schoolhouse of 1855 whose courtroom floor shifted during a trial. The people of Cannelton paid about $30,000 for this one and sold it to '
'the county for a dollar. They kept the seat until 1994. It is now the county museum.',
look='Yellow pressed brick with Bedford limestone trim on a sandstone base, in what the museum calls the French Renaissance style.',
accn='125 South Seventh Street. Run by the Perry County Museum; free. Closed on Father\'s Day and the Sunday of Labor Day weekend. Call 812-548-6781 for other times.',
hours='Sundays 1-3, June-October; or by appointment',
links=[L('Perry County Museum: visit','https://www.perrycountymuseum.org/visit'),L('Perry County Museum: about','https://www.perrycountymuseum.org/about'),
L('Ted Shideler: the Perry County courthouse','https://tedshideler.com/2023/03/02/the-perry-county-indiana-courthouse-1897-1994/')],
arch='John Bacon Hutchings',archw='Ted Shideler\'s page on the courthouse names John Bacon Hutchings of Louisville.',
brick='no',bcol='buff',stars='3'),

N('hamilton-county-sheriffs-residence-jail',"Hamilton County Sheriff's Residence and Jail",'Noblesville','in','jail','standing',40.04598,-86.01440,'exact','open','walk','','1875–1876',
'The sheriff\'s family lived in the front of this house and the prisoners in the back. More than 30 sheriffs and their families had it before the jail closed in 1977. D. C. Stephenson, the Ku Klux Klan leader whose murder trial was held at the courthouse next door in 1925, was locked up here, '
'and Atlas Obscura says Charles Manson was too.',
look='Red brick and limestone in the Second Empire style, with a three-story tower that has lost its mansard cap. Inside are the family rooms and the cells.',
accn='810 Conner Street, on the courthouse square. The museum of the Hamilton County Historical Society; free. A local magazine gives noon to 5, so check first.',
hours='Fri-Sat 11-3',
links=[L('Hamilton County Historical Society','https://www.hamiltoncoinhs.com/'),W('Hamilton County Courthouse Square'),
L('Atlas Obscura: Hamilton County Museum','https://atlasobscura.com/places/hamilton-county-museum-of-history-old-sheriffs-residence-and-jail')],
brick='yes',bcol='red',stars='3'),

N('switzerland-county-old-jail-vevay','Old Switzerland County Jail','Vevay','in','jail','standing',38.74758,-85.06905,'site','view','walk','','c.1875',
'A stone box of a jail behind the courthouse, up by 1876. The blue limestone came from quarries at Bennington in the same county. The sheriff\'s brick house was built onto it later and was taken away when the square was repaired in 2004 and 2005.',
look='Two stories of squared stone under a hipped roof, with one steel door and about six cells inside. In the northwest corner of the square is an older oddity: a six-sided brick privy with six doors.',
accn='On the north corner of the courthouse square. The square is open; the jail is not known to open to visitors, so look from outside.',
links=[NR('f886b5ec-ca42-46dc-8d22-b510bd65fe9a')],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
 'columbus-historic-district-indiana':'The middle of the old business blocks on Washington Street, read from the satellite picture; the district spreads many blocks round it.',
 'old-columbus-city-hall-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'irwins-bank-building-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'zaharakos-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'crump-theatre-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'ulrich-bakery-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'irwin-house-gardens-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'mcewen-samuels-marr-house':'The building at the address or spot the sources give, read from the satellite picture.',
 'cerealine-building-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'columbus-pump-house-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'haw-creek-leather-company':'The building at the address or spot the sources give, read from the satellite picture.',
 'first-presbyterian-church-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'old-st-pauls-episcopal-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'second-baptist-church-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'mckinley-school-columbus-indiana':'The building at the address or spot the sources give, read from the satellite picture.',
 'orinoco-furniture-factory':"The old factory block at the state marker's address, 1720 17th Street, on the satellite picture. Which part is from 1890 is not known.",
 'norbeck-memorial-chapel-atterbury-field':'The building OpenStreetMap names as the chapel, at Middle Road and Grissom Street where the state marker puts it, checked on the satellite picture.',
 'newbern-bridge-columbus-people-trail':'The bridge at the address or spot the sources give, read from the satellite picture.',
 'new-hope-bridge-columbus-indiana':'The bridge at the address or spot the sources give, read from the satellite picture.',
 'pugh-ford-bridge-indiana':'The bridge at the address or spot the sources give, read from the satellite picture.',
 'david-aikens-house':'The building at the address or spot the sources give, read from the satellite picture.',
 'dw-heagy-farm':'The building at the address or spot the sources give, read from the satellite picture.',
 'elnora-daugherty-farm':'The building at the address or spot the sources give, read from the satellite picture.',
 'william-gant-farm':'The building at the address or spot the sources give, read from the satellite picture.',
 'newsom-marr-farm':'The building at the address or spot the sources give, read from the satellite picture.',
 'james-marr-farm':'The building at the address or spot the sources give, read from the satellite picture.',
 'lowell-mills-indiana':'The public access lot by the river where the state marker stands. The village itself was spread round here and nothing of it shows.',
 'hope-historic-district-indiana':'The middle of the town square, read from the satellite picture.',
 'hope-moravian-church-gods-acre':'The building at the address or spot the sources give, read from the satellite picture.',
 'simmons-school-hope-indiana':'The small gabled roof inside the courtyard of the school at the address, on the satellite picture.',
 'hartsville-college-site':'The town square, where the state marker stands and the college began. The second campus, about four blocks south, was not located.',
 'clifty-creek-bridge-46-hartsville':'The bridge at the address or spot the sources give, read from the satellite picture.',
 'clifty-creek-bridge-47-newbern':'The bridge at the address or spot the sources give, read from the satellite picture.',
 'sand-creek-friends-church-azalia':"Between two buildings at the church's address on the satellite picture; which of them is the older church could not be told from above.",
 'old-perry-county-courthouse-cannelton':'The building at the address or spot the sources give, read from the satellite picture.',
 'hamilton-county-sheriffs-residence-jail':'The building at the address or spot the sources give, read from the satellite picture.',
 'switzerland-county-old-jail-vevay':'The building at the address or spot the sources give, read from the satellite picture.',
}
