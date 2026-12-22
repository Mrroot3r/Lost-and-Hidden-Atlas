# Historic mansions, New Jersey: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked.
# Somerville, West Orange, Paterson, Madison, Lakewood, Allamuchy, West Long Branch, Peapack-Gladstone, Mahwah, Woodbury.
# Read from Wikipedia, the National Register records and forms, and the pages of the Park Service, Passaic County, Georgian Court
# University, Fairleigh Dickinson University, Monmouth University, Journey Through Jersey, Mr. Local History and Preserve Woodbury.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_njer','label':'Historic mansions, New Jersey','added':'2026-12-22 15:38'}

PLACES=[
N('harper-smith-mansion-somerville','J. Harper Smith Mansion','Somerville','njc','mansion','standing',40.57467,-74.62065,'exact','view','drive','','1880; enlarged to 1907',
  'James Harper Smith went into the woolen mills as a teenager, rose to run the Raritan Woolen Mills, and moved to Somerville to build himself this house. He had the street renamed from West Cliff to Altamont Place because it had a "higher tone". Wikipedia dates the house 1880; the National Register nomination says it was begun shortly before 1882 and then enlarged over several years. Smith died in it on Christmas Day, 1911.',
  look='A three-story Queen Anne pile of brick with Eastlake woodwork, many gables, and two towers that do not match: a square one of smooth brick in front, a round one of rough stone at a rear corner. Look for the terra-cotta panels, the chevron courses in the brick and the wooden trusses in the gables; the red brick carriage house behind matches. Inside, not open to visitors, are a stained-glass triptych from the Tiffany Studios and a library of 1898 by Horace Trumbauer.',
  hook='A mill boss had his street renamed because the old name was not grand enough.',
  accn='A private home at 228 Altamont Place; not open. The carriage house is a separate private home. Look from the sidewalk.',
  links=[W('J. Harper Smith Mansion'), NR('98001572','Smith, J. Harper, Mansion')],
  conf='mixed', brick='yes', bcol='red',
  arch='Frank L. Bodine; Horace Trumbauer', archw='National Register nomination: Bodine for additions, Trumbauer for the library of 1898; no architect is named for the first house'),

N('glenmont-edison-west-orange','Glenmont (Thomas Edison\'s home)','West Orange','njn','mansion','standing',40.78617,-74.24054,'exact','open','drive','','1880–1882',
  'Henry Pedder, a department store man, had this Queen Anne mansion built in the private park of Llewellyn Park, and was then found to have paid for it with money embezzled from his employer. He gave it up, and Thomas Edison bought it in 1886 for $125,000 and moved in with his new wife, Mina. Edison lived here until his death in 1931. He and Mina were reburied in its grounds in 1963.',
  look='The 29-room house on its lawns, and round it the Edisons\' graves in a stand of rhododendron, Mina\'s greenhouse, finished by 1908, and the garage and gardener\'s cottage, which are cast in one piece from concrete by a method Edison developed himself. Guided tours go inside.',
  hook='Built with stolen money, sold to Thomas Edison.',
  accn='Part of Thomas Edison National Historical Park. Start at the visitor center at the laboratory, 211 Main Street, West Orange: every car, and everyone on foot, needs a free grounds pass from there to get through the Llewellyn Park gatehouse, and everyone needs a ticket for the house tour. Advance tickets are on Recreation.gov ($1 each); some same-day ones are given out free. The house opened for the 2026 season on May 1; check the park\'s page for the days before you go.',
  links=[W('Thomas Edison National Historical Park'), ['National Park Service: Glenmont tours','https://www.nps.gov/edis/planyourvisit/glenmont-tours.htm'], ['National Park Service: hours','https://nps.gov/edis/planyourvisit/hours.htm'], ['Cultural landscape report: Glenmont Estate','https://www.npshistory.com/publications/edis/cli-glenmont-estate.pdf'], ['Rutgers, Edison Papers: a new home, Glenmont','https://edison.rutgers.edu/life-of-edison/biographical-essays/menlo-west-orange/a-new-home-glenmont']],
  brick='?', hours='House tours on certain days, usually Saturday and Sunday, in season (from May 1 in 2026); grounds usually open when the laboratory is',
  arch='Henry Hudson Holly', archw='Park Service cultural landscape report: Pedder hired Henry Hudson Holly, a New York City architect, to design the house'),

N('lambert-castle-paterson','Lambert Castle (Belle Vista)','Paterson','njn','mansion','standing',40.90019,-74.17288,'exact','open','drive','','1891–1892; tower and gallery 1896',
  'The silk manufacturer Catholina Lambert built this castle on the side of Garret Mountain to look like the ones he remembered from his boyhood in Britain. In 1896 he added a gallery for his art and a 70-foot lookout tower on the cliff above. President McKinley visited in 1898, and D. W. Griffith filmed on the grounds in 1910. The county took it over in the 1920s and a museum opened in it in 1934; the gallery wing was pulled down in 1936.',
  look='A castle of sandstone, quarried from the hills around, and granite, with marble lions at the door. It reopened in March 2026 after about five years of repairs to the structure, the rooms and the site. Lambert\'s tower stands on the mountain crest above, restored in 2014.',
  hook='A silk baron\'s boyhood castle, back open after five years shut.',
  accn='Owned by Passaic County, at 3 Valley Road in Garret Mountain Reservation. Visits are by guided tour, 90 minutes; $10 for adults, $5 for ages 7 to 17. Hours and prices from the county\'s tourism page, which also posts closed days. The tower\'s hours were not found.',
  links=[W('Lambert Castle'), NR('76001180','Belle Vista'), ['Passaic County: visit Lambert Castle','https://seepassaiccounty.org/lambert-castle'], ['Passaic County: the restoration','https://www.passaiccountynj.org/departments/engineering/lambert-castle'], ['New Jersey Family: the castle reopens, March 2026','https://www.njfamily.com/?p=300807']],
  brick='?', hours='Guided tours Wednesday to Sunday 10 a.m. to 5 p.m., last tour 4 p.m.'),

N('florham-twombly-mansion-madison','Florham (the Twombly mansion, Hennessy Hall)','Madison','njn','mansion','standing',40.77585,-74.43099,'exact','view','drive','','1893–1897',
  'Florence Vanderbilt and her husband Hamilton Twombly joined their first names to christen this country estate, and had McKim, Mead and White model the house on Wren\'s wing of Hampton Court Palace. It has 110 rooms and is counted among the largest houses in the country. Sources differ on when it was done: the university says 1897, Wikipedia 1899. Florence lived here in full state until she died in 1952, and Fairleigh Dickinson University opened a campus in it in 1958.',
  look='A very long front of red brick and pale stone with tall pillars, facing a wide lawn. Frederick Law Olmsted laid out the grounds; the Italian garden survives, and the old orangery is now the reading room of the campus library. The great hall is paved in Carrara marble.',
  hook='Hampton Court in New Jersey, with a heating system designed by Thomas Edison.',
  accn='On the Florham Campus of Fairleigh Dickinson University, 285 Madison Avenue, Madison; the mansion holds university offices and rooms. No page read says when visitors may go in, so ask the university or the Friends of Florham, who give public lectures. The university has a recorded walking tour of the mansion and gardens on its site.',
  links=[W('Florham'), ['Fairleigh Dickinson University: Friends of Florham','https://fdu.edu/campuses/florham-campus/about-florham-campus/friends-of-florham'], ['Fairleigh Dickinson University: mansion audio tour','https://fdu.edu/campuses/florham-campus/virtual-tour/twombly-mansion-audio-tour']],
  conf='mixed', brick='yes', bcol='red',
  arch='McKim, Mead and White', archw='Fairleigh Dickinson University: designed by McKim, Mead and White, with Frederick Law Olmsted for the landscape'),

N('georgian-court-gould-mansion-lakewood','Georgian Court (the George Jay Gould mansion)','Lakewood','njc','mansion','standing',40.09526,-74.2267,'exact','open','drive','','1897–1898',
  'George Jay Gould, eldest son of the railroad magnate Jay Gould, bought a pine forest beside Lake Carasaljo in 1896, when Lakewood was a fashionable winter resort. Bruce Price designed him a mansion, stables, a gate lodge and a sporting casino, and work on the house began on December 29, 1897. The family used it until 1923, and the grounds were a gathering place for polo and court tennis players. It is now Georgian Court University and a National Historic Landmark.',
  look='A house 200 feet long and 50 deep, English Georgian below and a French chateau roof above. The brick walls are covered in grayish-white stucco with white molded brick and cream terra-cotta trim; the tall chimneys are red brick. The gardens Price laid out survive, Italian, sunken and formal, with a Japanese garden by Takeo Shiota.',
  hook='A foot of topsoil was spread over the whole pine forest before the gardens went in.',
  accn='900 Lakewood Avenue, Lakewood. The whole campus is an arboretum, free and open to visitors: come in by the gate at 9th Street and Lakewood Avenue and tell security you are there for the arboretum. The buildings, the mansion included, are not open to people walking round on their own. No pets. Closed on Commencement day. Hours from the university\'s page.',
  links=[W('Georgian Court University'), NR('78001788','Georgian Court'), ['Georgian Court University: arboretum','https://georgian.edu/arboretum/']],
  brick='some', bcol='mixed', hours='Grounds 8 a.m. to dusk daily; the Japanese garden from 7 a.m.; the mansion is not open inside',
  arch='Bruce Price', archw='National Register nomination: Gould engaged Bruce Price to design the buildings and the landscaping'),

N('rutherfurd-hall-allamuchy','Rutherfurd Hall','Allamuchy','njn','mansion','standing',40.91446,-74.81283,'exact','open','drive','','1902–1904',
  'Winthrop and Alice Rutherfurd\'s country house above Allamuchy Pond, designed by Whitney Warren with grounds by the Olmsted Brothers. The estate had its own golf course, boathouse, kennels and water-powered electric plant. After Alice died, Rutherfurd married Lucy Mercer, and President Franklin Roosevelt came here in the 1940s to see her. Nuns had it from 1948, as a retreat and then a home for retired sisters, and the township\'s school district has owned it since 2007.',
  look='A Tudor Revival house of red brick with limestone window surrounds, about 38 rooms under a steep slate roof with seven big brick chimneys; the walls behind the brick are hollow tile, chosen because it would not burn. Both families\' coats of arms are carved over the fireplaces in the living hall. The little brick and stone power house still stands on the pond. A plainer wing was added in 1959.',
  hook='Where Franklin Roosevelt came to visit Lucy Mercer.',
  accn='Run by the Allamuchy Township School District as a museum and cultural center, at 1686 Route 517, beside Allamuchy Mountain State Park; parking on site. A state heritage site gives the weekly hours and a suggested $5 donation; the hall\'s own site lists special openings and other tour days, so check it before you go.',
  links=[W('Rutherfurd Hall'), NR('11000592','Rutherford Hall'), ['Journey Through Jersey: Rutherfurd Hall','https://journeythroughjersey.com/sites/rutherfurd-hall'], ['Rutherfurd Hall','https://rutherfurdhall.org/?p=2689']],
  brick='yes', bcol='red', hours='Tours Wednesday 1 to 4 p.m.; other days as announced',
  arch='Whitney Warren', archw='National Register nomination: designed by the noted New York architect Whitney Warren; the record lists his firm, Warren and Wetmore'),

N('shadow-lawn-great-hall-west-long-branch','Shadow Lawn (the Great Hall, Monmouth University)','West Long Branch','njc','mansion','standing',40.27982,-74.00477,'exact','view','drive','burned','1927–1929; first house 1903–1927',
  'The first Shadow Lawn, a wooden house of 52 rooms built in 1903 for the insurance man John A. McCall, was Woodrow Wilson\'s summer White House while he ran for a second term. Hubert Parson, president of Woolworth\'s, bought it in 1918, spent about a million dollars doing it over, and saw it burn to the ground in January 1927. He began again at once on the same spot, this time in steel, concrete and stone, for $10.5 million, and finished in 1929, just as the crash came. It was in town hands by 1939, then a girls\' school, and has been the college\'s main building since the 1950s.',
  look='A block of pale Indiana limestone more than 300 feet long, three stories, with a one-story Doric porch in the middle of the south front and statues on the roof balustrade. Inside are an arcaded court 100 feet long under a skylight, about fifty kinds of Italian marble and an organ hidden in the walls. It appears in the 1982 film "Annie".',
  hook='The replacement for a summer White House, built fireproof after the first one burned.',
  accn='The administration building of Monmouth University, 400 Cedar Avenue, West Long Branch, on a campus you can see it from; classes meet inside. The university has run historic tours in some past years, but the pages read give no regular visiting hours, so ask before going in.',
  links=[W('Shadow Lawn (New Jersey)'), NR('78001780','Shadow Lawn'), ['Monmouth University: the Great Hall','https://www.monmouth.edu/wilson_hall/'], ['Monmouth University: campus map, Great Hall','https://www.monmouth.edu/map/location/great-hall'], ['The Outlook: history of the Great Hall','https://outlook.monmouth.edu/2025/10/the-history-of-the-great-hall/']],
  brick='?',
  arch='Horace Trumbauer; Julian Abele', archw='Monmouth University: designed by the Philadelphia architect Horace Trumbauer with his chief designer, Julian Abele'),

N('blairsden-peapack-gladstone','Blairsden','Peapack-Gladstone','njn','mansion','standing',40.71419,-74.63662,'exact','ask','drive','','1897–1903',
  'The banker Clinton Ledyard Blair had a hilltop above Ravine Lake cut level for this 38-room house, and a funicular railway laid up the slope to haul the materials and, afterwards, his guests. He planted full-grown trees because he did not want "to wait for things to grow". After his death in 1949 it went for $68,000 to an order of nuns, who kept it as a retreat until 2002. Sources give the start as 1897 or 1898; all agree it was finished in 1903.',
  look='A Beaux-Arts house of brick and stone by Carrère and Hastings, 62,000 square feet, with a 300-foot reflecting pool that was lined with busts of Roman emperors and terraces dropping toward the lake. A local history site calls it under heavy restoration. Interior not open.',
  hook='They leveled a mountaintop and built a railway to carry the guests up.',
  accn='Private and closed to the public except by invitation; the gate is off Peapack Road. No page read says the house can be seen from a public road. It has opened for charity: a designers\' show house in May 2014 drew more than 33,000 people.',
  links=[W('Blairsden (house)'), ['Mr. Local History: Blairsden','https://www.mrlocalhistory.org/blairsden-2/amp']],
  conf='mixed', brick='?',
  arch='Carrère and Hastings', archw='Wikipedia and Mr. Local History both name Carrère and Hastings'),

N('crocker-mcmillin-mansion-mahwah','Crocker-McMillin Mansion (Darlington)','Mahwah','njn','mansion','standing',41.07268,-74.19091,'exact','ask','drive','','1903–1907',
  'The businessman George Crocker bought a horse farm on the Ramapo River in 1901 and had James Brite design him a house modeled on Bramshill, a Jacobean great house in England. It cost about $2 million, and he died two years after it was finished. A banker had it next, then from 1927 to 1984 it was the Immaculate Conception Seminary. It has been a private house again since; federal authorities seized it in a fraud case in 2023 and it was put up for sale at $33 million in December 2024. Whether it has sold since was not confirmed.',
  look='A house of some 45,000 square feet and 75 rooms. The brick is laid with dark headers and trimmed in Indiana limestone, under a gray slate roof with fretwork parapets of carved stone, and two stone lions guard the west steps. The great hall inside is 80 feet long. The seminary\'s Gothic Revival chapel and halls stand beside it. The gatehouse, in the same brick and limestone, is on Ramapo Valley Road, where the main drive begins.',
  hook='An English-style great house that went from tycoon to seminary to a federal fraud case.',
  accn='Private, at 675 Ramapo Valley Road (U.S. 202); not open. The house stands well back up a drive and no page read says it can be seen from the road; the old main gates and gatehouse are at the road.',
  links=[W('Crocker-McMillin Mansion'), NR('96001562','Crocker-McMillin Mansion'), ['Patch: seized mansion listed for sale, December 2024','https://patch.com/new-jersey/mahwah/historic-mahwah-manson-seized-fraudster-listed-33m']],
  brick='?',
  arch='James Brite', builder='Fanning and Shaw', archw='National Register record: Brite, James; Fanning and Shaw. The nomination names James Brite as the architect'),

N('gray-towers-stable-woodbury','Gray Towers stable house (the G. G. Green estate)','Woodbury','njs','landmark','standing',39.83577,-75.14948,'exact','view','drive','burned','1870s; mansion burned 1968',
  'George G. Green made a fortune in patent medicine at Woodbury and moved into Gray Towers, his stone mansion on Cooper Street, about 1876. The parish of St. Patrick bought it in 1943 for a school and took off the mansard roof, the towers and the porches. A fire on May 21, 1968, fought by more than a hundred firemen, left it in ruins and it is gone. The estate\'s stable house, which became the parish convent, still stood at Cooper and Green when a local history group wrote it up in 2012, and so did the coachmen\'s residence.',
  look='The former stable house, near the corner of Cooper Street and Green Avenue, beside the parish school. The mansion was of blue-gray stone pointed in white; nothing of it was reported left. Present state not checked beyond the aerial photograph.',
  hook='The patent medicine king\'s horses outlasted his mansion.',
  accn='Church property (Holy Angels Parish in 2012); not open. Look from the sidewalks of Cooper Street and Green Avenue. Green\'s opera house block, on South Broad Street, is a few minutes\' walk.',
  links=[['Preserve Woodbury: Gray Towers, part one','https://preservewoodbury.blogspot.com/2012/09/gray-towers-part-1.html'], ['Preserve Woodbury: Gray Towers, part two','https://preservewoodbury.blogspot.com/2012/11/gray-towers-part-two.html'], ['Preserve Woodbury: Gray Towers, part three','https://preservewoodbury.blogspot.com/2012/12/gray-towers-part-three.html']],
  conf='mixed', brick='?'),
]

