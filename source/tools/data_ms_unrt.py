#!/usr/bin/env python3
# Washington County, Mississippi (Greenville, Leland, Hollandale, Lake Washington), batch ms_unrt, December 27, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs),
# National Register forms served by the same department, the Historical Marker Database (marker texts and photographs),
# Visit Greenville, the Belmont's own tour page and Wikipedia. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
GVL=DIST(228,'Greenville Commercial Historic District boundary increase')
VG=L('Visit Greenville: temples, churches and cemeteries','https://visitgreenville.org/things-to-do/historic-locale/historic-temples-churches-cemeteries/')

BATCH={'key':'ms_unrt','label':'Mississippi: Washington County','added':'2026-12-27 02:05'}

PLACES=[
N('st-johns-church-ruins-glen-allan','St. John\'s Episcopal Church ruins','Glen Allan','ms','worship','ruins',33.01181,-91.05104,'exact','public','walk','cemeteries','1852–1904',
'The brick shell of the first Episcopal church in the Delta, standing among the graves above Lake Washington. The state marker says '
'it was built from 1852 to 1856 on land Johnathan McCaleb gave in 1844, that lead from its windows was made into bullets in the '
'Civil War, and that a tornado wrecked it in 1904. The county tourism bureau dates it to about 1830 instead.',
look='Red brick walls and buttresses with patches of old render. The front still stands high, with a pointed doorway and a round '
'window opening you can see the sky through; lower walls and piers outline the rest of the church. An aerial picture of June 2025 '
'shows the ruin in mown grass with a gravel drive round it.',
accn='In Greenfield Cemetery (the name on the iron arch; the tourism bureau calls it Evergreen), on Eastside Lake Washington Road '
'about 0.1 mile east of Cordell Road. The marker stands at the gate. Who owns the cemetery was not checked; the county tourism bureau lists it among the places to visit. Go in '
'daylight, keep off the old walls and respect the graves.',
links=[HM(154738,'St. John\'s Church'),VG],conf='mixed',
th=L(33.01203,-91.05050),thn='The cemetery gate on Eastside Lake Washington Road, where the state marker stands',
brick='yes',bcol='red',stars='4',starsw='Gothic brick church ruins standing in a Delta cemetery'),

N('mount-holly-ruins-lake-washington','Mount Holly ruins','Foote','ms','mansion','ruins',33.09524,-91.03649,'exact','view','drive','burned','c.1855–2015',
'A very large brick villa built for Margaret Johnson Erwin Dudley on Lake Washington, later the home of the Foote family. The '
'National Register form dates it to about 1855 and the state inventory to about 1859. It burned on June 17, 2015, and was left as '
'bare brick walls.',
look='Before the fire it was a two-story red brick house of about 30 rooms with arched loggias, an iron balcony and tall panelled '
'chimneys, in a design taken from a published villa by Calvert Vaux. Aerial pictures of 2021 and 2023 show the walls standing in '
'a belt of trees. By June 2025 leaves and vines hid most of them; how much still stands was not checked.',
accn='Private property between Eastside Lake Washington Road and Highway 1. The ruins may not show from the road, and burned walls '
'can fall. Do not walk in without the owner\'s permission. Who owns it now was not checked.',
links=[W('Mount Holly (Foote, Mississippi)'),NR(29848),MD(29848),L('Preservation in Mississippi on the 2015 fire','https://misspreservation.com/2015/06/17/sad-news-from-lake-washington/')],
brick='yes',bcol='red',stars='3'),

N('chatham-round-cotton-house','Round cotton house at Chatham','Chatham','ms','barn','standing',33.10054,-91.09770,'exact','view','drive','','c.1920',
'A round wooden building where the Stein family\'s planters stored hand-picked cotton until a suction pipe carried it over to the '
'Stein gin. The state marker says it was built about 1920; the state inventory, which calls it a round barn, says about 1929 and '
'that it is the only one of its kind in Mississippi.',
look='A many-sided drum of weathered boards under a tin roof with a little cupola on top, with a taller wooden wing beside it. The '
'marker says it is divided into sixteen pie-shaped rooms. State photographs of 2011 show it weathered but whole, and an aerial '
'picture of August 2025 shows the roof still on.',
accn='At the southeast corner of Stein Road and Leota Road near Chatham. It stands close to the road; look from there. Private '
'property: do not go in without permission.',
links=[HM(154744,'Cotton Storage House'),MD(29857)],conf='mixed',
brick='no',bcol='none',stars='4',starsw='A round sixteen-room cotton house, the only one the state lists'),

N('belmont-wayside','Belmont','Wayside','ms','mansion','standing',33.27082,-91.03250,'exact','open','drive','','c.1857',
'A brick plantation house built about 1857 for William W. Worthington, one of the few houses from before the Civil War still '
'standing in the Delta. It has been a hunting lodge since 1946 and now takes overnight guests, weddings and tours.',
look='Two stories of brick under a low hipped roof, with a two-tiered Italianate porch across the middle of the front, pilasters '
'at the corners and six chimneys. The tour page says visitors see the whole house.',
accn='3498 Highway 1 South. Guided one-hour tours by appointment only: $30 a person, $25 each for groups of eight or more, at most '
'15 people (the house\'s tour page, read December 2026). Do not drive in without a booking.',
hours='Guided tours by appointment only, between 11:30 a.m. and 2:30 p.m.',
links=[L('The Belmont: guided tours','https://www.thebelmont1857.com/tours'),NR(29743),MD(29743),W('Belmont Plantation (Wayside, Mississippi)')],
brick='yes',stars='3'),

N('erwin-house-mount-locust-lake-washington','Erwin House (Mount Locust)','Erwin','ms','house','standing',33.10390,-91.04726,'exact','view','drive','','c.1830',
'A planter\'s cottage on the north side of Lake Washington, begun in 1830 by Junius R. Ward and passed to the Erwin family. The '
'National Register form of 1975 believed it the oldest building still standing in Washington County.',
look='A low white house, five bays wide, with a long gallery under the roof slope and brick chimneys on the gable ends. Under the '
'clapboards it is built of dressed logs. The form describes an open stair and original mantels inside; the interior was not '
'checked since.',
accn='A private home near Erwin, off Highway 1. Look from the public road only.',
links=[NR(29850),MD(29850)],
brick='no',stars='3'),

N('linden-glen-allan','Linden','Glen Allan','ms','mansion','standing',33.04900,-91.03095,'exact','view','drive','','c.1914',
'A big Colonial Revival house put up about 1914 by P. L. Mann, a planter, on the site of the first permanent home in Washington '
'County. The National Register form attributes the design to E. N. Alger and H. H. Davis.',
look='Tan brick, two and a half stories, with a full-width pedimented portico on pairs of fluted Ionic columns, a red tile roof '
'and side porches, one of them a carriage entrance. The 1982 form says the original hardware and silk wall coverings were still '
'inside; the interior was not checked since.',
accn='On Lake Washington Road, about a mile north of Glen Allan. Wikipedia says it has been a bed and breakfast; whether it still '
'takes guests was not checked. Otherwise look from the road.',
links=[NR(29855),MD(29855),W('Linden (Glen Allan, Mississippi)')],
arch='E. N. Alger; H. H. Davis',archw='National Register form: attributed to E. N. Alger of Huntington, West Virginia, and H. H. Davis of Vicksburg',
brick='no',bcol='buff',stars='2'),

N('jackson-bridge-sunflower-river','Jackson Bridge over the Big Sunflower River','Hollandale','ms','bridge','standing',33.18415,-90.68608,'exact','view','drive','','1940',
'The old steel truss bridge that carries Highway 12 across the Big Sunflower River at the county line east of Hollandale, built '
'in 1940. The state highway department let a contract in 2024 for a new bridge alongside, so the old one may not last.',
look='A long riveted steel truss on concrete piers high above brown water. It was still in place in an aerial picture of June 2025, '
'with the new crossing under construction beside it. Whether it has been closed or taken down since was not checked.',
accn='A state highway. Do not stop on the bridge or in the work area; look from wherever you can safely and legally pull off.',
links=[MD(29823,'State inventory record and photographs'),L('Mississippi Department of Transportation plans for the replacement (PDF)','https://mdot.ms.gov/bidsystem_data/20241107/PLANDATA/106109301000.pdf')],
brick='no',bcol='none',stars='2'),

N('hebrew-union-temple-greenville','Hebrew Union Temple','Greenville','ms','synagogue','standing',33.40982,-91.06071,'exact','open','walk','','1906',
'Greenville\'s temple, built in 1906 on the site of an earlier one dedicated in 1880. It was designed by H. A. Overbeck of Dallas '
'and also houses the Century of History Museum.',
look='Tan brick on a raised basement, a tall portico on paired stone Ionic columns around a great arched entrance, a Star of David '
'window in the gable and a copper-topped dome. The stained glass is the thing to ask to see.',
accn='504 Main Street. No page read gives visiting times; the tourism bureau lists the telephone number 662-332-4153.',
hours='?',
links=[VG,MD(29574),GVL],
arch='H. A. Overbeck',archw='National Register district form: Architect: H.A. Overbeck, Dallas, TX',
brick='no',bcol='buff',stars='3'),

N('st-joseph-catholic-church-greenville','St. Joseph Catholic Church','Greenville','ms','worship','standing',33.41031,-91.06162,'exact','view','walk','','1907–1908',
'The Gothic Revival church of Greenville\'s Catholic parish, dedicated in November 1908. The district form and the tourism bureau '
'credit its design to the pastor, Father Paul John Korstenbroeck, a Dutchman who had studied architecture; the state inventory '
'says it is documented as the work of the architect Theodore Brune.',
look='Tan brick with a central tower, a slate steeple topped by a copper cross, two smaller spires with copper roofs, a rose '
'window and pointed arches. The stained glass came from the Munich studio of Emil Frei. The inside has been much remodeled.',
accn='412 Main Street. See it from the sidewalk. Service and visiting times were not checked.',
links=[MD(29571),GVL,VG],conf='mixed',
arch='Theodore Brune; Paul John Korstenbroeck',archw='State inventory: said to be designed by Father Korstenbroeck but documented as designed by Theodore Brune; the district form names Korstenbroeck',
brick='no',bcol='buff',stars='3'),

N('first-national-bank-greenville','Old First National Bank of Greenville','Greenville','ms','bank','standing',33.41110,-91.06310,'exact','view','walk','','1903',
'The bank\'s home of 1903, designed by Barber and Kluttz of Knoxville. The city has since used it for its municipal court.',
look='A Neo-Classical front: a recessed porch with Ionic columns under a carved pediment, a rough stone base, pale pressed brick '
'and grey Tennessee marble trim. The 1978 form describes colored art glass over the tall windows, a skylight, a marble teller '
'screen and two brick fireplaces inside; the interior was not checked since.',
accn='302 Main Street, at Walnut Street. See it from the sidewalk. It is a city building; its public hours were not checked.',
links=[NR(29738),MD(29738)],
arch='Barber and Kluttz',archw='National Register form: designed by the architectural firm of Barber and Kluttz of Knoxville, Tennessee',
brick='no',bcol='buff',stars='3'),

N('bank-of-washington-greenville','Bank of Washington Building','Greenville','ms','bank','standing',33.41158,-91.06261,'exact','view','walk','','1903',
'A small Beaux Arts bank of 1903. The bank closed in 1914, in the hard years after the boll weevil came, and the building then '
'housed a cotton broker, a radio station and offices.',
look='Two stories of yellow brick on a corner, with pedimented end bays, Ionic pilasters, round-headed windows with stained glass '
'above them and little balustrades under the corner windows. The 1987 form says the coffered banking ceiling and the vault '
'survived inside; not checked since.',
accn='120 South Poplar Street. A private building: see it from the sidewalk.',
links=[NR(29576),MD(29576)],
brick='no',bcol='buff',stars='2'),

N('temple-building-delta-democrat-times','Temple Building (old Delta Democrat-Times)','Greenville','ms','shop','standing',33.41135,-91.06508,'exact','view','walk','','c.1881',
'One of the oldest business blocks left downtown, at the foot of the levee. A Masonic lodge met upstairs until 1914, and from '
'1943 it was the office of the Delta Democrat-Times, whose editor Hodding Carter won a Pulitzer Prize in 1946 for editorials '
'urging racial and religious tolerance.',
look='Two stories of red brick with arched, hooded windows upstairs and cast-iron columns at street level. The old stair hall door '
'on the Walnut Street side keeps its transom and turned columns in the 1980 photographs. The marker stands on the corner.',
accn='201–203 Main Street at South Walnut Street. See it from the sidewalk; its present use was not checked.',
links=[NR(29723),HM(89803,'Where Main Street Meets the River'),W('Old Delta Democrat Times Building')],
brick='yes',bcol='red',stars='2'),

N('fire-station-no-1-greenville','Old Fire Station No. 1','Greenville','ms','fire','standing',33.41158,-91.06403,'exact','view','walk','','c.1915',
'Built about 1915 as a cotton factor\'s office, then bought by the city and made into a fire station in the late 1920s or early '
'1930s. It has been a Mississippi Landmark since 1994.',
look='Two stories of orange brick in a Mission manner: a green tile hood across the top of the front, a stepped parapet, the '
'arched door the engines used and a panel reading FIRE STATION No. 1.',
accn='218 Main Street. See it from the sidewalk. A form of 2012 calls it a museum; whether it opens now was not checked.',
links=[GVL,MD(29728)],
brick='some',bcol='mixed',stars='2'),

N('greenville-yazoo-mississippi-valley-depot','Greenville Yazoo & Mississippi Valley depot','Greenville','ms','rail','standing',33.40877,-91.05538,'exact','view','walk','stations','c.1905–1910',
'The city\'s brick passenger depot, on the line that reached Greenville in the 1880s. The district form dates it to about 1905 and '
'the state inventory to 1910; it was remodeled in 1945 and served passengers until 1965.',
look='A long one-story brick station under a wide, bell-shaped hip roof, beside the old tracks. State photographs of 2010 show it '
'disused with some windows boarded; its present state inside was not checked.',
accn='738 Washington Avenue. Look from the street. It is under a preservation easement; who owns it was not checked. Stay off '
'the tracks.',
links=[MD(29608),GVL],conf='mixed',
brick='yes',bcol='red',stars='2'),

N('greenville-carousel-bass-school','Armitage Herschell carousel in the old Greenville High School','Greenville','ms','amuse','standing',33.40405,-91.05375,'site','open','walk','','c.1899–1914',
'A portable wooden carousel that Eli Wineman brought to Greenville in 1901. Harry Crockett, a Black businessman, ran it until '
'1954; a women\'s club then bought it for a children\'s park. Restored, it has run since 2007 in the gymnasium of the old high '
'school of 1914, now an arts center.',
look='Small white horses and painted sleighs with nursery-rhyme scenes under a striped canopy, and beside it the little steam '
'engine that first drove it. The school outside is red brick with a tall colonnade, by R. H. Hunt of Chattanooga.',
accn='E.E. Bass Cultural Arts Center, 323 South Main Street, 662-332-2246. The county tourism bureau lists carousel rides on '
'Saturdays from 3 to 5 p.m. and private rentals; call before you go.',
hours='?',
links=[NR(29598),MD(29598),MD(32794,'State inventory record for the school'),L('Visit Greenville: museums for children','https://visitgreenville.org/things-to-do/deltas-museum-mile-2/for-kids/')],
arch='R. H. Hunt',archw='State inventory, of the school building: designed by architect R.H. Hunt of Chattanooga',
brick='yes',bcol='red',stars='3'),

N('wetherbee-house-greenville','Wetherbee House','Greenville','ms','house','standing',33.41065,-91.06006,'exact','view','walk','','c.1880',
'A small cottage built about 1880, the last house left on Washington Avenue, the main street of downtown.',
look='One story of white clapboards on brick piers behind a picket fence, with a verandah and floor-length windows. Across the back '
'of the lot stands a brick carriage house with arched openings.',
accn='503 Washington Avenue. A preservation easement covers it. See it from the sidewalk; who owns it was not checked.',
links=[NR(29584),MD(29584)],
brick='some',bcol='red',stars='2'),

N('leland-post-office-mural','Leland Post Office','Leland','ms','post','standing',33.40465,-90.89791,'exact','open','walk','','1938',
'Leland\'s post office of 1938, with a New Deal mural over the postmaster\'s door: "Ginning Cotton" by Stuart R. Purser, put up '
'in 1940.',
look='Buff brick in the Colonial Revival style with a wooden cupola, granite steps and a stone eagle over the door. In the lobby, '
'the mural, marble wainscot and a terrazzo floor.',
accn='204 North Broad Street. Go in during the post office\'s lobby hours, which were not checked.',
hours='?',
links=[NR(29884),MD(29884),W('U.S. Post Office (Leland, Mississippi)')],
brick='no',bcol='buff',stars='2'),

N('leland-masonic-temple-theater','Temple Theater and Masonic Hall','Leland','ms','theatre','standing',33.40586,-90.89684,'exact','view','walk','','1930',
'A picture house with the Masonic lodge upstairs, built in 1930 to a design by Claude F. Lindsley. A district form of 2004 says '
'films no longer showed there.',
look='An Art Deco front with a pointed marquee over two pairs of doors and tall paired, reeded columns framing a recessed entrance '
'with zigzag ornament in concrete.',
accn='402 North Broad Street. See it from the sidewalk. Its present use was not checked.',
links=[DIST(184,'Leland Historic District'),MD(29891)],
arch='Claude F. Lindsley',archw='National Register district form: Archt: Claude F. Lindsley',
brick='?',stars='2'),

N('downtown-hollandale','Downtown Hollandale historic district','Hollandale','ms','town','standing',33.16876,-90.85425,'site','public','walk','','1902–1945',
'The business street of a town that grew up after the railroad arrived in 1882. The National Register form (2013) counts 18 '
'buildings along Washington Street between East Avenue and Morgan Avenue.',
look='Low brick storefronts. Look for the Bank of Hollandale of 1902 at 101 Washington Street West, with its date in the '
'pediment; the City Drugs building of about 1909 on the corner at number 100; and the Holland and Hays building of 1904 at '
'number 111 with its cast-iron pilasters. Their condition now was not checked on the ground.',
accn='See it from the sidewalks, with street parking. The buildings are private.',
links=[DIST(239,'Hollandale Downtown Historic District')],
brick='some',bcol='mixed',stars='2'),
]

