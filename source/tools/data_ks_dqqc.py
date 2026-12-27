#!/usr/bin/env python3
# Ellsworth County, Kansas (Wilson, Ellsworth, Holyrood, Carneiro), and nine rocks and caves in Missouri, Kansas and Nebraska
# left over from the batch rock_moks: batch ks_dqqc, December 27, 2026. Sources: the National Register forms for the county,
# the Historical Marker Database, Legends of Kansas and Legends of America, newspapers and state pages, and the pages of
# whoever runs each rock or cave. Every pin was looked at on the Kansas state aerial of 2024 or on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
W1='03001496'
W3='03001497'
ELD='07001065'
SCH=L('Legends of Kansas: old schools of Ellsworth County','https://legendsofkansas.com/ellsworth-county-old-schools/')

BATCH={'key':'ks_dqqc','label':'Kansas: Ellsworth County','added':'2026-12-27 04:49'}

PLACES=[
N('midland-railroad-hotel-wilson','Midland Railroad Hotel','Wilson','ks','hotel','standing',38.82562,-98.47312,'exact','open','walk','','1899; rebuilt after a fire in 1902',
'Traveling salesmen stepped off the train at Wilson and into this hotel, which stands facing the track. W. B. Power opened it as the Hotel Power on August 7, 1899. '
'Fire gutted it in 1902 and left only the outside walls, and it was rebuilt inside them. Scenes of the film Paper Moon were shot here. It closed in 1988, stood empty, '
'and was reopened in 2003 by a foundation of townspeople. The depot across the street, built in 1879, was taken down in 1983.',
look='Three stories of hand-pitched local limestone under a metal mansard roof, with a buff brick rear wing of 1915. The lobby front was laid out so that baggage carts '
'could be rolled straight in from the depot. The name is set in tile at the entrance, and the basement held a sample room where salesmen spread out their goods. '
'After the 1902 fire, escape chains were bolted beside the third-floor windows.',
hook='A prairie railroad hotel whose stone walls outlived a fire that burned out everything inside them.',
accn='414 26th Street. A working hotel with a tavern in the basement; no hours were found, so call ahead. The outside is seen from the street.',
links=[NR('02000716'),L('Atlas Obscura: Midland Railroad Hotel','https://www.atlasobscura.com/places/midland-railroad-hotel')],
brick='no',bcol='buff',stars='3',hours='?'),

N('czech-opera-house-wilson','Wilson Czech Opera House (Turner Hall)','Wilson','ks','theatre','ruins',38.82417,-98.47349,'exact','open','walk','','1901; burned 2009; open-air theater 2025',
'The Sokol, a Czech gymnastic club, built this hall in 1901 for $15,000. Frank Kvasnicka, a stone mason, put it up with about fourteen men, using limestone hauled from Hay '
'Canyon, five miles north, and it was dedicated on November 25, 1901. It held plays, dances, gymnastics and the meetings of the Czech lodges, showed films from 1912 to 1956, '
'and later was a museum. Fire destroyed it in 2009. The walls that were left were braced with steel, a stage was set inside them, and it reopened on August 30, 2025 '
'as an open-air theater.',
look='A limestone front with three broad segmental arches and three-part windows above, and one long side wall, with sky where the roof was. The hall measured 53 by 100 feet. '
'Two old commercial buildings of the same street stand against its west side.',
hook='A burned-out Czech opera house that came back as a theater with no roof.',
accn='415 27th Street, on the south side of the railroad. The walls are seen from the street; the inside is used for concerts and festivals.',
links=[NR(W3,'National Register form, Wilson south side (PDF)'),HM(200928,'A Culture Lives On'),L('Kansas Department of Commerce: the reopening (PDF)','https://www.kansascommerce.gov/wp-content/uploads/2026/07/Wilson-Czech-Opera-SPRINT.pdf')],
builder='Frank Kvasnicka',archw='the National Register form names him as contractor and stone mason; it names no architect',brick='no',stars='3',hours='During concerts and events; the walls can be seen from the street at any time'),

N('tobias-water-tower-jail-wilson','Tobias Water Tower and Old Jail','Wilson','ks','jail','standing',38.82621,-98.47421,'exact','view','walk','','1907; jail until 1963',
'Wilson kept its prisoners in the bottom of a water tower. The city built this round stone tower in 1907 for fighting fires and sprinkling the streets, on a plot 18 feet square '
'leased in May of that year. A town constable used the ground floor to hold prisoners until a train or wagon came to take them to the county seat, and it served as the city jail '
'until a new fire station and jail were built in 1963.',
look='A stout limestone drum about 18 feet across and 25 feet tall, with one door, one low window and two high ones under stone arches. The supply tank and pump that sat on top are gone '
'and a cone of metal covers it. The window bars were put on in 1956.',
hook='A small town jail in the base of a round stone water tower.',
accn='In the alley behind 2520 to 2528 Main Street. Look at the outside from the alley; the inside was not checked.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),HM(200936,'Post Rock Architecture')],
brick='no',stars='4',starsw='a round stone jail that was also the water tower'),

N('downtown-wilson','Downtown Wilson, the Czech Capital of Kansas','Wilson','ks','town','standing',38.82640,-98.47365,'site','public','walk','','founded 1871; buildings mostly 1880 to 1928',
'The town began in 1871 as Bosland, a name taken from the Latin word for an ox, in hopes of a cattle trade that never came. Francis Swehla, the first Czech settler, arrived in 1874 '
'and wrote to Czech newspapers across the country about cheap land and good building stone. Between 1880 and 1904 the settlers built downtown in local limestone, and after 1905 mostly in brick.',
look='Along Main Street: the Bank of Wilson of 1882 at 2508, the Odd Fellows building of 1884 with I.O.O.F. cut in a panel, the Wilson State Bank of 1886 at 2505, the Schermerhorn and Lang '
'store of 1893 with a cast iron and stamped metal front, and Somer Hardware at 2411, which kept its old corrugated awning on wooden posts. Across the tracks at 2711 Main, the Weber and Peirano building of 1904 '
'is a two-story limestone arcade with lion heads along its frieze.',
hook='Two blocks of limestone storefronts built by Czech settlers beside the Kansas Pacific.',
accn='See it from the sidewalks, with street parking. The buildings are businesses and private or city property.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),NR(W3,'National Register form, Wilson south side (PDF)'),HM(200913,'Czech Capital of Kansas')],
brick='some',bcol='mixed',stone='1904',stonew='the National Register form quotes it on the Weber and Peirano building at 2711 Main Street',stars='3'),

N('wilson-grade-school','Wilson Grade School','Wilson','ks','school','standing',38.82753,-98.47331,'exact','view','walk','','1916 to 1917; school until 1998',
'The school was set at the head of Main Street, looking straight down it. It opened in March 1917 with a gymnasium, a library and an auditorium fitted with opera chairs, and the local '
'paper called it an epoch in the development of the town. Classes ended in 1998 and it was later turned into apartments.',
look='Red brick, two and a half stories on a full basement, with plain bands of smooth stone and a parapet that steps up over the middle. Two matching doors stand on either side of the '
'center bay. Most of the windows were replaced before 2003.',
accn='420 24th Street. Now apartments, so people live here: look from the street.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),SCH],
arch='Henry B. Winter',builder='J.T. Dalton and Sons',archw='named in the National Register form; Winter was of Manhattan, Kansas, and the builders of Junction City',
brick='yes',bcol='red',stars='2'),

N('lang-memorial-library-wilson','Lang Memorial Library','Wilson','ks','library','standing',38.82704,-98.47488,'exact','open','walk','','1923 to 1924',
'A gift of $10,000 built this small library. Work was under way in 1923 and it opened in August 1924. It is still the town library.',
look='A one-story red brick box dressed in the grand manner, with touches of the Italian Renaissance and the Beaux Arts, and the name Lang Memorial Library on a panel over the door.',
accn='2405 Avenue F, at 24th Street. Open to the public as a library; no hours were found.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),HM(200936,'Post Rock Architecture')],
arch='Smith & English',builder='F.L. Henderson',archw='named in the National Register form; the architects were of Hutchinson, the builder of Larned',
brick='yes',bcol='red',stars='2',hours='?'),

N('first-presbyterian-wilson','First Presbyterian Church','Wilson','ks','worship','standing',38.82703,-98.47195,'exact','view','walk','','1910 to 1911',
'This was one of the first brick buildings in a downtown of stone. It replaced a stone church of 1880, cost $12,000, and was dedicated on July 16, 1911.',
look='Red brick on a limestone foundation, with big half-round windows. The odd part is the squat corner tower, brick below and wood above, with a window like a circle that has lost a quarter, and four little pyramid roofs round a big one. '
'The National Register form describes memorial stained glass inside and a brass chandelier with 31 lights.',
accn='319 24th Street. Look from the street; service times were not found.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),HM(200936,'Post Rock Architecture')],
brick='yes',bcol='red',stars='2'),

N('united-methodist-wilson','Wilson United Methodist Church','Wilson','ks','worship','standing',38.82704,-98.47535,'exact','view','walk','','1888; enlarged 1893',
'The Methodists built a church in 1885 and lost it to a fire in 1888. They put up this one the same year for $4,450 and held the first service on January 6, 1889. '
'The bell tower and a Gothic addition followed in 1893. The Methodists have used it ever since.',
look='Two dates side by side in the same stone: plain square-headed windows on the part of 1888, smooth pointed arches on the part of 1893. The tower stands in the angle between them, its roof split into two tiers with the bell hanging in the open gap.',
accn='2404 Avenue F, at 24th Street. Look from the street; service times were not found.',
links=[NR(W1,'National Register form, Wilson Main Street (PDF)'),HM(200936,'Post Rock Architecture')],
brick='no',stars='2'),

N('st-wenceslaus-wilson','St. Wenceslaus Catholic Church','Wilson','ks','worship','standing',38.82234,-98.47275,'exact','open','walk','','1906; rebuilt 1912',
'The Czech Catholics of Wilson formed a parish in 1882 and finished a first church in 1885. The larger stone church that followed was dedicated in September 1906, burned in 1910, and was rebuilt '
'on the same foundation and walls and dedicated again in November 1912. A second fire damaged the sanctuary in 1942.',
look='A stone church at the south edge of town, beside its parish center of 1964.',
accn='2807 Avenue D. An active parish of the Diocese of Salina; go in at Mass times.',
links=[L('Diocese of Salina: St. Wenceslaus Parish','https://salinadiocese.org/parish/st-wenceslaus-parish-wilson/')],
brick='no',stars='2',hours='Mass Sunday 10 am, Monday 6 pm, Tuesday, Thursday and Friday 7:30 am'),

N('downtown-ellsworth','Downtown Ellsworth, a cattle town','Ellsworth','ks','town','standing',38.72955,-98.23085,'site','public','walk','','1867; cattle town 1871 to 1875',
'Texas herds were driven to the railroad here from 1871 to 1875. In 1873 Sheriff Whitney, unarmed on his way to a Sunday picnic, was shot after he had calmed a quarrel, and the '
'gambler Ben Thompson held off the police while his brother Billy rode out of town. Fires took most of the wooden town. What stands now went up from the 1870s on, much of it for one man, '
'the sheep rancher and investor E. W. Wellington.',
look='Brick streets and two-story fronts along Douglas Avenue. The Masonic Building of 1898 at 208 to 210 has a frieze of brick diamonds. Beneath it is a paved underground corridor, with doors and windows '
'opening on basement shops and an old bowling alley whose chalked scores were still on the walls when it was surveyed. The Citizens State Bank of 1912 at 126 has massive round Doric columns, and the Central National '
'Bank of 1915 at 201 has fluted Corinthian ones. Signs of a walking tour mark the cowtown sites round the old plaza by the tracks.',
hook='A Texas cattle town with a street of shops buried under its main street.',
accn='See it from the public sidewalks, with street parking. The buildings are private or businesses, and the underground corridor is inside one of them: nothing found says it is shown to visitors.',
links=[NR(ELD,'National Register form, downtown Ellsworth (PDF)'),HM(54169,'Historical Plaza Walking Tour'),HM(54180,'Kansas Pacific Railroad Depots'),HM(54118,'Grand Central Hotel')],
brick='some',bcol='mixed',stars='3'),

N('insurance-building-ellsworth','Insurance Building','Ellsworth','ks','shop','standing',38.72911,-98.23102,'exact','view','walk','','1887 to 1888; altered 1929',
'E. W. Wellington and M. K. Brundage built this for their insurance business, and in the summer of 1887 the Ellsworth Reporter wrote that it was being moved forward as rapidly as men could do it. '
'A bank soon took the main floor. In 1929 the same builder, Frank Easterly, was hired back to lower the whole first floor by four feet, so that customers no longer had to climb seven steps.',
look='A round metal-clad bay window hangs from the upper corner over the sidewalk, with five curved panes; the local paper called it a seven days wonder. Below is a cast iron storefront by Christopher and Simpson '
'of St. Louis with their seal on a pier. The brick is corbelled in arched panels, and patches of paler brick on the side wall show where the windows were dropped. The words Insurance Building are pressed into the metal gable.',
hook='A corner bay window of curved glass hung over the sidewalk of a cattle town.',
accn='115 North Douglas Avenue. Look from the street. It is to be the National Drovers Hall of Fame, whose own page said it was not open and under restoration.',
links=[NR('06000595'),L('National Drovers Hall of Fame','https://nationaldrovershalloffame.org/')],
builder='Frank Easterly',archw='the National Register form names him as the builder in 1887 and of the 1929 changes',
brick='yes',bcol='red',stars='3'),

N('hodgden-house-ellsworth','Hodgden House Museum','Ellsworth','ks','house','standing',38.72829,-98.23277,'exact','open','walk','','late 1870s',
'Perry Hodgden came from Ohio in 1867 and at one time or another was postmaster, storekeeper, treasurer of the town company and part of a livery business. A fire in 1875 burned the frame buildings on his block, '
'and the National Register form says he built this stone house after it, in the late 1870s, with a large addition in the early 1880s. Other pages give 1873 or 1878. The county historical society bought it '
'in 1962 for $9,000 and opened it as a museum on May 30, 1963.',
look='Twelve rooms behind massive blocks of hand-hewn local stone with deep bracketed eaves. Round it are a large stone livery stable of the 1880s, the one-room Black Wolf School of 1912, the depot from the vanished town of Terra Cotta, '
'and a wooden caboose.',
hook='A stone frontier house with a stable, a one-room school, a depot and a caboose gathered round it.',
accn='104 West South Main Street, by the tracks. Run by the Ellsworth County Historical Society; no page of its own with opening hours was found, so call ahead.',
links=[NR('73000754'),SCH],
brick='no',stars='3',conf='',hours='?'),

N('ellsworth-1873-county-jail','Ellsworth County Jail of 1873','Ellsworth','ks','jail','ruins',38.72814,-98.22924,'exact','view','walk','','1873; jail until 1911',
'Before this was built, Ellsworth tied its drunks to fence posts to cool off. The stone jail was designed by Colonel Henry Inman, cost $4,600, and was opened with a community dance in 1874. The first prisoner, J. M. Gruder, '
'escaped, and the paper excused the sheriff because the building was not quite ready. It was used until 1911, later fell in, and has been kept as a ruin with help from a state grant.',
look='A small stone box with its roof gone, between two metal sheds. From above, bare beams and inner walls show. A sign of the plaza walking tour stands by it.',
hook='The jail of a cattle town, opened with a dance and escaped from by its first prisoner.',
accn='120 North Court Avenue. Look from the street; nothing found says it can be entered.',
links=[HM(54094,'1873 County Jail'),NR(ELD,'National Register form, downtown Ellsworth (PDF)')],
arch='Henry Inman',builder='Kinear and Kendall',archw='the National Register form for downtown Ellsworth names both',brick='no',stars='3'),

N('ellsworth-1911-jail-sheriffs-residence','Old County Jail and Sheriff\'s Residence','Ellsworth','ks','jail','standing',38.72865,-98.22887,'exact','view','walk','','1911; jail until about 1981',
'The county built this in 1911 to replace the stone jail a block south, and the sheriff lived in it. A new law enforcement center took over in 1981, an architect used the building as offices, and in 2007 it was '
'empty and falling apart, by the National Register form. What has happened to it since was not found, but on the aerial of 2024 it stands with its roof whole.',
look='It looks more like a mansion than a lockup: red brick, a clay tile roof with many hips, a two-story porch on round Ionic columns, and a dormer with a stained glass light over the middle. A heavy stone arch marks the south side.',
hook='A jail with a two-story columned porch.',
accn='206 North Court Avenue, at First Street. Private property: look from the street.',
links=[NR(ELD,'National Register form, downtown Ellsworth (PDF)')],
brick='yes',bcol='red',stars='3'),

N('arthur-larkin-house-ellsworth','Arthur Larkin House','Ellsworth','ks','mansion','standing',38.72230,-98.23730,'exact','view','drive','','1884 to 1885',
'Arthur Larkin opened the first hotel in Ellsworth in 1867, lost it to a fire, and went on to run hotels and stores. His stone house across the river was finished in 1885. Gas wells on the land heated and lit it, and he '
'set a gas flame with a huge reflector in the cupola, which could be seen for miles over the prairie.',
look='A large limestone house in a ring of cedars. Stone ropes and anchors are carved beside the windows of the main floors, and stone arrows or harpoons beside those of the basement and attic; the carvings are said to have been brought from England at a cost of $12,000. '
'The cupola and the front porch are gone.',
hook='A stone mansion on the prairie carved with ropes, anchors and harpoons, a thousand miles from the sea.',
accn='A quarter mile south of Ellsworth, across the Smoky Hill River. A private home at the end of its own drive, seen only from a distance. Do not go in.',
links=[NR('75000712')],
brick='no',stars='3'),

N('ira-lloyd-stock-farm-ellsworth','Ira E. Lloyd Stock Farm','Ellsworth','ks','farm','standing',38.73485,-98.21124,'exact','view','drive','','about 1900',
'Ira Lloyd, the Ellsworth lawyer who prosecuted Billy Thompson for the shooting of Sheriff Whitney, bought this land from 1889 on and built a farm about 1900 where he raised shorthorn cattle, chickens and turkeys. He gave it a water system of its own, with pipes laid underground to every part of the place.',
look='A frame house with flared eaves, a bunkhouse and a well house of dark brown sandstone, and two tall concrete cylinders. One is a silo. The other, 56 feet high on the hill, looks like a silo but is a water tower, with '
'the tank hidden in its top and said to be stamped with his name.',
hook='A concrete silo that is really a water tower.',
accn='On JJ Avenue, a quarter mile east of highway K-156. A private home up a long gravel drive: the tower is the part to look for from the road.',
links=[NR('14001118')],
brick='no',stars='2'),

N('holyrood-santa-fe-depot','Holyrood Santa Fe Depot','Holyrood','ks','rail','standing',38.58792,-98.41070,'exact','open','walk','','about 1887',
'The Santa Fe built this depot when its line came through in the 1880s, and it has never been moved. The town was then spelled Hollyrood; the local story is that the wind blew one l off the depot sign and nobody put it back. '
'The rails are gone. Townspeople began to restore the building in 2014, and it is now a museum and meeting room.',
look='A long frame depot of the plainest kind, 24 by 62 feet, sided in boards and battens and set on wooden pilings, with a stretch of plank platform at one end and the grain elevators behind.',
hook='A board and batten prairie depot on the spot where the railroad put it.',
accn='North of downtown, on the old railroad ground between Main and Smith Streets. The outside is seen from the street; no opening hours were found.',
links=[NR('10000262')],
brick='no',stars='2',hours='?'),

N('carneiro-ghost-town','Carneiro and its brick school','Carneiro','ks','town','ruins',38.73929,-98.03052,'exact','view','walk','','1882; school 1916 to the 1960s',
'E. W. Wellington, who ran thousands of sheep on this range, laid out the town in 1882 and gave it a Portuguese name for a sheepfold. An older stage stop, Alum Creek Station of 1866, had stood near by. '
'Carneiro had a hotel, stockyards and three general stores. The post office closed on September 30, 1953 and the school in the 1960s. A few families still live here.',
look='The two-story brick school of 1916 stands at the corner of 26th Road and 4th Street with its front steps cracked. It was boarded up but whole in 2010; on the aerial of 2024 much of its roof has fallen in. '
'One of the old general stores and a gas station also stood in recent years, and the white Methodist church of 1895 still held services.',
hook='A sheep town with a two-story brick school whose roof has come down.',
accn='Just south of highway K-140, about halfway between Ellsworth and Brookville. Walk the town roads and look from them: the school and the other old buildings are private and unsafe. Mushroom Rock is a short drive south.',
links=[L('Legends of America: Carneiro','https://www.legendsofamerica.com/carneiro-kansas/'),L('Kansas Ghost Towns: Carneiro (2010)','https://kansasghosttowns.blogspot.com/2010/11/carneiro-kansas.html?m=0'),SCH],
brick='some',bcol='red',stars='3'),

N('liberty-school-wilson-ks','Liberty School','Wilson','ks','school','standing',38.72569,-98.40090,'site','view','drive','','1910',
'A country school of 1910 in the fields between Wilson and the vanished town of Black Wolf. It has been out of use for many years and is used for storage.',
look='One room of brown sandstone under a hipped roof, alone in a square of grass with the outline of a small outbuilding beside it. A pressed tin ceiling and a wood floor are described inside.',
accn='On the south side of Avenue K, a gravel road, about six miles south and four miles east of Wilson. Private: look from the road.',
links=[SCH],
brick='no',stars='2'),

# ---- rocks and caves left from the batch rock_moks
N('smallin-civil-war-cave-ozark','Smallin Civil War Cave','Ozark','mo','rock','standing',37.05085,-93.18733,'exact','open','walk','','described 1818; show cave from 1962',
'Henry Schoolcraft walked into this cave in 1818 on his journey through the Ozarks, and his note on it is called the first written account of a cave in the region. The Smallin family settled here in 1852. '
'Neighbors held picnics in the great cool entrance and kept milk and butter in boxes in its cold spring. Soldiers from the army post at Ozark came to see it in the Civil War, though the present owner says there is no proof '
'that the cave was used for the war itself. A church camp owned it from 1970, and it reopened for tours in 2010.',
look='A huge arched mouth in a wooded bluff and a half-mile walk with no stairs. Initials of soldiers, pioneers and local people are cut in a formation called the Indian Staircase. Blind crayfish live in the water.',
hook='A cave that was in turn a landmark, a refrigerator, a picnic ground and a wall for soldiers\' initials.',
accn='3575 North Smallin Road. Private, seen by guided tour, about an hour. Outside summer it is shut on Thursdays and opens on Wednesdays only by call, 417-551-4545.',
links=[L('Smallin Civil War Cave','http://www.smallincave.com/'),L('KSMU Ozarks Public Radio: the cave and the Civil War (2018)','https://www.ksmu.org/local-history/2018-12-07/in-a-cave-rumored-to-have-ties-to-civil-war-theres-evidence-of-more-practical-uses'),L('Showcaves.com: Smallin Cave','https://www.showcaves.com/english/usa/showcaves/Smallin.html')],
brick='no',stars='3',hours='March to December: Mon, Tue, Fri, Sat 9:30 to 5, Sun 1 to 5; Memorial Day to Labor Day: Mon to Sat 9:30 to 5, Sun 1 to 5; other days and January, February by call'),

N('rock-bridge-devils-icebox-columbia','Rock Bridge and the Devil\'s Icebox','Columbia','mo','rock','standing',38.87140,-92.32652,'site','public','walk','','mill village 1800s; state park 1967',
'A village once lived off this natural bridge. Settlers built a stone dam at it to drive a gristmill with the stream that comes out of the cave. In 1834 a paper mill was started here, which the park calls the first west of the Mississippi, '
'and in 1847 a whiskey distillery. There were a blacksmith, a store and houses, and the place was later named Pierpont, meant as French for rock bridge. The state park was begun by a father whose nine-year-old daughter had been killed by a car, '
'so that children would have a safe place to play.',
look='The bridge is a tunnel 125 feet long, left when the rest of the cave roof fell in, with a boardwalk through the hollow and over it. Farther on is the Devil\'s Icebox, a double sinkhole that breathes cold air over an underground stream. '
'No mill is described as standing.',
hook='A natural stone bridge that once had a paper mill and a distillery beside it.',
accn='Rock Bridge Memorial State Park, south of Columbia; the boardwalk loop starts from the lot at the Devil\'s Icebox trailhead. The upstream cave is closed to protect bats. Visitors may go into Connor\'s Cave, downstream.',
links=[L('Missouri State Parks: Rock Bridge, general information','https://mostateparks.com/page/rock-bridge-memorial-state-park/general-information-rock-bridge')],
th=[38.87312,-92.32596],thn='Devil\'s Icebox trailhead',
brick='no',stars='3'),

N('washington-state-park-petroglyphs','Washington State Park petroglyphs','De Soto','mo','rock','standing',38.07796,-90.68406,'exact','public','walk','','about A.D. 1000',
'The park holds the largest group of rock carvings yet found in Missouri. They are linked to ceremonies of the Mississippian people, who are believed to have lived here about A.D. 1000. In the 1930s Company 1743 of the Civilian '
'Conservation Corps, a company of African American men, built the park in stone. They called their barracks Camp Thunderbird after the carvings and cut a thunderbird into the chimney of the lodge.',
look='At the main site a level paved path leads to an open roofed shelter with a deck that looks down on the carvings, among them a bird. A smaller group has its own deck beside the interpretive center. '
'Look also for the stonework of Company 1743: the Thunderbird Lodge, the 1,000 Steps Trail and an eight-sided lookout.',
hook='Thousand-year-old carvings under a roof, in a park built by African American men of the Conservation Corps.',
accn='Open to the public by the state park, 7 am to sunset all year, on the north side of Highway 104 near the north entrance. Tours are usually given on Saturdays at 2 pm from Memorial Day to Labor Day. Stay on the walks and never step on the carvings.',
links=[L('Missouri State Parks: the petroglyphs','https://mostateparks.com/page/washington-state-park/petroglyphs'),L('Missouri State Parks: Washington State Park, general information','https://mostateparks.com/page/washington-state-park/general-information-washington')],
th=[38.07851,-90.68313],thn='Parking for the main site',
brick='no',stars='3',hours='7 am to sunset, all year'),

N('bridal-cave-camdenton','Bridal Cave','Camdenton','mo','rock','standing',38.02430,-92.79173,'site','open','walk','','explored 1856; opened October 16, 1948',
'Couples have been married underground here since June 1, 1949, more than 4,000 of them by the count of the cave and the state travel office. The cave says it was first explored in 1856. The name comes from a story of an Osage wedding '
'printed by a former owner, R. G. Scott, in a book of Indian romances; no other source for that wedding was found. In 1948 the owners dug out an entrance that had been 18 inches by 36, lit the cave and opened it to the public.',
look='The chapel is a chamber in front of a great curtain of dripstone called the Pipe Organ. Farther in is a pool 18 feet deep, Mystery Lake, where old timbers of unknown origin lie under water.',
hook='A cave beside the Lake of the Ozarks where weddings have been held since 1949.',
accn='526 Bridal Cave Road, off Old Route 5 north of Camdenton, or by boat to its dock. Private, seen by paid guided tour. Closed New Year\'s Day, Thanksgiving and Christmas.',
links=[L('Bridal Cave: its own history','https://bridalcave.blogspot.com/2015/11/the-history-of-bridal-cave.html'),L('Bridal Cave: the original opening','https://bridalcave.blogspot.com/2017/03/the-original-opening-of-bridal-cave.html'),L('Visit Missouri: Bridal Cave','https://visitmo.com/things-to-do/bridal-cave-thunder-mountain-park'),W('Bridal Cave')],
th=[38.02349,-92.79123],thn='Visitor parking',
brick='no',stars='3',hours='Open all year from 9 am; check the closing time and tours with the cave'),

N('castle-rock-quinter','Castle Rock','Quinter','ks','rock','standing',38.86122,-100.16983,'exact','view','drive','','stage road landmark; spire fell 2001',
'Stagecoaches of the Butterfield Overland Despatch steered by this chalk tower on the way from Atchison to Denver, and a station stood near by. Lieutenant Julian Fitch, who surveyed the Smoky Hill Trail, named it because it looked to him '
'like an old English castle. The railroad soon put the stages out of business. In 2001 a thunderstorm brought down the top of its tallest spire.',
look='Pale spires of chalk standing alone on flat grassland, laid down on the floor of an ancient sea. A bluff of chalk badlands lies to the south.',
hook='A lone chalk castle on the plains that stagecoach drivers steered by.',
accn='On private ranch land whose owners let the public in from dawn to dusk, with no camping. South of Quinter on unpaved roads that may be impassable when wet. Do not climb it: the chalk is soft and falling.',
links=[L('GeoKansas: Castle Rock','https://geokansas.ku.edu/castle-rock'),L('Kansas Magazine: Sentinel of the Plains','https://www.travelks.com/kansas-magazine/articles/post/sentinel-of-the-plains/')],
th=[38.86128,-100.16944],thn='Turnaround beside the rock',
brick='no',stars='4',starsw='a chalk tower alone on the plains',hours='Dawn to dusk'),

N('rock-city-minneapolis-ks','Rock City','Minneapolis','ks','rock','standing',39.09102,-97.73559,'exact','open','walk','','written up 1898; park since the late 1960s',
'Two hundred giant stone balls lie in a pasture here. A legend printed in the Topeka paper in 1898 made them the eggs of the Thunderbird; where the tale came from is not known. Scholars took them for glacial boulders or corals until a geologist worked out in '
'1937 that they are lumps of sandstone that hardened in place while the softer rock wore away. Cattle wandered among them until the late 1960s, when a local nonprofit bought the pasture. It is a National Natural Landmark.',
look='Round boulders 10 to 20 feet across, some split, some mushroom shaped, in clusters along a low rise. The swirls on their sides are the layers of an ancient sandy shore.',
hook='Two hundred stone balls as big as trucks in a Kansas field.',
accn='1051 Ivy Road, southwest of Minneapolis off highway K-106. Run by a nonprofit that charges a small admission.',
links=[L('GeoKansas: Rock City','https://geokansas.ku.edu/rock-city'),L('Legends of Kansas: Rock City','https://legendsofkansas.com/?p=21279'),HM(79957,'Rock City'),W('Rock City, Kansas')],
th=[39.09067,-97.73571],thn='Parking loop',
brick='no',stars='3',hours='Dawn to sunset all year; gift shop 9 to 5 daily, March through August'),

N('courthouse-and-jail-rocks-bridgeport','Courthouse and Jail Rocks','Bridgeport','ne','rock','standing',41.59712,-103.11622,'exact','public','walk','','recorded 1812; named by 1837',
'After weeks of flat plains this was the first great sight on the overland trails. Robert Stuart wrote of the rocks in 1812, and the name Courthouse was in use by 1837. Travelers also called it the Castle, the Church, the Capitol and the Coffin, and only Chimney Rock '
'turns up more often in their diaries. Some went five miles out of their way to see it. The Pony Express passed on the west side, with a station on Pumpkin Creek, and so did the later stage road to Deadwood. '
'A Pawnee story tells of a fight with the Sioux here.',
look='Two buttes of clay and sandstone standing 400 feet above the river valley, the smaller one the Jail. The south faces drop sharply to Pumpkin Creek. No old carved names are described in any source that was read.',
hook='The first big landmark on the road west, mistaken by travelers for a ruined castle.',
accn='Five miles south of Bridgeport off Highway 88; the last stretch is unpaved. The National Park Service says the rocks are open to the public all year in daylight, with no staff or facilities, and that the old trail to the top has worn away and is dangerous.',
links=[L('National Park Service: Courthouse and Jail Rocks','https://www.nps.gov/places/000/courthouse-and-jail-rocks.htm'),L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/350091a4-bbc2-4123-aa20-8841cd0ab00c'),L('History Nebraska: Courthouse and Jail Rocks','https://history.nebraska.gov/courthouse-and-jail-rocks'),W('Courthouse and Jail Rocks')],
th=[41.59832,-103.11396],thn='Parking loop at the end of the road',
brick='no',stars='3',hours='Daylight, all year'),

N('scotts-bluff-summit-road-gering','Scotts Bluff and its Summit Road','Gering','ne','rock','standing',41.83351,-103.70971,'exact','public','drive','','road opened September 19, 1937',
'The bluff is named for Hiram Scott, a fur trader whose body was found at its foot. In the Depression the Civilian Conservation Corps finished a road to the top, boring three tunnels through the cliffs. It opened on September 19, 1937.',
look='A narrow road 1.6 miles long that climbs through three tunnels from the visitor center to the summit. The pavement is the oldest concrete road in Nebraska. The pin is on the middle tunnel.',
hook='Three tunnels and the oldest concrete road in Nebraska, up the side of a trail landmark.',
accn='Scotts Bluff National Monument, west of Gering. Nothing over 25 feet long or 11 feet 7 inches high, and no trailers. The road is shut at times for rockfall or weather: call the park at 308-436-9700.',
links=[L('National Park Service: the Summit Road','https://www.nps.gov/places/the-summit-road.htm'),L('National Park Service: common questions','https://www.nps.gov/scbl/faqs.htm'),L('National Park Service: hours','https://www.nps.gov/scbl/planyourvisit/hours.htm')],
brick='no',stars='3',hours='Grounds sunrise to sunset daily; ask the park for the road\'s own hours'),

N('teter-rock-greenwood-county','Teter Rock','Teterville','ks','rock','standing',38.02959,-96.42354,'exact','view','drive','','pile of the late 1870s; slab of 1954',
'James Teter piled stones on this hilltop in the late 1870s to guide homesteaders looking for the Cottonwood River. Settlers later carried the pile off to build with. In 1954 the county historical society stood a new stone here in his honor. '
'An oil boom about 1920 had made a town below, Teterville, which had a post office from 1927 to 1962 and of which no building is left.',
look='A slab of rock 16 feet tall on end on a bare hill, with a view over miles of the Flint Hills.',
hook='A lone standing stone over a vanished oil town.',
accn='In a private pasture that visitors are let into by a rutted drive, about 11 miles east of Cassoday on Teter Hill Road and a mile south; look for a small sign. Stay on the drive and leave the cattle alone. The access was described in 2009 and 2018.',
links=[L('Kansas Sampler: is it the rock or the view (2009)','https://kansassampler.blogspot.com/2009/09/is-it-rock-or-view.html'),L('Travel Kansas: Teter Rock (2018)','https://www.travelks.com/blog/stories/post/time-at-teter-rock/'),W('Teterville, Kansas')],
brick='no',stars='2'),
]

PIN_NOTES={
'midland-railroad-hotel-wilson':'On the roof of the hotel, which the aerial of 2024 shows with red metal along its street edge.',
'czech-opera-house-wilson':'Inside the roofless walls, plain on the aerial of 2024.',
'tobias-water-tower-jail-wilson':'On the small round roof in the alley behind Main Street.',
'downtown-wilson':'On Main Street between 25th and 26th Streets.',
'wilson-grade-school':'On the roof of the school at the head of Main Street.',
'lang-memorial-library-wilson':'On the roof of the library.',
'first-presbyterian-wilson':'On the roof at the street address, a building with crossed gables on the southeast corner.',
'united-methodist-wilson':'On the roof at the street address, across 24th and Avenue F from the library.',
'st-wenceslaus-wilson':'On the church roof; the shadow of its steeple shows on the aerial.',
'downtown-ellsworth':'On Douglas Avenue at First Street, in the middle of the business blocks.',
'insurance-building-ellsworth':'On the roof of the narrow building beside the alley at 115 North Douglas.',
'hodgden-house-ellsworth':'On the brown roof of the house; the large pale roof east of it is the livery.',
'ellsworth-1873-county-jail':'On the roofless walls between two metal sheds, 9 m from the point given with the marker.',
'ellsworth-1911-jail-sheriffs-residence':'On the many-hipped roof at the corner of First Street and Court Avenue.',
'arthur-larkin-house-ellsworth':'On the roof of the house inside its ring drive.',
'ira-lloyd-stock-farm-ellsworth':'On the roof of the house. The tall water tower is about 85 m to the southwest, by its long shadow.',
'holyrood-santa-fe-depot':'On the red roof of the depot; its plank platform shows at the west end.',
'carneiro-ghost-town':'On the old school at the northwest corner of 26th Road and 4th Street, its roof open on the aerial of 2024.',
'liberty-school-wilson-ks':'On the only building along this stretch of Avenue K that stands in its own small square of grass with a hipped roof. It is four miles east of Wilson; the page that describes the school says four and a half, so this is taken to be the school, not proved.',
'smallin-civil-war-cave-ozark':'OpenStreetMap\'s cave entrance, in the woods just southwest of the visitor buildings.',
'rock-bridge-devils-icebox-columbia':'OpenStreetMap maps an unnamed cave opening here, between the trailhead and the Devil\'s Icebox, on the line of the boardwalk; it is taken to be the rock bridge. Trees hide it from the air. The Icebox itself is mapped at 38.86998, -92.32672.',
'washington-state-park-petroglyphs':'On the roof of the shelter over the main group of carvings.',
'bridal-cave-camdenton':'OpenStreetMap\'s cave entrance, in the hillside just north of the visitor building.',
'castle-rock-quinter':'On the rock, plain on the state aerial of 2024.',
'rock-city-minneapolis-ks':'In the middle of the main cluster of boulders.',
'courthouse-and-jail-rocks-bridgeport':'On Courthouse Rock; Jail Rock is about 300 m to the east.',
'scotts-bluff-summit-road-gering':'On the middle one of the three tunnels as OpenStreetMap maps them.',
'teter-rock-greenwood-county':'On the stone, by its shadow, in the turnaround at the end of the drive.',
}
