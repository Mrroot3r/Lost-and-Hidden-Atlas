#!/usr/bin/env python3
# Clay County, Mississippi (West Point, Pheba, Tibbee and the country between), batch ms_wcrw, December 27, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs),
# its National Register forms (the West Point Unified and Central City districts and the individual buildings), The Dispatch
# and WCBI. Every pin was looked at on a USDA aerial of July or September 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)

BATCH={'key':'ms_wcrw','label':'Mississippi: Clay County','added':'2026-12-27 05:28'}

PLACES=[
N('downtown-west-point-ms','Downtown West Point historic district','West Point','ms','town','standing',33.60668,-88.64857,'site','view','walk','','c.1870–1930',
'The business center of the Clay County seat, which grew up where two railroads crossed it: the Mobile and Ohio before the Civil '
'War and the Georgia Pacific in 1889. The National Register form (2009) puts the downtown\'s strongest growth between 1870 and 1930.',
look='One and two story commercial blocks, mostly brick, along Commerce, Main, Jordan and Court Streets, with arched openings, '
'hood molds and corbelled cornices. Look for the 1885 opera house at 215 East Main, the 1880 Odd Fellows hall at 128 Commerce, '
'the old Coca-Cola bottling plant at 307 West Main and the three and a half story packing building with a roof garden at 229 '
'West Main.',
accn='See it from the public sidewalks, with street parking. The buildings are businesses and private or city property. The form '
'records some losses, among them three buildings on East Jordan Avenue.',
links=[DIST(206,'West Point Unified Historic District'),DIST(86,'West Point Central City Historic District')],
brick='?',stars='3'),

N('illinois-central-depot-west-point-ms','Illinois Central depot (Sam Wilhite Transportation Museum)','West Point','ms','rail','standing',33.60628,-88.65327,'exact','open','walk','','1894',
'The passenger and freight depot built in 1894 for the Illinois Central Railroad\'s Aberdeen branch. It is now the Sam Wilhite '
'Transportation Museum, with railroad exhibits and a large model railroad.',
look='A long one story brick depot with a wide roof and a sheltered loading platform, beside the tracks at the west end of West '
'Jordan Avenue.',
accn='5 Depot Drive. A 2013 television report said the museum was open Thursdays, Fridays and Saturdays; its present hours were '
'not found, so ask before going. The tracks are an active-looking rail line: stay off them.',
links=[MD(4756),DIST(86,'West Point Central City Historic District'),L('WCBI on the museum (2013)','https://www.wcbi.com/?p=19678'),
L('Hawkins Rails on the museum','https://hawkinsrails.net/preservation/swtm/swtm.html')],
brick='?',hours='?',stars='3'),

N('west-point-old-post-office-ms','Old West Point Post Office','West Point','ms','post','standing',33.60460,-88.64823,'exact','view','walk','','1910–1913',
'The federal post office begun in 1910 and finished in 1913, designed under James Knox Taylor, Supervising Architect of the '
'Treasury. The same standard plan was used in a few other towns. It was later a police station and the city\'s water and light '
'office.',
look='Two stories of red brick with a recessed loggia of five arches on stone columns, stone window heads and a stone cornice.',
accn='300 East Broad Street. A public utility or city office: look from the street.',
links=[MD(4239,'Mississippi historic resources inventory record, with a photograph'),DIST(86,'West Point Central City Historic District')],
arch='James Knox Taylor',archw='The state inventory: designed and begun under the direction of Supervising Architect James Knox Taylor.',
brick='yes',bcol='red',stars='3'),

N('west-point-city-hall-ms','West Point City Hall','West Point','ms','gov','standing',33.60594,-88.64800,'exact','view','walk','','1909',
'The city hall of 1909, by the Meridian architect Burt Stuart, with a public auditorium upstairs.',
look='A square clock tower with a pointed roof over the middle of the front, great round-headed bays on both floors, rusticated '
'brickwork below, quoins above and a heavy metal cornice with a shaped parapet and urns. The form records a pressed metal '
'ceiling in the upstairs auditorium. A Confederate monument of 1907 stands in the park beside it.',
accn='204 Commerce Street. A working city building: look from the street. Visiting inside was not checked.',
links=[MD(4352),DIST(86,'West Point Central City Historic District')],
arch='Burt Stuart',archw='The state inventory: designed by architect Burt Stuart of Meridian.',
brick='no',bcol='buff',stone='1909',
stonew='A photograph of 2015 on Wikimedia Commons shows the date on a small stone below the clock tower.',stars='3'),

N('old-first-methodist-church-west-point-ms','Old First Methodist Church (First Christian Church)','West Point','ms','worship','standing',33.60513,-88.64887,'exact','view','walk','','1893–1897',
'Built for the First Methodist congregation in 1893 to 1895 and dedicated on February 21, 1897. When the Methodists moved across '
'the street in 1920, First Christian Church bought it. The state inventory calls it virtually identical to the Methodist church '
'at Franklinton, North Carolina.',
look='A brick Victorian Gothic front between two square towers of different heights, one with a pyramid roof and the other with a '
'pinnacled spire, pointed windows with hood molds and a round bull\'s-eye window.',
accn='201 East Broad Street. A church: look from the street. Service times were not checked.',
links=[MD(4238),DIST(86,'West Point Central City Historic District')],
brick='?',stars='3'),

N('church-of-the-incarnation-west-point-ms','Church of the Incarnation','West Point','ms','worship','standing',33.60510,-88.65068,'exact','view','walk','','1887–1888',
'A small Episcopal church built about 1887 to 1888 in the Gothic Revival style.',
look='A gabled brick sanctuary with pointed lancet windows and a bracketed hood over the main door. Later wings stand at the side '
'and rear.',
accn='103 West Broad Street. A church: look from the street. Service times were not checked.',
links=[MD(4282),DIST(86,'West Point Central City Historic District')],
brick='?',stars='2'),

N('henry-clay-hotel-west-point-ms','Henry Clay Hotel','West Point','ms','hotel','standing',33.60608,-88.64856,'exact','view','walk','','1929–1930',
'The town\'s four story hotel of 1929 to 1930, named for the statesman the county honors.',
look='Brick over a stuccoed ground floor, with a cut-off corner, classical stone surrounds round the middle windows, stone urns on '
'pedestals and a corbelled cornice.',
accn='133 Commerce Street. The state inventory calls it the former hotel; its present use was not checked. Look from the sidewalk.',
links=[MD(4348),DIST(206,'West Point Unified Historic District')],
brick='?',stars='2'),

N('ritz-theater-west-point-ms','Ritz Theater','West Point','ms','theatre','standing',33.60634,-88.64869,'exact','view','walk','','1931',
'A movie house of about 1930 (The Dispatch gives 1931). It stood vacant and water damaged for years until Milton Sundbeck bought '
'it, and it reopened in 2009 after a two year restoration as a theater and meeting hall.',
look='A small cream stucco front in the Spanish Colonial Revival style: a curved gable, a red tile roof, blind arched windows with '
'carving like little balconies, and a marquee.',
accn='125 Commerce Street. Privately run for events: look from the sidewalk. Opening times were not found.',
links=[L('The Dispatch on the restored theater (2009)','https://cdispatch.com/news/2009-05-22/puttin-on-the-ritz-west-point-landmark-restored-to-former-glory-as-meeting-place/'),
DIST(206,'West Point Unified Historic District')],
brick='no',stars='3'),

N('west-point-school-1928-ms','West Point School of 1928','West Point','ms','school','standing',33.60328,-88.64457,'exact','view','walk','','1928',
'The public school of 1928, which replaced the brick Lynch School of 1888 on this block.',
look='A two story brick school in the Jacobethan style. The front entry is covered in decorative cast concrete: a wide low arch, '
'panels of flowers and geometric designs, and a curved false gable at the top. State survey photographs of 2021 show it plainly.',
accn='600 East Westbrook Street. A school building: look from the public sidewalk and do not enter the grounds during school.',
links=[MD(4850,'Mississippi historic resources inventory record, with photographs'),DIST(206,'West Point Unified Historic District')],
brick='some',bcol='mixed',stars='3'),

N('moses-jordan-house-west-point-ms','Moses Jordan House','West Point','ms','house','standing',33.60458,-88.63872,'exact','view','walk','','1852',
'The house of 1852 built by Moses Jordan, who laid out the early town and promoted the railroad. The Confederate general Nathan '
'Bedford Forrest used it as a headquarters. It was moved two blocks to Broad Street in 1903.',
look='A white Greek Revival cottage with a broad portico on four square paneled columns and red brick chimneys. The National '
'Register form calls it the most complete Greek Revival house of its time in the town.',
accn='940 East Broad Street. A private home: look from the street.',
links=[MD(4268,'Mississippi historic resources inventory record, with photographs'),PROP(4268)],
brick='some',bcol='red',stars='2'),

N('dewitt-anderson-house-west-point-ms','DeWitt Anderson House','West Point','ms','house','standing',33.60464,-88.65065,'exact','view','walk','','c.1875–1880',
'A house of about 1875 to 1880 in the Second Empire style, which the National Register form counts among only a few surviving '
'examples in Mississippi.',
look='A steep mansard roof with windows in it, paired brackets under the eaves, arched hoods over the porch door and windows and '
'pedimented hoods upstairs, as the form and its photographs show them.',
accn='104 West Broad Street. A private building: look from the street. Its present condition was checked only from the air.',
links=[MD(4283),PROP(4283)],
brick='?',stars='3'),

N('east-main-street-west-point-ms','East Main Street historic district','West Point','ms','town','standing',33.60707,-88.64370,'site','view','walk','','c.1858–1930',
'The street of the town\'s larger old houses, listed on the National Register in 1990 and now part of the West Point Unified '
'Historic District.',
look='The two story Collins-White House of about 1858 at 730, with six square columns and a small upstairs balcony; the Moss-Ivy '
'House of about 1858 at 628, much altered; the low Levy House of 1867 at 705, with a dormer and colored panes in its door; and the '
'Queen Anne White House at 605, with patterned shingles, gables and tall chimneys (dated about 1885 by the state inventory and '
'about 1895 by the district form).',
accn='Private homes: see them from the public sidewalk.',
links=[DIST(206,'West Point Unified Historic District')],
brick='?',stars='3'),

N('waverly-railroad-swing-bridge-ms','Waverly railroad swing bridge','West Point','ms','rail','standing',33.56510,-88.49718,'exact','view','walk','','1914',
'A railroad swing bridge of 1914 over the Tombigbee River, which turned on a middle pier to let boats pass. The line was '
'abandoned, and the Army Corps of Engineers agreed to keep the span, with a plan in 1987 to make it an observation deck.',
look='A 218 foot riveted iron truss on brick and concrete piers. An aerial picture of July 2025 shows it standing in the river, '
'no longer joined to the far bank.',
accn='At the river by the Corps\' Waverly day use area, off Waverly Mansion Road; recreation.gov says the area is typically open '
'from March through October. Whether the bridge can be walked to was not checked. Look from the bank or the water and do not climb '
'on it.',
links=[L('National Park Service form (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/88002412_text'),MD(4908),
L('Waverly Day Use, recreation.gov','https://www.recreation.gov/camping/campgrounds/10296874'),
L('Wikipedia','https://en.wikipedia.org/wiki/Waverly_Bridge_(Mississippi)')],
builder='Wisconsin Bridge and Iron Co.',archw='The National Park Service form, from the bridge plaque: built by the Wisconsin Bridge and Iron Co. of Milwaukee.',
brick='some',stars='3'),

N('tibbee-truss-bridge-ms','Old Tibbee Bridge','Tibbee','ms','bridge','standing',33.53814,-88.63353,'site','view','drive','','c.1896',
'An iron truss road bridge of about 1896 over Tibbee Creek, on the old line of the Tibbee road, long since bypassed. The state '
'inventory calls it the second oldest road bridge known to survive in Mississippi.',
look='One Pratt through truss, about 130 feet, on concrete filled metal piers. A 1989 survey photograph shows a plank deck.',
accn='Old Tibbee Road, north of Tibbee. Whether the old road to it is public or open was not checked. Do not walk on the old deck: '
'its condition now is not known.',
links=[MD(4218,'Mississippi historic resources inventory record, with a photograph'),PROP(4218)],
brick='no',stars='3'),

N('clay-county-agricultural-high-school-pheba-ms','Clay County Agricultural High School','Pheba','ms','school','standing',33.58355,-88.94675,'exact','view','walk','','1912–c.1920',
'One of Mississippi\'s agricultural boarding schools, where farm children lived in to learn farming and homemaking. The two story '
'brick classroom building dates from 1912; a brick boys\' dormitory of about 1920 stands beside it.',
look='A square two story brick block under a hip roof, with an arched entry, and the Craftsman dormitory with heavy brick porch '
'piers. The form of 1989 found both boarded up; an aerial picture of 2025 shows the main roof whole.',
accn='County-owned at the time of the form, beside the road in Pheba. Look from the road and do not enter.',
links=[MD(4150),PROP(4150),MD(4151,'State inventory record for the dormitory')],
brick='yes',bcol='red',stars='2'),

N('powell-vail-house-pheba-ms','Powell-Vail House','Pheba','ms','house','standing',33.60450,-88.92870,'exact','view','drive','','c.1855',
'A farm house built by about the middle of the 1850s for the Powell family and owned after 1899 by the Vails. The state inventory '
'gives 1850; the National Register form says soon after the land was bought in 1855.',
look='A variation on the dogtrot house: an open passage through the middle, and small rooms at all four corners that turn the front '
'and back porches into recessed porches. Survey photographs of 2024 show dark red weatherboards, a rusted metal roof and a brick '
'chimney.',
accn='A private home east of Vail Road, about 1.2 miles north of Highway 50, set back beyond a field and trees. Look only from the '
'public road; it may not be visible from there.',
links=[MD(4187,'Mississippi historic resources inventory record, with photographs'),PROP(4187)],
brick='some',stars='3'),

N('charles-jordan-house-tibbee-ms','Charles R. Jordan House','Tibbee','ms','house','standing',33.52955,-88.63083,'exact','view','drive','','c.1855–1858',
'A planter\'s house built about 1858 by Charles Jordan, a brother of the West Point founder Moses Jordan. It is one of the few '
'houses from before the Civil War left in the county\'s countryside.',
look='A low hip-roofed Greek Revival cottage with a long front gallery whose posts carry Gothic style openwork. An aerial picture '
'of July 2025 shows blue sheeting on part of the roof.',
accn='A private home beside the railroad at Tibbee: look only from the public road, and stay off the tracks.',
links=[MD(4212,'Mississippi historic resources inventory record, with a photograph'),PROP(4212)],
brick='some',bcol='red',stars='2'),

N('prairie-queen-house-ms','Prairie Queen','West Point','ms','mansion','standing',33.71108,-88.75932,'exact','view','drive','','c.1896–1898',
'A large country house built for the planter Ben Walker by his cousin, the master builder James R. Walker, in a very late form of '
'the Greek Revival. The National Register form says about 1898 and the state inventory about 1896. The recent form records it as '
'vacant.',
look='Two stories and an attic on a full brick basement, so it stands about three and a half stories high, with a two story portico, '
'a balcony and gables facing all four ways. Photographs of 2024 show weathered boards, vines and fallen side porches.',
accn='Private property about 150 yards west of Lake Grove Road, northwest of West Point. Look only from the road. Do not go up the '
'drive or enter.',
links=[MD(2145913448,'Mississippi historic resources inventory record, with a photograph'),PROP(2145913448),
L('National Register listing list, Wikipedia','https://en.wikipedia.org/wiki/National_Register_of_Historic_Places_listings_in_Clay_County,_Mississippi')],
builder='James R. Walker',archw='The National Register form: built for Ben Walker by his cousin, master builder James R. Walker.',
brick='some',stars='4'),

N('una-school-ms','Una School','Una','ms','school','standing',33.79617,-88.78637,'exact','view','drive','','1912',
'Built in 1912 to bring the pupils of the Bell, Hogpen and Alliance schools together in one place: two classrooms and an '
'auditorium with a stage. It served as a school into the 1930s and later as a community club.',
look='A white one story wooden school, five bays wide, under a steep four-sided metal roof topped by a small louvered belfry, with '
'a porch on turned posts.',
accn='On the Una-Prairie Road. A community building at the time of the form: look from the road.',
links=[MD(5062),PROP(5062)],
brick='no',stars='3'),
]

