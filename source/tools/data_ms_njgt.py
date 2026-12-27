#!/usr/bin/env python3
# Lowndes County, Mississippi (Columbus and the country round it), batch ms_njgt, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs) and National
# Register forms, Main Street Columbus's downtown walking tour, the Columbus Spring Pilgrimage pages, The Commercial
# Dispatch and Wikipedia. Pins were looked at on Esri satellite pictures and, for the two old county bridges, on USDA
# aerials of July 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n): return L('Mississippi historic resources inventory record','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
WALK=L('Main Street Columbus, historic walking tour','https://www.columbusmainstreet.com/historic-walking-tour')
PILG=L('Columbus Spring Pilgrimage, tour schedule','https://pilgrimage.visitcolumbusms.org/')
CHURCHTOUR=' The Spring Pilgrimage church tour includes it (April 3, 2027, 9 a.m. to noon, and April 6, 2 to 5 p.m.). Service times not checked.'

BATCH={'key':'ms_njgt','label':'Mississippi: Lowndes County','added':'2026-12-27 01:42'}

PLACES=[
N('downtown-columbus-ms','Downtown Columbus historic district','Columbus','ms','town','standing',33.49478,-88.42800,'site','public','walk','','c.1830–1940s',
'The business streets of the Lowndes County seat. Main Street Columbus says much of downtown burned in two fires in 1854, so most '
'buildings date from between the mid 1850s and 1910. The Central Commercial district has been on the National Register since 1980.',
look='Walk Main Street, Fifth Street and Market Street. The walking tour points out the Odd Fellows Building, the Merchants and '
'Farmers Bank of 1903, Lawyer’s Row of 1857 to 1859 across from the courthouse, the 1903 City Hall and Catfish Alley, the block of '
'Fourth Street that was a Black business quarter from at least 1891.',
accn='Public sidewalks and street parking. The buildings are businesses, homes and public offices.',
links=[WALK],
brick='some',bcol='mixed',stars='3'),

N('white-arches-columbus-ms','White Arches (Harris-Banks House)','Columbus','ms','mansion','standing',33.48835,-88.43109,'exact','view','walk','','c.1857',
'A white wooden house built between 1857 and 1861 by the planter Jeptha Vining Harris, mixing Italianate, Gothic and Greek '
'Revival. The National Register form calls it the most distinctive Italianate house in Columbus and one of the most elaborately '
'detailed.',
look='An eight-sided tower stands over the front door, ringed with shutters and topped by a railing. Below are porches with slender '
'eight-sided posts and lacy sawn woodwork.',
accn='122 Seventh Avenue South. A private house: see it from the sidewalk. The Spring Pilgrimage opens it on some afternoons (the '
'2027 schedule lists April 2, 5, 8 and 10, 2 to 5 p.m., with tickets).',
links=[PROP(19616),MD(19616),PILG],
brick='no',stars='4',starsw='an eight-sided tower over lacy 1850s porches'),

N('rosedale-columbus-ms','Rosedale (W. W. Topp House)','Columbus','ms','mansion','standing',33.48022,-88.42049,'exact','view','walk','','c.1855',
'An Italian villa of about 1855, built of brick, stuccoed and scored to look like stone, with a square three-story tower in the '
'middle of its front. The National Register form says it follows a published design by the Philadelphia architect Samuel Sloan.',
look='The tower with its arched windows and iron balcony, the bracketed eaves, and a porch with a red roof and sawn railings. The '
'house stands far back behind a meadow and a curving drive.',
accn='At the south end of South Ninth Street. A private house: look from the road and do not go up the drive. Tour days not checked.',
links=[PROP(19673),MD(19673),L('Wikipedia',W('Rosedale (Columbus, Mississippi)')[1])],
arch='Samuel Sloan',archw='The National Register form: based on a design Samuel Sloan published in The Model Architect (1852).',
brick='no',bcol='maybe',stars='3'),

N('temple-heights-columbus-ms','Temple Heights','Columbus','ms','mansion','standing',33.50081,-88.42449,'exact','view','walk','','1837–c.1854',
'Richard T. Brownrigg built a plain two-story frame house here in 1837. About 1854 giant Doric columns were wrapped round three '
'sides, turning it into a temple-fronted house the National Register form calls unique in Mississippi.',
look='Tall white columns on a steep terraced corner lot, a carved frieze with triglyphs (the grooved blocks under the roof), and '
'diamond-patterned glass round the doors.',
accn='515 Ninth Street North, at Sixth Avenue North. A house: see it from the street. Tour days not checked.',
links=[PROP(19684),MD(19684)],
trig='yes',legow='The National Register form: a portico "with its stylized triglyphed frieze".',
brick='no',stars='3'),

N('errolton-columbus-ms','Errolton (Weaver House)','Columbus','ms','house','standing',33.49226,-88.43075,'exact','view','walk','','1854',
'A wooden town house built in 1854 for the planter William B. Weaver, taking in two rooms of an earlier house that had partly '
'burned. It crosses a classical square house with Gothic ornament.',
look='A two-story porch across the whole front: six thin eight-sided columns joined by pointed arches, with trefoils and '
'quatrefoils cut into the woodwork. The glass round the front doors is ruby red.',
accn='216 Third Avenue South. A private house: see it from the sidewalk.',
links=[PROP(19483),MD(19483)],
brick='some',bcol='red',stars='3'),

N('stephen-d-lee-house-columbus','Stephen D. Lee House and museum','Columbus','ms','house','standing',33.49840,-88.42558,'exact','open','walk','','1847',
'Built about 1847 for Major Thomas Blewett. His granddaughter lived here with her husband, the Confederate general Stephen D. Lee, '
'who became the first president of what is now Mississippi State University. The house later served the high school and is now a '
'museum.',
look='A two-story brick house with a lacy cast-iron front porch. Inside are period furnishings, a Civil War collection and the '
'Florence McLeod Hazard local history museum.',
accn='316 Seventh Street North. Wikipedia says it is open for tours on Fridays; check before going. The Spring Pilgrimage opens it '
'on April 1, 4, 7 and 9, 2027, 2 to 5 p.m.',
hours='?',
links=[MD(19683),PROP(19683),PILG,L('Wikipedia',W('Stephen D. Lee House')[1])],
arch='James Lull',archw='The Columbus Spring Pilgrimage page: "Architect James Lull created a classical design for Major Thomas Blewett."',
brick='yes',bcol='red',stars='3'),

N('tennessee-williams-home-columbus-ms','Tennessee Williams Home (old St. Paul’s Rectory)','Columbus','ms','house','standing',33.49454,-88.43035,'exact','open','walk','','c.1876',
'The rectory of St. Paul’s Episcopal Church, built about 1876, where the playwright Tennessee Williams spent part of his childhood. '
'It was moved to Main Street in 1995 and is now the city’s welcome center.',
look='A Victorian house with steep gables and stick-style woodwork under a red roof. Inside are antiques, exhibits and a gift shop.',
accn='300 Main Street. It serves as the Columbus welcome center. Opening times not checked.',
hours='?',
links=[MD(21319),WALK],
brick='no',stars='2'),

N('st-pauls-episcopal-columbus-ms','St. Paul’s Episcopal Church','Columbus','ms','worship','standing',33.49354,-88.42941,'exact','view','walk','','1856–1859',
'A brick Gothic church begun in 1856 and finished in 1859.',
look='A dark red brick tower crowded with pointed pinnacles, and more of them along the side walls. The Pilgrimage page points to '
'historic stained glass, including a Tiffany window of the risen Christ.',
accn='318 College Street (Second Avenue South). See the outside from the sidewalk.'+CHURCHTOUR,
links=[MD(19161),PILG],
brick='yes',bcol='red',stars='3'),

N('first-presbyterian-columbus-ms','Main Street Presbyterian Church (old First Presbyterian)','Columbus','ms','worship','standing',33.49586,-88.42555,'exact','view','walk','','1884–1885',
'A High Victorian Gothic church of 1884 and 1885, added to in 1913, 1944 and 1966. The state inventory says it may have been built '
'from a mail-order church plan by Benjamin D. Price.',
look='Red brick banded in other colors, pointed windows and a corner tower with a steep dark spire.',
accn='At Main and Seventh Streets. See the outside from the sidewalk.'+CHURCHTOUR,
links=[MD(21280),PILG],
brick='yes',bcol='red',stars='3'),

N('first-methodist-columbus-ms','First United Methodist Church','Columbus','ms','worship','standing',33.49496,-88.42658,'exact','view','walk','','1860–1877',
'Begun in 1860, interrupted by the Civil War, largely finished in 1866 and dedicated in 1877. It replaced a church that burned in '
'1858. The Pilgrimage page says the unfinished building served as a hospital in the war.',
look='A tall brick front with round-headed windows, a small rose window and a steeple. The sanctuary is upstairs, with its curved '
'wooden pews and stained glass.',
accn='602 Main Street. See the outside from the sidewalk.'+CHURCHTOUR,
links=[MD(20684),PILG],
brick='yes',bcol='red',stars='3'),

N('annunciation-church-columbus-ms','Church of the Annunciation','Columbus','ms','worship','standing',33.49419,-88.42404,'exact','view','walk','','1863–1878',
'The oldest Catholic church in northeast Mississippi. The cornerstone was laid in 1863, the design by Father Jean Baptiste Mouton '
'was modeled on the Sainte-Chapelle in Paris, and war and hard times stretched the work over fifteen years.',
look='A pale Gothic front with a round window, buttresses and pinnacles. Inside are a vaulted, star-painted ceiling, an altar carved '
'by a Benedictine brother and stained glass from St. Louis.',
accn='808 College Street (Second Avenue South). See the outside from the sidewalk.'+CHURCHTOUR,
links=[MD(19165),PILG],
arch='Jean Baptiste Mouton',archw='Mississippi historic resources inventory: "the church was designed Father Jean Baptiste Mouton".',
brick='?',stars='3'),

N('callaway-hall-columbus-ms','Callaway Hall, Mississippi University for Women','Columbus','ms','school','standing',33.49483,-88.41850,'exact','view','walk','','1860',
'The oldest building at Mississippi University for Women, built in 1860.',
look='A long Gothic brick building with steep gables and a tall eight-sided clock tower under a dark onion-shaped cap.',
accn='On the university campus, along College Street. See the outside from the grounds or the street; it is a university building. '
'Visitor parking rules not checked.',
links=[MD(19637)],
brick='yes',bcol='red',stars='3'),

N('columbus-light-artillery-armory','Old city armory and fire station','Columbus','ms','gov','standing',33.49595,-88.42724,'exact','view','walk','','before 1885–1903',
'The north building was put up before 1885 as the armory of the Columbus Light Artillery, and the south one in 1903 as the city '
'fire station. Main Street Columbus says the armory is the only 19th century city militia armory known to survive in Mississippi.',
look='Two low brick buildings behind City Hall: the armory with pointed Gothic details, the fire station with round arches. The '
'openings of the old stable doors for the fire horses can still be seen.',
accn='115 Sixth Street North. The buildings are now condominiums: see them from the street.',
links=[MD(21270),MD(21269),WALK],
brick='?',stars='2'),

N('masonic-temple-columbus-ms','Old Masonic Temple','Columbus','ms','lodge','standing',33.49465,-88.42954,'exact','view','walk','','before 1880–1902',
'Two brick buildings put up before 1880 and made into one Masonic Temple in 1902 under Stephen D. Lee. The Masons met here until a '
'fire damaged the roof in 1982.',
look='A big red brick Romanesque block with a corner turret. A painted sign on the side still advertises Hanna’s general store, '
'which traded on the ground floor from 1917 to the early 1960s.',
accn='324 to 326 Main Street. See it from the sidewalk; present use not checked.',
links=[MD(20670),WALK],
brick='yes',bcol='red',stars='2'),

N('princess-theatre-columbus-ms','Princess Theatre','Columbus','ms','theatre','standing',33.49336,-88.42764,'exact','view','walk','','1924',
'Opened in 1924 as a vaudeville house by Ed Kuykendall. It showed the first talking picture and the first color picture in '
'Mississippi, Main Street Columbus says.',
look='A two-story brick front with a tall upright PRINCESS sign over the marquee.',
accn='Fifth Street South. A private business. The Commercial Dispatch reported in 2022 that the bar had reopened and the auditorium '
'was still closed; what is open now was not checked.',
links=[MD(21265),WALK,L('The Commercial Dispatch, 2022','https://cdispatch.com/news/the-princess-returns-with-community-mindset/')],
brick='yes',bcol='red',stars='2'),

N('southern-cg-depot-columbus-ms','Southern and C&G depot','Columbus','ms','rail','standing',33.49627,-88.41813,'exact','view','walk','','1889',
'A brick railroad depot of 1889 with passenger rooms and a freight house, remodeled in 1978.',
look='An L-shaped building with a two-story corner section cut off at an angle, round-headed upper windows, brackets under the '
'eaves and a long low wing where the waiting rooms were.',
accn='1302 Main Street. See it from the sidewalk; present use and ownership not checked.',
links=[MD(19155)],
brick='?',stars='2'),

N('old-tombigbee-bridge-columbus-ms','Old Tombigbee River swing bridge','Columbus','ms','bridge','standing',33.49347,-88.43440,'exact','public','walk','','1925–1928',
'The old highway bridge, begun in 1925 or 1926. Its middle span was built to swing open for boats on a round pier, though it was '
'seldom if ever needed. A city engineer gives May 1927 for the opening; a local historian writes that it was finished in 1928. '
'Closed to cars in the 1990s, it became a footbridge in 2013 and reopened in October 2024 after a barge wrecked a pier in 2020.',
look='One long steel truss span that once turned, between two shorter ones. The slot for the giant key that swung it is kept in the '
'middle of the deck.',
accn='Part of the Columbus Riverwalk; the City of Columbus repaired and reopened it. Walk it from the downtown side. Hours not checked.',
links=[PROP(19718),L('The Commercial Dispatch, 2024','https://cdispatch.com/news/pedestrian-bridge-reopens-to-public-after-4-5-years/'),
L('Ask Rufus: When the bridge opened','https://cdispatch.com/opinions/ask-rufus-when-the-bridge-opened/')],
th=[33.49404,-88.43209],thn='Lot on South Second Street',
brick='no',bcol='none',conf='mixed',stars='3'),

N('yellow-creek-old-bridge-steens','Old Steens Road bridge over Yellow Creek','Steens','ms','bridge','standing',33.57022,-88.32058,'exact','view','drive','','1930',
'A metal truss bridge the state inventory dates to 1930, left standing over Yellow Creek when a new concrete bridge was built '
'beside it.',
look='The rusty trusses sit a few yards downhill of the new bridge, with brush growing in at the south end. They were still standing '
'in aerial pictures of July 2025.',
accn='On Steens Road. Look from the roadside; park well off the pavement and mind the traffic. Do not go out on the old bridge. '
'Ownership not checked.',
links=[MD(19793)],
brick='no',bcol='none',stars='3'),

N('motley-slough-bridge-columbus-ms','Motley Slough Bridge','Columbus','ms','bridge','standing',33.43916,-88.50781,'exact','ask','walk','','1920',
'A single 80-foot Pratt pony truss of 1920. The county agreed with the state in 1983 to preserve it. A 1986 survey found it propped '
'in the middle on wooden posts, and new work on U.S. 45 has since moved traffic on that part of Shaeffer’s Chapel Road elsewhere.',
look='A low iron truss on an old dirt roadbed across the slough, still there in aerial pictures of July 2025. Wikipedia mentions a '
'“Motley Slough Dragon” watching the east approach; that was not checked.',
accn='About a quarter mile southwest of U.S. 45 on the old line of Shaeffer’s Chapel Road. Whether the old roadbed is open to walk '
'was not checked: ask before crossing fields or gates, and do not go out on the deck.',
links=[PROP(19792),MD(19792),L('Wikipedia',W('Motley Slough Bridge')[1])],
brick='no',bcol='none',stars='3'),

N('mt-pleasant-church-lowndes-ms','Mt. Pleasant Methodist Church','near Caledonia','ms','worship','standing',33.60858,-88.33615,'site','view','drive','','c.1892',
'A country church built about 1892 to 1894 by the local church builder David Parker Tunnell, for a congregation started in 1833. '
'The National Register form calls it a rare and very intact example of rural Carpenter Gothic.',
look='A white weatherboard church on brick and sandstone piers, with a steep tin roof and eight-foot pointed windows, each ending '
'in a single diamond pane. The congregation’s old cemetery lies across the road to the north.',
accn='2382 Wright Road, about a mile off Highway 12. A church: see it from the road or ask the congregation.',
links=[PROP(20661),MD(20661)],
builder='David Parker Tunnell',archw='The National Register form names him as the builder.',
brick='no',stars='3'),

N('lindamood-building-palmer-home','Lindamood Building, Palmer Home for Children','Columbus','ms','inst','standing',33.48466,-88.42166,'exact','view','walk','','1898',
'The 1898 main building of an orphans’ home. The National Register form calls it a rare survivor in Mississippi of a late '
'Victorian charity institution.',
look='Three stories of red brick under a mansard roof pierced by dormers, with a long porch on square brick columns.',
accn='912 Eleventh Avenue South. A children’s home campus: see it from the public street only and do not photograph the children.',
links=[PROP(19674),MD(19674)],
arch='A. J. Bryan & Company',builder='Stansel Brothers and Atkinson',archw='The National Register form.',
brick='yes',bcol='red',stars='2'),
]

