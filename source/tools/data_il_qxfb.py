#!/usr/bin/env python3
# Kankakee County, Illinois (Kankakee, Bourbonnais, Momence, St. Anne, Grant Park and Kankakee River State Park), batch il_qxfb,
# December 27, 2026. Sources: National Register forms (Illinois's copies and the Park Service's), the Kankakee County Museum,
# the county planning department's preservation pages and landmark forms, Shaw Local's history columns, the City of Momence,
# Wright in Kankakee, the Viatorians, Cinema Treasures, Great American Stations and the Illinois Department of Natural
# Resources. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def ST(i): return L('National Register form (PDF)','https://idnr.maps.arcgis.com/sharing/rest/content/items/%s/data'%i)
def K3(n,t): return L(t,'https://k3county.net/Archive.aspx?ADID=%d'%n)
def KD(n,t): return L(t,'https://k3county.net/DocumentCenter/View/%d'%n)
DOWN=L('National Register form, Kankakee Downtown Historic District','https://npgallery.nps.gov/GetAsset/0879824a-f947-447e-896a-0a48d3ef1b00')
CHIP=L('National Register form, Edward Chipman Public Library','https://npgallery.nps.gov/GetAsset/121ae2b1-09c0-4d95-b2dd-59243a7171d5')
MOM=ST('78e40037e2944acf832efceb97d69bd7')
CITY=L('City of Momence, historic places','http://cityofmomence.com/historic.aspx')
MUS=L('Kankakee County Museum, hours','https://www.kankakeecountymuseum.com/')
DNR=L('Illinois DNR, Kankakee River State Park','https://dnr.illinois.gov/parks/about/park.kankakeeriver.html')

BATCH={'key':'il_qxfb','label':'Illinois: Kankakee County','added':'2026-12-27 14:31'}

