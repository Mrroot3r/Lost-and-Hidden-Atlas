# December 27, 2026: Newton County, Mississippi (batch ms_zzlj), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, National Register
# nomination forms (Park Service), historical marker pages (HMdb), the Newton County Historical and Genealogical Society pages and
# its booklet on old houses in Decatur, two Meridian Star articles, the Town of Decatur and City of Union history pages, and
# aerial pictures for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def GS(t,u): return L('Newton County Historical and Genealogical Society: '+t,'https://nchgs.org/'+u)
BATCH={'key':'ms_zzlj','label':'Newton County, Mississippi','added':'2026-12-27 11:35'}

PLACES=[
N('newton-depot-ms','Newton Railroad Depot','Newton','ms','rail','standing',32.32035,-89.16235,'exact','view','walk','','1904',
'A long brick depot built in 1904 (a plaque on it says 1905) for the Alabama and Vicksburg Railroad, for both passengers and freight. A north-south line to Mobile was completed through Newton in 1904 and 1905, '
'and the two railroads made the town the main place to move lumber and cotton between Meridian and Jackson. Union raiders under Benjamin Grierson had burned an earlier depot here in April 1863.',
look='One story, about 170 feet long, with brick pilasters, a granite band round the west end, wide eaves on wooden knee braces and arched openings. The roof had ceramic tiles at first '
'and now has asphalt shingles. The wide sliding freight doors and the raised platform are at the east end.',
accn='South Main Street, beside the railroad. An encyclopedia article says the Newton Chamber of Commerce uses it. Look from the street and stay off the tracks. Whether you can go in was not checked.',
links=[NR('90001076'),NF('24179'),HRI('24179'),HM('77265','Grierson\'s Raid')],
brick='yes',stars=3),

N('newton-city-hall-ms','Newton City Hall (former Central Baptist Church)','Newton','ms','worship','standing',32.32110,-89.16162,'exact','view','walk','','1908',
'Built in 1908 as the Central Baptist Church and used since as Newton\'s city hall. The state inventory credits the design to P.J. Krouse of Meridian, because it is so like his 1906 '
'Temple Beth Israel there. It was made a Mississippi Landmark in 1986.',
look='A round gold-coloured dome over a two-story front with tall fluted columns, carved capitals, arched windows and a triangular pediment with the words NEWTON CITY HALL.',
accn='East Church Street, Newton. It is a working city building: look from the sidewalk, or go in on business during office hours.',
links=[HRI('24192'),GS('History of Newton','html/history_of_newton.html')],
brick='no',bcol='maybe',arch='P.J. Krouse',archw='Attributed by the state inventory, from its likeness to Temple Beth Israel in Meridian',stars=3),

N('newton-post-office-ms','Newton Post Office','Newton','ms','post','standing',32.32136,-89.16219,'exact','open','walk','','1936',
'A small red brick post office with a hip roof, built in 1936 and dedicated on November 24 that year. The county historical society says it cost $64,000. It holds a mural by Mary and '
'Franklin Boggs, put up in 1941 or 1942, showing the town\'s industries of the time: the oil mill, dairying and lumber.',
look='A one-story Colonial Revival building with a hipped roof. The mural was a commission of the federal Section of Fine Arts. The state inventory says the same design was used '
'at Tell City, Indiana, Winnsboro, Louisiana, and Pontotoc, Mississippi.',
accn='East Church Street, next to City Hall. A post office: the lobby can be visited when it is open. Hours, and whether the mural can be seen from the public lobby, were not checked.',
links=[HRI('24191'),GS('History of Newton','html/history_of_newton.html')],
brick='yes',bcol='red',hours='?',arch='Louis A. Simon',builder='Murphey Pound Construction Company',archw='State inventory: built under the direction of Louis A. Simon, Supervising Architect of the Treasury',stars=3),

N('newton-presbyterian-church-ms','Newton Presbyterian Church','Newton','ms','worship','standing',32.32155,-89.16137,'exact','view','walk','','1906',
'A brick church of 1906 across East Church Street from City Hall, with a square tower at the front.',
look='The square brick tower with its pointed cap and tiers of small arched openings, pointed-arch doors below it and a large pointed window in the gable. A newer brick wing runs off to one side.',
accn='East Church Street, Newton. Look from the sidewalk. Service times were not checked.',
links=[HRI('24193')],
brick='yes',bcol='red',stars=2),

N('mcelroy-hoye-house-newton','McElroy-Hoye House','Newton','ms','house','standing',32.32120,-89.15907,'exact','open','walk','','about 1861–1871',
'A one-story planter\'s cottage, among the earliest houses in Newton, bought by the physician J.C. McElroy in 1871. Its date is not settled: local historians say 1861, built for Marine '
'Watkins by the carpenter Duncan Laing, and the National Register nomination says the style points to about 1870. The Newton Historical Cultural Commission saved it from demolition and '
'moved it across the street in 2009, then restored it until 2018.',
look='A side-gabled wooden house on brick piers with a full-width front porch under the roof, tall brick chimneys, tall windows and a kitchen wing behind. The porch columns and railing '
'were rebuilt from old photographs.',
accn='400 East Church Street, at Wood Street. The nomination gives its use now as a museum. Opening days and hours were not found: ask in town before counting on getting in.',
links=[NR('100003952'),NF('36203'),HM('138574','McElroy-Hoye House'),GS('The Hoye House','html/hoye_house.html')],
brick='some',bcol='red',hours='?',builder='Duncan Laing',archw='Newton County Historical and Genealogical Society, The Hoye House',stars=3),

N('downtown-newton-ms','Downtown Newton','Newton','ms','town','standing',32.32200,-89.16270,'site','view','walk','','about 1883–1920',
'The store blocks on Main Street beside the railroad. Newton began about 1860 as a station on the line between Vicksburg and Meridian, was raided in 1863, and grew fast after a second '
'railroad arrived in 1904 and 1905. The state inventory records a long run of commercial buildings here, most of them from between the 1880s and 1920.',
look='The Newton Record Building of 1883 on South Main Street, two store fronts with cast iron piers and a corbelled brick cornice; the newspaper moved in during 1945. On North Main Street '
'the three-story Masonic Temple of about 1905. Several blocks have been altered or lost, one as late as 2015. The details come from the state\'s survey and may not all be as recorded.',
accn='Public streets, open at any time. The buildings are private businesses: look from the sidewalk.',
links=[HRI('24181'),HRI('24200'),GS('History of Newton','html/history_of_newton.html')],
brick='?',stars=2),

N('west-church-street-newton','West Church Street Houses','Newton','ms','house','standing',32.32285,-89.16900,'site','view','walk','','1900–1930',
'A tree-lined street of houses listed on the National Register in 1980 as a historic district: thirty one homes built from about 1900 to 1930, most of them frame Colonial Revival houses and bungalows.',
look='The 1911 house at 315 West Church Street has a two-story porch with columns on the upper level. Look for the porches, exposed rafter ends, half-timbered gables, eyelid dormers and '
'a few brick houses and tile roofs from the later years.',
accn='West Church Street, Newton. Private homes: look from the street and sidewalk. The house list is from 1980.',
links=[NR('80002295'),L('National Register district nomination (Park Service)','https://npgallery.nps.gov/GetAsset/0109450b-ba87-4f0e-a498-8a25fd98c518')],
brick='some',stars=2),

N('bolers-inn-union-ms','Boler\'s Inn','Union','ms','tavern','standing',32.57293,-89.12119,'exact','view','walk','','about 1835–1856',
'A two-story wooden stagecoach inn on the old road from Montgomery to Jackson, and one of the oldest buildings in this part of Mississippi. The marker and the city say Wesley Boler built '
'it in 1835. A family letter of 1856 describes a house of exactly these dimensions then being built, and the National Register dates it from 1856. General Sherman spent a night here in February 1864.',
look='A long front with a porch on both floors, held by slim chamfered posts. The open passage through the middle, the dog trot, has been closed in. A newspaper was '
'published from the house from 1910 to 1914. Old stories of hidden treasure hang about it; none has been reported found. State photographs of 2009 show it restored and painted white, with brick chimneys and a picket fence; the picture here is from 1999, before that work.',
accn='Jackson Road (MS 492) at Pine Street, Union. Look from the sidewalk. A foundation was formed to restore it; whether it can be visited inside was not checked.',
links=[NR('99000838'),NF('24243'),HM('140951','Boler\'s Inn'),GS('Boler\'s Inn','html/boler_inn.html'),L('City of Union: city history','https://www.cityofunionms.gov/history')],
brick='some',bcol='red',stars=3),

N('chunky-river-bridge-ms','Chunky River Bridge','Chunky','ms','bridge','standing',32.32141,-88.93168,'exact','view','walk','','1911',
'A one-lane steel truss bridge with a plank deck over the Chunky River, built in 1911 by the Nashville Bridge Company (a 2015 newspaper report, citing the state bridge office, gave 1922). When it went on the National Register in 2004 it was the only '
'through truss road bridge left in Newton County. Neighbors called it the Old Rattling Bridge.',
look='A single rusty truss about 100 feet long on concrete-filled metal piers, reached by wooden trestle approaches at both ends, on a dirt road through the river bottom.',
accn='Griffis-Fountain Road, on the south edge of Chunky. The county barricaded it as unsafe in November 2015. A state list of closed county bridges dated December 2026 does not name it, '
'and its present state was not checked. Do not walk or drive past a barricade, and keep off private land beside it.',
links=[NR('04000217'),NF('24115'),HRI('24115'),L('Meridian Star, 2015: Old Rattling Bridge closed','https://meridianstar.com/2015/12/03/old-rattling-bridge-in-chunky-closed/')],
brick='no',builder='Nashville Bridge Company',archw='National Register nomination',stars=3),

N('eccc-founders-gym-decatur','Founders\' Gymnasium, East Central Community College','Decatur','ms','school','standing',32.43985,-89.11268,'exact','view','walk','','1930',
'The oldest building left on the college campus, built in 1930 when the school was an agricultural high school and junior college. Basketball was played here until 1970, and about 1938 to 1940 '
'it served as an armory for a National Guard field artillery battery. It became a Mississippi Landmark in 2009.',
look='Red brick with a notched parapet like a castle wall, patterned brick panels across the upper front, a row of arches below and an arcade with a tile roof at the side.',
accn='On the East Central Community College campus in Decatur. Look from outside; ask the college before going in.',
links=[HRI('24128'),L('Meridian Star, 2012: grant for Founders\' Gym','https://meridianstar.com/2012/02/01/eccc-receives-grant-for-founders-gym/'),L('Town of Decatur: history','https://townofdecaturms.gov/history')],
brick='yes',bcol='red',stars=3),

N('clarke-venable-old-sanctuary-decatur','Clarke-Venable Memorial Baptist Church, Old Sanctuary','Decatur','ms','worship','standing',32.43855,-89.11277,'site','view','walk','','1927–1928',
'The older sanctuary of the Clarke-Venable Memorial Baptist Church on West Broad Street, next to the college, built in 1927 and 1928.',
look='A low red brick building with white columns at the doors, a pediment over one wing and an eight-sided raised roof with a band of windows over the middle. Larger church buildings stand round it.',
accn='West Broad Street, Decatur. Church property: look from the street. Service times were not checked.',
links=[HRI('39952')],
brick='yes',bcol='red',stars=2),

N('american-legion-hut-decatur','American Legion Post 89 Hut','Decatur','ms','lodge','standing',32.41997,-89.11017,'exact','ask','drive','','1934',
'A rustic log meeting house built by Newton County\'s American Legion post as a memorial to its dead of the First World War. The first hut went up in 1933 and burned in a midnight fire that December; '
'this one stood on the same spot by June 1934. It was listed on the National Register in 2007.',
look='A long one-story building of horizontal logs with notched ends, a wide porch on three sides held by paired log posts on brick piers, two small roof gables and stone fireplaces inside. '
'It looks over a seven acre lake.',
accn='MS 15, about two miles south of Decatur. It belongs to the American Legion post and is used by it: ask before driving in. How well it shows from the highway was not checked.',
links=[NR('07000148'),NF('42492'),HRI('42492')],
brick='some',stars=3),

N('dunnigan-denson-house-decatur','Dunnigan-Denson House','Decatur','ms','house','standing',32.43871,-89.10638,'site','view','walk','','1930',
'A house of 1930 on East Broad Street in Decatur, recorded by the state survey.',
look='Brick below, with several steep front gables filled with pale siding, a tall front chimney and an arched front door. State photographs from 2014 show it with scaffolding up and work going on.',
accn='East Broad Street, Decatur. A private house: look from the street. Its present state was not checked.',
links=[HRI('2145891133')],
brick='yes',bcol='red',stars=2),

N('gallaspy-house-decatur','Gallaspy House','Decatur','ms','house','standing',32.44054,-89.10909,'site','view','walk','','',
'One of Decatur\'s old homes. A local booklet says Alec Russell built the first house here and that Gallaspy family members lived in it for decades. Its date is not clearly known. It was '
'used for a few years as a private school.',
look='The booklet of 1990 and 1994 describes heart pine boards, some more than two feet wide, square nails and solid wooden pillars. The house began as a dog trot, with an open passage through the middle, and was then painted white.',
accn='108 Fourth Avenue, Decatur. A private home: look from the street only. How it looks today was not checked.',
links=[HRI('24122'),GS('History of Old Houses in Decatur (booklet)','GRS_Documents_History_of_Old_Houses_in_Decatur.pdf')],
brick='?',stars=2),

N('lawrence-consolidated-school-ms','Lawrence Consolidated School','Lawrence','ms','school','standing',32.33186,-89.23375,'exact','view','drive','','1923',
'A two-story brick country school of 1923, from the years when small rural schools were combined. The state calls it a rare survivor of its kind, and made it a Mississippi Landmark in 2005 '
'at the owner\'s request. Lawrence was a busier railroad town before yellow fever in 1878 sent many families to Newton.',
look='Tan brick under a red hip roof, with a small gabled porch in the middle, wooden brackets under the eaves and an arched window above the door. A sign out front in 2009 read Lawrence Community Club.',
accn='Lawrence-Hazel Road, Lawrence. Private property: look from the road. Its present use and condition were not checked.',
links=[HRI('35049'),GS('Southwest quadrant of the county','html/sw_quadrant_northern_half.html')],
brick='no',bcol='buff',stars=3),

N('hull-memorial-methodist-lawrence','Hull Memorial Methodist Church','Lawrence','ms','worship','standing',32.29537,-89.19994,'site','view','drive','','about 1883–1888',
'A plain wooden country church south of Lawrence. The state inventory says the congregation was organized in 1883 and dates the building to about then; the county historical society says the church dates from 1888.',
look='A small rectangular wooden building with a recessed front porch and a metal roof, standing back from the road among open fields.',
accn='Lawrence-Hazel Road. Look from the road. Whether it still holds services was not checked. The state gives only an approximate position for rural buildings.',
links=[HRI('24242'),GS('Southwest quadrant of the county','html/sw_quadrant_northern_half.html')],
brick='no',stars=2),

N('newton-pure-oil-station-ms','Old Pure Oil Service Station','Newton','ms','shop','standing',32.32295,-89.16134,'exact','view','walk','','about 1930',
'A former Pure Oil filling station of about 1930 on Decatur Street, built to look like a little English cottage.',
look='A small Tudor style building with steep crossing gables, in the wedge between two streets a short walk north of the post office.',
accn='Decatur Street, Newton. Private property: look from the sidewalk. No recent photograph was found, so how much of the old station can be seen today is not certain.',
links=[HRI('24223')],
brick='?',stars=2),
]