PIN_NOTES={
'downtown-columbus-ms':'Placed on Main Street near Fifth, the middle of the business blocks.',
'white-arches-columbus-ms':'The state inventory point; the house and its round tower roof show there on satellite pictures.',
'rosedale-columbus-ms':'On the house roof seen on satellite pictures, about 170 metres from the state inventory point, which falls in a field.',
'temple-heights-columbus-ms':'On the roof seen beside the state inventory point, among trees.',
'errolton-columbus-ms':'On the roof seen at the state inventory point.',
'stephen-d-lee-house-columbus':'On the roof seen at the state inventory point.',
'tennessee-williams-home-columbus-ms':'The state inventory point; on satellite pictures it lies on the red-roofed house.',
'st-pauls-episcopal-columbus-ms':'The state inventory point; satellite pictures show the church there.',
'first-presbyterian-columbus-ms':'The state inventory point; satellite pictures show the church there.',
'first-methodist-columbus-ms':'The state inventory point; satellite pictures show the church there.',
'annunciation-church-columbus-ms':'The state inventory point; satellite pictures show the church there.',
'callaway-hall-columbus-ms':'The state inventory point; satellite pictures show the building there.',
'columbus-light-artillery-armory':'On the north building of the pair seen behind City Hall on satellite pictures.',
'masonic-temple-columbus-ms':'The state inventory point; satellite pictures show the block there.',
'princess-theatre-columbus-ms':'The state inventory point; satellite pictures show the building there.',
'southern-cg-depot-columbus-ms':'The state inventory point; on satellite pictures it lies on the L-shaped depot.',
'old-tombigbee-bridge-columbus-ms':'The state inventory point, on the truss span seen on satellite pictures.',
'yellow-creek-old-bridge-steens':'On the old truss seen beside the new bridge in a USDA aerial of July 2025.',
'motley-slough-bridge-columbus-ms':'On the truss seen in a USDA aerial of July 2025.',
'mt-pleasant-church-lowndes-ms':'The state inventory point; satellite pictures show a small building there. The state calls rural points approximate.',
'lindamood-building-palmer-home':'On the large roof seen southeast of the state inventory point, which falls among trees.',
}
