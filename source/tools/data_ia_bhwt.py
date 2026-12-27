#!/usr/bin/env python3
# Black Hawk County, Iowa (Waterloo, Cedar Falls, La Porte City, Dunkerton and the farms round them), batch ia_bhwt,
# December 27, 2026, with one waiting lead from Scott County (Herb's Crib). Sources: National Register forms (Park Service),
# the Cedar Falls Historical Society, the Grout Museum District, the University of Northern Iowa's building histories,
# Preservation Iowa, the Iowa Department of Transportation's historic bridge pages, the City of Waterloo and local news.
# Every pin was looked at on Esri satellite pictures; no Iowa state flight is wired in.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
CFHS=L('Cedar Falls Historical Society: its museums','https://www.cedarfallshistory.org/who-we-are')
GROUT=L('Grout Museum District: hours','https://www.groutmuseumdistrict.org/visit/hours.aspx')

BATCH={'key':'ia_bhwt','label':'Iowa: Black Hawk County','added':'2026-12-27 12:51'}

PLACES=[
N('ice-house-museum-cedar-falls-ia','Ice House Museum','Cedar Falls','ia','industry','standing',42.53849,-92.44881,'exact','open','walk','','1921–1922',
'A round ice house beside the Cedar River, put up for Hugh Smith after his wooden one burned in 1921. Ice cut from the river each '
'winter was kept in here for the rest of the year. The historical society says it was built to hold 16 million pounds. When '
'refrigerators ended the trade it was a sale barn, a skating rink and a boat club\'s storage, was condemned, and opened as a museum on June 24, 1979.',
look='A drum of hollow clay tile about 100 feet across under one great peaked roof with nothing but trusses to hold it up. It is round so that only one wall '
'touches the ice. Inside are the tools once used to cut ice from the river outside.',
hook='Built to hold 16 million pounds of river ice.',
accn='121 Center Street, next to the river and the dam. City property, run by the Cedar Falls Historical Society. Admission is $5, free for ages 12 and under. '
'It closes for the winter and the society says it opens again in May 2027. The flood of 2008 got in, so expect closures at high water.',
links=[FORM('76f0d479-0e8b-4502-b2b6-e7405049ba82'),W('Cedar Falls Ice House'),CFHS],
builder='Cedar Falls Construction Company',archw='The National Register form names the builder and gives no architect.',
hours='Closed for the season until May 2027',brick='no',stars='4'),

N('sans-souci-island-waterloo-ia','Sans Souci Island','Waterloo','ia','town','traces',42.51585,-92.37192,'area','public','walk','','1898–2008',
'A wooded island of about 100 acres in the Cedar River that was a resort and then a neighborhood. A two story hotel with wide porches opened in 1898, and '
'cottages and the town\'s first golf course followed. The hotel closed in 1908 and was torn down in 1917. About 40 to 50 people still '
'lived here in June 2008, when the river broke a sandbag dike. Everyone left, and all the houses were taken down.',
look='Woods and deer, with a trail through them. Visitors tell of old stone stairs that lead to nothing, a stone structure and a wing dam in the river. Take care '
'on the stairs. The hotel\'s own ground, at the south tip, was dredged away in the 1960s for a tractor works.',
hook='A resort island whose last houses went after the 2008 flood.',
accn='Sans Souci Drive, off Conger Street. The City of Waterloo keeps it as a quiet recreation area with a trail and river access for fishing. There are no '
'utilities. The page read gives no hours. Low ground: stay off when the river is up.',
links=[L('City of Waterloo: Sans Souci Island','https://ci.waterloo.ia.us/departments/engineering/waterloo_whitewater_park/sans_souci_island.php'),
L('Atlas Obscura','https://atlasobscura.com/places/sans-souci-island'),L('The Sans Souci Hotel, county history pages','https://iagenweb.org/blackhawk/people/bhcnancie/articlesone.html'),W('Sans Souci Island')],
th=[42.51386,-92.36729],thn='End of Sans Souci Drive, where the pavement stops',conf='mixed',brick='?',stars='3'),

N('rath-packing-administration-building-waterloo-ia','Rath Packing Company Administration Building','Waterloo','ia','industry','standing',42.49260,-92.32360,'exact','view','drive','','1925–1951',
'The head office of a meat packing works that Preservation Iowa calls the largest in the country in 1941. The offices went up in 1925 and grew '
'in the 1940s and in 1951. Rath closed in 1985 and the building has stood empty. In April 2024 the city sold it for $1 to a developer who planned 87 apartments for older '
'people, with the city to pull it down if the money could not be found.',
look='Office Gothic in dark brick and Bedford limestone: pointed trim, a carved shield with the letter R, and odd concrete finials along the top.',
hook='A Gothic head office for a meat packer, empty since 1985.',
accn='1515 Sycamore Street. Closed: look from the street. In August 2025 the city council was still backing the developer\'s bid for tax credits. A contract '
'notice of July 2026 lists other old Rath buildings, at 1442 Sycamore Street, for demolition. Whether work has begun on this one was not found.',
links=[FORM('8d0c3773-e254-4936-b7c2-ac985caae4d7'),L('KWAY radio: the 2024 sale','https://kwayradio.com/?p=26384')],
arch='John S. Bartley',builder='John G. Miller Construction Company',archw='The National Register form names both. Preservation Iowa spells the architect Hartley.',
brick='no',bcol='dark',stars='3'),

N('campbell-baking-company-waterloo-ia','Campbell Baking Company (SingleSpeed Brewing)','Waterloo','ia','industry','standing',42.49707,-92.34203,'exact','open','walk','','1927',
'A bread factory in the dress of a Spanish mission. Campbell opened it in 1927, and it later baked Wonder Bread and Hostess cakes. A brewery took '
'over the empty building and opened there about 2017.',
look='Pale yellow brick with notched parapets, red tile roofs and small red clay ornaments, 291 feet long. The brewery kept what it could: the old floors, the doors of the '
'proofing room, the oven controls, and a conveyor turned into a bike rack.',
hook='A Wonder Bread bakery turned brewery, with the oven controls still on the wall.',
accn='325 Commercial Street. A working brewery and restaurant. The visitor bureau says there are tours on Saturdays at 2 pm.',
links=[FORM('c94ef941-dbc9-4394-9d91-da27e4cea5ee'),L('Experience Waterloo: the bakery turned brewery','https://experiencewaterloo.com/blog/a-beer-is-a-terrible-thing-to-waste/')],
arch='Mills, Rhines, Bellman and Nordhoff',builder='John G. Miller Construction Company',archw='The National Register form names both. The architects were from Toledo, Ohio.',
hours='?',brick='no',bcol='buff',stars='3'),

N('walnut-street-baptist-church-waterloo-ia','Walnut Street Baptist Church','Waterloo','ia','worship','standing',42.50244,-92.33341,'exact','view','walk','','1908',
'A three sided church for a three sided lot. The Baptists built it in 1908, and the preacher Billy Sunday is said to have spoken here. It has been empty since 2010. Habitat '
'for Humanity bought it (2016 in one account, 2018 in another), had made the outside secure by 2020, and was working on new uses in 2023.',
look='Red brick on a triangular plan, with three half round bays and a tower set off center. Look for the leafy panels on it, in the manner of Louis Sullivan.',
hook='A triangular church on a triangular lot.',
accn='415 Walnut Street, where Walnut cuts across the street grid. Closed and under repair when last reported: look from the sidewalk.',
links=[FORM('dc6a6df1-d490-483a-bf01-132d0bd6194d'),W('Walnut Street Baptist Church (Waterloo, Iowa)'),
L('Pat Kinney: new life for historic Waterloo buildings','https://patkinney.substack.com/p/creating-new-life-for-historic-waterloo')],
arch='Clinton P. Shockley',archw='The National Register form names the architect.',conf='mixed',
brick='yes',bcol='red',stars='3'),

N('grace-methodist-mt-moriah-church-waterloo-ia','Grace Methodist Church (Mt. Moriah)','Waterloo','ia','worship','standing',42.50095,-92.33100,'exact','view','walk','','1911–1912',
'A domed temple of a church, begun in May 1911 and dedicated in May 1912. Mt. Moriah Baptist Church bought it in 1996. Preservation Iowa put it on '
'its endangered list in 2017 because of heavy decay. Wikipedia gives 1913 as the year it was finished.',
look='A large eight sided dome behind a porch of six Ionic columns, each 22 feet tall, in Bedford stone. A clock is set in the terra cotta of the gable above them.',
hook='An eight sided dome behind six stone columns, on the endangered list.',
accn='633 Walnut Street. Private church property: look from the sidewalk. Whether services are still held there was not found.',
links=[FORM('55f6c330-f20e-489e-87c4-01e773be4767'),W('Grace Methodist Episcopal Church (Waterloo, Iowa)')],
arch='Turnbull and Jones',archw='The National Register form names Turnbull and Jones.',conf='mixed',
brick='?',stars='3'),

N('soldiers-memorial-hall-waterloo-ia','Black Hawk County Soldiers Memorial Hall','Waterloo','ia','lodge','standing',42.49532,-92.33843,'exact','view','walk','','1915',
'A riverside clubhouse the county built in 1915 for its war veterans. Civil War veterans had asked for one since 1909, and voters turned it down once before they said yes. It still carries the name in stone on one side and '
'in neon on the other.',
look='Dark brown brick under a wide tile roof, with big half round windows and stone balls on the piers beside the door. The stonework reads "19", "15" and "Soldiers Memorial Hall". '
'"Veterans Memorial Hall" is in neon letters toward the river. The little park has a Civil War fountain of 1930 and a small Statue of Liberty.',
hook='Its name is in carved stone on the street side and in neon on the river side.',
accn='West Fifth Street at the river. The park and walk are open ground. No opening hours for the hall were found.',
links=[FORM('2fdd25cc-ba6a-460e-a5f0-b631dea9e241'),L('SAH Archipedia','https://sah-archipedia.org/node/12590')],
arch='John G. Ralston',archw='The National Register form names Ralston. SAH Archipedia credits Mortimer B. Cleveland.',conf='mixed',
stone='Soldiers Memorial Hall',stonew='Quoted in the National Register form, with "19" and "15" beside it',
brick='no',bcol='dark',stars='3'),

N('fire-station-no-2-waterloo-ia','Fire Station No. 2 (El Mecca Shrine Club)','Waterloo','ia','fire','standing',42.49387,-92.33822,'exact','view','walk','','1907',
'The only early fire station left in Waterloo when it was listed in 1988. Firemen used it from 1907 to 1969, and a Shriners\' club took it over in 1976.',
look='Two smooth columns with leafy stone tops, dark red-brown brick striped with pale stone, and "Fire Station No. 2" on a stone below the attic window. '
'The year is carved near the door. The stone was likely cut by Carl H. Moline, whose yard was a block away. One of the two brass poles was still inside in 1988.',
accn='716 Commercial Street. A private club when listed: look from the sidewalk.',
links=[FORM('f0bf9d3f-b4fa-4018-845e-defb9b986926'),W('Fire Station No. 2 (Waterloo, Iowa)')],
arch='John G. Ralston',archw='The National Register form names Ralston.',
stone='Fire Station No. 2',stonew='Quoted in the National Register form, which says 1907 is carved near the entrance',
brick='yes',bcol='red',stars='2'),

N('chicago-great-western-freight-depot-waterloo-ia','Chicago Great Western freight depot','Waterloo','ia','rail','standing',42.49645,-92.33416,'exact','view','walk','','1903',
'A railroad freight house from 1903, when Waterloo was mad for a new material: concrete block cast to look like rough stone. Its form of 1988 says it '
'may stand on limestone saved from an earlier depot a block away. The railroad sold it in 1977.',
look='Walls of rough block with a row of round arched freight doors. A smooth band and a line of pale brick loop from arch to arch.',
accn='East Sixth Street, between Sycamore Street and the river, beside the tracks. Private: look from the street. What it is used for now was not found.',
links=[FORM('09712be9-0f6f-48ba-a956-e6b913284c11')],
brick='no',stars='2'),

N('russell-lamson-hotel-waterloo-ia','Hotel Russell-Lamson','Waterloo','ia','hotel','standing',42.49412,-92.33868,'exact','view','walk','','1912–1914',
'An eight story hotel of 250 rooms by a busy firm of Chicago architects. It opened in September 1914 and is now 90 apartments, after repairs '
'finished in 2012.',
look='Red brick of the kind used on Chicago\'s Blackstone Hotel, over a base of Bedford limestone. The lobby was finished in walnut with black and white tile.',
accn='209 West Fifth Street. Homes now: look from the sidewalk.',
links=[FORM('adf0ed8f-7d81-4ba2-96d1-9fda3d9cbfee'),L('Sherman Associates: the restoration','https://www.sherman-associates.com/properties/russell-lamson/case-study')],
arch='Marshall and Fox',archw='The National Register form names Benjamin H. Marshall and C. E. Fox of Chicago.',
brick='yes',bcol='red',stars='2'),

N('rensselaer-russell-house-waterloo-ia','Rensselaer Russell House','Waterloo','ia','house','standing',42.49398,-92.34561,'exact','open','walk','','1861',
'A brick Italianate house of 1861, one of the oldest in Waterloo, built for a real estate investor and banker with bricks brought from Dubuque. The family gave the town '
'the square across the street in 1871. The house is now a museum.',
look='A cupola on the roof, arched windows, iron cresting and tall fluted columns with leafy tops on the porches. Look for the small star shaped clamps on the '
'outside walls. The Snowden House of 1878, another brick Italianate, stands just behind it on Washington Street.',
accn='520 West Third Street. Run by the Grout Museum District. Guided tours by appointment only, $15.',
links=[FORM('3373b21f-7483-4ae1-8277-639570416c02'),GROUT,FORM('888fc1e4-3ec0-4a83-89ae-352a2543297a','Snowden House: National Register form (PDF)')],
hours='By appointment only',brick='?',stars='3'),

N('dunsmore-house-waterloo-ia','Dunsmore House','Waterloo','ia','house','standing',42.51324,-92.33734,'exact','view','drive','','c. 1866',
'A small stone house of about 1866. Its National Register form of 1977 calls it the only house of limestone block left in the Waterloo and Cedar Falls area. It was a '
'living history museum in the 1970s. The city bought it back in 2012, and it has stood empty. Preservation Iowa listed it as endangered in 2022.',
look='A plain story and a half of rough local limestone, five openings wide with the door in the middle.',
hook='The last limestone block house in town, empty and on the endangered list.',
accn='902 Logan Avenue. City property, closed and in poor shape: look from the sidewalk. Nothing newer than 2022 was found on its fate.',
links=[FORM('5dc0b26b-062f-459f-bc47-3b23c3ded775'),L('Preservation Iowa: Dunsmore House','https://preservationiowa.org/most-endangered/dunsmore-house/')],
builder='Thomas Chadwick',archw='The National Register form names the stonemason.',
brick='no',stars='3'),

N('national-cattle-congress-electric-park-waterloo-ia','National Cattle Congress and Electric Park','Waterloo','ia','amuse','standing',42.51004,-92.37383,'site','view','drive','','1902–1936',
'Two old show grounds side by side. The streetcar company opened Electric Park in 1902 and it once had three roller coasters, the last of them gone by 1933. A fire took '
'most of the park, and the ballroom that replaced it (1934 or 1936, its own page gives both) had Glenn Miller and Guy Lombardo at 25 cents a head. Next to it the '
'dairy show put up the Hippodrome in 1919, and raised its roof in 1936.',
look='The Hippodrome is the big arena, with over 5,000 seats. SAH Archipedia likes the stables best: bare hollow tile walls, stepped gables and round metal vents '
'in a row along the roofs. The ballroom has a floor of 81 by 63 feet and a low stage under high arches.',
hook='Big bands played here for a quarter, on the ashes of an amusement park.',
accn='257 Ansborough Avenue. Fairgrounds of the National Cattle Congress: go in for an event. The ballroom was closed for repairs, with bookings due again in 2027.',
links=[L('National Cattle Congress: Electric Park Ballroom','https://nationalcattlecongress.com/electric-park-ballroom'),L('SAH Archipedia','https://sah-archipedia.org/node/12604'),
L('University of Northern Iowa: early years','https://historyofblackhawkcounty.uni.edu/CattleCongress/early_years.htm'),W('The Hippodrome')],
conf='mixed',brick='?',stars='3'),

N('master-service-station-waterloo-ia','Master Service Station','Waterloo','ia','shop','standing',42.49470,-92.34182,'exact','view','walk','','1930',
'A "super service station" of 1930, from the days when one stop did it all. It had five departments and could wash six cars at once. It wraps round its corner in an L, with a tower at the bend to catch '
'the eye of drivers.',
look='Fancy brickwork in painted colors, with little arches, pendants and pointed caps on the piers, and red tile roofs on the tower and wings.',
accn='Jefferson Street at Park Avenue. Private: look from the sidewalk. What it is used for now was not found.',
links=[FORM('e6d0311e-2260-4dbf-a6f0-8ee391454130'),W('Master Service Station (Waterloo, Iowa)')],
builder='John G. Miller Construction Company',archw='The National Register form names the builder.',
brick='no',bcol='painted',stars='2'),

N('behrens-rapp-filling-station-cedar-falls-ia','Behrens-Rapp Filling Station','Cedar Falls','ia','shop','standing',42.53813,-92.44791,'exact','open','walk','','1925',
'A little gas station two brothers, John and William Behrens, built in 1925 at another corner of town. John Rapp came to work there in 1943 and pumped gas until May 1990. A new highway '
'would have taken it, so it was moved here on July 21, 1993, and made into a visitor center.',
look='A hipped roof that runs out over the drive on brick pillars, a ring of light bulbs, and old pumps with glass tanks so you could see the gas you paid for.',
hook='One man ran the pumps here for 47 years.',
accn='221 West First Street, by the railroad and the Ice House. Kept by the Cedar Falls Historical Society.',
links=[L('Cedar Falls Historical Society: Rapp station','https://www.cedarfallshistory.org/dig-deeper-rapp-filling-station'),CFHS],
hours='May to October, daily 10 to 8',brick='?',stars='3'),

N('little-red-schoolhouse-cedar-falls-ia','Little Red Schoolhouse (Bennington No. 5)','Cedar Falls','ia','school','standing',42.53826,-92.44710,'exact','open','walk','','1909',
'A one room country school of 1909 that also served as the voting place for Bennington Township. The county bought it after it closed, moved it to a park in 1968, and '
'it came to this corner in October 1988 (one page of the society\'s says 1987).',
look='It was white for most of its life: the red paint came with the move to the park. Inside are the bell, a pot-bellied stove, slates and a sand table.',
accn='First and Clay Streets. Free. Kept by the Cedar Falls Historical Society, which says it opens again in May 2027.',
links=[CFHS,L('Preservation Iowa','https://preservationiowa.org/schools/bennington-5-r-little-red-schoolhouse-museum/'),
L('University of Northern Iowa rural schools','https://museum.library.uni.edu/node/100090')],
conf='mixed',hours='May to October: Wed, Sat, Sun 2 to 4:30',brick='no',stars='2'),

N('barnum-house-victorian-museum-cedar-falls-ia','Victorian House Museum (Barnum House)','Cedar Falls','ia','house','standing',42.53576,-92.44863,'exact','open','walk','','1861–1863',
'A brick villa built for Azel D. Barnum at the start of the Civil War. Sources give 1861, 1862 and 1863. It was cut into apartments in the 1920s, and the historical '
'society bought it in 1966.',
look='A glassed cupola that did a job: it drew cool air up from the cellar through wooden ducts in the walls. The fluted porch columns came later. A large '
'model railroad is set up inside.',
hook='The cupola was air conditioning.',
accn='308 West Third Street. Free. Cedar Falls Historical Society. Closed from December 19, 2026 to February 1, 2027.',
links=[CFHS,L('Cedar Falls Historical Society: the house','https://www.cedarfallshistory.org/newpage1'),L('SAH Archipedia','https://sah-archipedia.org/node/12285')],
conf='mixed',hours='Tue to Sat 10 to 4, Sun 1 to 4 (February to mid-December)',brick='?',stars='3'),

N('black-hawk-hotel-cedar-falls-ia','Black Hawk Hotel','Cedar Falls','ia','hotel','standing',42.53728,-92.44588,'exact','open','walk','','c. 1880–1915',
'A downtown hotel that has taken guests since the 1880s, on a spot with an inn since 1853. The National Register form dates it to 1884 as Burr\'s Hotel, '
'the hotel itself says the late 1870s. It was made over in 1914 and 1915, when it swallowed the bank next door. The hotel says it is the second longest running '
'in the country.',
look='A steep roof that curves inward, with wooden dormers and four brick chimneys, above painted stone window heads. Pressed tin ceilings remain inside.',
accn='115 Main Street. A working hotel of 28 rooms.',
links=[FORM('3f379007-e233-4c01-a832-519e63eb7a57'),L('The hotel\'s own history','https://www.theblackhawkhotel.com/about/')],
arch='John G. Ralston',archw='The National Register form names Ralston for the work of 1914 and 1915.',conf='mixed',
hours='?',brick='?',stars='2'),

N('cotton-theatre-oster-regent-cedar-falls-ia','Cotton Theatre (Oster Regent)','Cedar Falls','ia','theatre','standing',42.53765,-92.44592,'exact','open','walk','','1910',
'Frank Cotton\'s opera house opened on June 23, 1910 with a comedy called "The Rejuvenation of Aunt Mary". It became a movie house in the 1920s. It came close to being razed, and '
'the last owners gave it to the community theatre in 1991, which restored it for $1.2 million.',
look='An Italian Renaissance front in reddish brick with darker brown brick for trim, a limestone arch at the door and a metal cornice.',
accn='103 Main Street. Home of the Cedar Falls Community Theatre: go in for a show.',
links=[FORM('dddbeceb-0494-4906-8346-a0f84f0127df'),W('Cotton Theatre'),L('Cedar Falls Community Theatre: history','https://www.mycfct.org/our-history')],
arch='Alban and Fisher',archw='The National Register form names the architects.',
hours='?',brick='yes',bcol='red',stars='2'),

N('uni-campanile-cedar-falls-ia','Campanile, University of Northern Iowa','Cedar Falls','ia','landmark','standing',42.51498,-92.46053,'exact','public','walk','','1924–1926',
'A bell tower of about 100 feet, paid for by students, teachers and alumni and timed for the college\'s fiftieth birthday. Ground was broken in November 1924, and about 12,500 people came to hear the first '
'15 bells on September 19, 1926. There have been 47 since 1968, and the big clock, a gift in 1925, went in two years later. Most of the '
'tower was rebuilt between 1993 and 1995, and the bells came home from another repair in May 2023.',
look='Brick from Rockford, Illinois, laid in a pattern called English cross bond, on Minnesota granite with Indiana limestone trim.',
hook='The walls are up to 37 inches thick, to carry 47 bells.',
accn='In the middle of a state university\'s campus, with a paved plaza round it. The grounds are open. Whether anyone can go up was not checked.',
links=[L('University library: history of the Campanile','https://scua.library.uni.edu/node/42'),L('Inside UNI','https://insideuni.uni.edu/node/16259')],
archw='The university\'s history names Proudfoot, Bird and Rawson for an early sketch of 1920 and no architect for the finished tower.',
brick='?',stars='3'),

N('dunkerton-bridge-ia','Dunkerton Bridge','Dunkerton','ia','bridge','standing',42.57320,-92.16207,'exact','public','walk','','1909',
'A concrete arch bridge from the early days of such things, designed and built by the Marsh Engineering Company of Des Moines. The county signed for it on May 8, 1909 '
'and took it over that November. Only walkers use it now.',
look='Three low arches, 212 feet end to end and only 14 feet wide, with solid concrete rails. A plate gives the builders and the year.',
accn='Over Crane Creek, between Marble Street and the park on the north bank. The Iowa Department of Transportation says it is kept for people on foot.',
links=[FORM('b38a84c1-2fbc-4afb-820d-f144dedbb2bb'),
L('Iowa DOT: Dunkerton Bridge','https://iowadot.gov/transportation-development/location-environment/all-historic-bridges/concrete-spandrel/dunkerton-bridge')],
arch='Marsh Engineering Company',builder='Marsh Engineering Company',archw='The bridge plate, quoted in the National Register form, says designed and built 1909 by the company.',
stone='Designed & Built 1909 By Marsh Engineering Co., Des Moines, Iowa',stonew='The bridge plate, quoted in the National Register form after the names of the county supervisors',
brick='no',stars='3'),

N('st-francis-church-barclay-ia','St. Francis Church, Barclay','Dunkerton','ia','worship','standing',42.54117,-92.18262,'exact','view','drive','','1862',
'A country church of limestone, decided on and finished within the year 1862. The stone came from a farm quarry on the west bank of the Wapsipinicon River. The bishop founded the parish that December.',
look='The church stands alone among fields with its graveyard beside it. A newer hall is built behind.',
accn='7830 East Airline Highway, southeast of Dunkerton. A Catholic church. A church directory lists Mass on Sunday at 10 am, which was not confirmed with the parish.',
links=[L('Loras College: St. Francis, Barclay','https://omka01.loras.edu/items/show/5793')],
brick='no',stars='2'),

N('bennington-no-4-school-waterloo-ia','Bennington No. 4 school','Waterloo','ia','school','standing',42.59970,-92.29733,'exact','view','drive','','1911',
'A one room school that local carpenters and farmers built in 1911, on a rise open to the wind. They left out every window on the north side to keep the cold out. The '
'township sold it in 1958, and neighbors began to restore it in 1997.',
look='Clapboard with a bell tower, two windows at each end and a blank north wall. It was given a tin ceiling so as to look as good as the schools around it.',
hook='No windows on the north side, on purpose.',
accn='Corner of Bennington and Sage Roads, about 7 miles north of Waterloo. Private: look from the road.',
links=[FORM('abb2be08-2b6c-4397-b299-11526f984fad'),W('Bennington No. 4')],
brick='no',stars='2'),

N('lange-farmstead-la-porte-city-ia','Lange Farmstead','La Porte City','ia','farm','standing',42.38060,-92.07401,'exact','view','drive','','1887–1916',
'A blacksmith\'s farm that is a small museum of homemade concrete. August Lange came in 1887. He dragged two cottages here with horses and joined them into one house, and round 1911 and 1912 '
'he cast farm sheds in concrete slabs and tilted them up, a new idea then.',
look='The barn, blacksmith shop and concrete chicken house are on the east side of the road, the house and a stone smokehouse in the trees on the west side. The chicken house has a rooster '
'pressed into its north wall and the year 1911 on the west one.',
hook='A concrete chicken house with a rooster cast in the wall.',
accn='8214 Spring Creek Road, northeast of La Porte City. A private farm: look from the public road that runs through the middle of it.',
links=[FORM('0eaa4f81-e05a-410e-98b2-cc092da0cef8'),W('August H.J. and Justena Lange Farmstead Historic District')],
builder='August H. J. Lange',archw='The National Register form says Lange built the farm buildings himself.',
stone='1911',stonew='Pressed into the west wall of the chicken house, as the National Register form describes',
brick='no',stars='3'),

N('la-porte-city-town-hall-fire-station-ia','La Porte City Town Hall and Fire Station','La Porte City','ia','gov','standing',42.31379,-92.19188,'exact','open','walk','','1876–1911',
'Town hall upstairs, fire engines below, and a jail on the side. The hall dates to 1876 on its National Register form (other pages say 1870 or 1878), and '
'the two story brick jail was added in 1911. The fire department stayed until 1968. It is now part of the town\'s museum.',
look='Two round arched doors for the engines and a tall metal false front hiding a plain gable. The jail is the small brick block on the north side. A log cabin of 1861 is part of the museum too.',
hook='The brick jail of 1911 is still attached.',
accn='413 Chestnut Street. The La Porte City FFA Historical and Ag Museum, whose main building is at 408 Main Street. Admission is $3.',
links=[FORM('5e6605c8-69a4-4dbc-b094-1cd8fe4566ac'),L('La Porte City museum','https://www.laportecitymuseum.org/')],
conf='mixed',hours='Thu and Fri 10 to 5, or by appointment',brick='?',stars='3'),

N('la-porte-city-interurban-station-ia','La Porte City Station','La Porte City','ia','rail','standing',42.31534,-92.19270,'exact','view','walk','','1912',
'A trolley station on Main Street. The Waterloo, Cedar Falls and Northern ran its electric cars into the middle of town, which took a slow detour off the main line, and '
'gave it up in 1928. The building became the library and mayor\'s office.',
look='Five wide round arches in a row and brick laid in a herringbone below the windows. Main Street is still paved with brick, and next door is the Syndicate Block of 1891, the '
'largest store building the town ever had.',
accn='202 Main Street. City property: look from the sidewalk.',
links=[FORM('720cbd75-8d33-44ae-8925-87363c23beac'),FORM('b4dffdc8-bb4f-4724-b242-b1afc3358992','Syndicate Block: National Register form (PDF)')],
builder='Waterloo, Cedar Falls and Northern Railroad',archw='The National Register form names the railroad.',
brick='?',stars='2'),

N('herbs-crib-davenport-ia','Herb\'s Crib','Davenport','ia','barn','standing',41.64799,-90.50437,'exact','view','drive','','1926',
'A round corn crib 50 feet across that Herbert Schneckloth built on the family farm in 1926, with tile from Adel, Iowa.',
look='The round roof stands at the southeast corner of the farmyard. Farm trees and other buildings may hide much of it from the road.',
accn='23553 200th Avenue, north of Davenport, about 3 miles east of US 61 off LeClaire Road. A private farm, open only when the Iowa Barn Foundation puts it on a tour: look from the road at other times.',
links=[L('Iowa Barn Foundation: Herb\'s Crib','https://iowabarnfoundation.org/?p=1306')],
builder='Herbert Schneckloth',archw='The Iowa Barn Foundation names him as the builder.',
brick='no',stars='2'),
]

