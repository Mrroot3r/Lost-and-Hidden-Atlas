# Leads settled from the queue (tools/leadq.py), December 22, 2026: the places that stood up.
# Sources read: National Register records and forms (form.py), Wikipedia (wiki_raw.py), the Canadian Register of
# Historic Places (historicplaces.ca), Parks Canada's page for the Penman Textile Mill, San Diego State University's
# visitor parking page. Pins from the Register or Wikipedia coordinates and the ArcGIS geocoder, then checked on the aerial.
from data_b import N
from data_ma import W

BATCH={'key':'leads_pecm','label':'Leads: Wyoming truss bridges, Acadian churches, a Paris mill and two old town centres','added':'2026-12-22 13:52'}

def L(t,u): return [t,u]
def NR(n,label): return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

PLACES=[
N('san-diego-state-college-hepner-hall','San Diego State College: Hepner Hall and the 1931 quadrangle','San Diego','ca','school','standing',32.77583,-117.07111,'exact','public','walk','','1929–1947',
  'When San Diego State Teachers College outgrew its first campus in University Heights it moved to Montezuma Mesa, then the eastern edge of the city. Ground was broken on October 7, 1929, and classes began in the new buildings on February 9, 1931. The state architect Howard Spencer Hazen drew the six first buildings round a quadrangle as a Spanish monastery, mixing Christian and Moorish detail; more were added with the help of the WPA in the 1930s. The core is a National Register district.',
  'Hepner Hall, the old Academic Building, is the campus symbol: a Catalan-style archway between two turrets under an open Mission-style bell tower, with turquoise and white tile round the entrances and a ribbed Moorish vault with a hanging lantern inside the arch. Beside it the Library and Campanile (now Hardy Memorial Tower) and the arcades of 1937 frame the quadrangle. The walls are concrete and stucco. Inside the buildings not checked.',
  'A Spanish monastery for a teachers college, with a minaret for a bell tower.',
  'San Diego State University, a state university, at 5300 Campanile Drive. The arch and the quadrangle are on the campus walks. Visitors pay to park everywhere on campus at all hours, by the PayByPhone app or online ($3 an hour up to six hours, or a day rate, as the university\'s visitor parking page gave it in 2026); Parking Structure 12 on Canyon Crest Drive is the nearest structure to the west.',
  [W('Hepner Hall'),NR('97000924','San Diego State College'),L('SDSU visitor parking','https://transportation.sdsu.edu/permits/visitor')],
  th=[32.7757,-117.07477],thn='Parking Structure 12, Canyon Crest Drive (paid)',brick='no',bcol='none',
  arch='Howard Spencer Hazen',archw='National Register form for San Diego State College (97000924): architect Howard Spencer Hazen of the State Public Works Department'),

N('dmj-pick-bridge-saratoga','Pick Bridge over the North Platte','Saratoga','wy','bridge','standing',41.54028,-106.8817,'exact','public','drive','','1909–1910 (moved 1934)',
  'A steel pin-connected Parker through truss of 175 feet, built in 1909 and 1910 by the Denver contractor Charles G. Sheely for $12,700 across the North Platte south of Fort Steele. When the state highway department replaced it in 1929 the county had it taken down and moved about 21 miles up the river in 1934 to the Pick Road crossing. The Register form of 1985 called it one of two of its kind still in use in Wyoming; Wikipedia now calls it the only one left.',
  'A ten-panel through truss with laced channels and paired eyebars, timber deck and timber guardrails, on steel-cased concrete caissons, with a short timber approach on the west end. Whether it still carries traffic today was not checked beyond the aerial.',
  'A 1909 truss that was taken apart and moved 21 miles up the river.',
  'It carries Carbon County Road CN6-508 (Pick Bridge Road), about 7 miles northwest of Saratoga, by the Register form. A public county road: look at it from the road ends and do not stop on the deck. The land on either bank was not checked.',
  [W('DMJ Pick Bridge'),NR('85000418','DMJ Pick Bridge')],brick='no',bcol='none',
  builder='Charles G. Sheely',archw='National Register form, Wyoming Vehicular Bridges (85000418): contractor Charles G. Sheely of Denver; the county hired Frank Anderson to move it in 1934'),

N('dml-butler-bridge-encampment','Butler Bridge over the North Platte','Encampment','wy','bridge','standing',41.25662,-106.64004,'exact','public','drive','','1930',
  'Carbon County bought a timber bridge here from W. H. Butler in 1905. By 1929 it was badly damaged, and in 1930 the county let a contract to Chris O\'Neil of Platteville, Colorado, for a steel truss, at $11,920. The Register form gives 1930; the Wikipedia article says 1920, and the form\'s own dates (bids called in January 1930) support 1930.',
  'A single 170-foot pin-connected Camelback through truss, eight panels, with a long timber-stringer approach, steel stringers under a timber deck and lattice sway bracing. The form called it the longer of the two Camelback trusses left on Wyoming\'s county roads.',
  'A Camelback truss that replaced a bought-in timber bridge.',
  'It carries Carbon County Road CN6-203 about 7.8 miles northeast of Encampment, by the Register form. A public county road: look at it from the road ends and do not stop on the deck. The federal public-land map shows the ground beside it as private land under a land-trust easement, closed to the public, so stay on the road. Whether it is still open to traffic was not checked beyond the aerial.',
  [W('DML Butler Bridge'),NR('85000417','DML-Butler Bridge')],conf='mixed',brick='no',bcol='none',
  builder='Chris O\'Neil',archw='National Register form, Wyoming Vehicular Bridges (85000417): contract awarded to Chris O\'Neil of Platteville, Colorado, in 1930'),

N('paris-commercial-historic-district-ar','Paris courthouse square and Elm Street','Paris','ar','town','standing',35.29205,-93.73030,'site','public','walk','','1875–1950s',
  'Paris grew as the trading town of Logan County once the county seat moved there from the river town of Roseville; German Catholic farmers came in the 1880s, and the railroad and coal found on Short Mountain made it a mining town by 1900. Six brick buildings went up on the south side of the courthouse square in 1906 and closed the square in on all four sides. The business streets then ran south along Elm and Express Streets toward the depot. The square and those blocks are a National Register district, listed in 2009.',
  'The Logan County Courthouse of 1908, Classical Revival, built round the plainer courthouse of 1880, which can still be seen on its north side. Round it one- and two-part brick commercial blocks with corbelled brickwork and Romanesque arches on the north and east sides, and stone walls on the west side. At the southeast corner, the two-storey Union Coal Company building and Commercial Hotel of about 1900, which held stores, the coal company\'s offices and hotel rooms. The Register form counted 35 contributing buildings.',
  'A coal-town courthouse square closed in on all four sides by 1906.',
  'Public streets round the square at the junction of Highways 22 and 309. The courthouse is a county building; the shops keep their own hours. Street parking round the square.',
  [NR('09000314','Paris Commercial Historic District')],brick='?'),

N('middletown-village-kings-highway-nj','Middletown Village on the Kings Highway','Middletown','njc','town','standing',40.39417,-74.11722,'area','public','drive','','1664 onward',
  'The first settlement in Middletown Township and one of the oldest in New Jersey: the first land deed is dated 1664. The Kings Highway through it was laid out in 1719, and on June 29, 1778 the British army used it to withdraw after the Battle of Monmouth. The village on both sides of the highway is an 80-acre historic district, on the state and National Registers since 1974.',
  'Three old congregations on the Kings Highway: Christ Church, Episcopal, founded in 1702, whose church was built in 1744 and finished the next year; the Old First Church, the oldest Baptist congregation in New Jersey, founded in 1688; and the Middletown Reformed Church, which dates from 1836. The district counts 15 contributing buildings. Which houses stand and their years were not checked.',
  'A 1664 village strung along the road the British retreated by in 1778.',
  'Public road (the Kings Highway, south and west of Route 35). The churches are active congregations; their service times were not checked. Parking not checked.',
  [W('Middletown Village, New Jersey'),W('Christ Church (Middletown, New Jersey)')],brick='?'),

N('penman-textile-mill-paris-on','Penman Textile Mill (Penman\'s No. 1 Mill)','Paris','on','industry','standing',43.1976,-80.3897,'site','view','walk','','1874',
  'John Penman began making knit goods on the Nith River in Paris in 1868. When his first mill burned in 1874 he built a four-storey brick mill with a mansard roof, which still stands with two other mill buildings and a factory chimney. Penman\'s No. 1 Mill, later given over to hosiery, was the pride of the firm, which by 1900 was the largest maker of woollen knit goods in Canada and brought some 700 British hosiery workers to Paris between 1907 and 1928. The mill was sold in 1970, and the three surviving buildings were turned into housing in the early 2000s. It is a National Historic Site of Canada (1989).',
  'The four-storey mansard-roofed brick mill of 1874, two more mill buildings and the industrial chimney, kept on the outside when they became homes. Parks Canada\'s plaque is to be at Penman Manor, 140 West River Street.',
  'A mansard-roofed knitting mill of 1874 by the Nith, now homes.',
  'The buildings are private homes: look from the street. Parking not checked.',
  [L('Parks Canada: Penman Textile Mill National Historic Site','https://parks.canada.ca/culture/designation/lieu-site/penman'),W('Penmans')],brick='?'),

N('caraquet-convent-ruins','Caraquet Convent ruins','Caraquet','nb','school','ruins',47.78991,-64.96520,'area','view','walk','','1870–1995',
  'Building began in 1870 under the Reverend Joseph Pelletier, and the convent opened in 1874 as a girls\' school run by the Sisters of the Congregation of Notre-Dame. A three-storey dressed-stone wing by the Acadian architect Nazaire Dugas of Caraquet was added in 1905 and a wooden wing in 1947. Teaching stopped in the 1970s; the newspaper L\'Acadie Nouvelle opened its first offices here in 1982. Fire destroyed the building in 1995.',
  'Ruins of the two- and three-storey stone building, with a statue of the Virgin Mary on the grounds. The sawn stone of the front came from Caraquet\'s first stone church of 1817, which stood east of the convent; the rear is fieldstone and the east and west sections dressed stone. That is the Register\'s description of 2007; an aerial photograph of 2025 on Wikimedia Commons shows the roofless walls of two connected blocks, overgrown inside.',
  'A burned convent whose front was cut from Caraquet\'s first stone church.',
  'On Saint-Pierre-Ouest Boulevard near the Saint-Pierre-aux-Liens church. Owner not found in the sources read: look from the boulevard. Parking not checked.',
  [HP('Caraquet Convent',7946)],brick='no',bcol='none',
  apart='saint-pierre-aux-liens-church-caraquet: the convent ruins and the parish church are two buildings near each other',
  arch='Nazaire Dugas',archw='Canadian Register of Historic Places: the 1905 dressed-stone expansion was the work of Acadian architect Nazaire Dugas of Caraquet'),

N('saint-isidore-church-nb','Église Saint-Isidore','Saint-Isidore','nb','worship','standing',47.55361,-65.05656,'exact','view','drive','','1904–1908',
  'Built from 1904 to 1908 for Father Louis Gagnon to plans by the architect Thomas Raymond, mixing Roman, Gothic and Neoclassical work. Local quarried stone was laid under Albert Boutet by local masons, and the job trained a number of masons and woodworkers of the Acadian Peninsula. It is a Provincial Historic Site.',
  'A sandstone church on a hill over the village, of large cut blocks with sawn-sandstone corners. The Register describes the interior: cherry-wood columns on the ground floor, plaster gallery columns with Ionic capitals, gilded carving by Joseph Bédard, Roman-style stained glass, cherry-wood pews, a maple communion table, a carved pulpit, two side altars and plaster Stations of the Cross. Whether it opens outside services was not checked.',
  'A hilltop sandstone church carved inside by Acadian woodworkers.',
  'An active parish church at 3915 Boulevard des Fondateurs. Look from the street; service times were not checked. Parking not checked.',
  [HP('Saint-Isidore Church',2494)],brick='no',bcol='none',
  arch='Thomas Raymond',builder='Albert Boutet',archw='Canadian Register of Historic Places: plans by architect Thomas Raymond; the stonework under the direction of Albert Boutet; woodwork by Joseph Bédard'),

N('sainte-rose-de-lima-church-nb','Église Sainte-Rose-de-Lima','Sainte-Rose','nb','worship','standing',47.62361,-64.98424,'exact','view','drive','','1908',
  'A Gothic-style wooden Catholic church built in 1908 under the master carpenter Eucher Duguay, born in 1854 on Lamèque Island, who was a navigator and shipwright for 27 years before he took up carpentry. Much of his work in the area\'s churches, stores and hotels is lost, and this church is kept as a Provincial Historic Site for his craftsmanship.',
  'Wooden pointed-arch windows, doors and mouldings; inside, varnished natural wood on the pews, walls, columns and vaulted ceiling, with a gallery and a bell tower added later and a bell cast by the Paccard foundry in France (all from the Register). Whether it opens outside services was not checked.',
  'A varnished wooden Gothic church by a shipwright turned carpenter.',
  'A parish church at 1981 Route 355. Look from the road; service times were not checked. Parking not checked.',
  [HP('Sainte-Rose-de-Lima Church',2322)],brick='no',bcol='none',
  builder='Eucher Duguay',archw='Canadian Register of Historic Places: built under the supervision of master carpenter Eucher Duguay'),
]

