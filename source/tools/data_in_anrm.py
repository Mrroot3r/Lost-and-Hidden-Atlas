# December 29, 2026: Martin County and Scott County, Indiana. Found from the Indiana county survey (IHSSI, the state's map
# layer and each site's report page; Martin compiled 2011, Scott 2002) and the National Register nominations for the Shoals
# Historic District, the Scott County Home, the Scottsburg Depot and the Scottsburg Courthouse Square. Standing checked on
# the newest dated aerials and the state's leaf-off imagery. Interiors not visited.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'in_anrm','label':'Indiana: Martin and Scott counties','added':'2026-12-29 21:57'}

def S(n): return L('Indiana county survey, site %s'%n,'https://shaard.dnr.in.gov/printcountysurvey?snum=%s'%n)
SH=L('National Register nomination: Shoals Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/16000906')
SQ=L('National Register nomination: Scottsburg Courthouse Square Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/03000547')

PLACES=[
# ---- Martin County
N('star-mill-shoals-in','Star Mill','Shoals','in','mill','standing',38.66546,-86.79376,'exact','view','walk','','1858; the present brick building c. 1875',
  'A grist mill on the White River beside the railroad. Wilson Chenoweth, Zeno Coffin and Henry Henley started it in 1858 (the county survey says 1857). The first building was wood; the brick one was put up as an addition and the wooden one burned soon after, and the National Register nomination dates the brick building about 1875. Steam power came in 1888. The mill, later Baker Feed Mill, ran until the 1930s.',
  'Two and a half storeys of brick on a stone foundation, with arched window heads, iron tie-bar stars above the second floor, a metal roof and a round steel grain bin beside it. The mill wheel is gone. A 2025 news report said new owners were opening a campground and kayak rentals at the mill. Interior not checked.',
  'The old mill on the river at Shoals, iron stars and all.',
  'Privately owned. Look from Water Street. A 2025 report (WAMW radio) announced camping and kayak rentals there; check with the business before going onto the property.',
  [S('101-590-21015'),SH,L('WAMW: riverside camping and kayak rentals at the historic mill','https://www.wamwamfm.com/?p=125368')],
  stars=3,brick='yes',conf='mixed',builder='Wilson Chenoweth; Zeno Coffin; Henry Henley',archw='the county survey and the Register nomination name them as the men who built or started the mill'),

N('steam-tower-shoals-in','Railroad water tower and pumping station (the Steam Tower)','Shoals','in','rail','ruins',38.66644,-86.79333,'exact','view','walk','','c. 1935',
  'A round concrete tower on the White River that fed water to the steam locomotives running through Shoals: a pipe pumped it up from the river. The county survey found it empty and vandalised in 2011. The nomination for the town\'s historic district says it is the only part of the old pumping station that survives.',
  'The concrete tower beside the river just south of the railroad bridge, with a brick foundation next to it. The steam pipe is gone.',
  'What the steam engines left behind at the river.',
  'Privately owned. Look from the west side of Water Street; the railroad line beside it is in use or may be, so keep off the track.',
  [S('101-590-22020'),SH],stars=3,brick='no'),

N('martin-county-old-jail-dover-hill-in','Old Martin County Sheriff\'s Residence and Jail','Dover Hill','in','jail','standing',38.72522,-86.80145,'exact','view','drive','','1857',
  'The sandstone jail and sheriff\'s house of Dover Hill, which was the county seat until it moved to Shoals. The cells were in the basement and the family lived upstairs. A porch was added about 1920 and an east wing about 1970. It is now a private house.',
  'A two-storey I-house of golden-brown sandstone blocks with a chimney at each end and a full front porch on brick posts.',
  'A county jail left behind when the county seat moved.',
  'A private home at 15634 Highway 450: see it from the road.',
  [S('101-590-15037')],stars=3,brick='no'),

N('shoals-high-street-tavern-in','Old tavern on High Street','Shoals','in','tavern','standing',38.66558,-86.79109,'site','view','walk','','c. 1860–1875',
  'A tavern below and living rooms above, one of the earliest buildings in Shoals. The county survey dates its two parts about 1860 (Greek Revival) and 1875 (Italianate); the historic district nomination says about 1865. The local newspaper, The Shoals News, had the ground floor when both looked.',
  'Two storeys, with big sandstone blocks up to the first floor and brick above, round-topped windows and a clipped corner door. The five-bay brick house next door, the Golden Green House (about 1865), is of the same age.',
  '',
  'Privately owned. Look from High Street.',
  [S('101-590-21028'),SH],stars=2,brick='some',conf='mixed'),

N('lewis-brooks-house-mount-pleasant-in','Lewis Brooks House (Wildwoods)','Loogootee','in','tavern','standing',38.65320,-86.89250,'exact','view','drive','','1832',
  'The first brick house built in Martin County, put up by Lewis Brooks in 1832. From 1837 to 1862 it was a tavern and stagecoach stop; the trade died when the railroad was built two miles to the north. A front porch was added later, and there are later wings.',
  'A long two-storey red brick house with a gable roof and end chimneys.',
  'A stage stop the railroad passed by.',
  'A private home at 10708 Brooks House Road: see it from the road.',
  [S('101-367-05037')],stars=3,brick='yes',builder='Lewis Brooks',archw='the county survey names him as builder'),

N('dobson-hotel-indian-springs-in','Dobson Hotel','Indian Springs','in','hotel','standing',38.79656,-86.76523,'exact','view','drive','','c. 1870',
  'A hotel at the old spring-resort hamlet of Indian Springs that took guests into the 1940s. The county survey found it vacant and listed it as endangered in 2011; it had vinyl siding and later wings by then.',
  'A square two-storey Italianate building with paired brackets under the eaves, a hipped roof and a bracketed porch. Its present condition was not checked beyond the roof seen from the air.',
  'What is left of a mineral-springs resort.',
  'Privately owned, at Warwhoop Mountain Road and First Avenue: look from the road.',
  [S('101-297-00030')],stars=3,brick='no'),

N('brooks-bridge-martin-county-in','Brooks Bridge (Martin County Bridge 68)','Shoals','in','bridge','standing',38.61388,-86.84813,'exact','public','drive','','1894',
  'An iron truss bridge of 1894 that carries Brooks Bridge Road over the East Fork of the White River, south of Hindostan Falls. The federal bridge inventory records work on it in 2009, and lists it as posted with a weight limit.',
  'Long steel trusses on cut-stone piers, with red-painted railings, one lane wide, high over the river.',
  'A long 1894 truss you can still drive across.',
  'A public county road. Heed the posted weight limit and do not stop on the bridge; look for a safe place to pull off before walking back.',
  [S('101-556-30023'),L('BridgeLookup: federal inventory record for structure 5100035','https://bridgelookup.com/bridge/154985')],stars=3,brick='no'),

N('gwin-schoolhouse-martin-county-in','Gwin Schoolhouse','Shoals','in','school','ruins',38.52225,-86.87416,'exact','view','drive','','c. 1899',
  'A one-room country school in the far south of the county that closed in 1951, when a modern township school was built. The county survey found it unaltered but vacant and deteriorating in 2011. Its roof and bell tower still showed on aerial pictures of 2023.',
  'A weathered clapboard schoolhouse with a bell tower, scalloped shingles in the gables, moulded window hoods and boarded windows under a rusty metal roof.',
  'A forgotten school with its bell tower still on.',
  'Privately owned, on the south side of Lumpkin Road just west of South Martin Road: look from the road and do not go in.',
  [S('101-556-30026')],stars=3,brick='no'),

N('bateman-schoolhouse-martin-county-in','Bateman Schoolhouse (Bateman Community Center)','Shoals','in','school','standing',38.56576,-86.79502,'exact','view','drive','','1897',
  'A two-storey frame country school of 1897, later used as a community center. In 2011 the county survey found the inside still mostly original, with its blackboards on the walls and a stage upstairs; some windows were boarded against vandals.',
  'A tall plain clapboard building with a metal roof and simple window hoods.',
  '',
  'Owned by local government, at 4714 Windom Road: see it from the road; hours of any public use not found.',
  [S('101-556-25032')],stars=2,brick='no'),

N('south-martin-church-in','South Martin Church and Cemetery','Shoals','in','worship','standing',38.53066,-86.87292,'exact','view','drive','','',
  'A frame country church with its cemetery, a mile north of Lumpkin Road. The county survey found it vacant and neglected in 2011. When it was built was not found. Its roof was whole on aerial pictures of 2023.',
  'A bare white-weathered clapboard church standing up on stone piers on a slight rise, with tall round-headed windows and a small bell tower.',
  'An empty church on stilts of stone.',
  'Privately owned, off South Martin Church Lane: look from the lane; respect the graves and do not go in.',
  [S('101-556-30012')],stars=3,brick='no'),

N('shady-nook-motel-loogootee-in','Shady Nook Motel cabins','Loogootee','in','hotel','ruins',38.68351,-86.88656,'exact','view','drive','','c. 1935',
  'A roadside motor court on US 50 that once had 18 cabins. They were sold off and moved away one by one; the business ran until 1979, and five cabins were left when the county survey saw it in 2011, vacant and neglected.',
  'Small frame cabins with exposed rafter ends around the old office house, which was remodelled about 1970. How many cabins still stand was not checked.',
  'A 1930s highway motor court, what is left of it.',
  'Privately owned, at 2083 Highway 50: look from the road.',
  [S('101-367-05035')],stars=2,brick='no'),

N('trinity-springs-methodist-church-in','Trinity Springs Church','Trinity Springs','in','worship','standing',38.75665,-86.76492,'exact','view','drive','','c. 1851',
  'A small frame church in Trinity Springs, once a mineral-spring resort village. It has been known as both the Methodist and the Baptist church. A tower, a basement and a new roof are later.',
  'White clapboard with a pointed Gothic window in the gable end and a square entrance tower with an open belfry, behind a low stone wall.',
  '',
  'Privately owned, on the west side of Highway 450: see it from the road. Service times not found.',
  [S('101-297-00041')],stars=2,brick='no'),

N('saint-johns-catholic-church-loogootee-in','St. John\'s Catholic Church','Loogootee','in','worship','standing',38.67771,-86.90957,'exact','view','walk','','1880',
  'The parish was organised in 1857 and built its first church in 1860; the present brick church followed in 1880. There are later additions to the south, and the bell tower has been sided.',
  'A red brick Romanesque church with a steeple, buttresses capped in limestone and limestone keystones over the pointed windows and doors.',
  '',
  'A church at 408 Church Street: see it from the street. Mass times not checked.',
  [S('101-367-10070')],stars=2,brick='yes'),

# ---- Scott County
N('pigeon-roost-monument-in','Pigeon Roost Monument and graves','Vienna','in','curio','standing',38.61721,-85.77386,'exact','public','walk','','1904',
  'The memorial to the settlers of Pigeon Roost, attacked on September 3, 1812: the state marker says over twenty settlers and an unknown number of Indians were killed. Indiana voted $2,000 for the monument, which was dedicated on October 1, 1904, and made the ground a state historic site in 1929.',
  'A 44-foot stone obelisk in a clearing at the end of a one-lane road, with the common grave of the settlers, a later family plot and a picnic shelter.',
  'A tall 1904 shaft alone in the woods.',
  'A historic site at the end of Edrington Boulevard, off US 31 about 5 miles south of Scottsburg; Wikipedia says the state has turned it over to the county. Hours not found.',
  [L('Indiana Historical Bureau: Pigeon Roost marker','https://www.in.gov/history/state-historical-markers/find-a-marker/pigeon-roost'),W('Pigeon Roost State Historic Site'),S('143-273-15105')],
  stars=3,brick='no'),

N('scott-county-courthouse-scottsburg-in','Scott County Courthouse','Scottsburg','in','gov','standing',38.68531,-85.76982,'exact','public','walk','','1873',
  'Scottsburg was laid out beside the railroad and took the county seat from Lexington; this courthouse was built in 1873. Andrew Baty designed it and Travis Carter built it. A large addition of 1997 left the old building as its west wing.',
  'Two and a half storeys of red brick in the Italianate style under a cupola, on a tree-shaded square with cast-iron gate posts of 1873 and a statue of William H. English of 1907. Interior not checked.',
  '',
  'County building in the middle of the square at East McClain Avenue; street parking around the square. Court opening hours not checked.',
  [SQ,S('143-578-16025')],stars=2,brick='yes',bcol='red',arch='Andrew Baty',builder='Travis Carter',archw='the Register nomination for the courthouse square names them'),

N('scottsburg-depot-in','Scottsburg Depot (Scottsburg Heritage Station)','Scottsburg','in','rail','standing',38.68658,-85.77133,'exact','view','walk','','1872',
  'The frame passenger and freight depot of the Jeffersonville, Madison and Indianapolis Railroad, possibly the oldest building in the town. Plans marked "built 1872" date it; the freight end was lengthened by 20 feet between 1906 and 1911. It served the railroad until 1954, then stored lumber, and was moved about a block north, restored and dedicated in 1996.',
  'A long one-storey board-and-batten station with wide bracketed eaves, standing beside the track with its Scottsburg sign.',
  '',
  'By Main Street near the courthouse square: see it from outside. Opening hours not found.',
  [L('National Register nomination: Scottsburg Depot','https://npgallery.nps.gov/AssetDetail/NRIS/91001162'),L('Indiana Historical Bureau: Scottsburg Depot marker','https://www.in.gov/history/state-historical-markers/find-a-marker/scottsburg-depot/'),S('143-578-16051')],
  stars=2,brick='no'),

N('scott-county-home-scottsburg-in','Scott County Home (Scott County Heritage Center and Museum)','Scottsburg','in','inst','standing',38.67367,-85.77069,'exact','open','walk','','1892',
  'The county poor home. Johan J. Wiley contracted in March 1892 to build it for $6,990.76, and it housed the county\'s poor until the 1960s, when county offices moved in. Vacated in 1995, it was restored and became the county museum in 2001.',
  'A big two-and-a-half-storey red brick Italianate house with a hipped roof, dormers, heavy brackets and a long porch. The museum inside has county history, including Pigeon Roost and Morgan\'s Raid.',
  'A county poorhouse you can walk into.',
  'Scott County Heritage Center and Museum, 1050 South Main Street, with its own parking; its page says admission is free, with hours on Tuesday, Friday and Saturday, closed on federal holidays.',
  [L('Scott County Heritage Center and Museum','http://schcam.org/'),L('National Register nomination: Scott County Home','https://npgallery.nps.gov/AssetDetail/NRIS/00000530'),W('Scott County Home'),S('143-578-17449')],
  stars=3,brick='yes',hours='Tuesday, Friday and Saturday 10 a.m. to 4 p.m.',builder='Johan J. Wiley',archw='the Register nomination: contract of March 10, 1892'),

N('scottsburg-state-bank-city-hall-in','Scottsburg State Bank (Scottsburg City Hall)','Scottsburg','in','bank','standing',38.68591,-85.77030,'exact','view','walk','','1899–1900',
  'A small Richardsonian Romanesque bank built in 1899 and 1900 on the courthouse square. The Register nomination says the Scottsburg State Bank used it from 1901 to 1937, the county survey until 1962. It is now city hall.',
  'Two storeys faced in rough-cut limestone on the front, with a corner door between cast-iron Corinthian columns under a stone pediment.',
  '',
  'City offices at 2 East McClain Avenue: see it from the street.',
  [SQ,S('143-578-16009')],stars=3,brick='?',conf='mixed'),

N('austin-pennsylvania-depot-in','Austin Pennsylvania Railroad Depot','Austin','in','rail','standing',38.74554,-85.80771,'exact','view','drive','','1934',
  'The brick depot the Pennsylvania Railroad built at Austin in 1934. The county survey of 2002 found it a Lions Club hall, well kept and almost unaltered.',
  'A low brick station with a wide hipped roof, its original windows, the light fixtures beside the door and the name and date over it.',
  '',
  'At US 31 and Morgan Avenue, beside a working track: see it from the street.',
  [S('143-578-06020')],stars=2,brick='yes',stone='Pennsylvania railroad Depot Blt. 1934.',stonew='the county survey quotes the words over the door'),

N('hearts-gravel-school-scott-county-in','Hearts Gravel School (District No. 11)','Scottsburg','in','school','ruins',38.61225,-85.80259,'exact','view','drive','','1910',
  'A one-room brick district school of 1910, built by the contractor Fred Beggs. School stopped in 1936. The county survey found it vacant and deteriorating in 2002; aerial pictures of 2023 showed its roof still on.',
  'A square brick schoolhouse with a hipped roof and a little bell tower on a projecting front gable, round-arched entry and a stone date plaque.',
  'A roofed but empty 1910 school in the fields.',
  'Privately owned: look from the road. Its present condition was not checked from the ground.',
  [S('143-273-15111')],stars=3,brick='yes',builder='Fred Beggs',archw='the plaque as the county survey quotes it',stone='1910 Dist. No. 11 A. Thompson, Trus. & Fred Beggs, Cont.',stonew='the county survey quotes the plaque'),

N('blocher-public-school-in','Blocher Public School (District No. 8)','Blocher','in','school','standing',38.71985,-85.65651,'exact','view','drive','','1905',
  'The brick school of the village of Blocher, erected in 1905 by J. T. Wiley and Sons under trustee E. A. Roberts.',
  'Red brick in a Romanesque style, with a square bell tower over an arched door and two limestone plaques naming the school, the trustee, the advisory board and the builders.',
  '',
  'Privately owned, at 1870 Highway 3: see it from the road.',
  [S('143-053-02005')],stars=3,brick='yes',builder='J. T. Wiley & Sons',archw='the building\'s plaque as the county survey quotes it',stone='Blocher Public School Dist. No. 8; Erected 1905.',stonew='the county survey quotes the limestone plaque over the door'),

N('ox-fork-church-scott-county-in','Ox Fork Church and Cemetery','Leota','in','worship','standing',38.62831,-85.83567,'exact','view','drive','','1827',
  'The church of the pioneers around Leota, established in 1823; the county survey dates the building 1827. Some members left in 1834 to form Bethel Baptist Church, and regular services stopped in 1909. Descendants look after the church and graveyard and hold a yearly reunion. Leota Mount, for whom Leota was named, is buried there.',
  'A small plain clapboard meeting house with a metal roof, with its old cemetery beside it.',
  'A frontier church kept up by the families.',
  'On the east side of Ox Road, just east of Bloomington Trail: look from the road, and treat the graveyard with care.',
  [S('143-578-10078')],stars=3,brick='no'),

N('doty-mill-road-bridge-muscatatuck-in','Doty Mill Road iron bridge over the Muscatatuck River','Austin','in','bridge','ruins',38.81575,-85.75712,'exact','view','drive','','c. 1920',
  'An abandoned iron truss over the Muscatatuck, the river on the north edge of Scott County. The county survey found its wooden deck gone, a dead tree leaning on it and the approach overgrown; the steelwork still showed on the state\'s leaf-off aerial pictures.',
  'A rusting through truss over the river with no deck. A small old concrete bridge lies just to the south. It is hard to see when the leaves are out.',
  'A bridge to nowhere, rusting over the river.',
  'On Doty Mill Road where it turns due east. Do not walk onto the bridge: it has no deck. Land ownership at the ends not checked; look from the public road.',
  [S('143-141-05002')],stars=3,brick='no'),

N('lexington-christian-church-in','Lexington Christian Church','Lexington','in','worship','standing',38.65450,-85.62570,'site','view','walk','','c. 1852',
  'A brick church of about 1852 in Lexington, the first county seat of Scott County, and the oldest Christian Church in the county.',
  'A plain brick gable-front church with two front doors and a small square belfry.',
  '',
  'A church in the village of Lexington: see it from the street. Service times not checked.',
  [S('143-053-22005')],stars=2,brick='yes'),
]

