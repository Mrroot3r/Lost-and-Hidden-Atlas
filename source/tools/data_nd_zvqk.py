#!/usr/bin/env python3
# Billings County, North Dakota (Medora and the badlands round it) and its thin neighbours Slope, Stark, Dunn and McKenzie, with four
# caves and rocks in South Dakota and Wyoming that waited as leads, batch nd_zvqk, December 27, 2026. Sources: the National Register
# forms and records at the Park Service, the pages of Theodore Roosevelt National Park, the State Historical Society of North Dakota,
# the Historical Marker Database, medora.com, Assumption Abbey, Prairie Public, the Bureau of Land Management and the caves' own
# pages. Every pin was looked at on Esri satellite pictures, and those Esri shows under cloud on the government's own aerial too.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(k): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+k)
def REC(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def HM(n,t): return L(t+' marker, Historical Marker Database','https://www.hmdb.org/m.asp?m=%d'%n)

BATCH={'key':'nd_zvqk','label':'North Dakota: Billings County and neighbours','added':'2026-12-27 05:33'}

PLACES=[
N('st-marys-church-medora','St. Mary\'s Catholic Church','Medora','nd','worship','standing',46.91457,-103.5227,'exact','view','walk','','1884',
'A small prairie church given to the town by Medora, the wife of the Marquis de Mores, in the second year of his cattle-and-packing '
'venture. The contract went to Peter Book, who owned the local brickyard, in July 1884, and the church was blessed on November 2 of '
'that year. The National Register form (1977) calls it the oldest Catholic church in North Dakota still in use.',
look='Yellow brick, one story, 24 by 50 feet, with pointed windows and an open wooden belfry under a pyramid roof. The cornerstone to the '
'right of the door says only "Athenais", the name of the couple\'s daughter. The metal plate over the door is later: it records the gift '
'of 1884 and the dedication by her sons in 1920. The much larger church beside it is modern.',
accn='Fourth Street at Third Avenue. Owned by the Catholic diocese; look from the street. Whether the old church is open inside was not checked.',
links=[FORM('28a693f5-ee3b-4307-97a2-d7fd14e1c83e'),REC('77001017'),HM(88001,'St. Mary\'s Catholic Church')],
builder='Peter Book',archw='The National Register form: the contract was given to Peter Book, owner of the local brickyard, in July 1884.',
stone='Athenais',stonew='The National Register form quotes the cornerstone to the right of the door.',
brick='no',bcol='buff',stars='3'),

N('von-hoffman-house-medora','Von Hoffman House','Medora','nd','house','standing',46.91403,-103.52181,'exact','open','walk','','1884',
'Ordered in August 1884 for the parents of Medora, the Marquise de Mores, so that they had somewhere to stay '
'when they visited. Peter Book built it with brick from his yard in town. The Marquis\'s business failed in 1886, and from about 1890 the '
'house belonged to the family of his manager, James Foley, whose son became North Dakota\'s poet laureate. It was a doll museum from the '
'early 1970s and was restored and reopened as a house museum in 2012.',
look='A story and a half of brick with double rows of headers arched over the doors and windows, carved wooden door frames and a porch on pierced '
'posts. Inside are pieces of the Foleys\' own furniture and, upstairs, letters between the families and Theodore Roosevelt.',
accn='Broadway at Fifth Street. Free to go in during the season.',
hours='Saturday and Sunday 11 to 4, June 2 to September 12',
links=[L('The house museum','https://medora.com/vonhoffman/'),FORM('b59953f6-a8dd-4f5e-946b-f6f2f7ce59ef'),REC('77001018'),HM(88004,'Von Hoffman House'),
L('The Von Hoffman House, Prairie Public','https://news.prairiepublic.org/show/dakota-datebook-archive/2022-06-03/the-von-hoffman-house')],
builder='Peter Book',archw='The National Register form names Peter Book as builder.',
brick='?',stars='3'),

N('de-mores-memorial-park-medora','De Mores Memorial Park','Medora','nd','park','standing',46.9145,-103.5256,'site','public','walk','','1924–1941',
'The Marquis de Mores\'s sons gave this quarter of a block to the public in 1924 and had a bronze of their father made in France by '
'Pierre Marie Poisson and the Barbedienne foundry. It went up in June 1926. Between 1937 and 1940 the National Park Service landscape '
'architect Weldon Gratton redrew the park, crews of the Works Progress Administration and the Civilian Conservation Corps built it, and the '
'statue was moved to face west, toward the Marquis\'s failed packing plant.',
look='A sandstone wall with hand-hammered iron, put down to Einar Olson, a blacksmith and rancher from Sentinel Butte; a round stone '
'fountain, stone benches and a little stone tool house of 1940. The base of the statue says "Born in Paris 1868", though the National Register '
'form gives the year as 1858. Ten feet of the wall came out in 2018 for a second way in.',
accn='Main Street at Third Avenue. A public park owned by the State Historical Society; walk in.',
links=[FORM('41b99e76-f9f6-4d77-85e6-c8e62d9e85ec'),REC('100003204'),HM(87539,'De Mores')],
arch='Weldon Gratton',archw='The National Register form names Gratton of the National Park Service for the plan, Pierre Marie Poisson for the statue and Einar Olson for the ironwork.',
brick='no',stars='3'),

N('joe-ferris-store-medora','Joe Ferris General Store','Medora','nd','shop','standing',46.91507,-103.52575,'exact','open','walk','','1885',
'Joe Ferris, a hunting guide who turned storekeeper, opened here on August 4, 1885. Theodore Roosevelt rented a room upstairs for his trips to town, and '
'the story goes that he could be heard pacing in it at night. Ferris was also postmaster, and the store kept going when the Marquis de Mores\'s companies failed and most of '
'the others closed. It shut in 1925 and was a pool hall, a warehouse and a dwelling until Harold Schafer restored it about 1963.',
look='A two-story store, 25 by 75 feet by its marker, standing on its own by the green across from De Mores Memorial Park. How much of it is of 1885 no '
'source read here says.',
accn='251 Main Street, just north of Third Avenue. A shop run by the Theodore Roosevelt Medora Foundation; go in when it trades.',
hours='?',
links=[HM(88062,'Joe Ferris General Store'),L('The Ferris store, medora.com','https://medora.com/?p=25941')],
brick='?',stars='2'),

N('medora-town-hall','Medora Town Hall (Old Town Hall Theater)','Medora','nd','gov','standing',46.91396,-103.52496,'site','open','walk','','1924',
'The town hall of 1924 was the up-to-date building in Medora: electric light, hot-water heat, a balcony and a projection booth, with '
'silent films played to a five-piece orchestra. In 1936 a traveling artist, Joe Breckenridge, who went by Cowboy Joe, painted murals '
'inside.',
look='A long gable-roofed hall behind its front on Broadway, between two lower buildings. The murals were touched up in 1960 and the hall was '
'done up in 1976.',
accn='Broadway at Third Street. Run as a theater in the summer season by the Theodore Roosevelt Medora Foundation; otherwise look from the street.',
hours='?',
links=[HM(88013,'Medora Town Hall')],
brick='?',stars='2'),

N('rough-riders-hotel-medora','Rough Riders Hotel','Medora','nd','hotel','standing',46.91491,-103.52432,'site','view','walk','','1885; rebuilt 1963',
'George Fitzgerald opened the Metropolitan Hotel here in February 1885. It closed the next year with the rest of the boom, and came back in 1901, soon '
'renamed for the men Theodore Roosevelt led in the war with Spain, some of them ranchers from here. What stands is not that building: in 1963 Harold Schafer had the old hotel '
'taken apart and a copy put up, and a wing of 68 rooms was added in 2008.',
look='The copy of the old hotel, which was two stories and 35 by 80 feet, at the corner of a much larger modern one.',
accn='Third Avenue at Third Street. A working hotel: look from the sidewalk, or go in as a guest.',
links=[HM(87499,'Rough Riders Hotel')],
brick='?',stars='2'),

N('medora-cemetery-nd','Medora Cemetery and the Bad Lands Cantonment','Medora','nd','burial','standing',46.9172,-103.5366,'exact','public','drive','cemeteries','1881 on',
'A bare plateau above the river with graves from before the town. The first burial on record is William Livingston, shot dead in July '
'1881. The land was made over by Medora de Vallombrosa, the Marquise de Mores, in November 1919. On the flat below, soldiers held the Bad Lands '
'Cantonment from November 1879 to March 1883 to guard the railroad builders; its eight lumber buildings later served as the first school '
'and the office of the Bad Lands Cow Boy newspaper, and are gone.',
look='Rows of stones on 1.93 acres of grass with the river and the town below. Look for the marker to "The Man the Bank Fell On". Many early graves are unmarked, and '
'the marker database says that several monuments are not where the graves are. Its history signs stand together on Pacific Avenue '
'below, just west of the bridge (46.9176, -103.5333).',
accn='A cemetery in use, looked after by the Medora Cemetery Association, reached by a gravel lane from the west side of the hill. Drive in by day and keep to the lane.',
links=[HM(87984,'Medora Cemetery'),HM(87804,'Bad Lands Cantonment')],
brick='no',stars='3'),

N('peaceful-valley-ranch','Peaceful Valley Ranch','Medora','nd','farm','standing',46.95879,-103.50397,'exact','public','drive','','c.1885–1920',
'The only ranch house of the open-range days still on its own ground in the park\'s South Unit, put up about 1885 by Benjamin Lamb (the '
'National Register form says between 1883 and 1890). It was a dude ranch from 1918 into the 1930s. The government bought it in 1936, the relief crews who '
'built the park\'s roads had their office here, and it was the first headquarters of the park, from 1947 to 1959.',
look='A frame house with a log wing of 1903 made from cedar timbers of a railroad bridge; a log barn of 1905; and a log lodge of 1920 with a '
'roof and a great chimney of scoria, the red baked clay of the badlands. All three were lately restored.',
accn='In Theodore Roosevelt National Park, on the Scenic Loop Drive; the park\'s entrance fee applies. Parking, exhibits and a restroom. Walk the grounds; '
'the park\'s pages do not say which buildings can be entered.',
links=[L('Peaceful Valley Ranch, National Park Service','https://www.nps.gov/places/peaceful-valley-ranch.htm'),FORM('3cc16b27-ba72-4b40-ae17-2d110914f071'),REC('94000731')],
th=[46.9589,-103.50295],thn='Park lot at the ranch',
builder='Benjamin Lamb; J. C. Rasmussen; George Burgess; Carl Olsen',archw='The National Register form: the house by Benjamin Lamb, the barn of 1905 by Rasmussen and Burgess, the lodge of 1920 by Carl Olsen.',
brick='no',bcol='none',stars='3'),

N('old-east-entrance-station','Old East Entrance Station','Medora','nd','park','ruins',46.90857,-103.42191,'exact','public','hike','','1938; closed 1968',
'The Civilian Conservation Corps cut the sandstone by hand and put up this gatehouse in 1938, when visitors came in from old U.S. 10. The '
'interstate took the traffic away and the park moved its entrance to Medora in 1968. The road is gone, and the little building stands alone '
'on the prairie in the middle of a prairie dog town.',
look='A small stone gatehouse beside a few trees, with a low wall running off on each side across the grass where the road came '
'through. The entrance\'s stone sign was moved to the Painted Canyon Visitor Center.',
accn='In Theodore Roosevelt National Park, South Unit; entrance fee. From the pullout on the Scenic Loop Drive a dirt path crosses the prairie dog town. Keep well '
'away from bison, and off the walls.',
links=[L('Old East Entrance, National Park Service','https://www.nps.gov/places/old-east-entrance.htm'),
L('The Civilian Conservation Corps in the park','https://www.nps.gov/thro/learn/historyculture/civilian-conservation-corps.htm'),
L('Park brochure (PDF)','https://npgallery.nps.gov/GetAsset/257b1284-d776-43d5-9a8f-863023a2e520')],
th=[46.91241,-103.42931],thn='Old East Entrance pullout, Scenic Loop Drive',
builder='Civilian Conservation Corps',archw='The National Park Service\'s page.',
brick='no',bcol='none',stars='4'),

N('st-demetrius-church-fairfield','St. Demetrius Ukrainian Catholic Church','Fairfield','nd','worship','standing',47.10777,-103.203,'exact','view','drive','','c.1930; moved 1949',
'Ukrainian homesteaders founded this parish in 1904 and built their first church at a settlement they called Ukraina. It burned in August 1928. A larger '
'one was up by the early 1930s, and in 1949 the whole building was hauled eight miles to 40 acres on the highway, where there was electricity. The pastor of those years '
'planted more than a thousand trees, and the church now stands in a wood of its own on open prairie.',
look='A small church among the trees, with a painted wooden icon screen inside. About a mile south, by the highway, is a '
'tall metal pioneers\' cross of 1974 that is lit at night.',
accn='2123 Highway 85, about 15 miles north of Belfield. An active parish: the grounds front the highway, and services are Sunday at 10 on the first, third '
'and fifth Sundays and at 8 on the second and fourth.',
links=[L('The parish','https://saint-demetrius.com/'),L('Ukraina, Wikipedia','https://en.wikipedia.org/wiki/Ukraina,_North_Dakota'),
L('Life of the parish, Ukrainian Catholic Eparchy of Chicago','https://chicagougcc.org/?p=548'),L('Oral history of the parish, Dickinson Museum Center','https://dmc.omeka.net/items/show/497'),HM(178102,'Ukrainian Immigrants')],
brick='?',stars='3'),

N('river-bend-overlook-shelter','River Bend Overlook shelter','Watford City','nd','park','standing',47.60874,-103.37812,'exact','public','walk','','1937',
'The Civilian Conservation Corps began this shelter in 1937, before anybody had settled whether the land was to be a state park or a national '
'one, and before the road to it was finished. It was made low and plain so that the view would stay the main thing.',
look='A small open shelter of hand-cut local sandstone with a low roof, out on the bare tip of a butte, with a great bend of the Little Missouri far '
'below. The same crews built two picnic shelters at Juniper Campground, down on the river.',
accn='In the North Unit of Theodore Roosevelt National Park, on the scenic drive; entrance fee. Parking and exhibits at the road, then a short path out '
'along the ridge with steep drops beside it.',
links=[L('River Bend Overlook, National Park Service','https://www.nps.gov/places/river-bend-overlook.htm'),HM(162198,'The View that Launched a Park')],
th=[47.6098,-103.3776],thn='River Bend Overlook lot',
builder='Civilian Conservation Corps',archw='The National Park Service\'s page.',
brick='no',bcol='none',stars='4'),

N('mystic-theatre-marmarth','Mystic Theatre','Marmarth','nd','theatre','standing',46.29584,-103.92287,'site','view','drive','','1914',
'A baseball pitcher, Guy Johnson, put this movie house up in two months in the spring of 1914 and opened it on April 22. Marmarth was then a '
'railroad town, with more than 1,300 people by 1920; it has about a hundred now. It was among the first theaters built for films, '
'got sound in 1930 and closed in the 1950s. The Marmarth Historical Society opened it again on April 22, 1976.',
look='A narrow stuccoed frame front, 26 feet wide, with a galvanized cornice and a ticket booth under a gilt ribbed dome. Inside are 187 seats, a '
'pressed-metal ceiling, old vaudeville scenery and a lobby post lettered "Yellowstone Trail", for the highway that came through town.',
accn='Main Street. Owned by the historical society and open for the odd show or music night; otherwise look from the street.',
links=[FORM('2af09bb7-2f41-401b-a6e3-a8a7f2e582f0'),REC('77001029'),L('Marmarth\'s Mystic Theatre, Prairie Public','https://news.prairiepublic.org/post/marmarth-s-mystic-theatre'),
L('Mystic Theatre, Cinema Treasures','https://cinematreasures.org/theaters/8327')],
builder='Guy Johnson',archw='The National Register form.',
brick='no',stars='3'),

N('barber-auditorium-marmarth','Barber Auditorium and First National Bank','Marmarth','nd','theatre','standing',46.2954,-103.92343,'site','view','drive','','1918',
'Two buildings joined into one block, put up in 1918 when this railroad town still expected to be a city. Visitors who photographed the '
'inside in 2007 called it the most prominent abandoned building in Marmarth.',
look='A big square block at the main corner, far too large for the town round it. The photographs show red velvet theater seats still in rows in the '
'basement and a gymnasium upstairs. Close by are a railroad bunkhouse and a depot cut in two and set on blocks beside the road.',
accn='Main Street, across from the Mystic Theatre. Closed and empty when last described: look from the sidewalk only.',
links=[L('Marmarth, Ghosts of North Dakota','https://ghostsofnorthdakota892857007.wordpress.com/2007/05/01/marmarth-nd/')],
brick='?',stars='3'),

N('slope-county-war-memorial','Slope County War Memorial','Amidon','nd','curio','standing',46.4822,-103.32221,'site','public','drive','','1940',
'The people of one of the emptiest counties in the state dedicated this monument in June 1940 to their dead of the First World War. Names '
'from later wars were added.',
look='A granite tablet held up by a mass of petrified wood.',
accn='In front of the county courthouse at 206 Main Street, on U.S. 85. Open county ground.',
links=[L('World War I memorials, State Historical Society of North Dakota','https://www.history.nd.gov/hp/WWImemorials.html'),HM(231330,'Slope County War Memorial')],
brick='no',stars='2'),

N('assumption-abbey-richardton','Assumption Abbey (St. Mary\'s Church)','Richardton','nd','worship','standing',46.8891,-102.32033,'exact','open','drive','','1900–1910',
'Benedictine monks from Switzerland moved to this railroad village in 1899. Between about 1904 and 1910 they closed in a square of monastery '
'buildings with an enormous church along its west side, firing the brick for it in kilns of their own; the facing brick came from Hebron. Work on the '
'church began in 1906, it was first used on Christmas Eve 1908 and it was consecrated in July 1910. The abbey went bankrupt in 1924, and monks came '
'back to live here in 1928.',
look='Twin towers that show for miles over wheat fields. The church is laid out as a cross, in the style of southern Germany, with 52 stained glass '
'windows and two dozen saints painted on canvas. The inside was made new in 2000 and 2001.',
accn='418 Third Avenue West. A working monastery that welcomes visitors, with a gift shop and tours on request.',
hours='Visitor center Monday to Saturday 8 to 11:30 and 1 to 4:30, Sunday 1 to 3',
links=[L('Visiting the abbey','https://assumptionabbey.com/visitor-information'),L('The church','https://assumptionabbey.com/abbey-church'),L('The abbey\'s history','https://assumptionabbey.com/abbey-history'),
L('Assumption Abbey, Visit Dickinson','https://visitdickinson.com/business/assumption-abbey')],
brick='?',stars='4'),

N('dickinson-state-normal-school','Dickinson State Normal School campus','Dickinson','nd','school','standing',46.8827,-102.80048,'site','public','walk','','1921–1932',
'The old heart of Dickinson State University, founded as a school for teachers: Stickney Hall, of 1921 and 1922, May Hall, in use by 1924, and '
'Klinefelter Hall, of 1931 and 1932. Morell and Nichols planned the grounds in 1920.',
look='Three halls in the Tudor manner, Stickney in tan brick with a stone owl on it and a tablet dated 1921. Two upright logs of petrified wood stand on the '
'grounds, and a stone fence of 1941 runs along them.',
accn='A state university campus: walk the grounds. The halls are in use.',
links=[FORM('ac1f1ac2-a2fa-49c3-a554-5a6757e8f697'),REC('97000285'),HM(238095,'May Hall'),HM(238094,'Stickney Hall')],
arch='Keith & Kurke',archw='The National Register form, which also names Ira L. Rush, and Morell and Nichols for the grounds.',
brick='?',stars='2'),

N('dickinson-post-office','Dickinson Post Office','Dickinson','nd','post','standing',46.87995,-102.78502,'exact','view','walk','','1916–1917',
'The federal government\'s building for a growing railroad town, designed in the office of James A. Wetmore of the Treasury and built by Charles Weitz\'s '
'Sons of Des Moines.',
look='Gray pressed brick from Hebron, North Dakota, with Ohio sandstone trim on a base of polished granite, in the Renaissance manner. The inside '
'was stripped and rebuilt in 1965 and 1966.',
accn='15 East First Street. Look from the sidewalk.',
links=[FORM('1bb62bb3-361f-46d8-9812-79e8dca876e0'),REC('89001757')],
arch='James A. Wetmore',builder='Charles Weitz\'s Sons',archw='The National Register form.',
brick='no',stars='2'),

N('belfield-memorial-hall','World War Memorial Auditorium','Belfield','nd','gov','standing',46.88674,-103.19805,'exact','view','drive','','1936–1937',
'Belfield\'s Memorial Hall, built by the Works Progress Administration in 1936 and 1937 and dedicated on September 30, 1937. The state\'s survey of First World '
'War memorials counts it among them. The town still holds its events here, and it houses the city office.',
look='A plain hall with an Art Deco front, next to the town swimming pool.',
accn='107 Second Avenue Northeast. A city building: look from the street, or go in on city business.',
links=[HM(299600,'World War I Memorial Auditorium'),L('Memorial Auditorium, Living New Deal','https://livingnewdeal.org/sites/world-war-memorial-auditorium-belfield-nd/'),
L('World War I memorials, State Historical Society of North Dakota','https://www.history.nd.gov/hp/WWImemorials.html')],
builder='Works Progress Administration',archw='The marker on the building.',
brick='?',stars='2'),

N('prairie-outpost-park-dickinson','Prairie Outpost Park','Dickinson','nd','town','standing',46.89523,-102.78202,'site','open','walk','','store of 1920; park begun 1976',
'A row of buildings brought in from the emptying country round Dickinson, begun as a project for the bicentennial of 1976: a house, a church, a school, a railroad depot and a general store. The store, '
'of 1920, came in 1984 from Gorham, a Billings County village deserted in 1972. It was the last building there, and Gorham was taken off the state map ten years later.',
look='The five old buildings and six copies, among them a Czech town hall, a Scandinavian storehouse and a stone house of the Germans from Russia, line a path behind the museum, with petrified tree stumps set out on the grass.',
accn='188 Museum Drive East, off Interstate 94, beside the Dickinson Museum Center. The grounds can be seen all year; the insides are shown only on summer tours.',
hours='Buildings: free tours, Memorial Day to mid-August. Museum: Monday to Saturday 9 to 5; Sunday 12 to 5 in summer',
links=[L('Prairie Outpost Park, Visit Dickinson','https://www.visitdickinson.com/business/prairie-outpost-park'),L('City of Dickinson','https://dickinsongov.com/node/61'),L('Dickinson Museum Center, Wikipedia','https://en.wikipedia.org/wiki/Dickinson_Museum_Center'),
L('Gorham, Wikipedia','https://en.wikipedia.org/wiki/Gorham,_North_Dakota')],
brick='no',stars='2'),

N('lefor-bank-vault','Lefor State Bank vault','Lefor','nd','bank','ruins',46.6815,-102.561,'area','view','drive','','1913–1934',
'Lefor was settled by Germans from the Banat, then in Hungary. Its bank opened in 1913 and had closed by 1934. The building was pulled down, but nobody '
'took on the vault, and it stands by itself in the village.',
look='A strongroom with no bank round it, under a metal arch that says "Remnants of the Lefor State Bank".',
accn='In the village, which is a few streets on a paved county road south-east of Dickinson. Look from the street. The pin marks the village, not the vault.',
links=[L('Lefor, Only In Your State','https://onlyinyourstate.com/north-dakota/lefor-nd'),L('Lefor, Wikipedia','https://en.wikipedia.org/wiki/Lefor,_North_Dakota')],
brick='?',stars='3'),

N('hutmacher-farm','Hutmacher Farm','Manning','nd','farm','ruins',47.28026,-102.92899,'exact','view','drive','','1911–1963',
'A farm built out of the ground it stands on. The Hutmachers were Germans from the Black Sea country of Russia and built here as people did there. '
'Valentine Hutmacher took up the land in 1911, and Frank Hutmacher began the present house in 1928 and kept adding to it until about 1962. The farm was left '
'in 1979, and Preservation North Dakota has owned it since 2007.',
look='Slabs of sandstone from the hilltops laid up in clay and straw, under roofs of poles, brush, straw and clay. There are a long low house, a cellar, a summer kitchen, '
'a hen house, a clay chimney shaped like a beehive and the ruins of the barn, the granary and the older homestead. The hollows behind are where the '
'family dug its own coal. In the satellite picture most of the roofs look open, although some were rebuilt after 2007.',
accn='Beside a county road north-west of Manning, with a pull-off at the fence. A sign warns of rattlesnakes. No page read here gives visiting rules: '
'look from the road, or ask Preservation North Dakota or the number on Visit Dickinson\'s page before going in.',
links=[FORM('e366386b-81c2-45a7-91c9-13726c75786f'),REC('79001772'),L('Layers of History, NDSU Magazine','https://www.ndsu.edu/magazine/vol10_issue01/layers_of_history.shtml'),
L('Hutmacher Farm, Visit Dickinson','https://www.visitdickinson.com/business/hutmacher-farm')],
th=[47.28042,-102.92815],thn='Pull-off at the farm',
builder='Valentine Hutmacher; Frank Hutmacher',archw='The National Register record.',
brick='no',bcol='none',stars='4'),

N('killdeer-mountain-battlefield','Killdeer Mountain Battlefield State Historic Site','Killdeer','nd','fort','marker',47.42172,-102.91673,'exact','public','walk','forts','1864',
'On July 28, 1864, General Alfred Sully\'s soldiers shelled a great camp of Lakota, Dakota and Nakota people below these hills, to punish an uprising in '
'Minnesota that many of those camped here had taken no part in. The families fled into the badlands, and the soldiers burned the lodges and the '
'winter food. Sully claimed 100 to 150 killed; the true number is not known. Five of his men died.',
look='One mown acre in open ranch country with a sandstone monument, a flagpole and two soldiers\' headstones, and the Killdeer Mountains behind.',
accn='Eight and a half miles north-west of Killdeer on a gravel road. Free. Park in the small unpaved lot by the road and walk in. The state asks visitors to be '
'respectful: this is hallowed ground, and all the land round it is private.',
links=[L('State Historical Society of North Dakota','https://www.history.nd.gov/historicsites/kmb'),HM(285850,'Killdeer Mountain')],
th=[47.42144,-102.91701],thn='Lot by the road',
brick='no',stars='2'),

N('rushmore-cave-keystone','Rushmore Cave','Keystone, South Dakota','sd','rock','standing',43.87377,-103.33159,'site','open','drive','','found 1876; shown since 1927',
'Miners found the cave in 1876, by the story when a flume broke and the water ran away down a hole. The family who owned the land opened it in 1927 '
'as Hermosa Crystal Cave. It shut during the Second World War, and in 1952 an Iowa couple bought it and took people round by kerosene lantern until electric '
'light was put in four years later.',
look='A show cave hung with dripstone. The way out is a tunnel cut in 1969. An amusement park, Rush Mountain, has grown up over it since 2008.',
accn='13622 Highway 40, east of Keystone. Private; guided tours for a fee.',
hours='Daily from mid-May to October, 9 to 5 or 10 to 6; Friday to Sunday in March and April; closed November to February',
links=[L('The cave\'s history','https://www.rushmtn.com/history/'),L('Hours','https://rushmtn.com/hours'),L('Rushmore Cave, Showcaves','https://showcaves.com/english/usa/showcaves/Rushmore.html')],
brick='no',stars='2'),

N('black-hills-caverns','Black Hills Caverns','Rapid City, South Dakota','sd','rock','standing',44.06056,-103.35663,'site','open','drive','','found 1882',
'Gold seekers came on this cave in 1882, though the Lakota knew of it long before. It is a show cave on three levels.',
look='About three quarters of a mile of passage on the longer tour, known for its calcite crystals.',
accn='2600 Cavern Road, off Highway 44 west of Rapid City. Private; guided tours for a fee.',
hours='In season, May to September: Monday to Friday 9 to 4, Saturday and Sunday 9 to 5',
links=[L('The caverns','https://blackhillscaverns.com/'),L('Black Hills Caverns, Showcaves','https://showcaves.com/english/usa/showcaves/BlackHills.html'),
L('Black Hills Caverns, Travel South Dakota','https://www.travelsouthdakota.com/rapid-city/black-hills-caverns')],
brick='no',stars='2'),

N('wonderland-cave-nemo','Wonderland Cave','Nemo, South Dakota','sd','rock','standing',44.27362,-103.50119,'site','open','drive','','found 1929; shown since 1930',
'Two loggers began exploring this cave in 1929, and tours started the next year. Showcaves gives an older date, 1880, for its discovery, and the '
'regional tourist office says that the Lakota knew of it long before either.',
look='More than two dozen rooms of dripstone, 47 degrees all year, entered from a small group of buildings in the pines.',
accn='12634 Alpine Road, off Vanocker Canyon between Nemo and Sturgis, in the Black Hills National Forest. Privately run; guided tours for a fee.',
hours='May 1 to October 31; 9 to 5 in September and October, summer hours not given',
links=[L('The cave','https://southdakotacaves.com/'),L('Wonderland Cave, Travel South Dakota','https://www.travelsouthdakota.com/nemo/wonderland-cave'),
L('Wonderland Cave, Showcaves','https://showcaves.com/english/usa/showcaves/Wonderland.html')],
brick='no',stars='2'),

N('hole-in-the-wall-wyoming','Hole-in-the-Wall','Kaycee, Wyoming','wy','rock','standing',43.54688,-106.82885,'site','public','hike','','1860s–1910',
'A break in a red sandstone wall some 35 miles long, where a horse and rider can get up from the valley to the plateau. Rustlers and robbers used it for half a '
'century, Butch Cassidy\'s Wild Bunch among them, because a few men at the top could hold it. In 1897 ranch detectives and outlaws fought '
'nearby, and a man died of it the next day.',
look='The red cliff and the steep notch. None of the outlaws\' cabins is left here: one, built by Alexander Ghent in 1883, is kept at Old Trail '
'Town in Cody.',
accn='Bureau of Land Management land, free, reached over state land and through private ranches: stay on the trail and leave gates as you find them. The '
'last 9.5 miles, County Road 105, have six gates and need high clearance and four-wheel drive in dry weather. No water, no services.',
links=[L('Hole-in-the-Wall Foot Trail, Bureau of Land Management','https://www.blm.gov/visit/hole-wall-foot-trail'),L('Hole in the Wall field trip, WyoHistory','https://www.wyohistory.org/field-trips/hole-wall'),
L('Outlaw country, Sheridan','https://www.sheridanwyoming.org/this-is-outlaw-country/'),L('A day at the Hole in the Wall, Cowboy State Daily','https://cowboystatedaily.com/2026/06/28/a-day-at-wyomings-notorious-hole-in-the-wall-outlaw-hideout-2/'),
L('Hole-in-the-Wall, Wikipedia','https://en.wikipedia.org/wiki/Hole-in-the-Wall_(Wyoming)')],
th=[43.52956,-106.86487],thn='Hole-in-the-Wall trailhead',
brick='no',bcol='none',stars='4'),
]

PIN_NOTES={
'st-marys-church-medora':'On the small building with the open belfry end toward Fourth Street, on the government aerial; Esri\'s picture is under cloud here.',
'joe-ferris-store-medora':'On the building at 251 Main Street, which shows on the government aerial beside its marker.',
'medora-town-hall':'On the long gable-roofed hall in a row of three; its marker stands a few steps east.',
'rough-riders-hotel-medora':'On the street corner of the hotel block, where the copy of the old hotel is.',
'medora-cemetery-nd':'In the middle of the rows of stones, on the government aerial; the topographic map of 1970 has the cemetery in the same place.',
'mystic-theatre-marmarth':'The form says the front faces southwest on Main Street, and Prairie Public puts it across from the Barber Auditorium. The pin is on the narrow building that fits.',
'barber-auditorium-marmarth':'On the big block at the corner of Main Street and U.S. 12, across from the Mystic; no source read gives a position.',
'assumption-abbey-richardton':'On the church, the west side of the square.',
'dickinson-state-normal-school':'On May Hall.',
'lefor-bank-vault':'The middle of the village: the vault could not be picked out from above, and no source gives its street.',
'hutmacher-farm':'On the long house. Another map service puts the farm ten miles away beside Highway 22, which is wrong.',
'killdeer-mountain-battlefield':'On the monument, which shows in two aerial pictures. The marker database puts it 400 meters north, at a farm; the topographic map of 1974 agrees with this pin.',
'black-hills-caverns':'On the building at the head of the lot nearest the position Showcaves gives.',
'wonderland-cave-nemo':'On the building by the lot; the way into the cave does not show.',
'hole-in-the-wall-wyoming':'At the upper end of the notch as the U.S. Geological Survey names it, on the corner of the red wall. Several maps and Wikipedia mark a ranch or creek miles off.',
'von-hoffman-house-medora':'On the house, at the corner of Broadway and Fifth Street, on the satellite picture.',
'de-mores-memorial-park-medora':'In the middle of the park; its paths and round fountain show on the aerial.',
'peaceful-valley-ranch':'On the ranch house, south of the red-roofed lodge.',
'old-east-entrance-station':'On the roof of the station, in a clearing between two trees where the park\'s path ends.',
'st-demetrius-church-fairfield':'On the church, which OpenStreetMap names, in its belt of trees.',
'river-bend-overlook-shelter':'On the shelter roof at the tip of the ridge.',
'slope-county-war-memorial':'On the small paved plot at the northwest corner of the courthouse, where the marker database describes it.',
'dickinson-post-office':'On the building at the address given in the Register form.',
'belfield-memorial-hall':'On the hall at its street address, beside the pool.',
'prairie-outpost-park-dickinson':'On the row of small buildings behind the museum.',
'rushmore-cave-keystone':'On the visitor buildings by the lot; the cave runs under the hill behind.',
}
