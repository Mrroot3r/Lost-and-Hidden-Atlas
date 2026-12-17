# Clinton County, New York: National Register listings the Atlas did not yet have. In Plattsburgh: The Point, Brinkerhoff
# Street and Court Street districts, the Platt homestead (a British headquarters in 1814), the Bailey stone house, the
# Hartwell house, D'Youville Academy and the Vilas Home. Elsewhere: the 1827 Turner grist mill at Schuyler Falls, the 1833
# sandstone church at Peru, the Lyon Street School, the Mooers Junction station, the Mooers Riverside Cemetery, the Mooers
# border station and the two Ausable River truss bridges.
# Read from Wikipedia, the National Register records, the 1982 Plattsburgh City Multiple Resource Area nomination, the
# Register forms for the Mooers Riverside Cemetery, the Hamlet of Schuyler Falls and Mooers Junction (the last two in the
# state's own copies), the Historical Marker Database, the Peru Gazette, the Clinton County Historical Association, WAMC
# and the Governor's office.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
MRA = ['Plattsburgh City Multiple Resource Area nomination (1982)', 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000582_text']

BATCH={'key':'clinton_ahcp','label':'Clinton County, New York','added':'2026-12-17 19:39'}

PLACES=[
N('turner-grist-mill-schuyler-falls','Turner Grist Mill and the hamlet of Schuyler Falls','Schuyler Falls','adk','industry','standing',44.62873,-73.55819,'site','view','drive','','1827',
  "Hiram H. Everest built a three-and-a-half-story grist mill of local stone on the Salmon River here in 1827; Chauncey Turner bought it in 1855, and the Register form calls it the only grist mill left standing in Clinton County. The form says it ran until 1933, while the town's 1991 marker says the Turners ran it from the 1850s to the 1940s and still owned it then. Around it stands a small hamlet of brick and frame houses of the 1830s to 1850s, among them N. B. Flanders's brick Gothic Revival house and the house of Joseph LaDue, whom the form calls the founder of Dawson City in the Yukon; the hamlet was listed on the National Register in 2025.",
  look="The stone mill on Felton Road (County Route 40) just west of NY 22B, with a brick store and house beside it. The mill's dam and penstock were washed out in the 20th century; the form says the dam collapsed in 1951. Along Felton Road: the J. D. Everest homestead (1839, given a Second Empire roof about 1880), the brick Flanders house at 444, the Keets harness shop and livery (about 1869) at 456, and Greek Revival houses at 425 and 429. Interior of the mill not checked.",
  hook="The last grist mill standing in Clinton County, and the home of the man who founded Dawson City.",
  accn="Private property; the town's marker for the mill stands beside Felton Road. Look from the road shoulder and do not go onto the mill grounds or the riverbank.",
  links=[['Hamlet of Schuyler Falls Historic District (state copy of the Register form)','https://parks.ny.gov/sites/default/files/2025-11/Hamlet%20of%20Schuyler%20Falls%2C%20Schuyler%20Falls%2C%20Clinton%20Co..pdf'],['Historical Marker Database: 1827 Grist Mill','https://www.hmdb.org/m.asp?m=194627']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Hiram H. Everest', archw='Register form for the Hamlet of Schuyler Falls: the mill was built by Hiram H. Everest in 1827; the town marker says "Built by Hiram Everest"'),

N('point-historic-district-plattsburgh','The Point Historic District','Plattsburgh','adk','town','standing',44.69577,-73.44718,'area','public','walk','','1797–1880',
  "The Point is the ground between the mouth of the Saranac River and Lake Champlain, settled in the first decade of the 1800s; it holds the oldest group of houses left in Plattsburgh. In the Battle of Plattsburgh in 1814 the house at 3 Peru Street was General Alexander Macomb's headquarters, and the 1982 Register nomination says a British cannonball is still lodged in its south wall. From about 1830 to 1880 the lumber and shipping families built large brick and stone houses along Macomb Street. The district of 38 buildings was listed in 1982.",
  look="Federal brick houses on Peru Street (one with a rear wing the form dates to 1797) and on Bridge Street, then Macomb Street's mansions: a stone Greek Revival house at 28, a Greek Revival house turned Italianate villa with a slate mansard, towers and a stone library wing, a brick Second Empire house with a tower, and a Gothic brick carriage house with a patterned slate roof at 11 Hamilton Street. Private houses: seen from the street.",
  hook="A British cannonball still in the wall of the general's headquarters.",
  accn="Public city streets of the City of Plattsburgh, lined with private houses, bounded by Jay, Hamilton, Peru and Bridge streets east of the Saranac River. Walk on the sidewalks and look from there; street parking.",
  links=[NR('82001110','The Point Historic District'), MRA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('platt-homestead-plattsburgh','Charles C. Platt Homestead','Plattsburgh','adk','landmark','standing',44.70850,-73.46074,'site','view','drive','','c. 1802',
  "A Federal farmhouse built about 1802; the Register record names Charles C. Platt as its builder. In September 1814 it was the headquarters of the British Major-General Sir Thomas Brisbane during the Battle of Plattsburgh. Listed on the National Register in 1982.",
  look="A two-story rectangular house on a stone foundation, with a one-story gabled rear wing and a board-and-batten wing behind that, at 96-98 Boynton Avenue. Interior not checked.",
  hook="The house where a British general planned the Battle of Plattsburgh.",
  accn="A private house on Boynton Avenue; look from the street.",
  links=[W('Charles C. Platt Homestead'), NR('82001109','Charles C. Platt Homestead'), MRA],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Charles C. Platt', archw='National Register record (architect or builder: Platt, Charles C.)'),

N('peru-community-church','Peru Community Church (Peru Congregational Church)','Peru','adk','worship','standing',44.57849,-73.52811,'exact','view','drive','','1833',
  "A sandstone church built in 1833 in the Gothic Revival style, also known as the Peru Congregational Church. A two-story social hall was added in 1949. It was listed on the National Register in 2001 and is still a working church.",
  look="A rectangular sandstone church with a gable roof and a center entrance tower with pointed-arch openings, a belfry and a wooden steeple, at 12 Elm Street; the later social hall stands alongside. Interior not checked.",
  hook="A sandstone Gothic church of 1833 in the middle of Peru.",
  accn="An active church at 12 Elm Street (its office is in the fellowship hall at 13 Elm Street); no page giving service times was read. Seen from the street.",
  links=[W('Peru Community Church'), NR('01000054','Peru Community Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('mooers-junction-station','Mooers Junction station and freight house','Mooers','adk','rail','standing',44.96749,-73.58406,'exact','view','drive','stations','c. 1852',
  "Mooers Junction is where the Northern New York Railroad (east to west) crossed the Plattsburgh and Montreal (north to south), what the 2025 Register form calls a rare four-directional interchange. The wooden station and the freight house both date from about 1852; the form calls the station the oldest and least changed of the 13 buildings left from the two railroads, and says the Northern New York is said to have built the first refrigerator car on an American railroad, in 1851, to carry butter. The Delaware and Hudson line through the junction shut in 1923 and the junction closed in 1961; the tracks are gone. A Delaware and Hudson caboose of 1916, restored in 1983, stands with them.",
  look="A one-story board-and-batten depot about 85 by 28 feet on a dry-laid stone foundation, with Italianate brackets and its west wall set about twenty degrees off square to follow the old track; the freight house on concrete piers with a loading platform under its canopy; a coal shed of about 1890 and the restored D&H caboose. The railroad grades can still be seen. Interior not checked.",
  hook="A depot built crooked to fit the tracks, at a junction that ran in four directions.",
  accn="Privately owned (the Clinton County Historical Association names the owner as Chris Trombley, who has given tours with it); at 103 and 109 Maple Street at Depot Street. Look from the street; no regular open hours were found.",
  links=[['Mooers Junction Historic District (state copy of the Register form)','https://parks.ny.gov/sites/default/files/2026-09/SRB_Sept2026_MooersJunctionHistoricDistrict.pdf'],['Clinton County Historical Association: Mooers train station tour','https://www.clintoncountyhistorical.org/event/mooers-train-station-history-presentation-and-tour']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('dyouville-academy-plattsburgh',"D'Youville Academy",'Plattsburgh','adk','civic','standing',44.69932,-73.45787,'exact','view','drive','','c. 1878',
  "A school and convent built about 1878 for the Grey Nuns, the order founded by Saint Marguerite d'Youville, beside St. Peter's (St. Pierre), the French Canadian Catholic church of 1865. The 1982 Register nomination calls it an unusual Quebec-style Second Empire building, a manner it says is seldom found outside Quebec. The academy was later folded into Seton Catholic Central High School, and the building is now apartments.",
  look="A two-and-a-half-story cross-shaped brick building on a raised stone foundation, with a rounded two-story bay on the front, a mansard roof and a five-gabled dormer, at 100 Cornelia Street next to St. Peter's Church and rectory. Apartments: interior not open.",
  hook="A piece of Quebec on Cornelia Street.",
  accn="Private apartments at 100 Cornelia Street; look from the sidewalk.",
  links=[W("D'Youville Academy"), NR('82001103',"D'Youville Academy"), MRA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('vilas-home-plattsburgh','S. F. Vilas Home for Aged and Infirmed Ladies','Plattsburgh','adk','inst','standing',44.69898,-73.46716,'exact','view','drive','','1889–1890',
  "Built in 1889 and 1890 as a 44-bed home for elderly women, to the design of the architect Marcus F. Cummings, in the Queen Anne style. It is still the Vilas Home: by 2026 its owners had renovated the original building and added a large wing, making a 109-room assisted-living and memory-care home.",
  look="A three-story brick building with truncated hipped roofs, cross-gabled wings, corbelled chimneys and bands of coloured brick, at the corner of Beekman and Cornelia streets, now joined to a new wing. Interior not checked.",
  hook="An 1889 ladies' home still doing the same job.",
  accn="A working senior-care home at Beekman and Cornelia streets; look from the street and do not go in uninvited.",
  links=[W('S. F. Vilas Home for Aged & Infirmed Ladies'), NR('82001113','S. F. Vilas Home'), MRA, ['WAMC: A tour of the expanded Vilas Home (2026)','https://www.wamc.org/news/2026-03-25/a-tour-of-the-expanded-vilas-home-senior-living-facility-in-plattsburgh']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Marcus F. Cummings', archw='National Register record (architect Cummings, Marcus Frederick); the 1982 nomination gives "architect Frederick Cummings"'),

N('william-bailey-house-plattsburgh','William Bailey House','Plattsburgh','adk','landmark','standing',44.70072,-73.46484,'exact','view','drive','','c. 1825',
  "A stone farmhouse built about 1825, of what the 1982 nomination calls substantial proportions for its kind, in the late Federal and Greek Revival manner. It was listed on the National Register in 1982.",
  look="A one-and-a-half-story, five-bay stone house with brick chimneys at each end of its gable roof, oversized eyebrow windows under the eaves and a one-story side wing, at 176 Cornelia Street. Private: interior not checked.",
  hook="A stone farmhouse of the 1820s left standing in town.",
  accn="A private house at 176 Cornelia Street; look from the street.",
  links=[W('William Bailey House'), NR('82001098','William Bailey House'), MRA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('hartwell-house-plattsburgh','Hartwell House and its carriage house and cottage','Plattsburgh','adk','landmark','standing',44.69635,-73.45897,'exact','view','drive','','c. 1870–1885',
  "A Second Empire house of about 1870 that the 1982 nomination calls magnificent, kept with its groundskeeper's cottage and carriage house. The Register record names it for W. W. Hartwell, while the nomination's text calls him William H. Hartwell. It was listed in 1982.",
  look="The house at 77 Brinkerhoff Street with its two outbuildings. Private: interior not checked.",
  hook="A Second Empire house that kept its outbuildings.",
  accn="A private house at 77 Brinkerhoff Street; look from the street.",
  links=[NR('82001105','W. W. Hartwell House and Dependencies'), MRA],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('brinkerhoff-street-historic-district-plattsburgh','Brinkerhoff Street Historic District','Plattsburgh','adk','town','standing',44.69707,-73.45673,'site','public','walk','','1845–1900',
  "One block of 13 houses built between 1845 and 1900 by Plattsburgh's merchants, manufacturers and professional men, between Oak and North Catherine streets just west of downtown. The 1982 nomination calls it the best surviving middle-class street of its time in the city. It was listed on the National Register in 1982.",
  look="Brick and frame houses close to the street: a brick late Greek Revival house of 1845 at 56, a pair of one-and-a-half-story houses with decorative slate mansard roofs at 65 and 67 (1877), the brick Queen Anne house with a round corner tower at 62, and at 59 a frame house of 1889 dense with Eastlake ornament, which the form says kept its Victorian colours. Private houses: seen from the street.",
  hook="A whole block of 19th-century Plattsburgh in one walk.",
  accn="A public city street of the City of Plattsburgh, lined with private houses; walk on the sidewalk and look from there. The First Presbyterian Church and the Strand Theatre are at the east end of the street.",
  links=[W('Brinkerhoff Street Historic District'), NR('82001099','Brinkerhoff Street Historic District'), MRA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('court-street-historic-district-plattsburgh','Court Street Historic District','Plattsburgh','adk','town','standing',44.69740,-73.45969,'site','public','walk','','1840–1920',
  "Four blocks of large houses that Plattsburgh's merchants, bankers and lawyers built along Court Street from about 1850 into the early 1900s, when the city was the legal and trading center of northern New York. The 1982 nomination counts 54 buildings, all but two contributing, and calls it the best-kept group from the city's richest era. Listed in 1983.",
  look="Mostly frame Queen Anne and Colonial Revival houses with towers, porches and porte-cocheres, among earlier brick Greek Revival and Italianate ones; the stone Greek Revival house at 70 Court Street, the Colonial Revival house at 89, and the ornate house at 15 Pleasant Street. Private houses: seen from the street.",
  hook="Plattsburgh's richest street of 1900.",
  accn="Public city streets of the City of Plattsburgh between Oak and Beekman streets, lined with private houses; walk on the sidewalks and look from there.",
  links=[W('Court Street Historic District (Plattsburgh, New York)'), NR('83001664','Court Street Historic District'), MRA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('mooers-riverside-cemetery','Mooers Riverside Cemetery','Mooers','adk','burial','standing',44.95938,-73.58661,'site','public','walk','cemeteries','c. 1804–',
  "The main burying ground of Mooers, a town named for Major General Benjamin Mooers, who commanded the New York militia at the Battle of Plattsburgh. The 2018 Register form says more than 1,000 people lie in its 3.3 acres, many of them New England settlers of the 1790s and early 1800s, among them John Shedden, at whose house the first town meeting was held in 1804. The oldest stone, Mary Tripp's of 1804, is older than the cemetery itself.",
  look="Rows of marble tablets with urns and willows, some cut in Chazy limestone, once called Champlain marble, so hard that their carving is barely more than etched; the form singles out Eliza Churchill's stone (1829) for it. Rusticated cast-stone gate piers stand on the north side, facing US 11.",
  hook="Gravestones cut in a limestone so hard the carvers could only scratch it.",
  accn="At US 11 and Mill Street in Mooers; the main gate is on the north side, set back from US 11. The Town of Mooers says on its own page that it has cared for its Old and New Riverside cemeteries since 2015 (which of the two the Register boundary matches was not settled), that the old carriage roads are now grassy walking paths, and that Old Riverside's last burial was in 2000. Visit in daylight and keep to the paths.",
  links=[NR('100002921','Mooers Riverside Cemetery'), ['Mooers Riverside Cemetery (Register form)','https://npgallery.nps.gov/GetAsset/a8120964-23bc-4024-9b3d-d35ecd4e16dc'], ['Town of Mooers: Cemeteries','https://mooersny.com/cemeteries']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('lyon-street-school-peru','Lyon Street School (Peru District School No. 4)','Peru','adk','civic','standing',44.60687,-73.45943,'exact','view','drive','','c. 1880–1938',
  "A one-room district school of about 1880 at Rock and Lyons roads that closed in the 1930s when the schools were centralized. Frederick Lyons bought it in 1939 and used it as a hay barn; his daughter and her husband sold it to the Town of Peru for a dollar in 2011, and the town historian had it listed on the National Register in 2013 and has been restoring it.",
  look="A 24-by-35-foot frame school with a front gable, overhanging eaves and an open hip-roofed belfry, with a new metal roof, new steps and its bell remounted. Not open as a museum.",
  hook="A one-room school that spent seventy years as a hay barn.",
  accn="Owned by the Town of Peru, at the corner of Rock Road and Lyons Road; look from the road.",
  links=[W('Lyon Street School'), NR('13000304','Lyon Street School'), ['Peru Gazette: Recalling Peru\'s Educational History','https://www.perugazette.com/?p=41869']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('dh-ausable-river-bridges-peru','Delaware and Hudson Railroad bridges over the Ausable River','Peru','adk','rail','standing',44.55564,-73.43418,'site','view','drive','','1913',
  "A pair of steel Warren truss railroad bridges that the American Bridge Company built for the Delaware and Hudson in 1913 to carry its line over the Ausable River between the towns of AuSable and Peru. The north bridge is 156 feet long and the south 173 feet. Listed on the National Register in 1999.",
  look="Two steel through trusses, 16 feet wide and 25 feet high, on the railroad northeast of Lakeside Road, across the river channels of the Ausable Marsh. Whether trains still cross them was not checked.",
  hook="Twin 1913 trusses on the Delaware and Hudson.",
  accn="The bridges stand in the state's Ausable Marsh Wildlife Management Area, by the federal public-land map; no road to them was seen on the aerial, so they are seen from the river by boat or from a distance. Who owns the line now was not checked. Never walk onto the tracks or the bridges.",
  links=[W('Delaware and Hudson Railroad Bridge (Clinton County, New York)'), NR('99001317','Delaware and Hudson Railroad Bridge')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='American Bridge Company', archw='Wikipedia: built by the American Bridge Company; the National Register record lists the company as architect'),

N('carpenters-flats-bridge-ausable','Carpenter\'s Flats Bridge','Peru','adk','landmark','standing',44.55889,-73.44872,'exact','public','drive','','1941',
  "A steel Warren truss bridge 255 feet long that the American Bridge Company built in 1941 to carry US 9 over the Ausable River. It was listed on the National Register in 1999. In 2023 the state kept the truss, repaired it and lifted it three and a half feet onto new concrete caps, in a $6.2 million rehabilitation that reopened the bridge on December 5, 2023.",
  look="A through truss 37 feet wide and 38 feet high, still carrying US 9, now sitting higher on its piers than it was built.",
  hook="A 1941 truss the state lifted three and a half feet rather than replace.",
  accn="A state highway bridge on US 9, rehabilitated by the state in 2023; seen by driving over it or from the road shoulders, with care, as there is traffic.",
  links=[W("Carpenter's Flats Bridge"), NR('99001321',"Carpenter's Flats Bridge"), ['Governor\'s office: Carpenter\'s Flats Bridge reopens (2023)','https://www.governor.ny.gov/news/governor-hochul-announces-reopening-carpenters-flats-bridge-over-ausable-river-clinton-county']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='American Bridge Company', archw='Wikipedia: built by the American Bridge Company in 1941; the National Register record lists the company as architect'),

N('mooers-border-station','Mooers border inspection station','Mooers','adk','civic','standing',45.00355,-73.60201,'area','view','drive','','1932',
  "One of seven US border inspection stations built along the New York-Canada line from 1931 to 1934 to curb bootlegging, and the last of them built; Wikipedia says it was constructed in 1932 and also that the crossing opened in 1935, so the year is not settled. Designed under Louis A. Simon of the Treasury's architecture office in a Colonial Revival style meant to suit upstate New York, with two houses for the inspectors beside it. Listed on the National Register in 2014 and still in use.",
  look="A one-and-a-half-story white-painted brick center block under a steep slate gable roof with shed dormers, flanked by clapboarded wings with slate hipped roofs, and the two inspectors' houses to the north-west and south-west, on Hemmingford Road (old NY 22) at the line.",
  hook="A Colonial Revival house built to stop the rum-runners.",
  accn="A working federal port of entry. Driving up to it means presenting yourself for inspection: look from the road south of it, and do not stop or turn in the inspection lanes.",
  links=[W('Mooers–Hemmingford Border Crossing'), NR('14000572','U.S. Inspection Station-Mooers, New York')],
  conf='mixed', th=None, thn=None, brick='no', bcol='painted', hours='',
  arch='Louis A. Simon', archw='Wikipedia, from the Register nomination: designed by Louis A. Simon, Superintending Architect of the Treasury'),
]

PIN_NOTES={
 'turner-grist-mill-schuyler-falls':'Address lookup of 459 Felton Road; the aerial shows the pin among trees beside a red-roofed building south of the Route 22B bend, and the mill itself was not picked out; the town marker is given 39 m south (44.62838, -73.55817).',
 'point-historic-district-plattsburgh':'Address lookup of 17 Macomb Street; the aerial shows it on a house in the blocks of the Point; it stands for the district as a whole.',
 'platt-homestead-plattsburgh':'Address lookup of 96 Boynton Avenue (street interpolation); the aerial shows it at the street edge among houses, so the house itself was not picked out.',
 'peru-community-church':'Address lookup of 12 Elm Street; the aerial shows it on a building on the south side of Elm Street.',
 'mooers-junction-station':'Address lookup of 103 Maple Street; the aerial shows it on a long low building west of Maple Street, the depot; the Register form gives 44.967862, -73.584591.',
 'dyouville-academy-plattsburgh':'Address lookup of 100 Cornelia Street; the aerial shows it on the large cross-shaped building at the corner.',
 'vilas-home-plattsburgh':'Address lookup of 61 Beekman Street; the aerial shows it on the large building with its new wing west of Beekman Street.',
 'william-bailey-house-plattsburgh':'Address lookup of 176 Cornelia Street; the aerial shows it on a house in its own lot.',
 'hartwell-house-plattsburgh':'Address lookup of 77 Brinkerhoff Street; the aerial shows it on a large house on the street corner lot.',
 'brinkerhoff-street-historic-district-plattsburgh':'Address lookup of 62 Brinkerhoff Street, in the middle of the block; the aerial shows houses close to the street.',
 'court-street-historic-district-plattsburgh':'Address lookup of 89 Court Street; the aerial shows it on a house beside a parking lot.',
 'mooers-riverside-cemetery':'OpenStreetMap cemetery area named Mooers Riverside Cemetery; the aerial shows grassy ground between US 11 and the Great Chazy River, where the stones are faint.',
 'lyon-street-school-peru':'Wikipedia coordinate; the aerial shows it on a small building at the corner of two roads among fields.',
 'dh-ausable-river-bridges-peru':'Moved 44 m east onto the truss the aerial shows crossing the river on the rail line; the second bridge is farther along the line and was not picked out.',
 'carpenters-flats-bridge-ausable':'Moved 36 m east from the Wikipedia coordinate onto the truss bridge the aerial shows carrying US 9 over the river.',
 'mooers-border-station':'The Wikipedia coordinate is on the border line itself, and a first move put the pin on the Canadian station north of it; moved about 100 m south onto the group of buildings with a paved lot on the west side of Hemmingford Road, which fits the description in the source of the US station and its two houses, but which building is the station was not settled.',
}
