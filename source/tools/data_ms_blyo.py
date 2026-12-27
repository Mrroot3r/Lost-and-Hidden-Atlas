# December 27, 2026: Clarke County, Mississippi (batch ms_blyo), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and some of their photographs, the
# National Register forms (bridges, houses, churches, the depot-era store) and the East Enterprise and Stonewall district
# forms, the Stonewall Cotton Mill history page, one historical marker page (HMdb), the James Madison University
# lynching-marker page, a published excerpt from Jason Morgan Ward's book, a 2025 Meridian Star story on Clarkco State
# Park, OpenStreetMap's roads, and 2021 and 2025 aerial pictures. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def FORM(n): return L('National Register nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def DIST(t,n): return L(t+' historic district nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
MILL=L('Stonewall Cotton Mill, 1868–2002 (Narvell Strickland)','https://stonewallcottonmill.com/slide/history/index.html')
CLARKCO=L('Aging gracefully, Clarkco still connects (Meridian Star, 2025)','https://meridianstar.com/2025/07/05/aging-gracefully-clarkco-still-connects')
BATCH={'key':'ms_blyo','label':'Clarke County, Mississippi','added':'2026-12-27 08:03'}

PLACES=[
N('stonewall-cotton-mill-ruins','Stonewall Cotton Mill ruins','Stonewall','ms','mill','ruins',32.13486,-88.78890,'exact','view','walk','','1868–2002',
'What is left of the Stonewall mill, which one local history calls the last cotton mill still working in Mississippi. The company opened it late in 1868 and named it for Stonewall Jackson, doubled it in 1882, added a second mill '
'from 1895, and built a town of mill houses round it. A fire in 1902 ruined the old part of the first mill, which was rebuilt. Burlington Industries bought it in 1962 '
'and announced in January 2002 that it would close. Much of the plant has since come down.',
look='A long line of roofless walls beside Erwin Road (Highway 513), and behind it a few tall buildings standing among cleared ground and young trees, as a July 2025 '
'aerial picture shows. A 1994 survey described brick mills with a square water tower five stories high; which parts are still up was not checked from the ground. '
'A 1980 historical marker stands at Erwin Road and Mill Road.',
accn='Look from Erwin Road and the marker. The mill ground is private or of unknown ownership: do not go in among the walls, which are not secured.',
links=[DIST('Stonewall Mill Village','140'),MILL,L('Stonewall historical marker (HMdb)','https://www.hmdb.org/m.asp?m=287025'),HRI('4141')],
brick='?',stars=3),

N('enterprise-bridge-chickasawhay','Old Enterprise Bridge over the Chickasawhay','Enterprise','ms','bridge','standing',32.17582,-88.81969,'exact','view','walk','','c.1930',
'Two steel pony trusses (low trusses with nothing overhead) that once carried Bridge Street over the Chickasawhay River. When the road got a new crossing the state '
'highway department agreed, in 1983, to leave the old one standing. It is a state landmark and on the National Register.',
look='Two matching rusty spans of the Warren type, about 111 feet as the survey form gives the length, on concrete piers, just south of the present bridge.',
accn='Beside the Bridge Street (Highway 513) bridge in Enterprise. Owned by the town when surveyed in 1986. Whether people may walk on it was not checked: look from the '
'bank or the road.',
links=[NR('88002402'),FORM('4058'),HRI('4058')],
brick='no',bcol='none',stars=3),

N('chunky-river-bridge-enterprise','Highway 11 truss bridge over the Chunky River','Enterprise','ms','bridge','standing',32.19198,-88.82518,'exact','view','walk','','c.1926',
'A single Parker through truss of 120 feet, built about 1926 for Highway 11 and left beside the newer bridge. When it was surveyed for the National Register it was the '
'oldest truss bridge the state highway department still looked after.',
look='A tall rusty frame with a curved top chord, alongside the present highway bridge about a mile north of Enterprise.',
accn='Next to US 11 north of Enterprise. State highway property. A highway with no sidewalk and fast traffic: pull off only where it is safe, and do not walk out on the old '
'span without knowing it is open.',
links=[NR('88002400'),FORM('4083'),HRI('4083')],
brick='no',bcol='none',stars=3),

N('st-marys-episcopal-enterprise-ms','St. Mary\'s Episcopal Church','Enterprise','ms','worship','standing',32.17694,-88.81086,'exact','view','walk','','1874',
'A small frame church in the Gothic style, built in 1874 for a congregation organized in 1858. The inside was finished about ten years later.',
look='It stands in the woods on high brick piers: pointed stained-glass windows, a projecting gabled entrance with a cross, and heavy double doors under a pointed '
'fanlight. The nomination describes beaded-board walls inside (not seen).',
accn='On the east side of St. John Street, north of Bridge Street. Service times and who opens it were not checked: see it from the street.',
links=[DIST('East Enterprise','22'),HRI('4069')],
brick='some',stars=3),

N('enterprise-community-house-ms','Enterprise Community House','Enterprise','ms','civic','standing',32.17550,-88.81100,'exact','view','walk','','c.1935',
'A log clubhouse of about 1935 in the rustic park style, built while Mrs. Corinne Mitts was president of the Enterprise Woman\'s Club, organized in 1930.',
look='A low log building with board-and-batten walls, a stone chimney and a porch on log posts, among trees. It shows on a 2021 leaf-off aerial picture; its condition '
'was not checked.',
accn='At the southeast corner of Bridge Street East and St. John Street. Look from the street.',
links=[DIST('East Enterprise','22'),HRI('4063')],
brick='no',bcol='none',stars=2),

N('mccrory-deas-buckley-house','McCrory-Deas-Buckley House (Twistwood)','Enterprise','ms','house','standing',32.17554,-88.81137,'exact','view','walk','','c.1846–1855',
'A Greek Revival planter\'s cottage built by Eli McCrory, in the Deas family from 1876. The state survey of 1979 dates it about 1846; the district nomination of 1993 says '
'about 1855.',
look='A one-and-a-half-story house with a long porch cut in under the roof, pillars with pointed-arch panels, a double front door with sidelights and a transom, and tall '
'windows that open like doors along the porch. The nomination counts five chimneys.',
accn='At the southwest corner of Bridge and St. John streets. A private house: look from the street only.',
links=[FORM('4062'),DIST('East Enterprise','22'),HRI('4062')],
brick='some',bcol='red',builder='Eli McCrory',archw='State historic sites survey of 1979, in the National Register file (MDAH)',stars=2),

N('stephenson-allen-house-enterprise','Stephenson-Allen House (Acquinasaw)','Enterprise','ms','house','standing',32.17547,-88.82474,'exact','view','walk','','c.1820–1830',
'A cottage dated about 1820 to 1830 that was remade about 1900 from a plain Greek Revival house into a Victorian one, with a wide porch wrapping round it and joining the old '
'kitchen to the house. The survey says Confederate officers used it as a headquarters in the Civil War.',
look='A many-gabled roof, an attic gable with bargeboards and pendants, and a porch with turned balusters, spindles and brackets.',
accn='On Bridge Street. A private house: look from the street only.',
links=[FORM('4047'),HRI('4047')],
brick='?',stars=2),

N('noah-moore-house-enterprise','Noah Moore House','Enterprise','ms','house','standing',32.17399,-88.82576,'exact','view','walk','','c.1895',
'A Queen Anne house of about 1895 that the National Register nomination calls one of the best in the county for spindlework, the lathe-turned ornament of the time.',
look='A steep roof with several gables, a box bay under a pediment, a wrap-around porch with turned posts and a spindled frieze, and a front door with beveled glass.',
accn='At 111 Main Street, a corner lot on the west side of the river. A private house: look from the street only.',
links=[NR('94000506'),FORM('4052')],
brick='some',bcol='red',stars=2),

N('shubuta-baptist-church-ms','Shubuta Baptist Church','Shubuta','ms','worship','standing',31.86048,-88.70019,'exact','view','walk','','1894',
'A Carpenter Gothic church of 1894 with a two-story bell tower. Rooms were added in 1906 and 1914. The first art glass had decayed and was replaced in 1986 with new '
'windows of similar design.',
look='The corner tower with its steep bell-shaped pyramid roof and metal finial, sawn ornament in the gable peaks, and art-glass windows. The nomination of 1994 described '
'beaded-board walls, original pews and large wooden doors that roll up from the floor to close off a classroom.',
accn='At the northwest corner of Eucutta Street and Highway 45. A church building: look from the street; service times were not checked.',
links=[NR('94000641'),FORM('4130'),HRI('4130')],
brick='?',stars=3),

N('price-patton-pettis-house','Price-Patton-Pettis House','Shubuta','ms','house','standing',31.86319,-88.69533,'exact','view','walk','','c.1850',
'One of the few houses in Shubuta left from before the Civil War: a cottage of about 1850 given Queen Anne additions about 1890. A later owner, W. H. Patton, was a businessman '
'and town official.',
look='A hip roof with cross gables, a front door with etched side lights and a slightly pointed lintel over them. The survey of 1979 records a ceiling medallion and '
'panelled wainscot inside (not seen).',
accn='At the corner of North and 2nd streets. A private house: look from the street only.',
links=[NR('80002232'),FORM('4127'),HRI('4127')],
brick='?',stars=2),

N('shubuta-bridge-camelback','Shubuta Bridge (1909 camelback truss)','Shubuta','ms','bridge','standing',31.85707,-88.68670,'exact','view','walk','','1909',
'A camelback through truss of 160 feet over the Chickasawhay River, built in 1909 by Austin Brothers bridge contractors of Atlanta. It is a state landmark and on the '
'National Register. OpenStreetMap labels this bridge the Shubuta Hanging Bridge, but the state inventory gives that name to the bridge north of town.',
look='The rusty frame high over the brown water. On a July 2025 aerial picture the river shows through it: there seems to be little or no deck.',
accn='East of Shubuta, at the end of a dirt track mapped as open to walkers by permission. Ownership of the track and the present condition were not checked. Do not go out '
'on the bridge.',
links=[NR('88002490'),FORM('4136'),HRI('4136')],
brick='no',bcol='none',stars=3,builder='Austin Brothers Bridge Contractors',archw='Plaque on the bridge, as recorded on the 1986 state bridge survey form',
apart='shubuta-hanging-bridge: two different bridges over the river, this one east of town and the other north of it'),

N('shubuta-hanging-bridge','The Hanging Bridge','Shubuta','ms','bridge','standing',31.88191,-88.68734,'exact','view','walk','','1907',
'A rusty truss bridge over the Chickasawhay where mobs lynched Black people. On December 20, 1918, a white mob took two sisters, Maggie and Alma Howze, and two brothers, '
'Major and Andrew Clark, from the Shubuta jail and hanged them from a river bridge a mile north of town. In 1942 two teenage boys, Charlie Lang and Ernest Green, were hanged '
'from the same bridge; a federal inquiry followed and no one was brought to justice. A state inventory note gives a different account of the first killing: 1917, and five '
'men. The historian Jason Morgan Ward wrote a book about the bridge.',
look='The steel truss and the deck over the river. A state marker telling the story, put up in 2025, stands in town at West Eucutta and Station streets.',
accn='About a mile and a half north of Shubuta on East Street. Ward wrote in 2016 that it was closed to traffic; its condition today was not checked. Look from the road '
'end and do not go onto the deck. It is a place where people were murdered: behave accordingly.',
links=[L('The Howze sisters (Memorializing Racial Terror, James Madison University)','https://sites.lib.jmu.edu/lynchingmarkers/ms1918122001'),
L('The infamous lynching site that still stands (excerpt from Jason Morgan Ward, Time)','https://time.com/4314310/hanging-bridge-excerpt-mississippi-civil-rights/'),
L('The Howze Sisters marker (HMdb)','https://www.hmdb.org/m.asp?m=287115'),HRI('4137')],
brick='no',bcol='none',stars=3),

N('cv-akin-house-desoto','C. V. Akin House','DeSoto','ms','house','standing',31.97199,-88.71512,'exact','view','walk','','1898–1899',
'A small Queen Anne house built in 1898 and 1899, the only one of its kind left in DeSoto, which was once a busy farm shipping point on the Mobile and Ohio Railroad.',
look='A steep hip roof with four gables edged in pierced bargeboard, and a porch with turned posts that wraps round the east side.',
accn='On a small rise at the east end of Clarion Street. A private house: look from the street only.',
links=[NR('94000512'),FORM('4031'),HRI('4031')],
brick='?',stars=2),

N('jk-kirkland-store-quitman','J. K. Kirkland General Merchandise Store','Quitman','ms','shop','standing',32.04002,-88.72951,'exact','view','walk','','1905',
'The big two-story brick store that J. K. Kirkland, who had run a turpentine mill, built in 1905, in the lumber-boom years. The Kirklands were still doing business in it '
'nearly ninety years later.',
look='A double-width front with nine upstairs windows, brick and metal cornices, and the original storefront made by the Price-Evans Foundry of Chattanooga, with its '
'recessed double door.',
accn='At 124 Main Street, at the depot end. A commercial building: see the front from the street.',
links=[NR('94000507'),FORM('4097'),HRI('4097')],
brick='yes',bcol='red',stars=2),

N('quitman-mercantile-long-bell-store','Quitman Mercantile (Long-Bell Store)','Quitman','ms','shop','standing',32.04006,-88.72833,'exact','view','walk','','c.1900',
'A two-story brick commercial block of about 1900 at the head of Main Street, later known as the Long-Bell store after the lumber company that ran Quitman\'s big sawmill '
'from 1917.',
look='Painted brick with a stepped parapet, rows of little brick vents and corbels, and tall arched upstairs windows that have been filled in.',
accn='At 100 Main Street, on the corner facing the courthouse. A business: see the front from the street.',
links=[HRI('36831')],
brick='no',bcol='painted',stars=2),

N('young-brothers-service-station','Young Brothers Service Station','Quitman','ms','shop','standing',32.04004,-88.72986,'exact','view','walk','','1925',
'A filling station of 1925, with a hip roof carried out over the pumps and bays added at each side later.',
look='The drive-under canopy with its shaped rafter ends, and a door of fifteen panes between two picture windows. The inventory says the brick is laid in rat-trap '
'bond, on edge with a hollow inside; in 2015 it was painted.',
accn='At 101 Railroad Avenue South, across from the depot. A business: see it from the street.',
links=[HRI('35416')],
brick='no',bcol='painted',stars=2),

N('trotter-byrd-house-quitman','Trotter-Byrd House','Quitman','ms','house','standing',32.03926,-88.71717,'exact','view','walk','','c.1852',
'A two-story Greek Revival house built about 1852 by William B. Trotter, a Quitman lawyer. The survey of 1979 counts it one of three two-story Greek Revival houses in the '
'county and the only one that was not a plantation house. The front portico was altered about 1928 to 1931, reusing the old columns.',
look='Tall porticoes on the front and side, the side one on eight-sided columns, with double front doors, pilasters at the corners and shouldered window frames.',
accn='At 419 East Franklin Street. A private house: look from the street only.',
links=[NR('80002230'),FORM('4096'),HRI('4096')],
brick='no',builder='William B. Trotter',archw='State historic sites survey of 1979, in the National Register file (MDAH)',stars=2),

N('dr-mcnair-house-quitman','Dr. McNair House','Quitman','ms','house','standing',32.03998,-88.72650,'exact','view','walk','','c.1890',
'A doctor\'s house of about 1890 in a plain Queen Anne style. Historic Clarke County later acquired it, and the state inventory lists its use as a museum.',
look='A tall pyramid roof of pressed metal with gables, two brick chimneys, and a porch on turned posts that turns the corner.',
accn='At 116 Church Street East. Opening days were not found: see it from the street, and ask Historic Clarke County about visits.',
hours='?',
links=[NR('94000500'),HRI('4100')],
brick='?',stars=2),

N('clarkco-state-park-ccc','Clarkco State Park: the Civilian Conservation Corps cabins and shelters','Quitman','ms','park','standing',32.10294,-88.69618,'exact','open','drive','','1938',
'One of Mississippi\'s first eight state parks, built by Company 1437 of the Civilian Conservation Corps and finished in 1938, with a 65-acre lake. A 2025 newspaper '
'story says four of the first cabins and two large picnic shelters built by the Corps are still in use. A state inspection in 1999 found the older part of the park too '
'altered to qualify as a state landmark.',
look='The stone picnic shelter by the pin, the second shelter near the lake and the old cabins along the shore.',
accn='Off Highway 145 (old US 45), 5 miles north of Quitman. A state park: the 2025 story gives the entrance fee as $2 a person, free for children 5 and under. Gate '
'hours were not read, and the park\'s own pages were not read.',
hours='?',
links=[CLARKCO,HRI('2145902979'),HRI('4116')],
brick='no',bcol='none',builder='Civilian Conservation Corps',archw='Meridian Star, 2025',stars=3),

N('clarkco-ccc-goldfish-pond','CCC camp goldfish pond at Clarkco','Quitman','ms','park','ruins',32.10945,-88.69392,'area','open','walk','','1936',
'A small stone-walled goldfish pond from the Civilian Conservation Corps camp that built Clarkco State Park, left in the woods after the camp went. The state inventory '
'photographed it in January 2017, dry and full of leaves.',
look='Low walls of rough dark stone laid in curving, lobed outlines, with a smooth lining inside, under pines and oaks.',
accn='Inside Clarkco State Park. The pond does not show from the air, so the pin is the state inventory\'s point: look around it, and ask at the park office how to reach it. '
'Do not climb on or move the stones.',
links=[HRI('2145902981'),CLARKCO],
brick='no',bcol='none',builder='Civilian Conservation Corps',archw='State historic resources inventory (MDAH) name for the camp',stars=3),
]

