#!/usr/bin/env python3
# Lake County, Ohio (Painesville, Kirtland, Mentor, Willoughby, Madison), batch oh_wqle, December 27, 2026, with four places elsewhere
# in Ohio from the leads of batch court_oh2. Sources: National Register records and two forms, the Historical Marker Database, Lake
# Metroparks, the National Park Service, the Church of Jesus Christ of Latter-day Saints' visitor pages, SAH Archipedia, the Lake County
# History Center, the News-Herald's history blog, the cities of Mentor and Wickliffe by way of their own papers, Clio, Courthouses.co,
# the Sandusky County Visitors Bureau, the Belmont County Heritage Museum and Wikipedia. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m=%d'%n)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
MYLAKE=L('My Lake County: nine historic places','https://mylakeoh.squarespace.com/heritage-blog-1/2019/7/1/9-great-historic-places-to-visit-in-lake-county')

BATCH={'key':'oh_wqle','label':'Ohio: Lake County (Painesville, Kirtland, Mentor)','added':'2026-12-27 06:30'}

PLACES=[
N('kirtland-temple-kirtland','Kirtland Temple','Kirtland','oh','worship','standing',41.62532,-81.36221,'exact','open','drive','','1833–1836',
'The first temple of the Latter Day Saints, begun in 1833 and dedicated by Joseph Smith on March 27, 1836. The walls are local sandstone about two feet '
'thick, covered in stucco with broken glassware and china mixed in to make it shine. The Community of Christ owned it until 2024, when it passed to The Church of '
'Jesus Christ of Latter-day Saints.',
look='A tall, pale, plain block with a bell tower: tall pointed windows, dormers with Greek fret patterns, an oculus in the front gable and twin front doors. Inside are box pews, '
'a barrel-vaulted ceiling and three-tiered pulpits at both ends of the hall.',
accn='9020 Chillicothe Road. Owned by The Church of Jesus Christ of Latter-day Saints. Guided tours of about an hour start at the visitors\' center. Three floors, no elevator.',
hours='Mon-Sat 10-5, Sun 1-5, by guided tour',
links=[L('The Church of Jesus Christ of Latter-day Saints: Kirtland Temple','https://www.churchofjesuschrist.org/learn/locations/kirtland-temple?lang=eng'),L('SAH Archipedia: Kirtland Temple','https://sah-archipedia.org/buildings/OH-01-085-0017'),NR('69000145'),HM(262141,'Kirtland Temple')],
arch='Joseph Smith; Artemus Millet; Jacob Bump; Truman O. Angell',archw='SAH Archipedia says Millet, Bump and Angell turned Joseph Smith\'s idea into a plan; the National Register record also names Smith.',
brick='no',bcol='none',stars='4'),

N('newel-k-whitney-store-historic-kirtland','Whitney Store and Historic Kirtland','Kirtland','oh','shop','standing',41.62926,-81.36147,'exact','open','walk','','1826',
'A general store built in 1826 by Newel K. Whitney, which also held the village post office. Joseph and Emma Smith later lived in part of it, and the School of the '
'Prophets met upstairs in the winter of 1833. It is the heart of a small restored village kept by The Church of Jesus Christ of Latter-day Saints.',
look='A small restored store, stocked with barrels and shelves as a shop, with the rooms upstairs furnished too. Around it are the Whitney house, the Johnson Inn, and rebuilt copies of an '
'ashery, a sawmill and a schoolhouse of 1819.',
accn='7800 Kirtland Chardon Road, with a visitors\' lot on Whitmer Street. Tours are led by missionaries.',hours='Mon-Sat 10-5, Sun 1-5, guided',
links=[L('The Church of Jesus Christ of Latter-day Saints: Whitney Store','https://www.churchofjesuschrist.org/learn/locations/whitney-store?lang=eng'),NR('84003759'),HM(300264,'the schoolhouse')],
th=[41.62885,-81.35996],thn='Historic Kirtland visitors\' lot on Whitmer Street',brick='?',stars='3'),

N('lawnfield-garfield-home-mentor','Lawnfield, the Garfield home and gasholder','Mentor','oh','house','standing',41.66402,-81.35099,'exact','open','walk','','1832–1894',
'James A. Garfield bought this farmhouse in 1876, added eleven rooms in 1880 and ran for president from the front porch. Four years after he was killed, his widow added a memorial library, called the '
'first presidential library. The oddest building is out back: when gas was struck on the farm in 1885, the family built a stone and brick gasholder to light the house, and half of it still stands.',
look='A big gabled house on Mentor Avenue, red-roofed from the air. Behind it stand a windmill 60 feet above its stone base, first built in 1894 with a 500-barrel tank inside the tower, '
'the half gasholder, and the carriage house of 1893 that took the place of the rest. A lane marks where campaign trains stopped in 1880.',
accn='8095 Mentor Avenue, James A. Garfield National Historic Site, National Park Service. House by guided tour; tours start from the visitor center.',
hours='Grounds and visitor center: daily 10-5 May-Oct (May house tours after noon), Fri-Sun 10-5 Nov-Apr; closed some holidays. Last tour between 3 and 4',
links=[L('National Park Service: operating hours','https://www.nps.gov/jaga/planyourvisit/hours.htm'),HM(49120,'Gasholder Building'),HM(49121,'Windmill'),W('James A. Garfield National Historic Site')],
brick='?',stars='3'),

N('halle-estate-ruins-penitentiary-glen','Ruins of the Halle summer estate','Kirtland','oh','mansion','ruins',41.61119,-81.33392,'area','public','walk','','1912 to 1930s',
'Samuel and Blanche Halle of Cleveland bought 184 acres here in 1912 and grew a log cabin into a Tudor summer house. It burned before the park district bought the land in the 1970s, '
'and the woods have closed over what is left: walls, garden steps and the ends of a footbridge.',
look='Portions of the house\'s stone walls, a stone archway and stone-lined paths by the mason Jack Burnett, and the stone pillars of a wooden suspension bridge over Stoney Brook. The cement of '
'a swimming pool lies in the creek bed. The horse barn of 1930, now the Nature Center, is the only whole building of the farm.',
accn='Penitentiary Glen Reservation, 8668 Kirtland-Chardon Road, Lake Metroparks. Pick up the Halle Farm guide and follow the Halle Home Connector from the Nature Center. Stay on the trails: the gorge itself is open only on guided hikes. Trails 6 am to 11 pm.',
links=[L('Lake Metroparks: Halle Farm guide','https://lakemetroparks.com/wp-content/uploads/2022/08/HalleFarm-guide-web.pdf'),L('Lake Metroparks: Penitentiary Glen','https://www.lakemetroparks.com/?p=291'),L('Great American Hikes: Penitentiary Glen','https://www.greatamericanhikes.com/post/hiking-penitentiary-glen-reservation-waterfalls-forest-and-forgotten-ruins')],
builder='Jack Burnett',archw='The Lake Metroparks guide names Burnett as the mason of the stonework; no architect is named.',
th=[41.61216,-81.33174],thn='Penitentiary Glen main lot, Lake Metroparks',brick='no',bcol='none',stars='3'),

N('indian-point-totem-stone-leroy','Camp Wissalohichan and its Totem Stone','Leroy Township','oh','curio','standing',41.72060,-81.17312,'site','public','walk','','1901 to 1910s',
'Charles Lyman bought this high point over the Grand River in 1901 and ran a summer camp for boys with military drill. The campers carved their names in the rock. One was George E. Stevens, who cut his in 1913 '
'and died in France in 1918; somebody came back and added the news to the stone.',
look='A boulder covered in campers\' names beside the trail near the point, and the Stevens stone with its added line, "killed in action 1918". About 100 yards east along the same ridge, two low earthen walls with ditches cross it from edge to edge. Markers date them to about 140 B.C.; please keep off them.',
accn='Indian Point Park, Seeley Road, Lake Metroparks. Open 6 am to 11 pm. Seeley Road is closed to cars between the two lots, so walk in from either.',
links=[L('Lake Metroparks: Indian Point Park','https://lakemetroparks.com/?p=1532'),HM(299834,'George E. Stevens Memorial Stone'),HM(299751,'Indian Point')],
th=[41.71997,-81.17551],thn='Indian Point Park lot on Seeley Road, west side',brick='no',bcol='none',stars='3'),

N('pleasant-valley-road-bridge-willoughby-hills','Pleasant Valley Road Bridge','Willoughby Hills','oh','bridge','standing',41.58966,-81.40256,'exact','public','drive','','1881',
'A wrought iron truss of 1881 by the Wrought Iron Bridge Company of Canton, 163 feet long and one lane wide. Its marker calls it a Whipple truss and one of fewer than ten of the kind left in Ohio. Until 1952 it carried U.S. 6. '
'It closed in 2001, was taken apart, and was put back up here in 2005 with most of its first iron.',
look='A tall, lacy web of thin iron over the Chagrin River, with name plates and ornament over each end. It still carries cars, one lane wide.',
accn='Pleasant Valley Road at Dodd Road, owned by the City of Willoughby Hills. There is a small lot at the west end; mind the traffic on the deck.',
links=[HM(137135,'Pleasant Valley Road Bridge'),MYLAKE],
builder='Wrought Iron Bridge Co.',archw='The marker at the bridge names the company.',
th=[41.58899,-81.40327],thn='Lot at the west end of the bridge',brick='no',bcol='none',stars='3'),

N('coulby-mansion-wickliffe','Coulby Mansion (Wickliffe City Hall)','Wickliffe','oh','mansion','standing',41.59568,-81.47784,'exact','open','drive','','1912–1915',
'Harry Coulby ran a fleet of Great Lakes ore boats, and this was his house, modeled on the Grand Trianon at Versailles and said to have cost about a million dollars. It was later a Catholic girls\' '
'school. The city bought it in 1954 and has used it as city hall ever since.',
look='A long white house faced in glazed terra cotta, in a 54-acre park. Over the main stair is a Tiffany stained glass skylight, and there are Tiffany chandeliers.',
accn='28730 Ridge Road, in Coulby Park. A working city hall: the public rooms and stair can be seen in office hours.',hours='City hall Mon-Fri 8-4:30',
links=[L('Clio: Coulby Mansion','https://www.theclio.com/entry/71015'),NR('79001875'),HM(134106,'Coulby Mansion')],
arch='Frederick W. Striebinger',archw='The National Register record names him.',conf='mixed',
th=[41.59468,-81.47851],thn='Coulby Park lot off Bishop Road',brick='no',bcol='none',stars='3'),

N('chapin-forest-temple-quarry-kirtland','Kirtland Temple quarry, Chapin Forest','Kirtland','oh','mine','traces',41.59796,-81.34888,'site','public','walk','','1830s',
'Berea sandstone cut here in the 1830s went into the Kirtland Temple, about two miles north. The quarry is now a pond and a rocky streambed inside a county park.',
look='From a small wooden bridge you can see the marks left in the ledge by hand drills. The Stonecutters Loop past Quarry Pond is about an eighth of a mile.',
accn='Chapin Forest Reservation, 9938 Chillicothe Road, Lake Metroparks, open 6 am to 11 pm. Small lot at the trailhead.',
links=[L('The Church of Jesus Christ of Latter-day Saints: the quarry','https://www.churchofjesuschrist.org/learn/locations/stannard-quarry'),L('Lake Metroparks: Chapin Forest','https://www.lakemetroparks.com/?p=585')],
th=[41.59758,-81.34893],thn='Quarry Pond lot, Chapin Forest',brick='no',bcol='none',stars='2'),

N('old-iron-bridge-hidden-valley-madison','Old iron bridge at Hidden Valley','Madison Township','oh','bridge','traces',41.74063,-81.04677,'site','public','walk','','1893–1962',
'A one-lane iron bridge by the King Bridge Company, put up over the Grand River in 1893. By December 1959 it had sagged so badly that 200 children had to get off their school buses and walk across. Five local women led the campaign for the '
'high-level bridge that replaced it in September 1962.',
look='An abutment, the original plaque and one stone pier are left. The pin is on the park side of the river, where Klasen Road stops short at the bank and the 1960 government map draws the bridge. The tall modern span is just downstream.',
accn='Hidden Valley Park, 4872 Klasen Road, Lake Metroparks, open 6 am to 11 pm. Look from the bank.',
links=[L('Madison Historical Society: the Hidden Valley bridge','https://madisonohiohistoricalsociety.org/?p=1424'),MYLAKE,L('Lake Metroparks: Hidden Valley Park','https://www.lakemetroparks.com/parks-trails/hidden-valley-park')],
builder='King Bridge Company',archw='My Lake County\'s heritage page names the company.',
th=[41.74124,-81.04910],thn='Hidden Valley Park lot, Klasen Road',brick='no',bcol='none',stars='2'),

N('painesville-depot-railroad-museum','Painesville depot (Railroad Museum)','Painesville','oh','rail','standing',41.73342,-81.24361,'exact','open','drive','','1892–1893',
'A Richardsonian Romanesque station by Shepley, Rutan and Coolidge for the Lake Shore and Michigan Southern, opened in February 1893. Draftees left from it in the First World War and it ran a servicemen\'s canteen in the Second. The last passenger train left in 1971. '
'A local railroad group saved it in 1997 and runs it as a museum. Lincoln came through an earlier depot here in February 1861, on his way to be sworn in.',
look='Low sandstone walls under a huge slate roof with one rounded end, beside the main line where freight trains still run. Inside are red oak, marble and hanging chandeliers. A caboose stands outside.',
accn='475 Railroad Street, kept by the Western Reserve Railroad Association. Open for its events and train days; check before you go.',hours='?',
links=[W('Painesville station'),HM(122808,'Lake Shore and Michigan Southern Station'),L('News-Herald history blog: 475 Railroad Street','https://wwwnews-heraldcom.blogspot.com/2015/06/step-back-in-time-this-weekend-at-475.html'),L('Farm and Dairy: the museum in 2026','https://www.farmanddairy.com/?p=925029')],
arch='Shepley, Rutan and Coolidge',archw='Wikipedia\'s article on the station names them.',brick='no',bcol='none',stars='3'),

N('casement-house-painesville','Casement House','Painesville','oh','mansion','standing',41.73633,-81.22747,'exact','view','drive','','1868–1870',
'Built by Charles Clement Jennings as a wedding present for his daughter Frances and General Jack Casement, who had the contract to lay 1,044 miles of the Union Pacific\'s track to Promontory, Utah. Frances Casement was first president of the Ohio Woman Suffrage Association. The family kept the house until 1953.',
look='A tall Italianate house among old trees. Its marker tells of black walnut woodwork, frescoed ceilings and an inventive ventilation system inside. Nearby is a block from the first railroad bridge over the river, set up in 1980.',
accn='436 Casement Avenue. A private company\'s offices: look from the road. It was a stop on a park district bus tour in 2015.',
links=[HM(134514,'Casement House'),L('News-Herald history blog: Casement House','https://wwwnews-heraldcom.blogspot.com/2015/10/casement-house-highlights-remarkable.html'),NR('75001454'),HM(300047,'This Stone')],
arch='Charles W. Heard',archw='The marker and the National Register record name him.',brick='?',stars='3'),

N('mathews-house-painesville','Mathews House','Painesville','oh','house','standing',41.71910,-81.25001,'site','view','walk','','1829',
'Jonathan Goldsmith, the master builder of early Painesville, put this one up in 1829 for Dr. John H. Mathews. Its doorway was singled out in a 1936 book on early Ohio houses, and a federal survey recorded the building in 1934. The house was moved here from North State Street to the college '
'campus, in 1949 by its marker and 1951 by another account.',
look='A front like a little Greek temple, sided in smooth boards, with Roman Doric pilasters and a carved frieze above. Look at the entry: Ionic columns, a three-part window over the door, square rosettes and carved swags.',
accn='West Washington Street, on the Lake Erie College campus, used by the college. Look from the sidewalk; interior not checked.',
links=[L('SAH Archipedia: Mathews House','https://sah-archipedia.org/node/79126'),HM(122807,'Mathews House'),NR('73001488')],
arch='Jonathan Goldsmith',archw='The marker, the National Register record and SAH Archipedia all name him.',
trig='yes',legow='SAH Archipedia: "carved triglyphs separated by plain metopes".',brick='?',stars='3'),

N('college-hall-lake-erie-college','College Hall, Lake Erie College','Painesville','oh','school','standing',41.71777,-81.25198,'exact','view','walk','','1857–1859',
'The first building of the Lake Erie Female Seminary, which opened here after the seminary at Willoughby burned in 1856. Accounts say it was finished in 1857; the National Register record says 1859.',
look='A long Italianate block with a wing behind, still the center of the campus. The lobby and back porch were restored around 2020 with money won in a public vote.',
accn='391 West Washington Street, a private college. Walk the campus paths and look; the building is a working office.',
links=[NR('73001486'),W('Lake Erie College'),L('News-Herald history blog: Lake Erie College','https://wwwnews-heraldcom.blogspot.com/2014/11/remarkable-lake-county-lake-erie.html'),L('Lake Erie College: College Hall renovations','https://www.lec.edu/lake-erie-college-dedicates-college-hall-renovations')],
arch='Charles W. Heard',archw='The National Register record names Charles Wallace Heard.',conf='mixed',brick='?',stars='2'),

N('riders-inn-painesville','Rider\'s Inn','Painesville','oh','tavern','standing',41.71319,-81.26019,'exact','open','drive','','1812 or 1818',
'A stagecoach stop on the trail from Buffalo to Chicago, kept by Joseph Rider and later said to have hidden people escaping slavery, and to have been a speakeasy. The inn has claimed 1812 as its start; a news report gives 1818. '
'The Register lists it as Lutz\'s Tavern and names Jonathan Goldsmith. It reopened in April 2026.',
look='An L-shaped inn close to the road, with trees behind it. It once had more rooms, and barns at the back.',
accn='792 Mentor Avenue. A private business: go in as a guest, and check its hours first.',hours='?',
links=[L('WOIO: Rider\'s Inn reopens','https://www.cleveland19.com/2026/04/22/historic-riders-inn-reopens-painesville/?outputType=amp'),NR('73001487')],
arch='Jonathan Goldsmith',archw='The National Register record for Lutz\'s Tavern names him.',conf='mixed',brick='?',stars='3'),

N('lake-county-poor-house-painesville','Lake County poor house (History Center)','Painesville Township','oh','inst','standing',41.71593,-81.22291,'exact','open','drive','','1876',
'The county kept a poor farm here from 1852, and this main building of 1876 housed its old, sick and penniless. Cells were built in the basement. A cottage hospital was added in 1897. The last nine residents moved out in 2004, and the county historical society has moved in.',
look='A big two-story, T-shaped building of about 30,000 square feet on a lawn, with sheds behind it and a copy of a log cabin of the 1800s. Museum rooms are inside.',
accn='415 Riverside Drive, the Lake County History Center. Walk round by yourself for free. It shuts in winter, so call first.',hours='Tue and Thu 10-4; closed in winter',
links=[L('Lake County History Center','https://www.lakehistorycenter.org/'),L('News-Herald history blog: the county poor house','https://wwwnews-heraldcom.blogspot.com/2011/09/then-and-now-story-of-county-poor-house.html')],
arch='Benjamin F. Morse',builder='Arthur McAllister',archw='The county historical society names Morse as designer and Col. Arthur McAllister of Cleveland as builder; the News-Herald history blog says both were hired to build it.',brick='?',stars='3'),

N('mooreland-mansion-kirtland','Mooreland Mansion and gardens','Kirtland','oh','mansion','standing',41.63936,-81.35726,'exact','public','walk','','1898–1906',
'The country house of Edward W. Moore, who made his money in electric interurban railways and once had more than 1,000 acres here. Arthur N. Oviatt drew the first house and J. Milton Dyer enlarged it in 1906 to 42 rooms. In 1988 the college that owns it '
'had to choose between repair and the wrecking ball, and local people offered to raise money for repair.',
look='A big neoclassical house above a rose garden of 1900 and a green garden of 1930 whose buried stone wall has been dug out again.',
accn='7800 Clocktower Drive, on the Lakeland Community College campus. The college says visitors are always welcome in the gardens. The house opens for events.',
links=[L('Lakeland Community College: history of Mooreland','https://www.lakelandcc.edu/web/about/history-mooreland'),L('Lakeland Community College: Mooreland gardens','https://www.lakelandcc.edu/web/about/mooreland-mansion-departments/mooreland-gardens'),NR('88000209')],
arch='Arthur N. Oviatt; J. Milton Dyer',archw='The college\'s history of the house names both.',brick='?',
th=[41.63919,-81.35757],thn='College lot P15 beside the mansion',stars='2'),

N('wildwood-estate-mentor','Wildwood','Mentor','oh','mansion','standing',41.66129,-81.32530,'exact','public','walk','','1908',
'A 25-room English Tudor summer house finished in 1908 for the Cleveland industrialist John G. Oliver, by Abram Garfield, a son of the president. The city bought it from Oliver\'s granddaughters in 1980 for $300,000.',
look='A long house at the end of a wooded drive, with eight fireplaces and a ballroom on the third floor. In the woods behind is a small brick playhouse, built for the Oliver girls with running water and a working stove.',
accn='7645 Little Mountain Road, a city cultural center in 34 acres of public trails. The house opens for classes and events, and for tours by request.',
links=[L('City of Mentor: history of Wildwood','https://cityofmentor.com/wp-content/uploads/History-of-Wildwood.pdf'),L('City of Mentor: Wildwood Cultural Center','https://cityofmentor.com/departments/parks-recreation/facilities/wildwood-cultural-center/')],
arch='Abram Garfield',archw='The City of Mentor\'s history names him.',
th=[41.66013,-81.32601],thn='Wildwood lot, City of Mentor',brick='?',stars='3'),

N('old-stone-school-concord','Old Stone School','Concord Township','oh','school','standing',41.67631,-81.22486,'exact','open','drive','','1840',
'A stone schoolhouse of 1840, kept as a small free museum. A path from its lot leads to Chair Factory Falls, where a water-powered shop turned out bedsteads, chairs and hay forks until it burned in 1893.',
look='A small stone building at the roadside. Inside are pieces of the old Girdled Road, farm tools and papers on the Underground Railroad. The falls are a separate walk of about a third of a mile, steep at the end.',
accn='7125 Ravenna Road, with a trail lot beside it. Free, on listed open days only; the outside can be seen any day.',hours='On listed open days only (Sept 18, 2026 was one, 1-3:30)',
links=[L('Ohio History Connection: Old Stone School','https://www.ohiohistory.org/?p=34488'),L('Lake Metroparks: Chair Factory Falls','https://www.lakemetroparks.com/?p=1525')],
th=[41.67609,-81.22465],thn='Trail lot beside the Old Stone School',brick='no',bcol='none',stars='2'),

N('madison-seminary-madison','Madison Seminary','Madison','oh','school','standing',41.79053,-81.04562,'exact','open','drive','','1859 and 1891',
'It began in 1847 as a school in a small frame building, and a brick one had joined it by 1859. In 1891 the Woman\'s Relief Corps made it a home for Civil War nurses and soldiers\' '
'families, and added a wing called Ohio Cottage. After 1962 it held women prisoners, then patients, then township offices. A 1993 advertisement offered it cheap, warning that it might be haunted.',
look='A big, rambling red brick building set back behind trees, with sharp gables. The words Ohio Cottage are cut in the arch over one door.',
accn='6769 Middle Ridge Road. Privately owned. It takes visitors on booked tours and overnight ghost hunts only; otherwise look from the road.',hours='?',
links=[W('Madison Seminary'),L('Lake County GenWeb: Madison Seminary and Ohio Cottage','https://www.usgenwebsites.org/OHLake/institutions/cotbarhx.html'),L('Haunted US: Madison Seminary','https://hauntedus.com/?p=1644'),NR('79001871')],
conf='mixed',brick='yes',bcol='red',stars='3'),

N('south-leroy-meetinghouse','South Leroy Meetinghouse','Leroy Township','oh','worship','standing',41.66401,-81.14663,'exact','view','drive','','1822–1832',
'Henry Brakeman, his sons and neighbors raised this frame in 1822 from trees cut within a quarter mile, and spent ten years on the inside. Other accounts give 1832 for the building. The fire department condemned it in 1972, and volunteers brought it back.',
look='A plain Greek Revival building at a crossroads. Inside are wide plank floors, horsehair plaster and the first pews and pulpit, brought back during the repairs.',
accn='State Route 86 at Brakeman Road. Owned by Leroy Township and kept by the LeRoy Heritage Association, which holds open houses. No set hours were found.',
links=[L('LeRoy Heritage Association: Save the Meetinghouse','https://www.gofundme.com/SaveMeetingHouse'),L('News-Herald: the meetinghouse','https://www.pressreader.com/usa/the-news-herald-willoughby-oh/20200628/281483573652480'),NR('79001873')],
builder='Henry Brakeman',archw='The LeRoy Heritage Association and the News-Herald name him.',conf='mixed',brick='no',bcol='none',stars='2'),

N('girl-in-blue-grave-willoughby','The Girl in Blue','Willoughby','oh','burial','standing',41.63918,-81.41107,'area','public','walk','cemeteries','1933',
'On Christmas Eve 1933 a young woman dressed all in blue was struck by a train in Willoughby. Nobody knew her, and the town buried her. Sixty years later, the ticket in her purse led searchers to a name: Josephine Klimczak, of Pennsylvania. The official record still calls her '
'the Girl in Blue.',
look='A plain stone that ends "Unknown but not forgotten", with a footstone of 2002 giving her name. People leave coins and flowers. From the main gate bear slightly left to the third tree on the left; her stone is about 30 paces behind the one marked Myers.',
accn='Willoughby Village Cemetery, Sharpe Road. Open dawn until half an hour after dusk.',
links=[L('Atlas Obscura: The Girl in Blue','https://atlasobscura.com/places/the-girl-in-blue-willoughby-ohio')],brick='no',bcol='none',stars='2'),

N('mentor-village-hall','Mentor Village Hall','Mentor','oh','gov','standing',41.66672,-81.34074,'exact','view','drive','','1888',
'Built for $5,000 and dedicated on December 28, 1888, with a stage and meeting hall upstairs, and at one time or another the post office, the library and a basement jail. The city moved out in 1976. After years of failed plans it was restored as offices in 2017, and white paint was stripped to bring back the red brick.',
look='Two mismatched towers either side of a steep gable. Look above the big upper window: the arch is filled with rows of half-round and diamond-shaped bricks.',
accn='8383 Mentor Avenue, at Center Street. Private offices: look from the sidewalk.',
links=[NR('14000591'),L('News-Herald: Village Hall restored','https://www.pressreader.com/usa/the-news-herald-willoughby-oh/20170322/281535110812412')],
builder='Eugene Case; Stephen Hart',archw='The National Register form names both as the local builders, Hart for the brickwork.',brick='yes',bcol='red',stars='3'),

N('rabbit-run-theater-madison','Rabbit Run Theater','Madison Township','oh','barn','standing',41.81877,-81.08778,'exact','open','drive','','older horse barn, date not found',
'The Klump family\'s old horse barn, turned into a summer theater in 1946. Jessica Tandy, Jim Backus and Dustin Hoffman played here. It went dark in 1967 and reopened in 1979. Its marker calls it one of the few converted barn theaters still going.',
look='A barn with additions, down a drive among trees. The age of the barn itself was not found.',
accn='5648 Chapel Road. Go in with a ticket for a show; otherwise look from the drive.',hours='?',
links=[HM(122812,'Rabbit Run Theater')],brick='?',stars='2'),

N('willoughby-coal-building','Willoughby Coal building','Willoughby','oh','shop','standing',41.64466,-81.40739,'site','view','drive','','1888',
'A three-story trackside building of 1888, said to have been a depot and then a cheese factory before it sold coal and garden supplies. An owner fell to his death here in 1947, and it has been on ghost tours ever since.',
look='An old shop building in a yard beside the railroad, behind a bar at the same address. The 1888 date is from a sale listing, which calls it brick.',
accn='3872 Erie Street, just north of the tracks. Private business, up for sale in 2025: see it in shop hours or on the Willoughby Ghost Walk.',
links=[L('Sale listing: 3872 Erie Street','https://loopnet.ca/Listing/3872-Erie-St-Willoughby-OH/34125650'),L('Cleveland Magazine: Fear Sighted','https://clevelandmagazine.com/articles/fear-sighted/'),L('Haunts podcast: Willoughby Coal','https://haunts.podbean.com/e/the-willoughby-coal-and-garden-center')],
brick='?',stars='2'),

N('painesville-railroad-viaduct','Grand River railroad viaduct','Painesville','oh','rail','standing',41.73815,-81.23031,'exact','view','drive','','1908',
'A concrete arch of 1908 that carries the main line about 100 feet over the Grand River. It was built for the Lake Shore and Michigan Southern to replace a stone bridge of four arches. About 50 trains a day cross it.',
look='A tall concrete arch across a wooded gorge, on a curve, with a highway bridge on either side.',
accn='CSX property with busy tracks: never go up on it. Look from the river or from the roads on either side.',
links=[W('CSX Bridge (Painesville, Ohio)'),L('Bridges of Metropolitan Cleveland','https://pressbooks.ulib.csuohio.edu/bridges-of-metropolitan-cleveland/?p=80'),L('Structurae: CSX Grand River Bridge','https://structurae.net/en/structures/csx-grand-river-bridge')],
brick='no',bcol='none',stars='2'),

N('mentor-avenue-historic-district-painesville','Mentor Avenue, Painesville','Painesville','oh','town','standing',41.72250,-81.24830,'area','public','walk','','c.1820–1900s',
'A row of 54 old buildings along the stage road out of Painesville, at least two of them by Jonathan Goldsmith. Eber D. Howe, who founded the Painesville Telegraph and hid people escaping slavery, had the house at 215, built in 1822. '
'Charles Heard, Goldsmith\'s son-in-law, built the Sessions House at 157 in the 1870s.',
look='Walk from the old courthouse toward the college: the Denton-Powers House of about 1820, the First Congregational Church of about 1862, the stick-style Smead House at 187, and the Italianate house of Thomas W. Harvey, who wrote the grammar book.',
accn='A public street. The houses are private: look from the sidewalk.',
links=[HM(122799,'Mentor Avenue Historic District'),NR('78002093'),HM(202364,'First Congregational Church'),HM(122797,'Thomas W. Harvey')],
brick='?',stars='2'),

# four places from the leads of batch court_oh2, elsewhere in Ohio
N('sandusky-county-jail-dungeon-fremont','Sandusky County Jail and dungeon','Fremont','oh','jail','standing',41.34708,-83.11827,'exact','open','drive','','1890–1892',
'Former president Rutherford B. Hayes, who lived in Fremont and pushed for better prisons, spoke when the cornerstone was laid on November 6, 1890. The new jail had single cells and kept old hands apart from first offenders. Beneath the courthouse next door is what it replaced: a dungeon of the early 1840s.',
look='A three-story sandstone house and jail in one, with a slate roof. Tours take in the jail, the dungeon and the gallows used for the county\'s last hanging.',
accn='622 Croghan Street. County offices now. Tours are run by the visitors bureau and must be booked; walk-ins are not taken.',hours='Booked tours on set dates only (5:30 pm; flashlight tour 6:30 pm)',
links=[L('Sandusky County: Historic Jail and Dungeon','https://www.sanduskycounty.org/jail'),W("Sandusky County Jail and Sheriff's House"),NR('97000198')],
arch='J. C. Johnson',archw='The National Register record names him, as John Carlton Johnson of Fremont.',brick='no',bcol='none',stars='3'),

N('old-wayne-county-jail-wooster','Old Wayne County Jail (Olde Jaol)','Wooster','oh','jail','standing',40.79949,-81.94167,'exact','open','drive','','1865',
'The county jail from 1865 to 1977. John Callahan was hanged here in 1879, the only public hanging in the county. It was meant to be pulled down, was saved, and has been a restaurant since the 1980s.',
look='An Italianate brick jail with iron bars round the patio and bare brick walls inside the steakhouse and tavern.',
accn='215 North Walnut Street. A private restaurant: go in as a customer. Its hours were not confirmed with the owner.',hours='?',
links=[L('Clio: Old Wayne County Jail','https://theclio.com/entry/62606'),L('The Takeout: the Olde Jaol','https://www.thetakeout.com/1671524/ohio-jail-old-jaol-steakhouse-tavern/?zsource=yahoo'),NR('82003665')],
brick='?',stars='2'),

N('belmont-county-sheriffs-residence-st-clairsville','Belmont County Sheriff\'s Residence and Jail','St. Clairsville','oh','jail','standing',40.08092,-80.90065,'site','open','drive','','1888–1890',
'Ohio law made the sheriff live at his jail, and nine decades of sheriffs\' families did so here, from 1890 to 1976. The wives cooked for the prisoners. Joseph W. Yost designed it to go with his courthouse next door, but gave the house brick so that it would fit the street.',
look='A dark red brick house with stone arches, joined to a three-story stone jail with barred windows. The house is a county museum of eight rooms. The jail behind has not been restored.',
accn='Beside the courthouse on West Main Street. Run as the Belmont County Heritage Museum, open from April and shut in winter.',hours='?',
links=[L('Belmont County Heritage Museum: history of the residence and jail','https://www.belmontcountyheritagemuseum.org/post/prison-to-preservation-the-history-of-the-belmont-county-sheriff-s-residence-and-jail'),L('SAH Archipedia: Belmont County Courthouse, jail and residence','https://sah-archipedia.org/node/79159'),L('Courthouses.co: Belmont County','https://courthouses.co/us-states/o-u/ohio/belmont-county/')],
arch='Joseph W. Yost',archw='The museum\'s history and SAH Archipedia name him.',brick='yes',bcol='red',stars='3'),

N('old-david-anderson-high-school-lisbon','Old David Anderson High School','Lisbon','oh','school','standing',40.77193,-80.77187,'exact','view','drive','','1915–1916',
'Lisbon\'s high school from 1916 to 1993, and since then the county juvenile court, named for Charles A. Pike.',
look='A three-story block of buff brick and concrete, facing north across the main street, with an addition of 1938.',
accn='260 West Lincoln Way. A working court: look from the sidewalk.',
links=[L('Courthouses.co: Columbiana County','https://courthouses.co/?p=11099')],
arch='Frank L. Packard',builder='Cullen & Vaughn',archw='Courthouses.co names Packard as architect and Cullen and Vaughn of Hamilton as contractor; it also credits Charles F. Owsley of Youngstown, without saying which part was his.',
brick='no',bcol='buff',stars='2'),
]

