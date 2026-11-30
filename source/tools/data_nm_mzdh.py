# November 30, 2026: New Mexico, a fourth scatter (85 places before this batch; Socorro County had one). Chosen with
# tools/choose.py --thinnest. Socorro County: the railroad town of Magdalena (hotel, warehouse, bank, store, depot), the
# old mining-boom town of Socorro (brewery, hotel, Eastlake house, opera house), the church at Lemitar, a stone ranch house
# below Magdalena Peak and the Trinity Site.
# Sources read: National Register records and nomination forms (npgallery.nps.gov, tools/form.py), Wikipedia
# (tools/wiki_raw.py), the Socorro County Historical Society's Hammel Brewery page, Visit Socorro's Hall Hotel page, the
# Mining History Association's 2023 Socorro walking tour page, the White Sands Missile Range's Trinity Site page, and web
# search results quoting the Magdalena Public Library's own page.
from data_b import N
from data_ma import W
BATCH={'key':'nm_mzdh','label':'New Mexico: Socorro County, Magdalena, Socorro, Lemitar and the Trinity Site','added':'2026-11-30 01:38'}
def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('hammel-museum-illinois-brewery-socorro-nm','Hammel Museum (Illinois Brewery)','Socorro','nm','industry','standing',34.06269,-106.89102,'exact','open','drive','','1884–1956',
  'A brewery begun by the Hammel brothers in 1883 and moved in 1884 to an adobe building on Sixth Street. In 1886 they added a three-story stone building filled with machinery from St. Louis, including an ammonia ice plant, and by that year were the only brewery in the territory shipping its beer packed in ice. It was renamed the Illinois Brewing Company in 1887 and ordered closed in 1918 by New Mexico\'s early Prohibition law. The family kept going with ice and soft drinks until 1956, and the building was willed to the Socorro County Historical Society in 1986 for a museum.',
  'The National Register photographs show the long front: a one-story office at the north end, a two-story brew house and mash mill, the three-story centre and a two-story ice factory at the south end. The Historical Society says a west wall fell in 2008 and was rebuilt in 2009, and that some of the Hammels\' beer-garden trees behind it still stand.',
  'A territorial brewery with its ice plant, now a museum.',
  'At Sixth Street and Neal Avenue, Socorro, owned by the Socorro County Historical Society. Its page says the museum holds an open house on the first Saturday of the month; no times were given and no other hours were found. Street parking.',
  [NR('75001173','Illinois Brewery'),['Socorro County Historical Society: Hammel Brewery time-line','https://socorro-history.org/HISTORY/Hammel/pg.html']],brick='?',hours='Open house on the first Saturday of the month (times not given)'),

N('val-verde-hotel-socorro-nm','Val Verde Hotel','Socorro','nm','hotel','standing',34.05769,-106.88986,'exact','view','drive','','1919',
  'A U-shaped Mission Revival hotel of yellow concrete brick, put up in 1919 at the corner of Sixth and Manzanares to plans reportedly drawn by Trost & Trost of El Paso. The Park Service record dates it 1919 and lists its significance as commerce, transportation and architecture. The Mining History Association\'s 2023 tour says the hotel had a courtyard and fountain and was popular with travellers and locals; after it closed it held businesses, apartments and other uses.',
  'The tour page describes the Spanish Mission Revival front and the courtyard. The Wikipedia article calls the walls yellow concrete brick. What remains of the interior and courtyard was not checked.',
  'A 1919 Mission Revival hotel with a courtyard, built when the railroad brought travellers to Socorro.',
  'At 203 Manzanares Avenue in downtown Socorro. The building has no hotel now; its present use and owner were not checked, so look from the street. Street parking nearby.',
  [NR('77000930','Val Verde Hotel'),W('Val Verde Hotel'),['Mining History Association: Socorro downtown walking tour','https://www.mininghistoryassociation.org/SocorroWalkingTour2.htm']],brick='no',bcol='buff',arch='Trost & Trost',archw='National Register record, which names Trost & Trost as the architects'),

