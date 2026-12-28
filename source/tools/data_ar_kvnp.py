# December 27, 2026: Lawrence County, Arkansas (Powhatan, Portia, Imboden, Walnut Ridge, Black Rock, Smithville,
# Clover Bend and Alicia). Sources: National Register records and nomination forms (tools/form.py), the Encyclopedia of
# Arkansas, Arkansas State Parks' page and park brochure for Powhatan, Historical Marker Database pages, localwiki, and
# Wikimedia Commons photographs. Pins checked on July 2025 aerials. Nothing was checked on the ground.
from data_b import N

EOA='https://encyclopediaofarkansas.net/entries/'
NR='https://npgallery.nps.gov/AssetDetail/NRIS/'
HM='https://www.hmdb.org/m.asp?m='
PARK=['Arkansas State Parks: Powhatan','https://www.arkansasstateparks.com/parks/powhatan-historic-state-park']
MAP=['Powhatan park brochure and map','https://www.arkansas.com/sites/default/files/2025-12/Powhatan_PIB_2012.pdf']
PHRS='Wednesday–Saturday 8 a.m.–5 p.m., Sunday 1–5 p.m.; closed Monday and Tuesday except some holidays'
PTH=[36.08216,-91.11919]
PTHN='State park lot, Highway 25'

BATCH={'key':'ar_kvnp','label':'Arkansas: Lawrence County','added':'2026-12-28 00:26'}