PIN_NOTES={
'downtown-west-point-ms':'The pin is among the business blocks near Commerce Street.',
'illinois-central-depot-west-point-ms':'The state inventory point, on the depot roof on the aerial of July 2025.',
'west-point-old-post-office-ms':'The state inventory point, on the building on the aerial of July 2025.',
'west-point-city-hall-ms':'The state inventory point, on Commerce Street, checked on the aerial of July 2025.',
'old-first-methodist-church-west-point-ms':'The state inventory point, on the church roof on the aerial of July 2025.',
'church-of-the-incarnation-west-point-ms':'The state inventory point, on the church on the aerial of July 2025.',
'henry-clay-hotel-west-point-ms':'The state inventory point, on the hotel roof on the aerial of July 2025.',
'ritz-theater-west-point-ms':'The state inventory point, on the theater roof on the aerial of July 2025.',
'west-point-school-1928-ms':'The state inventory point, on the school roof on the aerial of July 2025.',
'moses-jordan-house-west-point-ms':'The state inventory point, on the house on the aerial of July 2025.',
'dewitt-anderson-house-west-point-ms':'The state inventory point; the aerial of July 2025 shows a house there among trees.',
'east-main-street-west-point-ms':'The pin is on East Main Street among the old houses.',
'waverly-railroad-swing-bridge-ms':'On the truss span seen in the river on the aerial of July 2025.',
'tibbee-truss-bridge-ms':'On the truss seen over Tibbee Creek, partly under trees, on the aerial of July 2025.',
'clay-county-agricultural-high-school-pheba-ms':'On the square classroom building seen on the aerial of September 2025, a few yards from the state inventory point.',
'powell-vail-house-pheba-ms':'The state inventory point lay in a field about 300 m away; the pin is on the rusty-roofed house seen on the aerial of September 2025, matching the form\'s description of its place.',
'charles-jordan-house-tibbee-ms':'The state inventory point, on the house on the aerial of July 2025.',
'prairie-queen-house-ms':'The state inventory point, on the house roof on the aerial of September 2025.',
'una-school-ms':'The state inventory point, on the school roof on the aerial of September 2025.',
}
