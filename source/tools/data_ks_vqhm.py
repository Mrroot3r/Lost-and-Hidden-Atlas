#!/usr/bin/env python3
# Cherokee County, Kansas (Baxter Springs, Galena, Riverton, Lowell, Columbus, West Mineral, Carona, Treece), batch ks_vqhm,
# December 27, 2026, with six places that came out of waiting Kansas courthouse leads (Oberlin, Russell, Coffeyville, Selkirk, Fredonia, Iola).
# Sources: National Register records and forms, Kansas Historical Society listings and nominations, the Historical Marker Database,
# theroute-66.com, the Kansas Geological Survey's GeoKansas pages, Clio, the owners' and museums' own pages. Every pin was looked at on
# the Kansas state aerial of 2024.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
def KH(f,t='State nomination, Kansas Historical Society (PDF)'): return L(t,'https://www.kansashistory.gov/resource/national_register/nominationsNRDB/'+f)
R66G=L('The Route-66: Galena','https://www.theroute-66.com/galena.html')
R66B=L('The Route-66: Baxter Springs','https://www.theroute-66.com/baxter-springs.html')
R66R=L('The Route-66: Riverton','https://www.theroute-66.com/riverton.html')

BATCH={'key':'ks_vqhm','label':'Kansas: Cherokee County','added':'2026-12-27 10:29'}

