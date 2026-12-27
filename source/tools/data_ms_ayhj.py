#!/usr/bin/env python3
# Copiah County, Mississippi (Hazlehurst, Crystal Springs, Wesson and the country between), batch ms_ayhj, December 27,
# 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages), its
# National Register forms for single buildings and bridges and for the Hazlehurst and Crystal Springs districts,
# HistoricBridges, the Historical Marker Database, the Wesson News and the county's tourism page. Every pin was looked
# at on a USDA aerial of July or September 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
HD=DIST(33,'Hazlehurst Historic District')
CD=DIST(15,'Crystal Springs Historic District')

BATCH={'key':'ms_ayhj','label':'Mississippi: Copiah County','added':'2026-12-27 04:45'}

PLACES=[
N('old-gatesville-bridge','Old Gatesville Bridge','Crystal Springs','ms','bridge','standing',31.99631,-90.22396,'exact','view','drive','','1908',
'An iron truss bridge left standing over the Pearl River after its road moved. The state bridge survey of 1988 read its '
'builder off the bridge plaque: the Converse Bridge Company of Chattanooga, 1908. A new bridge just north replaced it '
'between 1996 and 2004. The river here is the line between Copiah and Simpson counties.',
look='A tall Pennsylvania through truss 258 feet long, joined with big pins, and beside it a short riveted pony truss of 60 '
'feet, on round metal piers filled with concrete. It stands just south of the new bridge on Gatesville Road.',
accn='Bypassed and abandoned: look from the ends by the road and do not walk out onto it. HistoricBridges, which documented '
'it in 2019, says the western approach spans are gone. The survey of 1988 gives the two counties as owners.',
links=[MD(5624),PROP(5624),
L('HistoricBridges: Gatesville Bridge','https://historicbridges.org/bridges/browser/?bridgebrowser=mississippi/gatesvillebridge/'),W('Gatesville Bridge')],
builder='Converse Bridge Company',archw='The state bridge survey (1988) gives the builder from the plaque on the bridge.',
brick='no',stars='4'),

N('old-wesson-public-school','Old Wesson Public School','Wesson','ms','school','standing',31.70251,-90.38950,'exact','view','walk','','1889–1893',
'The first brick school of a cotton mill town. It opened in 1889, burned in December 1890 and was rebuilt by 1893, and the '
'last class left about 1960. It later served as the Oswalt Youth and Community Center. The National Register form (1979) says '
'it is locally believed that the architect of Wesson\'s great mills drew it, and that the mill gave the land. A local news '
'story of January 2024 says the building had not been used since the pandemic.',
look='Two three-story brick towers with round-headed windows hold a two-story middle of eleven bays, fronted by a double '
'porch with white posts and brackets. The cornerstone tells of the fire.',
accn='At the end of the street, among houses. The form of 1979 gives the Town of Wesson as owner. Look from outside; no '
'visiting times were found.',
links=[MD(6033),PROP(6033),
L('Historical Marker Database: Old Wesson Public School','https://www.hmdb.org/m.asp?m=122520'),
L('Wesson News: Old Wesson School (2024)','https://www.wessonnews.com/post/old-wesson-school-lifelong-champions-fight-to-preserve-historic-landmark')],
stone='erected 1889; destroyed by fire 1890; rebuilt 1893',
stonew='The National Register form and the state marker quote the cornerstone so; the state record page quotes it with 1880.',
brick='yes',bcol='red',stars='4'),

N('copiah-county-courthouse','Copiah County Courthouse','Hazlehurst','ms','gov','standing',31.86010,-90.39719,'exact','view','walk','','1902–1903',
'The county courthouse, built in 1902 and 1903 to the plans of James Riely Gordon, an architect known for courthouses, many '
'of them in Texas. The first dome was taken off before 1941 and a truncated one stands in its place. A wing was added at each '
'end about 1960.',
look='Tan brick two to two and a half stories high, a gable front on four tall columns, and two entrances set in curved '
'niches with round two-story porches, "Copiah" spelled out over the doors. The picture here is an old postcard that shows the '
'first dome.',
accn='100 Caldwell Drive, in the middle of its square. A working county building: look from the street, or go in on county business.',
links=[MD(5658),HD,L('Copiah County: tourism','https://www.copiahcountyms.gov/departments/tourism/')],
arch='James Riely Gordon',archw='The state inventory record and the district form name him.',
brick='no',bcol='buff',stars='3'),

N('mississippi-mills-packing-house-wesson','Mississippi Mills Packing and Shipping Rooms','Wesson','ms','mill','standing',31.70143,-90.39733,'exact','view','walk','','c.1875',
'The one building left of the Mississippi Mills, the cotton mill that made Wesson. The complex closed in 1910. This was '
'where its goods were packed and sent off; it has since held the Milltown Mall and flea market.',
look='Two stories of brick with a corbelled cornice and a parapet with piers and a curved raised middle. The National '
'Register form calls the northeast side, on Factory Street, apparently the first front: six bays between brick piers, with '
'arched openings.',
accn='2058 U.S. Highway 51. Private property: look from the sidewalk. Whether the market is open now was not checked.',
links=[MD(6037),PROP(6037),W('Mississippi Mills Packing and Shipping Rooms'),
L('Wesson News: Old Wesson School (2024), which mentions the flea market','https://www.wessonnews.com/post/old-wesson-school-lifelong-champions-fight-to-preserve-historic-landmark')],
brick='?',stars='3'),

N('bayou-pierre-bridge-carpenter','Bayou Pierre Bridge','Carpenter','ms','bridge','standing',32.00273,-90.68973,'exact','view','drive','','c.1900–1920',
'A steel truss bridge that has been moved once and bypassed since. The National Register form says it was built about 1900 to '
'1920 and brought here in 1940 to carry Highway 18 over Bayou Pierre. It is a two-lane Pratt through truss, a kind the form '
'called very rare by then.',
look='One span 180 feet long and 24 wide on poured concrete piers, beside the newer highway bridge.',
accn='Highway 18, about two miles west of Carpenter. Look from the roadside. The old span is bypassed; whether it is safe or '
'allowed to walk on was not checked.',
links=[MD(6010),PROP(6010)],
brick='no',stars='3'),

N('tabernacle-methodist-church-copiah','Tabernacle Methodist Church','Hazlehurst','ms','worship','standing',31.91062,-90.47137,'exact','view','drive','','1857',
'A country church of 1857, one of only two from before the Civil War that the state knew of in the county in 1996. It stands '
'in a clearing in heavy woods with a small cemetery behind.',
look='A plain weatherboard front with two doors, each under a wide eight-light transom, nine-over-nine windows down the sides '
'and a metal roof, on blocks of sandstone. The form says the old pews, altar and altar rail are inside.',
accn='On Dentville Road, 4.6 miles north of Highway 28. Church property: look from the road, and ask before going further.',
links=[MD(5994),PROP(5994)],
brick='no',stars='3'),

N('pleasant-valley-methodist-church-copiah','Pleasant Valley Methodist Church','Hazlehurst','ms','worship','standing',31.76074,-90.55377,'exact','view','drive','','c.1840',
'A wooden church built about 1840 to 1845, in a wooded valley. A revival here in October 1849 is said to have run 25 days and '
'nights. Major Reuben W. Millsaps, for whom Millsaps College is named, had his early religious training in it. A slave '
'gallery across the back wall was taken out early in the last century.',
look='Two front doors under four-light transoms, tall nine-over-nine windows with louvred blinds, a slate roof, a small '
'many-sided apse added at the back, and the old sandstone piers. Big oaks stand round it, with the cemetery behind.',
accn='On Pleasant Valley Road near Bowerton. Church property: look from the road, and ask before going further.',
links=[MD(6008),PROP(6008)],
brick='no',stars='3'),

N('wesson-presbyterian-church','Wesson Presbyterian Church','Wesson','ms','worship','standing',31.698794,-90.397219,'exact','view','walk','','1877–1879',
'A wooden Gothic church built in 1877 beside the railroad and dedicated on October 29, 1879. The National Register form (2015) '
'calls it the only church building left from the days of the Mississippi Mills, when the town held 4,000 people.',
look='A buttressed square tower in the middle of the front, with an arched window and an eight-sided spire, clapboard walls '
'and pointed windows, filled with pink stained glass since the 1970s.',
accn='1020 Railroad Avenue East, at Collier Street. Look from the street.',
links=[MD(6035),PROP(6035)],
brick='no',stars='3'),

N('st-stephens-episcopal-church-hazlehurst','St. Stephen\'s Episcopal Church','Hazlehurst','ms','worship','standing',31.85985,-90.39921,'exact','view','walk','','1872',
'A small Carpenter Gothic church of 1872. It has since been given vinyl siding and a front entrance vestibule.',
look='A gable-front church with a stepped gable over the doors, a wooden cross high on the front, and pointed stained-glass '
'windows down the sides.',
accn='214 Downing Street. Look from the street.',
links=[MD(5692),HD],
brick='no',stars='2'),

N('cook-house-hazlehurst','Edwin Gray Cook House','Hazlehurst','ms','house','standing',31.857987,-90.397216,'exact','view','walk','','1866',
'A raised Greek Revival cottage put up in 1866, in the hard years just after the war, for Edwin Gray Cook, who had moved from '
'Vicksburg. The National Register form says it is reputed to be the only Greek Revival cottage in town.',
look='A tall wooden house over a brick ground story, a small pillared portico with a pediment at the head of eight steps, and '
'two chimneys with corbelled tops. The ground story bricks were made by hand.',
accn='222 South Extension Street. A private home: look from the sidewalk.',
links=[MD(5706),PROP(5706),HD],
brick='no',bcol='painted',stars='3'),

N('first-united-methodist-church-hazlehurst','First United Methodist Church of Hazlehurst','Hazlehurst','ms','worship','standing',31.86151,-90.39645,'exact','view','walk','','1928',
'The town\'s Methodist church of 1928, which the district form counts, with First Baptist, as one of the two most monumental '
'church buildings in the old town.',
look='Variegated brick in a free Gothic style: two three-story towers with pyramid roofs, three pointed doorways between '
'them, a great stained-glass window above, a carved German cross in the gable and flying buttresses down the sides.',
accn='127 Caldwell Drive, across from the courthouse square. Look from the street.',
links=[MD(5665),HD],
brick='some',bcol='mixed',stars='3'),

N('crystal-springs-consolidated-school','Crystal Springs Consolidated School','Crystal Springs','ms','school','standing',31.983885,-90.351925,'exact','view','walk','','1928',
'A huge school of 1928 with 88 rooms, built to take 1,500 pupils from 115 square miles of country. The district form passes on '
'the claim of the time that it was the largest consolidated school in the world.',
look='Three stories of brick on a T-shaped plan in the Collegiate Gothic manner: a stepped parapet set with urns, a terra '
'cotta balustrade pierced with four-lobed openings, diamond patterns in the end walls and three arched doors up a flight.',
accn='201 Newton Street. Look from the street. What the building is used for now was not checked.',
links=[MD(5551),CD],
arch='C.H. Lindsley',builder='Key Langston Construction Company',
archw='The Crystal Springs district form names C.H. Lindsley as architect and Key Langston Construction Co. as general contractors.',
brick='?',stars='3'),

N('crystal-springs-post-office','Crystal Springs Post Office and tomato mural','Crystal Springs','ms','post','standing',31.986166,-90.357034,'exact','open','walk','','1940–1941',
'A post office of 1940 and 1941 with a New Deal mural inside: "Harvest" by Henry La Cagnina, put up in 1943, showing farm '
'workers picking and packing tomatoes for shipment, the town\'s great trade.',
look='A one-story brick Colonial Revival front with a door between slender columns, a cast-stone eagle above it in an arched '
'panel, and many-paned windows. The mural is inside.',
accn='301 East Marion Street. A working post office: see the mural from the lobby in opening hours.',
hours='?',
links=[MD(5502),CD],
arch='Louis A. Simon',archw='The state record: designed and built under Louis A. Simon, Supervising Architect.',
brick='yes',bcol='red',stars='3'),

N('copley-house-crystal-springs','George W. Copley House','Crystal Springs','ms','house','standing',31.985751,-90.363103,'exact','view','walk','','1886',
'A Queen Anne house put up in 1886 by local builders George W. Didlake and John Didlake for George W. Copley, a banker.',
look='An eight-sided corner tower two stories high with a steep pointed roof, and a porch that wraps the house, hung with '
'spindlework and brackets, all on a high brick foundation.',
accn='210 Copley Street. A private home: look from the street.',
links=[MD(5598),PROP(5598)],
builder='George W. Didlake; John Didlake',archw='The state inventory record names them as the local builders.',
brick='some',stars='3'),

N('truck-growers-association-building','Truck Growers Association Building','Crystal Springs','ms','shop','standing',31.986027,-90.358306,'site','view','walk','','1915',
'Put up in 1915 by the growers who shipped the town\'s vegetables, with their lodge hall upstairs. By 1922 the association '
'was handling about a fifth of all the vegetable business out of Crystal Springs.',
look='Two stories of brick under a metal cornice with little brackets, paired windows in low arches upstairs and panels of '
'stepped brickwork round them. Its one-story warehouse of the same year stands beside it.',
accn='216-220 East Railroad Avenue. Look from the street.',
links=[MD(5561),CD],
brick='?',stars='2'),

N('old-crystal-springs-hotel','Old Crystal Springs Hotel','Crystal Springs','ms','hotel','standing',31.987816,-90.358752,'exact','view','walk','','c.1860–c.1930',
'A railroad-side hotel with a muddled past. Local people say it was built before the Civil War as the Wolf Hotel; the state '
'gives about 1860. Old fire insurance maps show it empty below, then a dwelling, then in 1925 marked "ruins". By 1930 it had '
'been remodelled as the Crystal Springs Hotel.',
look='Two stories of brick with arched openings, a hip roof with little gables, and a two-story porch on brick pedestals '
'across the front.',
accn='100-102 West Railroad Avenue South. Look from the street. What it is used for now was not checked.',
links=[MD(5583),CD],
brick='?',stars='2'),

N('garland-packing-shed-crystal-springs','Old Garland Packing Shed','Crystal Springs','ms','industry','standing',31.985818,-90.359449,'exact','view','walk','','c.1935',
'The last of the big tomato and vegetable packing sheds. Crystal Springs had twelve large central sheds in 1937; the district '
'form (1997) found only this one left.',
look='A long shed beside the railroad with corrugated metal walls and roof, rafter ends showing under the eaves and louvred '
'vents in the gables, and big double carriage doors at the south end.',
accn='203-205 West Railroad Avenue South. Private property: look from the street.',
links=[MD(5587),CD],
brick='no',stars='2'),

N('pearl-river-bridge-georgetown','Pearl River Bridge at Georgetown','Georgetown','ms','bridge','standing',31.875287,-90.138180,'exact','view','drive','','1940',
'The Highway 28 bridge of 1940, designed by the Nashville Bridge Company for the state highway department and put up by the '
'contractor E.W. Hable. The National Register listed it in 2005 as one of the most intact cantilevered truss bridges left in '
'Mississippi.',
look='A steel through truss of three spans, 550 feet in all, with a steel grid deck, high over the Pearl River.',
accn='A highway bridge in use: see it while driving across or from the road\'s ends. There is no place to walk on it that was '
'found.',
links=[MD(5642),PROP(5642)],
arch='Nashville Bridge Company',builder='E.W. Hable',archw='The National Register form and the state record.',
brick='no',stars='2'),

N('carpenter-methodist-church-ms','Carpenter United Methodist Church','Carpenter','ms','worship','standing',32.03703,-90.68158,'exact','view','drive','','1901–1902',
'A wooden Gothic church built by Will A. Price, who ran a cotton gin, a box factory and a sawmill at Carpenter and is said to '
'have saved his best lumber for it. It was dedicated on July 11, 1902.',
look='A corner tower with a louvred belfry and an eight-sided spire, pointed doors and windows with coloured glass, a round '
'window in the tower, and brick piers under it all.',
accn='On Hurricane Road, 1.7 miles north of Highway 18. Church property: look from the road.',
links=[MD(6014),PROP(6014)],
builder='Will A. Price',archw='The National Register form names him as builder.',
brick='no',stars='3'),

N('alford-little-house','Alford-Little House','Georgetown','ms','house','standing',31.793298,-90.146013,'exact','view','drive','','c.1875',
'A country house that began as a dogtrot, two halves with an open passage between, and was enlarged and remade in the 1870s for '
'Dr. James T. Alford, a physician and merchant of the little community of Rockport.',
look='A low gabled house with a porch tucked under the front slope of the roof, on bracketed posts joined by an unusual '
'jigsawn railing, and brick chimneys, one of which steps away from the wall at the attic.',
accn='Near Rockport, west of the Pearl River. A private home: look only from the road, and how much shows from there was not '
'checked.',
links=[MD(5646),PROP(5646)],
brick='some',stars='2'),
]

