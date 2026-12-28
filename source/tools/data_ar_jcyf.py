#!/usr/bin/env python3
# Faulkner County, Arkansas (Conway, Guy, Twin Groves, Damascus, Wooster, Hamlet, Barney), batch ar_jcyf, December 28, 2026.
# Sources: National Register records and forms from the Park Service, the Encyclopedia of Arkansas, the Faulkner County Historical
# Society, the City of Conway's and a church's own pages, Wikipedia. Positions from the state survey's map layer, looked at on
# Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def WP(p,t): return L('Wikipedia: '+t,'https://en.wikipedia.org/wiki/'+p)
SILAS=L('Silas Owens, Sr. (Encyclopedia of Arkansas)','https://encyclopediaofarkansas.net/entries/silas-owens-sr-14201/')
PRIV='Private property: look from the road and do not walk onto the grounds. '

BATCH={'key':'ar_jcyf','label':'Arkansas: Faulkner County','added':'2026-12-28 13:36'}

PLACES=[
N('springfield-des-arc-bridge-conway-ar','Springfield–Des Arc Bridge','Conway','ar','bridge','standing',35.14161,-92.45369,'exact','public','walk','','1871–1874, moved 2016–2017',
'An iron bowstring bridge that is called the oldest bridge in Arkansas. Conway County ordered it in 1871 from the King Bridge Company of Cleveland, and it was '
'shipped in 1872. Politics held it up: the legislature moved the county seat and cut Faulkner County out of Conway County, and the two counties went to court over '
'who should pay. It went up over North Cadron Creek in 1874, on the road from Springfield to Des Arc, where a ferry had been charging five cents a walker. A '
'concrete bridge replaced it in 1991. In 2016 and 2017 the county, the city and the historical society took it apart and rebuilt it over a cove of Beaverfork Lake.',
look='Two long arches made of iron pipe-like sections, with the deck hung under them. The main span is 146 feet and the arches rise about 15 feet. Stones from the old '
'abutments were built into the new ones.',
hook='Walk across a bridge ordered in 1871.',
accn='In Beaverfork Lake Park on the north side of town, a city park according to the City of Conway’s page. The bridge is open to people on foot.',
th=[35.14057,-92.45424],thn='Parking lot on Kinley Drive, in the park',
links=[REC('88000660'),L('Springfield–Des Arc Bridge (Encyclopedia of Arkansas)','https://encyclopediaofarkansas.net/entries/Springfield-Des-Arc-Bridge-12262'),
L('City of Conway: Beaverfork Lake Park','https://conwayarkansas.gov/?p=10209'),L('Faulkner County Historical Society','https://www.faulknerhistory.org/2018/08/springfield-des-arc-bridge-stands-again/')],
brick='no',builder='King Bridge Company',archw='The Encyclopedia of Arkansas and the National Register record name the King Bridge Company',stars='4'),

N('church-of-christ-guy-ar','Church of Christ, Guy','Guy','ar','worship','standing',35.32578,-92.33546,'exact','view','drive','','1936–1937',
'Guy’s finest stone church, built over about a year by Silas Owens, Sr., a Black stonemason from the county whose way of laying stone you learn to spot quickly: thin '
'sandstone slabs set in a herringbone pattern, with cream brick around the openings.',
look='A cross-shaped, one-story church. Cream brick steps three in and three out around the arched porch entrance, under a sign that reads "Church of Christ" and a round '
'window with a white cross.',
hook='A country church laid in herringbone stone.',
accn=PRIV+'At the corner of Highway 310 and Highway 25 in Guy.',
links=[REC('05000040'),WP('Church_of_Christ_%28Guy%2C_Arkansas%29','Church of Christ (Guy)'),SILAS],
brick='no',bcol='buff',builder='Silas Owens Sr.',archw='The National Register form names Silas Owens as builder',stone='Church of Christ',stonew='The National Register form describes a sign engraved with these words over the entrance',stars='3'),

N('solomon-grove-smith-hughes-building-twin-groves-ar','Solomon Grove Smith-Hughes Building','Twin Groves','ar','school','standing',35.32085,-92.43409,'exact','view','drive','','1938–1939',
'What is left of the school at Solomon Grove, a Black farming community that is now part of Twin Groves. After the old schoolhouse burned in the early 1930s, two New '
'Deal programs helped the community build a main school and a "shop" in 1938 and 1939, where farming and bricklaying were taught. The main building burned in the 1960s. '
'The stone shop is this one.',
look='A two-room building of rough sandstone from a nearby quarry, laid in the herringbone pattern of the local mason Silas Owens, Sr. The roof is hipped with little gables, and a stuccoed chimney rises on one side. A photograph of 2015 shows a glass entrance added.',
hook='The trade shop outlived the school.',
accn=PRIV+'Off Solomon Grove Road.',
links=[REC('94001461'),SILAS],
brick='no',builder='Silas Owens Sr.',archw='The National Register form names Silas Owens as builder',stars='2'),

N('lee-service-station-damascus-ar','Lee Service Station','Damascus','ar','shop','standing',35.36558,-92.41082,'exact','view','drive','','c. 1940',
'A filling station dressed in stone and cream brick by Silas Owens, Sr., about 1940, for Clayton and Exie Lee. It has since been a restaurant and a flea market, and the '
'National Register form found it empty. A photograph of 2015 shows a veterinary service in it.',
look='Cream brick at the corners and around the door and the big front window, herringbone stonework between, and a round filled-in window in the gable ringed by a '
'starburst of brick, where a sign once hung.',
hook='A gas station with a starburst in the gable.',
accn=PRIV+'At 28 South Broadway in Damascus.',
links=[REC('05000044'),SILAS],
brick='no',bcol='buff',builder='Silas Owens Sr.',archw='The National Register form names Silas Owens',stars='3'),

N('charlie-hall-house-twin-groves-ar','Charlie Hall House','Twin Groves','ar','house','standing',35.33975,-92.39937,'exact','view','drive','','c. 1938',
'The first of Silas Owens’s stone houses in Faulkner County. A rockmason from Harrison began it and fell ill in the middle of the job; Owens, who was working on the '
'Hall farm at the time, took over and finished it, and went on to cover houses all over the county. The old highway ran past the door until U.S. 65 was moved in the 1990s.',
look='Several steep gables, an arched porch at one corner, and a round vent in the porch gable with a sunburst of brick around it.',
hook='Where the county’s best-known mason got his start.',
accn=PRIV+'At 221 Old U.S. Highway 65.',
links=[REC('05000492'),SILAS,WP('Charlie_Hall_House','Charlie Hall House')],
brick='no',bcol='buff',builder='Silas Owens Sr.',archw='The National Register form says Owens took the house over from a Harrison rockmason',stars='3'),

N('crownover-brown-house-damascus-ar','Earl and Oza Crownover-Brown House','Damascus','ar','house','standing',35.35688,-92.41348,'exact','view','drive','','1943',
'A schoolman’s house in the English Revival style, covered in stone by Silas Owens, Sr. Earl Brown did not want to go into debt, so it was built in stages.',
look='Several gables, a big outside chimney with rounded shoulders and clay chimney pots, an arched front door and a starburst of cream brick in the entry gable.',
hook='A stone cottage built a piece at a time, without borrowing.',
accn=PRIV+'At 133 South Broadway in Damascus.',
links=[REC('06000088'),SILAS],
brick='no',bcol='buff',builder='Silas Owens Sr.',archw='The National Register form names Silas Owens',stars='2'),

N('ealy-house-twin-groves-ar','Richard and Mettie Ealy House','Twin Groves','ar','house','standing',35.31055,-92.45063,'exact','view','drive','','1942',
'The Ealys lost their wooden house to fire and built this one in 1942 with their kinsman Silas Owens, Sr. The National Register form calls it the best example of his '
'work around Twin Groves.',
look='Two arches opening into a porch at one corner of the front, cream brick stepped three in and three out around every opening, and stone laid in herringbone.',
hook='Built after a fire, with family help.',
accn=PRIV+'At 280 Solomon Grove Road.',
links=[REC('05001069'),SILAS],
brick='no',bcol='buff',builder='Silas Owens Sr.',archw='The National Register form names Silas Owens',stars='2'),

N('guy-high-school-gymnasium-guy-ar','Guy High School Gymnasium','Guy','ar','school','standing',35.32330,-92.32356,'exact','view','drive','','1938',
'A gymnasium of cut stone that the Works Progress Administration put up for a small rural school district in 1938.',
look='One long story of cut stone under a gable roof, with a porch at each front corner held up by two stone columns, and tall windows in pairs.',
hook='A stone gym from the Depression.',
accn='On the grounds of the Guy-Perkins schools: look from the road and do not go onto the campus while school is in session.',
links=[REC('92001196')],
brick='no',stars='2'),

N('guy-home-economics-building-guy-ar','Guy Home Economics Building','Guy','ar','school','standing',35.32382,-92.32306,'exact','view','drive','','1936',
'Built in 1936 with local labor and Works Progress Administration money so the girls of the Guy school could be taught cooking and housekeeping. The school district '
'was still using it when it was listed.',
look='A small cut-stone cottage with an outside stone chimney, brackets in the gables, and a porch on two stone columns that curve into an arch.',
hook='A school cottage of cut stone.',
accn='On the grounds of the Guy-Perkins schools: look from the road and do not go onto the campus while school is in session.',
links=[REC('92001197')],
brick='no',stars='2'),

N('liberty-school-cafeteria-hamlet-ar','Liberty School Cafeteria','Hamlet','ar','school','standing',35.08156,-92.30600,'exact','view','drive','','c. 1935',
'A small wooden lunchroom the Works Progress Administration built about 1935 for the Liberty school, which had opened in 1928 and struggled through the Depression. It is '
'what is listed of that school. It was in use as a flea market when the form was written.',
look='A one-story frame building with beveled siding, exposed rafter ends, nine-over-nine windows and a little bracketed hood over the door.',
hook='The school’s lunchroom is what stayed.',
accn=PRIV+'On Highway 36 at Hamlet.',
links=[REC('92001195')],
brick='no',stars='1'),

N('patton-house-wooster-ar','Patton House','Wooster','ar','house','standing',35.20106,-92.45275,'exact','view','drive','','1918',
'The finest Craftsman house in the small town of Wooster, built in 1918 and long a gathering place while the family’s children were growing up.',
look='A broad front gable over a deep porch held on six shaped concrete-block columns, with five knee braces under the eaves and three small windows in the gable.',
hook='Porch columns cast from concrete block.',
accn=PRIV+'On the south side of Highway 25.',
links=[REC('93001026'),WP('Patton_House_%28Wooster%2C_Arkansas%29','Patton House')],
brick='some',bcol='red',builder='Jim Ball',archw='The National Register form names Jim Ball as architect or builder',stars='2'),

N('blessing-farmstead-barney-ar','Blessing Farmstead','Barney','ar','farm','standing',35.25207,-92.24111,'site','view','drive','','c. 1872',
'A log dogtrot of the 1870s: two rooms under one roof with an open passage between them. The first room was built of logs when the Blessings moved to Barney in 1872, '
'and a frame room was added later. The National Register form of 1990 calls it the only house of its kind left around Barney, and what remains of a once thriving community. '
'It was empty then, but in good condition.',
look='A long porch on eight plain posts under a metal roof, and a chimney at each end stacked from stone with clay and no mortar.',
hook='A log dogtrot with chimneys laid without mortar.',
accn=PRIV+'Just east of Highway 107 by the East Fork of Cadron Creek. Whether the house can be seen from the road was not checked.',
links=[REC('90001369')],
brick='no',builder='Andrew Jackson Blessing',archw='The National Register record names Andrew Jackson Blessing',stars='2'),

N('first-united-methodist-church-conway-ar','First United Methodist Church, Conway','Conway','ar','worship','standing',35.09205,-92.44564,'exact','open','walk','','1913–1915',
'A big domed church by George W. Kramer of New York, who was nationally known for churches. He drew on the buildings of imperial Rome, and the National Register form '
'calls it the finest building of its style in Conway.',
look='A pale brick church under a red dome, with a pediment on six columns across the front.',
hook='A red dome over a Roman front.',
accn='At Prince and Clifton streets. The congregation holds Sunday services in the sanctuary.',
hours='Sunday services in the sanctuary at 8:30 and 11 a.m. (church website)',
links=[REC('92001623'),L('Conway First United Methodist Church: history','https://conwayfumc.org/?p=5453'),WP('First_United_Methodist_Church_(Conway,_Arkansas)','First United Methodist Church')],
brick='no',bcol='buff',arch='George W. Kramer',archw='The National Register form and record name George W. Kramer',stars='3'),

N('galloway-hall-hendrix-college-conway-ar','Galloway Hall, Hendrix College','Conway','ar','school','standing',35.10175,-92.44133,'exact','view','walk','','c. 1913',
'The oldest dormitory at Hendrix College, built about 1913 for women students and named for Bishop Charles Betts Galloway. The architect was Charles L. Thompson of '
'Little Rock, who designed buildings all over Arkansas.',
look='Three stories of dark red brick trimmed with limestone in the Tudor manner: a steep tile roof with small dormers, and end pavilions with stepped gables.',
hook='A Tudor dormitory by Arkansas’s busiest architect.',
accn='On the Hendrix campus, a private college. See it from the walks, and do not try the doors.',
links=[REC('82000953'),WP('Galloway_Hall','Galloway Hall')],
brick='yes',bcol='red',arch='Charles L. Thompson',archw='The National Register form and Wikipedia name Charles L. Thompson',stars='3'),

N('martin-hall-hendrix-college-conway-ar','Martin Hall, Hendrix College','Conway','ar','school','standing',35.09943,-92.44129,'exact','view','walk','','1918',
'A men’s dormitory of 1918 by the Little Rock firm of Thompson and Harding. The college closed it in 2021 for renovation.',
look='Three stories of dark red brick with two wings stepping forward, stone arches round the ground-floor openings, and a carved stone panel over the middle '
'that gives the name and the year.',
hook='Its name and year are carved over the middle.',
accn='On the Hendrix campus, a private college. See it from the walks, and do not try the doors.',
links=[REC('82000815'),WP('Martin_Hall_%28Hendrix_College%29','Martin Hall')],
brick='yes',bcol='red',arch='Thompson & Harding',archw='The National Register form names Thompson and Harding',stone='Martin Hall, 1918',stonew='The National Register form quotes the words on the stone panel',stars='2'),

N('administration-building-uca-conway-ar','Old Main (Administration Building), University of Central Arkansas','Conway','ar','school','standing',35.07930,-92.45731,'exact','view','walk','','1919, auditorium 1937',
'The first great building of the state teachers’ college. John Parks Almand designed it, and George W. Donaghey, the former governor who had just seen the state capitol '
'built, was its builder. The library was in the basement until 1930, and the Ida Waldran Auditorium was added behind in 1937.',
look='Red brick in the Classical Revival style, facing the entry court called Alumni Circle.',
hook='A former governor built the college’s first hall.',
accn='On the university campus. See it from outside; offices inside keep their own hours.',
links=[REC('10001153')],
brick='yes',bcol='red',arch='John Parks Almand',builder='George W. Donaghey',archw='The National Register form names Almand as architect and Donaghey as builder',stars='2'),

N('farmers-state-bank-conway-ar','Farmers State Bank building','Conway','ar','bank','standing',35.09162,-92.44156,'exact','view','walk','','c. 1918',
'A downtown bank by Thompson and Harding, the most formal and imposing of the firm’s small banks in the view of the National Register form.',
look='Four giant half-round columns across a stone front, a bracketed hood over the middle door, and tan brick down the sides.',
hook='Four columns at the corner by the tracks.',
accn='At 1001 Front Street, downtown. Look from the sidewalk.',
links=[REC('82000812'),WP('Farmers_State_Bank_%28Conway%2C_Arkansas%29','Farmers State Bank')],
brick='no',bcol='buff',arch='Thompson & Harding',archw='The National Register form and Wikipedia name Thompson and Harding',stone='FARMERS STATE BANK',stonew='Read in a photograph of the front on Wikimedia Commons (Cid.williams, 2014)',stars='2'),

N('frauenthal-house-conway-ar','Frauenthal House','Conway','ar','mansion','standing',35.08707,-92.45778,'exact','view','walk','','1913',
'A 22-room house that Charles L. Thompson designed in 1913 for Jo and Ida Frauenthal, of a family that had kept store in Conway since the town was new.',
look='Dark brown brick under a red tile roof with open rafter ends, a porch on four columns with a full gable above, and a rubble stone wall with stone gate piers around the big lot.',
hook='A tile-roofed brick house behind a fieldstone wall.',
accn=PRIV+'At 631 Western Avenue, at the end of Louisiana Street. Wikipedia says it is used by the Conway Regional Health Foundation.',
links=[REC('82000814'),WP('Frauenthal_House_%28Conway%2C_Arkansas%29','Frauenthal House')],
brick='no',bcol='dark',arch='Charles L. Thompson',archw='The National Register form and Wikipedia name Charles L. Thompson',stars='2'),

N('harton-house-conway-ar','Harton House','Conway','ar','house','standing',35.08779,-92.44906,'exact','view','walk','','1890',
'Built in 1890 for the merchant D. O. Harton and designed by his wife. Florrie Harton was twenty-three and had never seen a house plan; the builder, George Rice, worked '
'from her drawings.',
look='A tall wooden house with many gables filled with shingles and panels, a porch wrapping two sides, three-part arched windows and lacy woodwork.',
hook='Drawn by a young woman who had never seen a house plan.',
accn=PRIV+'At 1821 Robinson Avenue.',
links=[REC('79000438'),WP('Harton_House','Harton House')],
brick='some',bcol='red',arch='Florrie Harton',builder='George Rice',archw='The National Register form says Florrie Harton designed it and George Rice built it',stars='3'),

]

PIN_NOTES={
'springfield-des-arc-bridge-conway-ar':'The bridge as it shows over the cove in Beaverfork Lake Park on Esri’s satellite picture of November 2023; the state survey still carries the old site.',
'church-of-christ-guy-ar':'The church roof at the state survey’s position, seen on Esri’s satellite picture of November 2025.',
'solomon-grove-smith-hughes-building-twin-groves-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'lee-service-station-damascus-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'charlie-hall-house-twin-groves-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'crownover-brown-house-damascus-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'ealy-house-twin-groves-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'guy-high-school-gymnasium-guy-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'guy-home-economics-building-guy-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'liberty-school-cafeteria-hamlet-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'patton-house-wooster-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'blessing-farmstead-barney-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'first-united-methodist-church-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'galloway-hall-hendrix-college-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'martin-hall-hendrix-college-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'administration-building-uca-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'farmers-state-bank-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'frauenthal-house-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
'harton-house-conway-ar':'The state survey’s position for the listing, with the building seen there on Esri’s satellite picture of 2025 or 2023.',
}
