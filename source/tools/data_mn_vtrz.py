#!/usr/bin/env python3
# Sibley County, Minnesota (Henderson, Gaylord, Gibbon, Arlington, Jessenland), with a few places just over the county line and
# three that settle leads elsewhere in the state, batch mn_vtrz, December 27, 2026. Sources: National Register records and
# forms from the Park Service, the Historical Marker Database, the Sibley County Historical Society, the Ney Nature Center,
# the Minnesota Historical Society, Minnesota's Legacy grant records, Courthouses.co, Wikipedia and local pages. Every pin was
# looked at on Esri satellite pictures.
from data_b import N

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
def LG(n,t): return L(t,'https://www.legacy.mn.gov/node/%d'%n)

BATCH={'key':'mn_vtrz','label':'Minnesota: Sibley County','added':'2026-12-27 09:37'}

PLACES=[
N('st-thomas-church-jessenland-mn','Church of St. Thomas','Jessenland','mn','worship','standing',44.59893,-93.90018,'exact','view','drive','','1870',
'A white wooden church on the Minnesota River road, built in 1870 by Irish farmers. Jessenland was settled in 1852 and the National Register form '
'calls it the first Irish farming settlement in Minnesota. The cornerstone was laid in May 1870, a storm struck late that summer, and '
'more than 300 people of the place finished the building in time for Mass on All Saints’ Day. The Diocese of New Ulm closed it in 2023 and sold it to a '
'local group, the Friends of Jessenland.',
look='A frame church of 36 by 85 feet, seven windows long, on hewn and pegged oak timbers. The tower and spire are round, which is unusual, with a round stained '
'glass window over the door. A storm in 1920 cost it the first spire. It was put back in 1971, and the old cross stands by the entrance. The 1878 rectory is beside it, and the hillside cemetery has a '
'stone from 1856.',
hook='A round tower and spire, on a church the whole parish turned out to finish.',
accn='At 31624 Scenic Byway Road (County Road 6), about five miles north of Henderson. It is now the Jessenland Historical and Cultural Center, open for events such as an Irish '
'festival at the end of August. No regular visiting hours were found. The cemetery still belongs to the diocese.',
th=[44.59909,-93.89988],thn='Gravel lot beside the church',
links=[REC('88003085'),FORM('26e68e9b-ce1d-48cc-94f7-e41ba97cddae'),L('Friends of Jessenland: history','https://jessenland.org/legacy'),
L('Wikipedia','https://en.wikipedia.org/wiki/Church_of_St._Thomas_(Jessenland_Township,_Minnesota)')],
brick='no',stars='3'),

N('gaylord-city-park-pavilion-mn','Lakeside Pavilion and bandshell, Gaylord City Park','Gaylord','mn','amuse','standing',44.56027,-94.22124,'exact','public','walk','','1916–1945',
'A dance hall in the oaks beside Lake Titlow, put up for the Gaylord Comet Band in 1916. The band ran dances here, and from 1938 to 1941 a corn festival '
'dressed the whole building up as a corn palace. It later became a roller rink. The city bought the park land in 1897, and its Fourth of July picnics had balloon ascents. '
'A restoration paid for in part by a state grant of $262,774 was still listed as in progress when it was last looked up.',
look='A square wooden pavilion, 80 feet on a side, with a raised middle and a wide hipped roof. The sides are screened, with shutters inside that swing upward. About 80 feet east is the '
'1940 bandshell, on a stone base with a bell-shaped roof and scrollwork posts. Near them are a small bridge built by the WPA in 1940 and a fieldstone fireplace of 1945, where darker '
'stones draw the outline of a rifle in thanks to the veterans of World War II.',
hook='A 1916 dance pavilion that was once covered in corn, with a rifle outlined in stones nearby.',
accn='City park on the south shore of Lake Titlow, at Veterans Drive and Park Street. Free to walk. Whether the pavilion itself is open was not found.',
links=[REC('11001085'),FORM('9b93457b-de00-48f0-8876-c51b0ef24e0b'),LG(10025213,'Minnesota Legacy grant: pavilion restoration')],
builder='Charles Guetschoff; J. A. Kuehner',archw='The National Register form names Charles Guetschoff as contractor for the pavilion and J. A. Kuehner for the bandshell',brick='no',stars='3'),

N('gibbon-village-hall-mn','Gibbon Village Hall','Gibbon','mn','gov','standing',44.53446,-94.52629,'exact','view','drive','','1895',
'A small town’s hall dressed as a castle. Gibbon built it in 1895 for $7,500 and dedicated it on November 29 of that year. The fire engine and the jail were in the basement, '
'a hall with a stage was on the first floor and the village offices were above. It has stood empty since the middle of the 1970s. A page about the town says it is going through a long restoration.',
look='Two stories of brick on a high basement of Morton granite, the swirled stone quarried up the valley. The corner tower has sloping, buttressed walls, a big round arch for a door, an open belfry and an eight-sided spire. '
'The top of the main walls is notched like a fort. A carved stone with the name and date is above the second floor window of the tower. The steep front steps are gone.',
hook='Fire hall, jail, theater and town offices, all inside one little brick castle.',
accn='At First Avenue and 12th Street in the middle of Gibbon. It belonged to the city when it was listed. Look from the sidewalk. No source gives visiting hours.',
links=[REC('82003036'),FORM('4439ef26-ba23-48ff-8a3b-f6a5b09e47ad'),L('Wikipedia','https://en.wikipedia.org/wiki/Gibbon_Village_Hall'),L('Lakes n Woods: Gibbon','https://lakesnwoods.com/Gibbon.htm')],
arch='Charles E. Webster',archw='A 2017 note added to the National Register form names him, a local architect and inventor, from the council minutes in the Gibbon Gazette of July 5, 1895',brick='?',stars='3'),

N('henderson-commercial-district-mn','Henderson Main Street','Henderson','mn','town','standing',44.52826,-93.90701,'site','public','walk','','1874–c.1905',
'A river town’s main street, built almost all from one brickyard. Joseph R. Brown founded Henderson in 1852, and in 1856 more than 50 tons of freight went from its landing overland to Fort Ridgely. '
'The National Register counts twelve buildings here from 1874 to about 1905, and says they are of red brick from the Henderson yard.',
look='Look for H. Poehler and Co. 1877 on the parapet at 526 Main, and J. Gerkan 1893 on a stone at 500, where the iron posts came from the Mankato ironworks. The Brahs Building at 503 had an opera house upstairs. '
'The oldest are the Charles Keller store at 422 and the Sibley County Bank at 501, both from 1874.',
hook='Twelve old storefronts, all from the same local red brick.',
accn='Public street, on Main between Fifth and Sixth. The buildings are private shops, homes and offices.',
links=[REC('88002834'),FORM('f659860c-8d89-4933-b323-9a92743ae497')],brick='yes',bcol='red',stars='3'),

N('august-poehler-house-henderson-mn','August F. Poehler House (Sibley County Historical Museum)','Henderson','mn','mansion','standing',44.52807,-93.91034,'exact','open','drive','','1884',
'The brick house of a Henderson merchant, now the county museum. George Pass of Mankato designed it, and the National Register form gives its cost as $39,000. The historical society says it was begun in the summer of 1884 and '
'that the Poehlers moved in during June 1885, while the form dates it 1883 to 1884. The society bought it in 1948 and opened it on Memorial Day 1949.',
look='A Queen Anne house with tall fluted chimneys, a checkerboard band under the eaves and a slate roof. Inside are a fireplace of Italian tile, floors of maple and walnut from the Big Woods, stencils that were found '
'under the wallpaper, a country post office desk and an early x-ray machine. A log cabin in the yard was built about 1858 by Christian Didra, an immigrant from Germany.',
hook='Fluted chimneys and a checkerboard frieze, with an 1858 log cabin in the yard.',
accn='At 700 Main Street (Highway 19). Free-will admission.',
hours='Sundays 2 to 5 p.m., Memorial Day weekend through October; office Thursdays 9 a.m. to 3 p.m.',
th=[44.52773,-93.91046],thn='Lot in front of the museum',
links=[REC('82003037'),FORM('5710110e-26ad-4eb3-9260-24346893e362'),L('Sibley County Historical Society','https://sibleycountyhistoricalsociety.com/museum-home-page'),
L('The Poehler family and how the museum began','https://sibleycountyhistoricalsociety.com/the-poehler-family-and-museum-found'),HM(74022,'Didra log cabin')],
conf='mixed',arch='George Pass',archw='Named as architect by the National Register form',brick='?',stars='3'),

N('sibley-county-jail-gaylord-mn','Sibley County Sheriff’s Residence and Jail','Gaylord','mn','jail','standing',44.55644,-94.22020,'exact','view','drive','','1916',
'The sheriff’s house and the county jail in one building, put up in 1916 on the corner of the new courthouse square. While the courthouse beside it is formal and classical, this one looks like it wandered in from California. '
'Burner and Macomber of Minneapolis designed both.',
look='Two stories of light gold brick under a hipped roof of red tile, in the Spanish Colonial Revival style. Half circles of brickwork with diamonds in them sit over the windows. The bars are still on the second floor at the back. '
'A later wing joins it to the courthouse side.',
hook='A red-tiled Spanish jail on the Minnesota prairie.',
accn='County offices on the courthouse block, at Harrison Street and Park Avenue. Look from the sidewalk.',
links=[REC('88003071'),FORM('fdd9d2d5-8237-4cab-85ed-11fc48c46fb1')],
arch='Burner and Macomber',builder='Olson and Johnson',archw='Both named by the National Register form',brick='no',bcol='buff',stars='2',
apart='sibley-county-courthouse-gaylord-mn: a separate building of its own design on the northeast corner of the same block'),

N('st-judes-episcopal-henderson-mn','St. Jude’s Episcopal Church (Henderson Public Library)','Henderson','mn','worship','standing',44.52736,-93.90798,'exact','open','drive','','1873',
'A little church that has been the town library since the 1960s. Episcopal services began in Henderson on February 26, 1856, and Bishop Whipple consecrated this building on July 31, 1873. The property went to the city in 1965 to be used as the public library, and the city still gives this address for it.',
look='A marker on the building tells its story. A look at the inside means a visit to the library.',
hook='Borrow a book in a church a pioneer bishop blessed in 1873.',
accn='At 110 South Sixth Street, a block off Main.',
hours='Monday to Wednesday 9 to noon and 2 to 6; Thursday 9 to noon; Friday 9 to noon and 2 to 7; Saturday 9 to noon',
links=[HM(68178,'St. Jude’s Episcopal Church'),L('City of Henderson: library','https://hendersonmn.gov/library')],brick='?',stars='2'),

N('joseph-r-brown-monument-henderson-mn','Joseph R. Brown State Monument','Henderson','mn','curio','standing',44.52710,-93.91389,'site','public','walk','','1910',
'The monument to the man who founded Henderson. Joseph R. Brown came to Minnesota as a drummer boy with the soldiers sent to build Fort Snelling, and was later a fur trader, newspaper man, politician and agent to the Dakota. '
'He died in New York City in November 1870 on a trip to promote a steam wagon he had invented. The state put up the monument in 1910.',
look='The stone reads Joseph R. Brown, Pioneer, Statesman, Soldier, 1805 to 1870, Founder of Henderson. It stands in the trees of the small Brown Cemetery on the bluff.',
hook='A state monument to a drummer boy who later invented a steam wagon.',
accn='In Brown Cemetery, off Fort Road about a third of a mile west of Main Street. The owner and hours were not found, so go in daylight.',
links=[HM(71162,'Joseph R. Brown State Monument'),FORM('3bb30359-ba51-441d-ad59-728a1e26d91a','National Register form on Brown and his house (PDF)')],brick='no',stars='1'),

N('sibley-fair-judges-stand-arlington-mn','Judges’ stand, Sibley County Fairgrounds','Arlington','mn','amuse','standing',44.61110,-94.08980,'area','view','walk','','late 1800s',
'The six-sided stand where judges watched the horse races at the Sibley County Fair. A state grant record dates it to the late 1800s and calls it the last relic of the old fairgrounds. It paid for a first round of repairs in 2013. The fair came to Arlington for good in the 1880s, and '
'a park association gave it a permanent ground in 1900.',
look='A two-story hexagon with a large door on each side that lifts up.',
hook='A tiny six-sided tower from the days of horse racing at the fair.',
accn='On the county fairgrounds at 801 West Chandler Street, which belong to the Sibley County Agricultural Association. The pin is on the grounds and not on the stand. Fair week is the sure time to walk in.',
links=[LG(21693,'Minnesota Legacy grant: judges’ stand'),L('City of Arlington: history','https://arlingtonmn.gov/history')],brick='?',stars='2'),

N('st-john-assumption-faxon-mn','Church of St. John-Assumption','Faxon Township','mn','worship','standing',44.66751,-93.79915,'exact','view','drive','','c.1870',
'A country church with nothing round it but fields, known as St. John’s in the cornfield. A writer who described it in 2011 says it was built around 1870 and still had Sunday Mass then. The Diocese of New Ulm lists it as a parish church of the group that includes Henderson and Green Isle.',
look='A long church with a steeple on the road side, a hall behind it and a row of evergreens at its back. In summer the corn comes up close.',
hook='St. John’s in the cornfield.',
accn='On 200th Street in the northeast corner of the county, about four miles northwest of Belle Plaine. The diocese gives the number as 26523, another church list as 26623. No current Mass times were found.',
links=[L('Diocese of New Ulm: Faxon Township','https://www.dnu.org/faxontownship'),L('Minnesota Prairie Roots, 2011','https://mnprairieroots.com/2011/03/27/a-glorious-sunset-at-st-john-the-baptist-church/'),
L('Minnesota Prairie Roots: Sibley County','https://mnprairieroots.com/tag/sibley-county/')],brick='?',stars='2'),

N('minnesota-river-bridge-1923-le-sueur','Beams of the 1923 Minnesota River bridge','Le Sueur','mn','bridge','traces',44.46259,-93.91814,'site','public','drive','','1923–1984',
'Steel from the bridge that carried the road over the Minnesota River here from 1923 to 1984. It had itself replaced a first bridge, opened in 1894. When the present one was built, some of the old truss beams were kept on the bank with a plaque.',
look='Steel beams with a plaque, in the trees beside the new bridge.',
hook='A bit of the old truss bridge, kept beside the new one.',
accn='In the riverside park on the Sibley County bank, across the water from Le Sueur.',
links=[HM(68768,'1923 Minnesota River Bridge')],brick='no',stars='1'),

N('joseph-r-brown-house-ruins-sacred-heart','Joseph R. Brown House ruins (Farther and Gay Castle)','Sacred Heart','mn','mansion','ruins',44.69652,-95.32277,'exact','public','drive','','1861–1862',
'The granite walls of a frontier mansion that stood for one year. Joseph R. Brown, trader and former agent to the Dakota, had this house of nineteen rooms built in 1861 for his wife, Susan, and their twelve children, with chandeliers, a piano and a billiard table. '
'It was burned in August 1862, as the U.S.-Dakota War began. The family fled on August 19 and was stopped, and Susan Brown, who had Sisseton Dakota relatives, stood up on a wagon and talked for the lives of the party. The National Register form calls it the earliest house in Minnesota known to be built of quarried granite.',
look='Four walls of pinkish granite, about 47 by 27 feet, cut into the slope below the bluff with a wide view of the valley. The back wall stood about 12 feet high when it was measured in the 1980s, the front only 3. Farmers carried off much of the stone, and the state steadied the rest in 1939 with new granite, laying '
'a row of bricks to show where the inside walls had been.',
hook='Nineteen rooms of pink granite that lasted one year.',
accn='A small state wayside in Renville County, open to the public, on the north side of County Road 15 (145th Street) just west of 180th Street, south of Sacred Heart.',
links=[REC('86002838'),FORM('3bb30359-ba51-441d-ad59-728a1e26d91a'),HM(69451,'Farther and Gay Castle'),HM(226523,'The Joseph R. Brown House ruins')],
builder='Leopold Wohler',archw='The National Register form says a crew under his direction built it',brick='some',stars='4'),

N('hooper-bowler-hillstrom-house-belle-plaine','Hooper-Bowler-Hillstrom House and its two-story outhouse','Belle Plaine','mn','house','standing',44.62658,-93.76558,'exact','open','drive','','c.1871; late 1880s',
'A plain white house with an outhouse of two stories, reached from the bedrooms by a covered bridge three feet long. Commodore S. A. Hooper built the house about 1871. Samuel Bowler, a banker with a big family, added the back wing and the outhouse in the late 1880s. The historical society bought it in 1975.',
look='The outhouse has two seats below and three above. What fell from the upper floor went down behind a false wall. A television report in 2023 said only three of its kind are left in the country. The house is a cube with narrow windows and a long porch, and there is a brick smokehouse and a carriage house museum.',
hook='Five seats, two floors and a skyway: the outhouse to end all outhouses.',
accn='In Court Square Park, at Court and Cedar Streets, in Scott County. The city owns it and the Belle Plaine Historical Society runs it.',
hours='Sundays 1 to 4 p.m., Memorial Day weekend through Labor Day; other times by appointment',
th=[44.62642,-93.76524],thn='Lot on North Cedar Street beside the house',
links=[REC('80002160'),FORM('5bda5d21-0198-4a72-943f-16efa1a1d16f'),L('Explore Minnesota: hours','https://exploreminnesota.com/profile/hooper-bowler-hillstrom-house-2-story-outhouse/2403'),
L('WCCO, 2023','https://www.cbsnews.com/minnesota/news/belle-plaine-is-home-to-a-rare-and-historic-2-story-outhouse/'),L('Wikipedia','https://en.wikipedia.org/wiki/Hooper%E2%80%93Bowler%E2%80%93Hillstrom_House')],
brick='no',stars='4'),

N('transfiguration-church-belle-plaine-mn','Episcopal Church of the Transfiguration','Belle Plaine','mn','worship','standing',44.62460,-93.76347,'exact','view','drive','','1869',
'A small white church of 1869 whose entrance is an open wooden frame instead of a wall. It cost $3,500. The National Register form singles out its stick style and says nobody knows where the design came from. The congregation left after World War II and the city later bought the building.',
look='White clapboard with a very steep roof and three pointed windows in each end. The porch at the side is a tower of bare sticks with a little bell turret on top. The cemetery is behind.',
hook='An entrance tower made of open timber sticks.',
accn='On North Walnut Street near Church Street, in Scott County. City property when it was listed. No visiting hours were found.',
links=[REC('80002159'),FORM('601380a2-d52d-48ac-af1a-f0dcdf604a37')],brick='no',stars='3'),

N('west-union-lutheran-carver-mn','West Union Lutheran Church','West Union','mn','worship','standing',44.71634,-93.76934,'exact','view','drive','','1868',
'The church of one of the first Swedish settlements in Carver County, begun in 1853. The wooden church went up in 1868, the steeple and bell came in 1871 and the rounded east end in 1878. In 1905 the congregation built a hall for its young people next door.',
look='A white church with flat wooden strips at the corners, on a cut stone foundation. Its pointed windows date from the 1920s and replaced round-topped ones. The 1905 Luther League Hall has walls and a ceiling of pressed tin inside, and there is a six-sided shed by the cemetery.',
hook='Swedish church, tin-lined hall and a six-sided shed, out in the woods.',
accn='On County Highway 50 in Hancock Township, Carver County, about six miles north of Belle Plaine. A working parish when it was listed, and it owns the grounds. No service times were read.',
links=[REC('80001987'),FORM('85602d89-1fb0-45bc-8551-083e3614af0f')],brick='no',stars='2'),

N('norseland-general-store-mn','Norseland General Store','Norseland','mn','shop','standing',44.41198,-94.11557,'exact','view','drive','','c.1900',
'A crossroads store that was built around the older store inside it. John Burke, an Irishman, opened the first one here: 1868 by the National Register form, 1858 by a local history. His son Henry had the present front put up about 1900, with dry goods upstairs and a hand elevator to bring them up. Burke and then Swenson families kept it going until 2006.',
look='A two-story wooden front with patterned shingles, a false gable and metal finials, and a row of round bull’s-eye windows between ordinary ones. The one-story wing on the east sold and mended buggies and was later a Ford dealer.',
hook='Bull’s-eye windows on a country store that swallowed its older self.',
accn='On Highway 22 in Nicollet County, northwest of St. Peter. The store is closed and the building is private. Look from the road.',
links=[REC('83000918'),FORM('b3c437c2-4be3-428d-8b03-e5d04f582d6d'),L('Forgotten Minnesota','https://www.forgottenminnesota.com/?p=187'),HM(73868,'Norseland')],
conf='mixed',brick='no',stars='3'),

N('salem-evangelical-church-tyrone-mn','German Evangelical Salem Church','Tyrone Township','mn','worship','standing',44.48554,-93.78847,'exact','view','drive','','1870',
'A one-room church built in 1870 by German farmers, set beside its cemetery with fields all round. The National Register form says it is unusual as an early country church in the Greek Revival style. A Labor Day service has been held here every year since 1976, by the form.',
look='White clapboard, three square windows to a side, and a small door framed like a temple. A plaque on the front gives the name and date.',
hook='A tiny white church that opens for Labor Day.',
accn='On County Road 156, about six miles east of Le Sueur, in Le Sueur County. It was kept by Zion United Church of Christ in Le Sueur when it was listed.',
links=[REC('82004696'),FORM('49dda0bc-c5a9-45fe-b6aa-f5239221b947')],brick='no',stars='2'),

N('mayo-house-le-sueur-mn','Dr. William W. Mayo House','Le Sueur','mn','house','standing',44.46216,-93.91517,'exact','open','drive','','1859',
'The small house where the family behind the Mayo Clinic started out. Dr. William W. Mayo built it himself in 1859 and saw patients in a little room upstairs. During the U.S.-Dakota War of 1862 he went to New Ulm to treat the wounded, while his wife, Louise, took eleven refugee families into the house and barn. The Mayos left for Rochester in 1864. '
'The Cosgroves, who later ran the Green Giant company, lived here after them.',
look='A wooden Gothic cottage on a basement of local stone, with hand-hewn timbers under the first floor. Guides in costume lead the tours.',
hook='The first Mayo doctor’s office was one small room upstairs.',
accn='At 118 North Main Street, in Le Sueur County. Adults $6. The Ney Nature Center runs it for the Minnesota Historical Society.',
hours='Tours Saturdays 10 a.m. to 4 p.m. and Sundays 1 to 4 p.m., late May to early September (May 29 to September 5 in 2027); a few December tours',
links=[REC('69000074'),FORM('efee8f26-9258-4687-a3f5-fbe0cfee13fb'),L('Ney Nature Center: Mayo House tours','https://neycenter.org/mayohouse'),L('Minnesota Historical Society','https://www.mnhs.org/mayohouse/learn')],
builder='William W. Mayo',archw='The Minnesota Historical Society says he built the house by hand',brick='no',stars='3'),

N('ney-farm-oxcart-trail-henderson-mn','Ney farm and the oxcart road','Henderson','mn','farm','standing',44.53448,-93.88281,'site','public','walk','','1850s',
'A pioneer farm kept by one family from the 1850s to 2002, with an oxcart and stagecoach road running through it. Wilhelm and Sophia Ney’s log house, built about 1854 to 1856, was later turned into a horse barn. The road past it was first a Native American footpath, then part of the oxcart trails to the Red River, and drops down a steep hill to the lost village of East Henderson.',
look='The log house is of hewn maple and basswood, 24 by 32 feet, with one log 22 inches wide. Barns painted red, a brick farmhouse and a summer kitchen stand near it. West of the barn, seen from the Stagecoach Trail, are bits of brick thought to be from a stagecoach stop.',
hook='A log house in disguise as a barn, on a road for oxcarts.',
accn='Part of the Ney Nature Center, 28238 Nature Center Lane, over the river from Henderson in Le Sueur County. The land is a county park, open from sunup to sundown. Look at the buildings from outside.',
links=[L('Ney Nature Center: farms and buildings','https://neycenter.org/?p=374'),L('Ney Nature Center: oxcart trail','https://neycenter.org/?p=381'),L('Ney Nature Center: visiting','https://neycenter.org/?p=24')],
brick='?',stars='2'),

N('hebeisen-hardware-store-hamburg-mn','Jacob Hebeisen Hardware Store','Hamburg','mn','shop','standing',44.73302,-93.96733,'exact','view','drive','','1906–1907',
'The biggest building on the main street of a very small town. Jacob Hebeisen built it in 1906 and 1907 for a hardware business he had begun in 1889. A farmers’ cooperative took it over in 1919 and traded here for more than fifty years.',
look='Two stories of locally fired brick on a foundation of Kasota stone, 40 by 60 feet, with bands of raised brick and a patterned frieze. The door is set across the corner behind an iron column. The big shop windows had been filled in by 1978.',
hook='Fancy brickwork from a kiln down the road.',
accn='At Railroad and Maria Streets, in Carver County. Private. Look from the street. Its present use was not found.',
links=[REC('80001975'),FORM('f7e3a492-3d68-4f17-a0ad-7103f40b431f')],brick='?',stars='2'),

N('lyon-county-courthouse-marshall-mn','Lyon County Courthouse','Marshall','mn','gov','standing',44.45037,-95.79424,'site','view','drive','','1891–1892',
'A courthouse that burned a week after it was finished and was built over again within the year. Fred Thayer designed it and J. D. Carroll was the contractor. It is still the county courthouse, though its tower is gone and additions of 1939, 1975 and 2016 crowd round it.',
look='Three stories of red brick in a Victorian Romanesque style, facing north, now one block in a cluster of newer flat-roofed ones.',
hook='Finished, burned a week later, and rebuilt.',
accn='At 607 West Main Street. A working courthouse. Look from the street, or go in during office hours, which were not found.',
links=[L('Courthouses.co: Lyon County','https://courthouses.co/us-states/m/minnesota/lyon-county/')],
arch='Fred Thayer',builder='J. D. Carroll',archw='Both named by Courthouses.co',brick='yes',bcol='red',stars='2'),

N('wadena-courthouse-cupola-mn','Cupola of the old Wadena County Courthouse','Wadena','mn','curio','standing',46.44767,-95.13254,'site','public','drive','','1886',
'The top of a courthouse with no courthouse under it. Wadena’s courthouse of 1886 was pulled down about 1970 and its cupola was saved. Courthouses.co puts it on the grounds of the county historical society, while the Minnesota courts’ own history says the county fairgrounds.',
look='The tower top stands on the grass beside the museum driveway.',
hook='A courthouse tower, minus the courthouse.',
accn='Beside the Wadena County Historical Society museum at 603 North Jefferson Street. The society’s museum is open Tuesday to Thursday, 10 a.m. to 3 p.m. The tower can be seen from the drive.',
links=[L('Courthouses.co: Wadena County','https://courthouses.co/us-states/m/minnesota/wadena-county/'),L('Wadena County Historical Society','https://wadenacountyhistory.org')],
conf='mixed',brick='no',stars='2'),
]