PLACES=[
N('bradley-house-kankakee','B. Harley Bradley House and Stable','Kankakee','il','house','standing',41.11187,-87.86169,'exact','open','drive','','1900–1901',
'Frank Lloyd Wright designed this house in 1900 for Anna Hickox Bradley and her husband, next door to the house he drew for her brother, '
'and the two are among the first of his Prairie houses. After 1915 Joseph Dodson ran a birdhouse factory in the stable. From 1953 '
'to the 1980s the house was a restaurant, the Yesteryear. The stable was close to collapse before private owners began a full '
'restoration in 2005. The house is now a museum.',
look='Pale stucco crossed by bands of wood trim, long low gables, and ribbons of patterned art glass windows. A two-story bay faces the '
'street and the grounds run down to the Kankakee River. The stable, in the same dress, stands beside the house.',
accn='701 South Harrison Avenue, at the river end of the street. Inside by guided tour, with free parking. The outside can be seen from the street.',
hours='Tours: Fri 10 am (Apr to Dec), Sat 10 am and Sun 1:30 pm all year; longer tours Thu 10 am and 12:30 pm (Apr to Dec); closed holidays',
links=[L('Wright in Kankakee, house tours','https://wright1900.org/house-tours'),ST('1d7c0a0ed0e34b369e82346620eb1d3c'),W('B. Harley Bradley House')],
arch='Frank Lloyd Wright',builder='Charles Childs',archw='The National Register form names Wright as architect and Charles Childs as builder.',
brick='no',bcol='none',stars='4'),

N('hickox-house-kankakee','Warren Hickox House','Kankakee','il','house','standing',41.11229,-87.86154,'exact','view','drive','','1900',
'The smaller of the two houses Frank Lloyd Wright designed side by side at the end of Harrison Avenue in 1900. This one was for Warren '
'Hickox, brother of Anna Bradley next door. The National Register form ties it to the model house plan that Wright published as "A Small House '
'With Lots of Room in It".',
look='A wood-framed house under steep gables, its stucco walls marked off by wide strips of dark wood. The Bradley House and its stable '
'are the next buildings toward the river, so both can be taken in from one spot.',
accn='687 South Harrison Avenue. A private home: look from the street only. The Bradley House next door gives tours.',
links=[ST('a29145671aa24eccbfa35e2f4231ded5'),W('Warren Hickox House')],
arch='Frank Lloyd Wright',archw='The National Register form names Wright as architect.',
brick='no',bcol='none',stars='3'),

N('swannell-house-kankakee','Charles E. Swannell House','Kankakee','il','house','standing',41.10976,-87.86031,'exact','view','drive','','1911',
'A riverside house designed in 1911 by Tallmadge and Watson, two architects who came out of Daniel Burnham\'s office and joined the Prairie School. '
'It is in the Riverview district, laid out in house lots after Emory Cobb\'s resort, the Hotel Riverview of 1887, burned in 1897.',
look='The outside walls slope gently inward as they rise, a habit of these architects. They are hollow clay tile under stucco, on a raised '
'brick base, below a massive hipped roof. The form of 1981 records cream stucco lately painted a light mint green; the '
'color now may differ.',
accn='901 South Chicago Avenue. A private home: look from the street only.',
links=[ST('7154c87fe829419fbc539f727fd351c1'),W('Charles E. Swannell House')],
arch='Tallmadge and Watson',archw='The National Register form: designed in 1911 by Tallmadge and Watson.',
brick='?',stars='2'),

N('hunter-hattenburg-house-kankakee','Hunter-Hattenburg House','Kankakee','il','house','standing',41.11055,-87.86055,'site','view','drive','','1898',
'In 1898 the Kankakee Daily Gazette headed its story about this house "A Castle by the Creek". William R. Hunter, a lawyer and later a judge, '
'paid $1,500 for the river lot and $6,800 for the fourteen-room house, more than three times the local average. Albert Hattenburg, mayor '
'of Kankakee from 1937 to 1953, bought it in 1942. Owners who came in 2001 restored it down to the push-button light switches.',
look='A Queen Anne house in wood siding and shingles with a twelve-sided corner tower under a tall pointed roof. The raised '
'foundation is rough-faced pale limestone. Round and square columns are paired on the porch, and a false balcony '
'sits in the big front gable. The oak that shades the house is said to be more than 400 years old.',
accn='825 South Chicago Avenue. A private home: look from the street only.',
links=[ST('0a7fe63f833a4613b0ac20c858845c1a'),W('Hunter–Hattenburg House'),K3(162,'Kankakee County historic preservation newsletter')],
brick='no',bcol='none',stars='3'),

N('illinois-central-depot-kankakee','Illinois Central Railroad Depot','Kankakee','il','rail','standing',41.1192,-87.8658,'exact','open','drive','','1897–1898',
'The railroad made Kankakee, and this station of 1898 took the place of its first depot of 1853. The city bought the building in 1990 and '
'restored it in the 1990s. Amtrak trains still stop here, and a railroad museum shares the ground floor.',
look='Two stories of red brick on a limestone foundation, 126 feet long, with a covered platform walk around it. Frosted '
'windows inside still carry the titles of railroad officials.',
accn='199 South East Avenue, one block south of Court Street, with parking at both ends. It is a working Amtrak stop.',
hours='?',
links=[L('Great American Stations, Kankakee','https://www.greatamericanstations.com/stations/KKI'),ST('fa41fc26e3244d8bb2e5867f96dddade'),DOWN],
arch='Illinois Central Railroad',archw='The National Register form gives the railroad itself as architect and builder.',
brick='yes',bcol='red',stars='3'),

N('lemuel-milk-stone-barn-kankakee','Lemuel Milk Carriage House (Stone Barn)','Kankakee','il','barn','standing',41.1210,-87.86155,'exact','open','drive','','1861–1868',
'Lemuel Milk drained Beaver Lake, just over the Indiana line, and owned about 25,000 acres of what had been wet prairie. His Waldron Ice Company cut as '
'much as 42,000 tons of river ice in a season with nearly 500 men, and this barn is said to have held its wagons and teams. Later '
'it was a sign shop, a hardware warehouse and a bakery. Since 2012 it has been the French Heritage Museum.',
look='A barn dressed like a mansion: local limestone walls, crossed gables, a wide bracketed cornice, and a square cupola rebuilt in 1973 on its '
'old base. The walking entrance on the west side was the carriage door.',
accn='165 North Indiana Avenue, downtown.',hours='Sat 10 am to 2 pm',
links=[MUS,ST('e1ce55a0a41d48f0a8fb867dde1236a8'),DOWN,W('Lemuel Milk Carriage House')],
brick='no',bcol='none',stars='3'),

N('remington-theatre-kankakee','Remington Theatre','Kankakee','il','theatre','standing',41.12095,-87.86345,'exact','view','walk','','1912',
'Julia Remington spent $80,000 on this theater in 1912. It burned five months after opening and was rebuilt at once. The Marx Brothers '
'played here in 1916, and a movie screen went in during 1927. The lobby is shops now, but the auditorium behind it still holds weddings, '
'meetings and shows.',
look='A brick front with an eastern flavor: archways of different sizes at the sidewalk, shaped parapets, and a slope of green '
'glazed tile with a dormer in the same style. The limestone-faced office building beside it went up at the same time.',
accn='150 to 160 North Schuyler Avenue. See the front from the sidewalk; the auditorium opens for events.',
links=[DOWN],brick='?',stars='2'),

N('paramount-theatre-kankakee','Paramount Theatre','Kankakee','il','theatre','standing',41.1219,-87.8640,'exact','open','drive','','1931',
'A movie palace that opened on April 11, 1931, with 1,287 seats, in the middle of the Depression. It was closed for a time, '
'reopened in December 1988 and is still showing new films, on five screens.',
look='An Art Deco movie house facing North Schuyler Avenue, a block north of the downtown district.',
accn='213 North Schuyler Avenue. A working cinema: buy a ticket to go in.',hours='?',
links=[L('Cinema Treasures','http://cinematreasures.org/theaters/65')],
arch='Edward P. Rupert',archw='Cinema Treasures names Edward P. Rupert as architect.',
brick='?',stars='2'),

N('downtown-kankakee-historic-district','Downtown Kankakee','Kankakee','il','town','standing',41.1203,-87.8630,'site','public','walk','','1864–1967',
'The county seat\'s business streets, listed on the National Register for buildings put up from 1864 on. The first wooden stores gave way to '
'brick from the 1880s, many with local limestone in their walls and trim. The river was a trade of its own: the ice cut from it for Chicago in 1875 was put at 25,000 tons or more.',
look='The Arcade Building at 187 South Schuyler, about 1885, once held the opera house and gained two floors in 1914. Look for the limestone '
'Armory at 150 North Indiana with a big stone bird on its roof, the police and former fire station at 385 East Oak with a battlemented '
'tower, and the 1939 post office at 475 East Court, which has three wood reliefs by Edouard Chassaing. Asbury Methodist Church at 196 '
'South Harrison, begun in 1866, is built of limestone from a Kankakee quarry.',
accn='See it from the public sidewalks around Court Street and Schuyler Avenue. The buildings are businesses, churches and offices.',
links=[DOWN,L('Kankakee County Museum, In Praise of Limestone','https://www.kankakeecountymuseum.com/post/in-praise-of-nbsp-limestone')],
brick='?',stars='2'),

N('library-lions-kankakee','Iron Lions, Readmore and Seemore','Kankakee','il','curio','standing',41.1196,-87.8636,'exact','public','walk','','1871 or the 1880s',
'Two iron lions that have moved house three times. They began at a Chicago department store, went to the Gelino Brothers store in '
'Kankakee in 1905, and were given to the public library when Gelino\'s closed in 1930. They followed the library to Merchant Street in 2004. '
'One account has them cast in the 1880s; a 2017 news story dates them to 1871.',
look='A pair of black cast lions on guard at the library doors. Rust and cracks were repaired in 2004 and again in 2017, when one '
'had a broken paw.',
accn='At the entrance of the Kankakee Public Library, 201 East Merchant Street. City library ground, outdoors, free to see at any time.',
links=[L('Waymarking, Library Lions','https://waymarking.com/waymarks/wm7273_Library_Lions_Kankakee_IL'),L('WGIL, 2017 makeover','https://www.wgil.com/?p=522304')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('small-homestead-kankakee-county-museum','Dr. Small Home and Taylor School','Kankakee','il','house','standing',41.1124,-87.8788,'site','open','drive','','1855 and 1904',
'The home that Dr. Abram Small built in 1855, two years after the railroad started the town, stands in the park that became the county museum\'s '
'grounds. The one-room Taylor School of 1904 was moved here in 1976. The museum building opened in October 1948. The park is '
'named for Governor Len Small.',
look='The old house and the country schoolhouse among big trees, a short walk from the museum door.',
accn='801 South Eighth Avenue, in Governor Small Memorial Park. The park is open dawn to dusk; ask at the museum about going into the house and school.',
hours='Thu to Sat 9 am to 5 pm, January to November 11; Thu to Sun 9 am to 7 pm in December',
links=[MUS,L('Kankakee County Museum, about','https://www.kankakeecountymuseum.com/about-us')],
brick='?',stars='2'),

N('bird-park-quarry-kankakee','Bird Park Quarry','Kankakee','il','mine','traces',41.1200,-87.8786,'exact','public','drive','','1875–1911',
'Worth W. Bird opened this limestone quarry in 1875 on the west bank of the river. It was given up and filled with water, by 1911 in one account. In the 1920s it was a swimming hole with a bath house and sandy '
'beach, and it became a city park in 1928. Three years later the state health board called the water unsafe for fear of polio, and '
'swimming ended. It was one of a ring of Kankakee quarries; Washington Park and Alpiner Park are two others, filled in.',
look='A square-cornered lake a few yards from the river, with docks. People fish it, and divers have used it.',
accn='A public park off Wall Street, just south of the bridge on the west bank. Ask the park district before diving.',
links=[L('Shaw Local, Kankakee\'s quarries: the hole story','https://www.shawlocal.com/daily-journal/news/local/2017/04/22/kankakees-quarries-the-hole-story/'),L('Kankakee County Museum, A Walk in the Parks','https://www.kankakeecountymuseum.com/post/a-walk-in-the-nbsp-parks')],
brick='no',bcol='none',stars='2'),

N('maternity-bvm-church-bourbonnais','Maternity of the Blessed Virgin Mary Church and Grotto','Bourbonnais','il','worship','standing',41.15653,-87.87623,'exact','open','drive','','1858',
'The stone church of a French-Canadian colony. The settlers had a log chapel in 1841 and then a frame church, which burned to the ground in September 1853. '
'This one was finished in 1858 after about five years of work, much of it by the parishioners. It is the oldest parish '
'in the county. Behind it is a Lourdes grotto that Brother John Koelzer and men of the parish built stone by stone between 1915 and 1918.',
look='Native limestone walls and a tall steeple on Bourbonnais\'s main street, with a bell of 1867. The grotto is a craggy cave of piled '
'stone among the trees, dedicated to the soldiers of the First World War.',
accn='308 East Marsile Street, beside Olivet Nazarene University. The grounds and grotto are walked by visitors in every season. The county visitor bureau '
'has listed the church as open on weekdays and Saturdays in the daytime; ask the parish.',
hours='?',
links=[K3(158,'Kankakee County historic preservation newsletter, Bourbonnais'),L('Viatorians, the grotto','https://www.viatorians.com/?p=119067')],
brick='no',bcol='none',stars='3'),

N('letourneau-home-bourbonnais','Letourneau Home and Log School','Bourbonnais','il','house','standing',41.15807,-87.88669,'exact','open','drive','','c.1837',
'One of the oldest houses in the county, begun about 1837 as a post office and store for the French-Canadian settlement. George Letourneau, whose '
'name it keeps, bought it in 1854 and raised twelve children here; he was the first mayor of Bourbonnais. In 1985 the house was to be burned as a fire department exercise. Local people '
'saved it, moved it here in June 1986 and restored it. A log school of 1837 was taken apart in 2011 and rebuilt '
'beside it in 2022.',
look='A frame Greek Revival house on a limestone foundation, enlarged between 1854 and 1866. The log school is 20 feet on a side and a story and a half high.',
accn='698 Stratford Drive East, across from the municipal center. Run by the Bourbonnais Grove Historical Society. Open some weekend afternoons; call 815-933-6452.',
hours='?',
links=[KD(365,'Kankakee County landmark form, Letourneau Home')],
brick='no',bcol='none',stars='2'),

N('durham-perry-farmstead','Durham-Perry Farmstead (Perry Farm)','Bourbonnais','il','farm','standing',41.14735,-87.8766,'exact','public','drive','','1840',
'Thomas Durham began this farm in the 1830s with a log cabin, and his house and barns of about 1840 stand together in what is now the middle of town. He '
'was buried near his orchard in 1854. The Perry family farmed it after him. The park district took it over from the state in 1988, and the '
'ground around it is a 169-acre park.',
look='A clapboard Greek Revival house with a porch at one corner, an English barn 43 feet long framed in hand-worked timbers with '
'log rafters that still have their bark, and a smaller horse barn. Two old burr oaks stand by the house. Durham\'s grave is marked just west of it.',
accn='459 North Kennedy Drive, in Perry Farm Park, public land of the Bourbonnais Township Park District. The grounds and trails are open dawn to dusk all year; the house '
'holds park offices.',
links=[KD(364,'Kankakee County landmark form, Durham-Perry Farmstead'),L('Bourbonnais Township Park District, Perry Farm Park','https://www.btpd.org/parks/perry-farm-park/'),ST('f82c569256704e7ea5653227afeb4cd9'),W('Durham–Perry Farmstead')],
builder='Thomas Durham; David Perry',archw='The National Register form names Thomas Durham and David Perry as builders.',
brick='no',bcol='none',stars='3'),

N('indian-caves-bourbonnais','Indian Caves','Bourbonnais','il','rock','standing',41.14651,-87.89344,'site','public','walk','','Named by the settlers, 1838 or later',
'A small rock canyon where Bourbonnais Creek reaches the Kankakee River, with shallow caves in its walls. Thomas Durham bought the '
'ground in 1838 with the rest of his farm. The Perry sisters who came after him did not like people cutting through to reach the caves. The canyon is now a nature preserve, set aside for its rock: it is a slice through a reef from a Silurian sea.',
look='Walls of dolomite, a kind of limestone, with small caves in them. The deepest goes back about 20 feet. The river is at the mouth of the canyon.',
accn='Public land of the Bourbonnais Township Park District, open dawn to dusk all year. The district says the caves can be spotted along the paved Perry Farm Park trails. The ground '
'itself is a dedicated nature preserve, so ask the district (815-933-9905) before leaving the trail, and take nothing.',
links=[L('Bourbonnais Township Park District, Perry Farm Park','https://www.btpd.org/parks/perry-farm-park/'),L('Illinois DNR, Bourbonnais Geological Area','https://dnr.illinois.gov/inpc/area.area3kankakeebourbonnaisgeologicalarea.html'),KD(396,'Kankakee County planning, history of Bourbonnais Township')],
th=(41.14959,-87.89532),thn='Cavalier de LaSalle Park',
brick='no',bcol='none',stars='3'),

N('st-anne-catholic-church-il','St. Anne Catholic Church','St. Anne','il','worship','standing',41.02671,-87.72216,'exact','open','drive','','1872',
'A big stone church in a small French-Canadian town, and a place of pilgrimage since the 1880s. The colony was founded by Father Charles Chiniquy, who was put '
'out of the Catholic church in 1856 and became a Protestant. This building is dated 1872. It holds a bone '
'relic of St. Anne, and the wheelchair of Matilda Cunnea, whose cure here was in the Chicago Tribune in July 1900. The feast is '
'still kept every July 26. Accounts differ on the fire of 1893: one says the church survived it, the village history says it was destroyed and a larger one raised the same year.',
look='Rough stone walls and a square tower topped by a green dome. The dome stands in for a tall steeple wrecked by '
'lightning.',
accn='230 North Sixth Avenue, on its own square block. A parish church; go in at Mass times or at the July novena.',hours='?',
links=[L('Kankakee County Museum, A Miracle at St. Anne','https://www.kankakeecountymuseum.com/post/a-miracle-at-st-nbsp-anne'),L('Waymarking, St. Anne Catholic Church','https://www.waymarking.com/waymarks/WM2XZV_St_Anne_Catholic_Church_St_Anne_IL')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('decatur-state-line-railway-piers','Piers of the Railroad That Never Was','Kankakee River State Park','il','rail','ruins',41.2080,-88.01575,'exact','public','walk','','1869',
'Limestone piers in the Kankakee River for a bridge that never carried a train. The Decatur and State Line Railway was chartered in 1869 and started here the '
'same year. Money ran out, partly because of the Chicago fire of 1871, and the line was dropped with the piers standing and no rails laid to them.',
look='Towers of hand-cut limestone in a row across the river, with one more on land on the north bank, about 15 feet tall. Three stand in the '
'water, and can be seen from the boat launch and from the Warner Bridge upstream.',
accn='State park land, open to visitors. The piers are about 1,000 feet west of Warner Bridge Road, by the Chippewa Campground and boat launch on the '
'north bank. The spot is just inside Will County.',
links=[DNR,L('Forgotten Railways, Roads and Places','http://www.frrandp.com/2019/01/the-railroad-that-never-was.html')],
th=(41.2093,-88.0136),thn='Boat launch lot by Warner Bridge Road',
brick='no',bcol='none',stars='3'),

N('downtown-momence-historic-district','Downtown Momence','Momence','il','town','standing',41.1631,-87.6627,'site','public','walk','','1849–1956',
'A river town whose shop fronts are an open-air catalog of its own brickworks. The Tiffany Enameled Brick Company worked just east of town from '
'1884 to 1943. In 1893 it brought over Isaac Hardy from England to teach glazing, and its shiny bricks went into the first White Castle '
'restaurants and a Chicago railroad station.',
look='Look for glossy white fronts with black patterns at 10 and 22 North Dixie Highway and 116 East Washington. The 1849 Lunchroom Building at 102 North Dixie '
'is a wooden store, the oldest building known here, and the National Hotel of 1853 is by the river end of the street. The Parish Bank of 1914, at 29 '
'North Dixie, has a stained glass dome. Red brick of the 1870s to 1890s fills in between.',
accn='See it from the public sidewalks around Dixie Highway and Washington Street. Most buildings are shops or offices.',
links=[MOM,CITY,W('Downtown Momence Historic District')],
brick='some',bcol='mixed',stars='3'),

N('momence-state-savings-bank','Momence State and Savings Bank','Momence','il','bank','standing',41.16325,-87.66142,'exact','view','walk','','1905',
'A bank that was also an advertisement for the town\'s glazed brick. It was built in 1905, and even the barrel-vaulted safe is lined with it. The '
'city says Momence\'s banks were used in the film Road to Perdition.',
look='Romanesque arches at the corner make a covered doorway. The walls are enameled brick from the Tiffany works in Momence, with red sandstone over '
'the windows and on the big arches.',
accn='128 East Washington Street, at Locust Street. In private business use: look from the sidewalk.',
links=[MOM,CITY],brick='?',bcol='glazed',stars='3'),

N('momence-exchange-bank','Exchange Bank (First National Bank)','Momence','il','bank','standing',41.16323,-87.66298,'exact','view','walk','','1906',
'Edward Chipman, who left the town its library, was president of the bank that put up this temple front in 1906. It became the First National Bank '
'in the Depression, and later a savings bank and offices. The first walk-in safe is still inside.',
look='Red brick with Indiana limestone columns, a large triangular pediment, and carved stone faces. Find the faces.',
accn='103 North Dixie Highway, at Washington Street. Private offices: look from the sidewalk.',
links=[MOM],brick='yes',bcol='red',stars='3'),

N('edward-chipman-public-library','Edward Chipman Public Library','Momence','il','library','standing',41.1639,-87.6609,'exact','open','drive','','1912',
'Edward Chipman left $10,000 in his will for a town library. The building took about $8,000 of it, fixtures included, and opened in December 1912. The board had the '
'words "Erected 1912" ordered cut on the front stones. The minutes also show the architect\'s bill docked $33.39 for a mistake in his drawings.',
look='A small Classical Revival building in textured red brick trimmed with Bedford limestone.',
accn='126 North Locust Street, a block from downtown. Still the public library; call 815-472-2581 for the hours.',hours='?',
links=[CHIP,L('Library history','https://momencelibrary.org/?p=22')],
arch='Charles D. Henry',builder='E. A. Barsalou',archw='The library\'s own history and the National Register form name Charles D. Henry of Kankakee as architect and E. A. Barsalou of Momence as builder.',
brick='yes',bcol='red',stars='2'),

N('graham-historic-house-momence','Graham Historic House','Momence','il','house','standing',41.16358,-87.6630,'exact','open','walk','','1869',
'William Graham, who ran the livery stable, built this wooden house in 1869, and shops grew up around it. The city bought it in 1973 and made it a house '
'museum the next year. After a long repair it opened again in December 2014. The Momence schoolhouse museum, a brick one-room school of 1853 '
'moved from Mount Airy, is a few blocks north on West Fifth Street.',
look='An Italianate house with its first wood siding and hooded arched windows, set back under trees between storefronts. The chimney is '
'glazed Tiffany brick made in town.',
accn='117 North Dixie Highway. City property, open for events and by arrangement; check with the City of Momence.',hours='?',
links=[MOM,CITY],
builder='William Graham',archw='The National Register form says it was built by William Graham.',
brick='no',bcol='none',stars='2'),

N('point-school-grant-park','Point School','Grant Park','il','school','standing',41.22264,-87.63161,'exact','view','drive','','1854',
'A one-room school that taught farm children from 1854 to 1942. Seven feet were added to the front in 1919 for a hall and washrooms, and in the late '
'1970s vandals set fire to one corner. Owners who came later repaired it and filled it with the desks, books and maps of the '
'county\'s country schools.',
look='A plain gabled building in wooden clapboards with a flagpole, a well and a glazed brick chimney of 1919. It '
'stands alone at a bend in Vincennes Trail, on the line of the old road to Chicago.',
accn='Vincennes Trail at County Highway 19, southeast of Grant Park. Private: look from the road. Whether the museum still opens is not known.',
links=[ST('ab447480a581454ca22f628cee0ad0b3'),W('Point School (Grant Park, Illinois)')],
brick='no',bcol='none',stars='2'),

N('milestone-179-hubbard-trail-momence','Milestone 179, Hubbard Trail','Momence','il','curio','standing',41.1722,-87.6421,'area','view','drive','','1834',
'In 1834 the state marked its road from Vincennes, Indiana, to Chicago with a stone at every mile, along the trail blazed by the fur trader Gurdon Hubbard. A Momence history '
'printed for the 1976 bicentennial says number 179 is the only one left on the road there, 179 miles from Vincennes. It was photographed in 1909, and a women\'s group later had it set in '
'concrete. No newer account was found, so it may have moved or gone.',
look='A small, worn upright stone in a block of concrete by the roadside, almost directly across from the old William Nichols house, a brick home of the '
'trail\'s first settlers. The ford called the Upper Crossing was close by to the south.',
accn='Somewhere along Vincennes Trail about a mile east of downtown Momence, just north of the river. The point is the stretch of road and not the stone. '
'Look from the road; the houses are private.',
links=[L('Memories of Momence, 1976','https://archive.org/details/memoriesofmomenc00morr'),CHIP],
conf='lead',brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
'bradley-house-kankakee':'On the long cross-shaped roof beside the river at the end of Harrison Avenue, on Esri satellite pictures.',
'hickox-house-kankakee':'On the gabled roof just north of the Bradley House on Esri satellite pictures; the National Register position falls close by.',
'swannell-house-kankakee':'On the hipped roof with a garage behind its north side, at the street number and beside the National Register position.',
'hunter-hattenburg-house-kankakee':'From the street number and the National Register form\'s river lot; the roof is under big oaks.',
'illinois-central-depot-kankakee':'On the depot roof beside the tracks on Esri satellite pictures.',
'lemuel-milk-stone-barn-kankakee':'OpenStreetMap\'s outline named Lemuel Milk Carriage House, checked on satellite pictures.',
'remington-theatre-kankakee':'On the roof at 150 to 160 North Schuyler Avenue, OpenStreetMap\'s theatre and street number.',
'paramount-theatre-kankakee':'On the theatre roof at 213 North Schuyler Avenue, from OpenStreetMap and satellite pictures.',
'downtown-kankakee-historic-district':'The middle of the business streets, near Court Street and Schuyler Avenue.',
'library-lions-kankakee':'The position given with the lions\' own page, at the library entrance.',
'small-homestead-kankakee-county-museum':'OpenStreetMap\'s point for the museum, on the group of roofs in the park.',
'bird-park-quarry-kankakee':'The middle of the flooded quarry on Esri satellite pictures.',
'maternity-bvm-church-bourbonnais':'OpenStreetMap\'s outline of the church, checked on satellite pictures.',
'letourneau-home-bourbonnais':'On the house roof on satellite pictures, at OpenStreetMap\'s Bourbonnais Grove Historical museum; the log school is about 45 meters south.',
'durham-perry-farmstead':'Between the farmhouse and the two barns on Esri satellite pictures.',
'indian-caves-bourbonnais':'OpenStreetMap\'s cave entrance named Indian Caves; the canyon is under trees in the pictures.',
'st-anne-catholic-church-il':'On the church roof with the green dome on Esri satellite pictures.',
'decatur-state-line-railway-piers':'On the middle of the three piers that show in the river on Esri satellite pictures.',
'downtown-momence-historic-district':'The corner of Dixie Highway and Washington Street; the National Register list\'s own point falls well south of the river.',
'momence-state-savings-bank':'On the corner building at Washington and Locust Streets, the last on the north side of the block.',
'momence-exchange-bank':'On the northwest corner building at Dixie Highway and Washington Street.',
'edward-chipman-public-library':'On the library roof at the National Register position.',
'graham-historic-house-momence':'Under the trees between 111 and 121 North Dixie Highway, by street number order on satellite pictures.',
'point-school-grant-park':'On the small roof at the southwest corner of the road bend, beside the National Register position.',
'milestone-179-hubbard-trail-momence':'On Vincennes Trail north of the river, a mile above Momence as the town history puts it. The stone itself was not located.',
}
