# December 26, 2026: Neshoba County, Mississippi (batch ms_dzge), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the National
# Register nomination forms for the two Philadelphia districts, the Neshoba County Fair and the old post office, historical
# marker pages (HMdb), the fair's own site, Mississippi Magazine, the City of Philadelphia's site, Preservation in
# Mississippi, Saving Country Music, msrailroads.com and the 2012 to 2025 USDA aerials. Stars are this session's own judgement.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(t,n): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
BATCH={'key':'ms_dzge','label':'Neshoba County, Mississippi','added':'2026-12-26 21:40'}

PLACES=[
N('neshoba-county-fair-cabins','Neshoba County Fairgrounds and its cabin town','Philadelphia','ms','amuse','standing',32.71348,-89.21458,'exact','open','walk','','1893 to now',
'A campground fair with hundreds of two-story porch cabins packed round a pavilion and a red-clay horse track. It grew from a picnic in the Coldwater community in 1889; '
'the fair bought its first land here in 1893 and families began building cabins. Governors, senators and candidates for president have spoken at the pavilion. '
'The National Register nomination of 1980 counted about 470 structures; a recent magazine article says nearly 600 cabins. Most cabins are far newer than the fair: the '
'nomination says every cabin on Founder\'s Square but one had been built since 1946, and that only two of the early one-story cabins were left, one of them on the square.',
look='Founder\'s Square: the long open wooden pavilion in the middle, oaks planted in rows in 1898, and cabins shoulder to shoulder on every side, many painted in loud colours '
'with stacked porches. The fair says the pavilion was built in 1914; a magazine article says about 1894. Also the race track, the wooden grandstands, the barns, and an entrance '
'gate with pillars of rough field stone.',
accn='16800 Highway 21 South. The Fair Association owns the grounds; the cabins belong to many families, so stay off their porches. The fair posts gate times: 6 am to 6 pm from '
'July 15 to April 14, longer the rest of spring, and around the clock from June 1 to July 14. A ticket is charged during fair week.',
hours='Gates 6 am–6 pm July 15–April 14; longer April 15–July 14',
links=[NR('80002294'),L('Nomination form (Park Service, 1980)','https://npgallery.nps.gov/GetAsset/e03c292b-ea08-4d46-a4fb-2f9b450706f9'),
L('Neshoba County Fair: gate times','https://www.neshobacountyfair.org/'),HM('The Neshoba County Fair Pavilion','140940'),
L('Mississippi Magazine: the fair','https://mismag.com/hot-fun-in-the-summertime/'),HRI('24110')],
brick='no',bcol='none',stars=4),

N('ellis-theater-philadelphia-ms','Ellis Theater','Philadelphia','ms','theatre','standing',32.77039,-89.11108,'exact','view','walk','','1926',
'A small-town picture house of the silent film days, opened in 1926 by Henry Bell Hutchison (the downtown nomination dates the building about 1927). The architect is not '
'known; the nomination attributes it to R. C. Springer of Meridian because it resembles his Benwalt Hotel. It was restored as the first part of Marty Stuart\'s Congress of '
'Country Music and reopened with concerts in December 2022.',
look='Two stories of rough-textured red brick with a stepped and shaped parapet, basketweave panels outlined in tan brick, the upright ELLIS sign and the old marquee. Pictures from 2014, before the restoration was finished, show several upper windows boarded.',
accn='Byrd Avenue, half a block southwest of the courthouse square. A working theater: see the front from the sidewalk at any time, and go in with a ticket to a show.',
links=[HRI('24093'),NR('05000280'),L('Saving Country Music: a first look at the restored theater','https://savingcountrymusic.com/1st-look-at-marty-stuarts-congress-of-country-musics-ellis-theater/'),
L('SuperTalk: the grand reopening','https://www.supertalk.fm/ellis-theater-kicks-off-grand-reopening-weekend-with-parade-ribbon-cutting-ceremony')],
brick='yes',bcol='red',stars=3),

N('arlington-vocational-school-neshoba','Arlington Vocational High School','Arlington','ms','school','standing',32.87551,-89.17622,'site','view','drive','','1936–1947',
'A country school campus on Highway 19 north of Philadelphia, built up over about a dozen years: the main brick building in 1936, a vocational building in 1938, teachers\' '
'apartments and a canning plant about 1940 and a gymnasium in 1947. The state inventory also lists an American Legion hut here. No source read says when classes stopped.',
look='Long one-story red brick buildings with green roofs round a wide lawn joined by paths of concrete slabs, and the canning plant with its screened porch. In photographs of 2008 '
'the gymnasium had lost its roof and stood open to the sky. Aerial pictures from 2012 to 2025 show a thicket filling a rectangle where it stood; whether its walls '
'still stand was not confirmed.',
accn='West side of Highway 19. The buildings looked occupied and cared for, and no public access was found: look from the road and do not walk the campus without asking.',
links=[HRI('35561'),HRI('35562'),L('Inventory record of the gymnasium (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=35565&view=facts&y=900'),
L('Inventory record of the canning plant (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=35566&view=facts&y=900')],
brick='yes',bcol='red',stars=3),

N('williams-brothers-store-neshoba','Williams Brothers General Store','Williamsville','ms','shop','standing',32.75917,-89.14286,'site','open','drive','','founded 1907',
'A family general store trading since 1907, and still at it. National Geographic ran it in 1939 as the place to get anything from "needles to horse collars", and the city '
'says it still sells bridles, butter, boots, flour and feed. No date was found for the building itself, which has clearly grown in pieces.',
look='Room opens into room: groceries with hoop cheese and bacon cut to order, then hardware, boots, hats and horse tack. From the road it is a plain, long building under metal roofs.',
accn='Just west of Philadelphia in the Williamsville community. A working store: go in during business hours. No current hours were read on a page of its own.',
hours='?',
links=[L('City of Philadelphia, Mississippi','https://www.philadelphiathecity.com'),
L('A visitor\'s account of the store','https://www.jeanniepence.com/williams-brothers-general-store-a-mississippi-treasure/'),HRI('101767')],
brick='?',stars=3),

N('downtown-philadelphia-ms-historic-district','Downtown Philadelphia Historic District','Philadelphia','ms','town','standing',32.77178,-89.11016,'site','public','walk','','1905–1955',
'The business district of the Neshoba County seat, round the courthouse square and west toward the railroad. Philadelphia was a village around a courthouse until the '
'railroad came in 1905; nearly everything downtown is later than that, and the National Register nomination found no building older than 1900. It counts 68 contributing '
'buildings. The square and its streets were also the ground of the 1964 and 1966 civil rights marches that followed the murders of James Chaney, Andrew Goodman and '
'Michael Schwerner.',
look='One and two story store blocks with flat parapets and metal awnings, many stuccoed or painted over their brick. The nomination picks out the two-story tan brick bank of '
'about 1920 at 418 Beacon Street, the Masonic Temple of about 1910 at 415 Center Avenue with its name on the cornice, and the 1906 hardware store at 511 Main Street with '
'cast-iron columns still on its two shop fronts. Those three were described in 2004 and were not checked one by one.',
accn='City streets, open to walk at any time. The buildings are businesses and private property: look from the sidewalk.',
links=[NR('05000280'),L('Nomination form (Park Service, 2005)','https://npgallery.nps.gov/GetAsset/9b92bdf2-c1c0-4a9a-8e62-c3aa8601348d'),
HM('Grierson\'s Raid 1863','141000')],
brick='some',bcol='mixed',stars=2),

N('neshoba-county-courthouse','Neshoba County Courthouse','Philadelphia','ms','gov','standing',32.77131,-89.11041,'exact','public','walk','','1928',
'The county courthouse of 1928, designed by Robert C. Springer of Meridian and widened with side wings in 1954. Dr. Martin Luther King Jr. spoke from its north steps in '
'1964 and 1966 at the end of marches calling for the murderers of James Chaney, Andrew Goodman and Michael Schwerner to be prosecuted. It has been a Mississippi Landmark since 1986.',
look='A two-story red brick block with a porch of tall white columns. On the square stands the county\'s Confederate monument, dedicated in July 1912; its statue was damaged by '
'a windstorm in 1990 and restored in 2006.',
accn='The courthouse square: walk round outside at any time. It is the county\'s working courthouse, open inside only in office hours.',
links=[HRI('24080'),HM('Neshoba County Confederate Monument','130057')],
arch='Robert C. Springer',archw='State historic resources inventory: designed by architect Robert C. Springer of Meridian.',
brick='yes',bcol='red',stars=2),

N('old-post-office-philadelphia-ms','Old Philadelphia Post Office','Philadelphia','ms','post','standing',32.77073,-89.10883,'exact','view','walk','','1935–1936',
'The town\'s New Deal era post office, built in 1935 and 1936 and listed on the National Register with other Mississippi post offices of the time. It later became the '
'police station. It is a Mississippi Landmark.',
look='A low stuccoed building two blocks east of the courthouse, with a flat roof behind a parapet, brick foundation and brick arches framing the three middle bays, a fanlight '
'over the door and tall wooden windows. The 1995 nomination records a lobby with a coloured tile floor and its wooden vestibule.',
accn='523 Main Street, at Church Street. A public building: look from the sidewalk.',
links=[NR('95000788'),L('Nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/24082.pdf'),HRI('24082')],
brick='some',stars=2),

N('gmo-depot-philadelphia-ms','Philadelphia Railroad Depot','Philadelphia','ms','rail','standing',32.77124,-89.11732,'site','view','walk','','1904',
'The passenger and freight depot of the Mobile, Jackson and Kansas City Railroad, later the Gulf, Mobile and Northern and then the Gulf, Mobile and Ohio. It stopped being '
'used as a depot when passenger trains ended in the late 1960s. It became a Mississippi Landmark in 2002 at its owner\'s request and got a grant that year for its '
'foundation and roof. The state inventory dates it 1904; a railroad history site has a picture of it under construction in 1906.',
look='A long one-story frame depot beside the tracks, grey with red trim and cross-braced freight doors, a deep sloping roof and the town name on the gable, as photographed in 2009.',
accn='Beside the railroad crossing west of the courthouse. Look from the street and keep off the tracks. Who uses the building now was not found.',
links=[HRI('24089'),L('Mississippi Rails: Philadelphia','https://msrailroads.com/Towns/Philadelphia.htm')],
brick='no',bcol='none',stars=2),

N('benwalt-hotel-philadelphia-ms','Benwalt Hotel','Philadelphia','ms','hotel','standing',32.77203,-89.11111,'exact','view','walk','','1927–1928',
'A three-story brick hotel built in 1927 and 1928 by the Howell Construction Company, whose partners Ben Howell and Walter Perry owned it and named it after themselves. It was the town\'s leading hotel. About 1979 it was given an extra floor under a huge curved metal roof and rows of outside balconies. The roof and fourth floor came off in March 2010, and that June the hotel was counted again as a contributing building of the downtown historic district. The balconies had not been removed by then.',
look='In a 2014 photograph: three stories, with open balconies still stacked across the upper floors, the red brick parapet showing above them and storefronts below. The fourth floor and curved roof are gone.',
accn='232 to 238 Byrd Avenue, north of the courthouse square. Private property: look from the sidewalk.',
links=[HRI('100555'),L('Preservation in Mississippi: the hotel loses its top','https://misspreservation.com/2010/03/09/the-old-benwalt-hotel-blows-its-top/'),NR('05000280')],
arch='Robert C. Springer',builder='Howell Construction Company',
archw='Preservation in Mississippi (2010): built in 1927-28, designed by Meridian architect R.C. Springer, built by Howell Construction Co. of Philadelphia.',
brick='some',bcol='mixed',stars=2),

N('holy-cross-church-philadelphia-ms','Holy Cross Catholic Church','Philadelphia','ms','worship','standing',32.77600,-89.11066,'exact','view','walk','','1910',
'The home of the first Catholic parish in Neshoba County. Its first church was put up in the country in 1860, burned and was replaced in 1875, and moved to town in 1910. '
'The state inventory dates this building 1910, in the Spanish Mission style.',
look='A cream stucco front with a curving Mission gable, a round window, an arched door and a square bell tower with stacked arched openings: an unusual sight in east-central Mississippi.',
accn='265 Byrd Avenue. A church: look from the street, and ask before going in outside services.',
links=[HRI('24081'),HM('Holy Cross Catholic Church','179035')],
brick='no',bcol='none',stars=2),

N('poplar-holland-historic-district-philadelphia-ms','Poplar and Holland Avenue houses (Philadelphia Historic District)','Philadelphia','ms','house','standing',32.76720,-89.10735,'area','view','walk','','mostly 1905–1920',
'The neighbourhood that went up when the railroad turned a village into a town. Store owners, a bank president, lumbermen and the president of the county fair built here, '
'most of them in 1905 and 1906. The National Register district, listed in 1983, has 42 buildings, 21 of them counted as contributing.',
look='One and two story pine houses with wooden porch columns on brick piers, single doors framed by narrow side windows, and the oaks, pecans and magnolias the first owners planted '
'along the streets. The most common form is a one-story cottage with a hip roof and a front-facing gable over the porch. Described as of 1983.',
accn='Along Poplar and Holland Avenues south of Main Street. Private homes: look from the street.',
links=[NR('83000964'),L('Nomination form (Park Service, 1983)','https://npgallery.nps.gov/GetAsset/5ea784fa-77d3-4b62-a3bd-98379b5363f8'),HM('Philadelphia Historic District','93140')],
brick='some',stars=2),

N('neshoba-county-museum-house','Neshoba County Historical Museum (old house)','Philadelphia','ms','house','standing',32.77034,-89.11499,'exact','open','walk','','c. 1870',
'A house built probably around 1870, listed by the state inventory as the Neshoba County-Philadelphia Historical Museum. The inventory calls it a double-pen house, two rooms side by side, with a side-gabled roof and two end chimneys, given a Craftsman-style porch later. That makes it older than the railroad of 1905 that turned Philadelphia from a village into a town.',
look='In 2014 photographs: a white frame house with a deep gabled porch on brick piers, brick steps and walk, and a painted brick chimney, with a low annex beside it. A veterans walkway and a cabin moved from the county fair are on the grounds.',
accn='303 Water Avenue. A museum: opening days and hours were not found, so look from the street unless it is open when you pass.',
hours='?',
links=[HRI('24092')],
brick='no',bcol='painted',stars=2),
]

