#!/usr/bin/env python3
# Gillespie County, Texas (Fredericksburg, Luckenbach, Stonewall and the country round them), batch tx_vfcz, December 27,
# 2026, with seven places in other Texas counties that were waiting as leads. Sources: SAH Archipedia, the Texas Historical
# Commission's marker records and National Register forms, the National Register records, the Gillespie County Historical
# Society's Pioneer Museum pages, the Friends of Gillespie County Country Schools, Texas Parks and Wildlife, the National
# Park Service, the National Museum of the Pacific War, Texas Highways, Texas Escapes, Austin PBS and Wikipedia.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def SAH(n): return L('SAH Archipedia','https://sah-archipedia.org/buildings/TX-01-'+n)
def NODE(n): return L('SAH Archipedia','https://sah-archipedia.org/node/%d'%n)
def UVA(n): return L('SAH Archipedia, Buildings of Texas','https://archipediavm.upress.virginia.edu/buildings/'+n)
def THC(n): return L('Texas Historical Commission marker record','https://atlas.thc.texas.gov/Details/%d'%n)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def TE(p,t='Texas Escapes, Michael Barr'): return L(t,'https://www.texasescapes.com/'+p)
def SCH(p,t='Friends of Gillespie County Country Schools'): return L(t,'https://historicschools.org/'+p)

ARCHW=W('Architecture of Fredericksburg, Texas')
WALK=L('City walking tour (PDF)','https://assets.simpleviewinc.com/simpleview/image/upload/v1/clients/fredericksburgtx/FCVB_Walking_Tour_April_2021_WEB_2e1cbfd3-1afc-407f-8443-2ad46d382e03.pdf')
PM=L('Pioneer Museum: plan your visit','https://www.pioneermuseum.org/plan-your-visit')
SCHOOLACC='The grounds are open. When the building is locked you can look in at the windows; the Friends of Gillespie County Country Schools arrange tours by appointment.'

BATCH={'key':'tx_vfcz','label':'Texas: Gillespie County','added':'2026-12-27 04:03'}