PLACES=[
N('powhatan-jail','Powhatan Jail (1873)','Powhatan','ar','jail','standing',36.08201,-91.11979,'exact','open','walk','','1873',
  'A small limestone jail built in 1873 for Lawrence County, when Powhatan was the county seat. It was designed by the architect John D. Edwards in the manner of a military blockhouse, with rough local stone and iron cells shipped from Ohio. After the jail closed the building was used for canning and later for processing honey before the state park restored it.',
  'Thick walls of roughly squared limestone under a hipped roof, on the original site. The park gives guided tours of the inside.',
  '',
  'Powhatan Historic State Park (Arkansas State Parks). Seen from the grounds; going inside is by guided tour. Closed New Year\'s Day, Thanksgiving, Christmas Eve and Christmas Day.',
  [['National Register of Historic Places: Powhatan Jail',NR+'88003205'],['Encyclopedia of Arkansas: Powhatan Jail',EOA+'powhatan-jail-12552/'],['Historical Marker Database: Powhatan Jail',HM+'242636'],PARK],
  brick='no',th=PTH,thn=PTHN,hours=PHRS,arch='John D. Edwards',builder='Millard and King',archw='National Register record and form name Edwards; the site marker names Millard and King as the contractors',stars=3),

N('powhatan-methodist-church','Powhatan Methodist Church','Powhatan','ar','worship','standing',36.08245,-91.12026,'exact','open','walk','','1872–1875',
  'A white frame church with Greek Revival details that Methodists used until about 2015. Sources differ on its year: the National Register form gives 1872, the Encyclopedia of Arkansas about 1874 and the state park 1875. The church was sold to Arkansas State Parks in 2016 and restored by 2022.',
  'A plain clapboard church on a stone foundation with a bell; the Encyclopedia of Arkansas says the original pews and pump organ are there. The park gives guided tours.',
  '',
  'Powhatan Historic State Park (Arkansas State Parks). Seen from the grounds; going inside is by guided tour. The park rents the church out, so it may be in use.',
  [['National Register of Historic Places: Powhatan Methodist Church',NR+'77000260'],['Encyclopedia of Arkansas: Powhatan Methodist Church',EOA+'powhatan-methodist-church-12553/'],PARK],
  brick='no',th=PTH,thn=PTHN,hours=PHRS,conf='mixed',stars=2),

N('powhatan-male-female-academy','Powhatan Male and Female Academy','Powhatan','ar','school','standing',36.08178,-91.12124,'exact','open','walk','','c. 1888',
  'A two-room frame schoolhouse built about 1888 (the park brochure says 1889), successor to an academy that opened in Powhatan in 1854. Local children were taught here into the 1950s. It was restored in 2001 and the park uses it to show a school day of 1900.',
  'A frame school on a stone foundation with a chimney flue at each end, west of Highway 25. The park gives guided tours.',
  '',
  'Powhatan Historic State Park (Arkansas State Parks). Seen from the grounds; going inside is by guided tour.',
  [['National Register of Historic Places: Powhatan Male and Female Academy',NR+'78000605'],PARK,MAP],
  brick='no',th=PTH,thn=PTHN,hours=PHRS,conf='mixed',stars=2),

N('ficklin-imboden-log-house','Ficklin–Imboden log house','Powhatan','ar','house','standing',36.08222,-91.11781,'exact','open','walk','','c. 1850',
  'A log house of about 1850, called the oldest building left in Powhatan. It is made of large squared cypress logs joined with half-dovetail notches and chinked with limestone, a story and a half high, on fieldstone piers with a stone chimney.',
  'The log house and its kitchen under wood shingle roofs, at Third and Main streets. The park gives guided tours.',
  '',
  'Powhatan Historic State Park (Arkansas State Parks). Seen from the grounds; going inside is by guided tour.',
  [['National Register of Historic Places: Ficklin-Imboden House',NR+'88003206'],['Historical Marker Database: the log house',HM+'242579'],PARK],
  brick='no',th=PTH,thn=PTHN,hours=PHRS,stars=3),

N('powhatan-telephone-exchange','Powhatan Commercial Building (telephone exchange)','Powhatan','ar','shop','standing',36.08211,-91.11734,'exact','open','walk','','1887',
  'The only commercial building left from river-port Powhatan, built in 1887 of porous brick made nearby. It housed the county\'s first telephone exchange, and later a drug store, a wagon factory office, a law office, a general store and post office, and a home.',
  'A small red brick building with a door and two windows under brick arches and a corbeled brick top. Its gable roof was added later, after a fire.',
  '',
  'Powhatan Historic State Park (Arkansas State Parks). Seen from the grounds.',
  [['National Register of Historic Places: Powhatan Commercial Building',NR+'88003207'],['Historical Marker Database: the building',HM+'242453'],PARK],
  brick='yes',bcol='red',th=PTH,thn=PTHN,hours=PHRS,stars=2),

N('powhatan-swinging-bridge','Powhatan suspension bridge piers (the swinging bridge)','Powhatan','ar','bridge','ruins',36.08170,-91.11677,'exact','public','walk','','1925–1951',
  'A toll suspension bridge over the Black River, built in 1925 and 1926 and known as the swinging bridge. A local account says it was about 300 yards long and 14 feet wide, and that the state took it over about 1939. It closed in 1951 and was taken down.',
  'The concrete pillars and anchor points that held the cables still stand on the river bank.',
  '',
  'In Powhatan Historic State Park (Arkansas State Parks); the park map marks the bridge remains. Keep back from the river bank, which can be steep and muddy.',
  [['LocalWiki: Powhatan Suspension Bridge','https://localwiki.org/powhatan/Powhatan_Suspension_Bridge'],PARK,MAP],
  brick='no',th=PTH,thn=PTHN,stars=3),

N('portia-school','Portia School (1914)','Portia','ar','school','standing',36.08460,-91.07080,'exact','view','drive','','1914',
  'A two-story red brick school that opened to classes in 1915 and served all grades until 1948, when the high school joined Black Rock\'s. A rear wing was added about 1920.',
  'A tall red brick block with a bracketed hipped roof, a cupola and diamond-shaped stone insets. A stone set at the story line bears the date 1914.',
  '',
  'At the Portia city park. Look from outside; no hours are known and who looks after it now was not checked.',
  [['National Register of Historic Places: Portia School',NR+'78000604']],
  brick='yes',bcol='red',hours='?',stone='1914',stonew='the National Register nomination form: a stone bears the date of construction',stars=3),

N('portia-home-economics-ffa','Portia Home Economics and FFA Building','Portia','ar','school','standing',36.08504,-91.07011,'exact','view','drive','','1938',
  'A two-room school building of local stone, put up in 1938 by the National Youth Administration, a New Deal program that trained and employed young people.',
  'A low Rustic-style building of rough sandstone under a metal gable roof, just northeast of the old Portia School.',
  '',
  'Beside the old school at the Portia city park. Look from outside.',
  [['National Register of Historic Places: Home Economics-F.F.A. Building',NR+'90000901']],
  brick='no',builder='National Youth Administration',archw='National Register nomination form',stars=2),

N('imboden-methodist-church-1922','Imboden Methodist Church (1922)','Imboden','ar','worship','standing',36.20277,-91.17339,'exact','view','drive','','1922',
  'The Methodist church built in 1922 after a fire in 1921 destroyed the one before it. The Reverend James F. Glover, a former contractor, designed it and ran the work, and mostly volunteers laid it up for about $15,000.',
  'A red brick church on a high basement, with a wide stair up to a four-column porch and a parapet round the flat roof. It was a working United Methodist church when photographed in 2013.',
  '',
  'A church at 113 North Main Street. Look from the street; service times were not checked.',
  [['National Register of Historic Places: Imboden Methodist Episcopal Church, South',NR+'04000505']],
  brick='yes',bcol='red',hours='?',arch='James F. Glover',archw='National Register nomination form',stars=3),

N('hatcher-house-imboden','Dr. John Octavius Hatcher House','Imboden','ar','house','standing',36.20304,-91.17469,'exact','view','drive','','1902–1903',
  'A frame house built in 1902 and 1903 as a wedding gift from Dr. J. W. Dalton to his daughter Nellie, who married Dr. John Octavius Hatcher. A tornado damaged it in the early 1920s and it was remodeled in a plainer style.',
  'A tall white frame house with a wraparound porch, gables with brackets and a brick chimney, on a stone foundation.',
  '',
  'A private home. Look from the street only.',
  [['National Register of Historic Places: Dr. John Octavius Hatcher House',NR+'92001358']],
  brick='some',bcol='red',stars=2),

N('spring-river-bridge-imboden','US 62 bridge over Spring River (1937)','Imboden','ar','bridge','standing',36.20572,-91.17219,'exact','view','drive','','1937',
  'A long steel truss bridge that carries US 62 over the Spring River and the railroad. It was designed in 1936 and built in 1937 by C. F. Lytle of Sioux City, Iowa.',
  'About 1,050 feet of steel: three trusses below the deck and three small Parker pony trusses above it, with concrete approaches and Art Deco posts. It still carries traffic.',
  '',
  'A working highway bridge. Do not stop or walk on the roadway; look from the streets at either end.',
  [['National Register of Historic Places: St. Louis-San Francisco Overpass',NR+'90000513']],
  brick='no',builder='C. F. Lytle Construction Company',archw='National Register nomination form',stars=3),

N('walnut-ridge-downtown','Walnut Ridge old downtown','Walnut Ridge','ar','town','standing',36.06842,-90.95595,'site','public','walk','','1875–1960',
  'The county seat\'s old commercial center, which grew up beside the railroad from the 1870s. The National Register district takes in about thirty older buildings, among them the Masonic Lodge of 1893 on Northwest Front Street, the Lane and Thomas hotels of the 1910s, the First Methodist Church of 1921 and the Swan Theatre of 1924.',
  'One- and two-story brick commercial blocks, many with brick cornice work; a number of fronts were rebuilt around 1970. The Lodge has a name and 1893 cast into its threshold.',
  '',
  'Public streets; the buildings are private businesses.',
  [['National Register of Historic Places: Walnut Ridge Commercial Historic District',NR+'10000286']],
  brick='yes',stars=2),

N('walnut-ridge-depot','Missouri Pacific Depot, Walnut Ridge','Walnut Ridge','ar','rail','standing',36.06751,-90.95679,'exact','view','walk','stations','c. 1909',
  'The brick passenger depot built about 1909 for the Missouri Pacific in the Mediterranean style.',
  'A long brick depot with a red tile roof beside the tracks. When photographed in 2013 it served Amtrak and held the chamber of commerce.',
  '',
  'The outside and platform can be seen from the public side. It is beside a busy railroad: stay off the tracks. Opening hours were not checked.',
  [['National Register of Historic Places: Missouri-Pacific Railroad Depot',NR+'92000622']],
  brick='yes',hours='?',stars=2),

N('old-walnut-ridge-post-office','Old Walnut Ridge Post Office','Walnut Ridge','ar','post','standing',36.06959,-90.95767,'exact','view','drive','','1935',
  'The Colonial Revival post office built in 1935 to the design of the Treasury architect Louis A. Simon. It served until 1977 and then became the home of The Times Dispatch newspaper.',
  'A red brick building with a hipped roof, a tall white door frame under a broken pediment and shuttered windows, at West Main and Southwest Third streets.',
  '',
  'Now a private business. Look from the street.',
  [['National Register of Historic Places: Old Walnut Ridge Post Office',NR+'94000496']],
  brick='yes',bcol='red',arch='Louis A. Simon',archw='National Register record and nomination form',stars=2),

N('commandants-house-walnut-ridge','Commandant\'s House, Walnut Ridge Army Flying School','Walnut Ridge','ar','house','standing',36.12921,-90.93794,'exact','view','drive','','1942',
  'The stone house the Army built in 1942 for the commanding officer of the Walnut Ridge Army Flying School. Some of its fieldstone came from a torn-down Civilian Conservation Corps camp at Pocahontas. H. E. Williams, founder of Williams Baptist College, later lived here.',
  'A one-story Colonial Revival house of rough fieldstone with a small white gable over the door, one of the few permanent buildings left from the wartime field.',
  '',
  'At 264 McClellan Drive. Look from the road; who owns it now was not checked, so do not walk onto the grounds without leave.',
  [['National Register of Historic Places: Commandant\'s House',NR+'09001251']],
  brick='no',builder='U.S. Army',archw='National Register record and nomination form',stars=2),

N('cache-river-truss-bridge','Old Cache River truss bridge','Walnut Ridge','ar','bridge','ruins',36.06919,-90.82381,'exact','view','drive','','1934',
  'A steel Parker pony truss built in 1934 by the Vincennes Bridge Company to carry the highway across the Cache River at a sharp skew. A new US 412 bridge replaced it.',
  'On 2025 aerials the steel truss stands alone in the river without its deck, beside the new highway bridge. The 2016 photograph shows it before the deck was taken off.',
  '',
  'View only, from off the highway. Do not stop on the bridge and do not try to reach the old span: there is no deck.',
  [['National Register of Historic Places: Cache River Bridge',NR+'90000523']],
  brick='no',builder='Vincennes Bridge Company',archw='National Register nomination form',stars=3),

N('clover-bend-school','Clover Bend school campus','Clover Bend','ar','school','standing',35.98187,-91.09432,'site','view','drive','','1937',
  'The school of a New Deal farm settlement. In 1936 the Resettlement Administration bought 5,600 acres here and laid out 91 small farms, with a school that opened in 1937 and 1938. The school closed in 1983, and a preservation association formed to look after the buildings.',
  'A long white frame high school with a cupola, a gymnasium, a home economics cottage, an FFA building, a stone-faced cafeteria and a shop building, along Highway 228.',
  '',
  'Look from the road; hours for going inside are not known.',
  [['National Register of Historic Places: Clover Bend High School',NR+'83001159'],['National Register of Historic Places: Clover Bend Historic District',NR+'90001368'],['Encyclopedia of Arkansas: Clover Bend Historic District',EOA+'clover-bend-historic-district-1264/']],
  brick='no',hours='?',stars=3),

N('smithville-public-school','Smithville stone school (1936)','Smithville','ar','school','standing',36.08012,-91.30554,'exact','view','drive','','1936',
  'A fieldstone schoolhouse built by the Works Progress Administration in 1936, an effort to revive a town that had declined, among other things after losing the county seat. It has since been restored and used by the fire department.',
  'A one-story T-shaped school of rounded fieldstone with a white gable and a row of tall windows across the front.',
  '',
  'In use as a fire station. Look from the street and do not block the doors.',
  [['National Register of Historic Places: Smithville Public School Building',NR+'92001219']],
  brick='no',builder='Works Progress Administration',archw='National Register record and nomination form',stars=3),

N('old-us-67-alicia-hoxie','Old US 67 concrete highway and bridges','Alicia','ar','bridge','ruins',35.89758,-91.08192,'site','public','drive','','1929–1930',
  'About eleven miles of the two-lane concrete US 67 of 1929 and 1930, left behind when the new highway opened in 1952. It runs from Alicia through Minturn to Hoxie with its old banked curves and three concrete bridges.',
  'Narrow concrete slabs in the grass and low concrete bridge rails. The pin is at the Black Spice Ditch bridge at the north edge of Alicia, the best kept of the three; another stands beside today\'s US 67 at Minturn (35.9721, -91.0298), and the one over Village Creek Relief has lost its middle span.',
  '',
  'The National Register form says the stretch north from Alicia can still be driven as far as Village Creek Relief. The form places it along county roads 747 and 549; parts are overgrown; do not drive past a barrier or onto farm ground.',
  [['National Register of Historic Places: Old US 67, Alicia to Hoxie',NR+'03000397']],
  brick='no',stars=3),

N('black-rock-old-main-street','Black Rock old Main Street','Black Rock','ar','town','standing',36.10750,-91.09700,'site','public','walk','','',
  'A river and railroad boomtown after the line came through in 1882, with about ten sawmills by 1890 and what was reported to be the first pearl button factory in the South, cutting buttons from river mussel shells. A fire in 1912 burned a part of town called Rat Row.',
  'What is left of the business street: old store buildings of rough fieldstone and brick along West Main Street, some empty or overgrown.',
  '',
  'Public street; the buildings are private.',
  [['Encyclopedia of Arkansas: Black Rock',EOA+'black-rock-lawrence-county-6076/']],
  brick='some',bcol='red',stars=3),
]

