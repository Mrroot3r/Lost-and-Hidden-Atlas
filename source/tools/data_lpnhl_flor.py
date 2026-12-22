# National Historic Landmarks in Florida that the Atlas did not yet have.
# Read from Wikipedia, the National Register records and Landmark forms, and the pages of whoever runs each place.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpnhl_flor','label':'National Historic Landmarks, Florida','added':'2026-12-22 20:56'}

PLACES=[
N('bethune-home-daytona-beach','Mary McLeod Bethune Home','Daytona Beach','fl','house','standing',29.21290,-81.03178,'exact','open','drive','','1904–1905',
  'Mary McLeod Bethune, born to parents who had been enslaved, founded a school here that is now Bethune-Cookman University. The school bought this house in 1913 for her to live in, and it was her home until she died in 1955, through the years when she advised President Franklin Roosevelt. Wikipedia says it was built about 1904 or 1905; the Landmark form says some time in the 1920s.',
  look='A plain two-story wooden house with side wings and a porch across the front. A small brick building was joined on in 1953 for her papers. Inside, by the university\'s page, many of the furnishings are as they were on the day she died, and she is buried on the grounds.',
  hook='Her rooms, left as they were on the day she died in 1955.',
  accn='640 Dr. Mary McLeod Bethune Boulevard, on the campus of Bethune-Cookman University, which runs the tours and lists the hours. Its page gives a number for appointments, 386-481-2121; the campus keeps its own holidays, so call first. No fee is mentioned.',
  links=[W('Mary McLeod Bethune Home'), ['Bethune-Cookman University: the home and its tours','https://www.cookman.edu/mmbhome/'], NR('74000655','Bethune, Mary McLeod, Home')],
  conf='mixed', th=None, thn=None, brick='some', hours='Tours Monday to Friday 10 a.m. to noon and 1:30 to 3 p.m.; closed Saturday and Sunday'),

N('prospect-bluff-fort-gadsden-sumatra','Prospect Bluff (the British or Negro Fort, and Fort Gadsden)','Sumatra','fl','fort','traces',29.93802,-85.01152,'exact','ask','drive','forts','1814–1821',
  'The British built a fort on this bluff over the Apalachicola River in 1814 and left it, with its arms, to the Black and Creek allies who had fought beside them. Somewhere between 300 and 1,000 people who had escaped slavery settled round it, by Wikipedia the largest free Black community in North America at the time, and slaveholders across the border would not accept it. On July 27, 1816 a red-hot cannonball from an American gunboat went into the powder magazine and the fort blew up, killing about 270 of the 300 or so inside. In 1818 Andrew Jackson had a smaller fort, Fort Gadsden, put up within the old walls.',
  look='Low earth outlines of both forts. Fort Gadsden, at the water\'s edge, is a small four-cornered fort with pointed bastions, still sharp on a bare-ground survey of the land. Behind it, about 500 feet from the river, is the ring of the first fort\'s eight-sided magazine, and in the pines beyond runs the zigzag line of its outer wall, which took in about seven acres. Signs and kiosks lead round both forts and to the cemetery of those killed in 1816.',
  hook='One red-hot cannonball, and a fort of 300 people was gone.',
  accn='Apalachicola National Forest, run by the U.S. Forest Service. CLOSED when this was written: the forest\'s page says the site is shut for hurricane repairs and gives no reopening date, and a closure order of July 2025 that covered the whole site ran to August 12, 2026. Ask the forest office, 850-523-8500, before going. The way in is Forest Road 129 and 129-B off State Road 65, about 4 miles south of Sumatra: unpaved, potholed, and not to be driven when flooded. Digging or taking anything is against the law on federal land.',
  links=[W('Fort Gadsden'), ['U.S. Forest Service: Prospect Bluff Historic Sites','https://fs.usda.gov/r08/florida/recreation/prospect-bluff-historic-sites'], ['U.S. Forest Service: closure order, July 2025','https://fs.usda.gov/r08/florida/alerts/prospect-bluff-historic-site-closure-order'], NR('72000318','Fort Gadsden Historic Memorial')],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('stoneman-douglas-house-coconut-grove','Marjory Stoneman Douglas House','Miami (Coconut Grove)','fl','house','standing',25.71067,-80.25348,'site','view','walk','','1926',
  'Marjory Stoneman Douglas had this one-bedroom cottage built in 1926 to a design by George Hyde, and called it "a workshop, more than a house". The half-built cottage came through the great hurricane of that September. She wrote The Everglades: River of Grass here, the 1947 book that changed how people saw the swamp, and lived in it until she died in 1998 at 108. The state bought it in 1991.',
  look='A single-story cottage in the manner of an English country house, with stucco and half-timbering, brick and cypress on the walls and a curving roof of steam-bent wood shingles. The yard is thickly planted and hides much of it. There is no driveway, because she never drove. Inside, by the sources, are plaster walls and ceilings with open beams.',
  hook='The little shingled cottage where The Everglades: River of Grass was written.',
  accn='3744 Stewart Avenue, on the south side of a residential street. Owned by the State of Florida; Florida State Parks says it is not open to the public. Look from the street and keep off the grounds. Repairs to the structure and drainage were under way in 2024.',
  links=[W('Marjory Stoneman Douglas House'), ['Florida State Parks: Marjory Stoneman Douglas House','https://www.floridastateparks.org/Marjory-Stoneman-Douglas-House'], ['Yahoo News, May 2024: the cottage under repair','https://ca.news.yahoo.com/decaying-grove-cottage-florida-most-093000419.html']],
  conf=None, th=None, thn=None, brick='some', arch='George Hyde', archw='Wikipedia: "The house was built in 1926 to a design by architect George Hyde"'),

N('freedom-tower-miami','Freedom Tower (Miami News Tower)','Miami','fl','civic','standing',25.78034,-80.18950,'exact','open','walk','','1925',
  'Built in 1925 as the offices and printing plant of the Miami Daily News, with a tower copied from the Giralda, the bell tower of Seville cathedral. The paper left in 1957. From 1962 to 1974 the federal government ran the Cuban Assistance Center here, where people fleeing Cuba came to register, to sign up for food aid and to see a doctor, and the building got the name it has now. It was given to Miami Dade College and reopened in September 2025 after a $25 million restoration.',
  look='A four-story base with a tall carved doorway, then a plain shaft, then a stepped belfry and cupola 255 feet up, all in stucco and cast stone. The lobby has a wooden coffered ceiling and a cast-stone relief of Gutenberg\'s press. Upstairs is a 40-foot mural of an old sailing map, repainted by local artists in 1988 because the first one was past saving.',
  hook='Miami\'s Ellis Island, in a newspaper office dressed as a Spanish bell tower.',
  accn='600 Biscayne Boulevard. A museum of Miami Dade College; tickets are sold on the spot and through its site, and it closes for college holidays and events. The Metromover has a stop close by.',
  links=[W('Freedom Tower (Miami)'), ['Freedom Tower at Miami Dade College: plan your visit','https://freedomtower.mdc.edu/visit/plan-your-visit/'], NR('79000665','Freedom Tower')],
  conf=None, th=None, thn=None, brick='no', hours='Wednesday to Sunday 10 a.m. to 6 p.m.; closed Monday and Tuesday',
  arch='Schultze and Weaver', builder='George A. Fuller', archw='National Register record: architects "Schultze & Weaver; Fuller, George A."; Wikipedia: "It was designed by Schultze and Weaver"'),

N('hemingway-house-key-west','Ernest Hemingway House','Key West','fl','house','standing',24.55119,-81.80060,'exact','open','walk','','1851 or 1870s',
  'Asa Tift, a ship designer who grew rich on salvaged wrecks, bought the lot in 1851 and built this house; Wikipedia gives 1851 in one line and the 1870s, after the Civil War, in others. Ernest and Pauline Hemingway lived here from 1931 to 1939 and repaired it when it was falling down. He wrote "The Snows of Kilimanjaro" and "To Have and Have Not" in those years. It has been a museum since 1964.',
  look='A two-story house with limestone walls 18 inches thick and porches on both floors, set back in a garden. Behind it are the pool of 1937, 24 by 60 feet and the first in the Florida Keys, and the pool house with his writing room, seen through a screen. A brick wall 6 feet high goes round the lot, and dozens of cats, many with extra toes, have the run of the place.',
  hook='Built by a wreck salvager, saved by a novelist, run by six-toed cats.',
  accn='907 Whitehead Street, across from the Key West Lighthouse. A private museum with an entrance fee; hours are from its own page, which also lists the odd early closing.',
  links=[W('Ernest Hemingway House'), ['Hemingway Home and Museum','https://www.hemingwayhome.com/'], NR('68000023','Hemingway, Ernest, House')],
  conf='mixed', th=None, thn=None, brick='some', hours='Every day 9 a.m. to 5 p.m.'),

N('hurston-house-fort-pierce','Zora Neale Hurston House','Fort Pierce','fl','house','standing',27.46135,-80.34307,'exact','view','walk','','1957',
  'The writer Zora Neale Hurston lived her last years in this small house, rent-free, while she wrote for the Fort Pierce Chronicle and taught at Lincoln Park Academy. Dr. C. C. Benton had built it in 1957, one of a number just alike. She died in 1960. It was moved 500 feet north in 1995 to let the school grow, and it is the only home of hers known to survive.',
  look='A very plain one-story house of stuccoed concrete block with a flat roof. There is nothing grand to see: the story is the reason to stop. A marker of the town\'s Zora Neale Hurston Dust Tracks Heritage Trail is part of the visit, and her grave is a few blocks away.',
  accn='1734 Avenue L, on a residential street. The Conservation Fund bought it in 2025 so that a local foundation can restore it as a visitor center. It was not open then; look from the street.',
  links=[W('Zora Neale Hurston House'), ['The Conservation Fund, June 2025: the house protected','https://www.conservationfund.org/our-impact/news-insights/zora-neale-hurstons-final-home-protected/'], NR('91002047','Hurston, Zora Neale, House')],
  conf=None, th=None, thn=None, brick='no', builder='C. C. Benton', archw='National Historic Landmark form: "Architect/Builder: Benton, C.C."'),

N('llambias-house-st-augustine','Llambias House (Fernandez-Llambias House)','St. Augustine','fl','house','standing',29.88784,-81.31087,'exact','view','walk','','before 1763; enlarged 1777–1788',
  'One of the few houses left in St. Augustine from the first Spanish period: it was already standing, one story high, when Spain gave Florida to Britain in 1763. Juan Andreu, a baker who came with the Minorcan settlers from New Smyrna, bought it in 1777 and added the upper floor. The Llambias family owned it from 1854 to 1919. It was restored in 1954.',
  look='Plastered walls of coquina, the local shell stone, under a hipped roof, with a wooden balcony hanging over the street along the whole upper floor. At the back a two-story porch stands on three coquina arches. The separate kitchen is a copy of the old one.',
  hook='A Spanish house that was already old when Britain took Florida.',
  accn='31 St. Francis Street, a few doors from the Oldest House. The St. Augustine Historical Society manages it and rents it for events; no regular hours were found, so look from the street.',
  links=[W('Llambias House'), NR('70000846','Llambias House')],
  conf=None, th=None, thn=None, brick='no'),

N('mar-a-lago-palm-beach','Mar-a-Lago','Palm Beach','fl','mansion','standing',26.67713,-80.03686,'exact','view','drive','','1924–1927',
  'Marjorie Merriweather Post, heiress to the cereal fortune, built this winter house between 1924 and 1927 on 17 acres that run from the ocean to the lagoon; the name is Spanish for "sea to lake". Marion Sims Wyeth planned it and Joseph Urban, a stage designer, did the decoration. She left it to the nation in 1973 as a retreat for presidents, but the government found it too costly to keep and gave it back in 1980. It has been a private members\' club since 1995.',
  look='A crescent of a house with a 75-foot tower, in a mix of Spanish and Moorish manners. Three boatloads of fossil-filled stone came from Genoa for the walls, and some 20,000 roof tiles and the black and white marble floor from Cuba. From South Ocean Boulevard the arched gate, the tower and the great round-headed window in its border of carved pelicans face the road.',
  hook='A cereal heiress\'s palace, roofed with tiles from old Cuban houses.',
  accn='1100 South Ocean Boulevard. A private club that is also a president\'s home: no public entry, and heavily guarded. The road past it closes when he is there, at times for months (it was shut from late February to early May 2026), so check for closures before you go, and do not stop beside the grounds.',
  links=[W('Mar-a-Lago'), NR('80000961','Mar-A-Lago National Historic Landmark'), ['CBS12, May 2026: the road reopens after two months','https://cbs12.com/news/local/south-ocean-boulevard-near-mar-a-lago-reopens-after-two-month-closure-donald-trump-florida-news']],
  conf=None, th=None, thn=None, brick='no', arch='Marion Sims Wyeth; Joseph Urban', archw='National Register record: "Wyeth, Marion Sims; Urban, Joseph"'),

N('biltmore-hotel-coral-gables','Miami Biltmore Hotel','Coral Gables','fl','hotel','standing',25.74079,-80.27852,'exact','open','drive','hotels','1925–1926',
  'George Merrick, who was building Coral Gables from nothing, and the hotel man John McEntee Bowman put this up in ten months at a cost of $10 million and opened it in January 1926. At 315 feet it was the tallest building in Florida for two years. It became a military hospital in the Second World War and then a veterans\' hospital, and stood empty from 1968 until the city had it restored; it reopened as a hotel at the end of 1987.',
  look='A long hotel with red tile roofs, bent round a tower modeled on the Giralda in Seville, the same model the architects used for the Freedom Tower downtown. The pool behind it was once called the largest in the world, and Johnny Weissmuller, later the film Tarzan, set a record in it.',
  hook='Tarzan\'s swimming pool, and a tower that stood empty for nineteen years.',
  accn='1200 Anastasia Avenue. A working hotel. Dade Heritage Trust leads a free tour on Sundays at 2 p.m., by a local listings page: meet at the fireplace at the east end of the main lobby, 20 people at most, and sign up ahead. Check that it is running before you go.',
  links=[W('Coral Gables Biltmore Hotel'), NR('72000306','Miami-Biltmore Hotel'), ['Miami on the Cheap: free Biltmore tour by Dade Heritage Trust','https://miamionthecheap.com/free-biltmore-hotel-tour-hosted-by-dade-heritage-trust']],
  conf=None, th=None, thn=None, brick='?', hours='?', arch='Schultze and Weaver', archw='National Register record: "Schultze & Weaver"; Wikipedia: "designed by Schultze and Weaver"'),

N('research-studio-maitland','The Research Studio (Maitland Art Center)','Maitland','fl','civic','standing',28.62601,-81.36741,'exact','open','walk','','1937–1942',
  'The artist and architect André Smith built this walled village of studios in 1937 and 1938, with money from Mary Curtis Bok, so that artists could spend the winter here trying things out. He added a garden chapel across the street in the early 1940s and went on carving the place until he died in 1959. It is one of the few examples of the Mayan Revival style in the Southeast.',
  look='The buildings are simple one-story blocks of stuccoed concrete; the carving is what counts. Reliefs cast in concrete, more than 200 of them, run round doors and windows, along the walls and over the walkways, in Aztec and Mayan patterns, some still with faded color. The chapel is open to the sky and the most heavily carved of all. Small courts and a pool lie between.',
  hook='An artist\'s private Mayan city, hidden in an Orlando suburb.',
  accn='231 West Packwood Avenue, run by the Art and History Museums of Maitland and owned by the city. The ticket ($6) is sold in the lobby and covers the museums beside it. Weddings fill the gardens on many weekends.',
  links=[W('Maitland Art Center'), ['Art and History Museums of Maitland: hours and tickets','https://artandhistory.org/?p=109'], ['National Register form: Maitland Art Center','https://npgallery.nps.gov/GetAsset/5a8a34ee-8679-4615-9181-d8e377d65f17']],
  conf=None, th=None, thn=None, brick='no', hours='Tuesday to Sunday 11 a.m. to 4 p.m.; also the last Wednesday of the month 5:30 to 8 p.m.; closed Monday',
  arch='Andre Smith', archw='National Register form: "The suite was designed by Andre Smith, who was the Center\'s founder and director"'),

N('pensacola-navy-yard','Pensacola Navy Yard (Naval Air Station Pensacola Historic District)','Pensacola (Naval Air Station Pensacola)','fl','fort','standing',30.34787,-87.26818,'site','permit','drive','','1820s–1919',
  'The Navy opened a yard here in the 1820s, soon after Florida became American. Confederate troops burned most of it in 1862, the Navy rebuilt it, a hurricane wrecked it again in 1906, and it was closed and empty when naval flying began here in 1914. Pilots learned on seaplanes run down ramps into the bay, so the old yard is also the birthplace of naval aviation. When it became a Landmark in 1976 there were 55 historic buildings on 82 acres.',
  look='The eight-sided chapel and armory of 1854, salmon-colored brick with a two-tier porch all round, one of the few buildings to survive the Civil War; a row of officers\' houses from the 1870s, led by the commander\'s tan brick house of 1874 with its rooftop lookout; the granite basin of the 1850s; and metal seaplane hangars of 1916 to 1918 along the bay. The aerial shows these but also wide open ground where other yard buildings stood in 1976, so do not expect all 55; which are gone was not checked one by one.',
  hook='The eight-sided chapel that outlived the Civil War, on the ground where the Navy learned to fly.',
  accn='Inside a working naval base. Visitors without a military ID may enter by the West Gate, 9 a.m. to 3 p.m. daily, only for the lighthouse, Fort Barrancas and the National Naval Aviation Museum; a report of May 2026 says other areas, which take in this district, need a Defense Department card. Do not wander off the visitor route.',
  links=[W('Pensacola Naval Air Station Historic District'), NR('76000595','Pensacola Naval Air Station Historic District'), ['NorthEscambia.com, May 2026: what visitors may see on the base','https://www.northescambia.com/2026/05/nas-pensacola-reopens-areas-of-public-interest-seven-days-a-week']],
  conf=None, th=None, thn=None, brick='?'),

N('plaza-ferdinand-vii-pensacola','Plaza Ferdinand VII','Pensacola','fl','inst','standing',30.40880,-87.21395,'exact','public','walk','','1765',
  'The British laid out this square in 1765, when Pensacola was the capital of West Florida, and the Spanish later sold off part of it for building lots. In July 1821 the Spanish flag came down here and the American flag went up, and Andrew Jackson took office as governor: the change that made Florida American. Wikipedia gives the day as July 21, the Landmark form as July 17.',
  look='About two acres of old trees and walks inside a low stone wall, with old cannon at the four corners. An obelisk in the middle honors William Dudley Chipley, a railroad man and mayor, and a bust of Jackson stands where he took his oath. The cast-iron fountain is the 19th-century one: the city took it away in a 1970s improvement scheme and put it back after a public outcry.',
  hook='The square where Florida stopped being Spanish.',
  accn='A city park on Palafox Street between Government and Zaragoza streets, in the middle of downtown. Street parking.',
  links=[W('Plaza Ferdinand VII'), NR('66000264','Plaza Ferdinand VII')],
  conf='mixed', th=None, thn=None, brick='?', hours='?'),

N('launch-complex-34-cape-canaveral','Launch Complex 34 (Cape Canaveral early launch pads)','Cape Canaveral','fl','landmark','ruins',28.52188,-80.56117,'exact','permit','drive','','1959–1968',
  'Built in 1959 for the Saturn rockets, this is where Gus Grissom, Edward White and Roger Chaffee died in a fire during a test of Apollo 1 on January 27, 1967, and where Apollo 7 left the ground the next year. The pad was then stripped and left. It is one of the seven early pads (5, 6, 13, 14, 19, 26 and 34) that together make a National Historic Landmark.',
  look='The great concrete launch stand, alone in the middle of a round pad 430 feet across, with the words "Abandon in place" painted on it, two steel flame deflectors rusting beside it, the domed blockhouse about 1,000 feet off, and plaques to the crew.',
  hook='Abandon in place: the bare concrete stand where three astronauts died.',
  accn='Inside Cape Canaveral Space Force Station, a restricted base. The base\'s museum says a booked tour is needed for most of what it shows; its page names the lighthouse, the missile museum at the old pad 26 and Hangar C, and does not say whether any tour now stops at pad 34, so ask before booking.',
  links=[W('Cape Canaveral Launch Complex 34'), W('Cape Canaveral Space Force Station'), ['Cape Canaveral Space Force Museum: visiting','https://ccspacemuseum.org/visit-us/'], NR('84003872','Cape Canaveral Air Force Station')],
  conf=None, th=None, thn=None, brick='no'),
]

PIN_NOTES={
'bethune-home-daytona-beach':'OpenStreetMap\'s outline of the house; on the aerial the pin is on its roof.',
'prospect-bluff-fort-gadsden-sumatra':'Wikipedia\'s position was in the river edge north of the site; moved to the middle of Fort Gadsden\'s earthwork, plain on the bare-ground LiDAR. The first fort\'s magazine ring is about 110 m east.',
'stoneman-douglas-house-coconut-grove':'Address point for 3744 Stewart Avenue, between its neighbors at 3768 and 3728; trees hide the roof on the aerial.',
'freedom-tower-miami':'OpenStreetMap\'s outline of the building, moved onto the tower seen on the aerial.',
'hemingway-house-key-west':'OpenStreetMap\'s outline of the house; on the aerial the pin is on its roof.',
'hurston-house-fort-pierce':'Address point for 1734 Avenue L, moved onto the small flat white roof seen there on the aerial.',
'llambias-house-st-augustine':'OpenStreetMap\'s outline of the house, moved onto its roof on the south side of St. Francis Street.',
'mar-a-lago-palm-beach':'OpenStreetMap\'s outline of the house, moved onto the crescent-shaped main block seen on the aerial.',
'biltmore-hotel-coral-gables':'Wikipedia\'s position, moved to the tower.',
'research-studio-maitland':'OpenStreetMap\'s point for the art center; on the aerial it is in the middle of the walled compound.',
'pensacola-navy-yard':'OpenStreetMap\'s outline of Building 16, the eight-sided chapel, moved onto its roof; the district spreads south and west of it.',
'plaza-ferdinand-vii-pensacola':'OpenStreetMap\'s point for the plaza; on the aerial it is in the middle of the square, at the crossing of the walks.',
'launch-complex-34-cape-canaveral':'Wikipedia\'s position, moved onto the launch stand in the middle of the round pad.',
}