PIN_NOTES={
'st-johns-church-ruins-glen-allan':'On the ruin itself, seen on a government aerial picture of June 2025.',
'mount-holly-ruins-lake-washington':'On the burned walls as they showed on aerial pictures of 2021 and 2023; trees hide them on newer ones.',
'chatham-round-cotton-house':'On the round roof, seen on a government aerial picture of August 2025.',
'belmont-wayside':'On the house, seen on the aerial.',
'erwin-house-mount-locust-lake-washington':'On the house, seen on the aerial among trees.',
'linden-glen-allan':'On the red tile roof, seen on the aerial.',
'jackson-bridge-sunflower-river':'On the old bridge, seen on a government aerial picture of June 2025.',
'hebrew-union-temple-greenville':'On the dome, seen on the aerial.',
'st-joseph-catholic-church-greenville':'On the church, seen on the aerial.',
'first-national-bank-greenville':'The state inventory\'s point, on the building on the aerial.',
'bank-of-washington-greenville':'On the building by the alley off South Poplar Street, as the form describes it.',
'temple-building-delta-democrat-times':'On the corner building at Main and South Walnut Streets, seen on the aerial.',
'fire-station-no-1-greenville':'The state inventory\'s point, on a building on the aerial.',
'greenville-yazoo-mississippi-valley-depot':'On the depot\'s hip roof beside the tracks, seen on the aerial.',
'greenville-carousel-bass-school':'On the old school; which wing holds the carousel was not checked.',
'wetherbee-house-greenville':'On the house, seen on the aerial.',
'leland-post-office-mural':'On the post office, seen on the aerial.',
'leland-masonic-temple-theater':'On the building at the street address, seen on the aerial.',
'downtown-hollandale':'In the middle of the district\'s stores on Washington Street.',
}