PIN_NOTES={
 'powhatan-jail':'On the square hipped-roof stone building, matched to the park brochure map and the marker positions on the July 2025 aerial.',
 'powhatan-methodist-church':'On the gable-roofed church northwest of the jail. The National Register position is off; the building was matched by its bell and window plan.',
 'powhatan-male-female-academy':'On the school building west of Highway 25, placed from the park brochure map and the July 2025 aerial.',
 'ficklin-imboden-log-house':'On the two wood-shingled roofs, beside the marker position.',
 'powhatan-telephone-exchange':'On the small brick building beside the marker position.',
 'powhatan-swinging-bridge':'On the concrete pillars seen on the river bank on the July 2025 aerial.',
 'portia-school':'On the school building in the park.',
 'portia-home-economics-ffa':'On the metal-roofed stone building northeast of the school.',
 'imboden-methodist-church-1922':'On the church on North Main Street, checked on the July 2025 aerial.',
 'hatcher-house-imboden':'On the house along US 62, checked on the July 2025 aerial.',
 'spring-river-bridge-imboden':'On the bridge deck over the river.',
 'walnut-ridge-downtown':'In the middle of the old business blocks by the tracks.',
 'walnut-ridge-depot':'On the depot beside the tracks.',
 'old-walnut-ridge-post-office':'On the brick corner building at West Main and Southwest Third.',
 'commandants-house-walnut-ridge':'On the house on McClellan Drive, seen on the July 2025 aerial.',
 'cache-river-truss-bridge':'On the old truss in the river beside the new highway bridge.',
 'clover-bend-school':'On the school campus along Highway 228.',
 'smithville-public-school':'On the school at the junction of Highways 115 and 117.',
 'old-us-67-alicia-hoxie':'At the Black Spice Ditch bridge, from the grid position on the National Register form (shifted to present-day map datum) and the 2023 aerial.',
 'black-rock-old-main-street':'On West Main Street among the old store buildings.',
}
