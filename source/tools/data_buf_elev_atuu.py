# Buffalo's grain elevators and waterfront, New York: the Silo City elevators on the Buffalo River (the American, Perot
# Malting and Marine A, and the Lake & Rail beside them), the Cargill Superior, the Connecting Terminal at the mouth of the
# City Ship Canal, the Spencer Kellogg and GLF elevators on Ganson Street, the Kreiner malt house and elevator in the Valley,
# two older malt houses elsewhere in the city (Schaefer & Brother, John Kam), the south harbor entrance light and the
# fireboat Edward M. Cotter.
# Read from Wikipedia, the National Register records and forms (Park Service and New York State copies), the Industrial
# Heritage Committee's trail markers as the Historical Marker Database gives them, Buffalo Architecture and History
# (buffaloah.com), Preservation Ready Sites, Silo City's own pages, Western New York Heritage, Lighthouse Friends and news pages.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HM(n, t): return ['Historical Marker Database: ' + t, 'https://www.hmdb.org/m.asp?m=' + n]

SILO_TOURS = 'Public tours on select Saturdays, May to October, 2 to 3:30 p.m. (2026); book ahead and sign the waiver. Not open otherwise'
SILO_ACC = ('Silo City, the reclaimed grain-elevator ground at the end of Silo City Row off Ohio Street; for directions Silo City gives 85 Silo City Row. '
            'Silo City\'s own location page says it is not open for individual public access: you see it on one of its tours (public tours $30 in 2026, '
            'private tours from $500, closed-toed shoes required, a signed safety waiver for everyone) or at an event; the bar and music venue on the site, duende, runs separately. '
            'The tour days and times are from Silo City\'s tours page (2026 season); it gives no meeting point or parking, so ask when you book. '
            'Outside tours, look from Ohio Street or from across the river.')
SILO_LINKS = [['Silo City: tours', 'https://www.silo.city/tours'], ['Silo City: location', 'https://www.silo.city/location'],
              ['Preservation Ready Sites: Silo City', 'https://www.preservationready.org/Buildings/SiloCity']]

BATCH={'key':'buf_elev_atuu','label':'Buffalo grain elevators and waterfront, New York','added':'2026-12-17 13:50'}

