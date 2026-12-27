#!/usr/bin/env python3
# Simpson County, Mississippi (Mendenhall, D'Lo, Magee, Braxton, Pinola, Westville), batch ms_ydhi, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), its National Register form for the Mendenhall Hotel, the county's Heritage Trail markers (HMdb), MageeNews,
# the Simpson County genealogy pages (MSGenWeb), D'Lo Water Park's own site and Preservation in Mississippi.
# Every pin was looked at on a satellite or USDA aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def MN(t,u): return L('MageeNews: '+t,'https://mageenews.com/'+u)
MENM=HM(114429,'Mendenhall')
DLOM=HM(312461,"D'Lo and Finkbine Lumber Company")
TOUR=MN('Historical tour of homes','historical-tour-of-homes-scheduled-for-sunday-april-21st')

BATCH={'key':'ms_ydhi','label':'Mississippi: Simpson County','added':'2026-12-27 12:25'}

SIDEWALK='See it from the public street. It is a private or business building unless said otherwise.'

PLACES=[
# ---- Mendenhall ----
N('mendenhall-hotel-revolving-tables','Mendenhall Hotel and Revolving Tables Restaurant','Mendenhall','ms','hotel','standing',31.95972,-89.87026,'exact','view','walk','','1915, 1926–1927',
'A railroad and highway hotel in two parts: a two-story wooden hotel of 1915 facing the tracks and a brick wing of 1926 and '
'1927. Its dining room became known for food served on revolving tables. The National Register added it in 2023; the form '
'described it as vacant.',
look='At 100 Wm. Gerald Morgan Memorial Drive, across from the tracks: a white-sided two-story house front with a porch below '
'and a smaller balcony above, a dormer in the roof, and the brick wing beside it. The form says the dining room still has the '
'three revolving tables the first owner built; the interior is not open that any source read says.',
accn='Private property, listed as vacant in 2023. See it from the street only.',
links=[L('National Register form (PDF, very large)','https://www.apps.mdah.ms.gov/nom/prop/26047.pdf'),MD(26047),
L('National Register record','https://historypointer.com/nris/resource/100009037')],
brick='?',stars='3',builder='Frank Heil; J. J. Bostic',archw='The National Register form: Frank Heil built the 1915 hotel, J. J. Bostic was contractor for the 1926–1927 wing'),

N('mendenhall-united-methodist-church-1929','Mendenhall United Methodist Church','Mendenhall','ms','worship','standing',31.96289,-89.86887,'exact','view','walk','','1929',
'A brick church of 1929, just east of the county courthouse.',
look='At 331 Ash Street: a steep brick gable front with an arched window, a porch on four white columns at the top of a wide '
'flight of steps, and a tall white steeple. Interior not checked.',
accn='A church in use. See it from the street; service times are not checked.',
links=[MD(100987)],
brick='yes',bcol='red',stars='2'),

N('fortenberry-house-mendenhall-1895','Fortenberry House','Mendenhall','ms','house','standing',31.96170,-89.86862,'exact','view','walk','','1895',
'A Queen Anne house of 1895 near the courthouse, older than the county seat itself: the courts did not settle on Mendenhall '
'until the 1900s.',
look='At 173 Maud Avenue East, a house with a many-gabled roof among trees. No description or photograph of the front was read.',
accn='A private house. Look from the street only.',
links=[MD(2145884446),MENM],
brick='?',stars='2'),

N('thames-house-mendenhall-city-hall','J. F. Thames House (City Hall)','Mendenhall','ms','house','standing',31.96180,-89.87112,'site','view','walk','','c.1895',
'A one-story Queen Anne house of about 1895. The county Heritage Trail marker says Mendenhall\'s City Hall is housed in '
'this "historic Thames House".',
look='At 172 Maud Avenue West, under large trees: a Victorian house with a steep roof. No photograph of it was read, and '
'whether the city still uses it is not checked.',
accn='See it from the street.',
links=[MD(26046),MENM],
brick='?',stars='2'),

# ---- D'Lo ----
N('dlo-old-town-hall','D\'Lo Old Town Hall','D\'Lo','ms','gov','standing',31.98246,-89.90026,'exact','view','drive','','',
'An old storefront with a red brick front that served as the town hall and water department of D\'Lo, a sawmill town that '
'once held several thousand people and now holds a few hundred. A 2008 survey photograph shows it in that use. A photograph '
'of 2021 shows the town hall in a newer frame building instead.',
look='On the corner of Fourth and Poplar: a red brick front with a curved, stepped top between two brick piers, a metal awning '
'hung on rods, and long plain stucco side walls. When it was built is not recorded.',
accn='See it from the street. Who owns or uses it now is not checked.',
links=[MD(26030),W('D\'Lo, Mississippi'),DLOM],
brick='some',bcol='red',stars='2'),

N('dlo-masonic-hall-community-house','D\'Lo Masonic Hall and Community House','D\'Lo','ms','lodge','standing',31.98280,-89.89950,'exact','view','drive','','',
'The two-story hall of D\'Lo Lodge No. 230, also the town\'s community center. A monument here names the D\'Lo people who '
'served in the Second World War: so many went that Life magazine ran a story on the town in July 1942.',
look='At the corner of Fourth and Pine: a tall white weatherboard hall under a metal gable roof, with a door in the gable end '
'up brick steps and, in a 2008 photograph, a sign for the town\'s Second World War veterans.',
accn='See it from the street. The county marker says the hall has been restored and is used; hours are not checked.',
links=[MD(26031),DLOM,W('D\'Lo, Mississippi')],
brick='no',stars='2'),

N('dlo-old-post-office-historical-society','D\'Lo Old Post Office (Ida Thompson Museum)','D\'Lo','ms','post','standing',31.98274,-89.90084,'exact','view','drive','','c.1920',
'A small storefront of about 1920 that was the post office, later the Simpson County Historical Society\'s Ida Thompson '
'Museum. Beside it in 2008 stood the roofless shell of a brick store.',
look='On Fourth Street: a one-story front with a red metal awning and the museum\'s signs in a 2008 survey photograph, and '
'next to it a white-painted brick shop front open to the sky. A red awning still showed in aerial pictures of 2025; '
'whether the open shell beside it survives could not be made out.',
accn='See it from the street. Whether the museum still opens, and when, is not checked.',
links=[MD(2117043021),DLOM],
brick='?',stars='3'),

N('dlo-united-methodist-church','D\'Lo United Methodist Church','D\'Lo','ms','worship','standing',31.98800,-89.90110,'exact','view','drive','','c.1918',
'A Neoclassical church of about 1918, built while the Finkbine sawmill was filling the town.',
look='The state inventory notes an unusual plan: classrooms along both sides of the sanctuary, which can be closed off with '
'movable partitions. Interior not otherwise checked.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(26028),W('D\'Lo, Mississippi')],
brick='?',stars='2'),

