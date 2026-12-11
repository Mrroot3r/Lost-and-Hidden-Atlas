# Iron furnaces of New England (Massachusetts, Connecticut, Vermont, Rhode Island): the first blast furnaces in English
# America at Quincy and Saugus, a colonial cannon foundry village at Easton, a Salisbury-district furnace and the company
# village it fed at Lime Rock, an ironmaster's house at Lakeville, the Forest Dale stack in Vermont and a Hope Furnace cannon.
# Read from the National Park Service's Saugus pages, National Register records and forms, Wikipedia, HMdb marker pages,
# the Salisbury Association, the Ames Free Library, Rhode Tour, the American Legion memorial register, the Land
# Preservation Society of Norton, Trinity Lime Rock's own pages and the Vermont Historical Society.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
SAIR_HRS = ['Saugus Iron Works: operating hours and seasons (National Park Service)', 'https://www.nps.gov/sair/planyourvisit/hours.htm']
SAIR_INFO = ['Saugus Iron Works: basic information (National Park Service)', 'https://home.nps.gov/sair/planyourvisit/basicinfo.htm']
LRFORM = ['Lime Rock Historic District nomination form (National Park Service)', 'https://npgallery.nps.gov/GetAsset/eec31f40-ec61-4f8f-acb0-38a96b3feed7']

BATCH={'key':'furn_newe_gswr','label':'Iron furnaces, New England','added':'2026-12-11 12:37'}

