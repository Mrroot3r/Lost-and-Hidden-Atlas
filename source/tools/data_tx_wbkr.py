#!/usr/bin/env python3
# Burnet County, Texas (Burnet, Marble Falls, Bertram and the country between), and four caves, canyons and rocks in Arkansas,
# Oklahoma and Texas that waited in the leads, batch tx_wbkr, December 27, 2026. Sources: Texas Historical Commission marker
# texts, the Historical Marker Database, the Fort Croghan, Falls on the Colorado and cave operators' own pages, Texas Parks
# and Wildlife, the Living New Deal, SAH Archipedia, the National Register form for the Roper Hotel, the Highland Lakes
# visitor pages, DailyTrib.com and Texas Escapes. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def TH(n,t='Texas Historical Commission marker text'): return L(t,'https://atlas.thc.texas.gov/Details/%d'%n)
def HM(n,t='Historical Marker Database'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)

BATCH={'key':'tx_wbkr','label':'Texas: Burnet County','added':'2026-12-27 07:23'}

PLACES=[
N('fort-croghan-burnet','Fort Croghan','Burnet','tx','fort','standing',30.75698,-98.23760,'site','open','walk','','1849',
'An army post on the frontier line, set up on March 18, 1849 by Company A of the Second Dragoons and named for Colonel George '
'Croghan. The troops left in December 1853. A state marker says it had eight buildings. During the Civil War the stone one held '
'Confederate gunpowder, which is why it is called the Powder House.',
look='A park of small old buildings on a paved path, beside a museum. The museum says two of the eight historic structures belonged to '
'the fort and six were brought here from elsewhere in the county. The Powder House is the only all-stone one from the fort. Around it stand log and '
'stone cabins of the 1850s and 1860s, a stage stop of about 1855 and a blacksmith shop. A millstone from the vanished Mormon Mill is kept here.',
accn='703 Buchanan Drive (Highway 29), on the west side of Burnet. Run by the Burnet County Heritage Society. Free, donations welcome.',
hours='Second weekend of April to second weekend of October, Thursday to Saturday 10 a.m. to 4 p.m.',
links=[L('Fort Croghan Museum','https://www.fortcroghan.com/about'),L('Burnet County history pages: Fort Croghan','https://txgenwebcounties.org/burnet/ftcroghan.html'),
HM(279805,'Historical Marker Database: the stone building'),HM(279817,'Historical Marker Database: the stage stop'),
L('A visit to Burnet','https://news.yahoo.com/burnet-bound-spooky-jail-texas-110020059.html')],
brick='no',stars='3'),

N('airy-mount-barn-burnet','Airy Mount barn','Burnet','tx','barn','standing',30.75471,-98.20824,'exact','view','drive','','early 1880s',
'The stone barn of Airy Mount, the homestead of Adam Rankin Johnson, a Confederate general and later '
'the founder of Marble Falls. In 1882 he gave land for the railroad that later carried the granite for the Texas Capitol. The barn stayed in his family until 1915.',
look='A long stone barn with a small round structure at one corner, on a rise south of the highway. A property listing gives the Johnson house beside it as 1884. Newer '
'parking areas run between the buildings. The same listing said the inside of the barn was unfinished and being readied for events.',
accn='1819 East Polk Street, about a mile east of town off Highway 29. Private property: see it from the road unless a business there is open.',
links=[TH(5053009695),HM(27397)],
brick='no',stars='2'),

N('vandeveer-building-burnet','Old Masonic Lodge (Logan Vandeveer building)','Burnet','tx','lodge','standing',30.75584,-98.22692,'site','view','walk','','1854',
'The oldest commercial building in Burnet. Logan Vandeveer, a veteran of San Jacinto who sold beef to Fort Croghan and became the '
'first postmaster, built it of native stone in 1854. He kept a store on the ground floor, and Valley Lodge No. 175 met upstairs from 1855 to 1969.',
look='A two-story building of local stone a block south of the courthouse square. Interior not checked.',
accn='313 South Main Street. The state marker says the lodge still owned it. Look from the sidewalk.',
links=[TH(5053009739),L('Burnet County historical markers','https://txgenwebcounties.org/burnet/markers.html')],
builder='Logan Vandeveer',archw='The state marker text says Logan Vandeveer built it in 1854.',
brick='no',stars='3'),

N('badger-building-burnet','Badger Building','Burnet','tx','shop','standing',30.75684,-98.22610,'exact','open','walk','','c.1883',
'A stone store on the courthouse square, built about 1883 for Dr. W. H. Westfall and Captain Brandt Badger. Westfall was one of '
'the three quarry owners who gave the granite for the Texas Capitol. It was a drugstore first, the Burnet National Bank from 1903 to the 1930s and the post office from 1948 to 1959.',
look='Two stories of limestone on the corner. A winery opened its tasting room here in 2019 after a restoration, with a new building in 1920s style next door.',
accn='229 South Pierce Street, on the courthouse square.',
hours='?',
links=[TH(5053009696),L('Winery opening, 2019','https://wineindustryadvisor.com/2019/09/16/wedding-oak-winery-opens-new-hospitality-center-in-burnet-texas')],
brick='no',stars='2'),

N('rocky-rest-burnet','Rocky Rest','Burnet','tx','house','standing',30.75450,-98.22998,'exact','view','drive','','1860',
'A frontier house of hand-hewn stone and logs, built in 1860 by Adam R. Johnson, who later became a Confederate general and founded Marble Falls. The state marker says the '
'high windows and thick walls were for defense against raids. It once held a school.',
look='A low red-roofed stone house among oaks, with later wings behind. The marker is over the front door. Interior not checked.',
accn='404 South Water Street, set back west of Hamilton Creek and reached from Oakland Drive. No source read says it opens, so treat it as private and do not go up the drive.',
links=[TH(5053009744),HM(27698)],
builder='Adam R. Johnson',archw='The state marker text says it was built in 1860 by Adam R. Johnson.',
brick='no',stars='2'),

N('park-road-4-burnet','Park Road 4','Burnet','tx','park','standing',30.69150,-98.25540,'site','public','drive','','1934–1942',
'A parkway of about fifteen miles through the hills, from US 281 past Longhorn Cavern and Inks Lake to Highway 29. The Civilian Conservation Corps began it in the 1930s '
'to bring visitors to the cavern, and relief crews and the state highway department finished it by about 1942. The whole road is on the National Register of Historic Places.',
look='The pin is at the east entrance on US 281, where the road starts between stone portals. Along the way look for rough stone bridges, guard walls, '
'retaining walls, two parking overlooks and dozens of small stone culverts. The road bends round big live oaks that the builders kept.',
accn='A public road, always open. Longhorn Cavern and Inks Lake State Park along it have their own hours, and Inks Lake charges an entrance fee. Use the overlooks to stop, not the bridges.',
links=[W('Texas Park Road 4'),L('Inks Lake State Park history','https://tpwd.texas.gov/state-parks/inks-lake/history'),
L('Living New Deal','https://livingnewdeal.org/projects/longhorn-cavern-state-park-marble-falls-tx/'),
L('Park Road 4 on Waymarking','https://www.waymarking.com/waymarks/WM12GZN_Park_Road_4_Burnet_TX')],
arch='Merrill E. DeLonge',builder='Civilian Conservation Corps, Company 854',
archw='The National Register record names Merrill E. DeLonge first among its designers; Texas Parks and Wildlife says Company 854 of the Civilian Conservation Corps built the parkway.',
brick='no',stars='3'),

N('highway-29-truss-bridge-inks-lake','Old Highway 29 Bridge','Buchanan Dam','tx','bridge','standing',30.74818,-98.39797,'exact','public','walk','','1937',
'Four steel truss spans in a row over the Colorado River, just below Buchanan Dam. The bridge took the place of one at Bluffton that was about to go under Lake Buchanan. '
'Work began on February 4, 1937 and ended on September 30, about 45 days early. A new bridge took the traffic in the 2000s and this one was kept for walkers.',
look='A roadway through steel trusses, 1,379 feet long with the approaches, standing on a granite ledge. From the deck you look down Inks Lake. '
'The present highway bridge runs alongside.',
accn='Kept as a public footbridge, off Highway 29 at Inks Lake. A newspaper account of 2010 describes parking at both ends.',
links=[W('State Highway 29 Bridge at the Colorado River'),L('Bridges and Tunnels','https://bridgestunnels.com/location/buchanan-dam-bridge/'),L('Living New Deal','https://livingnewdeal.org/sites/state-highway-29-bridge-at-the-colorado-river-burnet-tx/')],
builder='Austin Bridge Company',archw='The Living New Deal page names the Austin Bridge Company of Dallas as contractor, with trusses by Pittsburgh-Des Moines Steel.',
brick='no',stars='3'),

N('buchanan-dam-tx','Buchanan Dam','Buchanan Dam','tx','water','standing',30.75141,-98.41824,'site','view','drive','','1931–1937',
'A dam almost two miles long across the Colorado River, called the longest multiple-arch dam in the world by a local paper. A private power company began it in 1931 as Hamilton Dam '
'and went bankrupt in April 1932. The Lower Colorado River Authority was created in 1934 and finished the job, in 1937 by most accounts and in November 1938 by one. About 1,800 people worked here, some for 40 cents an hour.',
look='A long row of arches leaning into the lake, with buttresses between them on the downstream side and the powerhouse below. The town of Old Bluffton lies under the lake.',
accn='Off Highway 29 on the Burnet and Llano county line. The river authority owns it. Look from public ground at the lake; whether the visitor center and the walkway on top are open was not settled, so ask first.',
links=[HM(293209),W('Buchanan Dam'),L('Living New Deal','https://livingnewdeal.org/sites/buchanan-dam-colorado-river-burnet-tx/'),L('DailyTrib.com on the dam','https://www.dailytrib.com/?p=113506')],
conf='mixed',brick='no',stars='4'),

N('roper-hotel-marble-falls','Roper Hotel','Marble Falls','tx','hotel','standing',30.57141,-98.27588,'exact','view','walk','','c.1888',
'A railroad town hotel built about 1888 by George and Elizabeth Roper, a year after Marble Falls was laid out. It had eighteen rooms, and Governor James S. Hogg was a '
'frequent guest. Later it was the Central Hotel and then the Francis House.',
look='Two stories of local brick under a hipped roof, with a double gallery across the front, sawn wood railings, and sills and lintels of rough pink granite. The brick was painted over later. '
'The National Register form calls it buff brick and a survey of Texas buildings calls it rose. It has held offices in recent years.',
accn='707 Third Street, at US 281. Private business premises: look from the sidewalk.',
links=[L('National Register form (PDF)','https://atlas.thc.texas.gov/NR/pdfs/80004083/80004083.pdf'),L('SAH Archipedia','https://sah-archipedia.org/buildings/TX-01-BT18'),W('Roper Hotel')],
builder='George Calvin Roper',archw='The National Register form says George Calvin Roper and Elizabeth Roper built it.',
conf='mixed',brick='no',bcol='painted',stars='3'),

N('old-granite-school-marble-falls','Old Granite School (Falls on the Colorado Museum)','Marble Falls','tx','school','standing',30.58301,-98.28624,'exact','open','walk','','1891',
'A two-story granite school finished in 1891 for the Marble Falls Alliance University on land from the town\'s founder. The university failed and the building went at a sheriff\'s sale the same year. '
'Voters bought it for a public school in 1908, and children had lessons here until 1987. One local guide gives 1908 as the year it was built.',
look='Rough pink granite from Granite Mountain under a red roof, now in the middle of a modern school campus. The museum inside has a partial copy of the Mormon Mill and a bison skeleton found in the area.',
accn='2001 Broadway. Run by the Falls on the Colorado Museum.',
hours='Monday to Saturday 10 a.m. to 2 p.m.',
links=[L('Falls on the Colorado Museum','https://www.fallsmuseum.org/'),TH(5053009731),L('101 Highland Lakes','https://101highlandlakes.com/?p=254759')],
conf='mixed',brick='no',stars='3'),

N('marble-falls-calaboose','Marble Falls calaboose','Marble Falls','tx','jail','standing',30.57160,-98.27870,'area','view','walk','','early 1900s',
'A tiny town lockup of poured concrete with two cells and about 240 square feet of floor. The date it was built is not on record. A writer who hunts small Texas jails puts it in the early twentieth century, going by the way the concrete was poured.',
look='Bare concrete walls that rise above the roof, a chimney, and slit windows with eight iron bars each. The metal door carries the names of two makers, Shunk of Bucyrus, Ohio, and the Southern Plow Company of Columbus, Georgia.',
accn='Owned by the city, and locked when the source visited. On Second Street across from the chamber of commerce, which is at number 916. Trees hide it on the aerial, so the pin marks the spot only roughly.',
links=[L('Tiny Texas Jails','https://www.tinytexasjails.com/?p=8025')],
brick='no',stars='2'),

N('marble-falls-1910-post-office','Old Post Office','Marble Falls','tx','post','standing',30.57076,-98.27785,'site','view','walk','','1910',
'A small post office of poured concrete. William P. Cochran built it in 1910 and rented it to the government, which used it until about 1950.',
look='A plain front with a double door in the middle, a glass transom over it, a simple cornice and a stone parapet.',
accn='115 Main Street, near the lake end of the old downtown. Look from the sidewalk.',
links=[HM(27396)],
builder='William P. Cochran',archw='The state marker text says William P. Cochran had it built in 1910.',
brick='no',stars='2'),

N('otto-ebeling-house-marble-falls','Otto Ebeling House','Marble Falls','tx','house','standing',30.57317,-98.27177,'exact','view','walk','','after 1891',
'The house of banker Otto Ebeling, built after 1891 while the granite boom was making Marble Falls. After he sold it in 1913 it served for a time as a nursing home and as a photographer\'s studio.',
look='An Eastlake Victorian with bay windows edged in stained glass, under tall trees on a corner. Interior not checked.',
accn='601 Avenue F. Private: look from the street.',
links=[TH(5053009710)],brick='?',stars='2'),

N('christian-matern-house-marble-falls','Christian-Matern House','Marble Falls','tx','house','standing',30.57439,-98.27173,'exact','view','walk','','1892',
'Built in 1892 for George Christian, one of the ten owners of the company that laid out Marble Falls, and Juliet Johnson, the founder\'s daughter. The Matern family bought it in 1908 and kept it for 51 years.',
look='A Queen Anne house with projecting bays and a good deal of turned and sawn wood, on an open corner lot. Interior not checked.',
accn='603 Seventh Street, a block north of the Ebeling house. Private: look from the street.',
links=[TH(5053009706),L('SAH Archipedia','https://sah-archipedia.org/buildings/TX-01-BT20')],brick='?',stars='2'),

N('brandt-badger-house-marble-falls','Brandt Badger House','Marble Falls','tx','house','standing',30.56849,-98.28623,'exact','view','drive','','1888',
'A granite house made from leftovers of the Texas Capitol. Brandt Badger, one of the founders of Marble Falls, built it in 1888 with quarry rubble from Granite Mountain, broken off when the Capitol blocks were shaped. His family kept it until 1943.',
look='A red-roofed house of rough pink granite in wide lawns, with eight rooms and six fireplaces. Interior not checked.',
accn='404 South Avenue M. Private and well back from the street: look from the road.',
links=[TH(5053009701),HM(27425)],
builder='Brandt Badger',archw='The state marker text says Brandt Badger built it in 1888.',
brick='no',stars='3'),

N('marble-falls-depot','Marble Falls Depot','Marble Falls','tx','rail','standing',30.57672,-98.27291,'exact','view','drive','','1893',
'The depot of the Austin and Northwestern Railroad, put up in 1893 on the line that hauled granite. Passenger trains stopped in 1937 and the depot closed in 1968. It was moved to this spot in 1976 and spent years as the visitor center.',
look='A small depot beside US 281, under trees. Local bus company vehicles have been parked round it on recent aerial pictures.',
accn='801 US 281. It has been used as a bus station. Look from the outside.',
links=[TH(5053009729),HM(27598)],brick='?',stars='2'),

N('granite-mountain-marble-falls','Granite Mountain','Marble Falls','tx','mine','standing',30.59262,-98.29906,'site','view','drive','','1880s',
'A bare dome of solid pink granite covering 180 acres, still being cut. The stone for the Texas Capitol came from here: when the state turned down limestone from outside Texas in 1885, the three owners gave the granite, and a special track was laid to haul it. '
'About 15,700 carloads went to Austin. The Galveston seawall is made of it too.',
look='From the roadside park you see cut faces, stacks of blocks and the pink dome behind them. The state marker of 1936 is here, with shaded tables. The marker calls it the largest quarry of its kind in the country.',
accn='Roadside park on the north side of FM 1431, about a mile west of town. The quarry is private and working: look from the park and do not go past it.',
links=[TH(5053009717),HM(258784),W('Granite Mountain (Texas)'),L('Texas Escapes: Marble Falls','https://www.texasescapes.com/TexasHillCountryTowns/Marble-Falls-Texas.htm')],
th=[30.59262,-98.29906],thn='Roadside park on FM 1431',brick='no',stars='3'),

N('crownover-chapel-fairland','Crownover Chapel','Marble Falls','tx','worship','standing',30.64243,-98.28451,'exact','view','drive','','1859–1870',
'A one-room stone church that took eleven years. Settlers of Backbone Valley began it in 1859, stopped for the Civil War and finished it in 1870. It was the valley\'s first public building and served as the school too. It is named for the Reverend Arter Crownover.',
look='A small square stone building at the gate of Fairland Cemetery. It has never had electricity or water. A friends\' group formed in 2023 has been repairing it. The cemetery beside it has about 350 graves, the oldest from 1857 or 1872 depending on the source.',
accn='4601 County Road 122, at Fairland, north of Marble Falls. In January 2025 it was not yet open to visitors. See it from outside, and keep clear of any burial service.',
links=[TH(5053009709),L('DailyTrib.com, January 2025','https://www.dailytrib.com/?p=109478')],
brick='no',stars='3'),

N('henry-thomas-lodge-smithwick','Henry Thomas Lodge','Smithwick','tx','lodge','standing',30.54297,-98.16774,'site','view','drive','','1874',
'A two-story Masonic hall at the end of a road in what is left of Smithwick, a settlement that grew up round Noah Smithwick\'s mill of 1855. A. M. Cox put it up in 1874 and ran a store below. The lodge moved in upstairs in 1876, was left that floor in his will, and was given the store floor in 1952.',
look='The lodge hall stands where the county road ends, among a few other buildings, with its marker beside the front door. What the walls are made of was not said in the sources read. Interior not checked.',
accn='End of County Road 344, Smithwick. Belongs to the lodge: look from the road.',
links=[TH(5053009752),HM(20640)],
builder='A. M. Cox',archw='The state marker text says A. M. Cox erected it in 1874.',
brick='?',stars='2'),

N('early-oatmeal-school','Early Oatmeal School','Oatmeal','tx','school','standing',30.69669,-98.08610,'exact','view','drive','','1869',
'A limestone school and church of 1869 in Oatmeal, the second oldest community in the county, settled in 1849. It followed a first school dated 1858 by the state marker. The town\'s odd name may be a twist on Othneil, the name of an early miller, or a translation of a German one, Habermill.',
look='One stone room in a field, much as it was in 1869 apart from repairs and a board floor. A newer school of 1924 is the community center.',
accn='Off County Road 327 and Oatmeal Cemetery Road, south of Bertram. Used as a church: look from the road.',
links=[TH(5053009738),HM(27692),W('Oatmeal, Texas')],
conf='mixed',brick='no',stars='2'),

N('globe-theatre-bertram','Globe Theatre','Bertram','tx','theatre','standing',30.74317,-98.05639,'exact','open','walk','','1935',
'A small-town movie house opened as the New Theatre in 1935 and called the Globe by 1941. It shut in the early 1980s. In 2009, as the city moved to pull it down, a buyer stepped in, and it reopened in November 2015.',
look='An Art Deco front with red granite on the walls, a mosaic floor at the door and copper ceiling tiles inside. The first marquee turned up in a dairy barn and was put back.',
accn='132 West Vaughan Street. Open for concerts and films.',
hours='?',
links=[L('Cinema Treasures','https://cinematreasures.org/theaters/23996')],
brick='?',stars='3'),

N('bertram-depot','Bertram Depot','Bertram','tx','rail','standing',30.74401,-98.05480,'exact','view','walk','','1912',
'Not Bertram\'s own depot. The first one was torn down in 1964, and in the 1990s the town brought in this one from Orange Grove in South Texas and restored it. A local guide dates it to 1912. An excursion train, the Bertram Flyer, stops here.',
look='An all-wood depot on a brick platform by the track, with signs hand painted in the old Southern Pacific style.',
accn='Beside Highway 29 in the middle of town. See the outside at any time. The inside opens for excursion trains.',
links=[L('Texas State University: Bertram','https://exhibits.library.txstate.edu/s/archives/item/14357'),L('Austin Steam Train','https://www.austinsteamtrain.org/?p=6150')],
brick='no',stars='2'),

N('briggs-state-bank','Briggs State Bank','Briggs','tx','bank','standing',30.88797,-97.92456,'site','view','drive','','1909',
'A bank built in the spring of 1909 for a cotton and wool town. When farming changed in the 1920s the trade fell away, a fire took most of the business street, and the bank closed in 1928.',
look='A small front of limestone and brick in three bays, with transoms over the door and patterned brickwork above. A plate by the door names the bank\'s officers, and the metal door posts carry the marks of two firms in Temple, Texas.',
accn='176 Loop 308, in Briggs, near the post office. Private: look from the road.',
links=[TH(5053013181),HM(27432)],
stone='Briggs State Bank, 1909, Will Rancier President, H.J.McGuire Vice President, G.P. Stallworth Cashier',
stonew='The Historical Marker Database quotes the plate beside the door, from a photograph of 2017.',
brick='some',stars='2'),

N('russell-fork-truss-bridge-bertram','Russell Fork iron bridge','Bertram','tx','bridge','standing',30.80884,-98.02771,'exact','view','drive','','1911',
'An iron truss bridge over the Russell Fork of the San Gabriel River, paid for with a county bond voted in September 1910. A new bridge took the road in 2005 and the old one was left beside it. '
'The flood of July 4, 2025 damaged it but left it standing. The Joppa bridge, about a mile and a half north, was swept away in the same flood.',
look='A Pratt truss of 102 feet by the Missouri Valley Bridge and Iron Company of Leavenworth, Kansas, whose name is on the plate.',
accn='County Road 272, about 3.9 miles north of FM 243, on the east side of the present bridge. Look from the roadside and stay off the old deck: what has been repaired since the flood was not checked.',
links=[TH(5507018750),L('DailyTrib.com on the 2025 flood','https://www.dailytrib.com/?p=114412'),L('Bridge record for the 2005 bridge','https://bridgelookup.com/bridge/540217')],
builder='Missouri Valley Bridge & Iron Company',archw='The state marker text and the bridge plate name the company.',
brick='no',stars='3'),

N('joppa-church-school-bertram','Joppa church and school','Bertram','tx','town','standing',30.82559,-98.03204,'site','view','drive','','1881–1913',
'The two buildings left of Joppa, a farm community first called Pool Branch. The school dates from 1881 and 1882 and the church from 1913. Joppa was also known for its iron bridge of 1907, a truss of 136 feet that the flood of July 4, 2025 carried off.',
look='A church and an old schoolhouse, now the community center, at a country road junction. The aerial shows two roofs either side of the road, and which is which was not settled. The state marker for the lost bridge was put up here in 2017.',
accn='Where County Roads 200 and 210 meet, north of Bertram. Look from the road. The wreck of the bridge lay on private land downriver.',
links=[TH(5053009722),HM(150410),L('News report on the bridge','https://spectrumlocalnews.com/austin/news/2025/07/16/joppa-historic-bridge-destroyed')],
brick='?',stars='2'),

N('cascade-caverns-boerne','Cascade Caverns','Boerne','tx','rock','standing',29.76369,-98.67889,'exact','open','walk','','opened 1932',
'A show cave once called Hester\'s Cave, renamed in 1932 for its seven underground waterfalls when it opened with lights and a ceremony. People were in it long before: visitors are said to have paid for tours as early as 1875, and names and initials cut on the stalactites go back to the 1840s. '
'Stories of a hermit at the cave mouth went into a German novel of 1878 by a San Antonio newspaperman.',
look='A guided walk through a wet limestone cave that is still forming. Water levels change what can be seen. The old gift shop began as a dance hall and was damaged by the flood of 2002.',
accn='226 Cascade Caverns Road, south of Boerne. Private show cave, with a charge for the tour.',
hours='Daily, tours every hour from 10 a.m. to 4 p.m.',
links=[L('Cascade Caverns','https://www.cascadecaverns.com/'),W('Cascade Caverns'),TH(5259000749)],
brick='no',stars='3'),

N('pivot-rock-eureka-springs','Pivot Rock and Natural Bridge','Eureka Springs','ar','rock','standing',36.43147,-93.74937,'site','ask','walk','','found 1885',
'A tall rock that widens upward from a tiny base, described in 1935 as "a top balanced on its pointed end". Settlers came on it in 1885, and it has been a paying sight for more than a hundred years. Ripley\'s Believe It or Not has featured it five times. '
'Local stories put the James gang in the hollow beside it.',
look='A paved but fairly steep trail through the woods goes past Pivot Rock and on to a natural stone bridge.',
accn='Pivot Rock Road, northwest of Eureka Springs. Private and temporarily closed: the park\'s own page says so and gives no date for reopening. Do not go in until it does. In open seasons you pay in the gift shop. The state tourism page gives the address as 2281 and other pages as 1708. The telephone is 479-253-8860.',
links=[L('Pivot Rock Park','https://pivotrockpark.com/'),L('Arkansas tourism','https://www.arkansas.com/eureka-springs/outdoor-recreation/pivot-rock-park'),L('Atlas Obscura','https://atlasobscura.com/places/pivot-rock-park'),L('Visit Eureka Springs','https://visiteurekasprings.com/?p=11823'),L('Explore Southern History','https://exploresouthernhistory.com/eureka7.html')],
th=[36.43140,-93.74792],thn='Entrance building on Pivot Rock Road',brick='no',stars='3'),

N('bull-shoals-caverns','Bull Shoals Caverns','Bull Shoals','ar','rock','standing',36.37959,-92.58401,'site','open','walk','','opened 1958',
'An Ozark cave with a working past. Its owners say Confederates dug saltpeter for gunpowder in it, moonshiners used it, and food and whiskey were stored in it during the Second World War. It opened to the public in 1958.',
look='A guided tour of the cave. Beside it is Mountain Village 1890, nine old Ozark buildings moved here and set out as a small town.',
accn='1011 C. S. Wood Boulevard, Bull Shoals. Private show cave, with a charge for the tour. Closed from December to the middle of March; the 2027 season starts March 17.',
hours='Mid-March to October, Wednesday to Sunday 10 a.m. to 5 p.m. (daily in July). November, Friday to Sunday 10 a.m. to 4 p.m.',
links=[L('Bull Shoals Caverns','https://www.bullshoalscaverns.com/')],
brick='no',stars='3'),

N('red-rock-canyon-hinton','Red Rock Canyon','Hinton','ok','rock','standing',35.44900,-98.35232,'area','open','hike','','state park 1956–2018',
'A narrow red sandstone canyon that was a stop for travelers on the California Road. Wagon ruts can still be seen. It was a state park from 1956 to 2018 and is now run as a private park, still open to visitors.',
look='Steep red walls with campgrounds and one road along the bottom. The California Road Nature Trail starts at the south end of the canyon.',
accn='116 Red Rock Canyon Road, a mile south of Hinton. Entrance charge of about $10 a vehicle. The pin marks the middle of the canyon, not the ruts.',
hours='Day use sunrise to sunset. Office Monday to Friday 6:30 a.m. to 6 p.m., Saturday 7 to 7, Sunday 8 to 6.',
links=[L('Red Rock Canyon Adventure Park','https://www.redrockcanyonadventurepark.com/'),W('Red Rock Canyon Adventure Park (Oklahoma)'),L('Oklahoma tourism','https://travelok.com/listings/view.profile/id.27400')],
brick='no',stars='3'),
]

