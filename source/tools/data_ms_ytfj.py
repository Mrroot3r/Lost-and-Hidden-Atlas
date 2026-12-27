#!/usr/bin/env python3
# Leflore County, Mississippi (Greenwood, Money, Itta Bena, Minter City), batch ms_ytfj, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), its National Register forms for the Downtown Greenwood and Itta Bena historic districts, the Emmett Till
# Memory Project, the Mississippi preservation blog Preservation in Mississippi and
# Wikipedia's article on the Greenwood station. Every pin was looked at on a USDA aerial of 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
GWD=DIST(1287,'Downtown Greenwood Historic District')
ITB=DIST(201,'Itta Bena Historic District')
TILL=L('Emmett Till Memory Project: Bryant\'s Grocery and Meat Market','https://tillapp.emmett-till.org/items/show/1')
CRAFT=L('Preservation in Mississippi: Money Craftsman','https://misspreservation.com/2015/10/29/money-craftsman/')

BATCH={'key':'ms_ytfj','label':'Mississippi: Leflore County','added':'2026-12-27 08:16'}

SIDEWALK='See it from the public sidewalk. It is a private or business building unless said otherwise.'

PLACES=[
# ---- Greenwood ----
N('leflore-county-courthouse-greenwood','Leflore County Courthouse','Greenwood','ms','gov','standing',33.52055,-90.18445,'exact','view','walk','','1905–1906, 1926, 1952',
'A white limestone courthouse with a clock tower, built in 1905 and 1906 to a design by R. H. Hunt. Frank R. McGeoy added a '
'three-story block for a jail and county offices in 1926, and two wings came in 1952.',
look='At 310 Market Street West: a tall front porch on Ionic columns, a mansard roof with a stone railing, and a two-story tower '
'with a clock face on each side and an eight-sided domed cupola with a lantern on top. Interior not checked.',
accn='A working county courthouse. See it from the street; hours are not checked.',
links=[MD(18486),GWD],
brick='no',bcol='none',stars='3',arch='R. H. Hunt; Frank R. McGeoy',archw='The state inventory record'),

N('old-post-office-greenwood-ms','Greenwood Old Post Office','Greenwood','ms','post','standing',33.51837,-90.18169,'exact','view','walk','','1911–1914',
'A one-story post office of red brick with stone and marble trim, built from 1911 to 1914 and turned over to the public school '
'district after a new federal building opened in 1967.',
look='At 401 Howard Street, at the corner of Church Street: brickwork laid in many patterns, tall arched windows, and a corner '
'entrance with a decorated parapet, Ionic pilasters and an eagle carved in relief in the arch over the door.',
accn=SIDEWALK,
links=[MD(18616),GWD],
brick='yes',bcol='red',stars='3',arch='James Knox Taylor',archw='The state inventory record: designed under the Treasury\'s supervising architect James Knox Taylor and finished under Oscar Wenderoth'),

N('greenwood-city-hall-fire-station-1930','Greenwood City Hall and Fire Station No. 1','Greenwood','ms','gov','standing',33.51844,-90.18115,'exact','view','walk','','1930',
'The city hall and central fire station, built together in 1930 of yellow brick in a plain Art Deco manner.',
look='At 103 Church Street West: a two-story middle block between one-story wings, Art Deco stonework round the doors with '
'"Greenwood City Hall 1930" carved over them, medallions above the second-floor windows, and a carved "Fire Department No 1" '
'sign on a wing.',
accn='See it from the sidewalk. Keep clear of the fire station doors.',
links=[MD(18593),GWD],
brick='no',bcol='buff',stars='2',arch='Robert J. Moor',archw='The National Register form for the Downtown Greenwood district',
stone='Greenwood City Hall 1930',stonew='The state inventory record, which quotes the carved stone over the doors'),

N('confederate-memorial-building-greenwood','Confederate Memorial Building, Greenwood','Greenwood','ms','civic','standing',33.51917,-90.1857,'exact','view','walk','','1914–1915',
'A red brick hall in the Jacobean Revival style, built in 1914 and 1915 next to the old library. It was damaged by fire in 1992 '
'and restored by 1995. The state inventory lists the United Daughters of the Confederacy and the Greenwood Woman\'s Club as '
'its owners.',
look='At 410 Washington Street West: steep parapet gables with stone trim, and an entrance porch with a wide stone-edged arch and '
'battlements whose corner blocks carry Confederate flags cast in concrete.',
accn=SIDEWALK,
links=[MD(18543),MD(18544,'Mississippi inventory record of the old library next door'),GWD],
brick='yes',bcol='red',stars='2',arch='Frank R. McGeoy',archw='The state inventory record of the old library next door, which says McGeoy designed this building'),

N('greenwood-opera-house-ms','Old Greenwood Opera House','Greenwood','ms','theatre','standing',33.52131,-90.18219,'exact','view','walk','','c.1895',
'A brick building of about 1895 on Front Street, facing the river, that served as Greenwood\'s opera house and later held cotton '
'offices and other businesses. It is one of the older survivors of Cotton Row.',
look='At 111 Front Street West: a two-story iron porch with lacy cast-iron posts and railings across the front, cast-iron '
'pilasters around big shop windows, and three arched openings upstairs.',
accn=SIDEWALK,
links=[MD(18489),GWD],
brick='no',bcol='painted',stars='3'),

N('greenwood-old-city-hall-jail-1904','Old Greenwood City Hall and Jail (later Masonic temple)','Greenwood','ms','gov','standing',33.52088,-90.1812,'exact','view','walk','','1904',
'A square two-story brick building put up in 1904 as Greenwood\'s city hall and jail. Masonic Lodge No. 135 later met here until '
'about 1952.',
look='At 103 Market Street East: four brick pilasters up the front, a band of tan brick between the floors, a low hipped roof and '
'a round-arched brick doorway.',
accn=SIDEWALK,
links=[MD(18515),GWD],
brick='yes',bcol='red',stars='2'),

N('greenwood-hotel-wgrm-howard-street','Old Greenwood Hotel, where WGRM broadcast','Greenwood','ms','hotel','standing',33.51968,-90.1826,'exact','view','walk','','c.1900–1901',
'A narrow three-story brick hotel and restaurant in the Romanesque Revival style, finished about 1901. In the 1940s radio '
'station WGRM was here, and a gospel group that sang on it had a young guitarist, Riley King, later known as B.B. King. The '
'district form says it was renovated in 2004 and held a museum about the blues singer Robert Johnson.',
look='At 222 Howard Street: three tall arches that take in paired round-topped windows on the third floor, little columns between '
'the windows, patterned brick between the floors, a shaped parapet and three double doors between metal pilasters.',
accn=SIDEWALK+' Whether the museum is open now is not checked.',
links=[MD(18603),GWD],
brick='yes',bcol='red',stars='3'),

N('old-greenwood-high-school-davis','Old Greenwood High School (Davis School)','Greenwood','ms','school','standing',33.51745,-90.18507,'exact','view','walk','','1924, 1939',
'Greenwood\'s high school of 1924, a long two-story brick building that later became Davis Elementary School. It cost about '
'$125,000, and a gymnasium and auditorium was added at the back in 1939.',
look='At 400 Cotton Street: textured brick, stepped and gabled parapets, a tall entrance bay in the middle, and stone relief '
'carvings made of cast stone by the Wright Cast Stone Company of Jackson. The big arched auditorium windows have been filled in.',
accn='See it from the street. Stay off the school grounds. Present use not checked.',
links=[MD(18553),GWD],
brick='yes',bcol='red',stars='3',arch='Emmett J. Hull',archw='The state inventory record'),

N('new-zion-missionary-baptist-greenwood','New Zion Missionary Baptist Church','Greenwood','ms','worship','standing',33.51718,-90.17339,'exact','view','walk','','1921',
'A red brick Gothic Revival church finished in 1921, designed by Wallace Rayfield, a Black architect who practiced in '
'Birmingham, Alabama. The district form says it was altered in 1948.',
look='At 729 Carrollton Avenue East: two unequal towers, three stories and two, with crenellated tops, a pointed brick arch with '
'stained glass over the paired front doors, diamond brick inlays, and the carved cornerstone by the door.',
accn=SIDEWALK+' Service times not checked.',
links=[MD(18591),GWD],
brick='yes',bcol='red',stars='3',arch='Wallace Rayfield',archw='The state inventory record'),

N('first-methodist-church-greenwood-ms','First United Methodist Church, Greenwood','Greenwood','ms','worship','standing',33.5193,-90.18446,'exact','view','walk','','1898, 1924',
'A heavy brick church of 1898 in the Romanesque Revival style by the architect R. H. Hunt, with a three-story Sunday school wing '
'added in 1924 to a design credited to Frank McGeoy.',
look='At 310 Washington Street West, at Cotton Street: a tall square tower with a battlemented top and steep pointed roof, a '
'smaller tower at the other end, an arcade of three arches over the entrance, stone and brick bands and a big arched stained glass '
'window. The Sunday school has fortress-like end bays.',
accn=SIDEWALK+' Service times not checked.',
links=[MD(18545),MD(26374,'Inventory record of the Sunday school wing'),PROP(18545),GWD],
brick='yes',bcol='red',stars='3',arch='R. H. Hunt; Frank R. McGeoy',archw='The state inventory records for the church and its Sunday school wing'),

N('church-of-the-nativity-greenwood-ms','Episcopal Church of the Nativity, Greenwood','Greenwood','ms','worship','standing',33.51832,-90.18226,'exact','view','walk','','1902',
'A brick Gothic Revival church of 1902. The state inventory says it is almost the twin of Immanuel Episcopal Church in Winona, '
'with the plan reversed.',
look='At 400 Howard Street: a corner tower with a white upper stage and a slate-covered steeple, pointed doorways, a steep gable '
'with a four-lobed stained glass window above a tall pointed one.',
accn=SIDEWALK+' Service times not checked.',
links=[MD(18614),GWD],
brick='yes',bcol='red',stars='2'),

N('ahavath-rayim-synagogue-greenwood','Ahavath Rayim Synagogue','Greenwood','ms','synagogue','standing',33.52089,-90.17942,'exact','view','walk','','1923',
'A one-story brick synagogue of 1923 by Frank R. McGeoy, with a low classical porch on four columns. The sanctuary inside faces '
'east, at right angles to the front.',
look='At 210 Market Street East: the columned porch, a small Star of David window in the gable, arched stained glass windows and a '
'marble cornerstone that names the congregation, the architect and the year, both 5683 and A.D. 1923.',
accn=SIDEWALK,
links=[MD(18720)],
brick='some',bcol='mixed',stars='3',arch='Frank R. McGeoy',archw='The cornerstone, as the state inventory record quotes it',
stone='Ahavath Rayim Synagogue 5683, Frank R. McGeoy Architect Erected A.D. 1923',stonew='The state inventory record, which quotes the marble cornerstone'),

N('greenwood-illinois-central-depot','Greenwood railroad depot (Amtrak station)','Greenwood','ms','rail','standing',33.51706,-90.17637,'exact','view','walk','','c.1917',
'A red brick depot of about 1917, still a stop for Amtrak\'s City of New Orleans. Wikipedia says the Yazoo and Mississippi Valley '
'Railroad, part of the Illinois Central, built it; the district form calls it the Columbus and Greenville depot.',
look='At 506 Carrollton Avenue East: a long, low brick building in the Prairie manner, with a hipped roof whose broad eaves '
'stretch out all round and a stone band above the foundation.',
accn='A working station. See it from the street or the platform, and keep off the tracks.',
links=[MD(18582),GWD,L('Wikipedia: Greenwood station (Mississippi)','https://en.wikipedia.org/wiki/Greenwood_station_(Mississippi)')],
brick='yes',bcol='red',stars='2'),

N('c-e-wright-house-greenwood','C. E. Wright House','Greenwood','ms','house','standing',33.51743,-90.18329,'exact','view','walk','','c.1900, c.1920',
'A Queen Anne house of about 1900, remodeled about 1920, with a tower-like bay and porches carried on columns set in threes.',
look='At 414 Fulton Street: a many-gabled hipped roof, a many-sided bay rising above the eaves, Ionic columns in groups of three '
'on the porch and the carriage porch, and brackets under the eaves.',
accn='A private house. See it from the sidewalk.',
links=[MD(18547),PROP(18547),GWD],
brick='?',stars='2'),

N('old-fire-station-1-greenwood','Old Greenwood Fire Station No. 1','Greenwood','ms','fire','standing',33.51728,-90.18187,'exact','view','walk','','c.1915',
'A two-story brick fire station of about 1915 with its big arched engine door still in front. The building later housed the Red '
'Cross.',
look='At 500 Howard Street: a wide brick arch filled with glazed doors between two single doors, three groups of windows '
'upstairs and a toothed metal cornice on brackets. The front walls are now painted a pale colour.',
accn=SIDEWALK,
links=[MD(18628),GWD],
brick='no',bcol='painted',stars='2',apart='greenwood-city-hall-fire-station-1930: the 1915 station at 500 Howard Street and the 1930 city hall on Church Street are two buildings'),

# ---- Money ----
N('ben-roys-service-station-money','Ben Roy\'s Service Station','Money','ms','shop','standing',33.65221,-90.20885,'exact','view','drive','','c.1930',
'A wooden country gas station and store of about 1930 next to the ruined Bryant store, restored with a state civil rights grant '
'awarded in 2011. The station itself has no civil rights history.',
look='A long low hipped roof over a deep drive-through, square posts on brick piers, exposed rafter ends, a three-bay storefront, '
'two service bays in the side wing and the owner\'s living quarters at the back.',
accn='Private property. See it from the roadside.',
links=[CRAFT,TILL,MD(20438)],
brick='some',bcol='red',stars='2'),

# ---- Itta Bena ----
N('itta-bena-old-jail','Old Itta Bena Jail','Itta Bena','ms','jail','ruins',33.49419,-90.31935,'exact','view','drive','','c.1915',
'A tiny one-story brick jail of about 1915 on an alley behind the stores, abandoned and grown over with vines when the district '
'was surveyed in 2008 and 2009.',
look='A flat-roofed brick box with a stepped parapet, a metal door with a barred vent over it, and one barred window on each side.',
accn='Look from the alley. Its condition today is not checked, and do not go in.',
links=[MD(20308),ITB],
brick='yes',bcol='red',stars='3'),

N('bank-of-itta-bena','Bank of Itta Bena (later city hall)','Itta Bena','ms','bank','standing',33.49536,-90.32014,'exact','view','drive','','c.1904–1905',
'A two-story brick bank on Humphreys Street that later served as city hall. The state inventory dates it 1904 and the district '
'form about 1905.',
look='At 200 Humphreys Street West: a row of tall arched ground-floor windows, a bracketed and toothed cornice, keystones over the '
'upper windows and a corner-side doorway between stone columns. In 2007 photographs the upper windows were boarded.',
accn=SIDEWALK,
links=[MD(2117044049),ITB],
brick='yes',bcol='red',stars='2'),

N('first-national-bank-itta-bena','Old First National Bank, Itta Bena','Itta Bena','ms','bank','standing',33.49426,-90.32007,'exact','view','drive','','1918–1919',
'A two-story classical bank of 1918 and 1919, later an antiques shop.',
look='At 104 Basket Street: a low front gable over two half columns with Corinthian capitals, big leaded windows with coloured '
'glass panes, and a date panel reading 1919 over the door. The front is scored stucco and the north side bare brick.',
accn=SIDEWALK,
links=[MD(20317),ITB],
brick='some',bcol='red',stars='2',stone='1919',stonew='The National Register form for the Itta Bena district, which quotes the date panel'),

# ---- Minter City ----
N('minter-city-methodist-church','Minter City Methodist Church','Minter City','ms','worship','standing',33.74885,-90.29956,'exact','view','drive','','1904',
'A small white church of 1904 on River Road.',
look='A steep front gable with a large round-arched window, flanked by two entrances under arched transoms, each at the top of its '
'own steps.',
accn=SIDEWALK+' Service times not checked.',
links=[MD(20431)],
brick='no',bcol='maybe',stars='2'),
]