PLACES=[
N('saugus-iron-works-ma','Saugus Iron Works National Historic Site','Saugus','nshore','industry','standing',42.46921,-71.00806,'exact','open','walk','','1646–c.1670; rebuilt 1954',
  'John Winthrop the Younger raised money in England for an iron works in the Massachusetts Bay Colony, and the works on the Saugus River, called Hammersmith, began operating in 1646, the first integrated iron works in North America; it ran until about 1670. Its slag pile drew attention after the First Iron Works Association was formed to buy the nearby house, and digs from 1948 uncovered the furnace, the forge, ponds, a canal, a 500-pound hammer and a waterwheel. The works was rebuilt, partly from conjecture, by the Boston firm that restored Colonial Williamsburg and opened on September 18, 1954; it joined the National Park Service in 1968.',
  'A rebuilt blast furnace, forge, rolling and slitting mill and a quarter-ton trip hammer driven by seven large waterwheels, with a wharf on the river, a museum and a reproduction blacksmith shop. Most of what stands is the 1950s reconstruction on the excavated foundations; the 17th-century Iron Works House stands beside it (a separate entry).',
  'Where the American iron industry began: seven waterwheels turning again on the Saugus River.',
  'Saugus Iron Works National Historic Site (National Park Service), 244 Central Street, Saugus. The park\'s hours page gives a season of May 7 to November 13: the grounds and nature trail open 24 hours, the visitor center Wednesday to Sunday 9:30 a.m. to 4 p.m., the museum and industrial buildings Wednesday to Sunday 9:30 a.m. to 4:30 p.m. Parking and fees were not given on the pages read.',
  [SAIR_HRS, SAIR_INFO, NR('66000047','Saugus Iron Works National Historic Site'), W('Saugus Iron Works National Historic Site')],
  conf=None, th=None, thn=None, brick='?', hours='May 7 to November 13: museum and works Wednesday to Sunday 9:30 a.m. to 4:30 p.m.; visitor center to 4 p.m.; grounds open all hours',
  arch='Perry, Shaw & Hepburn, Kehoe & Dean', archw='Wikipedia: the Boston firm Perry, Shaw & Hepburn, Kehoe & Dean was hired to reconstruct the iron works (the 1950s reconstruction)'),

N('iron-works-house-saugus-ma','Iron Works House (Appleton-Taylor-Mansfield House)','Saugus','nshore','landmark','standing',42.46857,-71.00848,'site','open','walk','','1680s',
  'A farmhouse of the 1680s near the Saugus iron works, long believed to have been the home of the works\' ironmaster. The antiquarian Wallace Nutting bought it in 1915; later the First Iron Works Association was formed to buy and keep it, and the slag pile on its land led to the excavation and rebuilding of the iron works beside it.',
  'A large restored 17th-century house at the head of the iron works site, shown by Park Service guides. Interior seen only on the tour; fittings not checked.',
  'The house that led to the rediscovery of the first iron works.',
  'National Park Service, Saugus Iron Works National Historic Site, 244 Central Street. The park\'s basic information page lists an Iron Works House tour at 11 a.m., Wednesday to Sunday, lasting 30 minutes, in the season of May 7 to November 13.',
  [SAIR_INFO, SAIR_HRS, W('Saugus Iron Works National Historic Site')],
  conf='mixed', th=None, thn=None, brick='?', hours='May 7 to November 13: tour at 11 a.m., Wednesday to Sunday (30 minutes)',
  apart='saugus-iron-works-ma: the 17th-century house and the rebuilt iron works are separate buildings on one park site'),

N('winthrop-iron-furnace-quincy-ma','John Winthrop Jr. Iron Furnace Site (Braintree Furnace)','Quincy','bos','industry','ruins',42.24588,-71.02704,'site','view','walk','','1644–1647',
  'John Winthrop the Younger built the first iron blast furnace in what became the United States here, on Furnace Brook in the part of Braintree that is now West Quincy; work began in 1644 and it was running by 1645. It failed for want of ore and water and shut down in 1647, soon after the Saugus works was finished, and some of its workers went on to found iron works at Taunton, Rowley and Dartmouth. The furnace lay buried and forgotten for over a century and was uncovered when St. Mary\'s Cemetery was enlarged (Boston Harbor Beacon); the site was listed on the National Register in 1977.',
  'The stone foundation and remains of the furnace beside Furnace Brook at 61 Crescent Street, with a Quincy Historical Society marker (1977) and an American Society for Metals plaque (1980). The marker page says the remains are reached through the adjoining cemetery.',
  'The first blast furnace in English America, a stone outline beside a city cemetery.',
  'Beside Crescent Street near Cross Street, West Quincy; the HMdb marker page says the remains are reached through the adjacent Hall Cemetery. Who owns the ground was not found; look from Crescent Street or the cemetery path, and do not climb on the stones. Street parking only.',
  [W('John Winthrop Jr. Iron Furnace Site'), NR('77000192','Winthrop, John, Jr., Iron Furnace Site'), ['HMdb: John Winthrop Jr. Iron Furnace marker','https://www.hmdb.org/m.asp?m=282027'], ['HMdb: John Winthrop Jr. Iron Furnace / Solomon Willard','https://www.hmdb.org/m.asp?m=282301'], ['Boston Harbor Beacon: Quincy\'s Furnace Brook','https://bostonharborbeacon.com/?p=3580']],
  conf='mixed', th=None, thn=None, brick='?', builder='John Winthrop the Younger', archw='Wikipedia and the Quincy Historical Society marker: the furnace was built by John Winthrop Jr. in 1644'),

N('furnace-village-easton-ma','Furnace Village (Easton iron works)','Easton','south','town','standing',42.02408,-71.12819,'area','view','drive','','1751–2007',
  'Nine men formed a company in 1751, dammed Poquanticut Brook to make Old Pond and built an iron furnace, which gave this part of Easton its name. James Perry, who owned it in the Revolution, cast cannon and shot for the Continental Army and proved the guns across Old Pond; his furnace was lost in 1783 (the library\'s chronology says by fire, another account says it was pulled down). Sheperd Leach took the works over by 1808 and ran seven furnaces in town by 1823, and the business passed down to the Belcher Malleable Iron Company, which the Register form of 1983 called the oldest malleable iron works in the country still on its first site; the Ames Free Library gives 2007 as the year the plant closed.',
  'A spread-out village round Foundry Street (Routes 106 and 123), South Street and Poquanticut Avenue: Old Pond and its 1751 dam, the earth bank above the pond that stopped cannonballs when guns were proofed, part of an 1810 canal from New Pond, a charcoal shed traditionally dated about 1752 (later a school and meeting place, called Harmony Hall), the brick company store of about 1808 that became the foundry office, the Federal Lincoln-Drake House (1812) at 555 Foundry Street and the Josiah Keith House of 1723 at 29 Highland Street. What stands on the old Belcher plant ground now was not checked.',
  'Where the Continental Army\'s cannon were proved across a mill pond.',
  'Private houses and businesses along public roads; look from the street. The ponds\' ownership and any paths to them were not checked.',
  [NR('83003938','Furnace Village Historic District'), ['Furnace Village Historic District nomination form (National Park Service)','https://npgallery.nps.gov/GetAsset/6a556645-644c-4e23-99db-2e48cd5b5430'], ['Ames Free Library: history of iron making in the Furnace Village area','https://amesfreelibrary.org/node/10302'], W('Furnace Village Historic District')],
  conf='mixed', th=None, thn=None, brick='?',
  builder='James Perry; Sheperd Leach', archw='Register form: builders Captain James Perry and General Sheperd Leach, principal owners'),

N('norton-furnace-ma','Norton Furnace (Meadowbrook)','Norton','south','town','traces',41.93861,-71.15944,'area','public','hike','','1825–1890s',
  'Annes A. Lincoln Jr. started an iron furnace on the Wading River here in 1825; by 1837 it employed 25 people, and by 1850 the settlement, also called Copperworks Village and Norton Mills, had 25 houses and a store. The Norton Furnace Company and the Norton Copper Works both ran until the 1890s, when the furnace company moved near Boston and the copper works to Worcester. Wikipedia calls the place a ghost town now within the L.A. Foster Wildlife Refuge.',
  'Remnants along overgrown paths by the Wading River (Wikipedia). The Land Preservation Society of Norton\'s refuge page mentions the canals that powered the copper mills and fragments of slag among the rocks of the open lot by its kiosk. No furnace structure is described; not checked on the ground.',
  'A furnace and copper village gone back to woods, with slag in the parking lot.',
  'L.A. Foster Wildlife Refuge, kept by the Land Preservation Society of Norton: park at the kiosk near 170 Taunton Avenue (Route 140), reached from the southbound side. No hours or rules were given on the page read. The pin is Wikipedia\'s point for the ghost town; how it lies against the refuge trails was not checked.',
  [W('Norton Furnace, Massachusetts'), ['Land Preservation Society of Norton: L.A. Foster Wildlife Refuge','https://nortonlandpreservation.org/l-a-foster-refuge']],
  conf='mixed', th=[41.9475,-71.17742], thn='Refuge lot on Taunton Avenue (Route 140), near number 170', brick='?'),

N('forest-dale-iron-furnace-vt','Forest Dale Iron Furnace','Brandon','vtc','industry','ruins',43.83194,-73.04833,'site','public','walk','','1810–1855',
  'John Smith of Leicester started ironmaking at Forest Dale in 1810, smelting local brown hematite with charcoal into stoves, farm tools and hardware. The sources differ on the stack that stands: the state\'s historic sites brochure says it was built in 1824 to replace Smith\'s furnace, the 1991 roadside marker that a blast furnace was working by 1823. The Green Mountain Iron Company enlarged it in 1854 and tried anthracite coal, without success; the Register form says the works was abandoned in 1855, the marker that it reopened briefly in 1865 as the Brandon Iron Company. Welland S. Horn gave the site to the State of Vermont in 1974.',
  'A square, tapering stone stack about 60 feet tall and 32 feet square at the base, with arched openings on three sides; the north arch has fallen, exposing the round bosh of refractory brick, and slotted iron tie bars rise in the walls. Round it are the raceway and wheel pit fed from the Neshobe River, stone retaining walls and the foundations of other buildings. The stack is in woods north of a grassy field, on a trail off Furnace Road.',
  'A sixty-foot furnace in the Vermont woods, its broken arch showing the brick heart.',
  'A State of Vermont historic site (Division for Historic Preservation), on the north side of Route 73 just east of Furnace Road, east of Forest Dale village, with a state marker on Route 73. Hours were not checked: the state historic sites page could not be opened. Keep off the stack; part of it has collapsed.',
  [W('Forest Dale Iron Furnace'), NR('74000254','Forestdale Iron Furnace'), ['Forestdale Iron Furnace nomination form (National Park Service)','https://npgallery.nps.gov/GetAsset/58b40430-8ca9-42f9-a512-83326840aa61'], ['HMdb: Forest Dale Ironworks marker','https://www.hmdb.org/m.asp?m=78178'], ['Vermont Historical Society: Forestdale Ironworks','https://vermonthistory.org/forestdale-ironworks'], ['Vermont State Historic Sites brochure (2023)','https://www.Vermontvacation.com/wp-content/uploads/2024/04/Historic-Sites-Mother-Brochure-2023-WEB.pdf']],
  conf='mixed', th=None, thn=None, brick='?', fireb='Register form: the bosh is constructed of refractory bricks',
  builder='John Smith', archw='National Register record and form: John Smith of Leicester, Vermont, established the furnace in 1810'),

N('lime-rock-furnace-ct','Lime Rock blast furnace','Salisbury','ct','industry','ruins',41.93743,-73.39458,'area','view','drive','','1825; stack 1864',
  'Holley and Coffing brought the blast furnace to Lime Rock in 1825, ending a century of forging that began with Thomas Lamb about 1734. The stack that stands replaced the first furnace in 1864; it smelted ore with limestone flux and charcoal, averaging about three tons of pig iron a day in its early years, for the Barnum and Richardson car-wheel foundries downstream. The Salisbury Association partly repaired it in the early 1970s.',
  'The stone furnace stack on Furnace Road, its pointed casting arch still lined with brick; the casting shed and charging bridge are gone, but the masonry-lined bank where ore, flux and charcoal were wheeled to the top is still there. Across the creek are traces of the late-1800s pipe and powerhouse that gave the cold blast, and nearby stand the brick Federal office Holley and Coffing built about 1830, the weighing house (now a home) and workers\' houses. Interior not entered.',
  'A Salisbury iron stack still standing in the village it made.',
  'In the Lime Rock Historic District, on Furnace Road off Lime Rock Road (Route 112). Who owns the stack was not found; look from the road and do not go onto private yards.',
  [LRFORM, NR('84001064','Lime Rock Historic District'), W('Lime Rock, Connecticut')],
  conf='mixed', th=None, thn=None, brick='?', builder='Holley & Coffing', archw='Register form: the blast furnace was introduced to Lime Rock by Holley & Coffing in 1825 (the present stack replaced it in 1864)',
  apart='lime-rock-iron-village-ct: the furnace stack is one structure in the village that the village entry covers as a whole'),

N('lime-rock-iron-village-ct','Lime Rock iron village (Barnum & Richardson)','Salisbury','ct','town','standing',41.9342,-73.3913,'area','view','drive','','1734–1923',
  'Thomas Lamb set up a forge in "The Hollow" about 1734, and after the blast furnace came in 1825 Milo Barnum and his son-in-law Leonard Richardson began remelting its iron in 1830. Barnum and Richardson grew into the chief iron firm of the upper Housatonic, famous for chilled cast railroad car wheels of Salisbury iron, with furnaces and foundries as far as Chicago; William Henry Barnum, its head, was a United States senator and chairman of the Democratic National Committee. The works closed in 1923, artists moved in from 1927, and a flood in 1955 destroyed the foundry buildings.',
  'A largely intact company village along the Salmon Kill: workers\' houses, the mid-1800s James H. Barnum store, the Queen Anne Barnum Richardson office, Leonard Richardson\'s Second Empire house of about 1845, the Barnum and Richardson mansions on Route 112, the 1892 Casino (now a house) and Trinity Church. A marker for the Barnum and Richardson foundry stands at Lime Rock Road and White Hollow Road. Almost all are private.',
  'The car-wheel capital of the Salisbury iron district, still a village.',
  'Private homes along public roads (Route 112, White Hollow, Elm and Furnace Roads); look from the road.',
  [LRFORM, NR('84001064','Lime Rock Historic District'), W('Lime Rock, Connecticut'), ['HMdb: Barnum & Richardson Foundry marker','https://www.hmdb.org/m.asp?m=179150']],
  conf=None, th=None, thn=None, brick='?',
  apart='lime-rock-furnace-ct: the village entry covers the whole district; the furnace stack has its own entry'),

N('trinity-church-lime-rock-ct','Trinity Church, Lime Rock','Salisbury','ct','worship','standing',41.93116,-73.37961,'site','open','drive','','1873',
  'The Barnum and Richardson families decided in 1873 that their iron village needed an Episcopal church; Senator William H. Barnum gave the backing and money, and the parish history calls it a possible "company church" meant for everyone, whatever their station. The sources differ on the architect: the Register form names the elder Richard Upjohn, the parish history Henry Martyn Congdon of New York. The form says it was dedicated in 1873.',
  'A High Victorian Gothic church of native stone, from I. N. Bartram\'s quarry on Sharon Mountain (Bartram was also the mason), with polychrome slate roofs on the nave, bell tower and porch, and a rectory beside it. Interior not checked.',
  'The iron company\'s church, roofed in coloured slate.',
  'An active Episcopal parish, 484 Lime Rock Road (Route 112) at Dugway Road. The parish contact page gives Sunday services at 8 a.m. and 10:30 a.m., year round.',
  [['Trinity Lime Rock: our history','https://trinitylimerock.org/history'], ['Trinity Lime Rock: contact us','https://trinitylimerock.org/contact-us'], LRFORM],
  conf='mixed', th=None, thn=None, brick='no', hours='Sunday services 8 a.m. and 10:30 a.m., year round',
  builder='I. N. Bartram', archw='Parish history: stone from I. N. Bartram\'s quarry on Sharon Mountain, and Bartram was the masonry contractor',
  apart='lime-rock-iron-village-ct: the church stands at the east end of the village district, a separate building'),

N('holley-williams-house-lakeville-ct','Holley-Williams House','Lakeville','ct','landmark','standing',41.9644,-73.44207,'exact','view','drive','','1768; 1808',
  'The oldest part was built in 1768 for the ironmaster of the Salisbury Furnace, in the village then called Furnace Village after its blast furnace (Wikipedia says one of the early Salisbury furnaces was established in the 1760s by Ethan Allen; the Housatonic Heritage page says the furnace of 1762 at the lake outlet later cast cannon). John Milton Holley added the larger Classical Revival front in 1808, and the house stayed in the family for over 150 years; the Holley Manufacturing Company made pocket knives nearby from 1844 to 1946. The Salisbury Association ran it as a museum, with a children\'s cannon museum in the carriage house from 1994, and sold it in 2010 under preservation restrictions to an owner who made it a home again.',
  'A Federal house joined to its 1768 wing, with a barn and carriage house, an ice house and an outhouse. A private home; interior not open.',
  'The Salisbury Furnace ironmaster\'s house, in the village once named for the furnace.',
  'Private residence at 15 Millerton Road (Route 44), Lakeville; look from the road.',
  [['Salisbury Association: Holley-Williams House, history continued','https://salisburyassociation.org/?p=1665'], ['Clio: Holley-Williams House (formerly museum)','https://theclio.com/entry/40720'], ['CTMQ: Holley-Williams House Museum (closed)','https://www.ctmq.org/defunct-14-holley-williams-house-museum'], W('Lakeville, Connecticut'), ['Housatonic Heritage: iron heritage in the upper Housatonic Valley','https://housatonicheritage.org/?p=746']],
  conf=None, th=None, thn=None, brick='?', builder='John Milton Holley', archw='Salisbury Association: the larger Classic Revival section was added in 1808 by John Milton Holley'),

N('hope-furnace-cannon-scituate-ri','Hope Furnace cannon','Scituate','riprov','curio','standing',41.73643,-71.56389,'site','view','drive','','1765–c.1801',
  'Governor Stephen Hopkins and the four Brown brothers of Providence started Hope Furnace in 1765, the year ore was found nearby, and named it for the brothers\' mother, Hope Brown. Rhode Island\'s first iron works, it made pig iron and nails and in the Revolution cast cannon and shot; Wikipedia gives 270 cannon in all, Rhode Tour about 3,000 between 1778 and 1781, eight of them in a battery at Yorktown. It stopped about 1801, and a cotton mill took over the estate in 1806. This cannon, said to be the only pre-Revolutionary Hope Furnace gun in the state, was reportedly found in Hope Lake by a fisherman in 1910.',
  'The cannon, set up as a memorial at the Hope Library in 1974 and refurbished and rededicated on Veterans Day 2017. Nothing of the furnace itself is described as standing; it was across the road from the present Hope mill.',
  'A Revolutionary cannon cast by the furnace the Browns named for their mother.',
  'Hope Library, 374 North Road (Route 116), Hope, Scituate. Whether the cannon is outdoors or inside the library was not checked.',
  [['American Legion memorial register: Hope Furnace Cannon Memorial','https://www.legion.org/memorials/united-states/rhode-island/united-states-rhode-island-hope-furnace-cannon-memorial/'], ['Rhode Tour: Hope Mill and the Hope Furnace','https://rhodetour.org/items/show/411'], W('Hope Village Historic District')],
  conf='mixed', th=None, thn=None, brick='?'),
]

