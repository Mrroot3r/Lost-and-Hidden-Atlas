# Ulster County, New York, outside the city of Kingston: Saugerties (Opus 40, the lighthouse, the steamboat warehouses,
# the Loerzel beer hall, Trinity Church, the Wynkoop house), Rosendale and Rifton (All Saints' Chapel, Perrine's Bridge),
# High Falls (the lock tender's house on the D&H Canal), New Paltz (Huguenot Street, Mohonk Mountain House), Wawarsing
# and Ellenville (the Port Ben station, the post office), West Park (Slabsides), Esopus (Esopus Meadows Lighthouse) and
# the Reformed Church of Shawangunk. Read from Wikipedia, the National Register records and the steamboat warehouses'
# nomination form, and the pages of the Saugerties Lighthouse Conservancy, Opus 40, Historic Huguenot Street, Mohonk
# Mountain House, the Rosendale Library, the New York State Covered Bridge Society, Scenic Hudson, the Reformed Church of
# Shawangunk and the Village of Saugerties.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'ulst_tjtz','label':'Ulster County, New York','added':'2026-12-17 17:23'}

PLACES=[
N('opus-40-saugerties','Opus 40 (Harvey Fite\'s bluestone quarry sculpture)','Saugerties','cat','landmark','standing',42.05156,-74.03217,'site','open','walk','','1939–1976',
  'Harvey Fite, who taught sculpture and theater at Bard College, bought a worked-out bluestone quarry in 1938 to use as a source of stone. After a season restoring Maya ruins in Honduras he began building terraces, ramps and walkways out of the quarrymen\'s leftover rubble, by hand and with the quarrymen\'s own kind of tools, to set off his carved statues. In 1964 he raised a 9.5-ton bluestone pillar from a nearby streambed at the centre, decided the stonework itself was the sculpture, and moved the statues out. He died in a fall while working on it in 1976, in its 38th year; his widow opened it to the public the next year.',
  look='About 6.5 acres of dry-laid bluestone ramps, pedestals, pools and platforms filling the old quarry, with the monolith at the centre, and Fite\'s Quarryman\'s Museum of quarrying tools and finds on the grounds. Some areas were left unfinished the day he died.',
  hook='One man, forty years, an abandoned quarry and no mortar.',
  accn='Run by the nonprofit Opus 40, 356 George Sickle Road, Saugerties; check in at the main parking lot (ADA visitors at the gift shop in the museum building). Opus 40\'s visit page (read December 2026) said it was closed for the season until 2027; in 2026 it was open 10 a.m. to 5 p.m., last entry 4 p.m., Thursday to Monday until late September, then fewer days into early November. Admission $20 (less for county residents, seniors, students, children); buy online, as sales close at capacity. Walk carefully on the stonework; no running, jumping or climbing, no moving or marking stones, no strollers, and only service dogs.',
  links=[W('Opus 40'), NR('01000238','Opus 40'), ['Opus 40: visit','https://www.opus40.org/visit']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='2026: 10 a.m. to 5 p.m., Thursday to Monday until September 28, Friday to Monday until October 12, weekends until November 7; closed for winter',
  arch='Harvey Fite', archw='National Register record (architect Harvey Fite, built 1939 to 1976), as Wikipedia\'s infobox gives it; Wikipedia says Fite did all the work by hand',
  was='lm-opus-40'),

N('saugerties-lighthouse','Saugerties Lighthouse','Saugerties','cat','light','standing',42.07209,-73.92968,'exact','open','walk','','1869',
  'A light at the mouth of Esopus Creek replaced an earlier one of 1838 in 1869 (the 1835 keeper, Abraham Persons, was paid $350 a year). The Coast Guard ended its service in 1954. The nonprofit Saugerties Lighthouse Conservancy bought it in 1986 and restored it; it is still an active aid to navigation and has two bed-and-breakfast rooms.',
  look='A square Italianate keeper\'s house and tower on a granite crib where the creek meets the Hudson, with a small museum of the lighthouse and the Saugerties waterfront. On summer Sundays tours go inside, tower included.',
  hook='A lighthouse you can sleep in, reached on a trail that floods with the tide.',
  accn='Saugerties Lighthouse Conservancy. Park at the lighthouse lot, 168 Lighthouse Drive, just past the Coast Guard station; a half-mile nature trail leads out, open daily sunrise to sunset, and parts of it flood twice a day, so check the tide table first. The riverside deck is open weekdays only. Tours on summer Sundays, June to August, noon to 3 p.m. every half hour, $10 adults, $5 children. Dogs leashed; carry out trash. Hours from the Conservancy\'s visit page.',
  links=[W('Saugerties Light'), NR('79001642','Saugerties Lighthouse'), ['Saugerties Lighthouse Conservancy: visit','https://www.saugertieslighthouse.com/visit']],
  conf=None, th=[42.07147,-73.93704], thn='Saugerties Lighthouse parking lot, 168 Lighthouse Drive', brick='?', hours='Trail daily sunrise to sunset; tours June to August, Sundays noon to 3 p.m.'),

N('saugerties-steamboat-warehouses','Saugerties and New York Steamboat Company warehouses','Saugerties','cat','industry','standing',42.07015,-73.94387,'site','view','drive','','c. 1875–1938',
  'Two brick freight warehouses on the south bank of the lower Esopus Creek, built about 1875 to 1887 by the Saugerties and New York Transportation Company, which its rival the Saugerties and New York Steamboat Company bought in 1891. The company ran the night boats Saugerties and Ansonia to New York City from here, carrying lumber, coal, hay and paper; a third, passenger warehouse is gone. The Register nomination calls them the only buildings left in the village from the shipping trade on the creek; they later served Lynch\'s Marina.',
  look='Two plain two-story warehouses of common red brick with bluestone sills and lintels, wooden shutters, arched double doors and a rope pulley under the gable, with weathered traces of pale yellow paint. "Lynch\'s Marina Gas Oil Ice" is painted on the creek side over the faint bands of the old "Saugerties and NY Steamboat Company" sign. Interior not checked.',
  hook='The last of Saugerties\' night-boat docks, with two company names painted one over the other.',
  accn='Private property at 2 Ferry Street. Look from Ferry Street or from the creek; do not go onto the lot. The Saugerties Lighthouse lot and trail are a short drive east.',
  links=[NR('100001812','Saugerties and New York Steamboat Company Warehouse'), ['National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/cd2ab185-4cc0-4d0c-b016-50cdb64c6f1a']],
  conf=None, th=None, thn=None, brick='some', bcol='mixed', hours=''),

N('loerzel-beer-hall-saugerties','Loerzel Beer Hall ("The Brewery")','Saugerties','cat','industry','standing',42.07489,-73.95082,'exact','view','walk','','1873',
  'A beer hall built in 1873 at 213 Partition Street, known locally as "The Brewery". It was rehabilitated in 1985 and is now apartments.',
  look='A large three-story brick building, 45 by 65 feet, with broad brick gables pierced by lancet openings, a heavy cornice and cast-iron window lintels. Private apartments; interior not open.',
  accn='Apartment building in the village centre (Main-Partition Streets Historic District). Look from Partition Street.',
  links=[W('Loerzel Beer Hall'), NR('84003234','Loerzel Beer Hall')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('trinity-church-saugerties','Trinity Episcopal Church (with its William Morris window)','Saugerties','cat','worship','standing',42.06799,-73.94828,'exact','open','walk','','1831',
  'Henry Barclay, the local entrepreneur who built dams and bridges here, founded the parish; services were held in his house in the 1820s and moved to the new church, built in 1831, in 1833, partly paid for by Trinity Church on Broadway, where he was a vestryman. Its spire was lost in the 20th century. In 1874 the Vanderpoel family gave a window designed by William Morris, thought to be his first commission for an American client.',
  look='A large frame Greek Revival church with a pedimented portico of four fluted Doric columns and a wing added about 1900; beside it an H-shaped brick parish hall of about 1875, whose 1922 "Tiffany Window" triptych was found in 2019 to be by Rudolph Geissler of Lederle and Geissler, and a Dutch Revival rectory of about 1890. Interior not checked.',
  hook='William Morris\'s first American window, in a village church on Route 9W.',
  accn='A working parish, 32 Church Street (Route 9W/32) at Barclay Street. Service times from the Village of Saugerties\' list of churches; visit at services or ask the parish (trinitychurchsaugerties.org).',
  links=[W('Trinity Episcopal Church Complex (Saugerties, New York)'), NR('98001006','Trinity Episcopal Church Complex'), ['Village of Saugerties: houses of worship','https://saugertiesny.gov/community/religious']],
  conf=None, th=None, thn=None, brick='?', hours='Sunday 8 a.m. and 10 a.m.'),

N('wynkoop-house-saugerties','Wynkoop House (the "1740" stone house)','Saugerties','cat','landmark','standing',42.08782,-73.97431,'site','view','drive','','c. 1740s–1790s',
  'A long Dutch stone house built in two parts by descendants of Cornelius Wynkoop, who settled in Hurley in 1667; it is on a Saugerties map of 1763 and stayed in the family until the early 20th century. A datestone by the back door says 1740, but Wikipedia, following the Register nomination, says such stones are not reliable for Ulster County houses: the small north block is thought to be of about that time, and masons\' marks on the bluestone lintels of the longer, Georgian-looking wing are dated in the 1790s. In the early 2000s an owner planned to tear it down for offices; preservationists got the permit stopped.',
  look='A one-and-a-half-story, seven-bay house faced in local limestone, with gabled ends, front dormers and chimneys at both ends; the older north block has its own small door. The inside keeps original mantels and trim downstairs. A private home.',
  accn='Private residence on Route 32 just north of the Thruway exit and Route 212. Look from the road only.',
  links=[W('Wynkoop House'), NR('84003237','Wynkoop House')],
  conf=None, th=None, thn=None, brick='no', hours='',
  stone='1740', stonew='Wikipedia: "a date stone in the wall near the back door reading 1740"'),

N('huguenot-street-new-paltz','Historic Huguenot Street (Huguenot Street Historic District)','New Paltz','midh','town','standing',41.75089,-74.08833,'site','open','walk','','1678; houses c. 1692–1720s',
  'Huguenot refugees from France and what is now southern Belgium settled on a rise above the Wallkill River in 1678, after negotiating with the Esopus, and named the place for the Pfalz, where they had sheltered. Seven stone houses of the early 1700s stand on the street with a burying ground of the early 18th century; it is a National Historic Landmark and one of the oldest continuously inhabited settlements in the country. Historic Huguenot Street, founded in 1894, bought the Jean Hasbrouck House in 1899 as its first museum and later most of the others.',
  look='Stone houses including the Jean Hasbrouck House (1721, the only original jambless fireplace on the street), the Abraham Hasbrouck House (begun 1721, dated by tree rings), the Bevier-Elting House with its cellar where enslaved people were kept, the DuBois Fort (about 1705, now the ticket office), and the Deyo House, a stone house of about 1692 wrapped in a Queen Anne mansion in 1894. Also a reconstructed 1717 stone church, the burying ground and a replica Esopus Munsee wigwam. Not every house is open (the Freer House is not).',
  hook='Seven stone houses from the 1700s still standing on their original street.',
  accn='Historic Huguenot Street, 81 Huguenot Street. Guided tours (the wigwam, the 1717 French Church and the Jean Hasbrouck House) $15, $12 seniors, students and children under 13. The 2026 season ended December 13; after that tours by appointment until spring. Its page notes two houses were unavailable for touring, so ask before you go. A free walking-tour app covers the 10-acre district. The page gives no parking.',
  links=[W('Huguenot Street Historic District'), NR('66000578','Huguenot Street Historic District'), ['Historic Huguenot Street: visit','https://www.huguenotstreet.org/visit']],
  conf=None, th=None, thn=None, brick='?', hours='Spring to mid-December: Saturday and Sunday 10 a.m. to 4 p.m. (tours 10:30, 11:30, 12, 2:30, 3); winter by appointment'),

N('mohonk-mountain-house','Mohonk Mountain House','New Paltz','midh','hotel','standing',41.76861,-74.15556,'site','open','drive','hotels','1869–1910',
  'The Quaker twin brothers Albert and Alfred Smiley built this resort on Lake Mohonk on the crest of the Shawangunk Ridge between 1869 and 1910. Albert Smiley held conferences here from 1883 to 1916 on policy toward Native Americans, and the Lake Mohonk Conference on International Arbitration from 1895 to 1916 helped create the Permanent Court of Arbitration at The Hague. The family gave most of its land to what is now the Mohonk Preserve in 1963; the hotel is a National Historic Landmark and still runs.',
  look='A rambling Victorian "mountain castle" of 259 rooms along the lake shore, on 1,325 acres of meadows and gardens, with a stone gatehouse (seen in the 1985 film The Stuff) and carriage roads and trails into the preserve. Day visitors with a sports pass may go inside.',
  hook='The castle on the ridge where the idea of the Hague court took shape.',
  accn='A working resort. Day visitors need a pass bought ahead (no earlier than 72 hours before for a sports pass, $119, which includes the Mountain House, greenhouse and 4 p.m. tea, parking in Lot B); a hiking pass parks at the Gatehouse and does not include the house. Dining or spa reservations also admit you. No pets except service animals. From Mohonk\'s day-experience page.',
  links=[W('Mohonk Mountain House'), NR('73001280','Lake Mohonk Mountain House Complex'), ['Mohonk Mountain House: day experience','https://www.mohonk.com/whats-included/day-experience']],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Napoleon Le Brun; James E. Ware', archw='Wikipedia\'s Register infobox names the architects Napoleon Le Brun and James E. Ware'),

N('perrines-bridge-rifton','Perrine\'s Bridge (covered bridge over the Wallkill)','Rifton','midh','landmark','standing',41.81782,-74.05571,'exact','public','walk','','1835 or 1840s',
  'A one-lane wooden Burr arch covered bridge over the Wallkill River, named for James W. Perrine, who kept an inn at its east end from 1820; his son was the "snower" who spread snow on its floor in winter for sleighs. Sources disagree on its date: Wikipedia says the state paid for it in 1834 and Benjamin Wood built it in 1835; its Register entry gives 1844; the New York State Covered Bridge Society says it followed an 1846 authorization, was finished in the late 1840s under the carpenter Rosencrans Wood, and was rebuilt in 1968 to 1969 and rehabilitated in 1993. It has carried no cars since 1930 and is New York\'s second-oldest covered bridge.',
  look='A single wooden span of about 138 to 154 feet (sources differ) over the Wallkill, beside the Thruway bridge, open to walkers.',
  accn='Pedestrian bridge off Route 213 just east of the Thruway crossing; from New Paltz take Route 32 north, then Route 213 east for 0.3 mile. No page read says who owns the bridge; the small lot on Route 213 beside it is mapped as Ulster County land. Free; no hours given by any page read.',
  links=[W('Perrine\'s Bridge'), NR('73001281','Perrine\'s Bridge'), ['New York State Covered Bridge Society: Perrine\'s Bridge','https://www.nycoveredbridges.org/perrines']],
  conf='mixed', th=[41.81745,-74.05509], thn='Lot on Route 213 beside the bridge', brick='no', hours=''),

N('all-saints-chapel-rosendale','All Saints\' Chapel (Rosendale Library), cement-coated church','Rosendale','midh','worship','standing',41.84558,-74.07624,'exact','open','walk','','1876–77',
  'An Episcopal mission chapel built on Main Street in the cement-boom years for $2,000: Wikipedia gives 1877 in its history and 1876 in its Register box. Its rubble-stone walls were coated in Rosendale cement, mined and burned here, as if to show off the stuff that made the congregation prosperous. Flooding after Hurricane Flossy in 1956 ended its use as a church; Andrew Snyder of the cement family bought it in 1957 and gave it for a library, which opened in 1959. A 1975 fire took most of the original interior and all but two stained-glass windows.',
  look='A small Gothic Revival chapel of uncoursed cement-rock rubble under a skin of Rosendale cement, with shells set in the walls, brick surrounds on the lancet windows, a slate roof laid in scallop and flower patterns, a steep gable with a sawn quatrefoil-and-trefoil panel, and a hexagonal spire. The original wood ceiling survives inside; the west wing is from the 1970s.',
  hook='A church wearing the very cement that built the Brooklyn Bridge, now a library you can walk into.',
  accn='Rosendale Library, 264 Main Street (Route 213). Free during library hours, from the library\'s own page.',
  links=[W('Rosendale Library'), NR('86002511','All Saints\' Chapel'), ['Rosendale Library','https://rosendalelibrary.org/']],
  conf='mixed', th=None, thn=None, brick='?', hours='Monday, Tuesday, Thursday 11 a.m. to 7:30 p.m.; Wednesday and Friday 11 to 5; Saturday 10 to 3; closed Sunday'),

N('lock-tenders-house-high-falls','Lock Tender\'s House and Canal Store Ruin (D&H Canal Lock 20)','High Falls','midh','canal','standing',41.82320,-74.13077,'site','view','walk','canal','1848–1850',
  'When the Delaware and Hudson Canal was rerouted up the slope at High Falls in the late 1840s with six new locks, Nos. 15 to 20, climbing 70 feet in a quarter mile, the company kept half an acre for the keeper of Lock 20. The house is on the tax rolls as a "lock house" by 1849; about two years later a store and warehouse were built on either side of the canal so barge crews could buy goods while they waited. The 1880 census gives the lock tender\'s pay as $576. It is one of the few lock tenders\' houses left on the whole canal.',
  look='A small two-story frame house (aluminum siding over the clapboards) on a stone foundation, beside the dry canal bed with two snubbing posts for tying up barges. Downhill to the west, the 33 by 40 foot stone foundation of the canal store, with bluestone window sills, used as a patio; across the bed the foundation of its warehouse.',
  accn='Private home at 40 Canal Road. Wikipedia says the house and store ruin can be seen from the public Five Locks Walk along the other side of the canal bed; stay on the walk.',
  links=[W('Lock Tender\'s House and Canal Store Ruin'), NR('98001010','Lock Tender\'s House and Canal Store Ruin')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='high-falls-dh: that entry is the canal at High Falls as a whole (the Five Locks Walk, aqueduct abutment and museum); this is one privately owned lock house and store ruin on it'),

N('port-ben-station-wawarsing','Port Ben station (Ontario & Western), abandoned','Port Ben, Wawarsing','midh','rail','standing',41.74889,-74.34945,'area','view','walk','','1912–1957',
  'A Tudor Revival station the New York, Ontario and Western Railway built in 1912 on its Kingston branch, at Port Ben (once Port Benjamin) on Rondout Creek. Passenger trains ended by 1946 and freight in 1957, when the O&W was abandoned, and the station has stood empty since. Wikipedia calls it intact and well preserved despite neglect; it and 4,700 feet of the old right-of-way were listed on the Register in 2002.',
  look='A one-story wood-frame station faced in beige half-timbered stucco, with a slate roof on wide bracketed eaves, a brick chimney and a projecting trainmaster\'s window; some graffiti. The canal bed of the Delaware and Hudson runs just east, and Towpath Road was the canal\'s towpath. Wikipedia says the waiting room, ticket office and freight office keep their wainscoting and even coal in the bin; it is closed.',
  hook='An O&W depot left as the last freight pulled out in 1957.',
  accn='Abandoned station at 24 Towpath Road; its owner was not found in any source read. Look from Towpath Road and do not enter. The Town of Wawarsing owns a trail section with a footbridge at the end of Towpath Road (Mid-Hudson News, March 2024).',
  links=[W('Port Ben station'), NR('01001448','O & W Railroad Station at Port Ben'), ['Mid-Hudson News: Port Ben trail section (2024)','https://midhudsonnews.com/?p=194269']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('ellenville-post-office','Ellenville post office (the stone one FDR ordered)','Ellenville','midh','civic','standing',41.71743,-74.393,'exact','open','walk','','1940',
  'A New Deal post office of about 1940 on Liberty Place. In late 1939 villagers telegraphed President Roosevelt that their new post office was to be brick, though the Rondout Valley is full of pre-Revolutionary stone houses; "I will stop this brick right away!" he answered, and sent the design back two days before bidding. The building that went up combines features of the region\'s stone houses.',
  look='A stone post office in the manner of the valley\'s old Dutch stone houses, in the Ellenville Downtown Historic District. Interior not checked.',
  hook='The post office a president refused to let them build in brick.',
  accn='Working post office, 1 Liberty Street. Open during post office hours, which were not read.',
  links=[W('United States Post Office (Ellenville, New York)'), NR('88002496','US Post Office-Ellenville')],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('slabsides-west-park','Slabsides (John Burroughs\'s cabin)','West Park','midh','landmark','standing',41.79444,-73.97306,'site','public','hike','','1895',
  'The naturalist John Burroughs and his son built this log cabin in 1895 in the woods a mile west of Riverby, his home on the Hudson, and named it for the bark-covered slabs on its walls. Theodore Roosevelt, Henry Ford and Vassar students came to see him here until his death in 1921, when it passed to the new John Burroughs Association, which bought the land around it in the 1960s; it is a National Historic Landmark.',
  look='A one-story log cabin under bark-covered slabs, with the red cedar posts Burroughs set holding up the porch, furnished as he left it, in the 170-acre John Burroughs Sanctuary. Wikipedia says the cabin opens only on two days a year (noon to 4:30 p.m., the third Saturday in May and the first Saturday in October); the trails are open all year.',
  accn='John Burroughs Association land. Park on Burroughs Drive and walk about half a mile in. Sanctuary and cabin days are from Wikipedia: the Association\'s own visit page was not read, so check there before going.',
  links=[W('Slabsides'), NR('68000034','John Burroughs Cabin')],
  conf=None, th=[41.79956,-73.97171], thn='Burroughs Drive parking', brick='no', hours='?',
  builder='John Burroughs', archw='Wikipedia: built by John Burroughs and his son'),

N('esopus-meadows-lighthouse','Esopus Meadows Lighthouse ("Maid of the Meadows")','Esopus','hud','light','standing',41.86841,-73.94163,'exact','boat','boat','','1871',
  'A light first stood here in 1839; ice and floods wrecked it by 1867, and the present lighthouse was finished in 1871 and lit in 1872, to a prize design by the Vermont architect Albert Dow shared with Rose Island Light and others. It is the last wooden lighthouse on the Hudson and the only one with clapboards. Closed in 1965 and falling apart by the 1990s, it was leased in 1990 and then owned from 2002 by the Save Esopus Lighthouse Commission, which restored it; it is again an active light.',
  look='A white clapboard keeper\'s house with a red mansard roof and an octagonal lantern, on a granite pier on piles in the river west of the channel.',
  hook='The last wooden lighthouse on the Hudson, standing in the river on stilts.',
  accn='In the river and reached only by boat. See it from the Town of Esopus\'s Lighthouse Park, 255 River Road (Scenic Hudson\'s first park, leashed dogs), or from the Esopus Meadows Preserve trails to the west.',
  links=[W('Esopus Meadows Light'), NR('79001638','Esopus Meadows Lighthouse'), ['Scenic Hudson: Lighthouse Park','https://www.scenichudson.org/parks/lighthousepark']],
  conf=None, th=[41.86890,-73.95138], thn='River Road lot, Esopus Meadows', brick='no', hours='',
  arch='Albert Dow', archw='Wikipedia: built to an award-winning design by a Vermont architect, Albert Dow'),

N('shawangunk-reformed-church','Reformed Church of Shawangunk (1752–55)','Bruynswick, Town of Shawangunk','midh','worship','standing',41.65358,-74.21392,'exact','open','drive','','1752–1755',
  'Isaac Hasbrouck bought six acres for a church in 1751, and the stone church built between 1752 and 1755 opened on December 26, 1755: Wikipedia calls it the oldest building in continuous use by an American Dutch Reformed congregation. Pastor Johannes Goetschius, who died in 1771, is buried beneath where the pulpit stood. In the late 1790s the interior was turned around, and in 1833 to 1834 five Greek Revival columns were added to shelter the doors. At least 143 men of the congregation fought in the Revolution and 43 lie in the cemetery.',
  look='A mid-18th-century stone church with a five-column Greek Revival portico, above the Shawangunk Kill with a view of the ridge, with its parsonage across the road, a 1916 church hall and the Bruynswick Rural Cemetery beside it. Interior not checked.',
  hook='A Dutch church of 1755 still holding Sunday services.',
  accn='A working church, 1166 Hoagerburgh Road, Wallkill. Sunday service time from the church\'s own site; visit then or call the office. The cemetery next door is no longer the congregation\'s.',
  links=[W('Reformed Church of Shawangunk'), NR('82003408','Reformed Church of Shawangunk Complex'), ['Reformed Church of Shawangunk','https://www.refgunkchurch.org/']],
  conf=None, th=None, thn=None, brick='no', hours='Sunday 10 a.m.'),
]

PIN_NOTES={
 'opus-40-saugerties':'OpenStreetMap artwork point for Opus 40, about 150 m from the Register point; on the aerial it sits on the terraced stonework and pool in the old quarry. Replaces the old landmark pin, which sat about 550 m east in the woods.',
 'saugerties-lighthouse':'OpenStreetMap lighthouse point, which matches the Wikipedia coordinate.',
 'saugerties-steamboat-warehouses':'Wikipedia Register-list point for 2 Ferry Street.',
 'loerzel-beer-hall-saugerties':'ArcGIS geocoder point for 213 Partition Street, 35 m from the Wikipedia coordinate; on a large building on the aerial.',
 'trinity-church-saugerties':'OpenStreetMap place-of-worship point for 32 Church Street.',
 'wynkoop-house-saugerties':'The Wikipedia coordinate fell on Route 32 itself; moved 37 m north-west to the nearest mapped building (OpenStreetMap, 2769 Route 32), a small red-roofed building just west of the road on the aerial. Not confirmed as the house, so site precision.',
 'huguenot-street-new-paltz':'The Register-list point fell in trees west of the street; moved to the OpenStreetMap building of the Jean Hasbrouck House on Huguenot Street, the tour stop, about 130 m south-east.',
 'mohonk-mountain-house':'Wikipedia infobox coordinate for the Mountain House.',
 'perrines-bridge-rifton':'Wikipedia infobox coordinate, which fell on the water beside the bridge; moved 14 m west onto the covered span seen on the aerial beside the Thruway bridges. The lot is on county land on Route 213.',
 'all-saints-chapel-rosendale':'OpenStreetMap library point for 264 Main Street.',
 'lock-tenders-house-high-falls':'ArcGIS geocoder point for 40 Canal Road, 45 m south of the Wikipedia coordinate; on the aerial it falls on a small house beside Canal Road, at the edge of the woods where the canal bed runs.',
 'port-ben-station-wawarsing':'ArcGIS geocoder point for 24 Towpath Road, 85 m from the Wikipedia coordinate, falling at the edge of Towpath Road among woods and small buildings on the aerial; the station could not be picked out from above, so area precision.',
 'ellenville-post-office':'OpenStreetMap post office point for 1 Liberty Street.',
 'slabsides-west-park':'Wikipedia infobox coordinate for the cabin; the aerial shows a small clearing with a structure in the woods. Parking is the Burroughs Drive lot on John Burroughs Association land.',
 'esopus-meadows-lighthouse':'OpenStreetMap lighthouse point, which matches the Wikipedia coordinate; on the lighthouse pier in the river on the aerial. The shore lot on River Road is under a Scenic Hudson easement.',
 'shawangunk-reformed-church':'OpenStreetMap place-of-worship point on Hoagerburgh Road.',
}
