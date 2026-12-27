#!/usr/bin/env python3
# Blanco County, Texas (Blanco, Johnson City, Round Mountain, Hye, Twin Sisters and Peyton Colony), batch tx_qovu,
# December 27, 2026, with ten old jails and courthouse relics in other Texas counties that were waiting as leads. Sources:
# SAH Archipedia, the Historical Marker Database, the Texas Historical Commission's marker records and National Register
# forms, Texas Parks and Wildlife, the National Park Service, Texas Escapes, the Texas Heritage Trails pages, the Texas
# Freedom Colonies Project, Texas Highways, the Hill Country Passport and the museums' own pages.
from data_b import N

def L(t,u): return [t,u]
def HM(n): return L('Historical Marker Database','https://www.hmdb.org/m.asp?m=%d'%n)
def NODE(n): return L('SAH Archipedia','https://sah-archipedia.org/node/%d'%n)
def THC(n): return L('Texas Historical Commission marker record','https://atlas.thc.texas.gov/Details/%d'%n)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def TE(p): return L('Texas Escapes','https://www.texasescapes.com/'+p)
def TT(p): return L('Texas Time Travel','https://texastimetravel.com/directory/'+p)

BLA=L('SAH Archipedia essay on Blanco','https://sah-archipedia.org/node/6172')
JPJ=L('Blanco County history: James Polk Johnson','https://www.txgenwebcounties.org/blanco/jpjohn.html')
SETT=L('National Park Service: the Johnson Settlement','https://www.nps.gov/lyjo/learn/historyculture/thejohnsonsettlement.htm')

BATCH={'key':'tx_qovu','label':'Texas: Blanco County','added':'2026-12-27 04:49'}

