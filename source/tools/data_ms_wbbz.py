#!/usr/bin/env python3
# Tippah County, Mississippi (Ripley, Blue Mountain, Falkner, Chalybeate), batch ms_wbbz, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs of 2004
# to 2026), the National Register forms for the Ripley and Blue Mountain College historic districts and the old Ripley post
# office, the Historical Marker Database (marker texts), the City of Ripley's attractions page and the MSGenWeb pages for
# Tippah County. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
RIP=L('National Register form, Ripley Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/186.pdf')
BMC=L('National Register form, Blue Mountain College Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/93.pdf')
TOUR=L('A tour of Colonel Falkner\'s Ripley (MSGenWeb)','https://www.msgw.org/tippah/Falkners-Ripley.html')

BATCH={'key':'ms_wbbz','label':'Mississippi: Tippah County','added':'2026-12-27 07:19'}

PLACES=[
N('tippah-county-courthouse','Tippah County Courthouse','Ripley','ms','gov','standing',34.73070,-88.94870,'exact','open','walk','','1928',
'The third brick courthouse on this square. Union troops burned the first in July 1864 and a second was finished in 1870. The state '
'inventory and the National Register form date the present building to 1928; the county\'s historical marker calls it a renovation of '
'the 1870 building, and a local history says some of the older foundation was probably reused.',
look='Red brick with an arched loggia on the east and west fronts. Two columns beside the middle arch carry figures of First World War '
'soldiers. On the square also stands the Confederate monument put up in August 1911, a soldier on a tall carved shaft.',
accn='Courthouse Square, Ripley. A working county courthouse; its office hours were not found on any page read. The outside can be '
'seen at any time from the square.',
links=[MD(26646),RIP,HM(171609,'Tippah County'),HM(171610,'Tippah County Confederate Memorial'),TOUR],
brick='yes',bcol='red',stars='3',hours='?'),

N('old-tippah-county-jail','Old Tippah County Jail','Ripley','ms','jail','standing',34.73112,-88.95022,'exact','view','walk','','1938',
'A poured concrete jail in the Art Moderne style, designed by N. W. Overstreet and A. Hays Town of Jackson and built in 1938 where an '
'1880s brick jail had stood. It was made a Mississippi Landmark in 2002. The National Register form (2004) says it stood empty then, '
'after a newer jail was built across the street.',
look='A two-story concrete block with a flat parapet, rows of small-paned steel windows and, at one corner, the words "County Jail" '
'running downward with a round ornament. A curved concrete canopy shelters the side entrance.',
accn='200 West Spring Street, a block off the square. Look from the street. Whether it is in use now, and whether anyone can go in, '
'were not checked.',
links=[MD(26661,'State inventory record and photographs'),RIP],
arch='N. W. Overstreet; A. Hays Town',archw='State inventory: designed by architects N.W. Overstreet and A. Hays Town of Jackson',
brick='no',stars='3'),

N('old-ripley-post-office','Old Ripley Post Office','Ripley','ms','post','standing',34.73192,-88.94934,'exact','view','walk','','1938',
'Ripley\'s New Deal post office, on the lot where Colonel William C. Falkner\'s house stood. Falkner, great-grandfather of the novelist '
'William Faulkner, remade that house in 1884 into what the town called the "Italian Villa". Part of the lot was sold in 1937 and the '
'house\'s materials went into an apartment house next door, where its stairway and a metal balcony are said to survive. The post '
'office\'s sculptured panels by George Aarons were moved to the newer post office, and the building became a business office.',
look='A plain, flat-roofed one-story building of red brick with a pale stone doorway, raised on its lot above the street. A state '
'marker for Falkner stands by it, and the apartment house with the tall white columns is just to the north at 303 North Main.',
accn='301 North Main Street. Privately owned; look from the sidewalk.',
links=[MD(26657),L('National Register form, Old U.S. Post Office, Ripley','https://npgallery.nps.gov/AssetDetail/NRIS/00001056'),HM(171567,'William Clark Falkner'),TOUR,RIP],
arch='Louis A. Simon',builder='Algernon Blair',archw='State inventory: designed and built under Louis A. Simon, Supervising Architect of the Treasury; the National Register form also names Algernon Blair of Montgomery',
brick='yes',bcol='red',stars='2'),

N('ripley-courthouse-square','Ripley\'s courthouse square','Ripley','ms','town','standing',34.73075,-88.94935,'site','public','walk','','c.1900–1954',
'Ripley was made the county seat in 1837. Union troops burned much of the town in July 1864, and no store building from before 1900 '
'is left. The blocks round the courthouse are mostly one and two-story brick stores of 1910 to 1940. A monthly trade day, First '
'Monday, began here on July 3, 1893, and stayed on the square until it moved out to Highway 15 in the 1960s.',
look='Brickwork along the parapets above altered shopfronts. The form picks out the old E. P. Johnson grocery at 102 North Commerce, '
'the Dixie (Pitner\'s) Theater at 106 North Commerce, the tan brick Southern Sentinel newspaper building of about 1924 at 112 and 114, '
'and two-story and one-story stores with sawtooth brick cornices on East Jefferson Street.',
accn='City streets and public sidewalks round the square, with parking. The buildings are private businesses.',
links=[RIP,HM(171609,'Tippah County')],
brick='some',bcol='mixed',stars='2'),

N('ss-finger-house-ripley','S. S. Finger House','Ripley','ms','house','standing',34.73063,-88.95159,'exact','view','walk','','1884',
'A wooden Italianate villa with a tower, built in 1884 and also called the Harris-Finger House. The National Register form calls it '
'an extremely significant house of its style in Ripley.',
look='A three-story tower with a mansard roof, fish-scale shingles and iron cresting on top, set back beside a front gable. Heavy '
'carved brackets with acorn drops under the eaves, a two-story bay and a porch with scrolled woodwork.',
accn='106 North Jackson Street. A private home; look from the street.',
links=[MD(26654,'State inventory record and photographs'),RIP],
brick='no',stars='3'),

N('murry-cole-house-ripley','Murry-Cole House','Ripley','ms','house','standing',34.73204,-88.95240,'exact','view','walk','','c.1880–1890',
'The grandest Queen Anne house in Ripley\'s historic district. The National Register form says it was built in 1880; the state '
'inventory says about 1890.',
look='Two and a half stories with a tangle of steep gables, two tall corbelled brick chimneys, a second-floor balcony with turned '
'posts and jigsawn brackets, and a porch that wraps round the front and side.',
accn='307 North Jackson Street, at the corner of Mulberry. A private home; look from the street.',
links=[MD(26655,'State inventory record and photographs'),RIP],
brick='some',stars='3'),

N('spight-house-ripley','Captain Thomas Spight House (Magnolia House)','Ripley','ms','house','standing',34.73265,-88.95021,'exact','view','walk','','c.1880',
'The home of Thomas Spight (1841–1924), a Civil War veteran who founded the Southern Sentinel newspaper and served in Congress from '
'1898 to 1911. As district attorney he was among those who prosecuted R. J. Thurmond for the 1889 shooting of Colonel Falkner.',
look='A two-story house with a small front gable and a porch of chamfered posts, lacy open friezes and carved brackets, with a '
'decorated porch gable. It had vinyl siding when surveyed in 2001.',
accn='403 North Union Street. Private; look from the street.',
links=[MD(26663,'State inventory record and photographs'),RIP,TOUR],
brick='no',stars='2'),

N('cole-thurmond-house-ripley','Cole-Thurmond House','Ripley','ms','house','standing',34.72944,-88.95230,'exact','view','walk','','c.1850',
'Built about 1850 (a local history says the 1850s) for W. R. Cole, a Ripley merchant; Mrs. Cole\'s letters from here are a record of '
'the town in the Civil War. It was later bought by R. J. Thurmond, the business partner who shot Colonel William C. Falkner in 1889.',
look='A story and a half with four end chimneys and a steep gabled porch in front on panelled columns, with paired casement windows '
'under Gothic arches and a broad doorway with sidelights. It has vinyl siding.',
accn='202 South Jackson Street. A private home; look from the street.',
links=[MD(26674),RIP,TOUR],
brick='no',stars='2'),

N('tippah-county-historical-museum','Tippah County Historical Museum (Robinson House)','Ripley','ms','house','standing',34.73105,-88.94718,'exact','open','walk','','c.1880',
'A two-story house of about 1880 that now holds the county\'s historical museum, with what the city calls many of the county\'s most '
'important artifacts.',
look='A front-gabled house with traces of Carpenter Gothic trim around the windows and in the gable, visible through later siding. '
'The porch was replaced in the Craftsman years.',
accn='106 North Siddall Street. Visiting days and hours were not found on any page read; check with the museum before going.',
links=[MD(26667),L('City of Ripley attractions page','https://ripley.ms.gov/node/31'),RIP],
brick='?',stars='2',hours='?'),

N('old-ripley-presbyterian-church','Old Ripley Presbyterian Church','Ripley','ms','worship','standing',34.73226,-88.95166,'exact','view','walk','','1927',
'The third church of Ripley\'s Presbyterians, built in 1927. The National Register form (2004) says the congregation had moved to a '
'larger church built about 1980, and that the pews were gone from the old one but its pressed metal ceiling was still in place.',
look='Scored brick with a stepped, pedimented front gable over a porch of fluted Doric columns, and tall paired windows.',
accn='304 North Jackson Street, at Cooper Street. Look from the street; its present use was not checked.',
links=[MD(41779,'State inventory record and photograph'),RIP],
brick='yes',bcol='red',stars='2'),

N('falkner-statue-ripley-cemetery','Colonel Falkner\'s statue, Ripley Cemetery','Ripley','ms','curio','standing',34.73820,-88.94650,'area','public','walk','','c.1892',
'A larger than life marble figure of Colonel William C. Falkner on a tall granite base, the tallest monument in the city cemetery. '
'Falkner, soldier, lawyer, novelist and president of the Ripley Railroad, was shot on the square by his former partner R. J. '
'Thurmond on November 5, 1889, and died the next day. A cemetery blog says the monument was finished in 1892 at a cost of $2,022; '
'the state inventory dates it about 1893. His great-grandson William Faulkner put a statue like it into the novel Sartoris.',
look='The statue on its high pedestal, standing over the other stones.',
accn='The main Ripley city cemetery, reached from Cemetery Street on the north side of town. The City of Ripley calls it the main City Cemetery and lists it among its sights; walk in '
'daylight and keep to respectful behavior among the graves.',
links=[L('City of Ripley attractions page','https://ripley.ms.gov/node/31'),L('Colonel Falkner\'s monument (Graveyard Rabbit)','https://graveyardrabbitofyoknapatawpha.blogspot.com/2009/01/colonel-william-clark-falkner-reigns.html'),L('Where was Colonel Falkner shot? Jack D. Elliott, Jr.','https://www.msgw.org/tippah/FalknerShooting2.html'),MD(26665)],
builder='C. J. Rogers & Sons',archw='A cemetery blog, citing sources: built by C. J. Rogers & Sons of Grand Junction, Tennessee',
brick='no',stars='3'),

N('blue-mountain-college','Blue Mountain College campus','Blue Mountain','ms','school','standing',34.67220,-89.02920,'site','view','walk','','1900–1960s',
'General Mark Perrin Lowrey, a Baptist preacher, founded the Blue Mountain Female Institute here in 1873; the National Register form '
'calls it the oldest college for women in the state. It is now Blue Mountain Christian University. The frame buildings of the early '
'campus were mostly lost to fire, and brick ones followed.',
look='Brick buildings set in a half circle round the Lawrence T. Lowrey Administration Building of 1928, with curving walks, street '
'lamps of the 1920s and brick gateways added in 1930. The 1979 form also describes Lowrey Hall of 1900, three stories with two '
'mansard-roofed towers; whether that still stands was not checked.',
accn='Off West Main Street (Highway 15 side of town). A private university campus: look from the walks, and ask at the '
'administration building before going into any building.',
links=[BMC,MD(26614,'State inventory record: Lowrey Administration Building'),HM(171642,'Blue Mountain College'),L('Blue Mountain College, Hill Country History','https://hillcountryhistory.org/2015/10/12/blue-mountain-blue-mountain-college-1873/')],
arch='J. M. Spain',archw='National Register form: J. M. Spain of Jackson designed the 1928 administration building',
brick='?',stars='2'),

N('lowrey-memorial-baptist-church','Lowrey Memorial Baptist Church','Blue Mountain','ms','worship','standing',34.67150,-89.02970,'exact','view','walk','','1908',
'A brick church on the college campus, built in 1908 in memory of Mark Perrin Lowrey, the college\'s founder. The university\'s '
'catalog says a room on its ground level has been renovated.',
look='Two stories of brick under a pyramid-shaped hip roof, a gabled center section and a four-story square tower with pinnacled '
'corners, with segmental-arched windows. A marble slab adorns the front.',
accn='On the Blue Mountain Christian University campus off Main Street. Look from outside; service times were not found on any page read.',
links=[BMC,MD(26616),L('Blue Mountain Christian University, location and facilities','https://bmc.smartcatalogiq.com/en/2023-2024/academic-catalog/introduction/location-and-facilities')],
brick='?',stars='2'),

N('palmer-house-blue-mountain','Palmer House','Blue Mountain','ms','house','standing',34.67139,-89.02789,'exact','view','walk','','1892',
'Built in the summer of 1892 for Charles Frederick Palmer and his wife Allie, a graduate of the college across the way.',
look='A two-story Queen Anne wooden house with a tall front gable of fish-scale shingles and a porch with turned posts and '
'spindlework. It was painted in several colors when the state photographed it in 2008. A 2018 photograph, which calls it the Palmer-Donnell '
'House of Blue Mountain College, shows it painted white.',
accn='111 West Main Street. Look from the street.',
links=[MD(26637,'State inventory record and photographs'),L('The Palmer House (MSGenWeb)','https://msgw.org/tippah/BlueMountain/Palmer-House.html')],
brick='no',stars='3'),

N('hutchins-house-blue-mountain','Hutchins House','Blue Mountain','ms','house','standing',34.67412,-89.03170,'exact','view','walk','','1877',
'A Greek Revival house of 1877, listed by the state as a boarding house.',
look='A long white two-story house with green-roofed wings and a two-level front porch, one gallery above the other, at the head of '
'an old stone-flagged walk (state photographs of 2008). A red brick chimney.',
accn='121 North Mountain Street. A private home behind trees; look from the street.',
links=[MD(26639,'State inventory record and photographs')],
brick='some',stars='2'),

N('blue-mountain-railroad-depot','Old Blue Mountain railroad depot','Blue Mountain','ms','rail','standing',34.67363,-89.02653,'site','view','walk','','c.1890',
'The town\'s wooden depot, from about 1890, now lived in as a house. The railroad through Ripley was carried south to Pontotoc in 1887.',
look='Deep eaves held up on wooden brackets, and an old freight door with crossed boards, in state photographs of 2008.',
accn='110 Fifth Street. A private home; look from the street only.',
links=[MD(2117043579,'State inventory record and photographs'),RIP],
brick='no',stars='2'),

N('bank-of-blue-mountain','Bank of Blue Mountain building','Blue Mountain','ms','bank','standing',34.67080,-89.02825,'site','view','walk','','c.1900',
'The town\'s old bank and the two-story stores joined to it, facing the railroad. The state inventory dates the bank to about 1900.',
look='A two-story block above a grassy bank with steps up to the door. A raised sign over the door still reads "Bank of Blue '
'Mountain". In 2008 the upper windows were boarded. Also on Railroad Avenue, at number 125, the state lists the Joy Theater of '
'about 1925, a two-story red brick building.',
accn='102 Railroad Avenue. Look from the street; present use was not checked.',
links=[MD(2117043604,'State inventory record and photographs'),MD(26641,'State inventory record: the old Joy Theater')],
stone='BANK OF BLUE MOUNTAIN',stonew='Raised letters on the sign over the door, read from a state inventory photograph of April 2008',
brick='no',bcol='painted',stars='2'),

N('antioch-colored-school','Antioch Colored School','Blue Mountain','ms','school','standing',34.64430,-88.97410,'exact','view','drive','','1948',
'A four-room wooden schoolhouse built in 1948 for the Black children of the Orizaba community, replacing a one-room frame school of '
'the 1930s and taking in the pupils of five smaller schools. It was part of the state\'s 1946 plan to build separate "equal" schools. '
'It closed in the 1950s and was made a Mississippi Landmark in 2013.',
look='Weathered clapboard on brick-and-block piers, gabled wings, a small porch and banks of tall windows. State photographs of '
'February 2026 show a classroom with the old blackboard still on the wall, school desks and a damaged ceiling.',
accn='3651 County Road 700, south of Blue Mountain, by Antioch Missionary Baptist Church, with a state marker. Look from the road. '
'Ask the church before walking up, and do not go inside.',
links=[MD(32599,'State inventory record and photographs'),HM(171647,'Antioch Colored School')],
brick='some',stars='3'),

N('chalybeate-baptist-church','Chalybeate Baptist Church','Walnut','ms','worship','standing',34.93030,-88.86930,'exact','view','drive','','c.1918',
'A domed brick church of about 1918 in Chalybeate, a village named for its iron spring that once drew people for their health. The '
'church stands where a saddle and harness shop had been.',
look='A red brick church with white-columned porches on its sides and a dark dome on top, above a lawn on Highway 354.',
accn='Highway 354 at Chalybeate, east of Walnut. Look from the road; service times were not found on any page read.',
links=[MD(26672,'State inventory record and photographs'),L('Chalybeate history (MSGenWeb)','https://www.msgw.org/tippah/ChalyHistory.html')],
brick='yes',bcol='red',stars='3'),

N('falkner-school-arch','Falkner School and its iron arch','Falkner','ms','school','standing',34.84140,-88.93680,'site','view','drive','','1940',
'The school at Falkner, a town named for Colonel Falkner when his railroad reached it in 1872. The state inventory dates the high '
'school building to 1940; other buildings in the complex came from 1947 to about 1962.',
look='A tall white iron arch on two brick posts, spelling FALKNER SCHOOL over the front walk, with the red brick school behind '
'(state photographs of 2009).',
accn='On the east side of Highway 15. A working school: look from the road, and do not walk the grounds during school hours.',
links=[MD(32623,'State inventory record and photographs'),MD(32624,'State inventory record: Falkner High School'),HM(288787,'Town of Falkner')],
brick='yes',bcol='red',stars='2'),
]

