# Warren County, New York: places the Atlas did not yet have round Lake George, Glens Falls, Queensbury, Bolton and Lake Luzerne:
# the two Lake George wrecks open to divers (the 1758 radeau Land Tortoise and the 1906 launch Forward), Bloody Pond and the
# Ephraim Williams monument from the 1755 battle, the head of the Glens Falls Feeder Canal at the feeder dam, the Joubert and
# White buckboard works, St. Mary's Academy by Ralph Adams Cram, the Home for Aged Women, Edward Eggleston's Owl's Nest,
# Earl Woodward's stone house among his dude-ranch lakes, the Church of St. Sacrement and the Gates Homestead at Bolton.
# Read from Wikipedia, the National Register records and the Woodward Hall form, the Historical Marker Database, the Town of
# Queensbury's pages, the American Canal Society's feeder sheet, the Feeder Canal Alliance, the Episcopal Diocese of Albany,
# Warren County's Bolton markers map and the History News Network.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'warren_jvgx','label':'Warren County, New York','added':'2026-12-17 19:12'}

PLACES=[
N('land-tortoise-radeau-lake-george','Land Tortoise, the sunken radeau of 1758','Lake George','adk','fort','water',43.4402,-73.6927,'area','boat','boat','forts','1758',
  'A radeau, a seven-sided gun raft with no keel, built for the British in 1758 by provincial troops under Captain Samuel Cobb of Falmouth (now Portland, Maine), to win back Lake George after Fort William Henry fell in 1757. She was built in just over a month, tried out ("rowed well with 26 oars") and two days later sunk on purpose with ballast, to be raised in the spring of 1759; she lay too deep to recover, and a new radeau was built instead. Divers found her in 1990. Wikipedia calls her the oldest intact warship in North America and the only surviving ship of her kind; the site is a National Historic Landmark (1998) and a state underwater preserve.',
  look='The hull lies about 105 feet down in the southern basin of the lake, about 2 miles north of Lake George Beach: about 50 feet long, seven-sided, 16 to 18 feet wide, with seven gun ports. Only divers with advanced skills can reach it. On land, the official National Historic Landmark plaque stands at the corner of Beach Road and Fort George Road at the south end of the lake.',
  hook='A warship built in a month and sunk on purpose two days later, still lying where her builders left her.',
  accn='A New York State underwater preserve in Lake George, managed by the Department of Environmental Conservation; Wikipedia, citing the department, says it is open to divers with advanced skills. The department\'s preserve and diving-guideline pages could not be read here, so registration, mooring and season rules are not checked: read them before diving. The pin is only the area Wikipedia gives, not the wreck. Nothing may be taken from a preserve wreck.',
  links=[W('Land Tortoise'), NR('95000819','Land Tortoise (radeau) Shipwreck Site'), ['NYS DEC: Submerged Heritage Preserves','https://dec.ny.gov/places-to-go/submerged-heritage-preserves-program']],
  conf=None, th=None, thn=None, brick='no', hours='',
  builder='Samuel Cobb', archw='National Register record (architect Cobb, Samuel) and Wikipedia: built by provincial forces under Captain Samuel Cobb'),

N('forward-shipwreck-lake-george','Forward, the sunken motor launch of 1906','Lake George','adk','curio','water',43.45842,-73.67117,'area','boat','boat','','1906',
  'A 45-foot motor launch built in 1906 by the Gas Engine & Power Co. and Charles L. Seabury & Co. of Morris Heights in New York City, one of the first gasoline-powered boats on Lake George, for W. K. Bixby of Bolton Landing and St. Louis, an industrialist. Divers first found her in the 1970s and the group Bateaux Below relocated her in 1989. She was listed on the National Register in 2008 and is one of the lake\'s Submerged Heritage Preserves.',
  look='The launch lies in about 40 feet of water about four miles north of the south end of the lake (Wikipedia: about three and a half miles north of the village). Only divers can see it.',
  accn='A New York State underwater preserve in Lake George (History News Network, January 2009). The Department of Environmental Conservation\'s own preserve pages could not be read here, so diving rules and season are not checked. The pin is Wikipedia\'s point, not a mooring.',
  links=[W('Forward shipwreck site'), ['History News Network: sunken motor boat listed on the National Register (2009)','https://www.historynewsnetwork.org/article/60916']],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Gas Engine & Power Co.; Charles L. Seabury & Co.', archw='Wikipedia, Forward shipwreck site: built in 1906 by Gas Engine & Power Co. and Charles L. Seabury & Co., Consolidated'),

N('bloody-pond-lake-george','Bloody Pond','Lake George','adk','curio','marker',43.39038,-73.70401,'site','public','drive','forts','1755',
  'On September 8, 1755, after the "Bloody Morning Scout" and the fight at the British camp that made up the Battle of Lake George, about 200 New York and New Hampshire men under Captains McGinnis and Folsom fell on some 300 Canadians and Indians resting by this pond and nearly destroyed them; Wikipedia says the bodies were thrown into the pool, which still bears the name. The state marker of 1906 adds that Robert Rogers, later of the Rangers, made his first appearance as a soldier here, and that on October 11, 1780 Major Christopher Carleton\'s raiders beat Captain John Sill\'s detachment from Fort George nearby, which led to that fort\'s surrender.',
  look='A small pond beside US 9 between Glens Falls and Lake George village, with the New York State Historical Association\'s 1906 marker and other signs beside it, the pond a few yards beyond.',
  hook='A roadside pond named for the bodies rolled into it in 1755.',
  accn='Beside US 9 (Lake George-Glens Falls Road), about a mile north of the Ephraim Williams monument. HMdb puts the marker at the US 9 and County Route 149 corner; its own coordinate is about a mile north of that corner, at the pond. Look from the roadside; traffic is fast here.',
  links=[W('Battle of Lake George'), ['HMdb: Bloody Pond','https://www.hmdb.org/m.asp?m=17376']],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('ephraim-williams-monument-queensbury','Colonel Ephraim Williams monument','Queensbury','adk','curio','standing',43.37520,-73.70030,'site','view','drive','forts','1755',
  'Colonel Ephraim Williams, Jr. of Massachusetts led the column of New England soldiers and Mohawk allies that was ambushed here on the morning of September 8, 1755, the "Bloody Morning Scout" that opened the Battle of Lake George; he was shot while standing on a rock to watch, and was buried on this spot. His will, written at Albany shortly before, founded the free school that became Williams College in 1793. A nephew took his skull in 1834, alumni later marked the spot with a rock, and in 1920 the college moved his remains to its Thompson Memorial Chapel.',
  look='A stone monument in a two-acre memorial plot beside US 9, inscribed to the memory of Col. Ephraim Williams, killed near the spot in the battle of September 8, 1755, aged 42; HMdb says it is a recent replacement and the original is now at Williams College. The Williams Society of Alumni\'s marker stands beside it.',
  hook='The founder of Williams College, buried by the road where he fell.',
  accn='A two-acre memorial plot on US 9 about a third of a mile north of NY 149 (the Town of Queensbury\'s page; HMdb says about half a mile); the pages read do not say who owns it, so look from the roadside. HMdb puts the monument on one side of the road and the alumni marker on the other. A small lot mapped about 160 m north on US 9 may serve; Bloody Pond is about a mile north.',
  links=[['Town of Queensbury: Ephraim Williams monument','https://www.queensburyny.gov/location/ephraim-williams-monument/'], ['HMdb: Col. Williams monument','https://www.hmdb.org/m.asp?m=17330'], ['HMdb: Colonel Ephraim Williams, Jr.','https://www.hmdb.org/m.asp?m=17329'], W('Battle of Lake George')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('feeder-canal-head-queensbury','Head of the Glens Falls Feeder Canal and the Feeder Dam','Queensbury','wash','canal','standing',43.29242,-73.66514,'site','public','walk','canal','1824',
  'In 1824 a new dam was built across the Hudson above Glens Falls and digging began on a 7-mile feeder to carry its water east to the summit of the Champlain Canal, after a flood broke the first feeder dam at Fort Edward. The feeder was widened and deepened for boats in 1832, with thirteen masonry locks east of Sandy Hill (Hudson Falls), and carried boats until 1928. Early in the 1900s the Feeder Dam in Queensbury was upgraded to keep the water coming, and it still feeds the Champlain Canal and the Finch paper mill; the canal is state-owned and was listed on the National Register in 1985.',
  look='The west end of the feeder at a small park on Haviland Avenue, where the canal leaves the Hudson by the Feeder Dam; the American Canal Society\'s sheet says only one wall of Lock 14 remains near the dam. From here the towpath trail runs 7 miles east through Glens Falls to the old Champlain Canal in Fort Edward, and the summit level can be paddled about five miles to Martindale Avenue in Hudson Falls.',
  hook='Where the Hudson is still let into an 1820s canal.',
  accn='Feeder Canal Park, 82 Haviland Avenue, Queensbury: a 5-acre park the Town of Queensbury keeps under an agreement with Erie Boulevard Hydropower and the Feeder Canal Alliance, for walking, cycling, picnics and kayaking. The town\'s page gives the season and hours; it does not mention parking. The dam itself belongs to the hydro company: keep off it.',
  hours='April to November, daylight hours',
  links=[W('Glens Falls Feeder Canal'), NR('85003401','Glens Falls Feeder Canal'), ['Town of Queensbury: Feeder Canal Park','https://recreation.queensburyny.gov/parks/feeder-canal/'], ['American Canal Society: Glens Falls Feeder','https://americancanalsociety.org/wp-content/uploads/2019/08/Glens-Falls-Feeder.pdf'], ['Feeder Canal Alliance: Discover the Past','https://feedercanal.org/?p=3038']],
  conf=None, th=None, thn=None, brick='?',
  arch='James Walker', archw='National Register record for the Glens Falls Feeder Canal (architect Walker, James)'),

N('joubert-white-building-glens-falls','Joubert and White Building (the buckboard works)','Glens Falls','wash','industry','standing',43.30958,-73.64036,'site','view','drive','','1864–1916',
  'Edward Joubert and J. Huyler White borrowed $50, formed a partnership in 1864 and from 1865 made high-grade buckboards here at Warren and Jay Streets. Joubert patented in 1880 a way of hanging the seat on two bowed steel springs, which made their buckboards a far softer ride, and they sold for $500 to $800 or more to buyers that Wikipedia says included Vanderbilt, Astor, J. P. Morgan, Louis Tiffany, Carnegie and Rockefeller. Joubert died in 1890; White, the "Buckboard King", sold by catalog until his death in 1916, when the firm closed. From 1910 the Empire Automobile Company stored and repaired the cars of resort travellers here, then car dealers, a plumbing wholesaler and others followed, and in 2011 it was renovated as shops and flats, Warren Street Square.',
  look='A three-story, flat-roofed brick factory on a cut limestone foundation at the corner of Warren and Jay Streets, now flats and shops. Interior not open.',
  hook='Where the Gilded Age bought its buckboards.',
  accn='Private flats and shops (Warren Street Square) at 77-79 Warren Street; look from the sidewalk. The Register list\'s point for it is about a kilometre east of the building.',
  links=[W('Joubert and White Building'), NR('84003360','Joubert and White Building')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('st-marys-academy-glens-falls','St. Mary\'s Academy (St. Mary\'s-St. Alphonsus School)','Glens Falls','wash','civic','standing',43.31041,-73.64242,'exact','view','drive','','1930',
  'The parochial school of St. Mary\'s parish, the oldest in the area, whose main building dates from 1930 to designs that the National Register record credits to Ralph Adams Cram, the Boston Gothic Revival architect, with Earl T. Fratus. It once taught through high school; as St. Mary\'s-St. Alphonsus Regional Catholic School it now teaches kindergarten to eighth grade. It was listed on the Register in 1984.',
  look='The 1930 school on Church Street. Wikipedia says it has a Great Hall with a two-story stained glass window and a small chapel; it is a working school, so the inside is not open to visitors.',
  accn='A working private Catholic school at 10-12 Church Street; look from the street, and not at drop-off times. The Register list\'s point for it is about a kilometre east of the building.',
  links=[W('St. Mary\'s – St. Alphonsus Regional Catholic School'), NR('84003400','St. Mary\'s Academy')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Ralph Adams Cram; Earl T. Fratus', archw='National Register record (architects Cram, Ralph Adams and Fratus, Earl T.)'),

N('home-for-aged-women-glens-falls','Glens Falls Home for Aged Women','Glens Falls','wash','inst','standing',43.31127,-73.63270,'exact','view','drive','','1903',
  'A home for elderly women built in 1903: a large T-shaped brick building of two and a half stories under a gambrel roof, in the Colonial Revival style. It was listed on the National Register in 1984. Wikipedia says Rocco Andrew Musumeci, Sr. bought it in 2004 as a summer home for his family, and that after ten years it became a home for people in need and with disabilities.',
  look='The central entrance pavilion with its own gambrel-roofed cross gable and a semicircular entrance porch. A private residence; interior not checked.',
  accn='Private, at 178-186 Warren Street; look from the sidewalk. The Register list\'s point for it is about a kilometre east, on another block; the pin is the street address.',
  links=[W('Glens Falls Home for Aged Women'), NR('84003340','Glens Falls Home for Aged Women')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('owls-nest-lake-george','Owl\'s Nest (Edward Eggleston\'s house)','Lake George','adk','landmark','standing',43.443611,-73.655278,'area','view','drive','','1881–1902',
  'The summer place of Edward Eggleston, an early American realist writer, at Joshua\'s Rock on the east shore of Lake George; it later became his home all year, and he died there on September 3, 1902, aged 64. The National Register gives 1881 and 1902 as its years, and its 1971 photographs date his house to about 1885 and 1890. It was declared a National Historic Landmark in 1971.',
  look='Nothing read describes it as it is today; the Register\'s photographs of 1971 show the house in woods above the lake. Not open to visitors, as far as any source read says.',
  accn='Off NY 9L near Joshua\'s Rock; a private estate as far as the sources read show. Look only from the road or the lake. The pin is the Register list\'s point and is not checked against the house.',
  links=[W('Edward Eggleston'), NR('71000565','Owl\'s Nest')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('woodward-hall-lake-luzerne','Woodward Hall (Earl Woodward\'s house)','Lake Luzerne','adk','landmark','standing',43.36886,-73.79250,'site','view','drive','','1931–1932',
  'Earl Woodward (1891-1956) brought the western dude ranch to the Adirondacks: between 1928 and 1930 he made Northwoods, a holiday-home development round two man-made lakes with the Northwoods Dude Ranch at its heart, and the idea spread through the Lake George region within a decade. In 1931-32 he built this stone house on a little hill running out into his Lake Forest, designed by Eugene LaViolette with stonework by Harold Ogburn, one of his own masons, and lived here from 1932 until his death. It was listed on the Register in 2014.',
  look='A two-story house of fieldstone under a slate roof, five bays wide, part English stone manor and part Colonial Revival, with the original stone gate and wall along the drive from Route 9N. The Register form says the living room keeps its big stone fireplace, chestnut beams and wood panelling; it is a private home. Lake Vanare, Lake Forest and Lake Allure, the old Northwoods and Hidden Valley ranch grounds and the Painted Pony rodeo are round about.',
  hook='The stone house of the man who put cowboys in the Adirondacks.',
  accn='A private house at 1312 Lake Avenue (NY 9N); look at the stone gate from the road and do not drive in. The pin is the street address.',
  links=[NR('14000206','Woodward Hall'), ['National Register form: Woodward Hall','https://npgallery.nps.gov/GetAsset/ed665fbc-34f9-4375-8d53-1a3c3fee204b']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Eugene LaViolette', builder='Harold Ogburn', archw='National Register form: Eugene LaViolette (architect/engineer), Harold Ogburn (stonemason)'),

N('church-of-saint-sacrement-bolton-landing','Church of St. Sacrement (Episcopal)','Bolton Landing','adk','worship','standing',43.55294,-73.65709,'site','view','drive','','1869',
  'An Episcopal church of the Diocese of Albany, consecrated in 1869 and built on a stone ledge above Lake George; the parish marked 150 years in July 2017. It was added to the National Register in 2025. The Saint Sacrament Memorial Gardens, its burial ground, are beside it.',
  look='The church on its ledge above the lake on Lake Shore Drive; Warren County\'s marker map says the memorial gardens\' sign can be seen from the church parking lot. Interior not checked.',
  accn='An active parish at 4879 Lake Shore Drive (NY 9N), Bolton Landing. The diocese\'s page gives no service times; it names the parish\'s telephone and Facebook page.',
  links=[['Episcopal Diocese of Albany: St. Sacrement, Bolton Landing','https://albanyepiscopaldiocese.org/st-sacrement-bolton-landing-ny/'], ['Warren County: Bolton cemeteries and historic markers','https://public.warrencountyny.gov/gis/gishub/HistoryMaps/BoltonCemeteriesANDHistoricMarkers.pdf']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('gates-homestead-bolton','Gates Homestead','Bolton','adk','landmark','standing',43.53778,-73.66759,'site','view','drive','','1830–1880',
  'A farmstead of a main house, an ice house, a carpenter shop and two barns, all but the east barn built between about 1830 and 1880 and moved to this spot in 1919. The house, of about 1830, is a two-and-a-half-story post-and-beam house in a late Federal to early Greek Revival style. It was listed on the National Register in 2010.',
  look='The five-by-two-bay house with its outbuildings, from Lake Shore Drive. Private; interior not checked.',
  accn='Private, at 4617 Lake Shore Drive (NY 9N), Bolton; look from the road.',
  links=[W('Gates Homestead'), NR('10000229','Gates Homestead')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'land-tortoise-radeau-lake-george':'Wikipedia\'s coordinate for the wreck, in open water of the southern basin; the National Register keeps the site\'s address restricted, so this is only the area.',
 'forward-shipwreck-lake-george':'Wikipedia\'s coordinate for the wreck site, in open water; only the area.',
 'bloody-pond-lake-george':'HMdb\'s coordinate for the 1906 marker (43 23.4 N, 73 42.25 W) fell on US 9 beside the pond; moved about 45 m onto the pond\'s southwest edge, which the aerial shows plainly.',
 'ephraim-williams-monument-queensbury':'HMdb\'s coordinate for the monument (43 22.51 N, 73 42.007 W) fell on the US 9 roadway; moved 15 m west off the roadway; HMdb puts the monument and the alumni marker on opposite sides of US 9, so which side the plot is on is not settled from the aerial.',
 'feeder-canal-head-queensbury':'Street address of Feeder Canal Park, 82 Haviland Avenue (ArcGIS geocoder); it falls on the park\'s mapped parking lot, with the Feeder Dam about 150 m southwest on the aerial.',
 'joubert-white-building-glens-falls':'OpenStreetMap\'s point for the building tagged Joubert and White Building, 77-79 Warren Street; on the aerial it falls on a parking lot beside a long dark-roofed block, so prec site. The Register list point is about 1 km east.',
 'st-marys-academy-glens-falls':'OpenStreetMap\'s school at 10-12 Church Street, on a large building on the aerial; the Register list point is about 1 km east.',
 'home-for-aged-women-glens-falls':'ArcGIS geocode of 178 Warren Street; the aerial shows a large T-shaped building with a curved drive at the pin. The Register list point is about 1 km east.',
 'owls-nest-lake-george':'The Register list\'s point off NY 9L; the aerial shows an open field with houses about 100 m east, and which is Owl\'s Nest cannot be told, so prec area.',
 'woodward-hall-lake-luzerne':'ArcGIS geocode of 1312 Lake Avenue, Lake Luzerne; the aerial shows a house on a wooded knoll running into a lake south of the road, as the Register form describes.',
 'church-of-saint-sacrement-bolton-landing':'ArcGIS geocode of 4879 Lake Shore Drive, Bolton Landing; the aerial shows a building with a parking lot beside the road at the pin; the Register list point agrees.',
 'gates-homestead-bolton':'ArcGIS geocode of 4617 Lake Shore Drive, Bolton; the aerial shows a house with outbuildings at the pin, and the Register list point agrees.',
}