N('dlo-rocks-water-park','D\'Lo Rocks (D\'Lo Water Park)','D\'Lo','ms','rock','standing',31.97835,-89.89577,'area','open','walk','','',
'Rock ledges and shoals on the Strong River, a swimming place for generations. A county marker tells of a "whistling rock" '
'here that hummed until a trapper broke it open with an axe, and the rocks were the setting of the siren scene in the film '
'"O Brother, Where Art Thou?". A local history says a small hydroelectric dam and power plant of the 1920s powered the town, '
'and that their remains are part of the park.',
look='The river ledges inside the park. Which of the old dam and power plant can still be seen, and where, is not checked.',
accn='Inside D\'Lo Water Park, 135 Park Road, D\'Lo. Call the park (601-847-4310) for hours and fees before going.',
hours='?',
links=[L('D\'Lo Water Park','https://dlowaterpark.com/'),DLOM,L('MSGenWeb: A history of D\'Lo','https://msgw.org/simpson/places/DLo/DLo.html')],
brick='no',bcol='none',stars='3'),

N('strong-river-bridge-highway-28','Highway 28 Bridge over the Strong River','Pinola','ms','bridge','standing',31.88640,-89.99370,'exact','public','drive','','1941–1945',
'A steel through truss that carries Highway 28 across the Strong River west of Pinola, built during the Second World War. '
'E. W. Hable of Corsicana, Texas, was the contractor.',
look='A seven-panel Parker truss, higher in the middle than at the ends, with girder approach spans on concrete piers, about '
'292 feet in all. It was still standing in an aerial picture of August 2025.',
accn='State Highway 28, a public road: drive across it freely. The traffic is fast and there is no sidewalk on the bridge, so stop only where the shoulder is safe.',
links=[MD(26069)],
brick='no',bcol='none',stars='3',builder='E. W. Hable',archw='The state inventory record, citing Hattiesburg American, August 26, 1941, and Simpson County News, December 20, 1945'),

