#!/usr/bin/env python3
# Marshall County, Mississippi (Holly Springs, Red Banks and Byhalia), batch ms_btwz, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), its
# National Register forms for single places and for the Holly Springs and Mississippi Industrial College districts, its
# significance report on the Isaac Chapel school, the National Park Service, Wikipedia, and the pages of the Marshall County
# Historical Museum, the Ida B. Wells-Barnett Museum, Audubon and the City of Holly Springs.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
SQUARE=DIST(94,'Holly Springs Courthouse Square')
EAST=DIST(109,'East Holly Springs')
SOUTHWEST=DIST(111,'Southwest Holly Springs')
MIC=DIST(95,'Mississippi Industrial College')
HILLCREST=NR(22331,'National Register form, Hillcrest Cemetery (PDF)')

BATCH={'key':'ms_btwz','label':'Mississippi: Marshall County','added':'2026-12-27 01:49'}

PLACES=[
N('mississippi-industrial-college-holly-springs','Mississippi Industrial College','Holly Springs','ms','school','ruins',34.77589,-89.44945,'site','view','walk','','1905–1923',
'A college for Black students founded in 1905 by the Mississippi Conference of the Colored Methodist Episcopal Church under Bishop Elias '
'Cottrell. It closed in 1982, and Rust College, across the street, acquired the campus in 2008. Three of the four big buildings of '
'1905 to 1926 survive, several in a state of extreme decay. In July 2026 the National Park Service awarded Rust College $750,000 to '
'rehabilitate the Carnegie Auditorium.',
look='Red brick buildings in a row: Washington Hall (1910) and Hammond Hall (1907), with curving gable parapets, and the Carnegie '
'Auditorium (1923) with its columned front and tall arched windows. State survey photographs of 2025 show Hammond Hall covered in '
'vines. Davis Hall, a plainer gym of 1950, belongs to the campus too.',
accn='West side of Memphis Street, across from Rust College, which owns it. The buildings are unsafe and not open: look from the '
'street and do not walk into them.',
links=[MD(33185),MD(22183),MD(22184),MD(22185),MIC,L('National Park Service: grants to historically Black colleges, July 2026','https://www.nps.gov/articles/000/nps-awards-$10-7-million-in-historically-black-colleges-and-universities-grants.htm'),W('Mississippi Industrial College')],
arch='Heavener and McGhee; McKissick and McKissick',archw='The National Register form: Heavener and McGhee of Jackson, Tennessee, designed Washington and Hammond Halls; McKissick and McKissick of Nashville designed the Carnegie Auditorium.',
brick='yes',bcol='red',stars=4),

N('illinois-central-depot-holly-springs','Illinois Central Depot and Hotel','Holly Springs','ms','rail','standing',34.767821,-89.433859,'site','view','walk','stations','1858–1886',
'A railroad depot with a hotel over it, built small in 1858 and rebuilt and greatly enlarged in 1886 under J. B. Lee, a master '
'carpenter for the Illinois Central. The state inventory calls it the largest and most elaborate nineteenth century railroad depot '
'in Mississippi.',
look='Three towers with steep roofs, iron cresting and finials over two and a half stories of red brick, rows of round-arched '
'windows, patterned brickwork, and a porch roof on heavy wooden braces running round the building. The brick freight depot of 1876 '
'stands close by.',
accn='540 Van Dorn Avenue, beside the tracks. Who owns it and whether it is open was not checked: look from the street and keep off '
'the rails.',
links=[MD(22242),DIST(108,'Depot-Compress')],
builder='J. B. Lee',archw='The state inventory: rebuilt and enlarged in 1886 under the direction of J. B. Lee, master carpenter for the Illinois Central.',
brick='yes',bcol='red',stars=4),

N('walter-place-holly-springs','Walter Place','Holly Springs','ms','mansion','standing',34.76617,-89.45479,'site','view','walk','','1860',
'A large brick house built in 1860 by the local builder-architect Spires Boling and remodelled about 1903. It joins a Greek '
'Revival front to two Gothic towers. The city says Union General Ulysses S. Grant and his family used it during the Civil War.',
look='Two eight-sided towers with castle-like battlements at the front corners, four tall cast-iron Corinthian columns, a half-round '
'window in the gable and cast-iron window tops.',
accn='West Chulahoma Avenue (the state lists it at number 290, the city at 330). Private: look from the street.',
links=[MD(21962),SOUTHWEST,L('City of Holly Springs: places of interest','https://hollyspringsms.gov/places-of-interest/')],
arch='Spires Boling',archw='The state inventory: built in 1860 by local builder-architect Spires Boling.',
brick='yes',bcol='red',stars=4),

N('cedarhurst-holly-springs','Cedarhurst (Sherwood Bonner House)','Holly Springs','ms','mansion','standing',34.772307,-89.435811,'site','view','walk','','1857',
'A two-story brick house of 1857, also called the Sherwood Bonner House, which the state inventory calls one of Mississippi\'s finest '
'Gothic Revival homes.',
look='Three steep front gables with carved boards, pendants and finials, pointed and Tudor-arched windows, and a porch made entirely '
'of cast iron, pierced with trefoils and quatrefoils, from the Jones-McIlwain foundry of Holly Springs.',
accn='490 Salem Avenue. Private: look from the street; big trees hide part of the front.',
links=[MD(22015),EAST],
brick='yes',bcol='red',stars=3),

N('airliewood-holly-springs','Airliewood (William Henry Coxe House)','Holly Springs','ms','mansion','standing',34.771086,-89.43916,'site','view','walk','','1858',
'A Gothic Revival house of 1858, built as the home of William Henry Coxe. The state inventory calls it one of Mississippi\'s finest '
'examples of the style.',
look='Stucco walls under three steep front gables with carved bargeboards and finials, pointed windows, a porch and carriage porch with '
'battlements, and a cast-iron fence with an ornate gate from the Jones-McIlwain foundry. The house sits well back on a large lot.',
accn='385 Salem Avenue. Private: look from the sidewalk through the fence.',
links=[MD(22021),EAST,HILLCREST],
brick='no',bcol='maybe',stars=3),

N('marshall-county-courthouse-holly-springs','Marshall County Courthouse','Holly Springs','ms','gov','standing',34.767957,-89.447941,'exact','public','walk','','1870–1872',
'The courthouse of 1870 to 1872, which replaced one that Union soldiers burned in 1864. It was enlarged in 1925 and 1926 under the '
'architect N. W. Overstreet and remodelled again in 1967. It stands in the middle of a square of old commercial buildings, many of '
'them brick.',
look='Three stories of red brick in an H plan, with columned porticos on arcaded stone bases at north and south, a roof cupola and two '
'eight-sided gazebos on the lawn. Walk round the square: the National Register district there counts 59 buildings.',
accn='Courthouse Square. The county\'s courthouse (the National Register form lists the county Board of Supervisors as owner). Look from the lawn and square; the building\'s opening hours were not checked.',
links=[MD(22375),SQUARE],
brick='yes',bcol='red',stars=3),

N('first-presbyterian-church-holly-springs','First Presbyterian Church','Holly Springs','ms','worship','standing',34.766738,-89.448837,'exact','view','walk','','1860–1869',
'A brick church begun in 1860 and finished in 1869, in the Romanesque Revival style. It is a Mississippi Landmark.',
look='A tall red brick front with a recessed middle tower (its spire is gone), stepped buttresses, small towers at the corners, '
'round-arched windows under cast-iron hoods, and a white pointed ogee arch over the double doors.',
accn='164 South Memphis Street. See it from the sidewalk; service times and whether visitors may come inside were not checked.',
links=[MD(22843),SQUARE],
brick='yes',bcol='red',stars=3),

N('christ-episcopal-church-holly-springs','Christ Episcopal Church','Holly Springs','ms','worship','standing',34.76779,-89.445208,'exact','view','walk','','1858',
'A Gothic Revival church of brick covered in stucco, built in 1858. It replaced the parish\'s first church of 1841, which was sold to '
'the Catholics and moved, and now stands on College Avenue as the Church of the Yellow Fever Martyrs.',
look='A three-part wooden tower with an eight-sided belfry and spire, pointed windows, a pointed doorway with an oval window over it, '
'and buttresses topped with pinnacles. The French Second Empire rectory of 1885 stands next door.',
accn='120 South Randolph Street. See it from the sidewalk; service times were not checked.',
links=[MD(22141),EAST],
brick='no',bcol='maybe',stars=3),

N('yellow-fever-martyrs-church-holly-springs','Church of the Yellow Fever Martyrs (old St. Joseph\'s)','Holly Springs','ms','worship','standing',34.76818,-89.44167,'site','open','walk','','1841',
'Built in 1841 and 1842 as the first Christ Episcopal Church, sold to the Catholics in 1857, moved here and used as St. Joseph\'s '
'Church until 1981. It is now kept as the Church of the Yellow Fever Martyrs, a church and museum, and is a Mississippi Landmark.',
look='A small frame church with pointed windows, a pointed doorway and a center tower with decorative woodwork, an open belfry and a '
'pyramid roof.',
accn='305 East College Avenue. No page read gave opening hours, so check before going to see inside.',
links=[MD(22062),EAST],
brick='no',bcol='none',hours='?',stars=3),

N('chalmers-institute-holly-springs','Chalmers Institute','Holly Springs','ms','school','standing',34.76699,-89.45704,'exact','view','walk','','1837',
'A two-story brick school opened in 1837, which the state inventory calls the second-oldest surviving school building in Mississippi. '
'It held a string of schools: a literary institute, the short-lived University of Holly Springs, law and medical classes, then from '
'1850 the Chalmers Institute for boys, and after 1879 a teacher training school. It later became a house.',
look='A plain Federal-style brick block, seven windows long and three wide, with a hip roof, chimneys at the ends and flat brick '
'arches over the windows. State photographs show it empty in 2009 and under repair after storm damage in 2018.',
accn='West Chulahoma Avenue. Look from the street; its present condition and owner were not checked.',
links=[MD(22330),NR(22330)],
brick='yes',bcol='red',stars=3),

N('hillcrest-cemetery-holly-springs','Hillcrest Cemetery','Holly Springs','ms','burial','standing',34.763452,-89.445951,'site','public','walk','cemeteries','1837',
'The town cemetery, on land William S. Randolph gave in 1837. It holds Confederate generals and many of the townspeople who died of '
'yellow fever.',
look='In the old section, family plots behind cast and wrought iron fences and gates, many put down to the Jones-McIlwain iron works '
'of Holly Springs: a lyre fence, a willow gate, a marble dog, obelisks and Woodmen of the World tree-trunk stones.',
accn='South Center Street, about three blocks south of the courthouse square. The National Register form lists the City of Holly '
'Springs as owner. Visit in daylight; hours were not checked.',
links=[MD(22331),HILLCREST],
brick='?',stars=3),

N('oakview-rust-college-holly-springs','Oakview, Rust College','Holly Springs','ms','house','standing',34.77600,-89.44570,'exact','view','walk','','c.1860–1866',
'A brick cottage believed to have been built as the kitchen house of a plantation that the contractor Ulysses Ross planned; the war '
'stopped work before the main house was built. Its date is given as about 1860 in the National Register form and as 1866 in the state '
'inventory. It became part of Rust College, founded in 1866 for Black students, and is the only nineteenth century building left on '
'that campus.',
look='A story and a half of red brick on a raised basement, with a long white porch, curved brick arches over the openings, carved '
'gable boards and old cast-iron anchor plates in the walls.',
accn='150 Rust Avenue, on the Rust College campus. It is a working college: see it from the campus drive and ask there before walking '
'about.',
links=[MD(22373),NR(22373)],
builder='Ulysses Ross',archw='The National Register form names Ulysses Ross, contractor.',
brick='yes',bcol='red',stars=2),

N('fort-daniel-place-holly-springs','Fort Daniel Place (Hugh Craft House)','Holly Springs','ms','mansion','standing',34.766335,-89.448911,'site','view','walk','','1850',
'A two-story Greek Revival brick house of 1850, built as the Hugh Craft House. The state inventory counts it a pivotal house of its '
'neighborhood.',
look='A two-story porch on square piers under a hip roof, and around the yard a cast-iron fence from the Jones-McIlwain foundry, an '
'early one of fine twisted wire set with iron bosses. The brick is painted white.',
accn='184 South Memphis Street. Private: look at the house and fence from the sidewalk.',
links=[MD(21898),SOUTHWEST,HILLCREST],
brick='no',bcol='painted',stars=3),

N('land-office-holly-springs','Old Land Office (Yellow Fever House)','Holly Springs','ms','gov','standing',34.76671,-89.44840,'exact','view','walk','','1836',
'A small one-story brick building of 1836, said to have been built as a land office, a year before the town was incorporated. It has '
'also been known as the Yellow Fever House.',
look='A low three-bay front with a porch and segmental brick window tops with tooth-like trim. The walls are painted.',
accn='104 East Gholson Avenue, just west of the courthouse square. Look from the sidewalk.',
links=[MD(22842),SQUARE],
brick='no',bcol='painted',stars=2),

N('marshall-county-historical-museum-holly-springs','Marshall County Historical Museum (Mississippi Synodical College)','Holly Springs','ms','school','standing',34.768739,-89.444583,'exact','open','walk','','1903',
'Built in 1903 as a building of Mississippi Synodical College, a school for young women, and now the county historical museum. It is '
'a Mississippi Landmark.',
look='A three-story brick building with a rough-cut stone ground floor and a pedimented porch. Inside are Civil War pieces, mounted '
'Mississippi animals, 1920s dresses, quilts, toys and the first private bathtub used in Holly Springs.',
accn='220 East College Avenue. Admission $5 for adults and $3 for children when read.',
hours='Tuesday to Friday 10 a.m. to 4 p.m., Saturday 10 a.m. to 2 p.m.; closed major holidays',
links=[MD(22042),EAST,L('Museum: hours and admission','https://marshallcountymuseum.com/?p=120'),L('Museum: history','https://marshallcountymuseum.com/?p=2')],
brick='some',stars=3),

N('ida-b-wells-museum-holly-springs','Ida B. Wells-Barnett Museum (Spires Boling House)','Holly Springs','ms','house','standing',34.771978,-89.44511,'exact','open','walk','','1858',
'A wooden cottage of 1858 by the Holly Springs builder-architect Spires Boling, also called the Bolling-Gatewood House. It is now a '
'museum of African American history named for the journalist Ida B. Wells-Barnett, who, the museum says, was born here.',
look='A broad porch on eight-sided columns, which the National Register form calls a trademark of Boling, with a half-round window in '
'the gable.',
accn='220 North Randolph Street. The museum asks visitors to book: 662-579-5747. Donation or admission: ask.',
hours='By appointment: Monday to Friday 10 a.m. to 5 p.m., Saturday noon to 5 p.m.',
links=[MD(22151),EAST,L('Ida B. Wells-Barnett Museum','https://idabwellsmuseum.org/')],
arch='Spires Boling',archw='The state inventory calls it the Spires Boling House, and the National Register form names it among the houses he designed.',
brick='no',bcol='none',stars=3),

N('strawberry-plains-holly-springs','Strawberry Plains (Davis House)','Holly Springs','ms','mansion','standing',34.83327,-89.46992,'exact','open','walk','','1857',
'A two-story brick Greek Revival plantation house of 1857, given with its land to the National Audubon Society in 1983. It is now the '
'Strawberry Plains Audubon Center. An antebellum plantation office was moved here in 2005 to save it.',
look='A front porch with four tall columns. Audubon said when read that only the trails are open to the public, not the buildings.',
accn='285 Plains Road, off Highway 311. Admission $3 when read. Stay on the trails and check before going whether the house can be '
'seen from them.',
hours='Trails Monday to Friday 9 a.m. to 4 p.m.; closed weekends; buildings not open',
links=[MD(23126),L('Audubon: plan your visit','https://www.audubon.org/strawberry-plains/visit')],
brick='yes',bcol='red',stars=3,
th=[34.83267,-89.47112],thn='The lot by the Audubon Center, on the Sandy Creek Trail.'),

N('old-philadelphia-church-red-banks','Old Philadelphia Church','Red Banks','ms','worship','standing',34.832535,-89.564479,'site','view','drive','','1850',
'A Greek Revival brick church built about 1850 by enslaved people, of hand-made brick, on a plantation three miles from here. In 1886 '
'to 1888 it was taken apart, carried by wagon to the new railroad village of Red Banks and put up again, without its slave gallery. '
'No church body owns it now; a service is held once a year. It was listed on the National Register in 2021.',
look='A small brick church with a narrow gabled porch, paired brackets under the eaves and five bays down each side, its windows '
'keeping some of their old painted gray glass. Inside, the form describes hand-hewn pews and a large pulpit. It has been neglected.',
accn='At the corner of Harris Lane and North Red Banks Road. Look from the road; do not try the doors.',
links=[MD(23151),NR(23151)],
brick='yes',bcol='red',stars=3),

N('isaac-chapel-rosenwald-school-byhalia','Isaac Chapel Rosenwald School','Byhalia','ms','school','standing',34.785802,-89.671341,'site','view','drive','','1921–1922',
'A one-story frame school for Black children, built in 1921 and 1922 by the local Black community with help from the Julius Rosenwald '
'Fund. It closed in 1963, served as a Head Start center from 1965 to 1972, and was then used by the county for storage. The state '
'counted it in 2017 as one of only about a dozen Rosenwald schools left in Mississippi.',
look='A plain gabled building on a rise with a stone terrace of steps in front and an old door under a braced awning. The siding and '
'windows were changed about 1970; the inside, with folding doors and a stage, is largely original.',
accn='Highway 309 at Old Hernando Road. Marshall County owned it in 2017. Look from the road.',
links=[MD(2145902769),L('State significance report on the school (PDF)','https://www.apps.mdah.ms.gov/upload/rptdocs/prop/2145902769/Isaac%20Rosenwald%20School%20Sig%20Rep.pdf')],
brick='no',bcol='none',stars=2),

N('byhalia-methodist-church','Byhalia United Methodist Church','Byhalia','ms','worship','standing',34.870337,-89.690796,'exact','view','walk','','1906',
'A brick church of 1906, put up by the builder Andrew Johnson of Sardis from a mail-order plan, design 141B in the 1906 book Church '
'Plans by the architect Benjamin D. Price and his son Max Charles Price. The tower was later altered and a porch added. It is on the '
'National Register.',
look='A Gothic Revival brick church with a corner steeple.',
accn='2511 Church Street. See it from the sidewalk; service times were not checked.',
links=[MD(21691),NR(21691)],
arch='Benjamin D. Price; Max Charles Price',builder='Andrew Johnson',archw='The state inventory: built by Andrew Johnson from mail-order plans by Benjamin D. Price and his son Max Charles Price.',
brick='yes',bcol='red',stars=2),
]