N('bursum-house-socorro-nm','Bursum House','Socorro','nm','landmark','standing',34.05549,-106.89687,'exact','view','drive','','1887',
  'An ornate Eastlake-style house at 326 Church Street, built in 1887 by William Watson for Candelario Garcia, a Socorro County landowner who sat in the territorial legislature. Wikipedia says it is one of few examples of the style in New Mexico and is unusual in being brick, since the style is usually built of wood. It was later the home of Holm O. Bursum, a Socorro politician who became a United States senator.',
  'The Park Service record names the style Stick/Eastlake and the architect William Watson. The form on file holds only photographs. The brick\'s colour and the interior were not checked.',
  'A brick Eastlake house, a rarity in New Mexico.',
  'On Church Street in Socorro, a private house as far as any source says; look from the street and do not go onto the grounds. Street parking.',
  [NR('75001172','Bursum House'),W('Bursum House')],brick='?',arch='William Watson',archw='National Register record, which lists Watson as the architect; Wikipedia says he built it'),

N('garcia-opera-house-socorro-nm','Garcia Opera House','Socorro','nm','civic','standing',34.05834,-106.89211,'exact','view','drive','','1886–1887',
  'An adobe theatre at Terry Avenue and California Street. Wikipedia says it was built in 1886 and that its owner hoped to attract opera, though no travelling opera company is known to have come; it did host touring plays and masked balls. The Mining History Association\'s tour page says it opened in 1887, was used for many community events and was restored in 1985.',
  'The tour page says the plain exterior hides a more ornate interior: a raked stage between fluted columns, 34-inch-thick adobe walls curved for sound, 40-foot roof trusses and old playbills on the walls. The guide was a local volunteer, and whether the public can go in at set times was not checked.',
  'A plain adobe front on an ornate frontier theatre.',
  'On the corner of Terry Avenue and California Street, a block from the plaza in Socorro. Present owner and visiting times were not found: look from the street. Street parking.',
  [W('Garcia Opera House'),['Mining History Association: Socorro downtown walking tour','https://www.mininghistoryassociation.org/SocorroWalkingTour2.htm']],brick='no'),

N('hall-hotel-magdalena-nm','Hall Hotel, Magdalena','Magdalena','nm','hotel','standing',34.11685,-107.24160,'exact','open','drive','','1916–1917',
  'A two-story red brick hotel with a hip roof and a two-story veranda, built about 1916 by Harry Hall. The National Register form of 1982 calls it one of the finest buildings in Magdalena and the only one left of the several large hotels the railroad town supported. It was listed as vacant on the 1930 Sanborn map, and by 1982 its interior had been stripped and its windows broken. Visit Socorro County dates it 1917 and calls it the only one of the original "cowboy hotels" left in the village.',
  'The form describes brick chimneys, hipped dormers, sill and string courses of brick, segmental arches over every window and a stone entry at the south end. Visit Socorro\'s page now describes a 13,500-square-foot brick building with a small lobby, dining room, cafe, overnight rooms and a second-floor balcony facing Magdalena Peak. Whether it is open as a hotel today was not confirmed.',
  'The last of Magdalena\'s railroad-era "cowboy hotels", in red brick.',
  'At 404 Second Street, Magdalena; Visit Socorro gives the telephone 575-854-2040. Its page gives no hours, so hours are not checked. Street parking.',
  [NR('82003330','Hall Hotel'),['Visit Socorro: Magdalena Old Hall Hotel','https://socorronm.org/location-activity/magdalena-old-hall-hotel/']],brick='yes',bcol='red',hours='?',arch='Harry Hall',archw='National Register record, which lists Hall as architect and says he built it'),