PIN_NOTES={
'old-gatesville-bridge':'On the old truss, seen standing on the aerial of September 2025 just south of the new bridge.',
'old-wesson-public-school':'On the school roof seen on the aerial of September 2025.',
'copiah-county-courthouse':'On the courthouse roof seen on the aerial of September 2025.',
'mississippi-mills-packing-house-wesson':'On the roof of the building seen on the aerial of September 2025.',
'bayou-pierre-bridge-carpenter':'On the old truss, seen on the aerial of July 2025 beside the new bridge.',
'tabernacle-methodist-church-copiah':'The state point lay in the trees; moved about 25 m to the church roof seen on the aerial of September 2025.',
'pleasant-valley-methodist-church-copiah':'The state inventory point; on the aerial of July 2025 it lies on the church, with the cemetery beside it.',
'wesson-presbyterian-church':'The state inventory point; on the aerial of September 2025 it lies on the church.',
'st-stephens-episcopal-church-hazlehurst':'The state point lay on a lawn; moved to the gabled building seen about 20 m south on the aerial of September 2025.',
'cook-house-hazlehurst':'The state inventory point; on the aerial of September 2025 it lies on the house.',
'first-united-methodist-church-hazlehurst':'The pin is on the church roof seen on the aerial of September 2025.',
'crystal-springs-consolidated-school':'The state inventory point; on the aerial of September 2025 it lies on the school roof.',
'crystal-springs-post-office':'The state inventory point; on the aerial of September 2025 it lies on the building.',
'copley-house-crystal-springs':'The state inventory point; on the aerial of September 2025 it lies on the house.',
'truck-growers-association-building':'The state inventory point, in a row of joined buildings off East Railroad Avenue; which roof in the row is this one was not settled.',
'old-crystal-springs-hotel':'The state inventory point; on the aerial of September 2025 it lies on the building.',
'garland-packing-shed-crystal-springs':'The state inventory point; on the aerial of September 2025 it lies on the long shed by the tracks.',
'pearl-river-bridge-georgetown':'On the truss seen on the aerial of September 2025.',
'carpenter-methodist-church-ms':'Moved about 15 m from the state point to the church roof seen on the aerial of July 2025.',
'alford-little-house':'The state inventory point; on the aerial of September 2025 it lies on the house.',
}
