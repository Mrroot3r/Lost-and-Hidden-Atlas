# December 27, 2026: Kemper County, Mississippi (batch ms_hvkq), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the National
# Register forms for the Porterville store and the Oliver House, the county history pages at MSGenWeb, one
# historical marker page (HMdb), two accounts of Sciple's Mill, the Wikipedia article on the Perkins House, and 2012 to
# 2025 aerial pictures. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def FORM(n): return L('National Register nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def GW(t,p): return L(t+' (Kemper County MSGenWeb)','https://msgw.org/kemper/'+p+'.html')
BATCH={'key':'ms_hvkq','label':'Kemper County, Mississippi','added':'2026-12-27 07:45'}

PLACES=[
N('sciples-mill-kemper-ms','Sciple\'s Mill','De Kalb','ms','mill','standing',32.86766,-88.72586,'exact','open','drive','','c.1790; rebuilt 1974',
'A water mill on Running Tiger Creek that the Sciple family still runs, grinding meal, grits and flour. Published accounts date the first mill here to 1790 and say the '
'Sciples took it over between 1830 and 1850. The mill building you see is not that old: a tornado destroyed it on November 26, 1973, and it was rebuilt on the same floor '
'and foundation and reopened on March 4, 1974. A 2018 account calls it the only water-powered grist mill left in Mississippi, with millstones from the 1790s weighing '
'1,600 pounds. It also ginned cotton and sawed lumber until the mid-1950s.',
look='The plain mill house over the creek, the pond behind it (25 to 30 acres) with its dam and floodgates, and the turbine wheel and stones. A 2017 visit found old mill '
'parts lying along a path through bamboo behind the mill.',
accn='Sciples Mill Road, off Kellis Store Road north of De Kalb. A privately owned working mill that receives visitors. A 2017 newspaper story said it was open most weekdays '
'and Saturday; a 2018 account said the public is served on Saturday mornings. Neither was checked for today: ask before making a long trip.',
hours='?',
links=[L('A visit to Sciple\'s Mill (Meridian Star, 2017)','https://meridianstar.com/news/local_news/sunday-drives-getting-lost-in-time-and-finding-sciple-s/article_730b1916-56d7-5738-bc1b-abadc9bada2b.html'),
L('Sciples Mill, Dekalb (Lana L. Pugh, 2018)','https://www.lanalpugh.com/new-blog/2018/12/6/stories-of-the-south-sciples-mill-dekalb-ms'),HRI('16404')],
brick='no',bcol='none',stars=4),

N('kemper-county-courthouse-de-kalb','Kemper County Courthouse','De Kalb','ms','gov','standing',32.76724,-88.65151,'exact','open','walk','','1913',
'The county courthouse, built in 1913 to a design by P. J. Krouse, an architect of Meridian, by the Meridian contractors Hancock and McArthur. A wing was added on the east '
'side in 1970. It became a Mississippi Landmark in 1998, and a state grant in 2002 paid for work on the cupola, roof and balcony.',
look='Tan brick, a front porch of tall white columns under a triangular pediment, a red roof and a domed cupola on top. An old soldier statue on a tall shaft stands on the '
'grounds.',
accn='On the courthouse square in De Kalb. A working public building: see the outside any time; office hours were not read.',
hours='?',
links=[HRI('16382'),HRI('16384')],
brick='no',bcol='buff',arch='P. J. Krouse',builder='Hancock & McArthur',archw='State historic resources inventory (MDAH)',stars=3),

N('lynville-school-kemper-ms','Lynville School','Lynville','ms','school','standing',32.85591,-88.81218,'exact','view','drive','','1941–1949',
'The buildings of a country school: a long classroom building and a home economics cottage of 1941, a gymnasium of 1947 and a shop of 1949. The state made it a Mississippi '
'Landmark in 2014. When it was photographed in December 2012 cars were parked at the classroom building, while the cottage stood open and empty with young pines growing '
'against it and the gymnasium was closed up.',
look='The classroom building has arched entrances in raised gable fronts at both ends. East of it is the rusty-roofed cottage with its twin doors, and to the south the long '
'metal-sided gymnasium. The roofs still showed on a July 2025 aerial picture.',
accn='On the north side of Highway 397 in the Lynville community. Who uses the grounds today was not checked: look from the road, and do not enter the empty buildings.',
links=[HRI('16403'),HRI('35611'),HRI('35613'),HRI('35610')],
brick='?',stars=3),

N('porterville-general-store','Porterville General Store','Porterville','ms','shop','standing',32.68805,-88.47184,'exact','view','walk','','1913',
'A wooden general store built in 1913 by Dr. W. F. Rogers beside the railroad, with a small bank, post office and doctor\'s office in a two-story part at the back and a home '
'upstairs. The National Register nomination of 2005 found the long wooden shelves and nine glass display cases still inside, and a butcher shop floor at the rear.',
look='A long frame building with a tin gable roof and a deep front porch facing the tracks. In 2005 the porch had loafers\' benches and two gas pumps under it, and the front '
'had French doors between windows of 18 panes. It showed on a July 2025 aerial picture; what is on the porch now was not checked.',
accn='Old Highway 45 in Porterville, facing the railroad. Privately owned; whether it opens as a store today was not checked. Look from the street and keep off the tracks.',
links=[NR('06000195'),FORM('34978'),HRI('34978')],
brick='some',stars=3),

N('oliver-house-moscow-ms','Dr. G. L. Oliver House','Moscow','ms','house','standing',32.70172,-88.81478,'exact','view','drive','','c.1865–1885',
'A one-story dogtrot house, two halves with an open passage between them, famous for what is inside: walls and ceilings painted about 1893 with panels, false marble and '
'other ornament by a travelling German artist named Mayer. The nomination of 1986 found the house nearly unaltered. State photographs of 2007 showed its windows boarded up.',
look='White weatherboards with green trim, a recessed porch and open passage, and a brick chimney at the end. The painting cannot be seen from the road. The roof showed whole '
'on a July 2025 aerial picture; the condition of the walls was not checked.',
accn='At a country crossroads a little over a mile southwest of the Moscow community. A private house: look from the road only.',
links=[NR('85003439'),FORM('16394'),HRI('16394')],
brick='some',stars=3),

N('perkins-house-kemper-ms','Perkins House','De Kalb','ms','house','standing',32.76490,-88.56143,'exact','view','drive','','c.1870',
'A farmhouse of about 1870 with painted walls and ceilings inside, done about 1890 by a Mr. Mayer. It first stood near the Moscow community, was left empty after 1991, and in '
'2012 new owners moved it about 15 miles east to where it is now. It was listed on the National Register in 1994 and listed again in 2016 at its new site.',
look='A white house with green and dark red trim, a tall brick chimney at each end (rebuilt from the old materials after the move) and a porch set between two small end rooms.',
accn='Townsend Road, east of De Kalb. A private house: look from the road. The painting is indoors.',
links=[NR('16000283'),HRI('2145894601'),L('Perkins House (Wikipedia)','https://en.wikipedia.org/wiki/Perkins_House_(DeKalb,_Mississippi)')],
brick='some',bcol='red',stars=3),

N('chapel-hill-church-porterville','Chapel Hill Methodist Church','Porterville','ms','worship','standing',32.68759,-88.51924,'exact','view','drive','','1890–1891; stone face 1976',
'A wooden church of 1890 and 1891 that wears a coat of stone from the county\'s old home places. The congregation began in 1874 as Narkeeta Chapel. The hill had been an '
'overnight stop for stagecoaches between Jackson and Greensboro, Alabama; the congregation took over the old stage hotel, and a young carpenter, John Keeton, took it down '
'and built the church. In 1976 members gathered sandstone from the chimneys and foundations of old homesteads and had masons face the walls with it. The first rock hauled, '
'from the founder\'s homestead, is the cornerstone at the southwest corner.',
look='Rough brown sandstone walls with a white gable above, a stone entry with a red plank door, the state historical marker, the cemetery, and the old spring at the northwest '
'corner of the church land.',
accn='Fire Tower Road at Chapel Hill Road, near Porterville. A church: see it from the road; service times were not read.',
links=[L('Historical marker: Chapel Hill Church and Spring (HMdb)','https://www.hmdb.org/m.asp?m=140641'),GW('Chapel Hill Church','churches/chapelhill'),HRI('16409')],
brick='no',bcol='none',builder='John Keeton',archw='County church history (Kemper County MSGenWeb)',stars=3),

N('spring-hill-methodist-church-kemper','Spring Hill Methodist Church','De Kalb','ms','worship','standing',32.85307,-88.65622,'exact','view','drive','','c.1900',
'A small white country church north of De Kalb, dated about 1900 by the state inventory, with its cemetery beside it. State photographs of November 2024 show it cared for, '
'with its name on a sign and a ramp to one door.',
look='A front gable over two separate front doors, white clapboards, and a wide flight of curved steps.',
accn='Beside Highway 39 North. A church: see it from the road; service times were not read.',
links=[HRI('103187')],
brick='no',bcol='none',stars=2),

N('antioch-baptist-church-kemper','Antioch Baptist Church and Cemetery','De Kalb','ms','worship','standing',32.83887,-88.57921,'exact','view','drive','','c.1847',
'A very plain white church standing alone with its cemetery among pine plantations. The county history dates the church to 1848, and the state inventory dates the building '
'to about 1847.',
look='A one-story white gable front with windows and no steeple, as an old black and white photograph in the county history shows it; gravestones around it.',
accn='On a dirt road northeast of De Kalb. A church and cemetery: look from the road. Whether services are held was not checked.',
links=[HRI('16389'),GW('Antioch Baptist Church','churches/antioch')],
brick='?',stars=2),

N('mt-hebron-methodist-church-kemper','Mt. Hebron Methodist Church','Tamola','ms','worship','standing',32.60015,-88.46831,'exact','view','drive','','1911',
'A white frame church with cemeteries around it in the southeast of the county. A sign at the church says it was established in 1840; it moved to this spot in 1857, the '
'first building there burned in 1910, and this one was built in 1911. Services stopped for a while in the 1970s, and members brought it back part time in 1981.',
look='A tall plain gable front with a double door at the top of brick steps, on a low brick foundation.',
accn='Mt. Hebron Road, about two miles north of the Tamola Road. A church: see it from the road; service times were not read.',
links=[HRI('36675'),GW('Mt. Hebron Methodist Church','churches/mthebronmeth')],
brick='some',bcol='red',stars=2),

N('liberty-baptist-church-kemper','Liberty Baptist Church and Cemetery','Moscow','ms','worship','standing',32.66014,-88.75716,'exact','view','drive','','c.1923–1930',
'The church of a congregation organized on June 8, 1842. The county history prints a photograph of this long wooden church labelled 1923; the state inventory dates it about '
'1930. The cemetery holds charter members, one of them born in 1776.',
look='A white frame church with several gables, a wide front porch and a brick foundation, much like the old photograph except for its ramps and newer roof.',
accn='East side of Highway 493. An active church and its cemetery: see it from the road; service times were not read.',
links=[HRI('2145882800'),GW('Liberty Baptist Church','churches/libertybapt')],
brick='some',bcol='red',stars=2),

N('union-methodist-church-oak-grove-kemper','Union United Methodist Church and Cemetery','De Kalb','ms','worship','standing',32.67922,-88.57892,'exact','view','drive','','1905',
'The church of the old Oak Grove community, once a village with a college a mile away. The county history says the first church was torn down to the floor in 1905 and built '
'again on the same foundation, and that a cyclone took the roof in 1918. The state inventory dates the building about 1920.',
look='A white frame gable front with a small steeple and a porch, as the county history\'s photograph shows it, with the cemetery beside it.',
accn='On the De Kalb to Porterville road. A church: see it from the road; service times were not read.',
links=[HRI('16391'),GW('Union United Methodist Church','churches/unionunitedmeth')],
brick='?',stars=2),

N('holmes-mcwilliams-house-kemper','Holmes-McWilliams House','De Kalb','ms','house','standing',32.68669,-88.64769,'exact','view','drive','','c.1870',
'A two-story wooden farmhouse of about 1870, built in an L shape on sandstone piers. The state inventory notes that many windows are new but the panelled front doors are the '
'old ones.',
look='Tall white weatherboarded walls under a red metal roof, a long front porch, and twin doors side by side, as photographed in October 2024.',
accn='31 Warren Town Road. A private home: look from the road.',
links=[HRI('2145913573')],
brick='?',stars=2),

N('dr-s-d-stennis-house-de-kalb','Dr. S. D. Stennis House','De Kalb','ms','house','standing',32.76630,-88.64853,'exact','view','walk','','1910',
'A large one-story wooden house of 1910, set well back on a deep lawn near the middle of De Kalb.',
look='A steep hipped metal roof, a bay with tall windows and a front porch on slender white columns, as photographed in July 2015.',
accn='46 John C. Stennis Avenue. A private home: look from the street.',
links=[HRI('2145893787')],
brick='?',stars=2),

N('jefferson-lodge-masonic-hall-scooba','Jefferson Lodge Masonic Hall','Scooba','ms','lodge','standing',32.83080,-88.47377,'exact','view','walk','','1915',
'The hall of Jefferson Lodge No. 146 of the Masons, built in 1915 in the middle of Scooba: a square two-story frame building with a hipped roof.',
look='Two full stories of wood under a low four-sided roof with wide eaves, with a centre door between paired windows, as an old photograph in the county history shows it. '
'Its hip roof showed at this spot on a 2025 aerial picture; the front as it is now was not checked.',
accn='Everett Street, Scooba. Whether the lodge still meets here was not checked: look from the street.',
links=[HRI('16415'),GW('Old pictures of Scooba','towns/scooba')],
brick='?',stars=2),

N('jacob-giles-house-scooba','Jacob Giles House','Scooba','ms','house','standing',32.83123,-88.38463,'exact','view','drive','','c.1835',
'One of the oldest houses on record in the county, about 1835, east of Scooba near the Alabama line. The state inventory describes a broad one-story Greek Revival house with '
'a porch and a four-column portico between two end wings that show their gables to the front.',
look='The inventory\'s four-column portico and twin gabled ends. No ground photograph was found; on aerial pictures through July 2025 the house stands with a U-shaped roof '
'among trees.',
accn='North of Highway 16 East. A private house behind trees: look from the road only.',
links=[HRI('16419')],
brick='?',stars=2),

N('kittrell-swamp-road-house-kemper','Old house on Kittrell Swamp Road','Moscow','ms','house','standing',32.59110,-88.80772,'exact','view','drive','','c.1870',
'A house of about 1870 in a mix of Greek Revival and Italianate, a story and a half high with rear wings and a two-column side porch. A state survey in 2009 found it empty '
'but looked after, with a new metal roof and new window sashes.',
look='A full-width front porch, a pair of panelled front doors with glass down the sides, and window frames with little pointed tops, as photographed in September 2007.',
accn='South side of Kittrell Swamp Road. A private house by a pond: look from the road only.',
links=[HRI('2145884650')],
brick='some',stars=2),

N('liberty-road-queen-anne-house-kemper','Queen Anne cottage on Liberty Road','Moscow','ms','house','standing',32.64249,-88.78197,'exact','view','drive','','c.1895',
'A one-story cottage of about 1895 in the Queen Anne manner, with a tall four-sided roof. A state survey in 2009 found it lived in and in very good condition.',
look='A steep pyramid roof with a gabled dormer covered in shaped shingles, a porch wrapping two sides, and a little roofed well house beside it.',
accn='North side of Liberty Road. A private home: look from the road.',
links=[HRI('2145884668')],
brick='?',stars=2),

N('cleveland-school-kemper-ms','Cleveland School','Cleveland community','ms','school','standing',32.75199,-88.82954,'exact','view','drive','','1933',
'The main building of a country school west of De Kalb, built in 1933. The state inventory records that the other buildings of the school, but for a teacher\'s house, are gone.',
look='A long one-story block with two gabled wings coming forward, rows of tall windows, red brick set around the corners and window frames, and a metal roof. The gable '
'windows were boarded when it was photographed in December 2012.',
accn='North side of Highway 16 in the Cleveland community. Who uses it today was not checked: look from the road.',
links=[HRI('35605'),HRI('16400')],
brick='some',bcol='red',stars=2),
]