PIN_NOTES={
'st-thomas-church-jessenland-mn':'On the church roof, whose round tower throws a long shadow on the satellite picture.',
'gaylord-city-park-pavilion-mn':'On the hipped roof in the oaks, seen on the satellite picture.',
'gibbon-village-hall-mn':'On the building at the street corner, whose spire throws a pointed shadow on the satellite picture.',
'henderson-commercial-district-mn':'The National Register point, on Main Street near Fifth.',
'august-poehler-house-henderson-mn':'On the house at the street address, seen on the satellite picture.',
'sibley-county-jail-gaylord-mn':'On the red tile roof at the northeast corner of the courthouse block.',
'st-judes-episcopal-henderson-mn':'On the roof at the street address, beside the marker’s position.',
'joseph-r-brown-monument-henderson-mn':'The Historical Marker Database position. Trees hide the stone on the satellite picture.',
'sibley-fair-judges-stand-arlington-mn':'On the fairgrounds, at the street address. The stand could not be told apart from other small roofs.',
'st-john-assumption-faxon-mn':'On the church roof at the street address, beside the steeple’s shadow.',
'minnesota-river-bridge-1923-le-sueur':'The Historical Marker Database position. Trees hide the steel on the satellite picture.',
'joseph-r-brown-house-ruins-sacred-heart':'On the rectangle of stone walls, plain on the satellite picture.',
'hooper-bowler-hillstrom-house-belle-plaine':'On the house in the middle of the park block, half hidden by trees.',
'transfiguration-church-belle-plaine-mn':'On the church roof, seen on the satellite picture.',
'west-union-lutheran-carver-mn':'On the church, whose steeple shadow falls across the cemetery.',
'norseland-general-store-mn':'On the front part of the long building beside the highway.',
'salem-evangelical-church-tyrone-mn':'On the small roof beside the cemetery, moved a little from the National Register point.',
'mayo-house-le-sueur-mn':'On the house at the street address, in its small lawn.',
'ney-farm-oxcart-trail-henderson-mn':'In the cluster of farm buildings south of the nature center.',
'hebeisen-hardware-store-hamburg-mn':'On the large flat roof at the street corner, about the size the form gives.',
'lyon-county-courthouse-marshall-mn':'From the street address. The old building is one roof in a joined cluster and was not told apart for certain.',
'wadena-courthouse-cupola-mn':'On what looks like a small tower with a long shadow beside the museum drive, at the address Courthouses.co gives.',
}
