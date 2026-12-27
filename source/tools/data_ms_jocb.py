# December 27, 2026: Webster County, Mississippi (batch ms_jocb), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and photographs, the National Register
# nomination forms for the Eupora Historic District, Wood Home for Boys and the Pittman Log House, historical marker pages
# (HMdb), MSGenWeb pages, the Preservation in Mississippi blog, a WCBI news story, and dated aerial pictures (USDA, September
# 2025) for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
EHD=L('Eupora Historic District, National Register nomination (Park Service copy)','https://npgallery.nps.gov/GetAsset/c311b87f-90a8-4dbd-a1ee-1dafe23927fb')
BATCH={'key':'ms_jocb','label':'Webster County, Mississippi','added':'2026-12-27 16:57'}

PLACES=[
N('downtown-eupora-ms','Downtown Eupora','Eupora','ms','town','standing',33.54130,-89.26867,'site','public','walk','','1889–1961',
'A railroad town that grew from a settlement called Early Grove when the Georgia Pacific line came through in the late 1880s; it was incorporated as Eupora in 1889. '
'The National Register district, listed in 2011, takes in the store blocks on North Dunn Street and the streets of houses, schools and churches around them.',
look='North Dunn Street is lined with one and two story brick fronts built between about 1900 and 1935. The odd-numbered side stands almost four feet above the street '
'at its north end, and people call it the high side. Look for the egg-and-dart cornice of the old bank at 31 North Dunn, the black glass storefront put on number 5 in '
'1954, and the ticket booth of the Bly Theater at number 24. Two lots at the north end of the east side show as open, roofless walls on a September 2025 aerial; '
'a fire in July 2014 destroyed three buildings on Fox and Dunn Streets.',
accn='Public streets, open at any time. The buildings are businesses and private property: look from the sidewalk.',
links=[NR('11000472'),EHD,HM('77141','Eupora'),L('WCBI: Fire destroys businesses in downtown Eupora (2014)','https://www.wcbi.com/?p=42301')],
brick='some',bcol='mixed',stars=3),

N('eupora-depot-ms','Eupora Depot','Eupora','ms','rail','standing',33.54023,-89.26900,'exact','view','walk','stations','1889',
'The wooden passenger depot of the Georgia Pacific Railroad, built in 1889, the year the town was incorporated. The district nomination calls it the oldest '
'building left in Eupora. The freight depot and platforms that stood beside it are gone.',
look='A long one-story building under a metal shingle hip roof, with a porch roof on knee braces running all the way round, horizontal siding below and board and batten above.',
accn='855 South Dunn Street, beside working tracks: stay off the rails. The county development authority used the building when the district was listed in 2011.',
links=[HRI('30027'),EHD],
brick='no',stars=2),

N('eupora-flatiron-825-dunn','Flatiron Building, South Dunn Street','Eupora','ms','shop','standing',33.53984,-89.26894,'exact','view','walk','','about 1915',
'A small two-story brick building shaped like a flatiron, built about 1915 to fit a triangular corner just south of the railroad.',
look='The narrow end is barely wider than its garage door. Photographs from 2010 show bare red brick with traces of white paint, stepped brickwork at the corners, '
'arched upstairs windows boarded with wood and recessed panels in the parapet. Its condition today was not checked beyond a September 2025 aerial, which shows it standing.',
accn='825 South Dunn Street. Private property: look from the street.',
links=[HRI('30033'),EHD],
brick='some',bcol='mixed',stars=3),

N('eupora-high-school-1940','Old Eupora High School','Eupora','ms','school','standing',33.54366,-89.27332,'exact','view','walk','','1938–1940',
'A high school of poured concrete designed by the Jackson architect E. L. Malvaney and built as a Works Progress Administration project. A preservation blog dates it '
'from 1938 to 1940; the district nomination says it was completed in 1939. Malvaney wrote that concrete was chosen after other materials failed to meet the job\'s needs.',
look='A U-shaped building with a tall middle block, which holds the auditorium, between two lower wings. Above each tall window is a round plaque with an open book and '
'a torch in relief.',
accn='95 Clark Avenue. It held the county school district offices when the district was listed in 2011. It is on a school campus: look from the street, and keep off the grounds in school hours.',
links=[HRI('30028'),EHD,L('Preservation in Mississippi: Eupora High School','https://misspreservation.com/2013/10/29/new-deal-in-mississippi-eupora-high-school/')],
brick='no',arch='E. L. Malvaney',archw='National Register district nomination and the Preservation in Mississippi blog',stars=3),

N('eupora-community-house','Eupora Community House','Eupora','ms','civic','standing',33.54283,-89.26831,'exact','view','walk','','about 1938',
'One of the community houses put up in Mississippi towns in the 1930s. The district nomination says it was built with Works Progress Administration labor about 1938; '
'a preservation blog treats that as likely rather than proved.',
look='A long one-story building faced in rough stone, with brick corner blocks and trim and a porch gable carried on a brick arch.',
accn='150 North Dunn Street. The city hall and fire station of 1975 are attached to it. Look from the street; whether the hall can be visited was not checked.',
links=[HRI('30031'),EHD,L('Preservation in Mississippi: Eupora Community Center','https://misspreservation.com/2013/10/22/new-deal-in-mississippi-eupora-community-center/')],
brick='some',bcol='mixed',stars=2),

N('eupora-post-office-1941','Eupora Post Office','Eupora','ms','post','standing',33.54239,-89.26892,'exact','open','walk','','1940–1941',
'A New Deal post office of poured concrete under the Supervising Architect Louis A. Simon, built by Algernon Blair\'s company. The district nomination says it was '
'completed in 1940; the state inventory says 1941. Tom Savage\'s mural "Cotton Farm" was painted for it in 1945.',
look='A white five-bay front at the top of a long flight of steps, with Art Deco touches and an eagle carved in relief over the door. Whether the mural still hangs '
'inside was not checked.',
accn='107 North Dunn Street. A working post office. Counter and lobby hours were not checked.',
links=[HRI('30026'),EHD,L('Preservation in Mississippi: Eupora Post Office and Mural','https://misspreservation.com/2013/10/15/new-deal-in-mississippi-eupora-post-office-and-mural/')],
brick='no',arch='Louis A. Simon',builder='Algernon Blair',archw='District nomination, state inventory and the Preservation in Mississippi blog',hours='?',stars=2),

N('eupora-united-methodist-church','Eupora United Methodist Church','Eupora','ms','worship','standing',33.54188,-89.27086,'exact','view','walk','','1940',
'A red brick church in a simple Gothic Revival style, completed in 1940.',
look='The front has no door: a wide pointed window in cast stone tracery sits between brick buttresses, and you enter through a doorway with a pointed arch at the foot of '
'the tower behind.',
accn='434 West Fox Avenue. An active church: look from the street unless you come for a service. Service times were not checked.',
links=[HRI('30032'),EHD],
brick='yes',bcol='red',stars=2),

N('eupora-moderne-dealership-1850','Streamlined Car Dealership, Veterans Memorial Highway','Eupora','ms','shop','standing',33.54178,-89.26702,'exact','view','walk','','about 1940',
'A car dealership of about 1940 in the streamlined style of its day. When the district was listed in 2011 it was in use as an office, with the county extension service in it.',
look='Red brick in three steps back from the highway, each with a rounded corner, a band of upright bricks along the parapet and angled brick sills.',
accn='1850 Veterans Memorial Boulevard. Look from the sidewalk; who uses it now was not checked.',
links=[HRI('2145886932'),EHD],
brick='yes',bcol='red',stars=2),

N('central-service-eupora','Central Service Building','Eupora','ms','shop','standing',33.54059,-89.26838,'exact','view','walk','','about 1940',
'A brick car dealership of about 1940 on a downtown corner. By 2011 it had been turned into a restaurant.',
look='The corner is cut off at an angle to face the crossing, with the words CENTRAL SERVICE standing in letters on top of the parapet.',
accn='2728 West Roane Avenue. A business property: look from the sidewalk. Who uses it now was not checked.',
links=[HRI('2145886917'),EHD],
brick='yes',bcol='red',stars=2),

N('eupora-coop-gin','Eupora Co-op Gin','Eupora','ms','industry','standing',33.53914,-89.26843,'exact','view','walk','','about 1935',
'A surviving building of a cotton gin. Eupora had several gins when cotton was its main trade; this one of about 1935 is what is left on South Dunn Street.',
look='A tin-sided gin house with roof vents and a lean-to roof down one side. The district nomination says the words CO-OP GIN could still be read in the gable.',
accn='At 800 South Dunn Street. It was fenced in a 2010 photograph: private property, look from the road.',
links=[HRI('2145886817'),EHD],
brick='no',stars=2),

N('eupora-721-south-dunn-house','Queen Anne House, 721 South Dunn Street','Eupora','ms','house','standing',33.53839,-89.26902,'exact','view','walk','','about 1915',
'A large wooden house of about 1915 in the classical kind of Queen Anne style, one of the grandest in the Eupora district.',
look='Two stories under a tall pyramid roof, a porch on square columns wrapping round the front and side, a dormer with three windows and brick steps up the bank.',
accn='A private home: look from the sidewalk only.',
links=[HRI('2145886811'),EHD],
brick='no',stars=2),

N('denton-house-eupora','Denton House','Eupora','ms','house','standing',33.54061,-89.27023,'exact','view','walk','','about 1904',
'A one-story wooden house of about 1904. When the district was listed in 2011 it was in use as a Catholic church.',
look='Crossed gables with a carved bargeboard in the front peak and a porch on columns set on brick piers.',
accn='2620 West Roane Avenue. Private property: look from the sidewalk.',
links=[HRI('2145886915'),EHD],
brick='no',stars=2),

N('eupora-doss-building','Doss Building (Taylor Machine Works)','Eupora','ms','industry','standing',33.54028,-89.25953,'exact','view','drive','','about 1940',
'A machine shop of about 1940, once the Taylor Machine Works, part of Eupora\'s industry. It was made a Mississippi Landmark in 2011 at the county supervisors\' request.',
look='A long, low, pale front with big shop windows and a wide vehicle door. A September 2025 aerial shows a sound metal roof.',
accn='2980 East Roane Avenue. Look from the road. Present owner and use not checked.',
links=[HRI('2145887133')],
brick='no',stars=1),

N('old-webster-county-jail-walthall','Old Webster County Jail','Walthall','ms','jail','standing',33.60792,-89.27854,'exact','view','walk','','1892',
'The county jail of 1892, a square two-story brick lockup. The 1915 courthouse that stood beside it burned in 2013 and was demolished in early 2016; the jail survived. '
'It was made a Mississippi Landmark in 1990.',
look='Red brick with a corbelled cornice, arched doors and tall windows closed by their iron bars. A 2008 state photograph shows a town hall sign over the door and steel '
'plate and barred cell doors still inside.',
accn='In the village of Walthall, just northwest of the courthouse square. Look from the street. Whether it is opened to visitors was not checked.',
links=[HRI('30049'),HM('155264','Webster County Courthouse')],
brick='yes',bcol='red',stars=3),

N('mantee-depot','Mantee Railroad Depot','Mantee','ms','rail','standing',33.73233,-89.05546,'exact','view','drive','stations','about 1905–1907',
'The passenger and freight depot of the railroad that reached Mantee in 1904, later the Gulf, Mobile and Ohio. The state inventory says it was built in 1905 and also '
'gives about 1907. The last train stopped in 1982. The building was moved back to its original spot in 2013 and renovated in 2016 as the town hall.',
look='A long, low wooden depot beside the highway, the only building left from the town\'s first years according to the state inventory.',
accn='On First Street (Mississippi 46). The town hall: its office hours were not checked.',
links=[HRI('2117043083'),HM('314640','Mantee Railroad Depot')],
brick='no',stars=2),

N('wood-hall-mathiston','Wood Hall, Wood Junior College','Mathiston','ms','school','standing',33.54504,-89.12567,'exact','ask','drive','','1914',
'A brick boys\' dormitory built in 1914 for Bennett Academy, the Methodist school that became Wood Junior College. It is the oldest building on the campus. The college '
'closed; the campus was bought for a new church use and was being cleaned up in 2023.',
look='Two stories on a raised basement, with a gabled front added about 1936: four tall square columns, an upstairs sleeping porch walled with casement windows and a round '
'window in the gable. Brick arches, belt courses and capped chimneys show on the sides. Its condition inside was not checked.',
accn='On the old college campus off Horton Street in Mathiston. The campus is private: ask before walking on it.',
links=[NR('84002448'),NF('30037'),HRI('30037'),L('WCBI: Campus of former Wood Junior College is under new ownership (2023)','https://wcbi.com/?p=1780097')],
brick='?',stars=3),

N('pittman-log-house','Pittman Log House','Walthall','ms','house','standing',33.64149,-89.27210,'exact','ask','drive','','about 1860–1866',
'One half of a two-room log house from the first generations of settlement. A tree-ring study dated the timbers to about 1860 to 1866. The house partly burned about 1905, '
'and this half was then used for farm storage; the other half came down in 1989.',
look='Split and hewn logs with long ones cantilevered out at both gable ends to carry deep porch roofs, something the nomination found nowhere else in the county. The corner '
'notching changes from square below the cantilevers to half-dovetail above.',
accn='On private land off Pepper Town Road, about three miles north of Walthall, reached by a private drive. Ask the owner before going in; do not expect to see it from the road.',
links=[NF('2145908648'),HRI('2145908648')],
brick='no',stars=2),

N('old-greensboro-ms','Old Greensboro','Tomnolen','ms','town','traces',33.52282,-89.37905,'area','view','drive','cemeteries','1830s–1870s',
'Greensboro was the county seat of old Choctaw County, with about 250 people and some ten businesses. The town was burned during the Civil War and the courthouse in 1871; '
'county lines were redrawn, Walthall became the seat of the new county in 1876, and Greensboro faded away.',
look='A small church with a mowed cemetery beside it, out in the woods and fields. A 2002 account describes a small Methodist church there with what people call the new '
'cemetery, holding burials from Civil War times, and an older, overgrown cemetery off to the east whose spot was not confirmed for this entry.',
accn='North of Tomnolen. Look from the road and the churchyard; the old town site and old cemetery are private or of unknown ownership, so ask before walking them.',
links=[L('MSGenWeb: Webster County history (Rowland, 1925)','https://msgw.org/history/webster.htm'),
L('MSGenWeb: Legends of Old Greensboro (2002)','https://msgw.org/choctaw/oldgreensborolegends.html'),HRI('39889')],
brick='?',stars=2),

N('natchez-trace-marker-mathiston','Natchez Trace Boulder Marker at Mathiston','Mathiston','ms','curio','standing',33.54072,-89.13147,'site','public','drive','','1933',
'A monument set up in January 1933 by the Mississippi Society of the Daughters of the American Revolution to mark where the old Natchez Trace passed Mathiston, before '
'the Natchez Trace Parkway was built.',
look='The 1933 inscription, with lines about the "brave spirits" who travelled the road.',
accn='On top of the road bank at the corner of U.S. 82 and Natchez Trace Road, seen from the road; who holds that strip was not checked, so do not wander off the roadside. Mind the highway traffic.',
links=[HM('97625','Natchez Trace at Mathiston')],
brick='?',stars=1),
]