PIN_NOTES={
 'harper-smith-mansion-somerville':'OpenStreetMap names the house at 228 Altamont Place; on the bare-tree aerial of 2020 the ring is on the big gabled roof with towers.',
 'glenmont-edison-west-orange':'OpenStreetMap names the building Glenmont Estate; the ring is on the large many-roofed house in its lawns on the 2020 aerial.',
 'lambert-castle-paterson':'OpenStreetMap names the castle; the ring is on it on the 2020 aerial, below the cliff and its lookout tower.',
 'florham-twombly-mansion-madison':'OpenStreetMap building beside the point in the Wikipedia article, moved about 20 m to the middle of the long house on the 2020 aerial.',
 'georgian-court-gould-mansion-lakewood':'OpenStreetMap names the building Gould Mansion; moved 20 m east to the middle of the long house on the 2020 aerial.',
 'rutherfurd-hall-allamuchy':'OpenStreetMap names the building; the ring is on the house above the pond on the 2020 aerial.',
 'shadow-lawn-great-hall-west-long-branch':'OpenStreetMap names the building The Great Hall, 400 Cedar Avenue; moved 17 m to the middle of the great red-roofed block on the 2020 aerial.',
 'blairsden-peapack-gladstone':'OpenStreetMap names the house; the ring is on it on the 2020 aerial, with the long pool in front.',
 'crocker-mcmillin-mansion-mahwah':'OpenStreetMap names the building Crocker Mansion, 675 Ramapo Valley Road; the ring is on the house on the 2020 aerial.',
 'gray-towers-stable-woodbury':'OpenStreetMap building near the corner of Cooper Street and Green Avenue; the ring is on a large irregular old roof beside the school on the 2020 aerial. No source gives the exact building, so this match is by its place and shape.',
}