PLACES=[
# ---------------- Baxter Springs
N('independent-oil-gas-station-baxter-springs-ks','Independent Oil and Gas station (Route 66 visitor center)','Baxter Springs','ks','shop','standing',37.02593,-94.73489,'exact','open','drive','','1930',
'A gas station made to look like an English cottage, built in 1930 for the Independent Oil and Gas Company. Phillips Petroleum took '
'the company over the same year, and an addition of about 1940 gave the building its L shape. It sold gas through the 1970s, then was a '
'gift shop, a dog groomer’s and a chiropractor’s office. The local historical society restored it to its 1940s look and opened it as a Route 66 '
'visitor center in 2007.',
look='Painted brick with stucco and false half-timbering in the gables, a bay window with a little copper roof, and a tall shield-shaped '
'Phillips 66 sign on a pole at the corner.',
hook='A Tudor cottage that pumped gas.',
accn='At 940 Military Avenue, the corner of 10th Street. It belongs to the Baxter Springs Historical Society and is staffed as a visitor center. '
'No page read gave its hours, so call the society’s museum before counting on the inside. The outside is on the street at any time.',
hours='?',
links=[REC('03000841'),FORM('1a43291d-f3d1-4ef7-accd-a91597b8442e'),L('National Park Service page','https://www.nps.gov/places/baxter-springs-independent-oil-gas-service-station.htm'),
HM(37388,'Independent Oil and Gas marker'),L('K-State Extension: the visitor center','https://extension.k-state.edu/news-and-publications/news/stories/2024/03/kansas-profile-route66-visitors-center.html')],
conf='mixed',brick='no',bcol='painted',stars='3'),

N('crowell-bank-baxter-springs-ks','Crowell Bank (the "Jesse James" bank)','Baxter Springs','ks','bank','standing',37.02454,-94.73555,'exact','view','drive','','about 1870',
'The first bank in Baxter Springs, opened by H. R. Crowell in the cattle boom. In 1876 it was robbed of $2,900, and the town has '
'credited Jesse James ever since. That is a tradition and not a proven fact: one Route 66 history calls it unverified. The bank failed '
'in 1887. The front was rebuilt in 1926, and a marker says the rest is original. It was a café for years.',
look='A commercial building on the southwest corner of 11th Street, with the 1926 front on Military Avenue and the older walls along the side street.',
hook='A bank robbery with a famous name attached, whether he earned it or not.',
accn='At 1101 Military Avenue, seen from the sidewalk. The café closed in 2013 and reopened in 2018, and the building was being worked on when last written up, so do '
'not count on it being open.',
th=[37.02432,-94.73463],thn='parking lot on East 11th Street',
links=[HM(37531,'Crowell Bank marker'),HM(37551,'Second Crowell Bank marker'),R66B],conf='mixed',brick='?',stars='2'),

N('military-avenue-baxter-springs-ks','Military Avenue, Baxter Springs','Baxter Springs','ks','town','standing',37.02505,-94.73530,'area','public','walk','','1880s–1900',
'The main street of a cattle town that called itself the first cow town in Kansas, later a stretch of Route 66. Markers on the buildings '
'tell its stories. In 1870 marshal H. C. Seaman was shot dead at the Wiggins House hotel, and in 1872 the mayor, J. R. Boyd, shot marshal C. M. Taylor. The '
'Baxter National Bank of 1900, built by John M. Cooper with a Masonic hall upstairs, was robbed by Henry Starr in 1914.',
look='Look for the Drovers’ and Farmers’ Bank of the late 1880s, Ohlen’s brick restaurant (built 1889, opened January 1890), the Polster dry '
'goods store of 1893, the Indiana House of 1900, and the brick building of 1900 with the Odd Fellows’ crest at the top. The Opperman harness shop is hidden behind a newer front.',
hook='A town where the mayor shot the marshal.',
accn='Public sidewalks, with the markers on or beside the buildings. The buildings themselves are private shops and offices.',
th=[37.02432,-94.73463],thn='parking lot on East 11th Street',
links=[HM(37502,'Drovers’ and Farmers’ Bank'),HM(52061,'Baxter Bank'),HM(37437,'Mayor Boyd and Marshal Taylor'),HM(80346,'Wiggins House'),
HM(37505,'Ohlen’s Restaurant'),HM(37434,'Bischosberger Hotel site'),HM(37471,'Opperman harness shop'),HM(174251,'Baxter Springs: from Fort to Town')],
conf='mixed',brick='?',stars='3'),

N('ritz-theatre-baxter-springs-ks','Ritz Theatre (John M. Cooper store)','Baxter Springs','ks','theatre','standing',37.02386,-94.73562,'exact','view','drive','','1880s; theater 1926',
'A corner store of the cattle-town years that became a movie house. John M. Cooper sold dry goods and clothing here in the 1880s. The Joplin '
'architect T. E. Martinie turned it into the Ritz, which opened on April 30, 1926. A fire damaged the projection booth in 1944, '
'and from 1957 to 1980 it was the Blue Castle restaurant. Restoration began in 2007, and one Route 66 history says it shows movies again.',
look='An Italianate brick block on a sandstone base, painted, with a cornice stepped out in brick along both streets. The state nomination counts three stories, the state’s '
'own list two.',
accn='At 1145 Military Avenue, seen from the street. The inside is open only when there is a show, and no page read gave a schedule.',
th=[37.02345,-94.73498],thn='parking lot on East 12th Street',
links=[KH('Cherokee_RitzTheatreSR.pdf'),R66B],
conf='mixed',arch='T. E. Martinie',archw='The state nomination: Joplin architect T. E. Martinie supervised the 1926 conversion',brick='no',bcol='painted',stars='2'),

N('niles-house-baxter-springs-ks','Rial A. Niles House','Baxter Springs','ks','house','standing',37.02344,-94.72895,'exact','view','drive','','1870',
'A square Italianate house with a lookout on the roof, built in 1870 by Allen Rakestraw for Rial A. Niles, with brick from the town’s own yards. It '
'was later sold at a sheriff’s tax sale to William March, a Union veteran, for five dollars. The Women’s Club met here from 1938 to '
'1955. The March family told of watching Chief Joseph’s Nez Perce marched past to the river.',
look='One and a half stories, 36 feet on each side, on a sandstone foundation. In the middle of the hipped roof is a cupola with arched windows, a small pointed roof and '
'a walk round it, with four chimneys set evenly about it.',
hook='A brick mansion that once went for five dollars.',
accn='At 605 East 12th Street. A private house: look from the street only.',
links=[REC('06000772'),FORM('031cc5a3-f4b7-4ebc-b55d-a9ec5163dee0')],
conf='mixed',builder='Allen Rakestraw',archw='The National Register form names Allen Rakestraw as the builder',brick='?',stars='3'),

N('youse-residence-baxter-springs-ks','Youse Residence','Baxter Springs','ks','house','standing',37.02407,-94.72917,'exact','view','drive','','remodeled 1927',
'The home of the composer Glad Robinson Youse, who wrote more than 250 pieces of music. The older house was made over in 1927 by the Joplin architect '
'Truman Martinie, with a music room for her work.',
look='A white clapboard house with a porch the full height of the front, on fluted columns with leafy Corinthian capitals.',
accn='At 532 East 12th Street, close to the Niles House. A private home: look from the street only.',
links=[KH('Cherokee_YouseResidenceSR.pdf')],
conf='mixed',arch='T. E. Martinie',archw='The state nomination: remodeled in 1927 by Joplin architect Truman Martinie',brick='no',bcol='none',stars='2'),

N('baxter-springs-high-school-ks','Old Baxter Springs High School','Baxter Springs','ks','school','standing',37.01996,-94.73259,'exact','view','drive','','1918; 1939',
'A Classical Revival high school of 22 rooms, put up in 1918 for $180,000 by B. C. Overton, who was both architect and builder. In 1939 a New '
'Deal project added a gymnasium under a barrel roof and an auditorium, in the smoother style of that time. Classes ended in 2013.',
look='Brick with limestone trim: tall pilasters with carved capitals, a pediment over the middle, and an arched stone entrance with an oversized keystone. The 1939 part '
'has stepped brick piers and curved low walls. The cornice is a copy of 2013.',
accn='At 1520 Cleveland Avenue, in private hands since the school left. Look from the street.',
links=[REC('14000479'),FORM('97e79796-0456-4d10-96f3-46e87909ae7b')],
conf='mixed',arch='B. C. Overton',archw='The National Register form names B. C. Overton as architect and builder',brick='?',
stone='1918 High School',stonew='The National Register form quotes the words carved in the frieze over the main entrance',stars='2'),

N('fort-blair-site-baxter-springs-ks','Fort Blair site','Baxter Springs','ks','fort','traces',37.02963,-94.73389,'exact','public','drive','','1863',
'The small log and earth fort that Confederate guerrillas under William Quantrill attacked on October 6, 1863. Lieutenant Pond fired the camp’s '
'only cannon, a 12-pound mountain howitzer, three times and drove them off to the north, where they caught General Blunt’s wagon train on the prairie and shot men who had surrendered. One count gives 103 dead. '
'The dead were first buried across 6th Street and moved west of town in 1869.',
look='A copy of the 16-foot-square log blockhouse stands in the middle of the ground. Rocks and timbers mark the line of the rifle pits, inside walls that measured 80 by 100 feet. Nothing '
'original stands. A copy of John Baxter’s cabin is close by.',
hook='One small cannon saved this fort. The soldiers out on the prairie were not so lucky.',
accn='An open outdoor site on 6th Street just east of Military Avenue (US 69), kept by the town’s Heritage Center, with markers to read. Park on the street.',
links=[HM(37599,'Fort Blair Breastworks'),HM(37621,'Fort Blair Blockhouse'),HM(37836,'Massacre Burial Site'),R66B],
name2='Fort Baxter',conf='mixed',brick='no',bcol='none',stars='3'),

N('soldiers-lot-baxter-springs-ks','Soldiers’ Lot, Baxter Springs City Cemetery','Baxter Springs','ks','burial','standing',37.03228,-94.77067,'exact','public','drive','','1869; monument 1886',
'The Union dead of the Baxter Springs fight of October 1863 were moved here in 1869. In 1886 a monument went up over them, made by the Mitchell Granite '
'Works of Quincy, Massachusetts, for $4,000. It carries 163 names, 132 of them men killed. Other writers give smaller counts of the graves.',
look='A marble soldier stands at parade rest on a shaft more than 20 feet high, with rows of white headstones round it. Round it are four big siege guns, '
'24-pounders of 1853, each set in a concrete base.',
hook='Four siege guns stand guard over the men killed on one October day.',
accn='In the city cemetery about two miles west of town off US 166. The plot is looked after by the Department of Veterans Affairs, which says it is open daily from sunrise to sunset. '
'The cemetery lanes reach it.',
links=[L('Department of Veterans Affairs: Baxter Springs City Soldiers’ Lot','https://www.cem.va.gov/cems/lots/baxtersprings.asp'),HM(37836,'First burial site marker'),R66B],
name2='Baxter Springs National Cemetery plot',conf='mixed',brick='no',bcol='none',stars='3'),

N('last-pratt-pony-truss-cherokee-county-ks','Last Pratt pony truss bridge and Hibbard cabin','Baxter Springs','ks','bridge','standing',37.02862,-94.73305,'exact','public','drive','','late 1800s (cabin)',
'Two rescued relics on the grounds of the Baxter Springs Heritage Center. The little iron bridge is the last of its kind in Cherokee County, brought from '
'the northwest corner of the county in 1994. The log cabin was built in the late 1870s east of the Lowell cemetery by R. A. Hibbard, and was taken down and '
'rebuilt here in 1987 with shingles cut from trees on its old lot. A huge brick and yellow sandstone brewery of 1870 stood on this ground until the early 1960s.',
look='The bridge sits on the grass near 7th Street with its low iron trusses on each side. The cabin is at the edge of the trees southeast of the museum.',
accn='At the Heritage Center, 740 East Avenue, free, with its own lot. The outdoor pieces can be seen from the grounds, and the cabin is opened on request at the '
'museum. A travel page gives museum hours of Tuesday to Saturday 10 to 4:30 and Sunday 1 to 4. Check first.',
links=[HM(80332,'Last Pratt Pony Truss Bridge'),HM(80219,'Log Cabin'),HM(80218,'The Zellekin Brewery'),
L('Silly America: the Heritage Center','https://sillyamerica.com/roadsideattractions/baxter-springs-heritage-center-museum-in-baxter-springs-kansas')],
conf='mixed',brick='no',bcol='none',stars='2'),

# ---------------- Galena
N('route-66-viaduct-galena-ks','Route 66 viaduct','Galena','ks','bridge','standing',37.08219,-94.63598,'exact','public','drive','','1922–1923',
'A curving road bridge over the railroad, on the oldest and best-kept mile of Route 66 in Kansas. It was built in 1922 and 1923, three years before the '
'highway had its number. In June 1935 a strike at the Eagle-Picher lead smelter just north of the road turned violent and shut Route 66. The smelter is '
'gone. The bridge came close to demolition and was repaired in 2010 and 2017 instead.',
look='216 feet of steel girders cased in concrete, 21 feet over the tracks, with sidewalks hung off both sides and pale concrete railings. Bare gray ground and '
'chat, the crushed waste of the lead mines, still shows round about.',
hook='Where Route 66 climbs over the tracks and into a lead mining town.',
accn='A public road that carries cars, just east of Galena on old Route 66 (Front Street). A marker with a pullout is to the east. There is little room to stop on the bridge itself, so park in town and walk back.',
th=[37.08035,-94.63885],thn='lot by the old service station at Front and Main Streets',
links=[REC('03000842'),FORM('1b9b3c02-9143-423a-bfbb-72bef6c0e620'),L('National Park Service page','https://www.nps.gov/places/kansas-route-66-historic-district-east-galena.htm'),
HM(170666,'Kansas Route 66 Historic District marker'),L('Route 66 Times: Front Street bridge','https://route66times.com/l/ks/galena-front-street-bridge.htm'),
L('Southeast Missourian, 2017','https://www.semissourian.com/news/restored-kansas-viaduct-along-route-66-to-be-dedicated-2428302')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('little-service-station-galena-ks','Kan-O-Tex station (Cars on the Route)','Galena','ks','shop','standing',37.08037,-94.63894,'exact','open','drive','','1934',
'A small gas station of 1934 on the corner where Route 66 turned into Galena’s Main Street. It was built where the Banks Hotel had stood until the year before. It '
'reopened in 2007 as a café and souvenir stop. The rusty 1951 International boom truck kept here gave the makers of the movie "Cars" the idea for Tow Mater.',
look='A little corner station that has kept its old front and gas pumps, with a few old trucks parked round it, the boom truck among them. Kan-O-Tex was a brand sold only in Kansas, Oklahoma and Texas.',
hook='The real tow truck behind a movie star.',
accn='At 119 North Main Street, the corner of Front Street, with a lot of its own. The outside and the trucks can be seen at any time. The shop keeps its own hours, and none were found.',
hours='?',th=[37.08035,-94.63885],thn='the station’s lot',
links=[R66G,L('Towns and Nature: Galena’s old stations','https://towns-and-nature.blogspot.com/2026/01/galena-ks-texaco-kanotex-stations-on-us.html')],
name2='Little’s Service Station; Four Women on the Route',conf='mixed',brick='?',stars='3'),

N('main-street-galena-ks','Main Street, Galena','Galena','ks','town','standing',37.07690,-94.63930,'area','public','walk','','1877; 1890s',
'A lead and zinc boom town. Lead ore turned up in 1876, the town was set up in 1877, and as many as 250 mines worked round it. One '
'marker puts the population at more than 10,000 around 1900, another says 30,000. The last mining ended in the 1970s. The tunnels run under the town itself: in the 2000s one gave way and '
'took old buildings partly down with it.',
look='At the north end the Smith and Moeller building of 1896, a lumber and building supply store, has its name in the cornice and faded painted signs on its side. Look also for the big red brick building of 1895 at 212 and 214 North Main, the '
'Miners’ and Merchants’ Bank at 5th Street, the Schwartz Building of 1897 at 7th, and the steel cage of the old jail in Litch Park.',
hook='Built on lead ore, and in places it has fallen back into the mines.',
accn='Public sidewalks along old Route 66. The buildings are private.',
th=[37.07614,-94.63996],thn='parking lot on West 5th Street',
links=[R66G,HM(161630,'Galena Growth and Change'),HM(161632,'Galena marker on the smelter and the collapse'),HM(43035,'Galena, Kansas marker')],
conf='mixed',brick='some',stars='3'),

N('mkt-depot-museum-galena-ks','Galena Mining and Historical Museum (Katy depot)','Galena','ks','rail','standing',37.07531,-94.64210,'exact','open','drive','','about 1900',
'The old Missouri, Kansas and Texas railroad station of about 1900, known as the Katy depot. It stood by the tracks at Main and Front Streets. In 1983 and 1984 volunteers saved it and had it rolled down Main Street on wheels to this lot, where it opened that June as '
'the town’s museum of lead and zinc mining.',
look='A long low depot with a wide hipped roof, with a green railroad engine and other old machines beside it.',
accn='At 319 West 7th Street, the present Highway 66, with its own lot. Clio, a public history site, gives hours of Monday, Wednesday and Friday 10 to 4. The city’s page gives none, so call before a trip. The outdoor pieces can be seen at any time.',
hours='?',links=[L('Clio: the museum','https://theclio.com/entry/1458'),L('Waymarking: Katy Railroad Depot','https://www.waymarking.com/waymarks/WMBN2X_KATY_Railroad_Depot_Galena_Kansas'),R66G],
conf='mixed',brick='?',stars='2'),

N('murder-bordello-house-galena-ks','The "Murder Bordello" house','Galena','ks','house','standing',37.08082,-94.63898,'exact','view','drive','','about 1890',
'An old house promoted as the brothel where the Staffleback family killed and robbed miners in the 1890s. The case was real: they were convicted in 1897 over the '
'death of a miner named Frank Galbraith, whose body was put down a mine shaft. This was very likely not the place. A Chicago newspaper of 1897 described a four-room log cabin, another clipping says the '
'real house burned to the ground, and local historians told Route 66 News they doubt the link. The date 1890 comes only from an advertisement for the tours.',
look='A two-story Victorian house with gables and a colored glass window, on the northeast corner of Front and Main Streets, across from the old Kan-O-Tex station.',
hook='A haunted house whose story first turns up in 2012.',
accn='A private building, opened for ghost tours in 2013. Whether tours still run was not found. Look from the street.',
th=[37.08035,-94.63885],thn='lot by the old service station across Front Street',
links=[L('Route 66 News: doubts about the bordello','https://www.route66news.com/?p=19528'),R66G],
conf='mixed',brick='?',stars='2'),

N('schermerhorn-house-galena-ks','Edgar Backus Schermerhorn House','Galena','ks','mansion','standing',37.07658,-94.63141,'exact','view','drive','','1892–1895',
'The mansion of a man who made his fortune in Galena’s lead and zinc. The Galena architects Anderson and Strong drew it in 1892, and it took years '
'to finish and $34,000. Its woodwork was shipped from England. Minnie K. Lennon, his sister, inherited it and went on living '
'like the farmer she was: she raised chickens in the library, tied a cow in the front yard and sold milk by the quart.',
look='A brick Queen Anne house with Carthage limestone sills and lintels, a tower with molded brick panels near the top, and a 90-foot porch on fluted Ionic columns.',
hook='A $34,000 mansion with chickens in the library.',
accn='At 803 East 5th Street. A private home with no tours: look from the street only.',
links=[REC('89001146'),FORM('de4c5f55-6dc8-44fb-9176-c2e030cf60f6'),L('Clio: Schermerhorn House','https://theclio.com/entry/209519')],
conf='mixed',arch='Anderson and Strong',archw='The National Register form: plans drawn by Galena architects Anderson and Strong in 1892',brick='?',stars='3'),

N('schermerhorn-park-cave-galena-ks','Schermerhorn Park and Cave','Galena','ks','rock','standing',37.04292,-94.64167,'site','public','walk','','1922; 1930s stonework',
'A cave in the small Ozark corner of Kansas. The passage has been mapped for 2,566 feet. Edgar Schermerhorn gave the land to Galena in 1922, and '
'in the 1930s and 1940s the Works Progress Administration, a New Deal jobs program, built the stone terraces, walls and a Scout cabin.',
look='The cave mouth opens in the limestone bluff above Shoal Creek, with hand-laid stone walls and steps on the slope round it. The old Scout hall is now a nature center.',
hook='Kansas has an Ozark corner, and this is its cave.',
accn='A city park at 3501 South Main Street (Highway 26), south of town. Clio gives hours of 7 a.m. to 9 p.m. daily. You can look into the mouth, but '
'the cave is closed to visitors beyond the point where it narrows.',
th=[37.04303,-94.64239],thn='park lot off Highway 26',
links=[L('GeoKansas: Schermerhorn Park and Cave','https://geokansas.ku.edu/schermerhorn-park-and-cave'),L('Clio: Schermerhorn Park','https://theclio.com/entry/209525'),
HM(61154,'Schermerhorn Park marker'),HM(161631,'Galena marker on the park')],
conf='mixed',brick='no',bcol='none',stars='3'),

# ---------------- Riverton and Lowell
N('williams-store-riverton-ks','Williams’ Store (Nelson’s Old Riverton Store)','Riverton','ks','shop','standing',37.07512,-94.70276,'exact','open','drive','','1925',
'A country store that is older than Route 66 and still trading. Leo Williams built it after a tornado in 1923 and opened on March 20, 1925. Joe and Isabel Eisler '
'ran it from 1973, and their nephew Scott Nelson took it on in 2011. It once had a croquet court beside it, later taken out for parking.',
look='One story of dark red, rough-faced brick, with a stepped top edge capped in tile and a long porch closed in with glass about 1933. Inside are a pressed metal ceiling, packed shelves and a deli counter.',
hook='A hundred years of trade on the shortest stretch of Route 66.',
accn='At 7109 SE Highway 66, with parking in front. It is a working store and deli. A travel blog gives Monday to Saturday 8 to 8 and Sunday noon to 6. The store’s own hours were not read.',
hours='?',
links=[REC('03000843'),FORM('648e7d99-de51-4efa-b29f-fe3f740fc6db'),L('National Park Service page','https://www.nps.gov/places/williams-store.htm'),
L('Kansas! Magazine: Nelson’s Old Riverton Store','https://www.travelks.com/kansas-magazine/articles/post/the-legend-of-nelsons-old-riverton-store-on-route-66/')],
name2='Eisler Brothers Old Riverton Store',conf='mixed',brick='yes',bcol='red',stars='3'),

N('old-riverton-post-office-ks','Old Riverton Post (Osborn Grocery)','Riverton','ks','post','standing',37.06942,-94.70476,'exact','view','drive','','1898',
'The store and post office of Varck, the older name of this settlement, built in 1898. Varck had no station, so the trains dropped and picked up the mail without stopping. The place went on as the Osborn Grocery until the late 1960s. The flood of 1993 got into '
'it, and new owners have since restored it as a bed and breakfast.',
look='A two-story store building close to the road, with a fenced yard behind. A photograph of the 1930s shows gas pumps out front.',
accn='At 7378 SE 70th Street, south of Highway 66 and a short way north of the Spring River dam. It takes guests and events by booking. Otherwise look from the road.',
links=[L('Route 66 News: the old post','https://www.route66news.com/?p=43568'),R66R],
name2='Varck post office',conf='mixed',brick='?',stars='2'),

N('shoal-creek-interurban-bridge-lowell-ks','Shoal Creek Interurban Bridge','Lowell','ks','bridge','ruins',37.05418,-94.70075,'exact','view','drive','','1918',
'Five concrete arches left behind by an electric railway. The Southwest Missouri line ran streetcars and freight between the mining '
'towns of three states, and this bridge of 1918 carried it over Shoal Creek. The line shut in 1939, and the bridge has stood unused since about 1940.',
look='A narrow, bare concrete bridge about 400 feet long, in five 80-foot arches, right beside the road bridge. ',
hook='A streetcar bridge in the middle of the countryside.',
accn='Seen from the road that crosses the creek next to it, near Lowell. Who owns it is not known, and the deck is an '
'open drop to the water: stay off it. There is no lot, and only the roadside to stop on.',
links=[L('John Marvig Railroad Bridge Photography','https://www.johnmarvigbridges.org/Shoal%20Creek%20Interurban%20Bridge.html'),
L('Wikipedia: Southwest Missouri Railroad','https://en.wikipedia.org/wiki/Southwest_Missouri_Railroad_Company')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('lowell-dam-powerhouse-ks','Lowell dam and powerhouse (Empire Lake)','Lowell','ks','industry','standing',37.05483,-94.70158,'exact','view','drive','','1904–1905',
'The water power plant that lit the lead mines. The Spring River Power Company dammed Shoal Creek here and sent electricity to Galena and Joplin. One history '
'gives 1904, a dam register 1905. A second dam less than a mile north holds back the Spring River, and the two make Empire Lake. The powerhouse no longer runs but still stands.',
look='A small square powerhouse with a pointed gray roof in the middle of a dam 31 feet high, with the lake on one side and the rocky creek bed on the other.',
hook='The falls of a creek, put to work for eighty towns and mines.',
accn='Utility property, closed to the public. The road passes close below the dam and gives a good view. Do not climb on it.',
links=[L('Dam Index: Lowell power plant spillway','https://damindex.com/dam/lowell-power-plant-spillway-ks02984'),L('Clio: Riverton Power Plant','https://theclio.com/entry/209857'),R66R,
L('Legends of America: Riverton','https://www.legendsofamerica.com/ks-riverton/')],
conf='mixed',brick='?',stars='3'),

# ---------------- North and west of the county
N('carona-depots-scammon-ks','Carona depots (Heart of the Heartlands)','Carona, near Scammon','ks','rail','standing',37.27757,-94.86773,'exact','open','drive','','1880s; rebuilt 1941',
'Two small-town wooden depots and a yard of old trains in the hamlet of Carona. The Missouri Pacific built the Carona depot in the 1880s '
'about a quarter mile south. In 1941, with lumber short, it was taken down and put up again from its own boards. It was sold in 1959 to store hay, and came back to the tracks in 1996. A '
'second depot was brought from Boston, Missouri.',
look='Plain wooden depots beside a live railroad line, with a steam engine (Kansas City Southern No. 1023), a chain-driven Plymouth switcher of 1932 that ended its working life at a coal mine, and strings of old cars.',
hook='A depot built twice out of the same boards.',
accn='At 6769 NW 20th Street, run by a railroad club, with room to park. Free. The outdoor displays can be seen at any time. Trains use the track, so keep off it.',
hours='Museum complex Wed to Sun 10 to 4, by the club’s own page',
links=[L('Heart of the Heartlands: museum complex','https://heartlandstrainclub.org/museumcomplex.html'),HM(34676,'Missouri Pacific Wooden Frame Depot'),HM(34696,'1932 Plymouth switch engine')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('soffietti-boccia-grocery-west-mineral-ks','Soffietti-Boccia Grocery Store','West Mineral','ks','shop','standing',37.28512,-94.92945,'exact','view','drive','','about 1900',
'A coal miners’ grocery kept by one Italian family. The building went up about 1900 as the Odd Fellows’ hall downtown. Michael Soffietti bought it in 1915 and had it '
'moved to his own lot. He sold on credit to miners who would otherwise have been tied to the coal company’s store. It closed in 1982 and has stood empty since.',
look='A narrow wooden store with a stepped front, wrapped in corrugated metal in the 1920s, with brick and glazed block at street level. On the same lot are the '
'outhouse, a cistern, a little vineyard and a minnow house, where bait was kept.',
hook='The store that was not the company store.',
accn='At 313 Fleming Street. Private and closed: look from the street only.',
links=[REC('100000793'),FORM('b225402a-f568-418d-9414-5c610bb6357f')],conf='mixed',brick='?',stars='3'),

N('west-mineral-school-auditorium-ks','West Mineral school and auditorium','West Mineral','ks','school','standing',37.28501,-94.92103,'exact','view','drive','','1930',
'The school of a coal town that has nearly emptied. The brick auditorium and gymnasium was built in 1930 beside the older grade school. The last classes were in 2003. It is now a private home, and the inside is said to be much as it was.',
look='Two brick blocks side by side on a rise at the end of the street, with a walk leading up to the door. From above, part of the roof on the east block looks broken.',
accn='North of Joplin Street at the east side of town. Private: look from the street only.',
links=[L('Legends of Kansas: Cherokee County schools','https://legendsofkansas.com/?p=6794')],conf='mixed',brick='?',stars='2'),

# ---------------- Columbus and the south
N('stoney-school-cherokee-county-ks','Stoney School','Near Columbus','ks','school','standing',37.16299,-94.79590,'exact','view','drive','','1879',
'A one-room country school built of stone in 1879, which taught farm children until 1960. The Stoney ATA Lodge and its Auxiliary used it afterward.',
look='A single small stone room with a red roof, by itself in a grassy lot among trees at the crossroads.',
accn='At the southwest corner of SE 20th Street and SE Wyandotte Road, east of Columbus. Who owns it now was not found, so look from the road.',
links=[L('Legends of Kansas: Cherokee County schools','https://legendsofkansas.com/?p=6794')],conf='mixed',brick='no',bcol='none',stars='2'),

N('columbus-wye-railroad-crossing-ks','Columbus Wye railroad crossing','Columbus','ks','rail','standing',37.17023,-94.83871,'exact','public','drive','','1902–1981',
'A crossing where three railroad tracks met at one point, all in one piece. Only three like it were built, the marker says. The one in Hamburg, Germany, was destroyed in the war, '
'one in Pennsylvania was soon taken out, and this is the last. It went in at the north end of Columbus in 1902, for the Frisco and Katy lines. An exact copy replaced it in 1968 and served until 1981. The marker does not say which of the two is on show.',
look='A web of heavy steel rail laid out on the grass in front of the museum, beside a red caboose.',
hook='The last three-way railroad crossing of its kind.',
accn='Outdoors on the lawn of the Columbus Museum, 100 South Tennessee Avenue, and easily seen from the street at any time. An older web page gives museum hours of Tuesday to Saturday 1 to 5.',
th=[37.16999,-94.83975],thn='parking lot on East Pine Street',
links=[HM(11593,'Three-Way Interlocking Crossing'),L('Towns and Nature: Columbus','https://towns-and-nature.blogspot.com/2020/03/columbus-ks-triple-cross-diamond-and-8.html'),L('Waymarking: Columbus Museum','https://www.waymarking.com/waymarks/wm1813W')],conf='mixed',brick='no',bcol='none',stars='3'),

N('treece-ghost-town-ks','Treece ghost town','Treece','ks','town','traces',37.00083,-94.84333,'area','view','drive','','1918–2012',
'A mining town that the government bought and took down. Treece was founded in 1918 beside Picher, Oklahoma, in what was the world’s biggest lead and zinc district in the 1920s. '
'The mines left hollow ground under it and poisoned waste on top. Residents were offered a buyout in 2010, the houses and streets were pulled up in 2012, and the town was dissolved on May 9 of that year. Two people chose to stay.',
look='The square grid of the streets still shows as lines in the brush, with green ponds in old mine pits and pale hills of mine waste round it. A marker to the people who lived here stands on US 69.',
hook='A whole town, streets and all, taken off the map in 2012.',
accn='Stop at the marker on US 69, half a mile east, and look from the public roads. The land has deed limits so that no one can live there again. The mine '
'waste holds lead, and the ground can cave in over the old workings: do not walk out onto it.',
th=[36.99894,-94.83143],thn='the marker on US 69',
links=[HM(82092,'Treece, Kansas marker'),L('Wikipedia: Treece, Kansas','https://en.wikipedia.org/wiki/Treece,_Kansas')],conf='mixed',brick='no',bcol='none',stars='3'),

N('tri-state-corner-marker-ks-mo-ok','Tri-State Corner marker','South of Galena','ks','curio','standing',36.99861,-94.61794,'exact','public','drive','','1938',
'A stone monument where Kansas, Missouri and Oklahoma meet, or nearly. The corner was fixed in 1857 by an expedition of 800 people that worked north for almost six months. Young people of the National Youth Administration, a New Deal program, '
'built the marker in 1938. In 2004 surveyors found that the true corner is 50 feet to the east.',
look='A short pillar of native stone in a gravel turnaround in the woods, made to carry a plaque for each state.',
hook='You can stand in three states at once, fifty feet from the monument that says so.',
accn='At the end of a gravel lane on the state line, near the Downstream casino. Free, with room to park at the marker. The land just south is in the Quapaw Nation.',
links=[HM(317933,'Tri-State Corner'),HM(143500,'Three State Corner')],conf='mixed',brick='no',bcol='none',stars='2'),

# ---------------- Elsewhere in Kansas: places from waiting leads
N('selkirk-railroad-well-ks','Selkirk hand-dug railroad well','Selkirk, near Leoti','ks','rail','standing',38.47351,-101.54178,'exact','public','drive','','1887',
'A stone-lined well 24 feet across, dug by hand in 1887 to water the engines of a Santa Fe line that lasted barely ten years. The men laid the rock from the top down as they dug, and it took 46 carloads of stone. '
'The museum in Leoti gives the depth as 102 feet, the state’s list as 120. The rails were pulled up in 1898. One family kept the well covered for about 70 years and then gave it to the county historical society.',
look='A great round shaft of fitted rock under a metal grille, on open ground by the grain elevators. Visitors in 2011 could see the bottom. An old wooden depot stands near, brought 87 miles from Pierceville, with a Santa Fe '
'caboose and rows of old farm machinery.',
hook='A hundred feet down by hand, and the railroad left ten years later.',
accn='Just north of the railroad tracks and elevators at Selkirk, about ten miles west of Leoti. It belongs to the Wichita County Historical Society and is free to see. No hours were found, so ask at its museum in Leoti (201 North 4th Street) first. '
'Stay behind the fence and off the grille.',
links=[L('Wichita County Historical Society: railroad history','https://www.wichitacountymuseum.org/wichita_rr_history.htm'),
L('Wichita County Historical Society: moving the depot','https://www.wichitacountymuseum.org/depot_move.htm'),
L('Kansas Historical Society: Wichita County listings','https://www.kansashistory.gov/natreg/natreg_listings/search/county:WH'),
L('Legends of Kansas: Selkirk','https://legendsofkansas.com/selkirk-kansas/'),L('Waymarking: Santa Fe Railroad Hand Dug Well','https://www.waymarking.com/waymarks/WME4J_Santa_Fe_Railroad_Hand_Dug_Well')],
conf='mixed',brick='no',bcol='none',stars='4'),

N('bank-of-oberlin-ks','Bank of Oberlin (old Decatur County Courthouse)','Oberlin','ks','bank','standing',39.81914,-100.52937,'exact','open','drive','','1886',
'A small-town bank of 1886 that ended up as a courthouse. The bank failed in 1894 with the county’s money in it, so the county took the building. It ran its business here from 1896 until the '
'mid 1920s. Later the telephone operators worked their switchboards in the old lobby. It was restored in the 1990s as an inn. The National Register form says a Mr. White built it; Clio names R. A. Marks.',
look='Two stories of red brick with herringbone panels under the windows, trimmed in white pressed tin arches, bands and scrolls. The door is cut across the corner at the top of curved limestone steps.',
hook='The bank lost the county’s money, so the county kept the bank.',
accn='At 187 South Penn Avenue, on the brick main street. It has been the LandMark Inn, with a restaurant and gift shop in the old lobby. Clio gives shop hours, but not from the owner, so call first.',
hours='?',
links=[REC('94001418'),FORM('dce2821c-07c4-4328-9333-7b1f929a660c'),L('Clio: Historic Bank of Oberlin Building','https://www.theclio.com/entry/53899')],
name2='LandMark Inn; First National Bank of Oberlin',apart='decatur-county-courthouse-oberlin-ks: the bank of 1886 that served as the courthouse until the present one was built across the way in 1926 and 1927',conf='mixed',brick='yes',bcol='red',stars='3'),

N('russell-county-jail-ks','Old Russell County Jail and Sheriff’s Residence','Russell','ks','jail','standing',38.88898,-98.85820,'exact','ask','drive','','1906–1907',
'A little stone castle where the sheriff’s family lived in front and the prisoners in back. The architect, Charles W. Squires of Emporia, planned it in brick, but the county wanted '
'its own post rock limestone and bought 50 cords of it at $6 each. James L. Phinney built it for $6,600. Three prisoners once got out through a meal slot 12 inches by 11. It closed as a jail in 1958 and has '
'been a museum since 1968.',
look='Rough tan limestone with two six-sided corner towers cut into battlements at the top, and a one-story porch with a stone arch between them.',
hook='A jailbreak through a hole the size of a dinner plate.',
accn='At 331 North Kansas Street, across from the courthouse. Now the Fossil Station Museum of the county historical society. The outside is on the street at any time.',
hours='By appointment with the Russell County Historical Society, by its own page',
links=[REC('11001080'),KH('Russell_RussellCoJail&SheriffsResidenceNR.pdf','National Register nomination, Kansas Historical Society (PDF)'),L('Russell County Historical Society: Fossil Station Museum','https://russellkshistory.com/html/fossil-station-museum.html')],
name2='Fossil Station Museum',conf='mixed',arch='Charles W. Squires',builder='James L. Phinney',archw='The National Register nomination names both',brick='no',bcol='none',stars='3'),

N('coffeyville-municipal-building-courthouse-ks','Coffeyville Municipal Building and Court House','Coffeyville','ks','gov','standing',37.03749,-95.61611,'exact','view','drive','','1929',
'A city hall and courthouse in one, in a town that is not the county seat. Profits from the city’s own power plant paid the $174,023.49 it cost, with no tax money. Ground was broken on January 31, 1929. It opened '
'that November, about a week after the stock market crash, and some 4,000 people came to look round.',
look='Red brick on a stone base with bands and panels of carved terra cotta, and six tall Doric columns of stone across the south front. Each entrance has its name cut above it.',
accn='At 102 West 7th Street. The city offices moved out in 2015, and the state nomination said the district court was still upstairs. Look from the street, or go in on court business.',
links=[KH('KS_MontgomeryCounty_CoffeyvilleMunicipalBuilding&Courthouse.pdf'),L('Kansas Historical Society: Montgomery County listings','https://www.kansashistory.gov/natreg/natreg_listings/search/page:2/county:MG/records:all')],
conf='mixed',arch='Clare A. Henderson; Owen, Sayler and Payson',builder='H. E. McCart; G. A. Barcroft',archw='The state nomination names the architects and the contractors',
brick='yes',bcol='red',stone='MUNICIPAL BUILDING',stonew='The state nomination quotes the words in the terra cotta frieze on the south front; the east and west fronts say COURT HOUSE',stars='2'),

N('fredonia-courthouse-clock-ks','Old Wilson County courthouse clock','Fredonia','ks','curio','standing',37.53483,-95.82724,'exact','public','drive','','1885 clock; 1960s tower',
'The works of the old courthouse clock, still running in a tower of their own. The red brick and stone courthouse of 1885, by William R. Parson, was torn down for the present one, and a local man named Gus Charlen saved the '
'clockworks from the wreckers.',
look='A slim tower on the north side of the square with windows low down, so you can watch the paddles and gears turn when it strikes the hour.',
hook='Come on the hour and watch the gears go round.',
accn='On the courthouse square by the Monroe Street sidewalk, free to see at any time. Street parking all round.',
links=[L('City of Fredonia: Historic Clock Tower','https://fredoniaks.org/142/Historic-Clock-Tower'),HM(61128,'Courthouse Clock Memorial Tower'),L('Wikipedia: Wilson County Courthouse','https://en.wikipedia.org/wiki/Wilson_County_Courthouse_(Kansas)')],
conf='mixed',brick='?',stars='2'),

N('iola-courthouse-clock-ks','Old Allen County courthouse clock','Iola','ks','curio','standing',37.92166,-95.40426,'site','public','drive','','1904 clock',
'The clock of the courthouse of 1904, kept on the lawn after a low modern building replaced it in 1957 and 1958. It still chimes the hour.',
look='A small clock tower on the south lawn of the square, a few steps from Madison Avenue.',
accn='On the open courthouse lawn, free to see at any time. Street parking all round.',
links=[L('Atlas Obscura: Iola Downtown Square','https://atlasobscura.com/places/iola-downtown-square-kansas'),L('Wikipedia: Allen County Courthouse','https://en.wikipedia.org/wiki/Allen_County_Courthouse_(Kansas)'),L('Courthouses.co: Allen County','https://courthouses.co/?p=7549')],
conf='mixed',brick='?',stars='2'),
]

PIN_NOTES={
'independent-oil-gas-station-baxter-springs-ks':'Placed at the street address and checked on the aerial.',
'crowell-bank-baxter-springs-ks':'On the building at the southwest corner of 11th Street, seen on the aerial.',
'military-avenue-baxter-springs-ks':'The middle of the old business blocks. The markers run from 9th to 12th Street.',
'ritz-theatre-baxter-springs-ks':'On the building at the northwest corner of 12th Street, next to the coordinate in the state nomination.',
'niles-house-baxter-springs-ks':'Placed at the street address and checked on the aerial.',
'youse-residence-baxter-springs-ks':'Placed at the street address and checked on the aerial.',
'baxter-springs-high-school-ks':'Placed at the street address and checked on the aerial.',
'fort-blair-site-baxter-springs-ks':'On the copy of the blockhouse, which shows on the aerial.',
'soldiers-lot-baxter-springs-ks':'On the monument, which shows on the aerial with the four guns round it.',
'last-pratt-pony-truss-cherokee-county-ks':'On the small bridge, which shows on the aerial near 7th Street.',
'route-66-viaduct-galena-ks':'On the bridge where it crosses the tracks, seen on the aerial.',
'little-service-station-galena-ks':'On the station, seen on the aerial at the corner of Front and Main.',
'main-street-galena-ks':'Main Street at 5th, the middle of the old business blocks.',
'mkt-depot-museum-galena-ks':'On the depot, seen on the aerial.',
'murder-bordello-house-galena-ks':'The building on the northeast corner of Front and Main, seen on the aerial.',
'schermerhorn-house-galena-ks':'Placed at the street address and checked on the aerial.',
'schermerhorn-park-cave-galena-ks':'The park marker’s position, by the lot at the foot of the bluff. The cave mouth itself does not show from above.',
'williams-store-riverton-ks':'Placed at the street address and checked on the aerial.',
'old-riverton-post-office-ks':'On the building, seen on the aerial at the street address.',
'shoal-creek-interurban-bridge-lowell-ks':'The middle of the narrow unused bridge, seen on the aerial beside the road bridge.',
'lowell-dam-powerhouse-ks':'On the powerhouse in the middle of the dam, seen on the aerial.',
'carona-depots-scammon-ks':'On the depot beside the track, seen on the aerial at the marker’s position.',
'soffietti-boccia-grocery-west-mineral-ks':'Placed at the street address and checked on the aerial.',
'west-mineral-school-auditorium-ks':'Between the two brick blocks, seen on the aerial.',
'stoney-school-cherokee-county-ks':'On the small building southwest of the crossroads, seen on the aerial.',
'columbus-wye-railroad-crossing-ks':'On the steel crossing by the caboose, seen on the aerial.',
'treece-ghost-town-ks':'The middle of the old street grid, which shows on the aerial.',
'tri-state-corner-marker-ks-mo-ok':'On the marker in the turnaround, seen on the aerial. The true corner is 50 feet east.',
'selkirk-railroad-well-ks':'On the round well, which shows on the aerial.',
'bank-of-oberlin-ks':'On the corner building at the street address, seen on the aerial.',
'russell-county-jail-ks':'On the building at the street address, seen on the aerial.',
'coffeyville-municipal-building-courthouse-ks':'The coordinate in the state nomination, on the building in the aerial.',
'fredonia-courthouse-clock-ks':'On the tower at the north edge of the square, which shows on the aerial with its shadow.',
'iola-courthouse-clock-ks':'On a small towerlike structure on the south lawn, seen on the aerial and taken to be the clock.',
}