PIN_NOTES={
'downtown-eupora-ms':'In North Dunn Street between the store fronts.',
'eupora-depot-ms':'On the depot roof north of the flatiron building, seen from the air.',
'eupora-flatiron-825-dunn':'On the building, seen from the air.',
'eupora-high-school-1940':'On the old school, seen from the air.',
'eupora-community-house':'On the building, seen from the air.',
'eupora-post-office-1941':'On the post office, seen from the air.',
'eupora-united-methodist-church':'On the church, seen from the air.',
'eupora-moderne-dealership-1850':'On the building, seen from the air.',
'central-service-eupora':'On the building at the corner, seen from the air.',
'eupora-coop-gin':'On the gin house roof, seen from the air.',
'eupora-721-south-dunn-house':'On the house, seen from the air.',
'denton-house-eupora':'On the house, seen from the air.',
'eupora-doss-building':'On the long roof, seen from the air.',
'old-webster-county-jail-walthall':'On the small red-roofed square building northwest of the courthouse site.',
'mantee-depot':'On the depot beside the highway, seen from the air.',
'wood-hall-mathiston':'On the red-roofed hall, seen from the air.',
'pittman-log-house':'On the small log building in its clearing, seen from the air.',
'old-greensboro-ms':'On the small church in the cemetery; the old town spread beyond it.',
'natchez-trace-marker-mathiston':'At the marker position recorded by HMdb; too small to make out for certain from the air.',
}