N('ilfeld-warehouse-magdalena-nm','Ilfeld Warehouse, Magdalena','Magdalena','nm','industry','standing',34.11833,-107.24471,'exact','view','drive','','1913',
  'A two-story red brick warehouse on a stone foundation at the north end of Main Street, beside the old railroad tracks. The form says lumber for it was bought in 1913 and the Ilfeld Company signed a lease for a Magdalena branch in October 1916. Charles Ilfeld\'s firm was one of the biggest mercantile companies in New Mexico, and Magdalena was its central warehouse for ranchers and small stores in the south-west of the state, who bought supplies against the sale of cattle and sheep.',
  'A stepped parapet follows the roof line, with a large painted sign for the Ilfeld Company above the centre door, a covered wood loading dock on the east side and six-over-four windows with concrete sills and lintels. The interior is one open room. This is from the 1982 form; the sign and dock were not checked since.',
  'A red brick mercantile warehouse with the Ilfeld name still painted on it.',
  'On Main Street at the north end of Magdalena; the form lists it as privately owned. OpenStreetMap also marks it as a tourist attraction. Look from the street. Street parking.',
  [NR('82003332','Ilfeld Warehouse')],brick='yes',bcol='red'),

N('bank-of-magdalena-nm','Bank of Magdalena','Magdalena','nm','civic','standing',34.11722,-107.24327,'exact','view','drive','','1908–1913',
  'A one-story red brick bank at First and Main, built in two parts: the corner section was on the 1908 Sanborn map as the Bank of Magdalena and the whole building by 1913. The form calls it a good example of the "Panel Brick Style" and one of only three or four commercial buildings in town then built of something other than wood or adobe. The bank closed in the Depression and the building became a drugstore.',
  'The ornament is in the brickwork: corbelled arches along the parapet, rows of corbelled brick in the cornice, pilasters and round-arched and segmental-arched openings. The bank\'s original pressed-metal ceilings were still inside in 1982. The corner door was cut on the diagonal later; the rest of the front was little changed from photographs of about 1913.',
  'Red brick with corbelled arches, the best-kept of Magdalena\'s early commercial fronts.',
  'At the corner of First and Main in Magdalena; use as of today was not checked (OpenStreetMap lists a cafe in a building it calls the old bank). Look from the street. Street parking.',
  [NR('82003328','Bank of Magdalena')],brick='yes',bcol='red'),

N('salome-store-magdalena-nm','Salome Store and Warehouse, Magdalena','Magdalena','nm','civic','standing',34.11608,-107.24499,'exact','open','drive','','1913–1919',
  'Two buildings of the Salome family\'s general store, on opposite sides of First Street between Elm and Oak. The store is a one-story adobe with a red brick front and a Dutch-gable parapet, a Mission Revival front of a kind once common on railroad-town streets; the warehouse across the street is a one-and-a-half-story stuccoed adobe with a false front. Both were built between 1913 and 1919, when they first show on the Sanborn map, and in 1982 the Salomes ran the only general store in town still in business.',
  'The form says the store kept its original pressed-metal ceilings and the unaltered commercial front (centre door, display windows and transoms), with later additions on the west and rear sides. The warehouse has a metal-covered false front in three sections and a wood loading dock. OpenStreetMap lists the store building as an antiques shop, NDN Mercantile; whether it is open, and when, was not checked.',
  'A railroad-town store front with its original brick face and pressed-tin ceilings.',
  'On First Street in Magdalena. The form gave the owner as Morgan Salome in 1982; present owner and hours were not checked. Street parking.',
  [NR('82003337','Salome Store'),['Salome Store Warehouse (listing 82003338)','https://npgallery.nps.gov/AssetDetail/NRIS/82003338']],brick='some',bcol='red',hours='?'),

