#!/usr/bin/env python3
# DeSoto County, Mississippi (Hernando, Horn Lake, Olive Branch, Cockrum), batch ms_grag, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), the
# National Register forms for the Hernando districts and the county's listed houses, the Historical Marker Database, the
# DeSoto County Museum, the City of Olive Branch, the owners' pages for the octagon house, DeSoto County News and a school
# restoration appeal. Every pin was looked at on an aerial picture.
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def NR(n,t): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
SQ=L('National Register form, Hernando Courthouse Square District (PDF)','https://npgallery.nps.gov/GetAsset/e1e19395-24b3-4630-9ee2-fd27a5ae2577')
COM=L('National Register form, Commerce Street Historic District (PDF)','https://npgallery.nps.gov/GetAsset/8239e6ff-24da-4af0-a79f-483a5bf3489c')
NSIDE=L('National Register form, North Side Historic District (PDF)','https://npgallery.nps.gov/GetAsset/ce1a2205-1aa9-4ace-8a14-a601a736d836')
SSIDE=L('National Register form, South Side Historic District (PDF)','https://npgallery.nps.gov/GetAsset/0116262a-13cb-4ee2-a5f9-c325bbbd72fd')
NELM=L('National Register form, North Elm Street Historic District (PDF)','https://npgallery.nps.gov/GetAsset/c5b7342a-b70a-418b-8622-83c91935577f')

BATCH={'key':'ms_grag','label':'Mississippi: DeSoto County','added':'2026-12-27 12:47'}