# ---- Magee ----
N('magee-community-house','Magee Community House','Magee','ms','civic','standing',31.87378,-89.73325,'site','view','walk','','c.1937–1941',
'A brick Colonial Revival community house that has served Magee for parties, plays, rallies and meetings, and held the city '
'library. Its date is told three ways: about 1935 and built by the WPA (the state inventory), 1937 (a city account), and '
'under construction in 1941 (newspapers of that year).',
look='On 1st Avenue NW: a one-story brick house-like hall in the Colonial Revival manner. The Heritage Trail marker stands in '
'front. It houses the Magee Museum; hours are not checked.',
accn='A city building. See it from the street; ask the city about the museum and the inside.',
links=[MD(26035),L('Preservation in Mississippi: Magee Community House, WPA or not?','https://misspreservation.com/2018/04/26/magee-community-house-wpa-or-not/'),
MN('Repair of Magee Community House','repair-of-magee-community-house-coming-along')],
brick='?',stars='2'),

N('jones-boarding-house-magee','Jones Boarding House ("Pink House")','Magee','ms','house','standing',31.87219,-89.73391,'exact','view','walk','','c.1900',
'A two-story house finished about 1900, which the family that owned it believed the railroad company built. It served as a '
'station hotel and house until 1960, then as a daycare, a gallery and restaurant, and a home again.',
look='At 202 1st Avenue SW, a big two-story house near the tracks, known in Magee as the Pink House.',
accn='A private home. Look from the street only.',
links=[MD(26036),TOUR],
brick='?',stars='2'),

N('mcalpin-house-magee','McAlpin House','Magee','ms','house','standing',31.87316,-89.73518,'site','view','walk','','1902',
'A house of 1902, bought from a Dr. Walker by the McAlpin family, who added gardens and, some time after 1950, its wrought '
'iron. It is now hired out for weddings and other events.',
look='At 206 2nd Avenue NW: a large old house with ornamental ironwork and gardens.',
accn='Privately owned and hired for events. Look from the street unless you have booked.',
links=[TOUR,HM(114491,'Magee')],
brick='?',stars='2'),

N('magee-presbyterian-church-1908','Magee Presbyterian Church','Magee','ms','worship','standing',31.87058,-89.73446,'exact','view','walk','','1908',
'The church of a congregation organized in 1903; its building went up in the spring of 1908.',
look='At 327 2nd Avenue SW. No description or photograph of the building was read.',
accn='A church. See it from the street; service times are not checked.',
links=[TOUR],
brick='?',stars='2'),

# ---- Braxton ----
N('braxton-united-methodist-church-1921','Braxton United Methodist Church','Braxton','ms','worship','standing',32.02510,-89.97051,'exact','view','drive','','1921',
'A church dated 1921, the year a tornado called the Braxton Cyclone struck on April 26 and destroyed the business district, '
'both churches, the school and most homes.',
look='At the corner by West Main Street. No description or photograph of the building was read.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(26027),HM(114494,'Braxton')],
brick='?',stars='2'),

# ---- Pinola and Westville ----
N('pinola-high-school-building','Pinola High School','Pinola','ms','school','standing',31.87670,-89.96240,'exact','view','drive','','1930',
'The high school of the consolidated school at Pinola. After the school closed it stood neglected under vines until a '
'historical society of its graduates took it over in 2001, repaired it and made it a community hall. The gymnasium and '
'other school buildings around it were torn down.',
look='A one-story school building with a gabled roof. The society reported it in use for reunions, receptions and meetings '
'in 2017.',
accn='Owned by the Pinola Historical Society. See it from the street; ask the society about going in.',
links=[MD(2117043971),MN('The Pinola Historical Society','the-pinola-historical-society/')],
brick='?',stars='2'),