PIN_NOTES={
'newton-depot-ms':'State inventory point, on the long roof beside the tracks on the aerial.',
'newton-city-hall-ms':'Moved onto the dome seen on the aerial.',
'newton-post-office-ms':'Moved onto the hip roof beside City Hall on the aerial.',
'newton-presbyterian-church-ms':'Moved onto the church roof on the aerial.',
'mcelroy-hoye-house-newton':'On the house on the aerial, beside the state marker position.',
'downtown-newton-ms':'Middle of the store blocks between the depot and City Hall.',
'west-church-street-newton':'Middle of the district on West Church Street.',
'bolers-inn-union-ms':'Moved onto the roof north of the road on the aerial.',
'chunky-river-bridge-ms':'On the bridge deck seen on the aerial.',
'eccc-founders-gym-decatur':'On the roof of the gymnasium, from the state inventory point and the aerial.',
'clarke-venable-old-sanctuary-decatur':'On the church group at the state inventory point; which roof is the old sanctuary was judged from its shape.',
'american-legion-hut-decatur':'On the roof by the lake on the aerial.',
'dunnigan-denson-house-decatur':'On the dark roof under the trees beside the state inventory point.',
'gallaspy-house-decatur':'State inventory point, on a house on the aerial.',
'lawrence-consolidated-school-ms':'On the red roof on the aerial.',
'hull-memorial-methodist-lawrence':'On the only building near the state inventory point, north of the road; the state position for rural buildings is approximate.',
'newton-pure-oil-station-ms':'State inventory point, on a small cross-gabled building on the aerial.',
}
