#!/usr/bin/env python3
# Union County, Mississippi (New Albany and the country round it), batch ms_sstk, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), the
# 1996 New Albany Downtown and 2024 New Albany National Register district forms, Bulldog Online News, the Union County
# MSGenWeb pages and the Union County Hallelujah Trail.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
DOWN=L('National Register form, New Albany Downtown, 1996 (PDF, 10 MB)','https://www.apps.mdah.ms.gov/nom/dist/143.pdf')
BIG=L('National Register form, New Albany Historic District, 2024 (PDF, very large: about 340 MB)','https://www.apps.mdah.ms.gov/nom/dist/1307.pdf')

BATCH={'key':'ms_sstk','label':'Mississippi: Union County','added':'2026-12-27 06:40'}

PLACES=[
N('downtown-new-albany','Downtown New Albany historic district','New Albany','ms','town','standing',34.49405,-89.00870,'site','public','walk','','c.1896–1946',
'The old business streets of New Albany, along East and West Bankhead by the two railroad lines. Union troops burned the village in '
'1863, and the brick downtown grew from the 1890s on. The National Register listed it in 1996 and took it into a much larger '
'district in 2024.',
look='Mostly one and two story brick fronts with patterned parapets. Look for the Cotton Row shops on East Bankhead, the three-story '
'Masonic Temple of 1903 and Hamilton Hardware on West Bankhead, and the 1921 bank with columns at the main corner.',
accn='Public sidewalks. The buildings are private or public offices; see them from the street.',
links=[DOWN,BIG],
brick='some',bcol='mixed',stars='3'),

N('merchants-farmers-bank-new-albany','Merchants and Farmers Bank (later City Hall)','New Albany','ms','bank','standing',34.49417,-89.00841,'exact','view','walk','','1921',
'A two-story Neoclassical bank of 1921 at the corner of Bankhead Street and Railroad Avenue. It later served as New Albany’s City '
'Hall, and a photograph shows those words over the door. The 1996 district form calls it the Bank of Commerce building, and the state inventory the Merchants and Farmers Bank. It was '
'made a Mississippi Landmark in 1995.',
look='Two Tuscan columns set back between pilasters, a broad band above them with concrete swags, and a front faced to look like '
'cut stone.',
accn='101 West Bankhead Street, downtown. See it from the sidewalk.',
links=[MD(19866),DOWN,BIG],
brick='no',bcol='none',stars='3',conf='mixed'),

N('old-post-office-new-albany','Old Post Office (New Albany Welcome Center)','New Albany','ms','post','standing',34.49298,-89.00659,'exact','open','walk','','1936',
'A Colonial Revival post office of 1936, a standard Treasury design of those years issued under the Supervising Architect, Louis A. '
'Simon. A mural by Robert Cleaver Purdy was put up inside in 1939. The 2024 district form gives its present use as the New Albany '
'Welcome Center. It is a Mississippi Landmark.',
look='A side-gabled brick building with a columned cupola and weathervane, a toothed cornice, tall 12-over-12 windows, and a door '
'with fluted pilasters and a transom patterned like a web. A concrete cornerstone is at the west end of the front.',
accn='135 East Bankhead Street, downtown. No opening hours were found, so check before counting on seeing the mural.',
links=[MD(19864),BIG],
arch='Louis A. Simon',archw='The state inventory says the building was designed under the direction of Louis A. Simon, Supervising Architect of the Treasury.',
brick='yes',bcol='red',hours='?',stars='3'),

N('old-city-hall-new-albany','Old City Hall (later the Police Station)','New Albany','ms','gov','standing',34.49352,-89.00799,'exact','view','walk','','1937',
'A concrete Art Deco city hall of 1937, built with Public Works Administration money to a design by the Jackson architect E. L. '
'Malvaney. It later served as the police station.',
look='One story toward Bankhead Street, with a full basement showing on the other sides. The middle bay steps forward, windows sit in '
'sunk panels with round eagle medallions above, and a row of small square insets runs along the parapet.',
accn='110 East Bankhead Street, downtown. See it from the sidewalk.',
links=[MD(20046),DOWN,BIG],
arch='E. L. Malvaney',archw='The state inventory names the architect E. L. Malvaney of Jackson.',
brick='no',bcol='none',stars='2'),

N('old-union-county-jail-new-albany','Old Union County Jail','New Albany','ms','jail','standing',34.49234,-89.00761,'exact','view','walk','','1939',
'A two-story concrete jail of 1939 in the Art Deco style, built as a Federal Emergency Administration of Public Works project. The '
'county no longer uses it as its jail.',
look='A flat-roofed concrete block with a row of small square insets near the top, one tall upright panel on the front, and big '
'metal-framed windows of textured glass. The 1996 form noted metal grids in the cell windows in place of bars.',
accn='111 East Main Street, near the courthouse. See it from the sidewalk.',
links=[MD(20500),DOWN,BIG],
brick='no',bcol='none',stars='2'),

N('masonic-temple-new-albany','Masonic Temple of 1903','New Albany','ms','lodge','standing',34.49435,-89.00886,'exact','view','walk','','1903',
'A three-story brick block of about 1903 on West Bankhead Street, with shops below and the lodge hall on the third floor. It was the '
'hall of Joseph Warren Lodge No. 71.',
look='A stone tablet high on the front reads Masonic Temple 1903, with the square and compass. Below the corbelled cornice are two '
'sunk brick panels, and the upper windows have arched brick heads.',
accn='111 West Bankhead Street, downtown. See it from the sidewalk; the hall upstairs is not open to visitors as far as any source says.',
links=[MD(20474),DOWN,BIG],
stone='Masonic Temple 1903',stonew='The 2024 district form quotes the stone tablet between the panels on the front.',
brick='?',stars='2'),

N('henderson-building-new-albany','Henderson Building (1917)','New Albany','ms','shop','standing',34.49371,-89.00833,'exact','view','walk','','1917',
'A two-story brick commercial block put up in 1917 to house the Henderson Drug Store.',
look='A stone panel high at the west end of the front with the building’s name and year, brick corbelling along the parapet, windows '
'with arched brick heads, and a clipped corner entrance with a round-arched porch on a square brick column.',
accn='100 East Bankhead Street, downtown. See it from the sidewalk.',
links=[MD(20042),DOWN,BIG],
stone='Henderson Building 1917',stonew='The 2024 district form quotes the raised lettering on the stone panel.',
brick='?',stars='2'),

N('cotton-row-new-albany','Cotton Row shopfronts','New Albany','ms','shop','standing',34.49354,-89.00734,'site','view','walk','','c.1900–1913',
'A row of one-story brick shops on East Bankhead Street, opposite the courthouse, known as Cotton Row after the street’s old name, '
'Cotton Street. The district forms date the fronts from about 1900 to 1913.',
look='Four small shopfronts that still have cast iron pilasters between the doors and windows, some with wooden screen doors and '
'paneled doors.',
accn='117 to 123 East Bankhead Street. See them from the sidewalk.',
links=[DOWN,BIG],
brick='?',stars='2'),

N('coca-cola-bottling-plant-new-albany','Coca-Cola Bottling Plant (1928)','New Albany','ms','industry','standing',34.49510,-89.00838,'exact','view','walk','','1928',
'The town’s Coca-Cola bottling plant, begun as a one-story brick building in 1928, with later brick additions and a warehouse.',
look='Brick pilasters that rise above the roof like battlements, a raised parapet with 1928 in a circle, and empty niches where '
'ceramic Coke bottles once stood.',
accn='103 to 109 McGill Street, by the railroad. Private: look from the street.',
links=[MD(20502),DOWN,BIG],
stone='1928',stonew='The 1996 district form reads the year in a circle at the top of the parapet.',
brick='?',stars='3'),

N('schwabe-shirt-factory-new-albany','New Albany Clothing Manufacturing Company (Schwabe Shirt Factory)','New Albany','ms','industry','standing',34.49338,-89.00340,'site','open','walk','','1900',
'A big brick clothing factory by the railroad, put up at the turn of the century by the sportsman Paul Rainey. The Tupelo Garment '
'Company was running it by 1927, a two-story wing was added in 1932, and as the Irwin B. Schwabe factory it made army shirts in the '
'Second World War. A 2022 news story found an antiques and flea market inside.',
look='Two tall stories with a high brick front parapet and long side walls with row on row of arched windows, many boarded, with some '
'old sashes upstairs.',
accn='300 Highland Street. It housed Riverside Furniture, Antiques and Flea Market in 2022; no hours were found, so check that it is '
'still trading.',
links=[BIG,L('Bulldog Online News: a New Albany building holds decades of stories','https://bulldognews.msstate.edu/news/2022/02/new-albany-building-holds-decades-stories'),
       L('Union County MSGenWeb: the shirt factory, on a 1907 postcard','https://www.msgw.org/union/photos/ShirtFactory.html')],
brick='?',hours='?',stars='3',conf='mixed'),

N('cleveland-street-arp-church-new-albany','Associate Reformed Presbyterian Church','New Albany','ms','worship','standing',34.49467,-89.00478,'exact','view','walk','','1905',
'A brick Gothic Revival church of 1905 on Cleveland Street, with two square towers at its front. The state inventory gives its date '
'as about 1890 in one place and 1905 in another. An annex of about 1950 stands beside it.',
look='Two towers with open-looking battlements, one taller than the other, doors under pointed arches, leaded stained glass in pointed '
'windows and stepped brick buttresses.',
accn='200 Cleveland Street, also listed as 316 Cleveland Street. An active church: see it from the street.',
links=[MD(20519),BIG,L('Union County MSGenWeb: the church on a postcard of about 1909','https://www.msgw.org/union/Church.html')],
brick='?',stars='3',conf='mixed'),

N('halls-chapel-cme-new-albany','Hall’s Chapel C.M.E. Church','New Albany','ms','worship','standing',34.48529,-89.00358,'exact','view','drive','','1925',
'A Christian Methodist Episcopal church of about 1925 in the south side of New Albany, with two corner towers. The 2024 district form '
'describes it as showing features of the Prairie style.',
look='A raised brick church with two square towers under low pyramid roofs, outside stairs to both tower doors, and wide eaves.',
accn='518 Baker Street. A church: see it from the street.',
links=[MD(101738),BIG],
brick='?',stars='2'),

N('first-methodist-church-new-albany','First United Methodist Church','New Albany','ms','worship','standing',34.49228,-89.00558,'exact','view','walk','','1928',
'A red brick Gothic Revival church of 1928 on East Bankhead Street, with later wings behind.',
look='A steep front gable, an entrance in a deep arch with a cast surround and an ogee-arched stained glass window over it, more '
'ogee-arched windows down the sides, and brick buttresses.',
accn='207 East Bankhead Street, downtown. An active church: see it from the sidewalk.',
links=[MD(20512),BIG],
brick='yes',bcol='red',stars='3'),

N('first-baptist-church-new-albany','First Baptist Church','New Albany','ms','worship','standing',34.49252,-89.00666,'exact','view','walk','','1923',
'A Neoclassical church of buff brick, built in 1923. An education wing was added in 1948 and a very large addition in 2007, which '
'wraps the south side.',
look='A temple front of tall columns up a flight of steps, a pediment, a wide cornice and small pedimented wings at the sides.',
accn='200 East Bankhead Street, downtown. An active church: see it from the sidewalk.',
links=[MD(20511),BIG],
brick='no',bcol='buff',stars='2'),

N('bratton-tate-house-new-albany','Bratton-Tate House','New Albany','ms','house','standing',34.49243,-89.00866,'exact','view','walk','','c.1890',
'A two-story Queen Anne house of about 1890 near the courthouse.',
look='A corner turret, wooden shingles and a small triangle window in the front gable, and a porch with turned posts, carved brackets '
'and a spindled frieze, with a balcony above.',
accn='102 East Main Street. Private: look from the street.',
links=[BIG],
brick='?',stars='3'),

N('bankhead-street-old-house-new-albany','208 East Bankhead Street house','New Albany','ms','house','standing',34.49176,-89.00592,'exact','view','walk','','c.1850',
'A two-story central-hall frame house with a columned portico. The 2024 district form dates it about 1850, which would make it very '
'old for New Albany, but the same form says the district’s earliest surviving building is from about 1870. Flat-roofed wings were '
'added after 1948.',
look='A full-height portico with columns on brick piers, a door with sidelights and a fanlight, angled bay windows on the ground '
'floor and a little balcony upstairs.',
accn='208 East Bankhead Street. Private: look from the sidewalk.',
links=[BIG],
brick='no',bcol='maybe',stars='2',conf='mixed'),

N('wilbanks-house-new-albany','Wilbanks House','New Albany','ms','house','standing',34.48848,-89.00365,'exact','view','walk','','c.1890',
'A two-story brick house of about 1890, enlarged about 1910, in an eclectic Italianate and late Victorian manner.',
look='Brick walls, decorated boards along the gables, arched heads over the windows and door, a bay window on the front wing and a '
'two-story porch with square columns.',
accn='416 East Main Street. Private: look from the street.',
links=[BIG],
brick='yes',stars='2'),

N('railroad-boarding-house-new-albany','Old railroad office and boarding house','New Albany','ms','house','standing',34.48873,-89.01222,'exact','view','drive','','c.1900',
'A small one-story house of about 1900 that the state’s records say was a railroad office and a boarding house for locomotive '
'engineers. It stood near the railroad roundhouse, and there may once have been a row of such houses.',
look='A side-gabled cottage with board-and-batten walls, four front bays and a full porch on square posts.',
accn='501 Gulf Street. Private: look from the street.',
links=[MD(2145891630),BIG],
brick='no',bcol='none',stars='2'),

N('new-albany-cemetery','New Albany Cemetery','New Albany','ms','burial','standing',34.48455,-89.00090,'site','view','walk','cemeteries','1845',
'The town’s old burying ground on East Bankhead Street, near Highway 15. Its earliest known death date is 1845, and there are several '
'more from the 1840s. The 2024 district form counts it in the district.',
look='Rows facing Bankhead Street, family plots edged with brick, stone or concrete and some with wrought iron fences, box tombs, '
'obelisks, a Woodmen of the World tree stone, and carved lambs, gates and pointing hands.',
accn='On East Bankhead Street near Highway 15, with narrow drives inside. Keep to the drives and paths.',
links=[BIG],
brick='?',stars='2'),

N('oak-grove-chapel-new-albany','Oak Grove Chapel','New Albany','ms','worship','standing',34.42367,-88.94675,'site','ask','drive','','1883 or 1939',
'A small white frame church with a steepled tower beside a burying ground off Highway 178 east of town, now a wedding chapel. The '
'state inventory lists it as a Black church and school, dated 1883. The Union County church trail says the church began in 1875, was '
'also the Oak Grove Elementary School, and that this, its second building, is of 1939.',
look='White weatherboard walls, a metal roof, the tower with its pointed spire over the door, a little cupola-topped outbuilding and '
'gravestones under big cedars. A 2014 survey photograph shows a plain white interior with wooden floors.',
accn='The state gives 1568 State Highway 178 East and the church trail 1558. It is a wedding venue on private ground: ask before going '
'in, and never during an event.',
links=[MD(38539),L('Union County Hallelujah Trail: Oak Grove Chapel','https://hallelujahtrail.org/project/oak-grove-chapel/')],
brick='no',bcol='none',stars='3',conf='mixed'),

N('old-tallahatchie-river-bridge-new-albany','Abandoned old Highway 15 bridge over the Tallahatchie','New Albany','ms','bridge','standing',34.50563,-88.99639,'exact','ask','walk','','1927',
'An abandoned steel truss bridge over the Tallahatchie River north of New Albany, on an old road that the state inventory calls Ripley '
'Road and a photographer calls old Highway 15. The inventory dates it 1927. It no longer carries a road; only a dirt farm track leads '
'to it.',
look='In an undated photograph, taken some years ago: a short steel truss span on tall concrete piers above the muddy river, with a '
'long approach on a trestle of dark timbers. Aerial pictures up to September 2025 still show the bridge across the water.',
accn='Reached only by farm tracks across private fields; ask the landowner first. It is old and abandoned and its condition is not '
'known: do not walk out on it.',
links=[MD(20844),BIG],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
'downtown-new-albany':'Bankhead Street at the railroad crossing, the middle of the business district.',
'merchants-farmers-bank-new-albany':'The state inventory point, on the corner building at Bankhead and Railroad Avenue.',
'old-post-office-new-albany':'The state inventory point, on the building on the aerial.',
'old-city-hall-new-albany':'The state inventory point, on the building on the aerial.',
'old-union-county-jail-new-albany':'The state inventory point, on the small building south of the courthouse.',
'masonic-temple-new-albany':'The state inventory point, on the building on West Bankhead Street.',
'henderson-building-new-albany':'The state inventory point, on the building at East Bankhead and Railroad Avenue.',
'cotton-row-new-albany':'The state inventory point for 117 East Bankhead, one of the row.',
'coca-cola-bottling-plant-new-albany':'The state inventory point, on the plant beside the railroad.',
'schwabe-shirt-factory-new-albany':'An address lookup of 300 Highland Street, which falls on the long factory building on the aerial.',
'cleveland-street-arp-church-new-albany':'The state inventory point, on the church on the aerial.',
'halls-chapel-cme-new-albany':'The state inventory point, on the church on the aerial.',
'first-methodist-church-new-albany':'The state inventory point, on the old sanctuary.',
'first-baptist-church-new-albany':'The state inventory point, on the church at East Bankhead Street.',
'bratton-tate-house-new-albany':'An address lookup of 102 East Main Street, on a red-roofed house on the aerial.',
'bankhead-street-old-house-new-albany':'An address lookup of 208 East Bankhead Street, on the house on the aerial.',
'wilbanks-house-new-albany':'An address lookup of 416 East Main Street, on the house among trees on the aerial.',
'railroad-boarding-house-new-albany':'An address lookup of 501 Gulf Street, on the small house on the aerial.',
'new-albany-cemetery':'The state inventory point for the cemetery.',
'oak-grove-chapel-new-albany':'Read from the September 2025 aerial: the white church south of the state inventory point, beside the graves.',
'old-tallahatchie-river-bridge-new-albany':'The state inventory point, on the bridge deck seen on the September 2025 aerial.',
}