PIN_NOTES={
 'sciples-mill-kemper-ms':"On the mill building on the dam, seen on the July 2025 aerial; the state inventory's point falls across the road from it.",
 'kemper-county-courthouse-de-kalb':"On the courthouse roof on the aerial.",
 'lynville-school-kemper-ms':"On the classroom building, seen on the July 2025 aerial.",
 'porterville-general-store':"Moved to the long store building beside the tracks on the July 2025 aerial; the state inventory's point falls on grass just north of it.",
 'oliver-house-moscow-ms':"On the house roof, seen on the July 2025 aerial.",
 'perkins-house-kemper-ms':"On the house inside its fenced yard, at the place it was moved to in 2012.",
 'chapel-hill-church-porterville':"On the church roof, beside its cemetery, on the July 2025 aerial.",
 'spring-hill-methodist-church-kemper':"On the church roof, north of the cemetery, on the aerial.",
 'antioch-baptist-church-kemper':"On the church roof in its clearing on the aerial.",
 'mt-hebron-methodist-church-kemper':"On the church roof beside the road on the aerial.",
 'liberty-baptist-church-kemper':"At the church beside Highway 493 on the aerial.",
 'union-methodist-church-oak-grove-kemper':"On the church roof, west of its cemetery, on the aerial.",
 'holmes-mcwilliams-house-kemper':"On the house roof on the aerial.",
 'dr-s-d-stennis-house-de-kalb':"On the house roof on the aerial.",
 'jefferson-lodge-masonic-hall-scooba':"On the square hip-roofed building at the street corner on the aerial.",
 'jacob-giles-house-scooba':"On the U-shaped house seen on the July 2025 aerial.",
 'kittrell-swamp-road-house-kemper':"On the house by the pond on the aerial.",
 'liberty-road-queen-anne-house-kemper':"On the four-sided roof beside the road on the aerial.",
 'cleveland-school-kemper-ms':"On the school building on the aerial.",
}
