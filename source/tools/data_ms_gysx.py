# December 26, 2026: Tallahatchie County, Mississippi, claimed by name. Sources opened: the Mississippi Department of
# Archives and History's Historic Resources Inventory records and photographs; its National Register forms for the
# Lamb-Fish Bridge, the Black Bayou Bridge, Mitchell & McLendon, the Harrison house and the Murphey-Jennings house; the
# Mississippi Heritage Trust's 2015 list; Preservation in Mississippi; the Urban Decay blog (Webb, 2017); HMdb.org; the
# National Park Service; the US Civil Rights Trail; USDA aerial pictures of 2023 and 2025 for what is standing.
from data_b import N
def L(t,u): return [t,u]
def M(i): return L('Mississippi Historic Resources Inventory','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%s&view=facts&y=900'%i)
def F(i): return L('National Register form (Mississippi Archives)','https://www.apps.mdah.ms.gov/nom/prop/%s.pdf'%i)
BATCH={'key':'ms_gysx','label':'Mississippi: Tallahatchie County','added':'2026-12-26 21:20'}

PLACES=[
N('lamb-fish-bridge-charleston-ms','Lamb-Fish Bridge','Charleston','ms','rail','standing',34.02215,-90.19247,'exact','view','drive','','1905',
'A lift bridge in the middle of the Delta: two steel towers about 100 feet high over the Tallahatchie River, with a 77-foot '
'span between them that was raised by concrete counterweights to let boats through. One person could work it. The American '
'Bridge Company built it in 1905 for the Lamb-Fish Lumber Company, to bring a railroad spur to the company\'s mill at '
'Charleston. The mill burned about 1931 or 1932 (the state records give both) and the line was dropped. In the 1950s the '
'span was lowered for good and it became a one-lane road bridge. The state knows of no other vertical lift bridge in '
'Mississippi (1982).',
look='The rusty towers and the deck still stand in the river, just north of the newer road bridge. Aerial pictures of 2023 '
'and 2025 show that the old approaches are gone, so the old span cannot be driven or walked onto.',
accn='The county owned it when it was listed in 1982. Look from the river bank by the new road. Do not try to get out '
'onto the old span, and do not stop on the road bridge. No car park found.',
links=[F(26275),M(26275)],
brick='no',arch='American Bridge Company',archw='the National Register form',stars=4),

N('black-bayou-bridge-glendora','Black Bayou Bridge','Glendora','ms','bridge','standing',33.82391,-90.29382,'exact','view','drive','','1916',
'A rusty one-lane steel truss bridge that leads nowhere now. The W. T. Young Bridge Company of Nashville built its two '
'76-foot spans to join Glendora to Highway 49. The county\'s contract of August 1916 gave until October 1917; the plate '
'on the bridge says 1916. None of the other bridges built at that time is known to survive.',
look='The low steel trusses on two concrete piers over the cypress-lined bayou, with the builder\'s plate on the top of the '
'south truss. The road beyond is gone.',
accn='South end of 2nd Street, Glendora. The road is closed just north of the bridge: look from there. It is out of use and '
'overgrown (photographs of 2008), so do not walk out on it.',
links=[F(26290),M(26290)],
brick='no',builder='W. T. Young Bridge Company',archw='the National Register form, from the plate on the bridge',stars=3),

N('glendora-gin','Glendora Gin (Emmett Till Historic Intrepid Center)','Glendora','ms','industry','standing',33.82879,-90.29163,'exact','open','drive','','c. 1930',
'A tall metal-sided cotton gin of about 1930, now a small museum about Emmett Till. In August 1955 Till, 14, from Chicago, '
'was kidnapped and killed; J. W. Milam and Roy Bryant were acquitted at Sumner and later admitted it. A state marker here '
'says the two men took the heavy gin fan that weighed down his body from this gin. The state inventory says many believe '
'so, but official histories and government investigations have not confirmed it.',
look='The gin house of corrugated metal beside the railroad, with the museum inside.',
accn='33 Thomas Street, Glendora. A museum; a photographer noted an admission charge in 2015. The US Civil Rights Trail '
'listed it as open Tuesday to Friday 10 to 5 and Saturday 10 to 2 when read in December 2026. The museum\'s own page could '
'not be read, so check before going.',
links=[M(2117043916),L('HMdb: Glendora Gin marker','https://www.hmdb.org/m.asp?m=89882'),
 L('National Park Service: nearby attractions','https://www.nps.gov/till/planyourvisit/nearbyattractions.htm'),
 L('US Civil Rights Trail','https://civilrightstrail.com/attraction/emmett-till-historic-intrepid-center/')],
brick='no',hours='?',conf='mixed',stars=3),

N('bethany-baptist-enid','Bethany Baptist Church','Enid','ms','worship','standing',34.11638,-89.94035,'exact','view','drive','','c. 1860',
'An empty white frame church with a very steep metal roof, dated to about 1860 by the state inventory. The inventory\'s '
'photographs of June 2024 show it leaning, its windows out, its walls pulling apart at the corner and the room inside '
'strewn with debris.',
look='The tall narrow gable and the row of open windows, from the dirt road. Aerial pictures of August 2025 show the roof '
'still on.',
accn='Look from the road. No owner is named; treat it as private. It is in bad shape: do not go in.',
links=[M(26288)],brick='no',stars=3),

N('enid-presbyterian-church','Former Enid Presbyterian Church','Enid','ms','worship','standing',34.11674,-89.94099,'exact','view','drive','','c. 1920',
'A small wooden church of about 1920, weathered to bare grey boards, a few steps from the old Bethany Baptist Church.',
look='The plain gabled front with its little porch roof, and the unpainted board walls (photographs of June 2024).',
accn='Look from the dirt road. No owner is named; treat it as private and do not go in.',
links=[M(37510)],brick='no',stars=2),

N('mitchell-mclendon-store-enid','Mitchell & McLendon General Merchants','Enid','ms','shop','standing',34.11741,-89.93948,'exact','open','drive','','c. 1910',
'The brick general store that served Enid for about 75 years, on a rise over the railroad. Paul L. Mitchell built it about '
'1910 in place of a wooden store (one part of the Register form says 1907). It sold everything from flour to horse collars '
'and at times held a barber, a meat counter, a WPA library and a funeral parlor with coffins on show. It is now a '
'restaurant, The Enid Depot, though it was never a depot.',
look='Red brick with a stepped parapet and a cast-iron shopfront made in Chattanooga. Inside, the Register photographs show '
'a pressed-metal ceiling and a balcony floor around the room.',
accn='1027 Jackson Street, Enid. A privately owned restaurant: go in as a customer. Its days and hours were not read; check '
'before going. Gravel lot in front.',
links=[F(26287),M(26287)],
th=[34.11723,-89.93942],thn='Gravel lot in front',
brick='yes',bcol='red',hours='?',builder='Paul L. Mitchell',archw='the National Register form',stars=3),

N('webb-masonic-hall','Webb Masonic Hall (Hood Lodge)','Webb','ms','lodge','ruins',33.94710,-90.34424,'exact','view','drive','','1915',
'The two-story brick shell of a 1915 Masonic hall with a store below, on Main Street. Hood Lodge No. 396 began in the '
'community of Hood, moved to Webb in 1908 and ended in 1995. The building was still roofed in the state\'s photographs of '
'2012. Aerial pictures of 2023 and 2025 show the roof gone and the walls standing.',
look='The brick front with its two upper windows and stone tablet, and the long side wall.',
accn='Main Street (Highway 32), Webb. Look from the sidewalk across the street; a roofless wall can fall.',
links=[M(26310)],brick='yes',bcol='red',conf='mixed',stars=3),

N('webb-methodist-church','Former Webb Methodist Church','Webb','ms','worship','standing',33.94796,-90.34515,'exact','view','drive','','1917',
'A surprise for a small Delta town: a red brick church of 1917 with a dome over the middle and a temple front of white '
'columns.',
look='The columned porch and pediment, the white corner blocks and the dome on its eight-sided base (photographs of 2012; '
'the building was still standing in 2025).',
accn='Look from the street. Its present owner and use were not found.',
links=[M(26308)],brick='yes',bcol='red',stars=3),

N('webb-depot','Webb Depot','Webb','ms','rail','standing',33.94655,-90.34452,'exact','view','drive','','c. 1900 or 1909',
'A long wooden passenger and freight station where the railroads met at Webb. The Mississippi Heritage Trust says the Yazoo '
'& Mississippi Valley Railroad built it in 1909; the state inventory says about 1900. In 2015 the Trust put it on its list '
'of the ten most endangered places in the state: privately owned, stable, but needing much repair.',
look='Yellow board walls, big sliding freight doors, a deep hip roof and the floor raised on posts. In 2017 the windows '
'were boarded and vines hung from the eaves. The roof was whole on the 2025 aerial.',
accn='Main Street at the railroad, Webb. Privately owned: look from the street and stay off the tracks and the platform.',
links=[M(26309),L('Mississippi Heritage Trust: 10 Most Endangered, 2015','https://10mostms.com/listings-entry/2015'),
 L('Urban Decay: Webb and the Webb Depot (2017)','https://worldofdecay.blogspot.com/2017/07/the-mississippi-delta-20-webb-and-webb.html')],
brick='no',conf='mixed',stars=3),

N('tutwiler-store-row-ruins','Roofless store row on Hancock Avenue','Tutwiler','ms','shop','ruins',34.01497,-90.43212,'exact','view','drive','','by 1925',
'A wedge-shaped block of old stores between the street and the tracks, now open to the sky. Insurance maps of 1925 and 1938 '
'show a drug store and the post office in it; the state inventory dates it to about 1930, later than the first of those maps.',
look='Walls standing without roofs, with plants growing inside (aerial picture of June 2025). No recent photograph from the '
'ground was found.',
accn='Hancock Avenue, Tutwiler. Look from the street; do not go inside the walls.',
links=[M(2145910333)],brick='?',conf='mixed',stars=2),

N('murphey-jennings-house-sumner','Murphey-Jennings House','Sumner','ms','house','standing',33.96815,-90.36971,'exact','view','drive','','1904',
'A big wooden house with a round corner tower and a columned porch wrapping three sides, on Cassidy Bayou. The Memphis '
'architect Frank R. McGeoy designed it for Smith Murphey II, a planter, who was killed in a quarrel two days before the '
'family was to move in. The Register form of 1981 describes a painted flower ceiling and oak panelling still inside.',
look='The pointed tower roof, the gables with three-part windows and the long curving porch. An aerial picture of August '
'2025 shows the yard cleared and work going on around the house.',
accn='307 Walnut Street, Sumner. A private home: look from the street.',
links=[F(26295),M(26295)],brick='no',arch='Frank R. McGeoy',archw='the National Register form',stars=3),

N('harrison-house-charleston-ms','Dr. Tandy and Sarah Harrison House','Charleston','ms','house','standing',34.00641,-90.05664,'exact','view','drive','','1902',
'A Queen Anne house of 1902 built by C. M. Carl for a Charleston doctor, with room for his practice. The Register form calls '
'it the only large house of its style in town that still keeps its character.',
look='Two bay windows side by side under their own gables and a long porch with turned spindlework.',
accn='112 South Panola Street, at Walnut Street, a block from the court square. A private home: look from the street.',
links=[F(2145904111),M(2145904111)],brick='no',builder='C. M. Carl',archw='the National Register form',stars=2),

N('charleston-ms-post-office','Charleston Post Office (1939)','Charleston','ms','post','standing',34.00776,-90.05789,'exact','view','drive','','1939',
'A small brick post office of 1939, put up by the Federal Works Agency under the Treasury\'s supervising architect, Louis A. '
'Simon, from a standard design also used in Batesville and in towns in other states.',
look='One story of reddish-brown brick under a hip roof, with arched window heads, on the north side of the court square.',
accn='3 North Square, Charleston. Whether it is still the working post office was not checked; look from the sidewalk.',
links=[M(26266)],brick='yes',arch='Louis A. Simon',archw='the state inventory, as supervising architect',stars=2),

N('teasdale-fire-tower','Teasdale Fire Tower','Teasdale','ms','tower','standing',34.11104,-90.02283,'exact','view','drive','','',
'A steel fire lookout tower with its cab still on top, stairs inside the frame and the maker\'s plate of the Aermotor '
'company of Chicago, with a curved-roof metal hut at its foot. When it was put up was not found.',
look='The tall open frame and small square cab above flat fields (photographs of 2012; the tower was still standing on the '
'2025 aerial).',
accn='Beside the highway near Teasdale, north of Charleston. Owner not found: look from the road, and do not climb.',
links=[M(37715)],brick='no',stars=3),
]

