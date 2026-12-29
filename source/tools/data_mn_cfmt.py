#!/usr/bin/env python3
# Anoka County, Minnesota (Anoka, Andover, Columbia Heights, Coon Rapids, Fridley, Ham Lake, Lino Lakes, Ramsey, St. Francis and the
# townships), with three lodge halls from the leads list in Minneapolis, Minot and Bryant, batch mn_cfmt, December 27, 2026. Sources: National
# Register forms, the City of Anoka's and the state's markers as transcribed by the Historical Marker Database, Clio, SAH Archipedia, the
# county and Fridley historical societies, the City of Columbia Heights's historic context study, city pages, the Star Tribune and MPR News.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def F(u): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+u)
def M(n,t='Historical marker text'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
CTX=L('City of Columbia Heights historic context study (PDF)','https://cms5.revize.com/revize/columbiaheights/document_center/Planning/FINAL%20Optimized%20May%2031%20City%20of%20Columbia%20Heights%20Historic%20Context%20Study.pdf')

BATCH={'key':'mn_cfmt','label':'Minnesota: Anoka County','added':'2026-12-27 11:51'}

PLACES=[
N('windego-park-open-air-theater','Windego Park Open Air Theater','Anoka','mn','amuse','ruins',45.19732,-93.39328,'exact','view','walk','','1914',
'A concrete amphitheater cut into the bank of the Rum River and finished in August 1914 to a design by the Prairie School architects '
'Purcell and Elmslie. It held 1,600 people under a canvas awning worked by cords and rings. Thaddeus P. Giddings, an Anoka music '
'teacher who later co-founded the National Music Camp at Interlochen, Michigan, got it built for plays, pageants and community singing. '
'The last recorded performance was in 1938, and its metal went to scrap drives in the Second World War.',
look='Seventeen curved tiers of reinforced concrete, plain even from the air, stepping down a 30-foot bank to the orchestra pit and the river. The curved back '
'wall with its ticket office is gone. SAH Archipedia calls what is left deteriorated.',
hook='A Prairie School theater left crumbling on a riverbank in the middle of town.',
accn='Between South Ferry Street and the west bank of the Rum River, with a city marker on the street. The National Park Service says to look at it from the '
'footbridge in Akin Riverside Park across the river (1721 River Avenue; the park is open 6 a.m. to 11 p.m.). No page read says '
'whether people may walk on the tiers, so obey any fence or sign.',
links=[L('SAH Archipedia','https://sah-archipedia.org/node/15551'),L('Clio','https://www.theclio.com/entry/95215'),F('2c52a7b5-af58-4d80-bf2d-5f7273e46161'),M(230699),
L('Akin Riverside Park (National Park Service)','https://www.nps.gov/miss/planyourvisit/akinriverside.htm')],
arch='Purcell & Elmslie',builder='Star Sidewalk Co.',archw='The National Register form names Purcell and Elmslie and the Star Sidewalk Company; SAH Archipedia credits William Gray Purcell.',
brick='no',th=[45.19669,-93.39098],thn='Lot on First Avenue by Akin Riverside Park, for the footbridge',stars='4'),

N('giddings-stone-house-anoka','Giddings Stone House','Anoka','mn','curio','ruins',45.19801,-93.39182,'exact','view','walk','','c.1900s–1920s',
'A little stone house in the Rum River, the last of three that the music teacher Thaddeus P. Giddings put up as ornaments to the grounds of the family home, '
'where the family could sit and enjoy the water. The marker says they were built in the 1920s; the Star Tribune says the early 1900s, and '
'that nobody can pin down the year. One stood just north of the amphitheater and two on an island south of the '
'Main Street bridge.',
look='A round, roofless ring of stone about 18 feet across, on a scrap of an island close under the west bank just below the Main Street bridge, with the stump of a second ring beside it. In 2012 the Star Tribune found it in rough shape, with upper courses of stone missing, and the city '
'was reinforcing it with steel bars and sprayed concrete after turning down a $300,000 full restoration.',
accn='Look across the river from the promenade in Akin Riverside Park, where the marker stands (open 6 a.m. to 11 p.m.), or down from the Main Street bridge. Do not wade to it. '
'A recent satellite picture still shows it, but no report on its condition since 2012 was found.',
links=[M(70825),L('Star Tribune: saving Anoka\'s weary stone landmark','https://www.startribune.com/saving-anoka-s-weary-stone-landmark-from-the-river/166707186')],
conf='mixed',archw='The marker: built by Thaddeus P. Giddings; no mason is named.',th=[45.19669,-93.39098],thn='Lot on First Avenue by Akin Riverside Park',brick='no',stars='3'),

N('anoka-nya-stone-stove','Stone Stove in Akin Riverside Park','Anoka','mn','curio','standing',45.19614,-93.39212,'site','public','walk','','1939',
'A four-sided outdoor cooking stove of stone, built in 1939 by the National Youth Administration, the New Deal agency that gave work to young people.',
look='A squat stone block with a cooking place on each of its four sides, standing in the grass near the bandshell.',
accn='In Akin Riverside Park, a city park at 1721 River Avenue, near the Gathering Place Bandshell. The park is open 6 a.m. to 11 p.m., with parking and picnic tables.',
links=[L('Clio','https://theclio.com/tour/3156/1'),L('Akin Riverside Park (National Park Service)','https://www.nps.gov/miss/planyourvisit/akinriverside.htm')],
brick='no',stars='2'),

N('lincoln-mill-rum-river-dam-anoka','Lincoln Flour Mill site and Rum River Dam','Anoka','mn','mill','gone',45.198935,-93.39055,'site','public','walk','','1853–1939',
'The dam that made Anoka a mill town was begun in 1853 with rock, earth and tamarack logs, and high water broke it the next May. William D. Washburn built the '
'seven-story Lincoln Flour Mill beside it in 1880; the fire of August 16, 1884 took the mill and most of downtown, and it was running again in 1885. '
'Pillsbury bought it in 1889 and closed it in 1932. The upper floors came down then and the rest in 1939.',
look='Nothing of the mill stands: City Hall is on the site. The dam still holds the river in the same place, a concrete one of 1969 in the line of the old wooden ones, with '
'the falls right below the Main Street bridge and markers with old photographs along the walk.',
accn='The river walk beside City Hall is public. Stay off the dam and out of the water below it.',
links=[M(249327,'Lincoln Flour Mill marker'),M(249175,'Rum River Dam marker')],
brick='?',stars='2'),

N('pease-printery-anoka','Pease Printery','Anoka','mn','industry','standing',45.201674,-93.389386,'exact','view','drive','','1907',
'A newspaper office built out of a chimney. On July 13, 1907, before a crowd of 3,000, the 90-foot stack of the old Washburn Saw Mill was brought down by a method '
'taken from Scientific American: bricks were cut out of one side, wooden props put in their place and the props set alight. It stood for 20 minutes, then fell. '
'About three quarters of its 125,000 Kelsey bricks came through whole. Local youngsters cleaned them for $1 a thousand, and the Pease family used them for this '
'building, moving their paper, the Anoka Union, in that December. It was printed here until 1953.',
look='A plain brick building on the east bank of the Rum River, in bricks from the Kelsey yard at Round Lake. A marker at the corner has photographs of '
'the chimney falling. The Washburn mill of 1872 stood just to the south and is gone.',
hook='Its walls are a felled 90-foot smokestack, cleaned by youngsters at a dollar per thousand bricks.',
accn='111 Harrison Street, at Second Avenue. It is an event center now, the Mill Site: look from outside unless you have business there. The marker is on the public Rum River trail.',
links=[M(248997,'Washburn chimney and Pease Printery marker'),M(242327,'Washburn Saw Mill marker'),L('Minnesota Bricks: Anoka brick history','https://www.mnbricks.com/anoka-brick-history')],
brick='no',bcol='buff',stars='3'),

N('jackson-hotel-anoka','Jackson Hotel','Anoka','mn','hotel','standing',45.19852,-93.388569,'exact','open','walk','','1884–1905',
'Charles G. Jackson put up the middle of this hotel in the fall of 1884, weeks after a fire burned 86 buildings in downtown Anoka. It cost $6,000, and his name is still on '
'the front. It grew by a brick barn, a rear wing, a three-story west wing in 1888 and a matching east wing about 1905. Loggers, farmers, salesmen and traveling '
'players stayed here until it closed in 1975.',
look='A low red brick center section between two taller wings, each with a tall oriel window under a small cupola. The canopy over the sidewalk is gone and a few windows were bricked up.',
accn='214 Jackson Street, with street parking. The marker page says a bar and grill, Billy\'s, now fills the ground floor. The upstairs is private.',
hours='?',
links=[F('26a0c566-dbd3-4b09-a584-32119f6cbd0b'),M(308869)],
builder='Charles G. Jackson',archw='The National Register form calls C. G. Jackson its builder.',
brick='yes',bcol='red',stars='3'),

N('kline-sanatarium-anoka','Kline Sanatarium','Anoka','mn','inst','standing',45.193135,-93.393271,'exact','view','drive','','1902',
'Dr. James Franklin Kline built this 54-room hospital in 1902 and lived in it with his family. It was Anoka\'s first hospital and ran until 1935, then became a hotel in 1939. '
'The marker says Dr. Kline specialized in tuberculosis; the county historical society says it treated breathing diseases and that nothing shows he took '
'tuberculosis patients. People made homeless by the tornado of June 1939 were put up here.',
look='Three stories of red brick veneer under a mansard roof full of dormers, with a pointed round tower at one front corner and a many-sided one at the other, and a porch on '
'Corinthian columns across the whole front.',
accn='1500 South Ferry Street, a busy road. It is an apartment building now: look from the sidewalk.',
links=[F('bc4cc14f-e272-4464-b292-117dd7cb0c17'),M(287611),L('Anoka County Historical Society','https://anokacountyhistory.org/national-register-property-exhibits')],
conf='mixed',brick='yes',bcol='red',stars='3'),

N('ticknor-hill-anoka','Ticknor Hill (Heman L. Ticknor House)','Anoka','mn','house','standing',45.19382,-93.388311,'exact','open','walk','','1867, 1901',
'The merchant Heman Ticknor built a Gothic Revival house here in 1867. In 1901 his daughter Zale and her husband John Niles had it turned about: the front and back sections were cut away '
'and swapped, with the middle left where it was, so that the house would face fashionable Third Avenue.',
look='A wooden house with a round tower, a bay window and a Corinthian porch from 1901 on a body from 1867. The county historical society owns it and lets three guest rooms.',
hook='In 1901 its front and back were cut off and traded places.',
accn='1625 Third Avenue South. The Anoka County Historical Society runs it as a bed and breakfast and is moving its library and offices in, with open hours planned from January 5, 2027. '
'See the house page before you go.',
hours='?',
links=[L('Ticknor Hill','https://www.ticknorhill.com/'),F('be28cc23-8472-473b-87ff-187b9925f09b'),M(181514)],
brick='no',bcol='none',stars='3'),

N('shaw-hammons-house-anoka','Shaw-Hammons House','Anoka','mn','house','standing',45.197726,-93.395223,'exact','view','walk','','1852, 1870',
'The oldest house in Anoka. The east part was built for Neil Shaw, one of the town\'s first land dealers: the National Register form and the marker say 1852, Clio 1854. '
'Weston Hammons, the county attorney, added the larger Greek Revival section on the west in 1870.',
look='Two wooden houses joined side by side under clapboard: a small gabled one with a turned-post veranda, and a taller one with a pedimented gable and shutters.',
accn='302 Fremont Street. A private home: look from the sidewalk, where the marker is by the front steps.',
links=[F('1726e55a-f19a-4b46-9d94-2285df37c5cb'),M(285801),L('Star Tribune: Anoka\'s roads to the past','https://www.startribune.com/anoka-s-roads-to-the-past/136160828')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('anoka-post-office','Old Anoka Post Office','Anoka','mn','post','standing',45.197677,-93.386863,'exact','view','walk','','1916',
'The federal government built this post office in 1916, and the mail went out of it until 1977. The National Register form calls it the oldest public building left in Anoka.',
look='One story of light colored brick under a hipped roof with dormers. Three arched openings with keystones cross the front, and the door sits in a classical frame like a small temple.',
accn='300 East Main Street, at Third Avenue. It has held one business after another since the mail left. Look from the sidewalk.',
links=[F('e9e708f9-b527-45ad-8c83-210d89df3de6'),M(132571),L('Clio','https://theclio.com/tour/1101/11')],
arch='James Knox Taylor',archw='Named on the National Register form.',
brick='no',bcol='buff',stars='2'),

N('downtown-anoka-after-the-fire','Main Street after the fire of 1884','Anoka','mn','town','standing',45.19793,-93.38895,'site','public','walk','','1884–1900s',
'On August 16, 1884 fire burned 86 buildings and wiped out the business district on the east side of the Rum River. Anoka had built in wood, and it rebuilt almost at once in brick. '
'The county historical society says the uneven rooflines between First and Second Avenues still show the gaps the fire made.',
look='Two blocks of brick storefronts along Main Street east of the river. The society picks out the old Anoka National Bank at Main and Second. The Jackson Hotel, the old post office '
'and Colonial Hall are a few minutes\' walk away.',
accn='Public sidewalks, shops and restaurants, with street parking.',
links=[L('Anoka County Historical Society: Anoka','https://anokacountyhistory.org/anoka'),M(70953,'Perseverance Needed marker')],
brick='some',stars='2'),

N('oakwood-cemetery-anoka','Oakwood Cemetery','Anoka','mn','burial','standing',45.20393,-93.398993,'site','public','walk','','1855–1890s',
'Anoka\'s first cemetery. Alexander Lane was buried here on December 19, 1855, but was later moved, so the oldest grave is that of Laura E. Little, who died in 1857 at 22. '
'It was nearly full by 1890, when Forest Hill opened beside it.',
look='An old burying ground with a marker that tells its story. Forest Hill Cemetery is just to the west.',
accn='The city owns it. Come in daylight. Visiting hours were not found.',
links=[M(283595)],brick='no',bcol='none',stars='2'),

N('anoka-champlin-bridge','Anoka-Champlin Mississippi River Bridge','Anoka','mn','bridge','standing',45.19153,-93.39542,'exact','public','drive','','1929',
'Eight concrete arches carry Ferry Street over the Mississippi, where a ferry ran from 1855 and an iron swing bridge from 1884. The Minneapolis Bridge Company built it for about '
'$500,000. In the 1990s, with traffic sent over a temporary bridge, the old deck was taken off down to the arches and a wider one was built back on top.',
look='Paired open arches, 995 feet of them, with the longest 109 feet across, seen best from the river bank. The railing copies the pattern of the first one.',
accn='A busy state highway bridge. A marker stands at the Anoka end.',
links=[F('6c54b8d6-626d-45ae-85d9-24c2a283eb60'),M(288140),W('Anoka–Champlin Mississippi River Bridge')],
builder='Minneapolis Bridge Company',archw='The National Register form lists C. M. Babcock with the Minneapolis Bridge Company. The marker names Horace E. Horton of Rochester as designer, which the form does not.',
conf='mixed',brick='no',bcol='none',stars='2'),

N('ramsey-town-hall-district-28','District 28 School (old Ramsey Town Hall)','Ramsey','mn','school','standing',45.22693,-93.398638,'exact','view','drive','','1892',
'A one-room country school of 1892 that became the town hall when the pupils left in the 1940s, and was a polling place until the 1970s. In January 2026 the city won a $39,500 state '
'history grant to draw up its restoration, and means to open it to the public.',
look='A little gabled schoolhouse in buff brick, thought to come from the Kelsey yard nearby, with a round opening over the door and arched windows. Inside is a pressed metal ceiling.',
accn='14100 St. Francis Boulevard (Highway 47). City property and closed for now: look from outside.',
links=[L('City of Ramsey','https://www.cityoframseymn.gov/recreation-culture/history/historic-town-hall/'),F('2a095d86-65ed-4190-87cb-5f3d60f6e691')],
brick='no',bcol='buff',stars='2'),

N('trott-brook-cemetery-ramsey','Trott Brook Cemetery','Ramsey','mn','burial','standing',45.28517,-93.41872,'exact','public','drive','','1868',
'An acre of country graves laid out in 1868. When the city took it over in 1989, the only record of who lay where was written on a window shade from the old Trott Brook School. '
'Ground-penetrating radar went over it in 2005 to find the unmarked graves.',
look='A small plot of old stones by the highway.',
hook='Its burial map was drawn on a school window shade.',
accn='On Highway 47 just north of 173rd Avenue NW. The City of Ramsey owns it. Park off the highway and come in daylight.',
links=[L('City of Ramsey: cemeteries','https://www.cityoframseymn.gov/home-property-community/cemeteries/')],
brick='no',bcol='none',stars='2'),

N('itasca-village-townsite','Itasca Village townsite','Ramsey','mn','town','marker',45.24609,-93.504406,'site','public','drive','','1849–1860s',
'A town that wanted to be the capital of Minnesota. It grew round a trading post of 1849, had a hotel, a platted street plan and the first post office in Anoka County by 1852, and '
'lived off the ox carts creaking between Pembina and St. Paul, more than 600 of them in 1858. It was all but empty by the early 1860s. The post office hung on until 1879, and '
'was the first mailing address of the National Grange, run from Oliver H. Kelley\'s farm close by.',
look='A roadside marker of 1966. It says traces of the ox cart trail can be seen a few feet to the west, and that the trading post stood 800 feet east. No building is left.',
accn='In the Dayton Port rest area, reached from the eastbound side of U.S. 10, with parking and paths.',
links=[M(69908)],brick='no',bcol='none',stars='1'),

N('porter-kelsey-house-andover','Porter Kelsey House','Andover','mn','house','standing',45.24076,-93.37710,'exact','view','drive','','1887',
'The home of a brickmaker, in his own brick. Porter Kelsey\'s yard on Round Lake shipped cream and buff brick to Minneapolis and St. Paul from 1879 to 1897, and the inside walls of Minneapolis City '
'Hall are made of it. The kilns and sheds are gone.',
look='Two stories of buff brick with wide eaves on paired brackets and a railing round the flat top of the roof. A stand of pines hides most of it from the road.',
accn='14853 Seventh Avenue. A private home behind trees: look from the road only.',
links=[F('e85248e1-df62-4ddb-9327-5315a7dd44fc'),L('Minnesota Bricks: Anoka brick history','https://www.mnbricks.com/anoka-brick-history')],
brick='no',bcol='buff',stars='2'),

N('leathers-house-st-francis','H. G. Leathers House','St. Francis','mn','house','standing',45.386011,-93.358682,'exact','view','drive','','c.1883, c.1890',
'The back of this house was the Leathers family\'s store and home, built about 1883 nearer the Rum River. About 1890 it was moved up here and a showy new front was built onto it.',
look='A round tower with a cone roof between two steep gables hung with fretwork, over a long columned veranda. Clapboard walls, on a heavily wooded lot above the river.',
accn='22957 Rum River Boulevard. A private home: look from the road.',
links=[F('ca61b48a-5e64-4acd-974e-a7c5e391686a')],brick='no',bcol='none',stars='2'),

N('riverside-hotel-st-francis','Riverside Hotel (Rum River Inn)','St. Francis','mn','hotel','standing',45.38727,-93.35869,'exact','view','drive','','c.1860',
'The Woodbury family\'s house of about 1860 became a hotel in 1891 and took in travelers at the river crossing. It ended up as a bar and restaurant, the Rum River Inn. '
'The city\'s listing puts it up for sale at $275,000 and says it needs extensive work.',
look='A plain two-story frame building by the Rum River bridge, with half-round windows in its gables and a riverside deck.',
accn='3631 Bridge Street. For sale and not open when the city\'s page was written: look from the street.',
links=[F('1b5add53-a22b-4b31-9b40-8136d7d96354'),L('City of St. Francis: the property for sale','https://stfrancismn.org/property/historic-rum-river-inn')],
brick='no',stars='2'),

N('swedish-lutheran-church-ham-lake','Swedish Evangelical Lutheran Church','Ham Lake','mn','worship','standing',45.293581,-93.212232,'exact','view','drive','','1872',
'Johan and Fredrika Magnuson gave the land for this church in 1872 after their daughters Alida and Emilia died of typhoid. The girls had been buried in the front yard, and theirs '
'were the first graves moved into the new churchyard. Neighbors built it of pine they cut and sawed nearby. A team of horses later turned the whole church to face north.',
look='A small wooden church on a wooded hill among its graves, with pointed stained glass windows and a shingled spire of 1891. The altar and pulpit were made by Swedish '
'craftsmen in Anoka.',
hook='Horses turned it round to face the other way.',
accn='Swedish Drive NE, by the cemetery. Our Saviour\'s Lutheran Church owns it and uses it only for occasional services. The churchyard can be walked in daylight.',
links=[F('72e7223c-6d4e-410a-a734-18b9b30667e5'),M(207320)],
builder='Per August Gustafson',archw='The National Register form gives Per August Gustafson as builder or architect.',
brick='no',bcol='none',stars='3'),

N('carlos-avery-game-farm','Carlos Avery Game Farm','Columbus','mn','farm','standing',45.288305,-93.129532,'exact','view','drive','','1936–1938',
'A state game farm built by the Works Progress Administration in Colonial Revival dress. Work began on January 2, 1936, in a winter that fell to 52 below zero and snowed the night '
'watchmen in for a day and more. The state had bought the marsh from the Crex Carpet Company, which cut wire grass there for rugs. Governor Elmer Benson dedicated the '
'farm on October 16, 1938.',
look='Curved limestone gateway walls and an iron sign, then a row of white Colonial Revival farm buildings: a barn with a cupola and weather vane, a 150-foot hatchery and a set of brood '
'houses. Eleven of the old buildings count toward the listing.',
accn='5463 West Broadway. The buildings are a working office of the Minnesota DNR inside the Carlos Avery Wildlife Management Area: see them from the road and the entrance. Parts of the area '
'are a closed sanctuary, so go by the signs.',
links=[F('2c6820a1-4786-47df-ae59-99cb631a94cb'),L('Minnesota DNR','https://dnr.state.mn.us/areas/wildlife/carlos_avery_wma.html'),W('Carlos Avery Game Farm')],
arch='Walter D. MacLeith',builder='Works Progress Administration',archw='The National Register form, which also spells the name MacLieth.',
brick='no',stars='3'),

N('st-joseph-old-church-lino-lakes','Old Church of St. Joseph of the Lakes','Lino Lakes','mn','worship','standing',45.16793,-93.13263,'exact','open','drive','','c.1897',
'A windstorm in 1895 destroyed this farm parish\'s first wooden church. Twenty farmers, many of them immigrants, gave the money and the labor for a brick one, up by about 1897. '
'The Knights of Columbus restored it in the 2000s, and the parish uses it for daily Mass.',
look='A small brick country church with a many-sided end behind the altar, at the foot of the parish cemetery, with a statue of St. Joseph at the door.',
accn='171 Elm Street, south of the cemetery and beside the present church\'s parking lot. Open for daily Mass: check the times with the parish.',hours='?',
links=[L('The Catholic Spirit','https://thecatholicspirit.com/news/local-news/124-year-old-brick-church-a-reminder-of-st-joseph-of-the-lakes-roots')],
brick='?',stars='2'),

N('st-genevieve-centerville','Church of St. Genevieve','Centerville','mn','worship','standing',45.16339,-93.05750,'exact','open','drive','','1904',
'The parish began in 1854 and built its first church of logs the next year. This is its fourth; the third, of 1870, had a fire in 1900. The '
'archdiocese and the parish date the present church to 1904; a county historical society page says it was built in 1964.',
look='A parish church in the middle of the old village. Its cemetery was moved in 1902 and looks over Main Street.',
accn='7087 Goiffon Road. An active Catholic church, open for Mass.',
hours='Mass Sat 4:30 pm, Sun 10:30 am, Wed 8 am',
links=[L('Archdiocese of St. Paul and Minneapolis','https://www.archspm.org/location/st-genevieve-catholic-church/'),L('City of Centerville: history','https://www.centervillemn.com/175/History')],
conf='mixed',brick='?',stars='2'),

N('coon-rapids-dam','Coon Rapids Dam','Coon Rapids','mn','water','standing',45.146097,-93.309848,'site','public','walk','','1913–1914',
'About 1,000 men built this dam across the Mississippi in 1913 and 1914, working day and night with hand tools, horses and coal-fired shovels. A whole village went up for them, with bunkhouses, a school, a '
'hospital and its own telephone exchange. It made power from 1914 to 1966, says the park\'s marker (the city\'s says 1919 to 1960). The top was rebuilt in the 1990s on the old underwater base.',
look='A long low dam with a walk across it. The gates are modern steel. One of the 28 curved iron gates of 1913 stands by the path: it took 100 turns of a crank to raise it an inch.',
accn='Coon Rapids Dam Regional Park, 9750 Egret Boulevard, run by Anoka County on this side of the river. Trails, parking and a visitor building. The county may charge for parking.',
links=[L('National Park Service','https://www.nps.gov/miss/planyourvisit/eastcoon.htm'),L('MNopedia','https://www.mnhs.org/mnopedia/search/index/thing/coon-rapids-hydroelectric-dam'),M(280346,'Coon Rapids Dam marker'),M(280036,'Open the Gates marker')],
builder='H. M. Byllesby & Company',archw='A marker at the dam: built by Byllesby for the Northern Mississippi Power Company.',th=[45.14687,-93.30853],thn='Park lot by the east end of the dam',
conf='mixed',brick='no',stars='2'),

N('riedel-farmhouse-fridley','Riedel Farmhouse','Fridley','mn','farm','standing',45.06159,-93.28230,'exact','view','drive','','1880s',
'Albin Riedel came from Germany in 1880, earned enough on another man\'s farm to buy land by the Mississippi, and built this big farmhouse. He and Ida raised nine children in it, and '
'their milk wagon round grew into Sanitary Farm Dairies, which sold as far as Iowa and Texas. By 1937 it was a summer house, one of the first homes in the Twin Cities with central air conditioning.',
look='A large farmhouse in a river park. The air conditioning plant, big enough to need a room of its own, is still in the basement.',
accn='5100 East River Road, in Riverfront Regional Park. The park is public. Anoka County rents the house out for events, so the inside is by booking or a viewing.',
links=[M(248740),L('Anoka County Parks','https://anokacountyparks.com/riedel-farmhouse')],
brick='?',stars='2'),

N('fridley-history-center','Fridley History Center (1931 schoolhouse)','Fridley','mn','school','standing',45.08662,-93.25549,'exact','open','drive','','1931',
'A two-room school of 1931, saved from the wreckers in the late 1980s when Fridley\'s historical society took it on as a museum.',
look='A small schoolhouse holding the society\'s exhibits on Fridley.',
accn='611 Mississippi Street NE. Call ahead (763-571-0120), since dates change.',
hours='Second and fourth Saturdays, Apr–Dec (11 am–3 pm on the dates given)',
links=[L('Fridley Historical Society','https://www.fridleyhistoricalsociety.org/'),L('Star Tribune: north metro history','https://www.startribune.com/societies-work-to-keep-north-metro-history-intact/169833996/')],
brick='?',stars='2'),

N('heights-theater-columbia-heights','Heights Theater','Columbia Heights','mn','theatre','standing',45.03977,-93.24699,'exact','open','walk','','1926',
'Arthur Gluek of the brewing family built this movie house in 1926, when Prohibition had put beer out of business. It has come through at least three fires, a firebombing by a rival '
'projectionist and a tornado in 1949 that twisted its sign. A new owner in 1998 used the first blueprints to uncover plaster, painted woodwork and an orchestra pit walled up in the 1940s.',
look='A tall upright sign spelling HEIGHTS in lights over Central Avenue. Inside are chandeliers with 2,600 Egyptian crystals, 240 seats and a Wurlitzer organ that rises out of the pit.',
hook='The oldest working movie house in the Twin Cities, firebombed once and still showing 70 mm film.',
accn='3951 Central Avenue NE. A working cinema, under the owners of Chicago\'s Music Box Theatre since January 2026.',
hours='See the film calendar on the theater\'s site',
links=[L('Heights Theater: history','https://heightstheater.com/node/312'),L('MPR News: the Heights at 100','https://www.mprnews.org/story/2026/10/03/columbia-heights-theater-celebrates-100th-anniversary'),CTX],
arch='Liebenberg & Kaplan',archw='The City of Columbia Heights historic context study.',
brick='?',stars='3'),

N('murzyn-hall-columbia-heights','Murzyn Hall (Columbia Heights Field House)','Columbia Heights','mn','civic','standing',45.039685,-93.257813,'exact','view','drive','','1938–1939',
'A Works Progress Administration field house, opened on January 28, 1939 with a gymnasium and a bowling alley of six lanes. Albert Murzyn, a mason, was among the men who built it, and it is '
'now named for John P. Murzyn.',
look='A broad hall with stone walls. The windows and doors are new, and the west wing is from the 1970s.',
accn='530 Mill Street NE. A city building: look from outside, or ask the city about seeing inside.',
links=[CTX,L('The Living New Deal','https://livingnewdeal.org/sites/john-p-murzyn-hall-columbia-heights-mn/')],
builder='Works Progress Administration',archw='The Living New Deal.',
brick='?',stars='2'),

N('minneapolis-filtration-plant-columbia-heights','Columbia Heights Reservoirs and Filter Plant','Columbia Heights','mn','water','standing',45.05165,-93.23400,'site','view','drive','','1897–1918',
'Minneapolis put its drinking water on this hill in 1897, in open basins that a filter plant joined in the early 1910s (the city\'s study gives both 1911 and 1913). The state health department describes a Minneapolis reservoir of 1897, roofed over in 1913 on 980 '
'columns. From 1917 to 1953 the works had its own little electric railway.',
look='Reservoirs, three gatehouses of 1897 and a long early filter building behind a fence, above the roofs of Columbia Heights.',
accn='4500 Reservoir Boulevard. A working water plant, closed to the public: look from the street outside the fence.',
links=[CTX,L('Minnesota Department of Health: the Minneapolis reservoirs','https://www.health.mn.gov/communities/environment/water/waterline/featurestories/mplsreservoir.html')],
conf='mixed',brick='?',stars='2'),

N('lincoln-funeral-car-site-columbia-heights','Where Lincoln\'s funeral car burned','Columbia Heights','mn','rail','gone',45.0357,-93.2545,'area','view','drive','','1911',
'The railroad car that carried Abraham Lincoln\'s body home to Springfield in 1865 ended here. Thomas Lowry, the streetcar owner, bought it about 1905 and kept it near his new '
'suburb. On March 18, 1911 a grass fire swept ten blocks and burned it. A metal fitting pulled from the ashes was kept.',
look='Ordinary streets and houses along 37th Avenue NE. No marker was found.',
accn='The car stood by 37th Avenue between Quincy and Jackson Streets. Public street, private houses.',
links=[L('Star Tribune: Lincoln\'s funeral car','https://www.startribune.com/lincoln-s-funeral-train-car-landed-in-minnesota-before-burning/360677331'),CTX],
brick='no',bcol='none',stars='1'),

N('odd-fellows-hall-east-hennepin','Odd Fellows Hall, East Hennepin','Minneapolis','mn','lodge','standing',44.988979,-93.25495,'exact','open','walk','','1880s–1891',
'The Odd Fellows of old St. Anthony met in a ballroom on the third floor of this building. Wikipedia\'s list gives 1891 and a co-owner the 1880s. The ground floor has '
'been a clothing store, an adult shop, a gay bar called Boom, a restaurant called Oddfellows and, since 2006, the Bulldog.',
look='Red brick and limestone at a street corner, with arched windows under keystones, scalloped brickwork and the three linked rings of the Odd Fellows cut in stone. '
'Inside are pressed tin ceilings 20 feet up and old wood trim.',
accn='401 East Hennepin Avenue. The ground floor is a bar and restaurant; the upstairs is offices.',hours='?',
links=[L('Star Tribune: old Odd Fellows lodges','https://www.startribune.com/old-odd-fellows-lodges-thrive-as-neighborhood-connectors/302168611'),W('List of Odd Fellows buildings')],
conf='mixed',brick='yes',bcol='red',stars='2'),

N('minot-masonic-temple','Old Masonic Temple','Minot','nd','lodge','standing',48.23503,-101.29344,'site','view','walk','','1907',
'Minot\'s Masons built this three-story hall on Main Street in 1907, with shops on the ground floor and the lodge above.',
look='A brown brick front with MASONIC TEMPLE in raised letters on a pressed metal cornice, over a top story lit by a row of alternating round and square windows with iron grilles. A shop front '
'of 1958 hides the old street floor. When it was surveyed in 1985 an old J. C. Penney sign was still painted on the north wall.',
accn='108 Main Street South. A private commercial building: look from the sidewalk.',
links=[L('National Register form, Minot Commercial Historic District (PDF)','https://npgallery.nps.gov/GetAsset/2425bded-519e-4d84-9e2f-7f7e7c5676b5')],
arch='Frost & Hosmer',archw='The 1985 survey form, from a rendering printed in the North Dakota Magazine in 1907.',
brick='no',bcol='dark',stars='2'),

N('bryant-masonic-lodge','Bryant Masonic Lodge','Bryant','sd','lodge','standing',44.59060,-97.46564,'area','view','walk','','1911',
'The Masons of this small prairie town built their hall in 1911. It went on the National Register in 2020 for its part in the town\'s social life, and as the only building in Bryant in the '
'Italian Renaissance style. The American Legion post has used it too.',
look='A lodge hall on the main street of a small town.',
accn='204 East Main Street. Look from the sidewalk; no page read gives open hours.',
links=[L('South Dakota Historical Society Foundation','https://www.sdhsf.org/news_events/news_articles.html/article/2020/04/28/four-more-state-properties-listed-on-national-register-of-historic-places')],
brick='?',stars='2'),
]

PIN_NOTES={
'windego-park-open-air-theater':'Esri satellite, bare trees: the curved tiers and the pit show plainly between Ferry Street and the river; pin on the tiers.',
'giddings-stone-house-anoka':'Esri satellite, bare trees: the ring of stone shows on an islet by the west bank; pin on it. The lot is mapped, about 100 m away across the river.',
'anoka-nya-stone-stove':'Esri satellite, bare trees: the pavilion or bandshell roof in Akin Riverside Park shows; the stove itself is too small to see.',
'lincoln-mill-rum-river-dam-anoka':'Esri satellite, bare trees: dam and falls show; pin at the marker on the walk beside City Hall, where the mill stood.',
'pease-printery-anoka':'Esri satellite, bare trees: pin on the one building at the river end of Harrison Street.',
'jackson-hotel-anoka':'Esri satellite, bare trees: pin on the south side of Jackson Street in a solid block; the building is told by its Register position.',
'kline-sanatarium-anoka':'Esri satellite, bare trees: pin on the large pale-roofed building by the Ferry Street curve.',
'ticknor-hill-anoka':'Esri satellite, bare trees: pin on the house at Third Avenue South.',
'shaw-hammons-house-anoka':'Esri satellite, bare trees: pin on the house on Fremont Street, half under trees.',
'anoka-post-office':'Esri satellite, bare trees: pin on the hipped roof at Main and Third.',
'downtown-anoka-after-the-fire':'Esri satellite, bare trees: pin on Main Street between First and Third Avenues.',
'oakwood-cemetery-anoka':'Esri satellite, bare trees: cemetery drives and trees show; pin on the cemetery as OpenStreetMap maps it.',
'anoka-champlin-bridge':'Esri satellite, bare trees: pin on the deck over the river.',
'ramsey-town-hall-district-28':'Esri satellite, bare trees: pin on the small building between two parking lots on Highway 47.',
'trott-brook-cemetery-ramsey':'Esri satellite, bare trees: a clearing among trees west of Highway 47; the stones cannot be made out. OpenStreetMap position.',
'itasca-village-townsite':'Esri satellite, bare trees: pin at the rest area building in Dayton Port Roadside Park, where the marker is.',
'porter-kelsey-house-andover':'Esri satellite, bare trees: pin on the house behind the pines.',
'leathers-house-st-francis':'Esri satellite, leaves on: roofs show through trees at the pin.',
'riverside-hotel-st-francis':'Esri satellite, leaves on: pin on the red-brown roof by the bridge.',
'swedish-lutheran-church-ham-lake':'Esri satellite, bare trees: the small church stands alone in its cemetery; pin on it.',
'carlos-avery-game-farm':'Esri satellite, leaves on: pin in the middle of the ring of green-roofed farm buildings.',
'st-joseph-old-church-lino-lakes':'Esri satellite, bare trees: pin on the small church with a many-sided end south of the cemetery.',
'st-genevieve-centerville':'Esri satellite, bare trees: pin on the long gabled church east of its parking lot.',
'coon-rapids-dam':'Esri satellite, bare trees: pin at the east end of the dam walk; the lot is about 100 m northeast.',
'riedel-farmhouse-fridley':'Esri satellite, bare trees: pin on the house in the park.',
'fridley-history-center':'Esri satellite, bare trees: pin on the hipped-roof building beside the lot, north of Mississippi Street.',
'heights-theater-columbia-heights':'Esri satellite, bare trees: pin on the long theater roof on Central Avenue.',
'murzyn-hall-columbia-heights':'Esri satellite, bare trees: pin on the hall on Mill Street.',
'minneapolis-filtration-plant-columbia-heights':'Esri satellite, bare trees: pin on the long red-roofed filter buildings beside the open reservoir.',
'lincoln-funeral-car-site-columbia-heights':'Esri satellite, bare trees: area only: pin on 37th Avenue between Quincy and Jackson Streets; nothing of the car or a marker.',
'odd-fellows-hall-east-hennepin':'Esri satellite, bare trees: pin on the corner building OpenStreetMap names Oddfellows Hall.',
'minot-masonic-temple':'Esri satellite: pin on the west-side building set back from its neighbors, as the survey form describes, on lots 5 and 6. Which roof it is was judged from the form, not read from a sign.',
'bryant-masonic-lodge':'Esri satellite, leaves on: area only. The street address falls at the west end of the 200 block of East Main; which building it is could not be told.',
}
