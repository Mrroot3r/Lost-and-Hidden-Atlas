#!/usr/bin/env python3
# Pike County, Mississippi (Holmesville, Magnolia, McComb, Summit, Osyka, Percy Quin State Park), batch ms_wefa,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages
# and survey photographs), its National Register forms (Holmesville, McComb Downtown, Southtown and Kramertown-Railroad
# districts and single properties), Wikipedia, the Preservation in Mississippi blog, SuperTalk Mississippi and Read the
# Plaque. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DF(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PF(n,t): return L('National Register or survey form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
HOLM=DF(1309,'Holmesville Historic District')
DOWN=DF(179,'McComb Downtown Historic District')

BATCH={'key':'ms_wefa','label':'Mississippi: Pike County','added':'2026-12-27 04:21'}

PLACES=[
N('holmesville-chancery-clerks-office','Old Pike County Chancery Clerk\'s Office','Holmesville','ms','gov','standing',31.20387,-90.30888,'exact','view','drive','','1848',
'The one government building left from the years when Holmesville was the first seat of Pike County. It was built in 1848 and long '
'taken for the courthouse, but the National Register district form says research showed it was the clerk\'s office. The county seat '
'moved to Magnolia after an 1873 vote, and the form says the old courthouse beside it burned in 1883, leaving this building alone on '
'the square. A wing was added in 1934 under the sponsorship of the Daughters of the American Revolution.',
look='A small one-story brick building, painted red, with two chimneys, tall 12-over-12 windows with shutters and the 1934 wing '
'making an L. It stands on the open courthouse square.',
accn='1016 Tennessee Street, on the old courthouse square. The form says it is used for storage and for local events. Who owns it '
'and when it opens were not checked; look from the street.',
links=[MD(25024,'State inventory record and photographs'),HOLM],
brick='no',bcol='painted',stars='3'),

N('quin-house-holmesville','Quin House','Holmesville','ms','house','standing',31.20316,-90.30692,'exact','view','drive','','c.1820',
'One of the two oldest buildings in the Holmesville historic district. The National Register form dates it about 1820 in its list of '
'buildings and about 1830 where it tells the family\'s story. A doctor of the Quin family died here in 1909.',
look='A low planter\'s cottage with a deep porch under the main roof, chamfered wooden posts, a plastered front wall with a paneled '
'base like an indoor room, double front doors under a row of small panes, tall 12-over-12 windows and brick chimneys.',
accn='1007 Jefferson Street. A private house: look from the road and do not go onto the grounds.',
links=[MD(25028,'State inventory record and photographs'),HOLM],
brick='some',bcol='red',stars='3'),

N('nicholson-house-holmesville','Nicholson House (Yucca)','Holmesville','ms','house','standing',31.20478,-90.30813,'exact','view','drive','','c.1820',
'A planter\'s cottage built about 1820, also called Yucca. The National Register form counts it with the Quin House nearby as the '
'oldest buildings left in the district. It was the home of a Holmesville doctor, George Nicholson.',
look='A long one-story clapboard house with a porch across the front, a door under a small transom, shuttered 12-over-12 windows '
'and brick chimneys.',
accn='1001 Jefferson Street. A private house: look from the road and do not go onto the grounds.',
links=[MD(25026,'State inventory record and photographs'),HOLM],
brick='some',bcol='red',stars='2'),

N('pike-county-courthouse-magnolia','Pike County Courthouse','Magnolia','ms','gov','standing',31.14330,-90.46004,'exact','view','walk','','1883; remodeled 1917',
'Magnolia won the county seat from Holmesville in an 1873 vote. Wikipedia\'s Holmesville article says a courthouse put up in 1876 '
'burned in 1881. The present one was built in 1883 with an off-center entrance tower, and was thoroughly remodeled in 1917, when '
'the tower came down and the entrance moved to the middle.',
look='A broad white two-story front with a three-bay center pavilion, round tapering columns and a heavy paneled parapet, at the '
'end of a long walk across the lawn. Veterans\' memorials stand in the grounds.',
accn='200 East Bay Street. A working courthouse; office hours were not checked.',
links=[MD(25035,'State inventory record and photographs'),DF(115,'Southtown Historic District')],
brick='no',stars='2'),

N('magnolia-railroad-depot','Magnolia Depot','Magnolia','ms','rail','standing',31.14420,-90.45791,'exact','view','walk','','c.1893',
'The Illinois Central depot in the middle of Magnolia\'s main street, between the two Railroad Avenues. The state inventory dates it '
'about 1893 and calls it one of the oldest depots left in Mississippi; a state survey form says about 1895, after a fire of 1893. '
'It was the door to Magnolia when the town was a resort.',
look='A long one-story wooden building beside the tracks, with shingled gable ends, a bay window, wide eaves and freight doors at '
'the south end. The survey form says the roof was changed after 1915.',
accn='101 East Railroad Avenue. Look from the street, well clear of the tracks, which are in use. Its present use was not checked.',
links=[MD(25182,'State inventory record'),PF(25182,'Magnolia Depot')],
brick='no',stars='3'),

N('victoria-hotel-magnolia','Victoria Hotel','Magnolia','ms','hotel','standing',31.14421,-90.45736,'exact','view','walk','','c.1900',
'A small railroad hotel from Magnolia\'s resort years, across from the depot. The Preservation in Mississippi blog, quoting a 1918 '
'obituary, says Victoria Webb built it after her husband died; she was living in Magnolia by 1900, and newspaper advertisements '
'for the hotel appear from 1908. It was later an antiques shop and is also recorded as the Magnolia Terrace bed and breakfast.',
look='A two-story white masonry building with a corner tower under a steep pointed roof and a two-level porch with a railing. '
'The tower roof shows on an aerial picture of August 2025; the street front was last seen here in older photographs.',
accn='160 Railroad Avenue East, on the corner across from the depot. Private; look from the street. Present use not checked.',
links=[MD(25187,'State inventory record and photographs'),L('Preservation in Mississippi: the Victoria Hotel','https://misspreservation.com/2019/01/15/near-depot-old-stand-good-trade-victoria-hotel-in-magnolia/')],
brick='no',bcol='maybe',stars='3'),

N('muddy-springs-methodist-church','Muddy Springs Methodist Church','Magnolia','ms','worship','standing',31.14464,-90.51596,'exact','view','drive','','1883',
'A plain wooden country church in the pines west of Magnolia, built in 1883 according to the state inventory.',
look='A white clapboard church with a simple front gable, one double door under a transom at the top of a few steps, and a row of '
'tall windows down each side. State photographs date from 2007; an aerial picture of July 2025 shows the church standing.',
accn='On Muddy Springs Road, west of Magnolia. Look from the road. Whether services are still held was not checked.',
links=[MD(33772,'State inventory record and photographs')],
brick='no',stars='2'),

N('mccomb-city-hall','McComb City Hall','McComb','ms','gov','standing',31.24281,-90.45373,'exact','view','walk','','1914–1915',
'McComb\'s city hall, built in 1914-15 (the downtown district form says 1913) and a Mississippi Landmark.',
look='Two stories of tan brick under a red hip roof with a small dormer and deep bracketed eaves, a white columned porch lettered '
'McComb City Hall and big round-arched windows with keystones.',
accn='115 Third Street. A working city hall; office hours were not checked.',
links=[MD(25212,'State inventory record and photographs'),DOWN],
brick='no',bcol='buff',stars='2'),

N('mccomb-fire-station-no-1','McComb Fire Station No. 1','McComb','ms','fire','standing',31.24253,-90.45404,'exact','view','walk','','1928',
'A fire station in Mediterranean style, built in 1928 to a design by J. Howard Ryan and built by August Wennerlund. It is a '
'Mississippi Landmark.',
look='Red brick with a big red engine door under an iron balcony, paired arched windows, wide eaves on carved brackets and a square '
'three-story tower.',
accn='121 Third Street, beside City Hall. Look from the sidewalk and keep the engine door clear. Its present use was not checked.',
links=[MD(25229,'State inventory record and photographs'),DOWN],
arch='J. Howard Ryan',builder='August Wennerlund',archw='McComb Downtown district form: J. Howard Ryan, Architect, August Wennerlund, Builder',
brick='yes',bcol='red',stars='3'),

N('jj-white-memorial-presbyterian-church','J. J. White Memorial Presbyterian Church','McComb','ms','worship','standing',31.24345,-90.45408,'exact','view','walk','','1921–1922',
'A large Gothic Revival church at the head of Main Street, at the crossing called Five Points. It was begun in 1921 and dedicated in '
'1922, to a design by Kramer and Lindsley.',
look='Dark brick with pale stone trim, a square tower crowned with pinnacles, pointed-arch windows with stained glass and a wing '
'with a three-arched porch.',
accn='110 Third Street. A church: look from the street. Service times and visits were not checked.',
links=[MD(25239,'State inventory record and photographs'),DOWN],
arch='Kramer & Lindsley',archw='State inventory: designed by Kramer & Lindsley, architects',
brick='no',bcol='dark',stars='3'),

N('st-alphonsus-catholic-church-mccomb','St. Alphonsus Catholic Church','McComb','ms','worship','standing',31.24482,-90.45665,'exact','view','walk','','1922',
'An Italian Romanesque church with two bell towers, built in 1922. Its cornerstone, in Latin, records that it was laid on the day '
'before the Ides of May, 1922, with Kramer and Lindsley as architects and August Wennerlund as mason.',
look='Red brick with two tall towers of arched openings, a roof of clay barrel tiles, an entry porch on columns and windows of '
'leaded glass in a diamond pattern. Read the Latin cornerstone.',
accn='Delaware Avenue (509 by the state inventory). A church: look from the street. Mass times were not checked.',
links=[MD(25225,'State inventory record and photographs')],
arch='Kramer & Lindsley',builder='August Wennerlund',archw='The cornerstone, read in a state inventory photograph: Kramer & Lindsley architectonibus, Augusto Wennerlund caementario',
stone='LAPIS HIC ANGULARIS POSITUS EST pridie Idus Maias Anno MCMXXII',
stonew='The last two lines of the cornerstone, read from a state inventory photograph taken April 2012',
brick='yes',bcol='red',stars='3'),

N('william-f-holmes-house-mccomb','William Frederick Holmes House (Theosa)','McComb','ms','house','standing',31.24188,-90.45512,'exact','view','walk','','c.1894',
'A Queen Anne house of about 1894, also called Theosa, listed on the National Register for its mix of turreted, irregular Queen Anne '
'massing and classical columns.',
look='A tall house with a round corner tower under a pointed roof, several gables and a front porch on paired columns. State '
'photographs of March 2011 showed peeling paint; its condition now was not checked.',
accn='302 Third Street. A private house: look from the sidewalk.',
links=[MD(25243,'State inventory record and photographs'),PF(25243,'William Frederick Holmes House')],
brick='no',stars='3'),

N('mccomb-railroad-depot-museum','McComb Railroad Depot and Museum','McComb','ms','rail','standing',31.24450,-90.45124,'exact','open','walk','','1901',
'The Illinois Central station of 1901, in a town that grew around the railroad yard. An arsonist set it on fire in May 2021 and it '
'was at first thought a total loss; much of the walls was saved and the building was repaired. SuperTalk Mississippi reported in '
'June 2026 that the McComb Railroad Depot Museum had reopened in it that March. Amtrak\'s City of New Orleans stops here when '
'passengers hold tickets.',
look='A long low station with very wide eaves beside the tracks, its walls in upright boards and clapboard.',
accn='114 North Railroad Avenue. The building belongs to the city of McComb. The museum\'s days and hours in the depot were not '
'checked; ask the museum before going. Stay off the tracks.',
hours='?',
links=[W('McComb station'),MD(25257,'State inventory record'),DF(96,'Kramertown-Railroad Historic District'),
L('SuperTalk: the museum after the 2021 fire','https://www.supertalk.fm/mccomb-railroad-depot-museum-receives-preservation-award-5-years-after-arson/')],
brick='no',stars='3'),

N('percy-quin-ccc-lodge','CCC Lodge, Percy Quin State Park','McComb','ms','park','standing',31.19022,-90.51559,'exact','public','drive','','late 1930s',
'The Civilian Conservation Corps built this lodge as it laid out Percy Quin State Park, begun in 1935 and opened in 1939, the ninth '
'of ten parks the Corps built in Mississippi.',
look='Red brick below and weatherboard gables above, with tall brick chimneys. Photographs of 2016 show the inside: heavy timber '
'trusses, wagon-wheel lamps, wood-paneled walls, a tile floor and a wooden stair.',
accn='Inside Percy Quin State Park, south-west of McComb. Gate fees, park hours and whether the lodge rooms are open to day visitors '
'were not checked.',
links=[MD(25319,'State inventory record and photographs')],
builder='Civilian Conservation Corps',archw='State inventory: built by the Civilian Conservation Corps in the late 1930s',
brick='yes',bcol='red',stars='3'),

N('summit-presbyterian-church-1856','Old Summit Presbyterian Church','Summit','ms','worship','standing',31.28557,-90.46993,'exact','view','walk','','1856',
'A white wooden church the state inventory dates to 1856 and records as the Summit Presbyterian Church. A photograph of 2010 shows a '
'sign there for the Summit Church of Christ.',
look='A pedimented front with four columns above a broad flight of steps, round-headed windows of colored glass, a large arched '
'window on the side and, inside, a pressed-metal ceiling in square panels (photographs of 2022).',
accn='Peters Street, Summit. Look from the street. Which congregation uses it now, and service times, were not checked.',
links=[MD(25372,'State inventory record and photographs')],
brick='no',stars='3'),

N('bank-of-summit-building','Bank of Summit','Summit','ms','bank','standing',31.28353,-90.46755,'exact','view','walk','','c.1890s',
'The finest of Summit\'s commercial buildings, a small bank in Richardsonian Romanesque style. The state inventory dates it about '
'1890; the National Register form says probably the late 1890s.',
look='A two-arched porch of rough pale stone on short piers with carved leaf capitals, and above it red brick and terra cotta with a '
'large three-part arched window and a heavy toothed cornice.',
accn='811 Robb Street, in the middle of town. Look from the sidewalk; present use not checked.',
links=[MD(25371,'State inventory record and photographs'),PF(25371,'Bank of Summit')],
brick='some',bcol='red',stars='3'),

N('liberty-white-depot-summit','Liberty-White Railroad Depot','Summit','ms','rail','standing',31.28422,-90.46655,'exact','view','walk','','1907',
'A small wooden depot of the Liberty-White Railroad, dated 1907 by the state inventory, which also calls it the Holmesville Railroad '
'Depot. It stands by the main line in Summit and is a Mississippi Landmark.',
look='A weathered board building raised on piers, with a wide hipped metal roof on brackets and tall doors. State photographs date '
'from 2010; an aerial picture of September 2025 shows it standing.',
accn='Railroad Avenue East, Summit. Look from the street and stay off the tracks. Hours and use were not checked.',
links=[MD(2145882244,'State inventory record and photographs')],
brick='no',stars='3'),

N('summit-standpipe-1898','Summit Standpipe','Summit','ms','water','standing',31.28478,-90.46769,'exact','view','walk','','1898',
'A water tower about 100 feet tall in the shape of a single pipe, part of the town\'s electric and water plant. Read the Plaque, '
'quoting the marker on it, says bonds were approved in 1897, the works cost 14,000 dollars, the tank held 100,000 gallons and '
'supplied the town until 1950, and it was first painted red, white and blue.',
look='A tall slim tank banded in red, white and blue with the town\'s name down its side. It can be seen from much of downtown.',
accn='709 Laurel Street, inside a fenced yard. Look from the street; do not climb or enter the yard.',
links=[MD(42376,'State inventory record and photographs'),L('Read the Plaque: Summit Standpipe','https://readtheplaque.com/plaque/summit-standpipe')],
brick='no',stars='3'),

N('rising-glory-masonic-hall-osyka','Rising Glory Masonic Hall','Osyka','ms','lodge','standing',31.00481,-90.47137,'exact','view','walk','','1868',
'The hall of Rising Glory Lodge No. 215, chartered in 1857, built in 1868 according to the state inventory.',
look='A tall white two-story wooden building with three round-arched doors, a bracketed cornice and the Masons\' square and '
'compass in a round emblem in the gable. An aerial picture of August 2025 shows it standing.',
accn='201 First Street South. Look from the street. Whether the lodge still meets here was not checked.',
links=[MD(25360,'State inventory record and photographs')],
brick='no',stars='3'),

N('bank-of-osyka-and-old-jail','Bank of Osyka and Old Town Jail','Osyka','ms','bank','standing',31.00512,-90.47005,'exact','view','walk','','c.1901',
'Two brick buildings of about 1901 side by side facing the tracks: the old Bank of Osyka, and the low old town hall and jail, which '
'carries a sign for an Osyka museum and jail. When the state photographed them in December 2007 the bank\'s front was propped with '
'steel beams and its upper windows were empty.',
look='The two-story bank with BANK in raised letters under a patterned brick cornice and an iron-and-wood shop front; next to it the '
'one-story jail with two arched doorways. An aerial picture of August 2025 shows both roofed. Whether the bank has been repaired '
'was not checked.',
accn='539 and 543 Railroad Avenue West. Look from the street; do not go in behind the braces. Museum hours were not checked.',
links=[MD(2117043630,'State inventory record and photographs, the bank'),MD(2117043629,'State inventory record and photographs, the town hall and jail')],
brick='some',bcol='mixed',stars='3'),
]