PLACES=[
# ---------------------------------------------------------------- Fredericksburg
N('fredericksburg-historic-district-tx','Fredericksburg historic district','Fredericksburg','tx','town','standing',30.27530,-98.87330,'site','public','walk','','1846',
'German settlers under John Meusebach laid this town out on a tract of 10,000 acres. Its Main '
'Street is still very wide. Most accounts give 1846, though SAH Archipedia says 1845. They built first in logs and in '
'fachwerk, a timber frame filled in with stone, and then in the local limestone.',
look='Along Main Street: the corner tower of the old bank at 120 East, the stucco elephant at 242 East, the Schandua Building of 1897 at '
'205 East, the Keidel hospital building of 1883 at 258 East, the vaulted stone Domino Parlor at 222 East and the Schwarz Building of 1907 at '
'216 West. In the side streets: the Pape log cabin of 1846 at 213 West Creek, the timber-framed Kuenemann house at 413 West Creek, '
'the Tatsch house of 1856 at 210 North Bowie with a fireplace about 13 feet wide, and Holy Ghost Lutheran Church of 1888 to 1893 at 113 East San Antonio. Some '
'fronts are of concrete block cast in town by the Basse brothers from 1912.',
accn='See it from the public sidewalks. The buildings are shops, guesthouses, churches and private homes; the log cabin and most of the old houses are private.',
links=[L('SAH Archipedia essay on Fredericksburg','https://sah-archipedia.org/essays/TX-01-0002-0003-0006'),NR('70000749'),WALK,ARCHW],
brick='?',stars='3',
apart='old-gillespie-county-courthouse-fredericksburg-tx: one building inside the district; gillespie-county-courthouse-fredericksburg-tx: one building inside the district'),

N('vereins-kirche-fredericksburg-tx','Vereins Kirche','Fredericksburg','tx','civic','standing',30.27627,-98.87262,'exact','open','walk','','1847, 1935',
'An eight-sided building with an eight-sided roof, nicknamed the Kaffeemühle, or Coffee Mill. The first one went up in 1847 in the middle of Main Street and '
'served as church, school, town hall and fort until it was pulled down in 1896 or 1897. This copy was built of stone on the '
'market square beside the street, with relief labor, and finished in 1935 (some accounts say 1936).',
look='Two cornerstones, laid together on January 6, 1934: a new one of red granite and the original of 1847, which had turned up in a '
'barnyard doing duty as a watering trough for chickens. The first building was timber-framed with 18-foot sides; this one is solid stone. It holds a small museum.',
accn='Museum on Marktplatz, run by the Gillespie County Historical Society; there is a charge. The square is open ground.',
links=[SAH('NB37'),TE('MichaelBarr/Vereins-Kirche-Symbol-of-Fredericksburg.htm'),PM,ARCHW],
brick='no',hours='Mon–Sat 10–5',arch='Lee Kiehne',archw='SAH Archipedia, for the replica of the 1930s',stars='3'),

N('pioneer-museum-fredericksburg-tx','Pioneer Museum and the Kammlah house','Fredericksburg','tx','house','standing',30.27842,-98.87745,'exact','open','walk','','1849–1910',
'The Kammlah family built the first four rooms of this house in 1849 and ran a store in front from 1875 to 1924. The county historical society '
'has gathered other small buildings round it on three and a half acres, so a whole street of early Fredericksburg can be walked through in one stop.',
look='In the Kammlah house, stone floors and plaster laid over woven twigs. On the grounds: the Fassel-Roeder house of 1876, which was a butcher shop, '
'the Weber Sunday house of 1904, the Walton-Smith log cabin of the 1880s, the White Oak School of the 1920s, a bathhouse of 1910, '
'a smokehouse and a barn. The Sunday house, cabin and school were moved here.',
accn='Museum of the Gillespie County Historical Society, 325 West Main Street; there is a charge.',
links=[PM,L('Visit Fredericksburg: Pioneer Museum','https://www.visitfredericksburgtx.com/things-to-do/museums-history/pioneer-museum/'),ARCHW],
brick='?',hours='Mon–Sat 10–5',stars='3'),

N('old-gillespie-county-jail-fredericksburg-tx','Old Gillespie County Jail','Fredericksburg','tx','jail','standing',30.27450,-98.87439,'exact','open','walk','','1885',
'The jail before this one burned in 1885 and a prisoner died in it. C. F. Priess and Brothers finished this replacement in December of the same year for about $10,000. '
'It held prisoners until August 1939, and several of them sawed their way out in the 1920s and 1930s.',
look='Two stories of rock-faced limestone with buttresses. The jailer lived below; the steel-clad cells, one of them for maximum security, are upstairs. A '
'five-foot wall topped with broken glass once ran round the yard.',
accn='Shown by the Gillespie County Historical Society one day a month, for a small charge; other days look from the street. 117 West San Antonio Street.',
links=[L('Pioneer Museum: historic jail','https://www.pioneermuseum.org/historic-jail'),SAH('NB47'),TE('MichaelBarr/In-and-Out-of-Old-Gillespie-County-Jail.htm'),ARCHW],
brick='no',hours='First Saturday of the month 10–3',builder='C. F. Priess and Brothers',archw='SAH Archipedia and Wikipedia name them as the builders',stars='3',
apart='gillespie-county-courthouse-fredericksburg-tx: the courthouse is a separate building on the square'),

N('white-elephant-saloon-fredericksburg-tx','White Elephant Saloon','Fredericksburg','tx','shop','standing',30.27325,-98.86946,'site','view','walk','','1888',
'John W. Kleck put this limestone front up in 1888 as a saloon for gentlemen, and it poured drinks until Prohibition. SAH Archipedia '
'calls it one of the notable nineteenth-century storefronts in Texas.',
look='Look up: a white elephant in high relief stands in the parapet, under rich iron cresting. The wooden gallery over the sidewalk was taken off in 1938.',
accn='Private business building at 242 East Main Street (Wikipedia says 246). See the front from the sidewalk.',
links=[SAH('NB41'),TE('MichaelBarr/White-Elephant-Saloon.htm'),ARCHW],
brick='no',stars='3'),

N('bank-of-fredericksburg-tx','Bank of Fredericksburg','Fredericksburg','tx','bank','standing',30.27478,-98.87137,'exact','view','walk','','1898',
'Alfred Giles designed this building for the banker Temple D. Smith, who later pushed the town\'s railroad through. SAH Archipedia dates it 1898; '
'Wikipedia says 1889. It was a bank until 1936.',
look='A corner tower with carved balconies over Main Street, in the heavy style of H. H. Richardson. Compare the walls: neatly trimmed blocks on the front, huge rough ones on the west side.',
accn='Private shop at 120 East Main Street. See it from the sidewalk.',
links=[SAH('NB39'),ARCHW,WALK],
brick='?',arch='Alfred Giles',archw='SAH Archipedia',stars='3'),

N('nimitz-hotel-fredericksburg-tx','Nimitz Hotel','Fredericksburg','tx','hotel','standing',30.27190,-98.86722,'site','open','walk','','c.1852, 1870s',
'Charles Nimitz bought a small house here in 1855 and had a hotel running by 1860; another account dates the building to 1852. '
'In the 1870s he gave it a front shaped like a steamboat, far from any river. Since 1964 it has honored his family\'s most famous member, Fleet Admiral Chester W. Nimitz.',
look='The front of a steamboat rising over the sidewalk of East Main Street. The hotel was altered heavily after the family sold it in 1926, '
'so the ship you see is a rebuilding of the lost front.',
accn='Part of the National Museum of the Pacific War, a state property; there is a charge inside. The front is on the sidewalk at 340 East Main Street.',
links=[THC(5171010089),L('Clio: Nimitz Hotel','https://theclio.com/entry/18801'),L('National Museum of the Pacific War: visit','https://www.pacificwarmuseum.org/visit')],
brick='?',hours='Wed–Mon 9–5; closed Tuesday',stars='3',
apart='ha-19-midget-submarine-fredericksburg-tx: a submarine shown in the museum building behind the hotel'),

N('ha-19-midget-submarine-fredericksburg-tx','HA. 19, Japanese midget submarine','Fredericksburg','tx','curio','standing',30.27304,-98.86764,'site','open','walk','','1938, 1941',
'This two-man submarine was built at Kure in 1938 and let go from a larger one off Pearl Harbor on December 7, 1941. Its gyrocompass failed, it ran '
'aground, and its commander, Kazuo Sakamaki, was captured. It toured the United States to sell war bonds, stood at Key West from 1947 to 1990 and came here in 1991.',
look='The real boat, inside the museum. It is a National Historic Landmark, a long way from any sea.',
accn='Indoors at the National Museum of the Pacific War, 311 East Austin Street; there is a charge.',
links=[W('Japanese submarine HA. 19'),NR('89001428'),L('National Museum of the Pacific War: visit','https://www.pacificwarmuseum.org/visit')],
brick='no',hours='Wed–Mon 9–5; closed Tuesday',stars='3',
apart='nimitz-hotel-fredericksburg-tx: the old hotel on Main Street, a separate building of the same museum'),

N('st-marys-church-marienkirche-fredericksburg-tx','St. Mary\'s Church and the Marienkirche','Fredericksburg','tx','worship','standing',30.27713,-98.87691,'exact','open','walk','','1863, 1908',
'Two Catholic churches of local stone stand side by side. The older, the Marienkirche, was begun about 1860 and finished in November 1863. '
'The larger one beside it was built from 1906 to 1908 to a design by Leo M. J. Dielmann of San Antonio, for about $40,000, and is one of the painted churches of Texas.',
look='Outside, compare the two spires: the old church has a rounded one likened to a beehive. The inside of the newer church is painted all over, first by '
'Donecker and Sons and again in 1936 by the Oidtmann Studios, with the Twelve Apostles above the arches, and there is a Kilgen organ of 1906. The old church is plain and white, with windows of blue glass.',
hook='One church is painted all over; the other is bare white.',
accn='An active parish at 306 West San Antonio Street. Short tours follow two of the Sunday Masses.',
links=[L('Austin PBS, Painted Churches of Texas: Fredericksburg','https://austinpbs.org/paintedchurches/fredericksburg'),SAH('NB49'),L('Visit Fredericksburg: St. Mary\'s','https://www.visitfredericksburgtx.com/directory/st-marys-catholic-church/'),NR('83003143')],
brick='no',hours='Short tour after the 9 and 11:15 Sunday Masses; other times not given',arch='Leo M. J. Dielmann',builder='Jacob Wagner',archw='Austin PBS and SAH Archipedia, for the church of 1906 to 1908',
stars='4'),

N('sunday-houses-san-antonio-street-fredericksburg-tx','Sunday houses on West San Antonio Street','Fredericksburg','tx','house','standing',30.27831,-98.87889,'site','view','walk','','c.1865–1898',
'Farm families from the hills kept tiny second houses in town for Saturday shopping and Sunday church. SAH Archipedia picks out this row, 406 to 410 West San Antonio Street, '
'and dates the middle one, built for Heinrich Speier, to about 1865.',
look='Three small houses close to the street. The middle one shows its timber frame filled with stone, and look for the outside stairs up to the loft.',
accn='Private houses and guesthouses. Look from the sidewalk only.',
links=[SAH('NB53'),WALK],
brick='?',stars='3'),

N('fort-martin-scott-fredericksburg-tx','Fort Martin Scott','Fredericksburg','tx','fort','standing',30.24972,-98.84619,'site','open','walk','','1848–1853',
'The army set up a post here in December 1848 and left it in 1853, and its money helped the struggling German settlement next door to survive. The Braeutigam family later ran a '
'beer garden and saloon in the old fort, where the first county fair was held in 1881. Braeutigam was murdered there in 1884.',
look='Only the limestone guardhouse, with walls 18 inches thick, is original. The other buildings on the parade ground were rebuilt from the 1980s on. A loop trail of a little over a mile runs through the grounds.',
accn='State historic site of the Texas Historical Commission, 1606 East Main Street. The grounds and trail are open longer than the buildings; there is a charge for the site.',
links=[L('Texas Historical Commission: Fort Martin Scott','https://thc.texas.gov/historic-sites/fort-martin-scott'),L('Austin Chronicle, 2024','https://www.austinchronicle.com/columns/2024-10-11/day-trips-fort-martin-scott-fredericksburg')],
brick='?',hours='Tue–Sat 9–5; grounds daily 8–8',th=[30.25020,-98.84734],thn='Lot off East Main Street',stars='3'),

N('cross-mountain-fredericksburg-tx','Cross Mountain','Fredericksburg','tx','park','standing',30.29426,-98.86901,'site','public','hike','','1847, 1946',
'Settlers found the remains of an old timber cross on this hill, and Father George Menzel put up a new one in 1848 (the city gives 1847 for the find). '
'A concrete cross came in 1921, lights in 1946, and the city replaced the old cross in 2024.',
look='The view over the whole town, and near the top a ledge where limestone was quarried, with old initials carved in it. The way up takes 10 to 15 minutes.',
accn='City park on North Milam Street, free, open dawn to dusk. Parking is limited at busy times.',
links=[L('City of Fredericksburg: Cross Mountain Park','https://fbgtx.org/415/(830)997-4202'),TE('MichaelBarr/Cross-Mountain-Ageless-Sentinel.htm'),THC(5171010025)],
brick='no',stars='2'),

# ---------------------------------------------------------------- south and east
N('old-tunnel-fredericksburg-northern-railway-tx','Old Tunnel of the Fredericksburg and Northern Railway','Fredericksburg','tx','rail','standing',30.10070,-98.82090,'site','public','walk','','1913',
'Fredericksburg campaigned about thirty years for a railroad, and one limestone ridge, the Big Hill, stood in the way. In 1913 a crew under Foster Crane drove this tunnel of 920 feet through it (another account says 962), '
'for $134,000, and the debt broke the little railway a year later. Trains stopped in July 1942 and up to three million Mexican free-tailed bats moved in.',
look='The tunnel mouth in its rock cutting, seen from the viewing area and trail above. From about May to October the bats pour out of it at dusk.',
hook='A railroad tunnel that bankrupted its owners and now belongs to bats.',
accn='Old Tunnel State Park, 10619 Old San Antonio Road, just over the line in Kendall County. The trail is open from sunrise to 5 pm all year, free. In bat season an evening ticket is needed after 5 pm. Nobody may go up to the tunnel or into it, and no pets are allowed.',
links=[L('Texas Parks and Wildlife: Old Tunnel','https://tpwd.texas.gov/state-parks/old-tunnel'),L('Texas Parks and Wildlife: history','https://tpwd.texas.gov/state-parks/old-tunnel/history'),L('Texas Highways','https://texashighways.com/culture/history/the-hill-country-legacy-of-old-tunnel-state-park/'),W('Fredericksburg and Northern Railway')],
brick='?',arch='Foster Crane',archw='Texas Highways names him as the engineer',stars='4'),

N('luckenbach-tx','Luckenbach','Luckenbach','tx','town','standing',30.17900,-98.75640,'exact','open','walk','','1886',
'The Engel family opened a store and post office here in 1886; a store of 1849 is often claimed, but the later date fits the land records better. It was almost a ghost town by the 1960s, and in 1970 Hondo Crouch and '
'friends bought it for $30,000, and a Waylon Jennings song did the rest.',
look='The old store, which held the post office and a saloon, and a dance hall said to have been in use since 1887. The cotton gin closed in 1929, and a flood in 2002 carried off the gin and the blacksmith shop.',
accn='Private business at 412 Luckenbach Town Loop that welcomes visitors. Concerts and dances may charge.',
links=[THC(5171010036),W('Luckenbach, Texas'),L('Texas Time Travel: Luckenbach Dance Hall','https://texastimetravel.com/directory/luckenbach-dance-hall/')],
brick='?',hours='?',stars='3'),

N('grapetown-school-fredericksburg-tx','Grapetown School','Grapetown','tx','school','standing',30.14812,-98.81813,'site','public','drive','','1884',
'The land came in 1882 on one condition: no religious or political meetings. The settlers then spent about two and a half years building the limestone schoolhouse themselves and finished in 1884. '
'It closed in the 1940s.',
look='The one-room school, a stone house of 1886 to 1887 for the teacher, and a small stone smokehouse, on the old road to San Antonio about three miles north of the bat tunnel.',
accn='7325 Old San Antonio Road. '+SCHOOLACC,
links=[SCH('grapetown-school/')],
brick='no',stars='2'),

N('albert-dance-hall-and-school-tx','Albert dance hall, icehouse and school','Albert','tx','amuse','standing',30.19392,-98.60150,'site','open','drive','','1897–1922',
'Albert is little more than a hall, an icehouse and a school. Max Beckman built the dance hall in 1922. Behind it stands the limestone Williams Creek School, dated 1897 (others say 1900), '
'where Lyndon Johnson was a pupil in 1920 and 1921.',
look='The hall is wood covered in tin, with flaps along the sides that open. The school has a bell tower and a second room of 1922 clad in tin stamped to look like brick. The icehouse is now a bar.',
accn='The hall and bar are a private business at 5435 South Ranch Road 1623. The school next door has open grounds, and you can look in at its windows.',
links=[L('Albert, Texas: history','https://alberttexas.com/pages/history'),L('Texas Dance Hall Preservation','https://texasdancehall.org/?p=2455'),SCH('williams-creek-albert-school/'),THC(5507015250)],
brick='no',hours='Wed–Thu noon–10 pm, Fri–Sat 11 am–midnight, Sun 11 am–10 pm',stars='3'),

N('feller-barsch-homestead-luckenbach-tx','Feller-Barsch homestead','Luckenbach','tx','farm','standing',30.21210,-98.72800,'area','view','drive','','c.1852–1911',
'A German farm that kept every stage of its building. The National Register form describes a timber-framed and stone house of about 1852 to 1880, a smokehouse of logs and stone, two cypress barns, '
'a stone cistern building of 1913 and a newer house of about 1911 covered in metal.',
look='The form says the farm buildings can be seen to the north from Luckenbach Road, about seven miles east of Fredericksburg.',
accn='Private farm on a private lane. See it from the public road only.',
links=[L('National Register form','https://npgallery.nps.gov/AssetDetail/NRIS/100004372')],
brick='?',stars='2'),

# ---------------------------------------------------------------- Stonewall and the LBJ ranch
N('sauer-beckmann-farm-stonewall-tx','Sauer-Beckmann farm','Stonewall','tx','farm','standing',30.23628,-98.62354,'site','open','walk','','1869–1915',
'The Sauers started with a log and rock cabin in 1869 and added stone rooms and a two-story stone dormitory as the family grew to ten children. The Beckmanns bought the farm in 1900 and '
'joined a Victorian house to the old one in 1915, faced with sheet metal pressed to look like stone. Staff in costume now run it as a farm of those years.',
look='Three ways of building joined together: squared logs notched at the corners, limestone, and stamped metal. There is a stone smokehouse, a barn of 1915, and animals, a garden and cooking to see as the staff do the daily chores.',
accn='In Lyndon B. Johnson State Park, free. Walk from the visitor center. Closed Thanksgiving, Christmas, New Year\'s Day and the last Tuesday of each month.',
links=[L('Texas Parks and Wildlife: Sauer-Beckmann Farm','https://tpwd.texas.gov/state-parks/lyndon-b-johnson/sauer-beckmann-farm'),NODE(48338)],
brick='?',hours='Oct–May 10–4, Jun–Sep 9–3',th=[30.23792,-98.62772],thn='Lot at the state park visitor center',stars='3'),

N('junction-school-stonewall-tx','Junction School','Stonewall','tx','school','standing',30.24350,-98.60642,'exact','open','drive','','1910',
'Lyndon Johnson started school in this building in 1912. On April 11, 1965 he came back as president and signed the Elementary and Secondary '
'Education Act here, with his first teacher beside him. It had opened in November 1910 and closed in 1947.',
look='A small gray school. Its walls are sheet metal pressed to look like rough stone blocks.',
accn='Lyndon B. Johnson National Historical Park; you show yourself round. The ranch drive beyond it needs a free permit from the state park visitor center.',
links=[SCH('junction-school/'),SAH('NB68.3'),L('National Park Service: Junction School','https://www.nps.gov/places/000/the-junction-school.htm'),L('National Park Service: the LBJ Ranch','https://www.nps.gov/lyjo/planyourvisit/visitlbjranch.htm')],
brick='no',hours='Daily 9–4:30',stars='2'),

N('trinity-lutheran-church-stonewall-tx','Trinity Lutheran Church','Stonewall','tx','worship','standing',30.23689,-98.61032,'exact','view','drive','','1928',
'From a distance this is a stone Gothic church. Close to, it is a wooden one: the outside is covered in sheet metal pressed to look like '
'rough stone blocks. The German congregation, begun in 1902, put it up in 1928.',
look='Every rough stone block you see is thin stamped sheet metal. The ceiling inside is pressed metal too. An early Head Start class met here in 1965.',
accn='Beside Ranch Road 1 near the LBJ Ranch. The National Park Service says it is not open to the public, so look from the road.',
links=[NODE(48336),L('National Park Service: Trinity Lutheran Church','https://www.nps.gov/places/trinity-lutheran-church.htm'),THC(5171010122)],
brick='no',stars='3'),

# ---------------------------------------------------------------- west and north
N('morris-ranch-schoolhouse-tx','Morris Ranch Schoolhouse','Morris Ranch','tx','school','standing',30.21895,-99.01572,'exact','view','drive','','1893',
'A New York businessman, Francis Morris, bought this land at 25 cents an acre in 1856, and from 1886 his family raised racehorses here with a whole village to serve them. '
'Alfred Giles designed its school, which doubled as the church. The trainer Max Hirsch was a pupil.',
look='A limestone building shaped like a cross, far grander than a country school, with a belfry, four chimneys and 1893 cut in the south gable. A few more buildings of the ranch village stand near; the hotel went in a tornado.',
accn='Private property, not open. See it from Morris Ranch Road.',
links=[L('National Register form (PDF)','https://atlas.thc.state.tx.us/NR/pdfs/83003142/83003142.pdf'),W('Morris Ranch Schoolhouse'),TE('MichaelBarr/Ghosts-of-Morris-Ranch.htm')],
brick='no',arch='Alfred Giles',archw='The National Register form',stone='1893',stonew='the National Register form: the date is carved at the south gable',stars='3'),

N('langes-mill-doss-tx','Lange\'s Mill','Doss','tx','mill','standing',30.47676,-99.12420,'site','view','drive','','1849–1888',
'The Doss brothers started a mill on Threadgill Creek, by the state marker in 1849, and sold it in 1864. When the first dam burst, F. W. Lange built a far bigger one of rock, and his son Julius ran the mill until 1888. '
'The marker calls it one of the last old burr mills in Texas.',
look='The old mill and a dam of laid rock about 30 feet high, 150 feet long and 90 feet thick at the bottom. None of the sources says how much shows from the road.',
accn='Lange\'s Mill Road, northwest of Doss. Who owns it is not stated, and nobody says visitors may go in, so take it as private and look from the road.',
links=[THC(5171010068),TE('MichaelBarr/Langes-Mill.htm')],
brick='no',stars='3'),

N('cherry-spring-school-fredericksburg-tx','Cherry Spring School','Cherry Spring','tx','school','standing',30.46193,-98.94843,'site','public','drive','','1885',
'A limestone schoolhouse of 1885, 31 by 23 feet, where ranch families north of Fredericksburg sent their children until 1962.',
look='Beside the school is an open pavilion of the 1930s, with a stage and a painted curtain, from the days when a school was also its neighborhood\'s theater.',
accn='5973 Ranch Road 2323. '+SCHOOLACC,
links=[SCH('cherry-spring-school/'),NR('05000389')],
brick='no',stars='2'),

N('cherry-springs-dance-hall-tx','Cherry Springs Dance Hall','Cherry Spring','tx','amuse','ruins',30.48758,-99.01042,'site','view','drive','','1889–2022',
'Herman Lehmann, who had lived for years with the Apache and Comanche after being taken as a boy, founded a dance hall here about 1889. On October 9, 1955 Elvis Presley, Johnny Cash, Wanda Jackson and '
'Porter Wagoner all played the one hall in one night. It shut for good in 2022.',
look='A long, low hall in a field beside US 87, crumbling, with the old Cherry Springs Tavern sign. The mahogany bar and dance floor are still inside. None of the sources says how much of the building goes back to 1889; a hall was put up or rebuilt here in the 1930s or 1940s.',
accn='Private and closed. Look from the highway, and mind the traffic.',
links=[L('Texas Highways','https://texashighways.com/travel/remembering-cherry-springs-texas-forgotten-dance-hall/'),TE('MichaelBarr/Cherry-Spring-Dance-Hall.htm'),W('Cherry Springs Dance Hall')],
brick='?',stars='3'),

N('crabapple-school-and-church-fredericksburg-tx','Crabapple schools and St. John Lutheran Church','Crabapple','tx','school','standing',30.43985,-98.83156,'site','public','drive','','1878–1897',
'So many neighbors wanted to give land for the school that they ran a foot race for the honor, and Mathias Schmidt won. A limestone house for school and teacher went up in 1878 and a second schoolhouse in 1882 (another page says 1888). '
'The stone church next door was begun on June 18, 1897 and dedicated that November 21.',
look='Three limestone buildings close together in ranch country. The 1878 building also held the post office until 1910. The church, with its date on it, has had only a yearly homecoming since 1962.',
accn='14671 and 14689 Lower Crabapple Road. '+SCHOOLACC+' See the church from outside.',
links=[SCH('crabapple-school/'),SCH('st-john-lutheran-church.html','St. John Lutheran Church, Crabapple'),NR('05000390')],
brick='no',stars='3'),

N('willow-city-school-tx','Willow City School','Willow City','tx','school','standing',30.40172,-98.70475,'exact','public','drive','','1905',
'Most country schools here had one room. Willow City built two stories in 1905, of brown hickory sandstone from the neighborhood with granite over the windows, and put an auditorium upstairs.',
look='The brown sandstone and the granite lintels, where most of the county\'s schools are of limestone. The school closed when the districts joined in 1961.',
accn='2501 Ranch Road 1323. '+SCHOOLACC,
links=[SCH('willow-city-school/'),NR('05000385')],
brick='no',stars='2'),

# ---------------------------------------------------------------- leads in other counties
N('frio-town-courthouse-ruins-tx','Frio Town courthouse and jail','Frio Town','tx','gov','ruins',29.01970,-99.30313,'site','view','drive','','1872–1883',
'Frio Town was the seat of Frio County and had perhaps 1,500 people. The railroad missed it in 1881, Pearsall took the county offices in 1883, and the town drained away. '
'Its first courthouse burned in 1877; the sandstone one built to replace it later held a store, the post office and an academy.',
look='The crumbling walls of the two-story courthouse in the brush, and the stone jail of 1872. None of the sources says how much shows from the road. The town cemetery on Farm Road 140 is open to visitors.',
accn='The courthouse and jail stand on a private ranch: do not go in. The cemetery beside Farm Road 140 is open to the public.',
links=[W('Frio Town, Texas'),L('KSAT, San Antonio','https://www.ksat.com/news/an-abandoned-courthouse-and-jail-is-all-that-is-left-of-frio-town-texas'),TE('TexasGhostTowns/Frio-Town-Texas.htm','Texas Escapes')],
brick='no',stars='3'),

N('old-frio-county-jail-pearsall-tx','Old Frio County Jail','Pearsall','tx','jail','standing',28.88760,-99.09303,'exact','open','drive','','1884',
'The county put this jail up for $11,000 in 1884, the year after it moved its seat to the new railroad town, and its state marker calls it the oldest building in Pearsall. '
'It was jail and jailer\'s home until 1967. In Prohibition the lawmen kept seized liquor in one of the cells.',
look='A two-story stone building near the courthouse square, now the Frio Pioneer Jail Museum. Two cells were added in 1885 for women, children or the insane.',
accn='Museum at East Medina and South Pecan Streets, free. Hours are not published on the visitor page, so ask ahead.',
links=[THC(5163003733),NR('79002941'),L('Texas Time Travel: Frio Pioneer Jail Museum','https://texastimetravel.com/directory/frio-pioneer-jail-museum/')],
brick='no',hours='?',arch='Pauly Jail Building and Manufacturing Company',archw='The National Register record gives P. J. Pauly and Brother',stars='2',
apart='frio-county-courthouse-pearsall: the courthouse is a separate building on the square'),

N('old-gonzales-county-jail-tx','Old Gonzales County Jail','Gonzales','tx','jail','standing',29.50143,-97.45209,'exact','open','walk','','1887',
'Built to hold up to 200 prisoners in a riot, this is among the largest county jails of its century left in Texas. Eugene T. Heiner of Houston designed it. '
'The city gives 1885 and a cost of $21,660.20; the National Register says 1887. Gregorio Cortez and John Wesley Hardin were both held in it, and it closed in 1975.',
look='Three stories of tawny brick with an entrance tower. Inside, prisoners\' drawings and writing remain on the cell walls, and the gallows, used three times, has been rebuilt.',
accn='Museum at 414 St. Lawrence Street, beside the courthouse.',
links=[UVA('TX-01-SF6'),L('City of Gonzales: history','https://www.gonzales.texas.gov/p/departments/tourgonzales/history'),L('Austin Chronicle, 2014','https://austinchronicle.com/columns/2014-10-17/day-trips-gonzales-jail-museum'),NR('75001985')],
brick='no',bcol='buff',hours='Mon–Fri 10–4',arch='Eugene T. Heiner',builder='Henry Kane',archw='The city names Heiner as architect and Henry Kane as builder, with Snead and Company Iron Works',stars='3',
apart='gonzales-county-courthouse-gonzales: the courthouse is a separate building on the square'),

N('old-hood-county-jail-granbury-tx','Old Hood County Jail','Granbury','tx','jail','standing',32.44351,-97.78632,'exact','open','walk','','1885',
'Hood County replaced a log jail with this stone one in 1885 and used it until 1978. Its tall front was made to hold a gallows, but nobody was ever hanged there.',
look='Two stories, with brackets under the eaves and the high gallows tower over the door. The cells and gallows upstairs are largely as they were; the jailer\'s family lived below.',
accn='Museum at 208 North Crockett Street, just off the square; there is a charge.',
links=[L('Hood County Texas Historical Society: Old Jail Museum','https://hctxhs.org/Museums/jail.htm'),THC(5221002553),NODE(84837)],
brick='no',hours='Fri–Sun 1–4',stars='2',
apart='hood-county-courthouse-granbury: the courthouse is a separate building on the square'),

N('granbury-opera-house-tx','Granbury Opera House','Granbury','tx','theatre','standing',32.44209,-97.78682,'exact','open','walk','','1886',
'Henry Kerr built this hall in 1886 and put the stage upstairs, over a saloon and a saddle shop. Shows ran until 1911. The roof later fell in, and townspeople bought the wreck '
'and reopened it as a theater in 1975.',
look='A smooth limestone front with seven arches below, hooded windows above and pressed tin trim, on the south side of a courthouse square built almost all in the same stone.',
accn='133 East Pearl Street. See the front any time; the inside opens for shows of the Granbury Theatre Company.',
links=[THC(5221002245),UVA('TX-02-WC21'),L('Texas Time Travel','https://texastimetravel.com/directory/granbury-opera-house/'),L('City of Granbury','https://tx-granbury2.civicplus.com/707/Granbury-Opera-House')],
brick='no',hours='Show times only',stars='3',
apart='hood-county-courthouse-granbury: the courthouse is a separate building in the middle of the square'),

N('edwards-county-jail-rocksprings-tx','Edwards County Jail','Rocksprings','tx','jail','standing',30.01648,-100.20794,'exact','view','drive','','1895',
'Ben Davey and Bruno Schott of Kerrville had built the courthouse in 1891, and four years later they built the jail beside it in the same local limestone for $4,780. '
'It had a hanging room upstairs with a trap door in the floor.',
look='A two-story limestone building at the northeast corner of the square, with a pyramid roof and finial over its southeast corner and two rows of small stone dentils decorating that corner.',
accn='On the courthouse square. Its present use is not known; see it from the street.',
links=[L('National Register form (PDF)','https://atlas.thc.state.tx.us/NR/pdfs/79002932/79002932.pdf'),NODE(84462),TE('Jails/Edwards-County-Jail-Rocksprings-Texas.htm','Texas Escapes')],
brick='no',builder='Ben Davey; Bruno Schott',archw='The National Register form names them as the contractors',stars='2',
apart='edwards-county-courthouse-rocksprings: the courthouse is a separate building in the middle of the square'),

N('old-hamilton-county-jail-tx','Old Hamilton County Jail','Hamilton','tx','jail','standing',31.70510,-98.12450,'exact','open','walk','','1938',
'Relief workers built this jail in 1938 where one of 1894 had stood. Charles D. Weidner drew it in the smooth, rounded style of the time, unusual for a small-town lockup.',
look='Two stories of stucco banded with horizontal lines, steel grilles on the windows and a curved canopy over the door. The county museum fills it and the stone firehouse next door.',
accn='Hamilton County Historical Museum, 113 to 115 West Henry Street. Its hours were not found, so ask ahead.',
links=[NODE(84423)],
brick='?',hours='?',arch='Charles D. Weidner',archw='SAH Archipedia',stars='2'),
]