PIN_NOTES={
 'star-mill-shoals-in':'State survey point moved about 10 m north onto the brick mill roof beside the grain bin seen on the 2023 aerial.',
 'steam-tower-shoals-in':'On the round tower seen on the 2023 aerial beside the railroad bridge.',
 'martin-county-old-jail-dover-hill-in':'State survey point, on the house at the bend of Highway 450.',
 'shoals-high-street-tavern-in':'State survey point on High Street.',
 'lewis-brooks-house-mount-pleasant-in':'State survey point, on the house roof.',
 'dobson-hotel-indian-springs-in':'State survey point, on the large roof at the corner.',
 'brooks-bridge-martin-county-in':'Federal bridge inventory position, on the deck.',
 'gwin-schoolhouse-martin-county-in':'State survey point, on the schoolhouse roof.',
 'bateman-schoolhouse-martin-county-in':'State survey point, on the roof.',
 'south-martin-church-in':'State survey point, on the church roof.',
 'shady-nook-motel-loogootee-in':'State survey point, on the old office house.',
 'trinity-springs-methodist-church-in':'State survey point, on the roof.',
 'saint-johns-catholic-church-loogootee-in':'State survey point.',
 'pigeon-roost-monument-in':'State survey point at the historic site.',
 'scott-county-courthouse-scottsburg-in':'On the old west wing of the courthouse on the square.',
 'scottsburg-depot-in':'State survey point, on the depot roof at its present site.',
 'scott-county-home-scottsburg-in':'State survey point, on the roof.',
 'scottsburg-state-bank-city-hall-in':'State survey point at the corner of the square.',
 'austin-pennsylvania-depot-in':'State survey point, on the depot beside the track.',
 'hearts-gravel-school-scott-county-in':'State survey point moved about 11 m northwest onto the schoolhouse roof on the leaf-off aerial.',
 'blocher-public-school-in':'State survey point moved about 9 m west onto the school roof.',
 'ox-fork-church-scott-county-in':'State survey point moved 16 m north onto the church roof.',
 'doty-mill-road-bridge-muscatatuck-in':'On the truss as it shows on the state leaf-off aerial.',
 'lexington-christian-church-in':'State survey point in Lexington.',
}