PIN_NOTES={
'holmesville-chancery-clerks-office':'On the L-shaped roof seen on the aerial, on the courthouse square.',
'quin-house-holmesville':'On the house roof seen among the trees on the aerial, at the state inventory point.',
'nicholson-house-holmesville':'On the red roof seen on the aerial, at the state inventory point.',
'pike-county-courthouse-magnolia':'On the courthouse roof behind its lawn, placed by the street address and the aerial; the state point falls on the trees.',
'magnolia-railroad-depot':'On the long roof beside the tracks seen on the aerial.',
'victoria-hotel-magnolia':'On the building with the pointed tower roof, seen on a USDA aerial of August 2025; the state point falls on the street.',
'muddy-springs-methodist-church':'On the roof seen among the pines, at the state inventory point; a USDA aerial of July 2025 shows it.',
'mccomb-city-hall':'On the roof seen on the aerial, at the state inventory point.',
'mccomb-fire-station-no-1':'On the station roof seen on the aerial, at the state inventory point.',
'jj-white-memorial-presbyterian-church':'On the church roof at Five Points seen on the aerial.',
'st-alphonsus-catholic-church-mccomb':'On the church roof seen on the aerial, at the state inventory point.',
'william-f-holmes-house-mccomb':'On the house seen on the aerial, at the state inventory point.',
'mccomb-railroad-depot-museum':'On the long station roof beside the tracks seen on the aerial.',
'percy-quin-ccc-lodge':'On the older of the two large roofs, seen on a USDA aerial of July 2025; the state point falls between buildings.',
'summit-presbyterian-church-1856':'On the church roof seen on the aerial, at the state inventory point.',
'bank-of-summit-building':'On the building on the south side of Robb Street seen on the aerial.',
'liberty-white-depot-summit':'On the small depot roof beside the tracks, seen on a USDA aerial of September 2025.',
'summit-standpipe-1898':'At the foot of the tank, seen on a USDA aerial of September 2025.',
'rising-glory-masonic-hall-osyka':'On the red roof seen on the aerial, at the state inventory point.',
'bank-of-osyka-and-old-jail':'Between the two roofs seen on a USDA aerial of August 2025, at the state inventory points.',
}

