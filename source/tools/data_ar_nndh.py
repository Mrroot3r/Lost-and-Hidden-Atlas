#!/usr/bin/env python3
# Union County, Arkansas (El Dorado, Smackover, Lisbon, Norphlet and the state line), batch ar_nndh, December 28, 2026.
# Sources: National Register records and nomination forms, the Encyclopedia of Arkansas, the South Arkansas Historical
# Preservation Society and a town news page. Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
DISTRICT_FORM=FORM('0ffbed5f-0685-4455-b7a8-909c20ad6450','El Dorado downtown district')

BATCH={'key':'ar_nndh','label':'Arkansas: Union County','added':'2026-12-28 05:18'}

PLACES=[
N('exchange-bank-el-dorado','Exchange Bank Building','El Dorado','ar','bank','standing',33.21311,-92.66401,'exact','view','walk','','1926–1927',
'The tallest building in downtown El Dorado, eight storeys, put up on oil money. The Little Rock architects Mann and Stern designed it, '
'work began in 1926 and it was ready for use on June 2, 1927. It housed one of the city\'s biggest banks and was the head office of the Lion Oil '
'Company.',
look='Look at the first and eighth storeys: arched windows and glazed terra cotta ornament in a Venetian Gothic manner, with plain Classical '
'symmetry between.',
accn='Washington Avenue at Oak Street, downtown. Look from the sidewalk; park along the street.',
links=[W('Exchange Bank (El Dorado, Arkansas)'),NR('86003304'),FORM('7ba7562b-9bb5-4274-9c85-fb6939590605','Exchange Bank')],
arch='Mann & Stern',archw='the National Register form',brick='no',stars='3'),

N('bank-of-commerce-el-dorado','Bank of Commerce Building','El Dorado','ar','bank','standing',33.21272,-92.66402,'exact','view','walk','','1919–1920',
'Built in 1919 and 1920, just before the oil boom, when El Dorado was still a small lumber and farm town. The Register form calls its Classical '
'front outstanding in a downtown where many storefronts were covered in aluminium in the 1950s and 1960s.',
look='A two-storey brick bank made to look like a temple: a broken triangular pediment in metal across the front, a two-storey arched '
'entrance and stone trim on a base of cut stone.',
accn='200 North Washington Avenue, a block from the courthouse square. Look from the sidewalk.',
links=[W('Bank of Commerce (El Dorado, Arkansas)'),NR('82002145'),FORM('3760e730-6a4e-482b-919d-7881c1538032','Bank of Commerce')],
brick='yes',bcol='red',stars='3'),

N('rialto-theatre-el-dorado','Rialto Theatre','El Dorado','ar','theatre','standing',33.21093,-92.66312,'exact','view','walk','','1929',
'Finished in September 1929 at a cost of $250,000 for the McWilliams family, who held shares in a statewide chain of movie houses. It seated '
'1,400 and stands on the foundation of an earlier Rialto of 1918. Black patrons had their own side door and the back of the balcony, behind a '
'three-foot barrier. Restoration was begun as part of the Murphy Arts District plan; how far it has got was not checked.',
look='The brick front is laid in a basketweave pattern under a stone frieze and cornice, with Egyptian-style details at the entrance and '
'capitals on paired stone pilasters. The old side door is still there.',
accn='117 East Cedar Street, one block south of the courthouse square. Look from the street; check before expecting to get in.',
links=[W('Rialto Theatre (El Dorado, Arkansas)'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/rialto-theater-12985/'),NR('86001888'),FORM('284e6c67-1268-4729-b137-5faca6dfb9eb','Rialto Theatre')],
arch='Kolben, Hunter & Boyd',builder='W. B. Smith',archw='the National Register form',brick='yes',bcol='red',stars='3'),

N('first-presbyterian-church-el-dorado','First Presbyterian Church','El Dorado','ar','worship','standing',33.21219,-92.66170,'exact','view','walk','','1926',
'The congregation was organised in 1846. Its church bell went to the Confederacy to be melted into cannon balls. This building, the '
'congregation\'s new home after the oil boom, was finished in 1926. The Register form says it was the only one of the new churches of the boom '
'in the Collegiate Gothic style.',
look='A one-storey brick church with terra cotta trim, a great pointed window over the arched entrance porch, brick buttresses and a tall '
'Gothic bell tower.',
accn='300 East Main Street. Look from the sidewalk.',
links=[W('First Presbyterian Church (El Dorado, Arkansas)'),NR('91000579'),FORM('829c8756-ba73-4617-80da-65fa3d7073d4','First Presbyterian Church')],
arch='R. H. Hunt & Associates',archw='the National Register record and form',brick='yes',bcol='red',stars='3'),

N('el-dorado-municipal-building','El Dorado Municipal Building (City Hall)','El Dorado','ar','gov','standing',33.21306,-92.66578,'exact','view','walk','','1927–1928',
'El Dorado built this city hall as the oil boom filled the town. Eugene John Stern of the Little Rock firm Mann and Stern designed it in 1927. '
'A city jail was later added to the rear wing.',
look='A dressed limestone front with a square tower in the middle that steps back toward the top, fluted pilasters, carved panels and swags, '
'a mix of Art Deco and Classical. The back is plain buff brick.',
accn='204 North West Avenue. Look from the sidewalk.',
links=[W('Municipal Building (El Dorado, Arkansas)'),NR('83001167'),FORM('c75b0282-3a49-452d-b880-816473142800','Municipal Building')],
arch='Mann & Stern',archw='the National Register record and form',brick='no',bcol='buff',stars='3'),

N('griffin-auto-company-el-dorado','Griffin Auto Company Building','El Dorado','ar','shop','standing',33.21022,-92.66298,'exact','view','walk','','1928',
'A car dealership with a filling station at one end, a showroom in the middle and a service shop behind, opened in October 1928. The Register '
'form of 2001 says it had changed little by then apart from some wear and new uses. A 2016 photograph shows work going on at the filling '
'station end.',
look='The open drive-through filling station is the showy part: glazed terra cotta, tapestry brick and a blind arcade of little columns '
'wrapping two sides, with a barrel-vaulted roof over the service shop behind.',
accn='117 East Locust Street. Look from the street; the inside was not checked.',
links=[NR('01000525'),FORM('0b00b7f7-7805-4c52-a92d-6a967d8f0397','Griffin Auto Company')],
brick='some',bcol='mixed',stars='3'),

N('rumph-mortuary-el-dorado','Rumph Mortuary','El Dorado','ar','shop','standing',33.21373,-92.66620,'exact','view','walk','','1927',
'Dr. John B. Rumph moved to El Dorado in 1921, at the start of the boom, and began this building in 1927. It cost $55,000 and was counted one '
'of the finest funeral homes in Arkansas. When the Register listed it, it was still a mortuary.',
look='Two storeys of dark red brick sharply trimmed in white cast concrete, with Gothic details around the middle entrance and a '
'porte-cochere on each side.',
accn='312 West Oak Street, just west of downtown. A private business: look from the sidewalk and leave mourners in peace.',
links=[NR('100001237'),FORM('003a5699-4fad-417a-8817-5a30c213ea27','Rumph Mortuary')],
brick='yes',bcol='red',stars='2'),

N('jh-mcwilliams-house-el-dorado','J. H. McWilliams House','El Dorado','ar','mansion','standing',33.21319,-92.66661,'exact','view','walk','','1925–1926',
'J. H. and Myrtelle McWilliams decided in 1924 to build two blocks from downtown, on what was then one of the best streets in town, and the '
'family stayed more than 50 years. The Register form calls it the last of a row of oil-boom mansions on Oak Street.',
look='Buff brick in a Spanish and Mediterranean manner: a dark green glazed tile roof with wide bracketed eaves, brick quoins at the corners, '
'carved limestone capitals and lintels, and an arched front door under a porch with two fluted columns.',
accn='323 West Oak Street. Private property: look from the sidewalk.',
links=[NR('02001044'),FORM('1898fefb-2c15-495b-b969-4d764985f370','J. H. McWilliams House')],
arch='Kolben, Hunter & Boyd',archw='the National Register record and form',brick='no',bcol='buff',stars='3'),

N('el-dorado-junior-college-building','El Dorado Junior College Building','El Dorado','ar','school','standing',33.20943,-92.66633,'exact','view','walk','','1905',
'Built in 1905 as El Dorado\'s brick school, from local brick and pine, by the contractor J. F. Hanson of Camden; a Presbyterian minister who '
'was also a brick mason worked on it and helped design it. From 1925 it housed the first junior college in southwest Arkansas. South Arkansas '
'College has used it since 1976. Lightning set the attic on fire in April 2018. Behind it stands a gym built by the Works Progress '
'Administration in 1940.',
look='A three-storey red brick building with paired white Doric columns at the entrance. The gym has a barrel-vaulted roof and a cornerstone '
'marked USA 1940 WPA.',
accn='300 South West Avenue, on the South Arkansas College campus. Look from outside; respect campus rules and classes.',
links=[W('El Dorado Junior College Building'),NR('78000633'),FORM('fee2a9f9-f52d-4f9a-a42b-ed05a2120aaa','Junior College Building'),
L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/El-Dorado-Junior-College-5502'),
L('News of the 2018 fire (goeldorado.com)','https://www.goeldorado.com/news/storm-aftermath-child-killed-power-cut-southark-building-struck/')],
builder='J. F. Hanson',archw='the National Register form',brick='yes',bcol='red',stars='2'),

N('el-dorado-apartments','El Dorado Apartments','El Dorado','ar','house','standing',33.21532,-92.66073,'exact','view','walk','','1926',
'Housing was makeshift in the first years of the oil boom. James Saye Smith\'s real estate company built these twenty-four small flats in 1926 '
'for the oil people who moved from town to town. Cheshire Peyton designed them.',
look='A flat-roofed two-storey red brick block with limestone squares set into the brickwork and a heavy cornice. Over the door a canopy hangs '
'on iron chains from the mouths of two limestone lions.',
accn='420 Wilson Place. Private homes: look from the sidewalk.',
links=[W('El Dorado Apartments (El Dorado, Arkansas)'),NR('83003549'),FORM('b32a74a4-23f5-4dcf-96ea-bdfedd68256a','El Dorado Apartments')],
arch='Cheshire Peyton',builder='James Saye Smith',archw='the National Register form',brick='yes',bcol='red',stars='2'),

N('newton-house-museum','Newton House Museum','El Dorado','ar','house','standing',33.21508,-92.66150,'exact','open','walk','','c.1849',
'Believed the oldest house in El Dorado. It was long said to have been built by Matthew Rainey, who gave the land for the town, and the 1974 '
'Register form still says so and has it finished by 1853. Later research by a descendant of the Newton family found that John and Penelope '
'Newton built it, about 1849 by the Encyclopedia of Arkansas. It was moved from Peach Street in 1909 or 1910 and is now a museum.',
look='A two-storey Greek Revival frame house with simple Doric columns at the front and side porches, brick chimneys and original doors.',
accn='510 North Jackson Avenue. The preservation society\'s page says tours are by appointment only, free, with donations welcome.',
links=[W('Newton House Museum'),L('Encyclopedia of Arkansas','https://encyclopediaofarkansas.net/entries/newton-house-museum-8567'),
L('South Arkansas Historical Preservation Society','https://www.soarkhistory.com/newton'),NR('74000501'),FORM('0c1e12ee-8f01-4b39-a68c-c6cdf5efb180','Rainey House')],
hours='Guided tours by appointment',brick='some',bcol='red',stars='3'),

N('mckinney-house-el-dorado','Henry Crawford McKinney House','El Dorado','ar','mansion','standing',33.21505,-92.65902,'exact','view','walk','','1925',
'Built in 1925 on a property already laid out by a Chicago landscape firm, with a fish pond, tennis court and swimming pool made before the '
'house. Charles L. Thompson of Little Rock designed it and Paul Heerwagen decorated it.',
look='Red brick and stucco with stone trim, a tile roof, and a tall portico of four stone columns under a pediment with a round window.',
accn='510 East Faulkner Street. Private home in wooded grounds: look from the street.',
links=[NR('83001157'),FORM('be2bd781-6c1d-4186-ae78-37c215e19d3b','McKinney House')],
arch='Charles L. Thompson',archw='the National Register record and form',brick='yes',bcol='red',stars='2'),

N('charles-murphy-house-el-dorado','Charles H. Murphy Sr. House','El Dorado','ar','mansion','standing',33.22004,-92.66022,'exact','view','walk','','1925–1926',
'Charles H. Murphy Sr. was a banker and timber dealer whose land holdings became very valuable when oil was struck. Charles L. Thompson '
'designed this house for him on a six-acre lot landscaped by a Memphis firm.',
look='A two-and-a-half storey Tudor Revival house: red brick with half-timbered stucco in the gables, a tile roof with nine gabled '
'projections and limestone trim, behind an iron fence on brick posts.',
accn='900 North Madison Avenue. Private home: look from the street.',
links=[NR('83001168'),FORM('e09df2c3-859d-46c8-a0b7-b77dae01f866','Charles H. Murphy Sr. House')],
arch='Charles L. Thompson',archw='the National Register record and form',brick='yes',bcol='red',stars='3'),

N('randolph-james-house-el-dorado','Randolph James House','El Dorado','ar','house','standing',33.22341,-92.66016,'exact','view','walk','','1927',
'Built in 1927 by the contractor Charles Skinner from a design by Mann and Stern. The Register form calls it an outstanding example of the '
'Spanish Revival style.',
look='Stucco walls, a clay tile roof and two little balconies on the front, one of iron and one of wood. A two-storey garage with a flat '
'above stands behind.',
accn='1212 North Madison Avenue. Private home: look from the street.',
links=[NR('12000277'),FORM('72191a08-5685-4a9b-8533-5241b51e4c6d','Randolph James House')],
arch='Mann & Stern',builder='Charles Skinner',archw='the National Register record and form',brick='no',stars='3'),

N('dual-state-monument-union-county','Dual State Monument','Junction City','ar','curio','standing',33.01102,-92.36807,'exact','view','drive','','1931',
'A monument that sits astride the line between Arkansas and Louisiana, in pine woods. George Donaghey, a former governor of Arkansas who was '
'born a mile away on the Louisiana side and raised on the Arkansas side, had it built in 1931 for the hundredth year of the boundary. It was '
'dedicated in 1933 as the centre of a new 49-acre state park. Neither state developed the park, and Arkansas sold all but a small plot in 1975.',
look='A squat block of cast concrete about eleven feet long inside an iron fence, among pines. Art Deco carvings fill the east and west ends, '
'and long inscriptions cover the north face, for Arkansas, and the south face, for Louisiana.',
accn='About 10 feet north of Union County Road 86, near Aurelle, where the road crosses into Louisiana. The Register form calls the property '
'private and says Arkansas kept 1.9 acres round the north half when it sold the rest of the old park in 1975. Look from the road side of '
'the fence. Parking was not checked. Trees hide the spot from the air.',
links=[NR('99001354'),FORM('20266aac-d7ed-4038-be75-40a5a0206c18','Dual State Monument')],
stone='THIS MONUMENT COMMEMORATING THE 100TH YEAR SINCE THE ESTABLISHMENT OF THE LINE BETWEEN ARKANSAS AND LOUISIANA ERECTED 1931 A.D. BY GEORGE W. DONAGHEY',
stonew='read from a photograph of the north face on Wikimedia Commons',brick='no',stars='3'),

N('jt-murphy-crater-norphlet','J. T. Murphy No. 1 Crater','Norphlet','ar','curio','traces',33.34222,-92.66844,'site','view','walk','','1922',
'On May 14, 1922, a drilling crew finishing an oil well struck a huge pocket of natural gas. The well blew out, the derrick was destroyed, '
'a fire burned for some hours, and the well went on erupting for weeks until it had dug a crater about 450 feet across and more than 50 feet '
'deep. It was cotton ground then; the land round it was largely abandoned and has grown back to forest.',
look='A wooded crater with a pool on the east side, where the Register form says oil still rises to the surface. The smaller craters beside it '
'have sunk into one large oblong one.',
accn='Off Firetower Road north of Norphlet. The Register form says the county keeps a fence round the site and mows it from time to time. Look from '
'outside the fence; do not go in. Whether it can be seen from the road was not checked.',
links=[NR('07001435'),FORM('70de32b7-74d3-4dde-bcd2-d9fb84d92d77','Murphy Crater')],
brick='no',stars='3'),

N('downtown-smackover','Downtown Smackover','Smackover','ar','town','standing',33.36530,-92.72480,'area','public','walk','','c.1925',
'Smackover had 129 people in 1920. The oil wells that came in during 1922 made it a boom town, and a fire in 1925 took the wooden buildings '
'at the south end of Broadway; brick stores went up in their place. The historic district lists sixteen buildings, most of them from 1925.',
look='Mostly one-storey brick storefronts, some buff, some red and some painted, with plain parapets along Broadway. Among them are a former Methodist church of 1925 in a Spanish '
'Mission and Colonial mix, now the library, and an old fire station that later became part of the jail.',
accn='Public streets. The buildings are private or town-owned: look from the sidewalk and park along the street.',
links=[NR('90000884'),FORM('51b7a58c-8e27-4ac9-9af8-8727879dcab3','Smackover commercial district'),
L('Encyclopedia of Arkansas: Smackover','https://encyclopediaofarkansas.net/?p=3385')],
brick='some',bcol='mixed',stars='3'),

N('d-mcdonald-house-smackover','D. McDonald House','Smackover','ar','mansion','standing',33.36372,-92.72600,'exact','view','walk','','1928–1929',
'DeKalb McDonald came from nearby Mount Holly when the first well came in, built a brick commercial block on Broadway and then this house, at '
'a cost of $25,000. The Register form calls it a Mediterranean villa unlike any other building in Smackover.',
look='Beige brick under red clay tile roofs, with two tall chimneys, a porch with a sun room, a porte-cochere and a parapet emblem with the '
'letters M, c and D.',
accn='800 South Broadway. Private home: look from the street.',
links=[NR('90001949'),FORM('0c643885-6eb9-48ab-8954-08e742c94ed4','D. McDonald House')],
brick='no',bcol='buff',stars='2'),

N('willett-house-lisbon','Willett House and farm buildings','Lisbon','ar','farm','standing',33.26940,-92.79315,'exact','view','walk','','1926',
'A Craftsman farmhouse built in 1926, listed with its potato house, feed house, smokehouse, barn and a small shed. Sweet potatoes, corn and '
'cotton were grown here. The feed house had served as the detached kitchen of the family\'s earlier house.',
look='A one-storey frame house with a porch round three sides on battered wooden columns, exposed rafter ends and two large dormers. The farm '
'buildings have tin roofs.',
accn='6563 Mount Holly Road, about a mile and a half east of Lisbon. Private farm: look from the road.',
links=[NR('95001103'),FORM('3aecc739-56de-4b5e-b995-b28027e8b93f','Willett House')],
brick='some',bcol='red',stars='2'),

N('el-dorado-post-office-1931','El Dorado Post Office and Federal Building','El Dorado','ar','post','standing',33.21151,-92.66089,'exact','view','walk','','1931',
'Built in 1931, as El Dorado was laying out its new civic buildings round the courthouse square. The Postal Service\'s records say work was '
'finished that November at a cost of $1,028,791; the district\'s Register form gives $383,000.',
look='A three-storey Classical Revival building of brick and concrete south of the courthouse square.',
accn='101 South Jackson Avenue. A working federal building: look from the sidewalk.',
links=[DISTRICT_FORM,NR('03000773','National Register record: El Dorado downtown district')],
brick='?',stars='2'),
]

PIN_NOTES={
'exchange-bank-el-dorado':'Pin on the corner building at Washington and Oak, seen on a 2025 aerial picture.',
'bank-of-commerce-el-dorado':'Pin on the building at 200 North Washington Avenue, seen on a 2025 aerial picture.',
'rialto-theatre-el-dorado':'Pin on the theatre on Cedar Street, seen on a 2025 aerial picture.',
'first-presbyterian-church-el-dorado':'Pin on the church at 300 East Main Street, seen on a 2025 aerial picture.',
'el-dorado-municipal-building':'Pin on the city hall on West Avenue, seen on a 2025 aerial picture.',
'griffin-auto-company-el-dorado':'Pin on the building at 117 East Locust Street, seen on a 2025 aerial picture.',
'rumph-mortuary-el-dorado':'Pin on the two-storey building at 312 West Oak Street, seen on a 2025 aerial picture.',
'jh-mcwilliams-house-el-dorado':'Pin on the house with the green tile roof at 323 West Oak Street, seen on a 2025 aerial picture.',
'el-dorado-junior-college-building':'Pin on the college building at 300 South West Avenue, seen on a 2025 aerial picture.',
'el-dorado-apartments':'Pin on the building at 420 Wilson Place, seen on a 2025 aerial picture.',
'newton-house-museum':'Pin on the house at 510 North Jackson Avenue, seen on a 2025 aerial picture.',
'mckinney-house-el-dorado':'Pin on the house with the green tile roof at 510 East Faulkner Street, seen on a 2025 aerial picture.',
'charles-murphy-house-el-dorado':'Pin on the large house with the red tile roof at 900 North Madison Avenue, matched on aerial pictures.',
'randolph-james-house-el-dorado':'Pin on the house at 1212 North Madison Avenue, seen on a 2025 aerial picture.',
'dual-state-monument-union-county':'Pin from the state survey and Register position on County Road 86; the monument is under trees and could not be seen from the air.',
'jt-murphy-crater-norphlet':'Pin on the pool in the woods seen on a 2025 aerial picture.',
'downtown-smackover':'Pin at the middle of the Broadway business blocks.',
'd-mcdonald-house-smackover':'Pin on the house with the red tile roof at 800 South Broadway, seen on a 2025 aerial picture.',
'willett-house-lisbon':'Pin on the farmhouse beside Mount Holly Road, seen on a 2025 aerial picture.',
'el-dorado-post-office-1931':'Pin on the building at 101 South Jackson Avenue, seen on a 2025 aerial picture.',
}