PLACES=[
# ---------------------------------------------------------------- Blanco
N('blanco-historic-district-tx','Blanco town square','Blanco','tx','town','standing',30.09790,-98.42225,'site','public','walk','','1870s to 1930s',
'Blanco was the county seat until 1890, when the government moved to Johnson City and left the town with a courthouse and no county to run from it. '
'The square kept its limestone stores. More than 30 buildings are in the National Register district.',
look='Around the old courthouse: the Cage Building of 1907, rough-cut limestone with a stepped parapet; the Comparet Building of about 1880, a '
'wooden store behind an ornate front of pressed metal; the two-story Masonic Building of 1907, altered; and a movie theater of the 1930s whose fieldstone front has '
'stones sticking out of it at random.',
accn='See it from the public sidewalks. The buildings are shops, restaurants and offices.',
links=[BLA,NR('91000890'),TE('TexasHillCountryTowns/Blanco-Texas.htm')] ,
brick='some',stars='3',
apart='old-blanco-county-courthouse-blanco: one building inside the square; old-blanco-county-jail-1877-blanco-tx: one building off the square'),

N('old-rock-garage-blanco-tx','Old Rock Garage','Blanco','tx','curio','standing',30.09671,-98.42215,'site','view','drive','','1933',
'A filling station and garage of 1933 built like a rock collection. The walls are fieldstone, and the carport in front is covered in petrified wood, sandstone, '
'limestone, quartz and granite.',
look='Look closely at the carport and pick out the petrified wood from the ordinary stones round it. It is half a block east of Main Street, on the south side of the old courthouse square.',
accn='413 3rd Street. See it from the sidewalk. What the building is used for now was not found.',
links=[BLA],brick='no',stars='3'),

N('old-blanco-county-jail-1877-blanco-tx','Old Blanco County Jail of 1877','Blanco','tx','jail','standing',30.09764,-98.42278,'site','view','walk','','1877',
'The first of the county\'s two stone jails, a limestone box measuring 18 by 14 feet with two small barred windows. An iron ring for chaining prisoners is part of it. When the county seat '
'moved to Johnson City in 1890 the cells were hauled there by wagon, and the jail stayed behind.',
look='A squat stone building hidden behind the stores on the west side of the square, in back of the Uptown Blanco restaurant.',
accn='It stands among private commercial buildings. Whether it can be reached or opened was not found; ask at the restaurant.',
links=[TE('Jails/Blanco-Texas-1877-Blanco-County-Jail.htm')],brick='no',stars='2'),

N('adrian-edwards-conn-house-blanco-tx','Adrian Edwards Conn House','Blanco','tx','house','standing',30.09684,-98.42289,'exact','view','walk','','before 1873',
'One of the oldest houses in Blanco, a story and a half of cut limestone with walls 16 inches thick. The state marker lists a well dug by hand, a cellar walled in rock and a cistern under the ground.',
look='The stone house stands at the corner of Main and 3rd Streets. The marker is on the wall by the front door.',
accn='503 3rd Street. See it from the sidewalk. SAH Archipedia calls it a museum, but no page giving hours was found.',
links=[HM(194106),BLA,NR('71000921')],brick='no',stars='2'),

N('blanco-methodist-church-tx','Blanco Methodist Church','Blanco','tx','worship','standing',30.09468,-98.42285,'exact','view','drive','','1883',
'The congregation began in 1854 with six members and a circuit rider, and met in a log cabin and then a frame building. This church followed in 1883, built of limestone '
'hauled ten miles from the quarry by ox cart and wagon team.',
look='The cornerstone is in an odd place: up above the arch of the east doorway. The tower still has the bell hung in 1883.',
accn='61 Pecan Street, an active United Methodist church. See it from the street; service times were not checked.',
links=[HM(194114)],brick='no',stars='2'),

N('blanco-state-park-ccc-tx','Blanco State Park stonework','Blanco','tx','park','standing',30.09005,-98.42480,'exact','public','drive','','1933–1934',
'Company 854 of the Civilian Conservation Corps arrived on June 16, 1933 and spent eleven months here building one of the smallest state parks in Texas. Their dams still make the swimming holes. The '
'stonework came through the flood of 2015.',
look='Two stone dams across the Blanco River, a pavilion of limestone and timber built as the refreshment stand, stone picnic tables and benches, bridges and culverts. A short walk reaches what is left of the pump house. '
'The entrance portals and the custodian\'s cabin, which burned in 1941, are gone.',
accn='A state park at 101 Park Road 23, open daily with an entrance charge. Reserve a day pass first, as it can fill.',
links=[L('Texas Parks and Wildlife: history of the park','https://tpwd.texas.gov/state-parks/blanco/history'),L('Texas Parks and Wildlife: Blanco State Park','https://tpwd.texas.gov/state-parks/blanco'),HM(233939),
L('Living New Deal','https://livingnewdeal.org/projects/blanco-state-park-blanco-tx/')],
brick='no',builder='Civilian Conservation Corps',archw='Texas Parks and Wildlife: Company 854 built the park',th=[30.09104,-98.42593],thn='Lot in the state park, off the Pumphouse Trail',stars='3'),

N('amenthal-blanco-tx','Amenthal','Blanco','tx','house','standing',30.09730,-98.41453,'site','view','drive','','1882–1883',
'An Irish stoneworker, Laurence H. Wall, built this house of stone quarried beside it for $1,000. J. W. Baines and Ruth Ament Huffman bought it in 1887 and gave it the name; they left in 1904. They were '
'grandparents of President Lyndon B. Johnson. From 1918 it belonged to a man who was elected sheriff two years later.',
look='A stone house among trees beside the river road, with a state marker at the roadside.',
accn='A private house at 819 River Road. Look from the road only.',
links=[HM(233938)],brick='no',builder='Laurence H. Wall',archw='state historical marker: built by Irish craftsman Laurence H. Wall',stars='2'),

# ---------------------------------------------------------------- Twin Sisters
N('twin-sisters-dance-hall-tx','Twin Sisters Dance Hall','Twin Sisters','tx','amuse','standing',30.00426,-98.40423,'exact','open','drive','','1870s',
'One of the oldest German dance halls in Texas, and still dancing. Its own page counts from 1879; other accounts say 1869, about 1870 or the middle of the 1870s, and one says it began as '
'a warehouse that Max Krueger bought in 1875. A social club bought it for five dollars in the 1910s and has kept it since.',
look='Walls of pressed tin stamped to look like stone blocks, faded to many colors. Inside are wooden posts strung with lights and a dance floor laid in 1911. The original cypress shingles were found under the roof when it was replaced in 2018.',
accn='6720 US 281 South, about six miles south of Blanco. It opens for its public dances, usually the first Saturday of the month, and for private parties. Look at the calendar on its own site first.',
links=[L('Twin Sisters Dance Hall','https://twinsistersdancehall.com/'),L('Texas Dance Hall Preservation','https://texasdancehall.org/?p=655'),TT('twin-sisters-dance-hall-tour/'),TE('TexasHillCountryTowns/Twin-Sisters-Texas.htm')],
brick='no',hours='Dances, usually first Saturday of the month',stars='3'),

N('st-marys-help-of-christians-twin-sisters-tx','St. Mary\'s Help of Christians Church','Twin Sisters','tx','worship','standing',29.99423,-98.39253,'exact','view','drive','','1889',
'A country Catholic church put up in 1889 by Father Virgilius Draessel and the people of Twin Sisters. The foundation stone came from a quarry a mile off, but the rest came by wagon over more than 30 miles of rough road.',
look='A very small church standing alone at the front of its fenced graveyard. Mass is said here once a year, on All Saints\' Day.',
accn='On FM 473, one mile east of US 281. See it from the road and expect to find it shut.',
links=[HM(183635),TE('TexasHillCountryTowns/Twin-Sisters-Texas.htm')],brick='?',stars='2'),

# ---------------------------------------------------------------- Peyton Colony
N('peyton-colony-lime-kiln-tx','Peyton Colony lime kiln','Peyton Colony','tx','industry','standing',30.11344,-98.31145,'site','public','drive','','after 1865',
'Peyton Roberts was born into slavery in Virginia. In 1865 he led a group of freed families here and they took up land of their own. They built this kiln to burn limestone into lime, and its mortar went into buildings in the '
'county, some of them still standing. The Lions Club of Blanco restored it in the 1960s.',
look='A stone kiln beside the highway, with a pull-off. The state marker was reported missing in 2006.',
accn='A free roadside park on FM 165, about seven miles east of Blanco, open every day.',
links=[THC(5031006391),TT('peyton-colony-lime-kiln'),HM(194063),TE('TexasHillCountryTowns/Peyton-Colony-Texas.htm')],
brick='?',builder='Peyton Roberts',archw='Texas Historical Commission marker record: built by Peyton Roberts and his neighbors',stars='3'),

N('mt-horeb-church-peyton-colony-tx','Mt. Horeb Baptist Church and Peyton Colony school','Peyton Colony','tx','worship','standing',30.12121,-98.30786,'exact','view','drive','','1874, 1917',
'The heart of a settlement founded by freed families in 1865. The congregation began in 1874 under the Rev. Jack Burch and first met in a log building that was the school as well. The present church is dated 1917. '
'Children of the colony went to school beside it, grades one to eight, until 1963.',
look='A country church with two towers and tall arched windows. The old schoolhouse stands next to it, and Juneteenth is celebrated there every year. Two state markers are at the front.',
accn='593 Peyton Colony Road, off FM 165. See it from the road; the church is private ground outside services and events.',
links=[HM(194059),HM(194063),L('Texas Freedom Colonies Project','https://www.thetexasfreedomcoloniesproject.com/blanco/peyton'),L('Hill Country Passport','https://www.hillcountrypassport.com/blanco/article/26455/peyton-colonys-juneteenth-celebration')],
brick='?',stars='3'),

# ---------------------------------------------------------------- Johnson City
N('blanco-county-jail-johnson-city-tx','Blanco County Jail of 1894','Johnson City','tx','jail','standing',30.27749,-98.41111,'exact','view','walk','','1894',
'A limestone jail with seven beds, built by J. E. L. Dildine, a rock mason from Kansas. The cages came by wagon from the older jail in Blanco. A prisoner once got out by kicking a '
'cinder block loose, in February 1976, and the singer Jerry Jeff Walker was locked up here in 1991. It held prisoners until 2011.',
look='Bars are still in the windows, and the corrugated tin ceiling was kept inside when it was made over as county offices and an emergency center in 2024.',
accn='Across from the courthouse at Pecan Drive and Avenue G. County offices; see it from the sidewalk.',
links=[HM(126810),L('County magazine, Texas Association of Counties','https://www.county.org/county-magazine-articles/summer-2024/blanco-county-jail-restoration'),TE('MichaelBarr/Another-Slow-Night-Blanco-County-Jail.htm')],
brick='?',builder='J. E. L. Dildine',archw='Texas Escapes and the state marker name him as the builder',stars='2',
apart='blanco-county-courthouse-johnson-city: the courthouse is a separate building across the street'),

N('james-polk-johnson-building-johnson-city-tx','James Polk Johnson Building','Johnson City','tx','shop','standing',30.27748,-98.41176,'exact','view','walk','','1885',
'James Polk Johnson, who founded Johnson City, was putting this store up when he died in October 1885. It has been nearly everything since: opera house, hotel, restaurant, church hall, bank. When the '
'county seat came here in 1890 it was the courthouse and the jail, and it stayed the courthouse until the present one was finished in 1916.',
look='A stone commercial building at the corner of the square. Lyndon B. Johnson kept an office here for a short time. The marker is on the building.',
accn='100 East Pecan Drive, now a bank. See it from the sidewalk.',
links=[HM(31126),JPJ],brick='?',stars='2',
apart='blanco-county-courthouse-johnson-city: the courthouse is a separate building across the street'),

N('pearl-hotel-johnson-city-tx','Pearl Hotel','Johnson City','tx','hotel','standing',30.27781,-98.41215,'exact','open','walk','','1880s',
'James Polk Johnson built this hotel in the 1880s and named it for his daughter. One account dates it about 1880 and says it was meant for cattle drivers passing through. It became the Adams Hotel in 1929, and later held a lawyer\'s office and an antique store before it was '
'restored as an inn.',
look='Two stories with a porch along the front on each floor. The restoration kept a beaten-in door sill and the small bedrooms upstairs.',
accn='201 North Nugent Avenue, facing the square. A working inn and event house; see the front from the sidewalk.',
links=[TE('MichaelBarr/Saving-Pearl-Hotel-Johnson-City.htm'),L('KVUE','https://kvue.com/article/news/local/historic-johnson-city-hotel-restored/269-4622d6d0-e0dd-4b8b-b201-076fc8da311c'),JPJ],
brick='?',hours='?',stars='2'),

N('science-mill-johnson-city-tx','Johnson City feed mill (Science Mill)','Johnson City','tx','mill','standing',30.27644,-98.41220,'exact','open','walk','','1880, 1901, 1930s',
'James Polk Johnson started a steam grist mill and cotton gin here in 1880. It became a flour mill in 1901 and an electric feed mill in the 1930s, and grew the pile of metal-clad towers and tanks that still marks the town. It closed in the 1980s, '
'sat empty for about 20 years, and opened again as a science museum.',
look='A jumble of corrugated metal walls and silver grain tanks beside the visitor center. Some of the exhibits are inside the silos.',
accn='A science museum at 101 South Lady Bird Lane; there is a charge. The outside can be seen from the street at any time.',
links=[L('Science Mill','https://www.sciencemill.org/'),TT('hill-country-science-mill'),L('SAH Archipedia essay on Johnson City','https://sah-archipedia.org/node/6173'),TE('TexasHillCountryTowns/JohnsonCityTexas.htm')],
brick='?',hours='Wed–Sat 10–4',stars='3'),

N('withers-spaulding-store-johnson-city-tx','Withers and Spaulding General Store','Johnson City','tx','shop','standing',30.27649,-98.41183,'exact','open','walk','','1909–1925',
'Two partners ran a general store here from April 1909 to December 1915, and W. E. Withers went on alone until 1925. The first store was wood and a stone one took its place. Lyndon B. Johnson gave it to the National Park Service in December 1972.',
look='The store has been put back to the way it looked about 1915 to 1920.',
accn='East Main Street at South Lady Bird Lane. It holds a Park Service exhibit and the town\'s visitor center; no page read gives the hours.',
links=[L('National Park Service','https://www.nps.gov/places/000/withers-and-spauldings-general-store.htm'),HM(248547)],
brick='?',hours='?',stars='2'),

N('johnson-settlement-johnson-city-tx','Johnson Settlement','Johnson City','tx','farm','standing',30.27416,-98.41679,'exact','public','walk','','1856–1884',
'Sam Ealy Johnson and his brother Tom settled here in the late 1850s and from 1868 to 1871 bought cattle on credit and drove them up the Chisholm Trail to Kansas. Sam was the grandfather of President Lyndon B. Johnson. Later owners '
'built the barns: their nephew James Polk Johnson one of them, and John Bruckner, an immigrant from Germany, the other in 1884.',
look='A log cabin in two halves with an open passage between them, the west half built in 1856 and the east about 1868. Past it are the James Polk Johnson barn, the stone Bruckner barn built in the German manner, a cooler house, a windmill and a water tank.',
accn='Part of Lyndon B. Johnson National Historical Park. An easy path of less than a mile, there and back, starts at the visitor center; there is a pull-off on US 290 too. The page with the hours could not be read.',
links=[SETT,L('National Park Service: Bruckner Barn','https://www.nps.gov/places/000/bruckner-barn.htm'),HM(236512),HM(236513)],
brick='no',builder='John Bruckner',archw='National Park Service, for the stone barn of 1884',th=[30.27411,-98.41058],thn='Lot at the national park visitor center',stars='3'),

# ---------------------------------------------------------------- West and north
N('hye-post-office-store-tx','Hye Post Office and General Store','Hye','tx','shop','standing',30.24245,-98.57013,'exact','open','drive','','1904',
'Hiram Brown, called Hye, started a store here in 1880, got a post office in 1886 and gave the place his nickname. This is his building of 1904. Lyndon B. Johnson mailed his first letter here when he was four, and in 1965, when he was president, '
'his Postmaster General was sworn in here.',
look='A false front of pressed metal, with a make-believe balustrade along the top. Inside are the pressed-metal ceiling, the pine floor and a working post office behind iron bars.',
accn='10261 West US 290, between Johnson City and Stonewall. A restaurant and tasting room share the building with the post office. No page of theirs that was read gives the hours.',
links=[HM(212042),L('SAH Archipedia, Buildings of Texas','https://archipediavm.upress.virginia.edu/buildings/TX-01-BT17'),L('Texas Highways','https://texashighways.com/travel/say-hi-to-hye/'),L('Hye Market','https://www.hyemarket.com/')],
brick='?',hours='?',stars='3'),

N('round-mountain-stagecoach-inn-tx','Round Mountain Stagecoach Inn and stable','Round Mountain','tx','tavern','standing',30.42800,-98.33981,'exact','view','drive','','1874',
'A stop on the stage line from Austin to Llano, built and run by Elitha Smith Martin and her son David. The Odd Fellows paid for a second floor on the stone stable in 1882, and the town used that room for voting, dances, lodge nights and church. The post '
'office was at the inn until 1896.',
look='Two tall stories of local limestone under a tin roof, with woodwork of cypress from nearby Cypress Mill. The stone stable has a roof that slopes on all four sides. It was falling down in the 1970s, and its west wall was rebuilt in 1973.',
accn='A private home at 426 East RR 962. The buildings stand back from the road among trees, so little may show from it. Do not go in.',
links=[L('National Register form (PDF)','https://nara-media.s3.amazonaws.com/electronic-records/rg-079/NPS_TX/78002896.pdf'),L('Texas Historical Commission: National Register listing','https://atlas.thc.texas.gov/Details/2078002896'),THC(5031003231)],
brick='no',builder='Elitha Smith Martin',archw='National Register form: built and run by her with her son David',stars='3'),

N('thorp-arrastre-round-mountain-tx','Gideon Thorp\'s Arrastre','Round Mountain','tx','mine','traces',30.43842,-98.35122,'area','view','drive','','late 1880s',
'An arrastre is a crude ore mill that the Spanish brought to Texas: a trough of stone with a millstone dragged through it by an animal. In the late 1880s a rancher paid for Gideon Thorp\'s supplies to find out if there was gold on Walnut Creek, and Thorp carved his mill straight into '
'the sandstone bed so that the creek would wash the crushed rock. Nobody knows if he found any. A geologist had said in 1866 that the glitter was mica.',
look='The state marker, by Round Mountain Cemetery, says the trough can still be seen in the creek bed but does not say where. It may be some way off.',
accn='The marker is on Round Mountain Cemetery Road and can be read from there. The creek is likely private land and no public way to the trough was found.',
links=[HM(244565)],conf='mixed',brick='no',builder='Gideon Thorp',archw='state historical marker',stars='2'),

N('jones-rock-house-pedernales-falls-tx','Jones Spring rock house','Pedernales Falls State Park','tx','house','ruins',30.29337,-98.22931,'area','public','hike','','1870s or 1880s',
'Walls of a settler\'s stone house by a spring in the woods. T. J. Trammell probably built it, either in the early 1870s or after 1879. D. G. and Nannie Jones bought the place in about 1885 and had left it by 1899.',
look='The ruined house, a field walled in with stones just west of it, and the spring that both families lived by.',
accn='In Pedernales Falls State Park, which is state land, at 2585 Park Road 6026. The Jones Spring Trail goes to it. There is an entrance charge, the gates are shut from 10 p.m. to 8 a.m., and it is best to reserve a day pass.',
links=[L('Texas Parks and Wildlife: trails','https://tpwd.texas.gov/state-parks/pedernales-falls/trails-info'),L('Texas Parks and Wildlife: Pedernales Falls State Park','https://tpwd.texas.gov/state-parks/pedernales-falls'),L('Texas Parks and Wildlife: archeology of the park (PDF)','https://tpwd.texas.gov/publications/pwdpubs/media/pwd_bk_p4507_0026m.pdf')],
brick='no',stars='3'),

# ---------------------------------------------------------------- Leads in other Texas counties
N('old-bandera-courthouse-and-jail-tx','Old Bandera courthouse and jail','Bandera','tx','jail','standing',29.72493,-99.06913,'site','view','walk','','1868 or 1869, 1881',
'Bandera County bought a two-story stone store in 1877 and used it as the courthouse until the present one was finished in 1891. The little jail beside it was added in 1881 to a design by Alfred Giles.',
look='The jail is one story of rock-faced stone with a parapet notched like a castle wall. The old courthouse next to it is of local stone with cypress floors.',
accn='200 12th Street, about a quarter mile southeast of the present courthouse. See them from the street. SAH Archipedia calls the jail a county museum, but no page giving hours was found.',
links=[HM(130354),NODE(48347),L('Wikipedia','https://en.wikipedia.org/wiki/Bandera_County_Courthouse_and_Jail')],
brick='no',arch='Alfred Giles',archw='SAH Archipedia, for the jail of 1881',stars='3'),

N('old-austin-county-jail-bellville-tx','Old Austin County Jail','Bellville','tx','jail','standing',29.94938,-96.25761,'exact','open','walk','','1896',
'A jail in the shape of a small castle, put up in 1896 for $19,970 by the Pauly Jail Building Company of St. Louis. The gallows inside was used once, in 1901. Prisoners were kept here until about 1980.',
look='Dark red brick over a base of rough limestone, with limestone trim and round turrets hanging from the corners.',
accn='36 South Bell Street, now the Austin County Jail Museum.',
links=[L('Austin County: museums','https://www.austincounty.com/page/austin.Museum'),HM(125600),NODE(48462)],
brick='yes',bcol='red',hours='Sat 11–3',arch='Pauly Jail Building Company',builder='F. B. and W. S. Hull',archw='SAH Archipedia',stars='3'),

N('old-brown-county-jail-brownwood-tx','Old Brown County Jail','Brownwood','tx','jail','standing',31.72363,-98.98106,'exact','open','walk','','1902–1903',
'Brown County wanted a jail that looked like one and got a castle with a five-story tower. Work ran from January 1902 to June 29, 1903. It held prisoners until 1981 and was turned over to the county museum the next year.',
look='Rough-faced stone towers rising over a side street of the downtown. SAH Archipedia calls the stone limestone; the historical society says local sandstone.',
accn='212 North Broadway. Guided tours are given with admission to the Brown County Museum of History across the street.',
links=[L('Brown County Museum of History','https://browncountymuseum.org/'),L('Brown County Historical Society','https://browncountyhistory.org/historyjail.html'),NODE(84868)],
brick='no',hours='Thu–Sat 10–4',builder='Youngblood Brothers; Martin, Moodie and Company',archw='SAH Archipedia and the Brown County Historical Society',stars='3'),

N('old-crockett-county-jail-ozona-tx','Old Crockett County Jail','Ozona','tx','jail','standing',30.71145,-101.20008,'site','view','walk','','1892',
'Built a year after the county was organized, by Z. D. Gafford of San Angelo, in stone quarried just north of it. The tower may have been meant for hangings, but no gallows was ever put in. About 1915 the children of Ozona came to the jail for piano lessons from the '
'sheriff\'s wife.',
look='A square stone jail with a tower, tucked behind the Baptist church and beside the fire station.',
accn='County ground near the courthouse. See it from outside; nothing was found that says it opens.',
links=[HM(116730)],brick='no',builder='Z. D. Gafford',archw='state historical marker: contractor',stars='2'),

N('old-archer-county-jail-archer-city-tx','Old Archer County Jail','Archer City','tx','jail','standing',33.59649,-98.62422,'exact','view','walk','','1910',
'Three stories of rough brown sandstone under red tile roofs, finished in September 1910. The sheriff\'s family lived on the ground floor and the cells were above, with a gallows that was never used. The first prisoner had stolen a horse; '
'more than 8,000 came after him before it closed in 1974.',
look='Two short towers and a porch, a block north of the courthouse in the home town of the novelist Larry McMurtry.',
accn='Closed. It was the county museum until about 2017. The county sold it to a nonprofit in 2020, which plans to restore it and give tours. See it from the street.',
links=[HM(187143),NODE(84470),L('CultureMap','https://austin.culturemap.com/news/real-estate/01-24-20-historic-jail-archer-city-for-sale-5K-larry-mcmurtry-bids'),L('Olney Enterprise','https://www.olneyenterprise.com/node/199981')],
brick='no',stars='3'),

N('old-briscoe-county-jail-silverton-tx','Old Briscoe County Jail','Silverton','tx','jail','standing',34.47392,-101.30294,'exact','open','walk','','1894',
'Horse-drawn wagons brought the stone up from Tule Canyon, and it was cut by hand. The marker says 1894; a state travel page says 1892. Sheriffs\' families lived downstairs and paid rent, and in the First World War Red Cross workers sewed there.',
look='A small two-story stone block at the northeast corner of the courthouse lawn, with the cells still upstairs.',
accn='Now the Old Jail Museum. No page that was read gives hours, so ask at the courthouse beside it.',
links=[HM(99868),TT('old-jail-museum-4')],brick='no',hours='?',stars='2'),

N('old-comanche-county-jail-tx','Old Comanche County Jail','Comanche','tx','jail','standing',31.89760,-98.60637,'exact','view','walk','','1903',
'A fortress of heavy rough-faced stone with notched parapets, built in 1903 by Martin and Moodie. In 1948 the gabled roof was cut down flat and the stonework above the cornice taken off. The low wing beside it came about 1950.',
look='Even with its top gone it looks like a fort. In the low wing the openings were filled with block and ironwork to make more cells.',
accn='301 West Central Avenue. See it from the sidewalk. What it is used for now was not found.',
links=[L('National Register form, Comanche historic district (PDF)','https://atlas.thc.texas.gov/NR/pdfs/100009117/100009117.pdf')],
brick='no',builder='Martin and Moodie',archw='National Register form for the Comanche historic district',stars='2'),

N('old-bastrop-county-jail-tx','Old Bastrop County Jail','Bastrop','tx','jail','standing',30.10911,-97.31847,'exact','view','walk','','1891–1892',
'Eugene T. Heiner gave this jail tan brick walls, red brick trim and a mansard roof at one end, so that it looks more like a big Victorian house. It held prisoners until 1974 and several were hanged here.',
look='A cornice of pressed metal and bands of red brick on tan. A hook for hangings is said to be still there on the second floor.',
accn='801 Pine Street, beside the courthouse. See it from the sidewalk. What it is used for now was not found.',
links=[HM(126757),L('Visit Bastrop','https://www.visitbastrop.com/listing/old-county-jail-and-bastrop-county-courthouse/875/'),TE('Jails/Bastrop-Texas-Bastrop-County-Jail.htm')],
brick='some',bcol='mixed',arch='Eugene T. Heiner',builder='Martin, Byrne and Johnston',archw='state historical marker',stars='3',
apart='bastrop-county-courthouse-bastrop: the courthouse is a separate building beside it'),

N('old-burnet-county-jail-tx','Old Burnet County Jail','Burnet','tx','jail','standing',30.75786,-98.22626,'exact','open','walk','','1884',
'Built in 1884 of rock hewn by hand, with the sheriff\'s apartment below and the cells above. The county library was started on the second floor. Prisoners were kept here until 1982.',
look='A solid stone building just off the northeast corner of the courthouse square.',
accn='109 South Pierce Street. It was restored and opened again in 2022 as a museum and visitor center. No page that was read gives the hours.',
links=[THC(5053009708),HM(285447),L('Hill Country Passport','https://www.hillcountrypassport.com/current/article/33172/historic-jail-gets-new-life')],
brick='no',hours='?',stars='2'),

N('coleman-courthouse-bell-monument-tx','Bell and cornerstone of the 1884 courthouse','Coleman','tx','curio','standing',31.83121,-99.42321,'site','public','walk','','1884',
'Coleman still has its stone courthouse of 1884, but nobody can see it: in 1951 and 1952 it was rebuilt inside a plain modern shell of brick. What was left over, the great bell and the cornerstone, was put in a monument on the lawn.',
look='The bell and the cornerstone together in one monument, at the southwest corner of the courthouse grounds. The words on the cornerstone were not found in any source.',
accn='The courthouse lawn at Live Oak and West Streets, open ground.',
links=[HM(94465),L('Courthouses.co','https://courthouses.co/?p=13575'),TE('TOWNS/Coleman/Coleman-County-Courthouse-Coleman-Texas.htm')],
brick='?',stars='1'),
]