PIN_NOTES={
'mississippi-industrial-college-holly-springs':'The state inventory point for the Carnegie Auditorium, which stands on it on the aerial; Washington Hall is just south and Hammond Hall north.',
'illinois-central-depot-holly-springs':'The state inventory point, on the depot building beside the tracks.',
'walter-place-holly-springs':'The state inventory point, moved about 15 m onto the roof on the aerial.',
'cedarhurst-holly-springs':'The state inventory point, on the house on the aerial.',
'airliewood-holly-springs':'The state inventory point, on the house on the aerial.',
'marshall-county-courthouse-holly-springs':'The state inventory point, on the courthouse in its square.',
'first-presbyterian-church-holly-springs':'The state inventory point, on the church on the aerial.',
'christ-episcopal-church-holly-springs':'The state inventory point, on the church on the aerial.',
'yellow-fever-martyrs-church-holly-springs':'A building mapped in OpenStreetMap beside the state inventory point on East College Avenue; trees hide much of the roof, so check the church by its tower.',
'chalmers-institute-holly-springs':'Moved about 600 m from the state inventory point, which lands on a road in the woods, to a hip-roofed block of the right shape north of West Chulahoma Avenue and east of West Boundary Street, where the National Register site plan puts the school.',
'hillcrest-cemetery-holly-springs':'The state inventory point, inside the cemetery.',
'oakview-rust-college-holly-springs':'The cottage just east of the Mass Communication Center, where the National Register form places Oakview. OpenStreetMap calls this building the Frances Hathorne Alumni and Public Relations Center.',
'fort-daniel-place-holly-springs':'The state inventory point, on the white house on the aerial.',
'land-office-holly-springs':'The small gray-roofed building on East Gholson Avenue beside the state inventory point.',
'marshall-county-historical-museum-holly-springs':'The state inventory point, on the building at College Avenue.',
'ida-b-wells-museum-holly-springs':'The state inventory point, on the house on Randolph Street.',
'strawberry-plains-holly-springs':'The Davis House as OpenStreetMap maps it; the state inventory point is about 1.5 km off, in woods.',
'old-philadelphia-church-red-banks':'The state inventory point, on the church on the aerial.',
'isaac-chapel-rosenwald-school-byhalia':'The state inventory point, on the building on the aerial.',
'byhalia-methodist-church':'The state inventory point, on the church on the aerial.',
}