N('westville-lodge-masonic-hall-pinola','Westville Lodge No. 78 Masonic Hall','Pinola','ms','lodge','standing',31.87697,-89.96070,'site','view','drive','','c.1910',
'A two-story Masonic hall of about 1910 in Pinola, still carrying the name of Westville, the old county seat two miles away '
'that emptied when the railroad passed it by.',
look='A small gabled hall among trees. No description or photograph of the front was read.',
accn='See it from the road.',
links=[MD(26064),W('Westville, Simpson County, Mississippi')],
brick='?',stars='2'),

N('westville-old-county-seat','Westville, the Lost County Seat','Pinola','ms','town','traces',31.86804,-89.94556,'site','view','drive','','1825–c.1906',
'Simpson County\'s first county seat, with courthouses, sawmills, gristmills, tanneries, shops and an academy. The Gulf and '
'Ship Island Railroad passed it by about 1900, the seat went to Mendenhall after an election and a court fight, and the town '
'emptied. The cemetery is what is left to see.',
look='An open burying ground in the woods beside Old Westville Road, with a fenced plot. No building of the town is known to '
'stand.',
accn='Off Old Westville Road, reached from Highway 28 just east of Pinola. It is a cemetery: walk quietly, take nothing, and '
'keep off the private land around it. Ownership is not checked.',
links=[MN('The Westville Cemetery','simpson-county-roads-the-westville-cemetery-by-andy-baeuerle/'),HM(50380,'Westville'),W('Westville, Simpson County, Mississippi')],
brick='?',stars='2'),

# ---- county ----
N('simpson-lookout-tower-magee','Simpson Lookout Tower','Magee','ms','tower','standing',31.90380,-89.78116,'exact','view','drive','','',
'A steel fire lookout tower beside Highway 49 north of Magee.',
look='An open steel frame tower just off the west side of the highway. It showed in an aerial picture of September 2025. When '
'it went up is not recorded.',
accn='See it from the roadside pull-in. Do not climb it: whose land it stands on and whether visitors may go up are not checked.',
links=[MD(32959),L('TopoZone: Simpson Lookout Tower','https://www.topozone.com/?p=553736')],
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
 'mendenhall-hotel-revolving-tables':'On the hotel roof, at the address point; the building shows in an aerial of September 2025.',
 'mendenhall-united-methodist-church-1929':'On the church roof east of the courthouse, at the address point.',
 'fortenberry-house-mendenhall-1895':'On the many-gabled roof at the state inventory position.',
 'thames-house-mendenhall-city-hall':'On a house roof just north of the state inventory position, among trees.',
 'dlo-old-town-hall':'On the corner building south-east of Fourth and Poplar, seen in aerial pictures of 2021 to 2025.',
 'dlo-masonic-hall-community-house':'On the hall at the state inventory position.',
 'dlo-old-post-office-historical-society':'On the narrow roofed building with a red awning on the north side of Fourth Street.',
 'dlo-united-methodist-church':'On the church roof at the state inventory position.',
 'dlo-rocks-water-park':'On the rocky river bank inside the park, chosen from an aerial picture; the exact ledges are not mapped.',
 'strong-river-bridge-highway-28':'On the truss span.',
 'magee-community-house':'On the building at the marker\'s address.',
 'jones-boarding-house-magee':'On the house, at the address point.',
 'mcalpin-house-magee':'On the large house on the corner near the address; matched by the address, not by a picture of the front.',
 'magee-presbyterian-church-1908':'On the church building OpenStreetMap maps as Magee Presbyterian.',
 'braxton-united-methodist-church-1921':'On the church building at the mapped point.',
 'pinola-high-school-building':'On the school roof at the state inventory position.',
 'westville-lodge-masonic-hall-pinola':'On a small roofed building at the state inventory position.',
 'westville-old-county-seat':'On the cemetery.',
 'simpson-lookout-tower-magee':'On the tower, from the aerial picture and the federal names position.',
}