PIN_NOTES={
 'neshoba-county-fair-cabins':"On the pavilion in the middle of Founder's Square, seen on the 2025 aerial.",
 'ellis-theater-philadelphia-ms':"On the theater's main roof on the 2025 aerial, 16 m south of the state inventory's point.",
 'arlington-vocational-school-neshoba':"The state historic resources inventory's point for the administration building, on the long main building.",
 'williams-brothers-store-neshoba':"The state historic resources inventory's point, on the store's roof on the 2025 aerial.",
 'downtown-philadelphia-ms-historic-district':"The state inventory's point for the bank at 418 Beacon Street, in the middle of the district.",
 'neshoba-county-courthouse':"The state historic resources inventory's point, on the courthouse.",
 'old-post-office-philadelphia-ms':"The state historic resources inventory's point, on the building at Main and Church streets.",
 'gmo-depot-philadelphia-ms':"The state historic resources inventory's point, beside the tracks.",
 'benwalt-hotel-philadelphia-ms':"The state historic resources inventory's point for 232 to 238 Byrd Avenue.",
 'holy-cross-church-philadelphia-ms':"The state historic resources inventory's point, on the church.",
 'poplar-holland-historic-district-philadelphia-ms':"Set on Poplar Avenue in the middle of the district, from the Register record's point and the marker at Poplar and Rose.",
 'neshoba-county-museum-house':"On the house roof seen among the trees on the aerial, 6 m east of the state inventory's point.",
}