PIN_NOTES={
'kirtland-temple-kirtland':'On the long roof of the temple, seen clearly on the satellite picture.',
'newel-k-whitney-store-historic-kirtland':'On the store at the crossing of the lanes, the building the open map names.',
'lawnfield-garfield-home-mentor':'On the red roof of the main house. The windmill and gasholder are behind it to the north.',
'halle-estate-ruins-penitentiary-glen':'A point near an old curved drive that shows on the laser survey in woods west of the Nature Center, on level ground above the gorge. The walls themselves could not be picked out, so take the park\'s guide.',
'indian-point-totem-stone-leroy':'The marker point for the Stevens stone, in woods on the ridge. The rock does not show from above; the two earthen walls to the east show clearly on the laser survey.',
'pleasant-valley-road-bridge-willoughby-hills':'On the middle of the bridge.',
'coulby-mansion-wickliffe':'On the roof of the mansion at the top of the park.',
'chapin-forest-temple-quarry-kirtland':'On Quarry Pond as the open map has it, under trees beside the lot. The cut ledges do not show from above.',
'old-iron-bridge-hidden-valley-madison':'On the west bank, where the laser survey shows the old road ending in a cut-off at the river, with its other half facing it across the water. The government map of 1960 draws the bridge here.',
'painesville-depot-railroad-museum':'On the depot roof beside the tracks.',
'casement-house-painesville':'On the roof of the house at the end of its drive.',
'mathews-house-painesville':'On a building outline under trees beside the marker\'s place; the roof can hardly be seen from above.',
'college-hall-lake-erie-college':'On the long roof of the hall.',
'riders-inn-painesville':'On the L-shaped building north of Mentor Avenue at its address.',
'lake-county-poor-house-painesville':'On the main building.',
'mooreland-mansion-kirtland':'On the roof of the mansion at the edge of the campus.',
'wildwood-estate-mentor':'On the roof of the house among trees.',
'old-stone-school-concord':'On the small building beside the trail lot.',
'madison-seminary-madison':'On the gabled roofs of the old building.',
'south-leroy-meetinghouse':'On the building at the southwest corner of the crossroads.',
'girl-in-blue-grave-willoughby':'The point a guide gives inside the cemetery; one stone cannot be told from another from above. Use the directions.',
'mentor-village-hall':'On the hall, west of the corner of Mentor Avenue and Center Street.',
'rabbit-run-theater-madison':'On the group of barn roofs at the marker\'s address.',
'willoughby-coal-building':'On the dark roof behind the bar at the address. Which of the buildings in the yard is the old one could not be told for certain from above.',
'painesville-railroad-viaduct':'On the tracks at the middle of the river.',
'mentor-avenue-historic-district-painesville':'A point near the middle of the old row, at the marker for the Harvey house.',
'sandusky-county-jail-dungeon-fremont':'On the jail, just west of the courthouse with the green roof.',
'old-wayne-county-jail-wooster':'On the L-shaped building at the corner of Walnut and North streets.',
'belmont-county-sheriffs-residence-st-clairsville':'On a building outline just east of the courthouse. Cloud covers this corner on the satellite picture, so it was not seen.',
'old-david-anderson-high-school-lisbon':'On the T-shaped block south of West Lincoln Way at its address; the picture there is hazy.',
}
