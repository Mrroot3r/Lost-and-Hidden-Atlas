# December 27, 2026: Walthall County, Mississippi (batch ms_vllh), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records, five National Register nomination forms,
# historical marker pages and their photographs (HMdb), the Walthall County Chamber of Commerce's history pages and 2026 town
# guide, the USPS dropbox listing's address, Preservation in Mississippi on the post office mural, and the 2025 USDA aerial for
# what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(t,n): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def CH(t,p): return L('Walthall County Chamber of Commerce: '+t,'https://www.walthallchamber.com/'+p+'.html')
BATCH={'key':'ms_vllh','label':'Walthall County, Mississippi','added':'2026-12-27 13:47'}

PLACES=[
N('china-grove-methodist-church-walthall','China Grove Methodist Church','Tylertown','ms','worship','standing',31.20941,-90.05793,'exact','view','drive','','1854–1861',
'A white frame church from before the Civil War, on Highway 585 northeast of Tylertown, with its old cemetery beside it. Methodists bought the site from a Baptist congregation '
'in October 1836. The sources differ on the present church: the historical marker says it was built in 1854 at a cost of $100, the National Register says it was completed in '
'1861, and the Chamber of Commerce says it was begun in 1854 and finished in 1861. China Grove once had a post office, a school, mills and houses. The railroad passed it by, '
'and the nomination says only the church was left of the community.',
look='A plain Greek Revival church on brick piers, with tall narrow windows closed by shutters and double doors under a transom. A separate side door opens straight onto the '
'stair to the slave gallery, which is built like a two-story porch with square columns running to the ceiling. The National Register found the matched-board walls, ceiling, '
'pews and pulpit original in 1984, and the church little changed. Inside was not seen for this entry.',
accn='On the east side of Highway 585; the Chamber of Commerce gives the address as 10 China Grove Road. It no longer has a regular congregation and is looked after by '
'Tylertown United Methodist Church. Look from the grounds; no page gives times when it is open.',
links=[NR('84002350'),NF('21339'),HRI('21339'),HM('China Grove Methodist Church','115498'),CH('China Grove Church','china-grove-church')],
conf='mixed',brick='some',bcol='red',stars=3),

N('george-h-collins-house-tylertown','George H. Collins House','Tylertown','ms','house','standing',31.12325,-90.14061,'exact','view','walk','','c. 1870–1875',
'One of the oldest houses in Tylertown, from when the town was a crossroads with two stores and no railroad. George H. Collins, a merchant born in 1857, lived here when the '
'town was incorporated and was its first mayor, from 1908 to 1915, the years Walthall County was formed and Tylertown won the county seat. The two state accounts differ on '
'the dates: the survey record says the house is of about 1870 and was enlarged about 1895, the National Register nomination says about 1875 and about 1908.',
look='A frame cottage of heart pine with a porch across the front, floor-length windows with shutters and a jigsaw-cut balustrade and brackets. A later Queen Anne wing with a '
'small gable of shaped shingles makes the front an L. A 2008 photograph shows a brick walk up to the porch between two garden statues.',
accn='615 Union Road. A private home: look from the road.',
links=[NR('92000102'),NF('20856'),HRI('20856')],
conf='mixed',brick='?',stars=2),

N('tylertown-depot','Tylertown Railroad Depot','Tylertown','ms','rail','standing',31.11512,-90.14159,'exact','view','walk','stations','1906',
'The passenger and freight depot of the New Orleans Great Northern Railroad, later the Gulf, Mobile and Ohio, on the south edge of downtown. It was built in 1906, when the '
'longleaf pine lumber boom brought railroads through the county; a plaque on the wall gives 1909 for that line. The Register nomination calls it the only combined passenger '
'and freight depot in Walthall County. It stood empty for a time and was a flower shop when it was listed in 2000.',
look='A long one-story brick building under a wide roof held out on wooden struts, with the passenger rooms at one end and the freight room with sliding doors at the other. '
'The nomination gives the walls as 12 inches thick. (The state survey record calls it wood-frame; the photographs show brick.)',
accn='On Franklinton Street (State Road 27), south of North Railroad Avenue. In business use: look from outside, or go in as a customer if it is open. A 2026 town guide lists '
'a café at 114 Franklinton Street, the address given for the depot plaque; that it is inside the depot was not confirmed.',
links=[NR('00000378'),NF('32941'),HRI('32941'),HM('Historic Railroad Depot','243152')],
brick='yes',bcol='red',stars=2),

N('mt-moriah-school-walthall','Mt. Moriah School','Tylertown','ms','school','standing',31.05736,-90.09540,'exact','view','drive','','1931',
'A school for Black children southeast of Tylertown, grades 1 to 8, built in 1931. By the community\'s account, the men made the concrete blocks on the site and gave their '
'labor to get the school built. It closed in 1959 when the county\'s Black schools were gathered at a new campus, served as a Head Start center from the late 1960s to 1991, '
'and was repaired after Hurricane Katrina tore its roof in 2005. It reopened as a community center in 2010.',
look='One story with a hipped metal roof. Each block is faced with two raised squares, painted grayish white. It has four classrooms behind big groups of windows, now '
'replacements, and recessed entrance porches lined with beaded board.',
accn='149 Mt. Moriah Road, across from Mt. Moriah Missionary Baptist Church. A privately owned community center: look from the road unless it is open for an event.',
links=[NR('100001031'),NF('35272'),HRI('35272')],
brick='no',bcol='none',stars=2),

N('walthall-county-training-school-ginntown','Walthall County Training School (Ginntown School)','Tylertown','ms','school','standing',31.07057,-90.14644,'exact','view','drive','','1920–1922',
'A Rosenwald school built by the Black community of Ginntown, south of Tylertown. The community had held school since the 1870s, first in a log shed. In 1920 it got a $1,400 '
'grant from the Julius Rosenwald Fund; the building cost $6,995, of which Black residents raised $5,445. It was probably finished late in 1921 or early in 1922. It was the '
'county\'s high school for Black students until 1959, with dormitories for boys and girls. This is the only building left of the campus. The National Register calls it the '
'most complete example of the Fund\'s plan No. 400 and one of fewer than twenty Rosenwald schools left in Mississippi.',
look='A long one-story frame school painted dark brown, with a metal roof, braces under the clipped gables and two groups of five tall windows facing Ginntown Road. It was '
'restored in 2008–2010 after Hurricane Katrina damaged it. A state marker stands in front.',
accn='181 Ginntown Road, just west of Antioch M.B. Church. Privately owned and used for community gatherings: look from the road.',
links=[NR('100001032'),NF('35229'),HRI('35229'),HM('Walthall County Training School','115535')],
brick='no',stars=2),

N('simmons-house-mesa','Simmons House','Mesa','ms','house','standing',31.14804,-90.20033,'exact','open','drive','','1904',
'A tall Queen Anne house built in 1904 by S. A. "Sandy" Simmons, who ran a store, a sawmill, a cotton gin, a grist mill, a post office and a farm in the Mesa community. The '
'historical marker says Governor Earl Brewer made him the first sheriff of the new Walthall County. The house stayed in the family until the late 1970s.',
look='Two and a half stories of frame with steep gables and a dormer, and a porch of turned posts and spindle work, with small balconies above the door. The marker stands by '
'the road in front. Photographs show it painted white at one time and dark red and tan at another.',
accn='On U.S. 98 at Mesa, west of Tylertown. A photograph shows a sign for the Harvest Time Guest House in front, and a 2026 town guide lists that guest house at 413 '
'Highway 98 West. Otherwise private: look from the road.',
links=[HM('Simmons House','51631'),HRI('21342')],
brick='?',hours='?',stars=3),

N('walthall-hotel-tylertown','Former Walthall Hotel','Tylertown','ms','hotel','standing',31.11605,-90.13985,'exact','view','walk','hotels','1927',
'J. C. Rimes built this hotel on Beulah Avenue in 1927 for $65,000. The Chamber of Commerce says it was once considered one of the finest hotels in southern Mississippi. It '
'is not on the National Register.',
look='A long two-story brick building with a wide hipped roof and, over one end, a curved gable with a round window. An old picture shows a columned porch along the front; '
'later the ground floor was divided into storefronts. The Chamber\'s pictures show the old staircase still in place and the upstairs stripped to the framing. How it looks '
'today was checked only from the air, where the roof is whole.',
accn='Beulah Avenue, downtown. Look from the sidewalk. No page says it is open to the public; do not go in.',
links=[CH('Former Walthall Hotel','former-walthall-hotel')],
brick='some',bcol='red',stars=3),

N('tylertown-post-office-mural','Tylertown Post Office and its 1941 mural','Tylertown','ms','post','standing',31.11567,-90.13943,'exact','open','walk','','1940',
'A brick Colonial Revival post office of 1940 with a New Deal mural inside: "Rural Mississippi, From Early Days to Present", by Lucile Blanch, finished in 1941. Blanch '
'painted it on the wall here in town, not on canvas somewhere else, and townspeople watched places they knew appear in it. The building follows the same government design as '
'the post offices at Crystal Springs, Hazlehurst and Forest.',
look='One story of red brick with classical trim. The mural is inside; an article of 2013 shows it there.',
accn='622 Beulah Avenue. A working post office: go in during lobby hours. Those hours were not found. Do not photograph people at the counter.',
links=[HRI('20858'),L('Preservation in Mississippi: the mural','https://misspreservation.com/2013/04/30/rural-mississippi-from-early-days-to-present/')],
arch='Louis A. Simon',archw='State inventory: designed and built under the direction of Louis A. Simon, Supervising Architect.',
builder='Dye & Mullings',
brick='yes',bcol='red',hours='?',stars=3),

N('tylertown-united-methodist-church','Tylertown United Methodist Church','Tylertown','ms','worship','standing',31.11563,-90.14282,'site','view','walk','','c. 1920',
'The Methodist church on Beulah Avenue, which the state survey dates to about 1920 and calls Gothic Revival. It grew out of the old China Grove church northeast of town.',
look='A large church on the corner, with a rounded wing at the back. The state record gives no more description, and no ground photograph of it was found for this entry.',
accn='902 Beulah Avenue. An active church: look from the sidewalk, or go to a service. Service times were not found.',
links=[HRI('20860'),CH('China Grove Church','china-grove-church')],
brick='?',stars=2),

N('founders-cemetery-tylertown','Founders Cemetery','Tylertown','ms','burial','standing',31.12215,-90.13925,'site','view','walk','cemeteries','1819–1919',
'The burying ground of Tylertown\'s first families, on land Joseph Thornhill bought in 1819. William Tyler, who gave the town its name, is among those buried here, with more '
'than thirty children and soldiers of the Revolution, the War of 1812 and the Civil War. Burials ended in 1919.',
look='Old headstones under large trees, with a state marker by Ball Avenue. The county\'s Chamber of Commerce has pages about the cemetery\'s restoration and a twilight tour.',
accn='Ball Avenue north of College Street, near 610 Ball Avenue. Who owns it was not found: look from the street unless it is plainly open, and do not move or rub the stones.',
links=[HM('Founders Cemetery','153080'),CH('Founders Cemetery','founders-cemetery')],
brick='?',stars=2),
]

PIN_NOTES={
'china-grove-methodist-church-walthall':'On the church roof, seen on the 2025 aerial beside the cemetery.',
'george-h-collins-house-tylertown':'On the L-shaped house seen from the air on Union Road. The Register and state survey points fall 30 to 120 m away.',
'tylertown-depot':'On the long depot building, seen from the air.',
'mt-moriah-school-walthall':'On the school, seen from the air.',
'walthall-county-training-school-ginntown':'On the school, seen from the air.',
'simmons-house-mesa':'On the house north of the Highway 98 junction, seen from the air; the state survey point agrees.',
'walthall-hotel-tylertown':'On the building the Chamber of Commerce circles on its own aerial picture, seen again on the 2025 aerial.',
'tylertown-post-office-mural':'On the building OpenStreetMap maps as the post office. The street-address lookup falls farther east, on an open lot.',
'tylertown-united-methodist-church':'On the larger church building at the corner, near the geocoder\'s point for the church. Which part of the church grounds is the building of about 1920 was judged from the air.',
'founders-cemetery-tylertown':'In the cemetery, between the geocoder\'s point and the marker, on open ground with stones seen from the air under trees.',
}