PIN_NOTES={
 'saugus-iron-works-ma':'On the OpenStreetMap building named Blast Furnace, beside the Forge, on the west bank of the Saugus River; Wikipedia\'s point fell on the visitor center 90 m south-west.',
 'iron-works-house-saugus-ma':'An unnamed OpenStreetMap building between the visitor center and the works; the aerial shows the park\'s buildings but which one is the house was not settled, so the pin is within the site only.',
 'winthrop-iron-furnace-quincy-ma':'HMdb position of the American Society for Metals plaque beside the furnace remains on Crescent Street; on the aerial it is a treed strip between Crescent Street and the cemetery, the remains not visible under the trees.',
 'furnace-village-easton-ma':'The junction of Foundry Street and South Street, the centre of the historic district (geocoder).',
 'norton-furnace-ma':'Wikipedia\'s coordinate for the ghost town, at a stream crossing east of Route 140 in woods; no ruin shows on the aerial or the LiDAR. The parking point is the OpenStreetMap lot on Taunton Avenue 70 m south of number 170 (the address itself is a house).',
 'forest-dale-iron-furnace-vt':'Wikipedia\'s coordinate for the furnace, in the woods just north of the open field by Route 73, as the Register form describes; the stack itself was not picked out under the trees.',
 'lime-rock-furnace-ct':'The junction of Furnace Road and Lime Rock Road (geocoder), by the creek; the Register form puts the furnace on Furnace Road, but the stack was not picked out on the leaf-off aerial or LiDAR.',
 'lime-rock-iron-village-ct':'HMdb position of the Barnum and Richardson Foundry marker at Lime Rock Road and White Hollow Road, by the bridge over the Salmon Kill.',
 'trinity-church-lime-rock-ct':'Geocoder point for the parish address, 484 Lime Rock Road, on a building beside a cemetery at the Dugway Road corner.',
 'holley-williams-house-lakeville-ct':'Geocoder point for 15 Millerton Road, on a large house by Route 44; Clio\'s map point is 40 m away.',
 'hope-furnace-cannon-scituate-ri':'Geocoder point for the Hope Library, 374 North Road, on a small building by the road; the cannon itself was not picked out.',
}
