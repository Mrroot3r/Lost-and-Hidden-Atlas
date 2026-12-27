#!/usr/bin/env python3
# Hancock County, Ohio (Findlay, Fostoria's western part, Mount Blanchard, McComb, Rawson), batch oh_hskt, December 27, 2026,
# with ten places elsewhere in Ohio from the leads of batch court_oh1. Sources: National Register records and one form, the
# Historical Marker Database, Visit Findlay, the Hancock Historical Museum, the Hancock Park District, the cities of Findlay and
# Fostoria, Clio, WFIN, the Sculpture Center's Ohio Outdoor Sculpture inventory, Heritage Ohio, Preservation Ohio, the University
# of Findlay, Ohio University, Courthouses.co and Wikipedia. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m=%d'%n)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def CLIO(n,t='Clio'): return L(t,'https://theclio.com/entry/%d'%n)
VF=L('Visit Findlay, historic places','https://visitfindlay.com/?p=1070')

BATCH={'key':'oh_hskt','label':'Ohio: Hancock County (Findlay)','added':'2026-12-27 04:49'}

PLACES=[
N('the-ohio-stone-ship-fostoria','"The Ohio", the stone ship of Fountain Cemetery','Fostoria','oh','curio','standing',41.16342,-83.42840,'exact','public','drive','','c.1917',
'A small ship built of stones, set in a ring of sand beside the gate of Fountain Cemetery. A plaque on the back names '
'Bradfield Hamilton of Fostoria as "designer and bilder", spelled that way. The city says he also built the gate, arch and fence in 1917, and the main '
'mausoleum. The Ohio sculpture inventory found little on why the ship was made.',
look='A stone ship, smaller than life, riding in a round bed of sand just left of the stone arch as you come in. A front plaque reads '
'"THE OHIO". Farther along are the Lady Fountain of 1895 by J. W. Fiske of New York, with four women in classical dress, and a Civil War monument.',
accn='702 Van Buren Street, a city cemetery. Drive in at the arch and see it on foot, with the usual respect. The page read gives office hours but no gate hours.',
links=[L('Ohio Outdoor Sculpture inventory: The Ohio','https://www.sculpturecenter.org/oosi/items/show/1551'),L('City of Fostoria: Fountain Cemetery','https://fostoriaohio.gov/fountain-cemetery'),L('Ohio Outdoor Sculpture inventory: Lady Fountain','https://www.sculpturecenter.org/oosi/items/show/1555')],
builder='Bradfield Hamilton',archw='The plaque on the ship names him designer and builder; the City of Fostoria\'s page agrees.',
brick='no',bcol='none',stars='3'),

N('fostoria-mausoleum','Fostoria Mausoleum','Fostoria','oh','burial','standing',41.16387,-83.42665,'area','public','drive','','1910 or 1917',
'A Classical Revival public mausoleum in Fountain Cemetery, on the National Register since 1978. The Register names the Latchaw Brothers as '
'architects and gives 1910; the city says Bradfield Hamilton, who made the stone ship at the gate, built the main mausoleum in 1917.',
look='The city places it at the east end of the cemetery. It says the last burial there was in 1977 and that few people visit. Interior not checked.',
accn='702 Van Buren Street, a city cemetery: walk the grounds and look from outside. Whether the doors are ever open was not found.',
links=[NR('78002085'),L('City of Fostoria: Fountain Cemetery','https://fostoriaohio.gov/fountain-cemetery')],
arch='Latchaw Brothers',builder='Bradfield Hamilton',archw='The National Register record names the architects; the City of Fostoria names the builder.',
brick='?',stars='2'),

N('marcus-dana-house-fostoria','Marcus Dana House','Fostoria','oh','house','standing',41.16575,-83.42164,'exact','view','drive','','1836 or 1840',
'A Greek Revival house beside the old village square of Risdon, platted in 1832 and now part of Fostoria. A marker at the square says Risdon has the oldest house in the city, without naming it. The National Register '
'record gives both 1836 and 1840 for it.',
look='An early house among trees at the west side of County Line Street, which is the edge of Hancock County. Interior not checked.',
accn='707 North County Line Street. A private house: look from the sidewalk only.',
links=[NR('80003095'),HM(100139,'Risdon Square')],brick='?',stars='2'),

N('boss-glove-factory-findlay','Boss glove factory and Harmonia Hall','Findlay','oh','industry','standing',41.03914,-83.65464,'exact','view','drive','','1887–1961',
'Built in 1887 as Harmonia Hall, the home of a German musical society, with a mansard roof. In 1903 it became a glove factory, and the Boss '
'company added three-story wings behind it in 1905 and 1910. In 1910 it had 450 workers, the largest factory in Findlay and the largest of the '
'company\'s branches. Gloves were made here until 1961.',
look='A long three-story brick block, once red and since painted, with paired six-over-six windows, many of them boarded when the Register form '
'was written in 2018. The hall is the end at the corner of Main Cross and Liberty: look for round-arched windows between raised brick piers. The mansard is gone '
'and the roof is flat.',
accn='317 West Main Cross Street, at Liberty Street. Private property, used for storage and offices in 2018: look from the sidewalk.',
links=[NR('100002879')],
builder='Alge Brothers',archw='The National Register form names Alge Brothers as contractors of the 1905 and 1910 additions; the builder of the hall is not known.',
brick='no',bcol='painted',stars='3'),

N('first-congregational-church-findlay','Old First Congregational Church','Findlay','oh','worship','standing',41.03877,-83.65161,'exact','view','walk','','1867',
'Built by a congregation that split from the First Presbyterian Church during the Civil War, and thought to be the oldest religious building left in the county. The '
'members disbanded in the 1880s. It was then an armory, the newspaper\'s printing house from 1909, and county offices with the probate court from 1991. A city walking tour dates it 1865, other sources 1867.',
look='A tall church body with a small steepled tower at the front corner, facing the courthouse square, under a green roof on the '
'satellite picture. Preservation Ohio put it on its lists of most endangered places in 2024 and 2026: in January 2026 the county was '
'talking of taking it down for parking and had not decided.',
accn='308 Dorney Plaza, beside the county courthouse. Owned by the county. Look from the plaza. It may be gone: check before a special trip.',
links=[VF,L('Preservation Ohio: 2026 most endangered sites','https://preserveohio.com/2026-ohios-most-endangered-historic-sites'),L('Findlay walking tour (PDF)','http://visitfindlay.com/wp-content/uploads/2020/03/Historic-Findlay-Walking-Tour-2019.pdf')],
brick='?',stars='3'),

N('st-michael-church-findlay','St. Michael the Archangel, the old church','Findlay','oh','worship','standing',41.03963,-83.65960,'exact','view','drive','','1866, 1889',
'The parish\'s first church, of 1856, burned on February 14, 1866. Six months later, on August 19, Bishop Rappe laid the cornerstone of this one. '
'It was 45 by 90 feet and cost $6,000. The gas boom doubled the parish, and 45 feet were added in 1889.',
look='A long, narrow church with a tall steeple at the street end, restored in 2001. A stone in front tells the parish story. Interior not checked.',
accn='617 West Main Cross Street. Still a church of the parish, whose main church is now on the east side of town. Look from the street; service times were not checked.',
links=[HM(146416,'St. Michael Parish'),VF],brick='?',stars='2'),

N('mason-chapel-ame-findlay','Mason Chapel A.M.E. Church','Findlay','oh','worship','standing',41.03159,-83.65485,'exact','view','drive','','1887–1892',
'The church of Findlay\'s Black congregation, begun in 1887 on a lot given by Judge D. J. Cory and finished under the Reverend John H. Mason, whose name '
'it took. The first building was 20 by 40 feet and cost $2,000. The state marker calls its first minister, Thomas A. Woodson, a great-grandson of Sally Hemings.',
look='A small church, added to over the years, with an Ohio Historical Marker in front. Interior not checked.',
accn='845 Liberty Street. An active church when the marker was put up in 2006: look from the street.',
links=[HM(29179,'Mason Chapel A.M.E. Church')],brick='?',stars='2'),

N('john-engleman-house-findlay','John Engleman House','Findlay','oh','house','standing',41.03446,-83.64423,'exact','view','drive','','c.1837',
'Said to be the oldest building still standing in Findlay: the museum says 1837, Preservation Ohio 1836. The town\'s first Catholic Mass was held '
'here in 1840. The YMCA owned it and planned to take it down, then took it off the demolition list in March 2023.',
look='A small early house. Preservation Ohio listed it among the state\'s most endangered places in 2026 and said it was "deteriorating from neglect".',
accn='404 East Lincoln Street. Private and closed: look from the sidewalk. It may be gone: check before a special trip.',
links=[L('Preservation Ohio: 2026 most endangered sites','https://preserveohio.com/2026-ohios-most-endangered-historic-sites'),HM(146416,'St. Michael Parish, naming the house')],
brick='?',stars='2'),

N('downtown-findlay','Downtown Findlay historic district','Findlay','oh','town','standing',41.03955,-83.65025,'site','public','walk','','1870–1935',
'The business streets of a town made by natural gas. After the great Karg well came in in January 1886, free or cheap gas drew at least sixteen glass '
'works and many other factories. The National Register district runs along Main, West Sandusky and West Main Cross Streets.',
look='Late Victorian and early twentieth century fronts along Main Street with the courthouse of 1888 at the middle. The old First Congregational Church stands behind the courthouse and the '
'glove factory three blocks west. The Register names the firm of Weary and Kramer among the architects.',
accn='Public sidewalks, with street parking. The buildings are shops, offices and homes.',
links=[NR('85000402'),L('Visit Findlay: the gas boom','https://visitfindlay.com/gas-boom'),HM(29174,'the glass industry')],
brick='?',stars='3'),

N('old-fire-station-findlay','Old Fire Station No. 1','Findlay','oh','fire','standing',41.04566,-83.64998,'exact','view','walk','','1909',
'Findlay\'s first fire station, dated to 1909 by the local radio news. Later the city\'s traffic department used it, until 2019.',
look='The old station stands at the corner of Main and Cherry Streets, a little north of the river. Deed restrictions protect the outside.',
accn='401 North Main Street. The city offered it for sale by sealed bid in the summer of 2026; who has it now was not found. Look from the sidewalk.',
links=[L('WFIN, on the station and other old buildings','https://wfin.com/?p=1836360')],brick='?',stars='2'),

N('central-auditorium-findlay','Central Auditorium (Marathon Center)','Findlay','oh','theatre','standing',41.03961,-83.65244,'site','open','walk','','c.1939–2015',
'An Art Deco auditorium built for Findlay\'s high school at the end of the 1930s. The school closed in 2013 and was to be torn down, but '
'people in town organized and the auditorium was kept, inside a new arts center that opened in 2015.',
look='The old hall is the core of the newer building. Its Art Deco style is the arts center\'s own description.',
accn='200 West Main Cross Street. Run as the Marathon Center for the Performing Arts: go in for a show.',
links=[L('Marathon Center: the story','https://www.mcpa.org/about/the-mcpa-story'),L('Hancock Historical Museum: Central Auditorium','https://hancockhistoricalmuseum.org/central-auditorium')],
brick='?',hours='Ticket office Mon to Fri 11 to 4; the hall for shows',stars='2'),

N('hull-flater-house-findlay','Hull-Flater House (Hancock Historical Museum)','Findlay','oh','mansion','standing',41.03718,-83.65602,'exact','open','drive','','c.1880',
'A Victorian house built by the Hull family in the 1880s or just before, and the county museum\'s home since 1971. Around it the museum has gathered other old buildings: the Crawford log house of the 1840s from Biglick '
'Township, the DeWald-Funk house from Bascom, and the Davis house of 1843, which was cut into four pieces to be moved in 2009.',
look='Tour the house and the log cabin. The barn holds a Buckeye Traction Ditcher, a trench-digging machine, and another building has three Grant cars and an Adams truck.',
accn='422 West Sandusky Street. Run by the Hancock Historical Museum Association. Admission in the page read: adults $5, seniors $3, children $2.',
links=[L('Hancock Historical Museum: the campus','https://hancockhistoricalmuseum.org/campus'),NR('73001476'),CLIO(6645)],
hours='Wed to Fri 10 to 4, Sun 1 to 4',brick='?',stars='3'),

N('little-red-schoolhouse-findlay','Little Red Schoolhouse','Findlay','oh','school','standing',41.03804,-83.59305,'exact','open','drive','','1882',
'The one-room school of Marion Township\'s District No. 3. The marker says 1882; the National Register gives 1864 and one museum page the 1840s. It closed in 1936, was a granary '
'for 36 years, and was given to the museum in 1972 and restored by retired teachers.',
look='A small brick schoolhouse with its outhouses, water pump, oil lamps and wood stove, in a little park east of town.',
accn='8884 County Road 236, in Brucklacher Memorial Park. Owned by the Hancock Historical Museum. Visit Findlay says it is shown on Sundays in August or by appointment; the outside can be seen any time.',
links=[HM(166988,'Marion Township School District No. 3'),NR('96000883'),VF],
hours='?',brick='yes',bcol='red',stars='3'),

N('elijah-pelton-jones-mansion-findlay','Elijah Pelton Jones mansion','Findlay','oh','mansion','standing',41.03668,-83.64612,'exact','view','drive','','c.1867',
'A Second Empire mansion of about 1867, twenty years before the gas boom. The National Register record says 1863. Heritage Ohio, which listed it for sale, '
'says the first two floors, the roof and the porches have been fully restored.',
look='A tall house with a mansard roof and porches, on East Sandusky Street. A marker stands in front. Interior not checked.',
accn='313 East Sandusky Street. Private; it has been used as an event house and was listed as sold. Look from the sidewalk.',
links=[NR('85000563'),L('Heritage Ohio: 313 East Sandusky Street','https://www.heritageohio.org/property/313-e-sandusky-street')],
brick='?',stars='3'),

N('john-decker-house-findlay','John H. Decker House','Findlay','oh','mansion','standing',41.02459,-83.65072,'exact','view','drive','','1888',
'The house of the owner of the Ohio Tin and Copper Company, built in 1888 as a showpiece for his trade. The outside is trimmed with '
'intricate tinwork that advertised what the shop could do.',
look='A Second Empire house with fish-scale slates on the mansard, corbelled brick and ornament in tin. The roof first had iron cresting too.',
accn='1304 South Main Street, on a street known for its big gas boom houses. A private house: look from the sidewalk.',
links=[CLIO(103061)],brick='?',stars='3'),

N('william-carlin-house-findlay','William L. Carlin House ("High Tower")','Findlay','oh','mansion','standing',41.02747,-83.64979,'exact','view','drive','','1888',
'Built in 1888 for William Carlin, mayor of Findlay from 1886 to 1888, as the gas boom began, and a state senator. A president of the Buckeye Traction Ditcher '
'company and the inventor H. Fort Flowers lived here afterwards.',
look='A Queen Anne house whose tower copies the one on the county courthouse up the street.',
accn='1109 South Main Street. A private house: look from the sidewalk.',
links=[CLIO(96984)],brick='?',stars='3'),

N('linaweaver-house-findlay','Dr. Albert Linaweaver House','Findlay','oh','house','standing',41.02525,-83.65071,'exact','view','drive','','1904',
'A Classical Revival house of 1904 designed by the doctor who lived in it, according to the National Register record.',
look='One of the later big houses on South Main Street. Interior not checked.',
accn='1224 South Main Street. A private house: look from the sidewalk.',
links=[NR('83001988')],arch='Albert H. Linaweaver',archw='The National Register record names Dr. Albert H. Linaweaver as architect.',
brick='?',stars='2'),

N('donnell-house-findlay','James C. Donnell II House','Findlay','oh','mansion','standing',41.03157,-83.64978,'exact','view','drive','','c.1937',
'A Tudor Revival mansion of about 1937, put up where a Second Empire house of 1875 had stood. It is said to have had the '
'first central air conditioning in Findlay.',
look='About twenty rooms under a slate roof brought from Italy, with lead-coated copper.',
accn='839 South Main Street. Private: look from the sidewalk.',
links=[CLIO(96985)],brick='?',stars='2'),

N('andrew-powell-homestead-findlay','Andrew Powell Homestead','Findlay','oh','farm','standing',41.00706,-83.69236,'exact','view','drive','','1871–1902',
'An Italianate country house that Andrew Powell designed and built himself. The National Register record gives three years for it: 1871, 1872 and 1902.',
look='The house stands alone on the south side of the road with a quarry on the far side. Interior not checked.',
accn='9821 County Road 313, southwest of Findlay. A private home: look from the road.',
links=[NR('86003449')],arch='Andrew Powell',builder='Andrew Powell',archw='The National Register record names Andrew Powell as architect and builder.',
brick='?',stars='2'),

N('adams-school-findlay','Adams School','Findlay','oh','school','standing',41.04223,-83.66252,'exact','view','drive','','1888',
'A neighborhood school of the gas boom years. The National Register gives 1888 and calls it Italianate and Colonial Revival. It has been turned into homes.',
look='A big old school block with a hipped roof, among houses on the west side. Interior not checked.',
accn='826 Washington Street. Private homes now: look from the sidewalk.',
links=[NR('04000832')],brick='?',stars='2'),

N('old-main-university-of-findlay','Old Main, University of Findlay','Findlay','oh','school','standing',41.05375,-83.65148,'exact','view','drive','','1883–1886',
'The first building of Findlay College, 171 by 107 feet, one of the largest college buildings in Ohio when it opened in September 1886 and the only one heated '
'by natural gas. It cost $51,662.95. The tower lost two stories in 1912, and a fire in 1938 did $75,000 of damage.',
look='A long hall facing North Main Street behind the Griffith Memorial Arch of 1923. The 1,522 pound McShane bell, taken down in 1991, has hung at the center of the campus since 2003.',
accn='1000 North Main Street. A working university building: walk the grounds and look from outside.',
links=[HM(29182,'Findlay College'),HM(228467,'the college bell'),L('University of Findlay: timeline','https://www.findlay.edu/about-uf/university-history/historical-timeline')],
brick='?',stars='3'),

N('riverside-park-findlay','Riverside Park and the old waterworks','Findlay','oh','park','standing',41.04305,-83.63209,'site','public','drive','','1888–1936',
'The town waterworks, dam and reservoir were begun here in 1888. In 1906 it became an amusement park that drew trainloads of people from as far as '
'Cleveland, with a dance pavilion, a 2,000-seat auditorium and a beach in the old reservoir. A 250-passenger steamer ran up from Main Street.',
look='The band shell, the shelters and the pool bath house were built in 1936 from the bricks of the old waterworks. The rides ran until 1977 and are gone. The '
'song "Down by the Old Mill Stream" was written about this river.',
accn='231 McManness Avenue. A city park, with the waterfront run by the Hancock Park District; the city\'s page says open dawn to dusk from April 1 to November 1. Parking in the park.',
links=[HM(29569,'Riverside Park and Old Mill Stream')],brick='?',stars='3'),

N('great-karg-well-findlay','Site of the Great Karg Well','Findlay','oh','industry','marker',41.04335,-83.65506,'site','public','drive','','1886',
'On January 20, 1886, drillers here struck gas that poured out at 12 million cubic feet a day. It caught fire and burned for four months. The roar '
'was heard six miles off and the glow seen for forty, and grass near it stayed green through the winter. The well started Findlay\'s gas boom.',
look='A stone put up on June 21, 1937 "in humble pride by the people of Findlay Ohio", on a small green by the river. Nothing of the well shows.',
accn='The north end of Liberty Street, at the Blanchard River. City land run by the Hancock Park District, with a small lot.',
links=[HM(79306,'the Great Karg Well'),L('Visit Findlay: the gas boom','https://visitfindlay.com/gas-boom')],
brick='no',bcol='none',stars='1'),

N('township-road-241-iron-bridge','Township Road 241 iron bridge, Riverbend','Findlay','oh','bridge','standing',41.03386,-83.56070,'exact','public','walk','','1895',
'A one-lane wrought-iron truss of 1895, shipped by rail from Canton and hauled out by wagon. It carried Township Road 241 over the Blanchard '
'River for 114 years. In 2009 it was moved into this park as a showpiece, and a covered bridge took its place.',
look='A Pratt through truss with cast-iron plaques over the portals naming the builder and the county commissioners who bought it. It lies in '
'the trees on the loop trail, a short walk from the lot.',
accn='Riverbend Recreation Area, 16618 Township Road 208, east of Findlay. Hancock Park District land with parking lots.',
links=[HM(262712,'Township Road 241 Bridge'),HM(262697,'Covered Bridge')],
builder='Canton Bridge Company',archw='The marker in the park names the Canton Bridge Company as builder.',
th=[41.03308,-83.56007],thn='The north parking lot of Riverbend Recreation Area.',
apart='township-road-241-covered-bridge: the iron bridge was moved into the park; the covered bridge stands on the road where it used to be',
brick='no',bcol='none',stars='3'),

N('township-road-241-covered-bridge','Township Road 241 covered bridge','Findlay','oh','cbridge','standing',41.03511,-83.56409,'exact','public','drive','','2009',
'A modern covered bridge, two lanes wide, built in 2009 where the iron bridge of 1895 had stood. Zachrich Construction of Defiance built it. The old bridge is on show in the park next door.',
look='A single timber span under a green metal roof, over the Blanchard River in the woods at the west edge of Riverbend Recreation Area.',
accn='On Township Road 241, a public road open to cars. Park in Riverbend Recreation Area, off Township Road 208, and walk.',
links=[HM(262697,'Covered Bridge')],builder='Zachrich Construction Company',archw='The marker in the park names the builder.',
th=[41.03178,-83.56176],thn='The west parking lot of Riverbend Recreation Area.',
brick='no',bcol='none',stars='2'),

N('powell-bridge-hancock-ohio','Powell Bridge','Rawson','oh','bridge','standing',40.98003,-83.72982,'exact','public','drive','','1895',
'A little iron pony truss of 1895 by the Smith Bridge Company, still carrying a farm road after more than 125 years.',
look='Three panels, about 40 feet long, pinned at the joints, on stone abutments capped with concrete. It crosses a creek between open fields.',
accn='On a public road through farm fields southwest of Findlay. The road is narrow: pull well off, and keep off the farm fields.',
links=[L('History in Your Own Backyard: Powell Bridge','https://historyinyourownbackyard.com/?p=4887')],
builder='Smith Bridge Company',archw='History in Your Own Backyard names the Smith Bridge Company.',
brick='no',bcol='none',stars='2'),

N('millgrove-depot-findlay','Millgrove depot (Northwest Ohio Railroad Preservation)','Findlay','oh','rail','standing',41.08390,-83.64103,'exact','open','drive','','1885',
'A wooden depot of 1885 from the Toledo and Ohio Central line at Millgrove, taken apart in 2005 and put up again here in 2006 by '
'a railroad preservation group. It also runs a quarter-scale train round the grounds.',
look='The little depot beside full-size railroad cars, inside a loop of small track, with a museum building and model layouts.',
accn='12505 County Road 99, north of Findlay. Run by Northwest Ohio Railroad Preservation, open on its event and season days; no regular hours are given on its page.',
links=[L('Northwest Ohio Railroad Preservation','https://nworrp.org/'),L('Hancock County stations','https://www.west2k.com/ohstations/hancock.shtml'),L('Visit Findlay','https://visitfindlay.com/places/northwest-ohio-railroad-preservation')],
hours='?',brick='no',bcol='none',stars='3'),

N('findlay-bo-depot','Baltimore and Ohio depot, Findlay','Findlay','oh','rail','standing',41.04724,-83.64630,'exact','view','drive','','',
'A small wooden station of the Baltimore and Ohio Railroad, left standing beside the track. A list of Ohio stations calls it vacant. No building date was found.',
look='A dark little building in the angle between Crystal Avenue and the railroad.',
accn='Near Crystal Avenue and Walnut Street. Private and closed, beside a working railroad: look from the street and keep off the track.',
links=[L('Hancock County stations','https://www.west2k.com/ohstations/hancock.shtml')],
brick='no',bcol='none',stars='2'),

N('rawson-depot','Rawson depot','Rawson','oh','rail','standing',40.95331,-83.78359,'exact','public','drive','','1898',
'The village named itself for a railroad president to get a railroad, then waited seventeen years for the first train. This wooden station of 1898 '
'went up after the fire of 1887, which burned nearly the whole business street. It was moved to the park on June 11, 1951.',
look='A low frame depot of the Lake Erie and Western, later the Nickel Plate, now among the trees of the village park. Interior not checked.',
accn='In the village park at Rawson, with a loop drive. Look from outside.',
links=[HM(67548,'Rawson and the Railroads'),L('Hancock County stations','https://www.west2k.com/ohstations/hancock.shtml')],
brick='no',bcol='none',stars='2'),

N('hamlin-house-mount-blanchard','Hamlin House','Mount Blanchard','oh','mansion','standing',40.89412,-83.55737,'site','view','drive','','1882',
'An oversized brick mansion at the end of a very small village, built in 1882 by a livestock dealing family with 720 acres. The story goes that Maylongton Hamlin '
'wanted it bigger than the house of his rival up the street. Weekend railroad excursions brought people to see it.',
look='Three floors in the Italian style with eight fireplaces of painted marble and soapstone and two copper bathtubs, by Visit Findlay\'s account. Owners who restored '
'it used 150 gallons of stripper on the woodwork.',
accn='511 South Main Street. A private house: look from the sidewalk.',
links=[VF,HM(93927,'Mt. Blanchard')],brick='?',stars='3'),

N('ioof-building-mount-blanchard','Odd Fellows building, Mount Blanchard','Mount Blanchard','oh','lodge','standing',40.89885,-83.55700,'exact','view','drive','','1890',
'The Odd Fellows built this in 1890. Since then it has been a general store, a movie theater, a skating rink, a harness shop, apartments, the polling place and '
'the bank.',
look='The corner building at the village\'s main crossing. Interior not checked.',
accn='Southwest corner of Main and Clay Streets. Private: look from the sidewalk.',
links=[VF],brick='?',stars='2'),

N('mckinnis-litzenberg-farm','McKinnis-Litzenberg Farmstead','Findlay','oh','farm','standing',41.05984,-83.76366,'site','public','drive','','1847',
'A pioneer farm kept as a park. Charles and Mary McKinnis came here in 1822 and built the farmhouse in 1847. The barn, a three-bay English barn of about the '
'1850s, was taken apart and raised again in 1993 with 70 percent of its old timbers.',
look='A plain Greek Revival farmhouse in clapboard, the pine-framed barn and the farmyard, with trails in the woods behind. People in costume work the farm on program days.',
accn='6100 US 224 West, in Litzenberg Memorial Woods. Hancock Park District land with parking. The house is open for programs; no regular hours were found.',
links=[HM(93378,'Indian Green and the farmstead'),L('Hancock Park District: Litzenberg Memorial Woods','https://hancockparks.com/parks/litzenberg-memorial-woods')],
brick='no',bcol='none',stars='3'),

N('mccomb-presbyterian-church','First Presbyterian Church, McComb','McComb','oh','worship','standing',41.10655,-83.79566,'exact','view','drive','','1855–1856',
'The oldest Presbyterian church building still in use in the county. John R. Porter and William Bensinger, who took part in the Andrews locomotive raid of the Civil War '
'and were among the first to get the Medal of Honor, belonged here.',
look='A village church of the 1850s with an Ohio Historical Marker at the corner. One of the country\'s first Boy Scout troops was formed in the building in 1910. Interior not checked.',
accn='South Church and West South Streets. An active church when the marker was put up in 1984: look from the street.',
links=[HM(157030,'McComb First Presbyterian Church')],brick='?',stars='2'),

N('st-johns-lutheran-mccomb','St. John\'s Evangelical Lutheran Church','McComb','oh','worship','standing',41.10618,-83.79307,'exact','view','drive','','1885',
'A wooden country church of 1885 built for a German-speaking congregation. Its oak beams, rafters and joists were hewn by hand.',
look='A plain frame church with stained glass put in in 1902. Interior not checked.',
accn='203 West South Street, a block from the old Presbyterian church. Look from the street; whether services are still held was not checked.',
links=[HM(93657,'St. John\'s Evangelical Lutheran Church')],brick='no',bcol='none',stars='2'),

N('pleasant-view-church-bluffton','Pleasant View Church and Clymer Cemetery','Bluffton','oh','worship','standing',40.95146,-83.87470,'exact','view','drive','','1872',
'A red brick country church of 1872, built for a United Brethren congregation of 56. It took the place of the wooden Clymer Church of 1851 across the road. The men '
'of the church dug the basement by hand in 1949.',
look='A brick church with a belfry restored in 1987, alone among fields with Clymer Cemetery around it. The addition is of 1979. Inside, the floor slopes and there is a balcony.',
accn='Township Road 37, about 3 miles north of Bluffton. A Methodist church in the article read: look from the road or the cemetery.',
links=[L('Bluffton Icon: the church\'s history','https://www.blufftonicon.com/node/55854')],
brick='yes',bcol='red',stars='2'),

# Leads from the batch court_oh1, elsewhere in Ohio
N('silas-bingham-house-athens','Silas Bingham House','Athens','oh','house','standing',39.32195,-82.10506,'exact','open','drive','','c.1804',
'A two-story log house, the oldest house in Athens, where the county held its first court. Silas Bingham, a veteran of the Revolution, was the county\'s first sheriff. '
'Sources date it 1803, 1804 or 1805. John Newton Templeton, the first Black graduate of Ohio University, lodged here in the 1820s.',
look='A big log house with rooms furnished as in 1800 to 1860 and things of the Bingham family. It has been moved twice: to State Street in 1853 and to this corner in 1987.',
accn='97 Richland Avenue, on the Ohio University campus by the Convocation Center. University offices and the visitor parking desk are inside.',
links=[L('Ohio University: Bingham House','https://www.ohio.edu/building-directory/bingham-house'),HM(10909,'The Silas Bingham House'),L('The Post: House of History','https://projects.thepostathens.com/SpecialProjects/silas-bingham-house-athens-ohio-history/')],
hours='Mon to Fri 7:30 to 4:30 (visitor parking desk)',brick='no',bcol='none',stars='3'),

N('haning-hall-athens','Haning Hall (old Athens post office)','Athens','oh','post','standing',39.32737,-82.10284,'exact','view','walk','','1906 or 1911',
'The old Athens post office. Ohio University says 1906, while the National Register gives 1911 and names James Knox Taylor as architect. The university bought it in 1964, and its first computer center was here.',
look='A three-story Classical Revival post office on West Union Street, listed on the National Register with the courthouse and city hall. The university\'s page calls it unoccupied.',
accn='35 West Union Street, on the campus edge. Ohio University building: look from the sidewalk.',
links=[L('Ohio University: Haning Hall','https://www.ohio.edu/building-directory/haning-hall'),NR('79001782'),W('Athens Governmental Buildings')],
arch='James Knox Taylor',archw='The National Register record for the group names James Knox Taylor.',
brick='?',stars='2'),

N('athens-city-hall-oh','Athens City Hall','Athens','oh','gov','standing',39.32937,-82.10057,'exact','view','walk','','1874',
'The city building of the 1870s, still in use. Its bell, cast by the Buckeye Bell Company of Cincinnati in 1875, called out the volunteer firemen and told them the ward. It has been restored after years in an empty cupola.',
look='A cupola with four clock faces, which stood still for about a century after the works were taken out in 1919 and run again now. A zinc fountain statue of Hebe from the courthouse corner has been brought inside.',
accn='East Washington Street, a few steps from the courthouse. A working city building: look from the sidewalk, or go in on business.',
links=[NR('79001782'),L('The Post, on the bell and the statue','https://www.thepostathens.com/r/a27d25ed6a'),L('Citizen Portal, on the restored clock','https://cpo.soar.com/articles/8047037/Ohio/Original-bell-clockworks-and-statue-brought-back-to-Athens-City-Hall-after-restoration'),W('Athens Governmental Buildings')],
brick='?',stars='2'),

N('lawyers-row-jefferson-ohio','Lawyers Row and the old probate court','Jefferson','oh','gov','standing',41.73863,-80.77018,'site','view','walk','','c.1850, 1870',
'Two small county buildings beside the old courthouse. Lawyers Row, a line of law offices, went up about the time the courthouse was rebuilt after a fire in 1850. The probate court got its own building in 1870.',
look='Lawyers Row is long and low, in white painted wood with deep bracketed eaves and a boardwalk, and looks like a train station. A two-story red brick building stands on the north '
'side of the courthouse. Courthouses.co gives that one the name Lawyers Row, says J. M. Watters built it in 1869 and 1870, and does not mention the wooden one.',
accn='Beside the old courthouse at Jefferson and Chestnut Streets. County grounds: look from outside.',
links=[W('Ashtabula County Courthouse Group'),NR('75001316'),L('Courthouses.co: Ashtabula County','https://courthouses.co/us-states/o-u/ohio/ashtabula-county/')],
arch='J. M. Watters',archw='Courthouses.co names J. M. Watters as architect and contractor of the brick building of 1869 and 1870.',
brick='some',bcol='mixed',stars='2'),

N('old-delaware-county-jail-ohio','Old Delaware County jail and sheriff\'s house','Delaware','oh','jail','standing',40.30193,-83.06894,'exact','open','walk','','1878',
'The sheriff\'s family lived in the front, with two parlors, and the prisoners in the back, in cells for sixteen men and two women. It cost $25,845 and was the county jail until 1988. The county historical society bought it in 2021.',
look='A Queen Anne front in red brick with the cell block behind it. The cells can be seen on a tour.',
accn='20 West Central Avenue, near the old courthouse. Owned by the Delaware County Historical Society.',
links=[CLIO(165567),L('Delaware County Historical Society: the jail','https://www.delawareohiohistory.org/?p=9973'),NR('90001083'),L('Courthouses.co: Delaware County','https://courthouses.co/us-states/o-u/ohio/delaware-county/')],
arch='David W. Gibbs',archw='The National Register record and the historical society name David W. Gibbs of Toledo; Courthouses.co names Robert N. Jones of Radnor.',
hours='First Friday of the month, 6 to 8 pm, free (as given by Clio)',brick='yes',bcol='red',stars='3'),

N('old-highland-county-jail-hillsboro','Old Highland County jail','Hillsboro','oh','jail','standing',39.20288,-83.61220,'exact','view','walk','','1894–1895',
'A stone jail of 1895 by Joseph W. Yost, who designed courthouses all over Ohio and West Virginia. The sheriff\'s family lived in it too. The county prosecutor has offices there now.',
look='A stone building beside the old courthouse. A newspaper that went through it found fine woodwork in the house part and an old cell that held four.',
accn='Behind the Highland County Courthouse. County offices: look from outside.',
links=[L('Times-Gazette: a tour of the old jail','https://www.timesgazette.com/?p=4113'),L('Courthouses.co: Highland County','https://courthouses.co/?p=11181')],
arch='Joseph W. Yost',builder='Jerry Foley',archw='The Times-Gazette names the architect; Courthouses.co names Jerry Foley as stone mason.',
brick='?',stars='3'),

N('meigs-county-jail-pomeroy','Meigs County jail and sheriff\'s house','Pomeroy','oh','jail','standing',39.02793,-82.03348,'exact','view','walk','','1894–1896',
'A jail with a house for the sheriff\'s family, who lived in it until 1984: eighteen sheriffs in all. In 2017 it was still the sheriff\'s office and could hold only five prisoners.',
look='Red brick, on the east side of the old courthouse under the river hill.',
accn='East Second Street at the courthouse. It was a working sheriff\'s office in 2017: look from the street.',
links=[L('Courthouses.co: Meigs County','https://courthouses.co/?p=11223'),L('WOUB, 2017','https://woub.org/?p=202513')],
brick='yes',bcol='red',stars='2'),

N('old-mercy-hospital-mount-vernon-ohio','Old Mercy Hospital','Mount Vernon','oh','inst','standing',40.39396,-82.48231,'exact','view','walk','','1918–1919',
'A town hospital that grew out of a two-story brick house and was added to in 1926, 1929, 1938 and 1953. It closed in 1984, and since 1996 it has held county offices and a courtroom.',
look='A four-story red brick block in a Georgian manner, with a white portico of six square posts and later wings behind.',
accn='117 East High Street, just east of the courthouse. County Service Center: look from the street.',
links=[L('Courthouses.co: Knox County','https://courthouses.co/us-states/o-u/ohio/knox-county/')],
brick='yes',bcol='red',stars='2'),

N('peoples-bank-circleville','People\'s Bank (Marfield Bank)','Circleville','oh','bank','standing',39.60219,-82.94665,'site','view','walk','','1848',
'Circleville was laid out in rings round its courthouse and by 1860 had been rebuilt square. By the National Register nomination, this little bank of 1848 is the only building left with '
'a lot line that still follows the old circle. The county historical society restored it in 1972.',
look='A two-story brick and stone front with a plaque that reads "Last building on original circle 1848".',
accn='133 to 135 West Main Street. Look from the sidewalk; who uses it now was not found.',
links=[W('Circleville Historic District'),HM(189648,'Peoples Bank'),NR('78002171')],
brick='?',stars='3'),

N('circleville-city-hall','Circleville City Hall','Circleville','oh','gov','standing',39.60108,-82.94584,'site','view','walk','','1861',
'The city building of 1861, by the local architect William Doane, who called for a "Romano-Tuscan" style.',
look='Deep eaves on wooden brackets and a wooden cupola. The National Register survey of 1977 found it in excellent condition.',
accn='On South Court Street, a block south of Main Street. Look from the sidewalk; its present use was not checked.',
links=[W('Circleville Historic District'),NR('78002171')],
arch='William Doane',archw='Wikipedia, from the Register nomination.',
brick='?',stars='2'),
]
PIN_NOTES={
'the-ohio-stone-ship-fostoria':'On the round bed just left of the gate arch as seen on the satellite picture.',
'fostoria-mausoleum':'The city puts it at the east end of the cemetery. The pin is in the loop of drives there; which roof is the mausoleum could not be told on the satellite picture, and the National Register point falls among trees nearby.',
'marcus-dana-house-fostoria':'The address point, on the roof of the house among trees.',
'boss-glove-factory-findlay':'The address point, on the corner of the factory block.',
'first-congregational-church-findlay':'The address point, on the long roof with a small tower at its front corner; the satellite picture is undated.',
'st-michael-church-findlay':'On the roof of the church, behind the marker.',
'mason-chapel-ame-findlay':'The address point.',
'john-engleman-house-findlay':'The address point; the satellite picture is undated.',
'downtown-findlay':'In Main Street at Main Cross Street, the middle of the district.',
'old-fire-station-findlay':'The address point.',
'central-auditorium-findlay':'The address point of the arts center.',
'hull-flater-house-findlay':'The address point.',
'little-red-schoolhouse-findlay':'On the small roof among the trees, at the address point.',
'elijah-pelton-jones-mansion-findlay':'The address point.',
'john-decker-house-findlay':'The address point.',
'william-carlin-house-findlay':'The address point, which agrees with Clio.',
'linaweaver-house-findlay':'The address point.',
'donnell-house-findlay':'The address point, which agrees with Clio.',
'andrew-powell-homestead-findlay':'On the roof of the only house at the address.',
'adams-school-findlay':'On the big hipped roof at the address point.',
'old-main-university-of-findlay':'On the long building behind the entrance walk from Main Street.',
'riverside-park-findlay':'The address point in the park, near the pool.',
'great-karg-well-findlay':'The marker\'s point at the river end of Liberty Street.',
'township-road-241-iron-bridge':'On the truss, which shows in the trees north of the loop drive.',
'township-road-241-covered-bridge':'On the green roof over the river.',
'powell-bridge-hancock-ohio':'On the bridge deck.',
'millgrove-depot-findlay':'On the dark-roofed building inside the loop of track.',
'findlay-bo-depot':'On the small dark roof between the avenue and the railroad.',
'rawson-depot':'On the long roof at the top of the park\'s loop drive.',
'hamlin-house-mount-blanchard':'On the largest house set back on the west side at the south end of the village; the address lookup gives only a point in the street, so the house was matched to the description.',
'ioof-building-mount-blanchard':'On the long roof at the southwest corner of the crossing.',
'mckinnis-litzenberg-farm':'In the farmyard, between the buildings seen on the satellite picture; which one is the 1847 house was not told apart.',
'mccomb-presbyterian-church':'On the roof of the church at the northwest corner of the crossing.',
'st-johns-lutheran-mccomb':'The address point.',
'pleasant-view-church-bluffton':'On the church roof beside the cemetery.',
'silas-bingham-house-athens':'The address point.',
'haning-hall-athens':'On the roof of the building at the address.',
'athens-city-hall-oh':'On the long roof fronting East Washington Street at the address point.',
'lawyers-row-jefferson-ohio':'On the long pale roof southwest of the old courthouse, taken for the wooden row; the brick building is north of the courthouse.',
'old-delaware-county-jail-ohio':'On the building at the address, set back from the avenue.',
'old-highland-county-jail-hillsboro':'On the building with the many-sided roof at the northwest corner of the courthouse.',
'meigs-county-jail-pomeroy':'On the turreted house against the east side of the courthouse.',
'old-mercy-hospital-mount-vernon-ohio':'The address point.',
'peoples-bank-circleville':'On the building at the address beside the one slanting side wall in the row.',
'circleville-city-hall':'On the corner building at the address lookup\'s point for City Hall; not confirmed by a picture.',
}