PIN_NOTES={
 'blanco-historic-district-tx':'On Main Street at the northwest corner of the old courthouse square.',
 'old-rock-garage-blanco-tx':'The building with a roof running out over the forecourt at the address point of 413 3rd Street, seen on the satellite picture.',
 'old-blanco-county-jail-1877-blanco-tx':'A small building standing by itself behind the restaurant, seen on the satellite picture where the sources put the jail. It could not be made out for certain from above.',
 'adrian-edwards-conn-house-blanco-tx':'The middle of the building as OpenStreetMap maps it at the address point of 503 3rd Street.',
 'blanco-methodist-church-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'blanco-state-park-ccc-tx':'The pavilion as OpenStreetMap maps it.',
 'amenthal-blanco-tx':'The house nearest the address point of 819 River Road. Two houses stand close together there and the stone one could not be told for certain from above.',
 'twin-sisters-dance-hall-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'st-marys-help-of-christians-twin-sisters-tx':'The small building at the front of the graveyard, seen on the satellite picture at the state marker.',
 'peyton-colony-lime-kiln-tx':'The position the Texas Historical Commission gives for the marker, beside a pull-off on FM 165. The bare-ground laser picture shows a small deep round hole with a rim there, most likely the kiln.',
 'mt-horeb-church-peyton-colony-tx':'The larger of two buildings at the address point of 593 Peyton Colony Road, seen on the satellite picture beside the state marker.',
 'blanco-county-jail-johnson-city-tx':'The square building with a four-sided roof at the corner of Pecan Drive and Avenue G, seen on the satellite picture beside the state marker.',
 'james-polk-johnson-building-johnson-city-tx':'The middle of the building as OpenStreetMap maps it as Johnson City Bank.',
 'pearl-hotel-johnson-city-tx':'The building at the address point of 201 North Nugent Avenue, seen on the satellite picture.',
 'science-mill-johnson-city-tx':'The middle of the mill as OpenStreetMap maps it under its own name.',
 'withers-spaulding-store-johnson-city-tx':'The middle of the building as OpenStreetMap maps it at 100 East Main Street, beside the marker.',
 'johnson-settlement-johnson-city-tx':'The log cabin as OpenStreetMap maps it.',
 'hye-post-office-store-tx':'The middle of the building as OpenStreetMap maps it at 10261 US 290.',
 'round-mountain-stagecoach-inn-tx':'The larger of two roofs at the National Register position, seen on the satellite picture. The square roof to the northwest is likely the stable.',
 'thorp-arrastre-round-mountain-tx':'The state marker by Round Mountain Cemetery. The place of the trough in Walnut Creek is not given.',
 'jones-rock-house-pedernales-falls-tx':'Jones Spring as OpenStreetMap maps it. The house is said to be by the spring; the walls could not be made out under the trees or on the bare-ground laser picture.',
 'old-bandera-courthouse-and-jail-tx':'The position of the state marker, between the two buildings at 200 12th Street. Which roof is the jail could not be told from above.',
 'old-austin-county-jail-bellville-tx':'The building with notched walls seen on the satellite picture at 36 South Bell Street.',
 'old-brown-county-jail-brownwood-tx':'The middle of the building as OpenStreetMap maps it at 212 North Broadway.',
 'old-crockett-county-jail-ozona-tx':'A small square roof between the church and the fire station, seen on the satellite picture beside the state marker.',
 'old-archer-county-jail-archer-city-tx':'The red tiled roof seen on the satellite picture a block north of the courthouse, beside the state marker.',
 'old-briscoe-county-jail-silverton-tx':'The middle of the building as OpenStreetMap maps it under the name The Jailhouse Museum.',
 'old-comanche-county-jail-tx':'The building with notched walls seen on the satellite picture at 301 West Central Avenue.',
 'old-bastrop-county-jail-tx':'The middle of the building as OpenStreetMap maps it at 801 Pine Street.',
 'old-burnet-county-jail-tx':'The middle of the building as OpenStreetMap maps it under its own name.',
 'coleman-courthouse-bell-monument-tx':'The position of the monument as the Historical Marker Database gives it, on the lawn south of the courthouse.',
}