PIN_NOTES={
'fort-croghan-burnet':'The middle of the museum grounds on the aerial, among the small buildings on the loop path.',
'airy-mount-barn-burnet':'The marker database gives the marker beside this long building; it is the one with a round structure at its corner.',
'vandeveer-building-burnet':'The large gabled building at the address on South Main. A smaller building shares its south side.',
'badger-building-burnet':'The corner building mapped under the name of the winery at 229 South Pierce.',
'rocky-rest-burnet':'The red-roofed house at the marker database position; the state record puts its point in the creek.',
'park-road-4-burnet':'The east entrance, where the park road leaves US 281.',
'highway-29-truss-bridge-inks-lake':'The middle of the truss spans on the aerial, south of the present bridge.',
'buchanan-dam-tx':'The dam at the powerhouse.',
'roper-hotel-marble-falls':'The hipped roof at the corner of Third Street and US 281.',
'old-granite-school-marble-falls':'The red-roofed old school inside the modern campus.',
'marble-falls-calaboose':'Across Second Street from the chamber of commerce address; trees hide the building from above.',
'marble-falls-1910-post-office':'The building at the marker position on Main Street.',
'otto-ebeling-house-marble-falls':'The house at 601 Avenue F on the aerial.',
'christian-matern-house-marble-falls':'The house at 603 Seventh Street on the aerial.',
'brandt-badger-house-marble-falls':'The large cross-gabled red roof west of Avenue M; the marker is by the street.',
'marble-falls-depot':'The long roof between the parked buses at 801 US 281.',
'granite-mountain-marble-falls':'The roadside park with the state marker; the dome is south and west of it.',
'crownover-chapel-fairland':'The square building at the entrance of Fairland Cemetery, where the marker is mapped.',
'henry-thomas-lodge-smithwick':'The building where County Road 344 ends, next to the marker position.',
'early-oatmeal-school':'The single building beside the state record\'s point, north of the marker.',
'globe-theatre-bertram':'The theater building as mapped on West Vaughan Street.',
'bertram-depot':'The depot roof on its brick platform beside the track.',
'briggs-state-bank':'The building nearest the address and the marker position on the west side of Loop 308.',
'russell-fork-truss-bridge-bertram':'The old truss shows on the aerial just east of the 2005 bridge.',
'joppa-church-school-bertram':'The larger of the two buildings at the road junction.',
'cascade-caverns-boerne':'The mapped cave entrance.',
'pivot-rock-eureka-springs':'The position in the federal place name list; woods hide the rock on the aerial.',
'bull-shoals-caverns':'The car park between the cave building and the old village.',
'red-rock-canyon-hinton':'The middle of the canyon.',
}