PLACES=[
N('american-elevator-silo-city-buffalo','American Elevator (American Grain Complex, Silo City)','Buffalo','wny','industry','standing',42.86216,-78.86397,'site','open','drive','','1905–2001',
  'The first reinforced concrete grain elevator on Buffalo\'s waterfront, built by slip-forming in 1905–1906 for the American Malting Company, as the Industrial Heritage Trail marker tells it; it began the run of concrete elevators along the Buffalo River. The marker says it served beer malt until Prohibition, then Russell-Miller used it for wheat, Peavey bought it in 1954 and ConAgra in 1982; a flour mill grew beside it between 1906 and 1924. ConAgra closed the elevator and mill in June 2001, and it was listed on the National Register in 2012. The elevator and annex dates disagree: Wikipedia, from the Register listing, gives an annex of 1931, and the marker an addition of 1933 designed by Harry R. Wait.',
  look='The elevator\'s mainhouse, workhouse and fixed marine tower of 1905–1906 with the later annex, the flour building, a small office of about 1920, a movable marine tower on the dock and the old railroad tracks (the Register listing\'s list). The marker notes two marine legs, one fixed and one movable, and that the first was driven by rope, a power system long out of use. It is the largest of the Silo City group; Silo City\'s tours cross the grounds, but no source read says they go inside.',
  hook='Buffalo\'s first concrete grain elevator, the one that started the "concrete Atlantis".',
  accn=SILO_ACC,
  links=[W('American Grain Complex'), HM('85960','The American Elevator')] + SILO_LINKS,
  conf='mixed', th=None, thn=None, brick='?', hours=SILO_TOURS,
  was='american-grain-complex',
  arch='Harry R. Wait', archw='Industrial Heritage Trail marker (Historical Marker Database 85960): the 1933 addition was designed by Harry Wait (spelled "Herry" on the marker)'),

N('perot-malting-elevator-buffalo','Perot Malting Elevator (Silo City)','Buffalo','wny','industry','standing',42.86282,-78.86306,'site','open','drive','','1907–1962',
  'The Perot malting company, founded in Philadelphia in the late 1600s, came to Buffalo in 1907 and built a malt house and a 300,000-bushel elevator here, as its trail marker tells it. The elevator was built with no marine legs although it stands on the river: barley came by rail until 1922, when an agreement let the American Elevator next door unload boats for it and carry the grain over on belts. Storage was enlarged by 300,000 bushels in 1933, when Prohibition ended (Buffalo Architecture and History says to a million bushels); in Prohibition the elevator stored grain for the public and malt was made only for medicine and near beer, and in the Second World War the government took 70 percent of Perot\'s output for industrial alcohol and beer for the troops. The marker says the malt house was Buffalo\'s largest until it was sold in 1962, and that in 2010 the elevator was idle but kept up.',
  look='Concrete grain bins beside the American Elevator, with the 1933 annex (Buffalo Architecture and History gives its walls as eight inches thick). Whether the malt house itself still stands was not checked. Part of Silo City; no source read says tours go inside.',
  hook='A malting elevator built without marine legs, on the river, fed by its neighbour\'s belts.',
  accn=SILO_ACC,
  links=[HM('85907','The Perot Malting Elevator'), ['Buffalo Architecture and History: Perot Elevator','https://buffaloah.com/a/childs/100/barley.html']] + SILO_LINKS,
  conf='mixed', th=None, thn=None, brick='?', hours=SILO_TOURS,
  apart='american-elevator-silo-city-buffalo: a separate elevator built for a different company, standing beside the American'),

N('marine-a-elevator-buffalo','Marine A Elevator (Silo City)','Buffalo','wny','industry','standing',42.86073,-78.86272,'site','open','drive','','1925–1960s',
  'The Abell family of Buffalo had run the Marine Elevator by the Hatch Slip since about 1870; with no room to grow there, Harold L. Abell took this empty ground at 105 Childs Street and built Marine A in 1925 for $250,000, and the old house became Marine B. It was a transfer elevator only, moving grain from lake boats to rail with no mill attached, designed by T. D. Budd and James Stewart & Co. with A. E. Baxter Engineering supervising. Buffalo Architecture and History says it had a short working life and fell idle in the 1960s, when the city\'s transfer trade collapsed; it is now part of Silo City.',
  look='A reinforced concrete workhouse 190 feet tall with eight-inch walls, an early all-concrete slip-formed workhouse, and bins whose walls run down to the foundation slab, each with a full-width cone hopper; the two movable marine towers were sheet metal over steel and ran on four rails along the dock. Silo City\'s tours list the Marine A silos among their stops; whether they go inside is not said.',
  hook='The tallest of the Silo City group, a transfer house that worked barely forty years.',
  accn=SILO_ACC,
  links=[['Buffalo Architecture and History: Marine "A" Elevator','https://buffaloah.com/a/childs/105/105ext.html']] + SILO_LINKS,
  conf=None, th=None, thn=None, brick='?', hours=SILO_TOURS,
  arch='T. D. Budd; James Stewart & Co.', builder='A. E. Baxter Engineering Co.', archw='Buffalo Architecture and History: designers and engineers T. D. Budd and James Stewart & Co.; supervising engineer A. E. Baxter Engineering Co.'),

N('lake-and-rail-elevator-buffalo','Lake & Rail Elevator','Buffalo','wny','industry','standing',42.86267,-78.86201,'site','view','drive','','1927–2001',
  'Built in four steps from 1927 to 1930 by the Kansas firm of Jones-Hettlesatter (as Henry Baxter spells it), at a sharp bend of the Buffalo River, to feed the flour mill the International Milling Company put up beside it in 1927; boats and trains brought the grain, and canal boats, lake boats, trains and later trucks took it away. Henry Baxter, writing in 2001, says that in 1950–1960 about 60 lake boats a year unloaded here, and that the mill, by then ConAgra\'s, closed in June 2001. It was bought with the Silo City elevators but sold in 2008 and is no longer part of Silo City; Preservation Ready Sites listed it for grain storage in 2019. The capacity is given two ways: 4,400,000 bushels (Baxter) and 870,000 (Preservation Ready Sites).',
  look='Reinforced concrete silos 150 feet tall, which Baxter calls the highest of any main elevator in Buffalo, in four sections set at different angles with a flat wall to the river; the marine towers were steel clad in corrugated iron, by Buffalo\'s Monarch Engineering Co. Not open to visitors: see it from Silo City\'s tours next door or from the river.',
  hook='The tallest silos on the river, built at an angle to fit its bend.',
  accn='Privately owned and not part of Silo City (Preservation Ready Sites; Buffalo Architecture and History says it was sold in 2008). It stands at 120 Childs Street beside Silo City; look from the street or from Silo City on a tour.',
  links=[['Western New York Heritage: Last look, the Lake and Rail Elevator (2001)','https://www.wnyheritage.org/content/last_look_the_lake_and_rail_elevator/index.html'], ['Buffalo Architecture and History: Silo City','https://www.buffaloah.com/a/childs/tc.html'], ['Preservation Ready Sites: Buffalo\'s grain elevators','https://preservationready.org/Buildings/GrainElevators']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Jones-Hettlesatter', archw='Henry H. Baxter, Western New York Heritage, 2001: built by the noted Kansas-based firm of Jones-Hettlesatter'),

N('cargill-superior-elevator-buffalo','Cargill Superior Elevator','Buffalo','wny','industry','standing',42.85581,-78.8563,'site','view','drive','','1915–1960s',
  'Built in 1915 by Monarch Engineering for the Husted Milling Company, with A. E. Baxter as supervising engineer, to replace an earlier concrete elevator destroyed by an explosion; Husted became the Superior Elevating Company while it was going up. Its trail marker says it was the first elevator in Buffalo built in winter. It was enlarged in 1919 and 1925, Cargill bought it in 1939 and used it to pass grain between lake boats and trains until the St. Lawrence Seaway made Buffalo\'s position useless in the 1960s; in 1953 the American Society of Civil Engineers named it one of seven engineering landmarks of Western New York.',
  look='Concrete bins of three building campaigns (1915, 1919 and 1925 by the marker; 1915, 1923 and 1925 in the University at Buffalo\'s 2006 study) on the Buffalo River upstream of Silo City. Its present use and owner were not found; look from the street or the river.',
  hook='The first grain elevator in Buffalo built through a winter.',
  accn='Owner and use not checked; look from public streets or from the water, not from the grounds. The Industrial Heritage Trail marker for it stands on Fuhrmann Boulevard about a quarter-mile north of Ohio Street.',
  links=[HM('85961','The Cargill Superior Elevator'), ['Preservation Ready Sites: Buffalo\'s grain elevators','https://preservationready.org/Buildings/GrainElevators']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Monarch Engineering Co.; A. E. Baxter', archw='Industrial Heritage Trail marker (Historical Marker Database 85961): built by Monarch Engineering, A. E. Baxter supervising engineer'),

N('connecting-terminal-elevator-buffalo','Connecting Terminal Elevator','Buffalo','wny','industry','standing',42.87349,-78.88045,'site','view','drive','','1914–',
  'The first elevator here, of 1882, was one of the largest wooden elevators on the waterfront, holding nearly a million bushels, and burned in 1914. Its owner, the Pennsylvania Railroad, at once had Harry R. Wait design a concrete one, slip-formed quickly, and it took its first grain in February 1915 (its trail marker). It held just over a million bushels; the annex added on the south in 1954, with over 600,000 more, was the last concrete grain elevator built in Buffalo. It stands empty, owned by the Erie Canal Harbor Development Corporation (Preservation Ready Sites, 2018), and a light show plays on it every night.',
  look='A concrete elevator 223 by 66 feet on the west side of the City Ship Canal just above its mouth on the Buffalo River, with the 1954 annex to the south. The nightly light show is seen across the water from Canalside. Not open.',
  hook='Burned in 1914, rebuilt in concrete and taking grain by February 1915; now lit up every night.',
  accn='Owned by the Erie Canal Harbor Development Corporation (Preservation Ready Sites) and vacant; its trail marker is at 100 Fuhrmann Boulevard, about a mile north of the Skyway. The elevator itself is closed: look from the boulevard or from Canalside across the river.',
  links=[HM('85269','The Connecting Terminal Elevator'), ['Preservation Ready Sites: Connecting Terminal Elevator','https://www.preservationready.org/Buildings/32FuhrmannBoulevard'], ['The Griffin: Connecting Terminal (2023)','https://www.griffinnewspaper.com/post/architecture-around-buffalo-connecting-terminal']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Harry R. Wait', archw='Industrial Heritage Trail marker (Historical Marker Database 85269): designed by Harry R. Wait'),

N('spencer-kellogg-elevator-buffalo','Spencer Kellogg & Sons Elevator','Buffalo','wny','industry','standing',42.87116,-78.87361,'site','view','drive','','1909–',
  'Spencer Kellogg & Sons, linseed oil makers founded in 1879 and based in Buffalo until 1961, built this elevator to take in flaxseed for their oil works across the slip. The Register nomination dates it to 1910 (others give 1909); Charles Foster of the Steel Storage & Elevator Construction Co. designed it, Monarch Engineering slip-formed the concrete, and the General Fireproofing Co. of Youngstown worked out the reinforcing. Later owners were George Meyer Malt and Grain (1954), the Schaefer Brewing Company (1961 to 1985) and the St. Marys Cement Company, which stored cement in it; the nonprofit Hope Rising Together bought it in 2021 and rehabilitated it as its headquarters in 2023–2024, and it was listed on the National Register.',
  look='About a million bushels in 20 concrete bins 85 feet tall over a 19-foot basement where rail cars ran in, with a steel-framed headhouse and workhouse clad in corrugated metal, the workhouse about 172 feet high, and brick sheds; original paint on the first floor still warns of danger round the rail cars. The marine towers went in the 1960s and the slip was filled in 1966. The nomination says the reuse lets visitors see the bins and holds a theatre in the north bay; no public hours were found. The three concrete bins of 1936 south of it are owned separately and still hold cement.',
  hook='A linseed oil maker\'s flaxseed elevator, now a nonprofit\'s headquarters.',
  accn='Owned by Hope Rising Together, at 395 Ganson Street. No visiting hours were found on any page read; look from Ganson Street. The 1936 cement bins next door are a working cement terminal: keep off.',
  links=[['New York State: National Register nomination, Spencer Kellogg & Sons Elevator','https://parks.ny.gov/documents/shpo/national-register/KelloggElevatorBuffaloErieCo.pdf'], ['Preservation Ready Sites: Spencer Kellogg Elevator','https://www.preservationready.org/Buildings/389GansonStreet']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Charles Foster; Steel Storage & Elevator Construction Co.', builder='Monarch Engineering Co.', archw='National Register nomination (New York State copy): designed by Charles Foster of the Steel Storage & Elevator Construction Co.; Monarch Engineering did the slip-form concrete'),

N('glf-elevator-riverworks-buffalo','GLF Elevator (Agway, Buffalo RiverWorks)','Buffalo','wny','industry','standing',42.86895,-78.87156,'site','open','drive','','1909–1974',
  'A two-acre complex of three elevators that A. E. Baxter Engineering began designing in 1909 and that was not finished until 1941, built for the Cooperative Grange League Federation, the farmers\' cooperative that merged in 1964 into Agway. Agway closed it in 1974 and moved to Syracuse, with the loss of 260 jobs, and it stood empty for decades. Ellicott Development bought the ground in 2015, and in 2018 the GLF elevator went to Ketry RE for $1.8 million; it is now part of Buffalo RiverWorks.',
  look='Concrete elevators on the Buffalo River at Ganson Street, used by RiverWorks for dinner theatre, concerts, tours and an indoor climbing wall, with another climbing wall outside and a zipline between the buildings; directly beside it stands the Labatt six-pack structure (Buffalo Architecture and History).',
  hook='A farmers\' co-op elevator turned climbing wall and concert hall.',
  accn='Part of Buffalo RiverWorks, 359 Ganson Street, a private entertainment complex with its own lot on Ganson Street. RiverWorks\' own opening hours were not read: check before going.',
  links=[['Buffalo Architecture and History: GLF Elevator and RiverWorks (2018)','https://buffaloah.com/a/ganson/385/2018.html'], ['Preservation Ready Sites: Buffalo\'s grain elevators','https://preservationready.org/Buildings/GrainElevators']],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='A. E. Baxter Engineering Co.', archw='Buffalo Architecture and History, 2018: designed by AE Baxter Engineering in 1909, not completed until 1941'),

N('kreiner-malt-house-elevator-buffalo','Kreiner Malt House and Grain Elevator','Buffalo','wny','industry','standing',42.86989,-78.85163,'site','view','drive','','1894–1971',
  'Frank A. Dole built a malt house here in 1894; the Kreiner family, maltsters who supplied Buffalo\'s brewers for much of the 20th century, bought it in 1925, rebuilt and enlarged the malting and drying houses and put up a modern workhouse and concrete silos, adding more silos in 1936. They malted here until 1971, and the Buffalo Malting Company followed; a news report of 2017 says it had stood empty since 1986. Unlike most of Buffalo\'s elevators it is inland, served by a rail spur. Listed on the National Register; in 2017 the architects Young + Wright had approval to turn it into their offices with space to rent.',
  look='Five joined parts in a V: the 1894 Drying House (the kiln, 57 feet tall) and the Malt House, both steel-framed brick, a Work House that rises 180 feet "like an enormous chimney", Elevator A of 1925 with four round concrete bins 145 feet tall, and the squared Elevator B of 1936, 155 feet tall, cut off at one corner to fit Elk Street. The Register form calls the malting, drying, silo and elevator equipment intact. Whether the 2017 conversion was finished was not checked.',
  hook='An inland malt elevator with its kiln and bins still in one piece.',
  accn='Privately owned, at 50 Elk Street at the corner of Fulton Street; look from the street.',
  links=[NR('100001883','Kreiner Malt House and Grain Elevator'), ['National Register form: Kreiner Malt House and Grain Elevator','https://npgallery.nps.gov/GetAsset/df5240f8-78cb-47f8-9e3b-5c2627e5c089'], ['WYRK: Historic Buffalo grain elevator being turned into offices (2017)','https://wyrk.com/historic-buffalo-grain-elevator-being-turned-into-offices/']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='H. R. Wait', archw='National Register record (architect Wait, H.R.) and form (H.R. Wait, second grain elevator)'),

N('schaefer-malt-house-buffalo','Schaefer & Brother Malt House','Buffalo','wny','industry','standing',42.89869,-78.89188,'exact','view','drive','','1880–1951',
  'The brothers Gustavus A. and Henry L. Schaefer, brought from Germany to Buffalo as children, began a seed and grain business in 1863 and were malting within ten years; in 1880 they built this malt house with a small grain elevator in the Lakeview neighborhood, and malted here until Prohibition in 1919. The Reed Chocolate Company took it, Merckens Chocolate bought Reed in 1921, and chocolate was made here until Merckens finished moving to the old Pierce-Arrow factory in 1951. The Register nomination calls it one of the most intact malt houses left from before Prohibition, in the German round-arched style, Rundbogenstil.',
  look='A four-and-a-half story red brick malt house with a front gable, on a fieldstone base with Medina sandstone water table and belt course, shallow brick pilasters, tall round-headed recesses and a corbelled arcaded frieze under the gable; a tower on the roof dates from about 1919. The elevator beside it was cut down after a fire in 1951 took its fourth floor, but keeps its rare crib construction of stacked planks; the nomination says the only other crib elevator known in the city, the Wollenberg, burned in 2006. Inside are shallow brick Catalan vaults. In 2019 the storage wing held a tap room and brewery; the present tenant was not checked.',
  hook='A Rundbogenstil malt house that turned into a chocolate factory.',
  accn='Privately owned, at 520 Seventh Street at the corner of Jersey Street. Look from the street; whether the tap room the nomination describes is still open was not checked.',
  links=[NR('100004737','Schaefer and Brother Malt House'), ['National Register form: Schaefer & Brother Malt House','https://npgallery.nps.gov/GetAsset/2062d80a-bebb-429a-910d-fc12a9e3cf46']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours=''),

N('john-kam-malt-house-buffalo','John Kam Company Malt House and Kiln House','Buffalo','wny','industry','standing',42.94624,-78.89484,'site','view','drive','','1901',
  'John Kam (1833–1905), a baker from Bavaria, was making malt in a small way by the 1850s and was a full-time maltster by 1869; his company became one of the leading malt makers in the country, and he was a founding member of the United States Maltsters\' Association. This works on Hertel Avenue was built in 1901, in the manner of the Wisconsin maltster-turned-architect John F. Dornfeld; after 1918 the company turned to animal feed. It was listed on the National Register in 2021. Preservation Ready Sites gives it as the Extreme Wheels skate park; the builders LeChase describe its renovation for Sienna Realty into 86 loft apartments with commercial space, with no date given.',
  look='Two- and three-story steel-reinforced brick buildings in the round-arched German style, Rundbogenstil, with round arches over the east windows and a corbelled scalloped frieze along the flat roof, a seven-story kiln house at the northwest corner and a ghost sign among the third-floor windows. The renovation kept exposed brick, arched windows and wood floors and added a new stair and elevator tower (LeChase).',
  hook='A Bavarian baker\'s malt works, kiln tower and all.',
  accn='Privately owned, at 356 Hertel Avenue; look from the street. Which use it is in now was not settled from the pages read.',
  links=[['Preservation Ready Sites: 356 Hertel Avenue','https://preservationready.org/Buildings/356HertelAvenue'], ['LeChase: John Kam Building historic renovation','https://www.lechase.com/portfolio/john-kam-building-historic-renovation/']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('buffalo-harbor-south-entrance-light','Buffalo Harbor South Entrance Light','Lackawanna','wny','light','standing',42.83371,-78.86738,'exact','view','drive','','1903–1993',
  'A lighthouse at the south entrance to Buffalo Harbor, first lit on September 1, 1903, together with its partner on the north side of the entrance; a fog signal building followed in 1904. Wikipedia says it was put out in 1993 and replaced by a modern post light nearby; Lighthouse Friends says it was automated in 1962 and lost its fourth-order Fresnel lens in 1967. It was listed on the National Register in 2007, and in 2011 the deed went to the Buffalo Lighthouse Association.',
  look='A three-story cast-iron tower 43.5 feet tall with its lantern (Wikipedia), brown at the base, white above and with diamond-paned glass in a black lantern (Lighthouse Friends), a one-story concrete fog signal building and an L-shaped concrete pier. The tower is closed.',
  hook='The lonely iron light at the south mouth of Buffalo Harbor.',
  accn='Owned by the Buffalo Lighthouse Association (Lighthouse Friends). Lighthouse Friends says it cannot be reached by land because of the industrial property round it: it is seen from the boat launch reached from the Tifft Street exit of Route 5, west to Fuhrmann Boulevard, right and then the first left. Stay off the industrial land.',
  links=[W('Buffalo Harbor South Entrance Light'), ['Lighthouse Friends: Buffalo South Entrance South Side Lighthouse','https://lighthousefriends.com/light.asp?ID=295']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('edward-m-cotter-fireboat-buffalo','Fireboat Edward M. Cotter','Buffalo','wny','landmark','standing',42.87222,-78.87281,'site','view','drive','','1900–',
  'Built in 1900 by the Crescent Shipyard of Elizabeth Port, New Jersey, for $91,000 as the William S. Grattan, named for Buffalo\'s first paid fire commissioner. It was rebuilt at the Buffalo Dry Dock Company in 1930 and again in the 1950s, came back as Firefighter and was then renamed for Edward M. Cotter, a Buffalo firefighter and union leader (Wikipedia gives the rebuilding and renaming as 1953 and 1954 in one place and 1954 and 1955 in another). Wikipedia calls it the oldest working fireboat in the world; it was made a National Historic Landmark in 1996, and in winter it breaks ice on Buffalo\'s rivers.',
  look='A steel fireboat 118 feet long with five fire monitors able to pump 15,000 gallons a minute and a belt of Swedish steel round the hull for ice. Still in service with the Buffalo Fire Department, so it is not always at its berth.',
  hook='The oldest working fireboat in the world, still breaking ice on the Buffalo River.',
  accn='A working Buffalo Fire Department boat, berthed on the Buffalo River by the riverwalk in the Cobblestone District (OpenStreetMap). Look from the riverwalk and keep clear of the station and its dock. Tours were not checked.',
  links=[W('Edward M. Cotter (fireboat)'), NR('96000968','Edward M. Cotter (fireboat)')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),
]

PIN_NOTES={
 'american-elevator-silo-city-buffalo':'From OpenStreetMap\'s outline named American/Peavey Elevator.',
 'perot-malting-elevator-buffalo':'From OpenStreetMap\'s outline named Perot Elevator.',
 'marine-a-elevator-buffalo':'From OpenStreetMap\'s outline named Marine A Elevator.',
 'lake-and-rail-elevator-buffalo':'From OpenStreetMap\'s outline named Lake & Rail Elevator.',
 'cargill-superior-elevator-buffalo':'From OpenStreetMap\'s outline named Cargill Superior Elevator.',
 'connecting-terminal-elevator-buffalo':'From OpenStreetMap\'s outline named Connecting Terminal Elevator; Preservation Ready Sites gives nearly the same point.',
 'spencer-kellogg-elevator-buffalo':'From OpenStreetMap\'s outline named St Marys Cement / Spencer Kellogg Elevator; the address lookup for 395 Ganson Street gives a point 10 m away.',
 'glf-elevator-riverworks-buffalo':'From OpenStreetMap\'s outline named Agway Elevator, beside the Buffalo RiverWorks buildings.',
 'kreiner-malt-house-elevator-buffalo':'The address lookup for 50 Elk Street, beside OpenStreetMap\'s outline named Buffalo / Kreiner Malting Grain Elevator.',
 'schaefer-malt-house-buffalo':'The address lookup for 520 Seventh Street.',
 'john-kam-malt-house-buffalo':'The address lookup for 356 Hertel Avenue.',
 'buffalo-harbor-south-entrance-light':'The Wikipedia and Register list coordinate (42.83333, -78.8675) fell on waste ground inland; the aerial shows the round tower and its building at the end of the breakwater pier about 45 m north-east, and the pin was moved onto it.',
 'edward-m-cotter-fireboat-buffalo':'OpenStreetMap\'s point for the boat (historic=ship) at its berth.',
}