PIN_NOTES={
'lamb-fish-bridge-charleston-ms':'The towers and deck show in the river on aerial pictures of 2021, 2023 and 2025.',
'black-bayou-bridge-glendora':'The bridge shows across the bayou on the aerial of August 2025.',
'glendora-gin':'The pin is on the gin house roof.',
'bethany-baptist-enid':'The pin is on the church roof.',
'enid-presbyterian-church':'The pin is on the church roof.',
'mitchell-mclendon-store-enid':'The pin is on the store roof; the address lookup agrees.',
'webb-masonic-hall':'The pin is on the roofless shell, on the aerial of August 2025.',
'webb-methodist-church':'The pin is on the domed roof.',
'webb-depot':'The pin is on the depot roof beside the tracks.',
'tutwiler-store-row-ruins':'The pin is inside the roofless walls, at the state inventory\'s point for this block.',
'murphey-jennings-house-sumner':'The roof with the corner tower matches the Register form\'s photographs and site plan; address lookups land on the next house south.',
'harrison-house-charleston-ms':'The pin is on the house roof; the address lookup agrees.',
'charleston-ms-post-office':'The pin is on the building on the north side of the square.',
'teasdale-fire-tower':'The pin is on the tower\'s base; its shadow shows on the aerial of August 2025.',
}