PIN_NOTES={
'ice-house-museum-cedar-falls-ia':'The round roof is plain on the satellite picture.',
'sans-souci-island-waterloo-ia':'The middle of the wooded island as OpenStreetMap maps it. The stairs and other remains were not located.',
'chicago-great-western-freight-depot-waterloo-ia':'The long building beside the tracks at East Sixth Street, matched to the lots on the National Register form. The Register\'s own point is off in the river.',
'fire-station-no-2-waterloo-ia':'The second lot from the corner of West Sixth and Commercial, as the National Register form gives it.',
'master-service-station-waterloo-ia':'The L shaped building on the south corner of Jefferson and Park.',
'national-cattle-congress-electric-park-waterloo-ia':'The Hippodrome as OpenStreetMap maps it. Clouds hide the grounds on the satellite picture.',
'uni-campanile-cedar-falls-ia':'The tower and its shadow show on the satellite picture.',
'lange-farmstead-la-porte-city-ia':'The barn east of the road.',
'bennington-no-4-school-waterloo-ia':'The small building northeast of the crossroads.',
'herbs-crib-davenport-ia':'The round roof at the corner of the farmyard on the satellite picture.',
'rath-packing-administration-building-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'campbell-baking-company-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'walnut-street-baptist-church-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'grace-methodist-mt-moriah-church-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'soldiers-memorial-hall-waterloo-ia':'The tile roofed building by the Fifth Street bridge on the satellite picture.',
'russell-lamson-hotel-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'rensselaer-russell-house-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'dunsmore-house-waterloo-ia':'The street address, matched to the building on the satellite picture.',
'behrens-rapp-filling-station-cedar-falls-ia':'The small square roof on First Street west of the playground on the satellite picture.',
'little-red-schoolhouse-cedar-falls-ia':'The small gabled building near First and Clay on the satellite picture.',
'barnum-house-victorian-museum-cedar-falls-ia':'The street address, matched to the building on the satellite picture.',
'black-hawk-hotel-cedar-falls-ia':'The street address, matched to the building on the satellite picture.',
'cotton-theatre-oster-regent-cedar-falls-ia':'The street address, matched to the building on the satellite picture.',
'dunkerton-bridge-ia':"OpenStreetMap's point for the bridge, moved onto the span on the satellite picture.",
'st-francis-church-barclay-ia':'The older of the two buildings beside the graveyard on the satellite picture.',
'la-porte-city-town-hall-fire-station-ia':'The street address, matched to the building on the satellite picture.',
'la-porte-city-interurban-station-ia':'The street address, matched to the building on the satellite picture.',
}