PIN_NOTES={
'stonewall-cotton-mill-ruins':'On the line of roofless walls beside Erwin Road, seen on the July 2025 aerial.',
'enterprise-bridge-chickasawhay':'On the old truss spans, seen from the air beside the present bridge.',
'chunky-river-bridge-enterprise':'On the old truss, moved about 25 m from the state inventory point, which falls on the new bridge.',
'st-marys-episcopal-enterprise-ms':'On the church roof, seen from the air.',
'enterprise-community-house-ms':'On the building, which shows through bare trees on the 2021 aerial.',
'mccrory-deas-buckley-house':'On the house, seen from the air.',
'stephenson-allen-house-enterprise':'On the house, moved a few meters from the state inventory point.',
'noah-moore-house-enterprise':'On the house, seen from the air.',
'shubuta-baptist-church-ms':'On the church, seen from the air.',
'price-patton-pettis-house':'On the house, moved about 15 m north of the state inventory point onto the roof.',
'shubuta-bridge-camelback':'On the truss over the river, seen from the air.',
'shubuta-hanging-bridge':'On the bridge deck as seen from the air. This is the state inventory\'s Hanging Bridge; some maps give the name to the other bridge.',
'cv-akin-house-desoto':'On the house, moved about 13 m north of the state inventory point onto the roof.',
'jk-kirkland-store-quitman':'On the store roof at Main Street.',
'quitman-mercantile-long-bell-store':'On the corner building, seen from the air.',
'young-brothers-service-station':'On the station roof, seen from the air.',
'trotter-byrd-house-quitman':'On the house, seen from the air.',
'dr-mcnair-house-quitman':'On the house, seen from the air.',
'clarkco-state-park-ccc':'On a picnic shelter seen on the aerial.',
'clarkco-ccc-goldfish-pond':'The state inventory\'s point. The pond is under trees and was not seen from the air.',
}