PIN_NOTES={
 'leflore-county-courthouse-greenwood':'State inventory position, on the building on the aerial.',
 'old-post-office-greenwood-ms':'State inventory position, on the building on the aerial.',
 'greenwood-city-hall-fire-station-1930':'State inventory position, on the building on the aerial.',
 'confederate-memorial-building-greenwood':'State inventory position, on the building on the aerial.',
 'greenwood-opera-house-ms':'State inventory position, on the building on the aerial.',
 'greenwood-old-city-hall-jail-1904':'State inventory position, on the building on the aerial.',
 'greenwood-hotel-wgrm-howard-street':'State inventory position, on the building on the aerial.',
 'old-greenwood-high-school-davis':'State inventory position, on the school on the aerial.',
 'new-zion-missionary-baptist-greenwood':'State inventory position, on the church on the aerial.',
 'first-methodist-church-greenwood-ms':'State inventory position, on the church on the aerial.',
 'church-of-the-nativity-greenwood-ms':'State inventory position, on the church on the aerial.',
 'ahavath-rayim-synagogue-greenwood':'State inventory position, on the synagogue on the aerial.',
 'greenwood-illinois-central-depot':'State inventory position, on the depot on the aerial.',
 'old-fire-station-1-greenwood':'State inventory position, on the building on the aerial.',
 'c-e-wright-house-greenwood':'State inventory position, on the house on the aerial.',
 'ben-roys-service-station-money':'State inventory position, on the station on the aerial.',
 'itta-bena-old-jail':'State inventory position, on the alley where the jail stands; trees and vines hide it from above.',
 'bank-of-itta-bena':'State inventory position, on the building on the aerial.',
 'first-national-bank-itta-bena':'State inventory position, on the building on the aerial.',
 'minter-city-methodist-church':'Placed on the church roof seen on the aerial, a few yards from the state inventory position.',
}