N('santa-fe-depot-magdalena-nm','Santa Fe Railway Depot, Magdalena','Magdalena','nm','rail','standing',34.11828,-107.2432,'exact','open','drive','','1915',
  'The Atchison, Topeka and Santa Fe depot at Magdalena, listed on the National Register in 1978 with 1915 as its significant year. The nomination on file for it holds only four photographs of the depot and its freight platform, taken in 1976, so no written description was available. Wikipedia says the old depot now holds the Magdalena Public Library and the Boxcar Museum, and OpenStreetMap labels it the village hall.',
  'A photograph on Wikimedia Commons shows a long, low wooden station painted red with a gable over the bay window and the Santa Fe cross-and-circle sign over the name MAGDALENA. Library hours below come from the library\'s own page as a web search result quoted it; its address is 108 North Main Street. The Boxcar Museum is separate from the depot rooms and is shown by request during library hours, weather permitting.',
  'The railroad depot, now a library and village hall.',
  'On North Main Street in Magdalena. Library: Tuesday to Friday, 10 a.m. to 12:30 p.m. and 1 to 5 p.m., Saturday 10 a.m. to 3 p.m., telephone 575-854-2361 (page not opened; quoted by a search result). Street parking.',
  [NR('78001829','Atchison, Topeka and Santa Fe Railway Depot'),W('Magdalena, New Mexico')],brick='no',hours='Library: Tue to Fri 10 to 12:30 and 1 to 5, Sat 10 to 3 (Boxcar Museum by request)',bcol='none'),

N('clemens-ranch-house-magdalena-nm','Clemens Ranch House','Magdalena','nm','landmark','standing',34.08435,-107.22998,'site','ask','drive','','1910',
  'A one-and-a-half-story L-shaped ranch house of cut rhyolite block laid in random-coursed ashlar, built in 1910 for the rancher Ernest Allen Clemens at the foot of Magdalena Peak, facing east toward the abandoned mining town of Kelly. The form says the stonework was supposedly done by two Italian stonemasons Clemens brought to the territory, and that the walls are 20 inches thick.',
  'A steep hip roof, replaced in corrugated iron in 1934, with four corniced brick chimneys; rusticated segmental arches and keystones over doors and windows; a front porch on tapered posts. The cornerstone at the southwest corner is carved with Clemens\'s open "AC" brand and the date 1910. Eight rooms, with a stone fireplace in the living room. This is from the 1979 form; its present condition was not checked.',
  'A stone ranch house cut from the mountain behind it, carved with the owner\'s brand.',
  'South of Magdalena below Magdalena Peak. The form does not give an address or say who owns it now; treat it as private, look from any public road and do not go in.',
  [NR('79001557','Clemens Ranchhouse')],brick='?',stone='AC 1910',stonew='National Register form describes the cornerstone at the southwest corner as carved with Clemens\'s open AC brand and the date 1910 (the form\'s description, not a photograph)'),

N('sagrada-familia-church-lemitar-nm','Sagrada Familia Church, Lemitar','Lemitar','nm','worship','standing',34.16073,-106.90757,'exact','view','drive','','1830s',
  'An adobe church in the middle of the Plaza de Lemitar, begun after land was given in 1831 and finished between 1834 and 1836. The form calls it one of the oldest surviving Spanish village churches of the Rio Abajo, and says General Manuel Armijo, the Mexican-period governor, is buried inside or in the camposanto in front, along with members of the Sanchez and Fortune families. Lemitar was a stopping point for travellers and freight caravans until the railroad replaced the Camino Real in 1882.',
  'Cruciform in plan, 80 feet long, with adobe walls about three feet thick now under cement-based plaster and a pitched metal roof added in the 1940s. The twin bell towers and scalloped parapet were added about 1960, and the bells in them are reportedly original. Stained and leaded windows replaced the earlier sash windows. The form says all grave markers had been removed from the camposanto. Interior not checked.',
  'A village church of the 1830s on its plaza, with Governor Armijo\'s family buried there.',
  'In Lemitar, about six miles north of Socorro, near the interstate exit. The form lists it as Catholic and in use; a search result lists it among the Saturday mission Masses of San Miguel parish, Socorro, but no parish page giving times was read. Hours not checked. Street parking at the plaza.',
  [NR('83001631','Sagrada Familia de Lemitar Church, Los Dulces Nombres')],brick='no',bcol='none'),

