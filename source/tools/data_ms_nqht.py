#!/usr/bin/env python3
# Itawamba County, Mississippi (Fulton, Mantachie, Tremont and the country), batch ms_nqht, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and photographs), the Itawamba
# Historical Society's site and its Itawamba History Review, the Itawamba Connections blog, the Historical Marker Database
# (marker texts and photographs), Mississippi Catholic, BridgeLookup, the Office of State Aid Road Construction's list of
# closed bridges and the National Park Service. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def IH(t,p): return L('Itawamba History Review: '+t,'https://itawambahistory.blogspot.com/'+p)

BATCH={'key':'ms_nqht','label':'Mississippi: Itawamba County','added':'2026-12-27 11:35'}

PLACES=[
N('aeolian-grove-fulton','Aeolian Grove (Orr House)','Fulton','ms','house','standing',34.27093,-88.40640,'exact','view','walk','','c.1836',
'One of the oldest houses in Fulton, built about 1836 of hand-hewn heart pine. An 1887 remodelling added the second floor, a kitchen '
'joined by a breezeway and its late Victorian character. The state historical marker says John Tannehill bought it in 1844; the state '
'record for another house says the merchant Pleasant Cates built Aeolian Grove and gave it to his daughter.',
look='A white two-story house with a double porch trimmed in cut-out woodwork, a corner tower with a pointed roof and an iron fence '
'along the front.',
accn='203 East Owens Street, Fulton, near the end of a dead-end street. A private home: look from the street only.',
links=[HM(102620,'Aeolian Grove'),MD(2699),MD(2145882928,'State inventory record for The Cedars')],
conf='mixed',brick='no',stars='3'),

N('the-cedars-cates-gaither-house-fulton','The Cedars (Cates-Gaither House)','Fulton','ms','house','standing',34.27311,-88.40634,'exact','view','walk','','c.1859',
'A planter\'s cottage built about 1859 by Pleasant Cates, a ship builder and merchant who also ran a cotton gin on the property. After an '
'ice storm about 1951 damaged the roof it was remodelled in a plain bungalow manner, though the windows, the double front door and much '
'of the inside are still from before the Civil War. It was made a Mississippi Landmark in 2011 and moved 110 feet west in 2012.',
look='A one-story white cottage with a full-width porch, a red brick chimney at each end and a double-leaf front door. The heavy frame '
'has its original pegged joints. Named for a line of cedars on the old site.',
accn='211 East Main Street, Fulton. Its owner and present use were not checked: look from the sidewalk.',
links=[HM(96773,'The Cedars'),MD(2145882928)],
brick='some',bcol='red',stars='2'),

N('zereda-greene-house-fulton','Zereda Greene House (Maupin House)','Fulton','ms','house','standing',34.27585,-88.40924,'exact','view','walk','','c.1849',
'The front part of this house was being built about 1849 for Robert Maupin, a Fulton lawyer, and his wife Louisa, who ran the Fulton '
'Female Academy; girls at the school were walked over to watch it go up. Zereda Greene, the county\'s newspaper historian, moved in as a '
'child in 1901 and lived there until she died in 1989.',
look='A white house with a red metal roof, a full front porch and, in a 2008 photograph, a picket fence.',
accn='At the corner of East Hill and North Cummings streets, Fulton. A private home: look from the street only.',
links=[IH('Miss Zereda\'s House in Fulton','2008/02/miss-zeredas-house-in-fulton.html')],
brick='?',stars='2'),

N('old-fulton-grammar-school','Old Fulton Grammar School','Fulton','ms','school','standing',34.26783,-88.40964,'exact','view','walk','','1939–1940',
'A nineteen-room brick grammar school with a 550-seat auditorium, designed by J. B. Lawson and built with federal work-relief money; the '
'state marker names the Work Projects Administration and the state inventory the Public Works Administration. It opened in 1940, closed '
'in 1999 and was restored by townspeople, who held an open house in February 2010. It is a Mississippi Landmark.',
look='A long one-story red brick school with a hipped roof, a gabled white-framed doorway and banks of tall many-paned windows. The '
'restoration kept the original wood floors.',
accn='603 South Cummings Street, Fulton. Look from the street; whether and when the building can be entered was not checked.',
links=[HM(102622,'Fulton Grammar School'),MD(33803),L('Itawamba Connections: Fulton Grammar School','https://itawambaconnections.blogspot.com/2010/02/fulton-grammar-school.html')],
arch='J. B. Lawson',archw='Mississippi Department of Archives and History marker: designed by architect J.B. Lawson',
brick='yes',bcol='red',stars='2'),

N('old-fulton-methodist-church','Old Fulton Methodist Church (Christ the King)','Fulton','ms','worship','standing',34.27367,-88.40699,'exact','view','walk','','1930',
'A church has stood on this corner since 1878, when Malachi Cummings put up a one-room frame church that every denomination in Fulton '
'shared; he deeded it to the Methodists in 1880. They replaced it in 1930 with this two-story brick building and used it until the '
'1960s. The Catholic diocese bought it and dedicated it as Christ the King on October 27, 1968.',
look='A red brick church with a pedimented porch carried on white columns with curled (Ionic) capitals. Inside not checked.',
accn='100 East Main Street, Fulton. A church building: look from the sidewalk. Mass times were not found on a page of the parish or '
'diocese.',
links=[HM(102621,'Early Church Site'),L('Mississippi Catholic: State honors church with ecumenical history','https://www.mississippicatholic.com/?p=3080')],
brick='yes',bcol='red',stars='2',hours='?'),

N('itawamba-christian-church-fulton','Itawamba Christian Church (old Baptist church)','Fulton','ms','worship','standing',34.27274,-88.40980,'exact','view','walk','','',
'This was built as Fulton\'s Baptist church, a large wooden building that was encased in brick about 1939. It now belongs to the Itawamba '
'Christian Church. The historical society calls it one of the tallest buildings downtown.',
look='Twelve large stained glass windows light the sanctuary; the society\'s 2008 photographs show round-headed lights with coloured '
'medallions. Whether visitors may go in outside services was not checked.',
accn='West Wiygul Street, a block off the square in Fulton. A church in use: look from the street.',
links=[IH('Sanctuary windows in historic church building','2008/07/sanctuary-windows-in-historic-church.html')],
brick='?',stars='2',hours='?'),

N('a-j-mattox-building-fulton','A. J. Mattox Building','Fulton','ms','shop','standing',34.27367,-88.40830,'exact','view','walk','','1929',
'A general merchandise store of the 1920s on the Fulton square; the state inventory dates it 1929. Later, as Whitesides, it sold '
'everything from garden seed and overalls to shoes. In 2007 a gift shop opened in it.',
look='The old storefront, with the name A. J. MATTOX across the top in a 2007 photograph and show windows on a red brick base. The '
'historical society noted its oiled wooden floors inside. A block along, at Main and South Gaither streets, the brick Gaither Building '
'stands on a lot that has held a store since the 1840s.',
accn='210 West Main Street, Fulton. A storefront on a public street; what business is in it now was not checked.',
links=[MD(2698),IH('Old Fulton town square retail building hosts new business','2007/11/old-fulton-town-square-retail-building.html'),
IH('Another historic town square building gets new lease on life','2008/02/another-historic-town-square-building.html')],
brick='some',bcol='red',stars='2'),

N('bonds-house-museum-mantachie','Historic Bonds House Museum','Mantachie','ms','house','standing',34.32550,-88.49176,'exact','open','drive','','c.1895',
'A farmhouse built about 1895 by James Andrew Bonds, Mantachie merchant and postmaster, as a dogtrot: two halves with an open hall '
'between them for the breeze. The hall was closed in during the 1920s. The Itawamba Historical Society saved it and runs it as the '
'county\'s history museum.',
look='A plain white frame farmhouse with a brick chimney, rooms of county archives and objects from the early 1800s to the 1900s, and '
'native plants in the grounds above Tishtontee Creek.',
accn='Corner of Church Street and Museum Drive, Mantachie, beside the society\'s George Poteet History Center. Free. The hours are from a '
'2009 society post, so ask the society before a long drive.',
links=[L('Itawamba Historical Society: Historic Bonds House Museum','https://www.itawambahistory.org/bondshouse.html'),
IH('A tour of the society\'s facilities in Mantachie','2009/09/tour-of-itawamba-historical-society.html')],
brick='some',bcol='red',stars='3',hours='Tuesday to Friday 10 a.m. to 3 p.m. (as posted in 2009)'),

N('walker-levee-bridge-mantachie','Walker Levee Bridge','Mantachie','ms','bridge','standing',34.42659,-88.42129,'exact','public','drive','','1923',
'A one-lane iron bridge over the old channel of the Tombigbee River, put up in 1923 in place of a wooden one and named for the Walker '
'family, who held thousands of acres of bottom land west of the river before the Civil War. A bridge inventory drawn from federal '
'inspections instead gives 1920, with a reconstruction in 2013.',
look='A 2007 photograph shows a tall iron truss with latticed bracing overhead and a gravel road running through it. Aerial pictures '
'of 2018 and 2021 still show the shadow of an overhead frame; how much is original after the 2013 work was not checked.',
accn='On Boat Ramp Road, north-east of Mantachie, on the way to a boat ramp on the Tennessee-Tombigbee Waterway. A county road (the bridge inventory lists the county as owner), one '
'lane on the bridge; obey any weight limit posted. The bottom floods after heavy rain.',
links=[IH('Walker Bridge, an old bridge spanning the Tombigbee River','2007/05/walker-bridge-old-bridge-spanning.html'),
MD(2145889141),L('BridgeLookup: Boat Ramp Road over Old Tombigbee River','https://bridgelookup.com/bridge/283831')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('ironwood-bluff-bridge','Ironwood Bluff Bridge','Fulton','ms','bridge','standing',34.12691,-88.39848,'exact','view','drive','','1922',
'An iron truss bridge over the Old Tombigbee River, built by the Vincennes Bridge Company of Indiana for $11,640 under a contract let in '
'October 1921; it was the only bidder. Ironwood Bluff had been a river landing before there were good roads. People drove across it for '
'decades, though the waterway later cut the road just south of it.',
look='A long one-lane through truss over brown water, with shorter approach spans. It was photographed for the Historic American '
'Engineering Record in 1978.',
accn='Ironwood Bluff Road, north of Smithville. The county\'s list of closed bridges includes it: do not drive or walk onto it. Look from '
'the road end on the north side. Who owns the land on the river banks was not checked.',
links=[L('Itawamba Connections: Ironwood Bluff Bridge','https://itawambaconnections.blogspot.com/2009/04/ironwood-bluff-bridge.html'),
MD(102492),L('Office of State Aid Road Construction: closed bridges, Itawamba County','https://www.osarc.ms.gov/Docs/data/29/ITAWAMBA_C.HTM')],
builder='Vincennes Bridge Company',archw='Itawamba Connections, April 2009: the Vincennes Bridge Company of Indiana was the lowest and only bidder',
brick='no',bcol='none',stars='3'),

N('old-bankhead-concrete-highway-fulton','Old Bankhead Highway concrete lane','Fulton','ms','curio','traces',34.24973,-88.47800,'site','view','drive','','1916–1923',
'The Bankhead Highway, begun in 1916, was one of the first roads across the country, from Washington to San Diego. Its narrow concrete '
'lane reached Fulton in 1923 and became U.S. 78 in 1926; a newer highway replaced it in the 1930s. Stretches of the old lane are still '
'in the county, some in use and some abandoned.',
look='A lane barely one car wide running straight across the Mantachie Creek bottom. The society\'s 2008 photograph shows old concrete '
'under the trees hereabouts; what the surface of this stretch is like today was not checked.',
accn='Bankhead Road Southwest, east of Wood Road, west of Fulton. It is mapped as a public road; heed any sign, and leave the fields on '
'both sides alone.',
links=[IH('The old Bankhead National Highway built through Itawamba County','2007/06/old-bankhead-national-highway-built.html'),
IH('The old Bankhead concrete highway','2008/12/old-bankhead-concrete-highway.html'),HM(123260,'Bankhead Highway')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('carolina-consolidated-school','Old Carolina Consolidated School','Nettleton','ms','school','standing',34.11805,-88.48311,'exact','view','drive','','1935',
'A one-story brick school built in 1935 on one of the state\'s standard plans for consolidated country schools. Carolina was settled in '
'the 1830s by families from the Newberry District of South Carolina. By 2007 the old school was the community center.',
look='A broad one-story brick building among the trees. Which parts are original was not checked.',
accn='Carolina community, south-western Itawamba County. A community building: look from the road unless there is a public event.',
links=[MD(33810),IH('Carolina Community Heritage Day','2007/09/carolina-community-heritage-day-this.html')],
brick='?',stars='2'),

N('old-oakland-school-tremont','Old Oakland School','Tremont','ms','school','standing',34.28566,-88.23526,'site','view','drive','','1930',
'A one-story wooden country school built in 1930 where the Oakland Normal Institute had been. That private academy, run by G. A. and '
'J. T. Holley from the 1880s until about 1904, taught Latin and business to young people far from any college. The 1930 school is a '
'Mississippi Landmark.',
look='Aerial pictures show a rusty metal roof among the trees. Its condition was not checked.',
accn='119 Oakland School Road, west of Highway 23 north of Tremont. Its owner was not checked: look from the road and do not go onto the '
'property.',
links=[MD(14644),HM(117204,'Oakland Normal Institute')],
brick='no',stars='2'),

N('old-banner-school-tremont','Old Banner School','Tremont','ms','school','standing',34.41316,-88.19223,'site','view','drive','','1930',
'The brick school of the Banner community in the far north-east corner of the county, built in 1930.',
look='A 2008 society photograph shows its brick south wall with tall many-paned wooden windows. A hipped-roofed building stands there in '
'2025 aerial pictures; how it looks from the ground now was not checked.',
accn='East side of Highway 23, south-west of Red Bay, Alabama. Its owner and use were not checked: look from the highway.',
links=[MD(33795),IH('The old Banner schoolhouse','2008/05/old-banner-schoolhouse.html')],
brick='?',stars='2'),

N('pharr-mounds-natchez-trace','Pharr Mounds','Kirkville','ms','landmark','traces',34.46610,-88.41610,'site','public','walk','','1st century',
'Eight dome-shaped burial and ceremonial mounds spread over 90 acres, built about 1,800 to 2,000 years ago near a sizable village. It '
'was one of the largest sites of its age in the region, and copper, mica, greenstone and shell reached it from as far off as the Great '
'Lakes. The Chickasaw hold it sacred. The National Park Service looks after it.',
look='Low rounded mounds in open fields beside the parkway.',
accn='Natchez Trace Parkway, milepost 286.7, with parking, a picnic shelter and restrooms. A Park Service map marks the mound fields as '
'closed, and the mounds as closed to hiking and climbing: see them from the pull-off. A sacred American Indian site.',
links=[L('National Park Service: Pharr Mounds','https://www.nps.gov/places/pharr-mounds.htm'),
L('National Park Service map of the closed area','https://commons.wikimedia.org/wiki/File:Closed_area_Pharr_Mounds_milepost_286.7_(18276092-cca1-4fc3-92c3-d50c96283786).jpg')],
th=[34.47109,-88.42027],thn='Pharr Mounds lot, milepost 286.7',
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
'aeolian-grove-fulton':'The house south of the marker on East Owens Street, on an aerial picture of 2025.',
'the-cedars-cates-gaither-house-fulton':'The house on the state inventory point, on aerial pictures of 2021 to 2025.',
'zereda-greene-house-fulton':'The red-roofed house at the corner of Hill and North Cummings streets, on a 2025 aerial picture.',
'old-fulton-grammar-school':'The school building on the state inventory point, on a 2025 aerial picture.',
'old-fulton-methodist-church':'OpenStreetMap\'s point for Christ the King Church.',
'itawamba-christian-church-fulton':'The geocoder\'s point for the Itawamba Christian Church.',
'a-j-mattox-building-fulton':'The state inventory point, on a storefront on a 2025 aerial picture.',
'bonds-house-museum-mantachie':'The museum\'s point in the geocoder, on the metal-roofed farmhouse in a 2025 aerial picture; the state inventory point falls in a lawn 180 m north.',
'walker-levee-bridge-mantachie':'The bridge on a 2025 aerial picture; a bridge inventory gives the same spot.',
'ironwood-bluff-bridge':'The middle of the truss on a 2025 aerial picture.',
'old-bankhead-concrete-highway-fulton':'On the narrow lane east of Wood Road, on a 2025 aerial picture.',
'carolina-consolidated-school':'The state inventory point, on the school building.',
'old-oakland-school-tremont':'The rusty roof just east of the state inventory point, on aerial pictures of 2020 to 2025.',
'old-banner-school-tremont':'The hipped-roofed building by the state inventory point, on aerial pictures of 2020 to 2025.',
'pharr-mounds-natchez-trace':'The National Register list\'s point for the mound group.',
}