PLACES=[
N('mon-amour-octagon-house','Mon Amour, the octagon house','Horn Lake','ms','house','standing',34.94303,-90.05873,'exact','view','drive','','c.1844–1854',
'An eight-sided house of three floors, built round one central chimney with six fireplaces. The owners\' own history says Dr. William '
'Nathaniel Raines had it built in 1844, under the direction of William Gwinn, from yellow poplar and bricks made on the place, with '
'the work done by enslaved people. The state inventory dates it to about 1854. The owners call it the oldest octagon house in '
'Mississippi and say the only other one is Longwood in Natchez. It had become run down before it was restored between 1969 and 1972.',
look='White clapboard under a white cupola, with porches that turn the corners of the octagon and a door framed in panes of coloured '
'glass. It stands well back from the road, beyond a pond.',
accn='Off Old Horn Lake Road, Horn Lake. A private home with no public hours; do not drive in. Trees and distance may hide it from the '
'road, which was not checked from the ground.',
links=[MD(6247,'State inventory record and photographs'),L('The owners\' history of the house','https://sites.google.com/view/hornlakeoctagonhouse/home')],
builder='William Gwinn',archw='The owners\' history: built under the direction of William Gwinn',
brick='?',stars='4'),

N('cockrum-school','Old Cockrum School','Cockrum','ms','school','standing',34.80245,-89.81087,'exact','view','drive','','c.1928–1930',
'The country school of the Cockrum community. A newspaper account quoted in a restoration appeal dates it to about 1928 and says it '
'held classes until 1959; the state inventory says about 1930. It was made a Mississippi Landmark in 2013. The Cockrum Civic Center '
'set out to restore it as a community centre, and in 2014 said the roof was leaking. An aerial picture of 2025 shows the roof covered '
'in bright blue; why was not found out.',
look='A long one-story building of red brick under a wide hipped roof with a low dormer, rows of tall windows and a recessed porch with '
'double doors. Survey photographs of 2012 show a stage still inside.',
accn='In Cockrum, where Highway 305 meets Holly Springs Road. Look from the road; ask before going onto the grounds.',
links=[MD(6276,'State inventory record and photographs'),L('Saving the Cockrum School (restoration appeal)','https://www.givegab.com/nonprofits/cockrum-civic-center-inc/campaigns/saving-the-cockrum-school')],
brick='yes',bcol='red',stars='3'),

N('miller-plantation-house','Miller Plantation House','Olive Branch','ms','mansion','standing',34.90631,-89.76812,'exact','view','drive','','c.1849',
'The most sophisticated Greek Revival house in DeSoto County, by the state\'s account: two and a half stories of wood with a tall '
'portico. Whoever built it did not know the rule books well and gave the Corinthian capitals a single row of acanthus leaves where '
'there should be at least two, which the National Register form calls nearly unique in Mississippi. It was listed in 1982.',
look='Fluted columns on eight-sided bases, a small iron balcony over the front door and a five-bay front facing east. Inside, the form '
'describes a circular stair.',
accn='3801 Miller Road, in the north-east of the county. A private home; look from the road. How much shows from the road was not '
'checked.',
links=[MD(6274),L('National Register form, Miller Plantation House (PDF)','https://npgallery.nps.gov/GetAsset/a6eb3ea8-bb84-4593-8cab-1a50bc4e46ef')],
brick='?',stars='3'),

N('felix-labauve-house','Felix LaBauve House','Hernando','ms','house','standing',34.81981,-89.98985,'exact','view','walk','','c.1865–1870',
'The home of Felix LaBauve (1809 to 1879), who came from France, was left an orphan and became one of the county\'s early leaders. He '
'was the first Mississippian to leave money to a university for a lasting scholarship, for orphaned boys of DeSoto County to attend '
'the University of Mississippi. The state dates the cottage to about 1865 and the district form to about 1870. It is a Mississippi '
'Landmark and on the National Register.',
look='A low wooden cottage with a front gallery of arches, a wide oval one in the middle between two round ones, and a round carved '
'vent in each end gable.',
accn='2769 Magnolia Drive. Privately owned; look from the street.',
links=[MD(6191),NR('78003074','National Register, Felix LaBauve House'),SSIDE],
brick='?',stars='3'),

N('dockery-house-hernando','Dockery House','Hernando','ms','house','standing',34.80490,-90.00820,'exact','view','drive','','1876',
'An ornate Victorian Italianate farm cottage of 1876, one story, with its front in the shape of an L. The National Register form says '
'it may be the work of a builder named Andrew Johnson, which is not confirmed. It was restored over 15 years and listed in 2004.',
look='A porch with scrolled brackets round the front and east side, a bay window of paired windows in the front wing and a star cut '
'into a gable vent. The house is raised on brick piers.',
accn='3831 Robertson Gin Road. A private home; look from the road.',
links=[MD(38646),NR('04000901','National Register, Dockery House')],
brick='?',stars='3'),

N('circle-g-ranch','Circle G Ranch','Horn Lake','ms','farm','standing',34.96219,-90.09492,'exact','view','drive','','c.1897–1965',
'The ranch Elvis Presley bought in 1967, where he spent time after his wedding that year. He sold it in 1969 and had it back briefly '
'in 1972. The small house called the Honeymoon Cottage is much older: the National Register form dates it to about 1897 or 1898, '
'remodelled about 1965. Redevelopment has been proposed several times. In September 2025 one proposal for a stadium said it would keep '
'the cottage; it had not yet been put to officials.',
look='A tall white concrete cross, 55 feet high, stands near the lake and can be seen from Highway 301. A long low footbridge crosses '
'the lake, and the barns and stables show wear.',
accn='5921 Goodman Road West. Private property with no public hours; look from Goodman Road or Highway 301 and do not go in.',
links=[NR('100004749','National Register, Circle G Ranch'),L('DeSoto County News on a 2025 proposal for the ranch','https://desotocountynews.com/desoto-county-news/new-dreams-for-circle-g/')],
brick='?',stars='3'),

N('george-banks-house','George Banks House','Hernando','ms','mansion','standing',34.82404,-89.99878,'exact','view','walk','','c.1912',
'George Banks, a cotton planter and merchant, built this house across from one of his cotton gins in what was then the latest style, '
'Neo-Classical. The district form calls it surely the largest and most elaborate house on its stretch of Commerce Street. It says '
'Banks apparently pulled down the house of Edward Orne, one of the town\'s founders, to make room for it.',
look='A two-story white house with a huge porch of Corinthian columns under a pediment, and double front doors set in bevelled and '
'leaded glass.',
accn='564 West Commerce Street, at the corner of Elm Street. A private home; look from the sidewalk.',
links=[MD(6227),COM],
brick='no',stars='3'),

N('hernando-courthouse-square','Hernando\'s courthouse square','Hernando','ms','town','standing',34.82232,-89.99460,'site','public','walk','','c.1892–1940',
'Hernando has been the county seat since 1836. Union troops occupied the town in 1863 and many of its first buildings were destroyed, '
'and later frame stores burned over the years. What rings the courthouse now is the best group of early 20th century commercial '
'buildings in the county, mostly brick stores from about 1892 to 1940.',
look='The form picks out a two-story gable-front store of about 1892 at 2564 Highway 51, a shop at 301 Losher Street with a clock set '
'in a round stained-glass window over its doors, and a front at 2540 Highway 51 marked "1940". Look up at the brick name panels and '
'rows of brick teeth along the parapets.',
accn='City streets and public sidewalks round the courthouse. The buildings are private businesses.',
links=[SQ],
brick='yes',stars='2'),

N('old-first-presbyterian-church-hernando','Old First Presbyterian Church','Hernando','ms','worship','standing',34.82337,-89.98834,'exact','view','walk','','1878',
'A Gothic Revival church of 1878. When the Presbyterian property came up for sale, the Historic DeSoto Foundation bought it to save '
'the church and turn its education building into the DeSoto County Museum, which opened in 2003.',
look='The church stands beside the county museum on East Commerce Street.',
accn='East Commerce Street, next to the DeSoto County Museum at number 111. See it from the street. The museum lists its hours as '
'Tuesday to Saturday, 10 to 5; whether the church itself can be entered was not found.',
links=[MD(6109),L('DeSoto County Museum: how the museum began','https://www.desotomuseum.org/about')],
brick='?',stars='2'),

N('wesson-house-olive-branch','Wesson House','Olive Branch','ms','house','standing',34.96152,-89.82828,'exact','open','walk','','c.1875',
'The house of Ben F. Wesson, the first mayor of Olive Branch, built about 1875 behind his store. The store stood until the middle of '
'the 20th century. The house was left to the city, which took it over in 1991. It is a Mississippi Landmark and one of very few 19th '
'century buildings left in the town.',
look='A one-story wooden cottage in the Queen Anne style, its front in the shape of an L, with cut-off corners on the part that juts '
'forward.',
accn='The south-west corner of Goodman Road and Pigeon Roost Road. The city says the house is open to the public at least once a month '
'and uses the grounds for concerts and other events; check its events calendar.',
links=[L('City of Olive Branch: Wesson House','https://obms.us/244/Wesson-House'),MD(6272)],
hours='At least once a month (city events calendar)',brick='?',stars='2'),

N('baptist-industrial-college-dorm','Baptist Industrial College dormitory','Hernando','ms','school','standing',34.81870,-89.99903,'exact','view','walk','','1925',
'The last building left of the Baptist Industrial College, founded in 1900 by the North Mississippi Baptist Educational Convention. It '
'was the first school in DeSoto County to teach Black students through the twelfth grade, and one of the earliest private schools for '
'Black students in north Mississippi. It taught grammar, music, printing, industrial arts and religion, published a weekly paper, the '
'New Era, and closed in 1960.',
look='A two-story Craftsman building with a hipped roof. A state historical marker for the college stands on Elm Street.',
accn='Elm Street, south of Southern Street; the marker gives 2809 Elm Street. Look from the street. Whether the building is in use was '
'not checked.',
links=[MD(6137),HM(170272,'Baptist Industrial College')],
brick='?',stars='2'),

N('springhill-cemetery-hernando','Springhill Cemetery','Hernando','ms','burial','standing',34.81635,-90.00139,'site','view','walk','','1836',
'The town\'s first public burial ground, for free and enslaved people alike until churches and other groups set up their own. The '
'National Register form calls it the only thing left from the time of first settlement. Ten markers record deaths between 1836 and '
'1850. Many monuments to people freed from slavery have been lost.',
look='Old stones on a grassy hill above Oak Grove Road, some family plots inside iron fences. A newer metal arch at the entrance reads '
'"Springhill Cemetery Est 1836".',
accn='On West Oak Grove Road at College Street, west of the middle of town. It was the town\'s public burial ground; no posted hours or rules for walking in were found, so look from the road unless the gate is open.',
links=[MD(6167,'State inventory record and photographs'),NR('12000430','National Register, Springhill Cemetery'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/6167.pdf')],
brick='no',stars='2'),

N('hernando-water-tower','Hernando Water Tower','Hernando','ms','water','standing',34.82270,-89.99229,'exact','view','walk','','c.1930',
'A riveted steel water tank of the kind many towns put up in the early 20th century, about 100 feet tall and holding 50,000 gallons. '
'The Pittsburgh-Des Moines Steel Company designed and built it. It was made a Mississippi Landmark in 2009 and listed on the National '
'Register in 2013.',
look='A pale tank with a pointed cap and a round bottom on four braced legs, with a catwalk round it and HERNANDO painted on the '
'side. A 2024 photograph shows rust streaks on it.',
accn='North-west corner of Losher Street and Church Street. Look from the street; do not climb.',
links=[MD(6152,'State inventory record and photographs'),NR('13000736','National Register, Hernando Water Tower'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/6152.pdf')],
builder='Pittsburgh-Des Moines Steel Company',archw='State inventory and National Register form: designed and built by the Pittsburgh-Des Moines Steel Company',
brick='no',stars='2'),

N('robertson-yates-house','Robertson-Yates House','Hernando','ms','house','standing',34.78626,-90.02332,'exact','view','drive','','c.1850',
'A rare kind of house for the Mississippi countryside: two stories with the hall and stairs down one side. The family places its '
'building about 1849 or 1850, for John and Susan Robertson, whose plantation lay along the DeSoto and Panola Plank Road. It was '
'remodelled about 1897 with Queen Anne trim. The National Register form says traces of the old road can still be seen on the place.',
look='A two-story weatherboard house with a three-bay front and a later porch.',
accn='5000 Robertson Gin Road. A private home; look from the road.',
links=[MD(36038),NR('03000554','National Register, Robertson-Yates House'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/36038.pdf')],
brick='?',stars='2'),

N('elcaya-hall-hernando','Elcaya Hall','Hernando','ms','house','standing',34.82396,-89.99782,'exact','view','walk','','1898',
'A late Victorian house on West Commerce Street. The state inventory dates it to 1898; the district form only places it between about '
'1890 and 1909.',
look='A two-story wooden house with a one-story wing on the east, a dormer with diamond panes, an upper porch closed in with glass and '
'double front doors with stained glass.',
accn='480 West Commerce Street. A private home; look from the sidewalk.',
links=[MD(6225),COM],
brick='?',stars='2'),

N('shadow-hill-hernando','Shadow Hill','Hernando','ms','house','standing',34.82639,-89.99724,'exact','view','walk','','c.1880',
'The largest house in the North Elm Street Historic District, built about 1880 and set far back on a lot many times the size of its '
'neighbours.',
look='A two-story white weatherboard house with green shutters, brick chimneys and a porch on square columns, with an arched vent in '
'one gable and an oval one in another. Tall trees screen it.',
accn='2310 Elm Street North. A private home; look from the street.',
links=[MD(6128,'State inventory record and photographs'),NELM],
brick='some',stars='2'),

N('mosley-house-hernando','Mosley House, the Hernando Academy','Hernando','ms','house','standing',34.82551,-89.99165,'exact','view','walk','','c.1850',
'A two-story wooden house of about 1850, also listed by the state under the name Hernando Academy. It first had a cross gable and a '
'one-story porch; some time after the 1930s these were made into the tall temple front it has now.',
look='Two rows of windows five across, a two-story porch on square panelled columns, and a front doorway with narrow double doors and '
'sidelights.',
accn='120 West Valley Street. A private home; look from the street.',
links=[MD(6215),NSIDE],
brick='?',stars='2'),

N('norvell-kerr-house','Norvell-Kerr House','Olive Branch','ms','house','standing',34.96296,-89.82992,'exact','view','walk','','1928',
'A house of 1928 with a steep roof and a little old-English dress, on the main road through old Olive Branch. State survey photographs '
'of 1985 show it already in use as a business.',
look='Pale stucco walls under a steep red roof with two small dormers, and a front door under a gable crossed with timbers.',
accn='9039 Pigeon Roost Road. Private; look from the street. What is in it now was not checked.',
links=[MD(6270,'State inventory record and photographs')],
brick='no',stars='2'),

N('bridgeforth-lamb-store','Bridgeforth-Lamb Store','Olive Branch','ms','shop','standing',34.99014,-89.86133,'exact','view','drive','','c.1890',
'A one-story country store of about 1890 at Mineral Wells. The state inventory gives its name and date and little else.',
look='A small one-story building under a red roof beside Lamb Road.',
accn='7275 Lamb Road, Mineral Wells. Private; look from the road.',
links=[MD(6275)],
brick='?',stars='2'),
]

PIN_NOTES={
'mon-amour-octagon-house':'On the white cupola and roof seen on the aerial east of Old Horn Lake Road, past a pond; the state inventory point is about 900 m off.',
'cockrum-school':'On the schoolhouse roof seen on the aerial, covered in blue in 2025.',
'miller-plantation-house':'On the house at the 3801 Miller Road address point, seen on the aerial; the state inventory point is about 1 km north.',
'felix-labauve-house':'On the house at 2769 Magnolia Drive seen on the aerial.',
'dockery-house-hernando':'On the house at 3831 Robertson Gin Road seen on the aerial.',
'circle-g-ranch':'On the Honeymoon Cottage seen on the aerial.',
'george-banks-house':'On the house at 564 West Commerce Street seen on the aerial.',
'hernando-courthouse-square':'On the store fronts at 301 Losher Street, on the south side of the courthouse square.',
'old-first-presbyterian-church-hernando':'On the church building next to the county museum, seen on the aerial.',
'wesson-house-olive-branch':'On the roof seen among trees at the south-west corner of Goodman and Pigeon Roost roads.',
'baptist-industrial-college-dorm':'On the hip-roofed building on Elm Street seen on the aerial, near the marker.',
'springhill-cemetery-hernando':'On the burial hill above Oak Grove Road.',
'hernando-water-tower':'On the tower seen on the aerial at Losher and Church streets.',
'robertson-yates-house':'On the house at 5000 Robertson Gin Road seen on the aerial.',
'elcaya-hall-hernando':'On the house at 480 West Commerce Street seen on the aerial.',
'shadow-hill-hernando':'On the house at 2310 Elm Street seen on the aerial.',
'mosley-house-hernando':'On the house at 120 West Valley Street seen on the aerial.',
'norvell-kerr-house':'On the house at 9039 Pigeon Roost Road seen on the aerial.',
'bridgeforth-lamb-store':'On the red-roofed building seen on the aerial at Lamb Road.',
}