PIN_NOTES={
'tippah-county-courthouse':'On the courthouse roof seen on the aerial, at the state inventory point.',
'old-tippah-county-jail':'On the two-story building seen on the aerial at the state inventory point, across Spring Street from the law enforcement center.',
'old-ripley-post-office':'On the flat-roofed building seen on the aerial at 301 North Main Street.',
'ripley-courthouse-square':'On the store fronts along Main Street on the west side of the square.',
'ss-finger-house-ripley':'On the house at the 106 North Jackson Street address point, seen on the aerial.',
'murry-cole-house-ripley':'On the house at the 307 North Jackson Street address point, seen among trees on the aerial.',
'spight-house-ripley':'On the house at the 403 North Union Street address point, seen on the aerial.',
'cole-thurmond-house-ripley':'On the house at the 202 South Jackson Street address point, seen on the aerial.',
'tippah-county-historical-museum':'At the OpenStreetMap point for the museum building.',
'old-ripley-presbyterian-church':'On the church at the corner of Jackson and Cooper Streets seen on the aerial.',
'falkner-statue-ripley-cemetery':'At the state inventory point in the middle of the cemetery; the statue itself could not be picked out on the aerial.',
'blue-mountain-college':'On the administration building seen on the aerial, by the state inventory point.',
'lowrey-memorial-baptist-church':'On the church roof and tower seen on the aerial.',
'palmer-house-blue-mountain':'On the house at the 111 West Main Street address point, seen on the aerial.',
'hutchins-house-blue-mountain':'On the roof seen among the trees at the 121 North Mountain Street address point.',
'blue-mountain-railroad-depot':'On the building seen on the aerial beside the state inventory point; which roof is the old depot was judged, not confirmed.',
'bank-of-blue-mountain':'On the two-story block west of the tracks that matches the state photographs.',
'antioch-colored-school':'On the schoolhouse roof seen on the aerial at the state inventory point.',
'chalybeate-baptist-church':'On the dome seen on the aerial.',
'falkner-school-arch':'On the school buildings seen on the aerial at the state inventory point.',
}
