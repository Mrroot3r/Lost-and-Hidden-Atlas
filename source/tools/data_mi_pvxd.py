#!/usr/bin/env python3
# Alpena County, Michigan (Alpena, Ossineke, Leer, Rockport and the wrecks off Thunder Bay), batch mi_pvxd, December 2026, with
# five county buildings elsewhere in northern Michigan that had waited in the leads list. Sources: NOAA's Thunder Bay National
# Marine Sanctuary pages, National Register records and forms, SAH Archipedia, the Historical Marker Database, The Alpena News,
# the Besser Museum, Temple Beth-El, Dinosaur Gardens, the Alpena visitors bureau, Courthouses.co and Wikipedia.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def SAH(n,t): return L('SAH Archipedia: '+t,'https://sah-archipedia.org/buildings/MI-01-AL%d'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def NOAA(s,t): return L('NOAA, Thunder Bay sanctuary: '+t,'https://thunderbay.noaa.gov/shipwrecks/%s.html'%s)
def REC(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def NEWS(p,t): return L('The Alpena News: '+t,'https://www.thealpenanews.com/'+p)

BUOY=('Open water in the Thunder Bay National Marine Sanctuary. The sanctuary sets mooring buoys on its popular wrecks for the '
 'season, roughly mid-May to the start of October. Wrecks and everything on them are protected: look, and take nothing. ')

BATCH={'key':'mi_pvxd','label':'Michigan: Alpena County','added':'2026-12-27 08:07'}

PLACES=[
N('dinosaur-gardens-ossineke','Dinosaur Gardens','Ossineke','mi','curio','standing',44.91526,-83.44015,'site','open','walk','','c.1935–1967',
'Paul Domke bought this patch of cedar swamp on the Devils River in 1930 and spent more than thirty years filling it with '
'life-size dinosaurs. The first display was started in 1935 and finished in 1936, and the park was first called Paul '
'Domke\'s Garden and Prehistoric Zoo. The skins are a mix that Domke worked out with a chemist from the Huron Portland Cement plant in Alpena: '
'cement, sand, lime and liquid asphalt laid over metal lath on steel frames.',
look='A walk of about half a mile through woods, with a footbridge over the river. The animals stand among the trees: the '
'park\'s own page says more than 25 of them, the local newspaper 27. The Brontosaurus has an inside, with a display about its heart, '
'and a statue of Jesus holding a globe stands near the entrance. One dinosaur is by another maker.',
hook='A swamp full of 1930s cement dinosaurs, one of them with an inside.',
accn='11160 US 23 South, with parking lots on the road. A private attraction with a gift shop. No hours were '
'found on the pages read, so check before driving far.',
links=[L('Dinosaur Gardens: history','https://dinosaurgardensllc.com/history'),NEWS('life/2025/06/dinosaur-gardens-celebrating-90-years-in-ossineke/','Dinosaur Gardens at 90'),W('Dinosaur Gardens')],
th=[44.91461,-83.44033],thn='South parking lot, US 23',hours='?',brick='no',arch='Paul Domke',archw='The park\'s own history page and The Alpena News name Paul Domke as the maker of the dinosaurs',stars='4'),

N('babe-blue-ox-paul-bunyan-ossineke','Babe the Blue Ox and Paul Bunyan','Ossineke','mi','curio','standing',44.90208,-83.44327,'site','view','drive','','1938 and 1953',
'Two roadside giants who used to live in another town. Walter Hayden made Babe in 1938, about ten feet tall and '
'white; the ox was painted blue in 1950. Paul Domke of the Dinosaur Gardens up the road made the 25-foot Paul Bunyan in 1953. '
'Both were moved here from Spruce in 2006 and repainted the next year.',
look='The pair stand beside US 23 across from the grocery store. Paul has a loudspeaker hidden under his shirt pocket.',
accn='Beside the road at East Nicholson Hill Road and US 23. See them from the roadside; the grocery store\'s lot is across the road.',
links=[L('RoadsideArchitecture.com: Bunyan statues in Michigan','http://www.roadarch.com/bunyans/mi.html')],
conf='mixed',brick='no',arch='Walter Hayden; Paul Domke',archw='RoadsideArchitecture.com: Babe by Walter Hayden in 1938, Paul Bunyan by Paul Domke in 1953',stars='3'),

N('katherine-v-fishing-tug-alpena','Fishing tug Katherine V','Alpena','mi','water','standing',45.08132,-83.44923,'site','open','walk','','1928',
'A wooden Great Lakes fishing tug, high and dry behind a museum. Henry Vincent of Rogers City built it in 1928 '
'for Charles Vogelheim, who named it for his wife and daughter, and it set nets in Lake Huron until about 1970. Sold in 1973 to be made into a yacht that was never made, it came back to the family, was given to the museum in 2001 and '
'was restored by 2019. It is believed to be the last wooden fishing tug of its kind still in one piece.',
look='The whole boat, out of the water on the museum grounds. Visitors can walk round and onto the outside of it; the inside is shown only at special events.',
accn='On the grounds of the Besser Museum, 491 Johnson Street. The museum is open Monday to Saturday, 10am to 4pm.',
links=[W('Fishing Tug Katherine V'),REC('03000622'),L('Besser Museum','https://bessermuseum.org/')],
brick='no',builder='Henry Vincent',archw='Wikipedia, from the National Register nomination: built by Henry Vincent of Rogers City',hours='Mon to Sat 10am to 4pm, closed Sundays',stars='3'),

N('besser-museum-village-alpena','Besser Museum\'s old buildings','Alpena','mi','town','standing',45.08160,-83.44810,'site','open','walk','','1870s–1912',
'Five old buildings from around the county, gathered behind the Besser Museum from 1971 on. The McKay cabin of 1898 came from '
'Wilson Township. The Maltz Exchange Bank, for a business begun in 1872, is said to have served first as a customs house. The Green School of 1895 had one '
'room and pupils until 1961, and the Spratt Church of 1912 arrived in 1990.',
look='A cluster of small buildings on the lawn north of the museum: cabin, bank, one-room school and country church, with the 1928 fishing tug Katherine V '
'nearby. Which buildings can be entered on an ordinary day was not said on the page read.',
accn='Behind the museum at 491 Johnson Street, which has its own parking.',
links=[L('Besser Museum: historic outbuildings','https://bessermuseum.org/historic-out-buildings/'),W('Besser Museum for Northeast Michigan')],
hours='Mon to Sat 10am to 4pm, closed Sundays',brick='?',stars='3'),

N('norwegian-lutheran-church-leer','Norwegian Lutheran Church (Leer Lutheran)','Leer','mi','worship','standing',45.19730,-83.71979,'exact','view','drive','','1899–1900',
'A country church built for Norwegian settlers by a German-American carpenter, Joseph Bammel, after the congregation had sent three men to look at the German '
'Lutheran churches of Krakow Township, 15 miles off. The cornerstone was laid on September 7, 1899, and the church was finished in 1900 '
'for $3,000. Until 1922 every service was in Norwegian.',
look='A plain white church on a fieldstone and concrete foundation, 50 feet by 31, with a square bell tower 63 feet tall over the door. The wooden '
'walls are now under vinyl siding. Beside it is the parish house of 1916, which has walls and ceilings of embossed metal panels inside, and a cemetery with '
'graves from 1885. The altar painting of the Crucifixion is by Sarah Kirkeberg Raugland.',
accn='10430 South Leer Road, with a parking lot. Church property and still in use: look from the road and the churchyard. Service times were not found.',
links=[L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/18a947d1-e5a1-4cdc-95d9-66da9f261fff'),REC('13000478'),HM(233696,'Norwegian Lutheran Church'),W('Leer Lutheran Church')],
th=[45.19720,-83.71975],thn='Church parking lot',brick='no',builder='Joseph Bammel',archw='The National Register form names Joseph Bammel, a carpenter and builder of Alpena; the record also lists John Bruski',stars='3'),

N('temple-beth-el-alpena','Temple Beth-El','Alpena','mi','synagogue','standing',45.05940,-83.43630,'exact','view','drive','','c.1889, a temple from 1891',
'A small wooden synagogue that arrived by road. A congregation formed around 1890 bought the building for $1,100 in February 1891 and '
'had it moved to White Street from Hitchcock Street. It is one of the few synagogues in the country still at work in a '
'building of the 1800s.',
look='A small frame building in a row of houses. Inside, by the temple\'s own account, are an eternal light of iron and frosted glass, a foot-pumped organ '
'and an old desk that serves as the reading table. The congregation\'s cemetery of 1875 is a separate corner of the city\'s cemeteries off Washington Avenue, '
'with two stone columns at its gate.',
accn='125 East White Street. The congregation says visitors are welcome; no service times were found, so ask first. Otherwise look from the sidewalk.',
links=[L('Temple Beth-El: history','https://templebethelalpena.org/history/'),NEWS('life/2025/02/historic-jewish-temple-still-active-in-alpena/','the temple today'),W('Temple Beth El (Alpena, Michigan)')],
brick='no',stars='3'),

N('maltz-opera-house-alpena','Maltz Opera House (State Theatre)','Alpena','mi','theatre','standing',45.06292,-83.43176,'exact','view','drive','','1925',
'The second Maltz on the spot. The first, on an upper floor of the banker George Maltz\'s business block, opened in November 1879 and burned in '
'January 1925, months after a costly refit. Its replacement of the same year was built in concrete and steel so that it could not burn. It '
'was renamed the State in 1955, cut into three screens and closed in 2020.',
look='The front on Second Avenue, with its upper windows bricked up by one visitor\'s account. When new owners took out the partitions in 2021 they found the '
'original plaster statues and wall paintings behind them.',
accn='204 to 206 North Second Avenue. Private and under restoration as a live theater. One theater guide lists it as open again; no program was found, so '
'look from the sidewalk.',
links=[W('Maltz Opera House'),NEWS('opinion/editorials-and-columns/2021/05/a-new-chapter-at-the-maltz','a new chapter at the Maltz'),L('Cinema Treasures: Maltz Opera House','https://cinematreasures.org/theaters/25494')],
conf='mixed',brick='?',stars='2'),

N('alpena-city-hall','Alpena City Hall','Alpena','mi','gov','standing',45.06169,-83.43037,'exact','view','drive','','1904–1908',
'A town that made cement built its city hall of Indiana limestone, and there were complaints. The council chose Bedford stone in 1904 over the local '
'limestone and concrete, and the building was finished in 1908 to plans by Clark and Munger of Bay City. Richard Collins of Alpena was the contractor.',
look='Two stories of light yellow-brown stone on a high rough basement, under red tile. A porch with Ionic columns and a pediment '
'stands on arched piers in the middle. SAH Archipedia calls it a small cousin of the Massachusetts State House in Boston. The cupola came off in the 1950s.',
accn='208 North First Avenue, on Government Square. City offices, open weekdays. Look from the street, or go in on city business.',
links=[SAH(3,'City Hall'),HM(121900,'Alpena City Hall')],
brick='no',arch='Clark and Munger',builder='Richard Collins',archw='SAH Archipedia and the state marker name both',stars='3'),

N('alpena-federal-building','Federal Building','Alpena','mi','gov','standing',45.06265,-83.43048,'exact','view','drive','','1911–1912',
'The old post office on the river, built in 1911 and 1912 and used for the mail from 1913 until the middle 1950s. '
'It is one of three pale classical buildings on Government Square, which was laid out on City Beautiful lines.',
look='Smooth limestone over brick. The ground floor has round-arched windows with keystones and fanlights; above are paired '
'windows between flat Doric columns, then a bracketed cornice and a balustrade. The county library\'s archive describes vaulted '
'ceilings, Corinthian pilasters and iron grilles inside.',
accn='145 Water Street. Look from the street. Who uses it now was not checked.',
links=[SAH(4,'Federal Building'),L('Northeast Michigan photograph archive: Federal Building, 1912','https://nemoha.org/3174849/data')],
brick='no',stars='2'),

N('alpena-memorial-hall-armory','Memorial Hall (National Guard Armory)','Alpena','mi','gov','standing',45.06223,-83.42992,'exact','view','drive','','1919–1922',
'Alpena\'s memorial to its First World War soldiers is a huge hall of local cement. County people paid for it, the Huron Portland Cement Company gave the cement, and '
'Aaron H. Gould and Son drew it with a gymnasium, an auditorium and rooms for veterans and boys\' clubs. The state took it over for the '
'National Guard in 1959.',
look='A wide, severe concrete front of seven parts, with pairs of flat Doric columns between giant arched windows.',
accn='201 Water Street, beside the Federal Building and City Hall. Look from the street. What it is used for now was not checked.',
links=[SAH(5,'Memorial Hall')],
brick='no',arch='Aaron H. Gould and Son',archw='SAH Archipedia',stars='2'),

N('st-bernard-church-alpena','St. Bernard Catholic Church','Alpena','mi','worship','standing',45.06488,-83.43698,'exact','view','drive','','1884',
'One parish became three here. Alpena\'s Catholics laid the foundation of a stone church in 1880, and about three years later they divided: the French kept '
'that building as St. Anne, the Poles began St. Mary, and the Irish kept the old name and records and finished this church in 1884. '
'The state marker calls it the oldest Catholic parish between Bay City and Cheboygan.',
look='A church on Chisholm Street, on the edge of downtown. The sources disagree on what it is made of: one calls it stone, another brick.',
accn='322 West Chisholm Street. Part of a merged Catholic parish. Look from the street; no Mass times were found for this church.',
links=[HM(121899,'St. Bernard Catholic Church'),L('Alpena visitors bureau: St. Bernard marker','https://www.visitalpena.com/?p=3396'),NEWS('news/local-news/2015/04/celebrating-alpena-s-catholic-history','Alpena\'s Catholic history')],
conf='mixed',brick='?',stars='2'),

N('bingham-school-alpena','Bingham School','Alpena','mi','school','standing',45.06254,-83.44193,'exact','view','drive','','1935–1936',
'A Depression school that replaced three worn-out ones. The federal Works Progress Administration paid $81,000 of an '
'estimated $180,000, and Joseph C. Goddeyne drew the plans. It closed in 1982, held a charter school from 2004 to 2015, and opened again '
'in July 2025 as 35 apartments for older people, 16 of them in a new addition.',
look='Two stories of red brick with pale limestone trim, in the style called Collegiate Gothic. Two entrance bays step forward, with '
'five very large windows between them for the old gymnasium. The gym and the old halls were kept in the conversion.',
accn='555 South Fifth Avenue. Private apartments: look from the sidewalk.',
links=[W('Bingham School (Alpena, Michigan)'),NEWS('news/2025/07/bingham-apartments-grand-opening-draws-crowd','the school reopens as apartments')],
brick='yes',bcol='red',arch='Joseph C. Goddeyne',builder='Spence Brothers',archw='Wikipedia, from the National Register nomination',stars='2'),

N('herman-besser-house-alpena','Herman and Hattie Besser House','Alpena','mi','house','standing',45.05996,-83.43773,'exact','view','drive','','1923',
'The first house built of split-face concrete block, by the family whose machines made concrete block an everyday thing. '
'Herman Besser began in Alpena with a stave and shingle mill, turned to block machines with his son Jesse in 1904, and in 1923 '
'built his own house out of the trial pieces of a block broken open to look like rough stone.',
look='A two-story bungalow under a long side roof with big dormers. Some of the blocks were made with red pigment and mark out the corners, the porch columns and the basement. '
'Three small flat-topped houses of the same block, built in 1923 and 1924, are at 707, 711 and 715 West Washington Avenue.',
hook='The trial pieces of a new kind of concrete block, built into a house.',
accn='403 South Second Avenue. A private home, as are the three on Washington Avenue: look from the sidewalk only.',
links=[W('Herman and Hattie (Ely) Besser House'),SAH(10,'Besser House'),SAH(11,'Concrete Block Houses')],
brick='no',stars='3'),

N('charles-henry-house-alpena','Charles R. Henry House','Alpena','mi','house','standing',45.05753,-83.43666,'exact','view','drive','','1902–1904',
'A house of stones from the lake. The local mason Owen Fox built it between 1902 and 1904 for the lawyer and newspaper publisher Charles R. Henry, '
'with stones taken from the bottom of Lake Huron and from the point across the bay, set in Alpena cement.',
look='Rough round fieldstones in walls about a foot and a half thick, with a round tower and a big porch that has a turret of its own. It faces Thunder Bay.',
accn='303 South State Avenue. Private: look from the sidewalk.',
links=[SAH(8,'Charles R. Henry House')],
brick='no',builder='Owen Fox',archw='SAH Archipedia: Owen Fox, a local stonemason and contractor, built the house',stars='3'),

N('comstock-house-alpena','Comstock House','Alpena','mi','house','standing',45.05732,-83.43691,'exact','view','drive','','1892',
'A lumber family\'s house, made to show what wood can do. The contractor Fred A. Wilson built it in 1892 for Joseph and Louise Comstock, of a family in lumber and '
'banking. Joseph Comstock died two years later.',
look='A three-story eight-sided tower with a band of carved panels, a porch wrapped round the front with fine '
'spindles and turned posts, and carved sunbursts in the woodwork. The stone Henry House is next door.',
accn='313 South State Avenue. Private: look from the sidewalk.',
links=[SAH(9,'Comstock House')],
brick='no',builder='Fred A. Wilson',archw='SAH Archipedia, which calls Wilson the contractor',stars='3'),

N('alpena-flour-mill','Alpena Flour Mill (Monarch Mill)','Alpena','mi','mill','standing',45.06072,-83.45416,'exact','open','drive','','1914–1916',
'A flour mill where the machines never left. Ground was broken in November 1914, milling began in 1916 as the Monarch Milling Company, and by '
'1920 it was the Alpena Flour Mills, selling Leader and Velvo flour. A small fire in April 1944 did not stop it, and it closed in 1956.',
look='Pulleys, belts, trap doors and chutes run along the ceiling of the main floor, with an elevator housing and a big scale below them, over a rock-walled basement. Coffee is roasted in the '
'back room on a Royal No. 5 machine more than a hundred years old. A flour sifter is upstairs, in what is now a yoga studio.',
hook='Coffee, in among the machinery of a 1916 flour mill.',
accn='633 West Campbell Street, with its own parking lot. A coffee house and lunch place, with displays about the mill, so anyone can go in. Privately owned; there is a state marker by the door.',
links=[HM(233604,'Monarch Mill'),NEWS('life/2024/10/olde-mill-coffee-revives-alpena-flour-mill','the mill as a coffee house'),NEWS('news/local-news/2022/09/rings-passion-for-history-breathes-new-life-into-alpena-flour-mill/','the machinery in the mill'),L('Alpena Flour Mill','https://alpenaflourmill.com/')],
hours='Tue to Sat 6am to 4pm (as of October 2024)',brick='?',stars='3'),

N('arbeiter-hall-alpena','Arbeiter Hall (Nowicki\'s)','Alpena','mi','lodge','standing',45.06998,-83.41991,'exact','view','drive','','1904–1905',
'The German Aid Society\'s hall, now a sausage shop. The society was founded in 1870 and built a hall here in 1891 for $11,000; it burned in 1904 and '
'this one opened in February 1905. The society ended in 1931, and from 1949 the building bottled Coca-Cola.',
look='The shop is on the ground floor. The society\'s ballroom is upstairs, and the shop\'s owners were bringing it back in 2022.',
accn='1224 North Second Avenue, at Hueber Street. A working shop with its own lot. The ballroom is not open as a sight; shop hours were not checked.',
links=[NEWS('news/local-news/2022/02/from-a-german-hall-to-polish-sausage-nowickis-building-has-century-of-stories/','from a German hall to Polish sausage')],
conf='mixed',brick='?',stars='2'),

N('second-avenue-bridge-alpena','Second Avenue Bridge','Alpena','mi','bridge','standing',45.06374,-83.43090,'exact','public','walk','','1939',
'The drawbridge in the middle of town, the fourth crossing on the spot after a wooden bridge of 1864 and two that '
'swung aside for ships. It was authorized in August 1938 and opened to walkers on December 1, 1939, and to cars five days later. Clifford E. Paine was the engineer.',
look='A lifting span with 72 feet of clear water between the piers, wide enough for most lake freighters of its day. River walks pass on both banks, with markers about the '
'ferries and the mills.',
accn='North Second Avenue over the Thunder Bay River. A public street with sidewalks.',
links=[HM(235868,'Second Avenue Bridge'),HM(182328,'Alpena\'s Second Avenue Bridge')],
brick='no',arch='Clifford E. Paine',builder='W. J. Storen Company',archw='The marker at the bridge',stars='2'),

N('downtown-alpena','Downtown Alpena','Alpena','mi','town','standing',45.06222,-83.43333,'site','public','walk','','1867 to the 1920s and later',
'The business streets of a sawmill port that turned to cement and paper. The Alpena Central Historic District was put on the National Register in August 2025: 165 '
'buildings, about two thirds of them counted as historic, the oldest from 1867.',
look='Second Avenue and Chisholm Street hold most of it. Look for the Odd Fellows\' Centennial Building on Chisholm, the Maltz theater, the Spens Block of 1904 at '
'400 North Second (long the Thunder Bay Theatre, closed since fires next door in 2020 and in its own back building in 2023), and the pale group of City Hall, '
'Federal Building and Memorial Hall by the river.',
accn='Public sidewalks, with several city parking lots.',
links=[W('Alpena Central Historic District'),NEWS('life/2024/04/post-fire-clean-up-begins-at-thunder-bay-theatre/','Thunder Bay Theatre after the fire')],
conf='mixed',th=[45.06105,-83.42957],thn='Public Parking Lot 11A, Park Place',brick='?',stars='2'),

N('rockport-quarry-alpena-county','Rockport quarry and ghost town','Alpena Township','mi','mine','ruins',45.20239,-83.38404,'area','public','walk','','1913 to the 1940s or 1958',
'A company town and limestone port that emptied and was left to the woods. A railroad branch was already coming here for stone about 1900. The Great Lakes Stone and Lime Company built the works in 1913, and Kelley Island Lime '
'and Transport bought it in 1922. The visitors bureau says the quarry closed in 1948; another account has stone cut until 1958, the last of it for the Mackinac Bridge.',
look='A 300-acre pit floored with fossils of a Devonian sea, the old loading dock on Lake Huron, rows of pilings, stubs of concrete and steel from the conveyors, and '
'a railroad grade that is now a trail. About a dozen sinkholes lie in the woods beyond, one of them nearly 100 feet deep with water in the bottom.',
hook='A quarry town gone to woods, with fossils you may keep and sinkholes you must not fall into.',
accn='Rockport State Recreation Area, run by the state. A Recreation Passport is needed for a vehicle. There is parking at the foot of the old dock and by the boat launch. Fossils may be kept up to 25 pounds a person a year. Stay back '
'from the sinkhole edges and off the old dock\'s broken parts. A dark sky preserve.',
links=[L('Michigan DNR: Rockport State Recreation Area','https://www.michigan.gov/recsearch/parks/Rockport'),L('Alpena visitors bureau: Rockport Adventure Guide (PDF)','https://www.visitalpena.com/wp-content/uploads/2024/02/Rockport-Adventure-Guide-for-printing.pdf'),L('Michigan Railroads: Rockport Quarry','https://www.michiganrailroads.com/stations-locations/68-alpena-county-04/406-rockport-mi'),L('Nailhed: Rockport and Middle Island','https://www.nailhed.com/2014/12/middle-island-pt-1-strong-as.html')],
conf='mixed',th=[45.20220,-83.38399],thn='Parking at the foot of the old dock',brick='?',stars='4'),

N('wreck-w-p-rend-alpena','Wreck of the W. P. Rend','Alpena','mi','water','water',45.06237,-83.39258,'site','boat','boat','','1888–1917',
'A huge wooden freighter lying in 17 feet of water a mile and a half from the river mouth. James Davidson of West Bay City launched it in 1888. On September 22, 1917 it sprang a leak '
'with a load of crushed limestone aboard, could not be floated again and was left. Nobody died.',
look='The hull is 287 feet long and nearly whole, and its wooden sides, crossed by iron bands, rise close to the surface. A boiler lies on its side near the stern and the stone is still in the holds.',
hook='The sides of a 287-foot wooden ship, almost at the surface.',
accn=BUOY+'By kayak, by small boat, or by snorkel in 17 feet of water. The glass-bottom boat Lady Michigan runs wreck tours of about two hours from 500 West Fletcher Street, May to early October; which '
'wrecks it passes depends on the weather.',
links=[NOAA('w_p_rend','W. P. Rend'),L('Friends of Thunder Bay: Alpena Shipwreck Tours','https://thunderbayfriends.org/index.php/alpena-shipwreck-tours/')],
brick='no',builder='James Davidson',archw='NOAA\'s page for the wreck',stars='3'),

N('gilchrist-fleet-wrecks-alpena','The Gilchrist Fleet','Alpena','mi','water','water',45.06175,-83.36832,'site','boat','boat','','1856–1903',
'A ship graveyard you could almost stand up in. When the Alpena lumberman F. W. Gilchrist moved his sawmill business to Oregon he had no more use for three old schooner barges, the S. H. Lathrop of 1856, the Knight Templar of 1865 and '
'the Light Guard of 1866. They were stripped and run ashore here in 1902 and 1903.',
look='Large pieces of wooden hull, ribs, planks and iron fastenings from at least two of the ships, in 3 to 7 feet of water. Some of it shows from the surface.',
accn='Open water in the Thunder Bay National Marine Sanctuary, in Isaacson Bay by Whitefish Point. No mooring buoy is listed. Come by kayak or small boat from a public landing. The wrecks are protected: look, and take nothing.',
links=[NOAA('gilchrest_fleet','Gilchrist Fleet')],
brick='no',stars='3'),

N('wreck-monohansett-alpena','Wreck of the Monohansett','Alpena','mi','water','water',45.03327,-83.19980,'site','boat','boat','','1872–1907',
'A wooden steam barge that burned within sight of help. On November 23, 1907, sheltering from a gale behind Thunder Bay Island with 900 tons of coal aboard, it caught fire when an '
'oil lantern tipped over. The island\'s lifesaving crew took everyone off.',
look='In 18 feet of water just off the island: wooden hull, boilers and machinery, with the stern and the propeller whole. Linn and Craig built it at Gibraltar, Michigan, in 1872.',
accn=BUOY+'About ten miles out from Alpena, off the lighthouse island. By snorkel or dive from a boat, or on some trips of the glass-bottom boat from Alpena.',
links=[NOAA('monohansett','Monohansett')],
brick='no',builder='Linn and Craig',archw='NOAA\'s page for the wreck',stars='3'),

N('wreck-grecian-thunder-bay','Wreck of the Grecian','Alpena','mi','water','water',44.96832,-83.19985,'site','boat','boat','','1891–1906',
'One of the first steel ore carriers on the lakes, and one of the "fast steel flyers" of the papers of 1891. The Globe Iron Works of Cleveland launched it that year. In June 1906 it struck a rock near Detour, was given a temporary patch, and '
'sank on June 15 when the patch failed on the tow to Detroit. The crew got away in the boats.',
look='A ship 296 feet long, upright, with bow and stern whole and the middle fallen in. The propeller, engine, boilers and deck machinery are still there. The bottom is at 100 feet and the '
'stern deck at 75.',
accn=BUOY+'For trained divers only, from a boat, about nine miles from Alpena.',
links=[NOAA('grecian','Grecian'),REC('100001835')],
brick='no',builder='Globe Iron Works',archw='NOAA\'s page for the wreck',stars='3'),

N('wreck-pewabic-thunder-bay','Wreck of the Pewabic','Alpena','mi','water','water',44.96483,-83.10393,'site','boat','boat','','1863–1865',
'Two sister ships met on Lake Huron on August 9, 1865, and one sank the other. The Pewabic turned into the path of the Meteor and went down in four minutes with 250 tons of Lake Superior copper. NOAA counts at '
'least 35 dead, and other accounts run as high as 125. Salvors went after the copper for a century, and the first few to dive on it died.',
look='A wooden steamer 200 feet long, with the great arches that stiffened its hull still standing, in 165 feet of water. It is a grave.',
accn=BUOY+'For technical divers only. Nothing shows from the surface.',
links=[NOAA('pewabic','Pewabic'),REC('14001096')],
brick='no',builder='Peck and Masters',archw='NOAA\'s page for the wreck',stars='3'),

N('cheboygan-county-jail-sheriffs-house','Old Cheboygan County Jail and Sheriff\'s House','Cheboygan','mi','jail','standing',45.63940,-84.48295,'exact','open','drive','','1880, with cells of 1912',
'Sheriffs and their families lived at the front of this jail for 89 years. Begun in 1880 with seven cells, it sobered up '
'lumberjacks in return for chores; it was condemned in 1911 and sixteen cells were added the next year. The marker outside tells the '
'worst of it: in October 1900 Sheriff Fred Ming forced the Burt Lake Indian people out of their village and deputies stood by while a land speculator burned it.',
look='Red brick, by the account of a courthouse guide. The house is furnished as a sheriff\'s home of the late 1800s and early 1900s, and the cells have been restored. The old courthouse is across the street.',
accn='404 South Huron Street, on the History Center of Cheboygan County\'s grounds (the center gives its address as 427 Court Street). Admission charged. The season\'s dates were not posted when read.',
links=[L('History Center of Cheboygan County: Sheriff\'s House and Jail','https://www.cheboyganhistorycenter.org/museum/sheriffs-house-and-jail/'),HM(121800,'Jail and Sheriff\'s Residence'),L('Courthouses.co: Cheboygan County','https://courthouses.co/?p=24739')],
hours='Wed to Sat 11am to 3pm in season (last tour 2pm); closed in winter',brick='yes',bcol='red',stars='3'),

N('burr-caswell-house-first-mason-county-courthouse','Burr Caswell House (first Mason County Courthouse)','Ludington','mi','house','standing',43.92683,-86.44568,'site','open','walk','','1849',
'A farmhouse that was a whole county government. Burr Caswell, the first settler to stay in the area, built it in 1849, the first frame house in the county. '
'From 1855 to 1861 the court sat on the ground floor, the prisoners were kept in the cellar and the Caswells lived upstairs.',
look='A small two-story wooden house with a little porch, close to where it was built, with the ground floor set out as a courtroom. It is the '
'centerpiece of Historic White Pine Village, an open-air museum of about thirty old buildings.',
hook='Court downstairs, jail in the cellar, family in the bedrooms.',
accn='1687 South Lakeshore Drive, south of Ludington. Run by the Mason County Historical Society, with an admission charge and parking. In 2026 the season ran May 3 to October 17.',
links=[L('Mason County Historical Society: Burr Caswell home','https://masoncountymihistory.org/exhibits/1st-mason-county-courthouse-burr-caswell-home/'),L('White Pine Village: visiting','https://masoncountymihistory.org/white-pine-village'),HM(107044,'First Mason County Courthouse')],
hours='May to mid-October, Tue to Sat 10am to 5pm (last tickets 3:30pm)',brick='no',builder='Burr Caswell',archw='The Mason County Historical Society: Burr Caswell built it himself in 1849',stars='3'),

N('old-mackinac-county-courthouse-mackinac-island','Old Mackinac County Courthouse','Mackinac Island','mi','gov','standing',45.84946,-84.61911,'exact','view','walk','','1839–1840',
'The county seat came to the island in 1838 and stayed until 1882, and this was its courthouse, built in 1839 and 1840. The National Historic Landmark '
'papers for the island call it a typical courthouse of its day. The city has long used it for its police, jail and council.',
look='A white wooden building two stories tall, gable end to the street, with a wooden fan in the gable and a big eight-sided cupola on the roof.',
accn='Market Street at Astor Street, a short walk from the ferry docks. A city building: look from the street. No cars on the island.',
links=[L('National Historic Landmark papers, Mackinac Island (PDF)','https://npgallery.nps.gov/GetAsset/99c4e6c6-d262-44b5-a1d6-0e3550d23109'),L('Courthouses.co: Mackinac County','https://courthouses.co/?p=10625')],
brick='no',stars='3'),

N('presque-isle-county-courthouse-rogers-city','Presque Isle County Courthouse','Rogers City','mi','gov','standing',45.42138,-83.81690,'exact','view','drive','','1882–1883',
'The first courthouse burned in 1881, and Frank Sommer designed and built this one in its place. To make room for it the town moved its first '
'cemetery off the square. The rival town of Onaway built a courthouse of its own in 1908 to win the county seat away, and lost.',
look='Three stories under a mansard roof, red brick below and white wood above, with a wing of 1988 on the northwest side and other additions.',
accn='151 East Huron Avenue. The courts still sit here. Look from the street; the grounds have markers and war memorials.',
links=[HM(123691,'Presque Isle County Courthouse'),L('Courthouses.co: Presque Isle County','https://courthouses.co/?p=10749')],
brick='some',bcol='red',arch='Frank Sommer',builder='Frank Sommer',archw='Courthouses.co gives Frank Sommer as architect and contractor',stars='2'),
]

PIN_NOTES={
'dinosaur-gardens-ossineke':'The Dinosaur Gardens buildings by the river in OpenStreetMap, at the address point; the dinosaurs stand in the trees behind.',
'babe-blue-ox-paul-bunyan-ossineke':'The statue as mapped in OpenStreetMap, across US 23 from the grocery store, by a short loop path at the edge of the woods on the aerial; the figures themselves are too small to make out.',
'katherine-v-fishing-tug-alpena':'The Register coordinate and a mapped shape beside the museum agree to about 15 meters.',
'besser-museum-village-alpena':'The middle of the cluster of small mapped buildings north of the museum.',
'norwegian-lutheran-church-leer':"The mapped church building at 10430 South Leer Road, which agrees with the marker's position.",
'temple-beth-el-alpena':'The mapped building at the address point for 125 East White Street.',
'maltz-opera-house-alpena':'The mapped building at the address point for 204 North Second Avenue.',
'alpena-city-hall':'The mapped city hall building.',
'alpena-federal-building':'The mapped building named as the old post office, at 145 Water Street.',
'alpena-memorial-hall-armory':'The mapped building named as the old Memorial Hall.',
'st-bernard-church-alpena':'The mapped church at 322 West Chisholm Street.',
'bingham-school-alpena':'The mapped school building at 555 South Fifth Avenue.',
'herman-besser-house-alpena':'The mapped house at the address point for 403 South Second Avenue.',
'charles-henry-house-alpena':'The mapped house at the address point for 303 South State Avenue.',
'comstock-house-alpena':'The mapped house at the address point for 313 South State Avenue.',
'alpena-flour-mill':'The mapped mill building at 633 West Campbell Street.',
'arbeiter-hall-alpena':'The pitched-roof part of the building at 1224 North Second Avenue, by eye on the aerial.',
'second-avenue-bridge-alpena':'The mapped bridge over the river.',
'downtown-alpena':"The district's own coordinate, at its center.",
'rockport-quarry-alpena-county':'The foot of the old loading dock, which shows plainly on the aerial; the quarry floor lies inland to the west and the sinkholes are spread through the woods.',
'wreck-w-p-rend-alpena':'The position the sanctuary gives for the wreck.',
'gilchrist-fleet-wrecks-alpena':'The position the sanctuary gives for two of the three ships.',
'wreck-monohansett-alpena':'The position the sanctuary gives for the wreck.',
'wreck-grecian-thunder-bay':"The sanctuary's position for the buoy at the stern.",
'wreck-pewabic-thunder-bay':'The position the sanctuary gives for the wreck.',
'cheboygan-county-jail-sheriffs-house':'The mapped jail building at 404 South Huron Street.',
'burr-caswell-house-first-mason-county-courthouse':'The position of the state marker in front of the house, inside the museum village.',
'old-mackinac-county-courthouse-mackinac-island':'The mapped building at 7374 Market Street.',
'presque-isle-county-courthouse-rogers-city':'The mapped courthouse building.',
}