N('trinity-site-nm','Trinity Site','Bingham','nm','curio','traces',33.67742,-106.47544,'site','permit','drive','','1944–1945',
  'The place on the Jornada del Muerto where the first atomic bomb was exploded on July 16, 1945, now a National Historic Landmark inside White Sands Missile Range. Ground Zero is marked by a stone obelisk beside the stumps of the four concrete piers that held the bomb tower; the blast left a shallow depression littered with trinitite, glass fused from the desert sand. The form also lists Jumbo, the iron vessel built to contain the bomb, the instrumentation bunkers, and the McDonald Ranch house two miles away.',
  'The form says the instrumentation bunkers, small concrete structures like truncated pyramids, were largely intact but slowly deteriorating, and that Ground Zero sits in a fenced circle with portable toilets between the fences for the yearly visitors. Jumbo lies about 600 yards northwest of Ground Zero. Present condition was not checked.',
  'Ground Zero, an obelisk and a bomb vessel, open to the public one day a year.',
  'On White Sands Missile Range, closed except for the open house the Army holds once a year on the third Saturday of October (October 17 in 2026): the Stallion Gate off US 380 is open 8 a.m. to 2 p.m., the site closes at 3:30 p.m., telephone 575-635-7774, from the missile range\'s own page. No entry at other times.',
  [NR('66000493','Trinity Site'),['White Sands Missile Range: Trinity Site open house','https://home.army.mil/wsmr/contact/public-affairs-office/trinity-site-open-house'],W('Trinity (nuclear test)')],brick='?',hours='Third Saturday of October only (Stallion Gate 8 a.m. to 2 p.m.; site closes 3:30 p.m.)'),
]

PIN_NOTES={
'hammel-museum-illinois-brewery-socorro-nm':'The geocoder\'s point for the Hammel Museum, on the long brewery building on Sixth Street on the aerial.',
'val-verde-hotel-socorro-nm':'The address point for 203 Manzanares Avenue, on the U-shaped hotel block on the aerial.',
'bursum-house-socorro-nm':'The address point for 326 Church Street, on a house with a dark roof on the aerial.',
'garcia-opera-house-socorro-nm':'Moved about 80 m west of the National Register point to OpenStreetMap\'s and the geocoder\'s point for the opera house; the first point fell on an empty lot.',
'hall-hotel-magdalena-nm':'Moved about 27 m north onto the large dark hip-roofed building seen on the aerial; the address point for 404 Second Street is close by.',
'ilfeld-warehouse-magdalena-nm':'OpenStreetMap\'s point for the warehouse, on the large white-roofed building beside the old railroad bed on the aerial.',
'bank-of-magdalena-nm':'Moved about 45 m east of the National Register point, which fell on an empty lot, onto the flat-roofed corner building that OpenStreetMap calls the old bank.',
'salome-store-magdalena-nm':'Moved about 70 m east of the National Register point to OpenStreetMap\'s point for the old retail building here, which photographs on Wikimedia Commons show as the red-brick-fronted Salome store, now an antiques shop; the warehouse is across the street.',
'santa-fe-depot-magdalena-nm':'OpenStreetMap\'s point for the old Santa Fe depot, at the east end of the long white-roofed building by the tracks on the aerial.',
'clemens-ranch-house-magdalena-nm':'The National Register point, on a house among pines at the foot of the mountain on the aerial; it is the only house in the picture.',
'sagrada-familia-church-lemitar-nm':'Moved about 100 m east of the National Register point to OpenStreetMap\'s point, on the white church with a walled yard beside the road on the aerial.',
'trinity-site-nm':'The pin is on the dark patch inside the fenced oval on the aerial, which is Ground Zero; the National Register point is 2.5 km south of it.',
}