PIN_NOTES={
 'fredericksburg-historic-district-tx':'The middle of the Main Street blocks beside Marktplatz, inside the bounds the National Register record gives.',
 'vereins-kirche-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it under its own name on Marktplatz.',
 'pioneer-museum-fredericksburg-tx':'The address point of 325 West Main Street, which falls on the front building as OpenStreetMap maps it.',
 'old-gillespie-county-jail-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it at the address point of 117 West San Antonio Street.',
 'white-elephant-saloon-fredericksburg-tx':'The address point of 242 East Main Street, at the sidewalk in front of the row of shops.',
 'bank-of-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it at the address point of 120 East Main Street.',
 'nimitz-hotel-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it at the address point of 340 East Main Street and the state marker position.',
 'ha-19-midget-submarine-fredericksburg-tx':'The museum building at 311 East Austin Street as OpenStreetMap maps it; where in the building the boat stands is not marked.',
 'st-marys-church-marienkirche-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it under its own name; the older church is a few steps away.',
 'sunday-houses-san-antonio-street-fredericksburg-tx':'The middle of the building as OpenStreetMap maps it at the address point of 408 West San Antonio Street.',
 'fort-martin-scott-fredericksburg-tx':'A building on the parade ground near the address point of 1606 East Main Street. Which building is the guardhouse could not be told from above.',
 'cross-mountain-fredericksburg-tx':'The summit as OpenStreetMap maps it.',
 'old-tunnel-fredericksburg-northern-railway-tx':"The south mouth of the tunnel, from the position in Wikipedia's article on the railway.",
 'luckenbach-tx':'Between the store and the dance hall as OpenStreetMap maps them.',
 'grapetown-school-fredericksburg-tx':'The address point of 7325 Old San Antonio Road.',
 'albert-dance-hall-and-school-tx':'The middle of the building as OpenStreetMap maps it as Albert Ice House; the school is about 125 m east.',
 'feller-barsch-homestead-luckenbach-tx':'The middle of the boundary corners given in the National Register form. Buildings show on the satellite picture just north of the point, but which are the old farm could not be told.',
 'sauer-beckmann-farm-stonewall-tx':'The farm museum as OpenStreetMap maps it.',
 'junction-school-stonewall-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'trinity-lutheran-church-stonewall-tx':'The middle of the building as OpenStreetMap maps it at the state marker beside Ranch Road 1.',
 'morris-ranch-schoolhouse-tx':'The cross-shaped roof seen on the satellite picture, beside the National Register position.',
 'langes-mill-doss-tx':'The state marker as OpenStreetMap maps it, at the road over the creek; the bare-ground laser picture shows the wall of the dam there. The mill building could not be picked out under the trees.',
 'cherry-spring-school-fredericksburg-tx':'The address point of 5973 Ranch Road 2323, near the National Register position.',
 'cherry-springs-dance-hall-tx':'The large building with a rusted roof in a field beside US 87, seen on the satellite picture close to the street address point of 17662 US 87 North.',
 'crabapple-school-and-church-fredericksburg-tx':'The address point of 14671 Lower Crabapple Road.',
 'willow-city-school-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'frio-town-courthouse-ruins-tx':'A square roofless stone ruin seen on the satellite picture in the brush close to the mapped place name. Whether it is the courthouse or the jail cannot be told from above.',
 'old-frio-county-jail-pearsall-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'old-gonzales-county-jail-tx':'The middle of the building as OpenStreetMap maps it at the address point of 414 St. Lawrence Street.',
 'old-hood-county-jail-granbury-tx':'The red-roofed building at 208 North Crockett Street, seen on the satellite picture beside the point OpenStreetMap gives for the County Jail Museum.',
 'granbury-opera-house-tx':'The theater as OpenStreetMap maps it on East Pearl Street.',
 'edwards-county-jail-rocksprings-tx':'The small building at the northeast corner of the courthouse square, seen on the satellite picture where the sources put the jail.',
 'old-hamilton-county-jail-tx':'The middle of the building as OpenStreetMap maps it as the county museum at 115 West Henry Street.',
}