PIN_NOTES={
 'san-diego-state-college-hepner-hall':'Wikipedia\'s coordinate for Hepner Hall, checked on the aerial.',
 'dmj-pick-bridge-saratoga':'The Register list coordinate fell in a field about 640 m west of the river; moved to the bridge where Pick Bridge Road crosses the North Platte, as OpenStreetMap maps it and as the aerial shows the road meeting the river.',
 'dml-butler-bridge-encampment':'Moved about 60 m from the Register list coordinate onto the truss, which shows on the aerial where the road crosses the river.',
 'paris-commercial-historic-district-ar':'On the courthouse square, just south of the courthouse.',
 'middletown-village-kings-highway-nj':'Wikipedia\'s coordinate for the village, on the Kings Highway.',
 'penman-textile-mill-paris-on':'The coordinate in Wikipedia\'s list of National Historic Sites, checked on the aerial.',
 'caraquet-convent-ruins':'Placed beside the Saint-Pierre-aux-Liens church, which the Register says the convent is near; the ruins themselves were looked for on the aerial.',
 'saint-isidore-church-nb':'The address point for 3915 Boulevard des Fondateurs fell on the road; moved onto the church, the large building north of it on the aerial.',
 'sainte-rose-de-lima-church-nb':'ArcGIS address point for 1981 Route 355.',
}
