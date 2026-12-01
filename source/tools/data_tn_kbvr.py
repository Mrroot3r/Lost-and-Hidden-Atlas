# December 1, 2026: Tennessee, Knox County (Knoxville and its edge): the first pass over the city's older buildings.
# Facts from the linked sources only, read in this session: the Park Service's Register records and forms, Wikipedia
# (its text is the only source for most dates and names below), and the managers' own pages where they opened.
# Hours could not be read from any manager's page, so every place that opens says so.
from data_b import N
from data_ma import W

def NRR(ref, label='National Register record'):
    return [label, 'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % ref]

BATCH = {'key': 'tn_kbvr', 'label': 'Tennessee: Knox County', 'added': '2026-12-01 05:31'}

PLACES = [
N('ramsey-house-knox-county-tn', 'Ramsey House (Swan Pond)', 'Knoxville', 'tn', 'landmark', 'standing', 35.96670, -83.82320, 'exact', 'open', 'drive', '', '1795–1797',
  'Francis Alexander Ramsey, a surveyor and officeholder in the State of Franklin and the Southwest Territory, had his two-story stone house built on a peninsula in a drained beaver pond he called Swan Pond. Wikipedia says the London-trained architect Thomas Hope designed it and probably built it between 1795 and 1797. The Ramseys sided with the Confederacy and left during the Union occupation, and the family sold the house in 1866. The Knoxville chapter of the Association for the Preservation of Tennessee Antiquities bought it in 1952 and runs it as a museum.',
  'A Late Georgian house of local pink marble with blue-gray limestone trim, with hand-carved cornices, window arches of nine narrow stones each, a dogtrot kitchen wing and six fireplaces (Wikipedia). The house is furnished with period pieces, among them two Chippendale chairs given to the Ramseys as a wedding present. A log cabin was moved to the grounds to stand for the one the family used while the house was built. Visits are through the museum; the days and times could not be read.',
  'The "finest house in Tennessee" of 1797, in pink marble.',
  'Owned and run as a museum by the Association for the Preservation of Tennessee Antiquities (Knoxville chapter), 2614 Thorngrove Pike. The museum\'s own page was read but gave no days, hours or fees, so hours are not checked: look at ramseyhouse.org before going. Parking was not checked.',
  [['Historic Ramsey House', 'https://www.ramseyhouse.org/'], NRR('69000180'), W('Ramsey House (Knox County, Tennessee)')],
  brick='no', hours='?', arch='Thomas Hope', archw='Wikipedia says the London-trained architect Thomas Hope designed the house'),
N('marble-springs-sevier-home-knox-county-tn', 'Marble Springs (Gov. John Sevier Home)', 'Knoxville', 'tn', 'landmark', 'standing', 35.89725, -83.87615, 'site', 'open', 'drive', '', '1790–1815',
  'John Sevier, a Revolutionary War militia commander and Tennessee\'s first governor, lived on this farm from 1790 and named it for its springs. His children sold it in 1818. The state bought the site in 1941 and restored it. The cabin long taken for Sevier\'s own is not: tree-ring dating by the University of Tennessee in 2007 put its oldest logs at about 1835, after his death, and Wikipedia names the tenant George Kirby as its likely builder.',
  'A state historic site laid out as a frontier farm: the "Sevier" cabin (about 1835, the only building original to the site, with a dogtrot kitchen added later), the Walker cabin (about 1828, moved here from another Knox County farm and shown as a tavern), the McCall smokehouse (about 1850), a loom house built in 1970, a springhouse and a corn crib. The days and times could not be read.',
  'The cabin people called Sevier\'s turned out to be 40 years too young.',
  'Managed for the Tennessee Historical Commission by the Governor John Sevier Memorial Association, just off Governor John Sevier Highway (State Route 168). Hours are not checked: no page of the managers\' could be read. Parking was not checked.',
  [NRR('71000823'), W('Marble Springs')],
  brick='no', hours='?'),
N('bleak-house-confederate-memorial-hall-knoxville', 'Bleak House (Confederate Memorial Hall)', 'Knoxville', 'tn', 'landmark', 'standing', 35.94960, -83.95613, 'exact', 'view', 'drive', '', '1858',
  'Major Lawson Franklin had the house built in 1858 as a wedding gift for his daughter Louisa and her husband Robert Houston Armstrong, who named it for Dickens\'s novel. Wikipedia says the bricks were molded on the site by enslaved labor. During the siege of Knoxville in November and December 1863, Confederate generals James Longstreet and Lafayette McLaws used it as headquarters, and three sharpshooters in its tower were killed by Union cannon fire. Local Chapter 89 of the United Daughters of the Confederacy owns it, as Confederate Memorial Hall.',
  'A Classical Revival brick house with a tower. Wikipedia says two of the cannonballs are still in the walls and that sketches of the slain soldiers made at the time are displayed on the tower walls. Interior and whether it is open to the public: not checked.',
  'A Civil War headquarters with cannonballs still in its walls.',
  'Private owner (United Daughters of the Confederacy chapter); on Kingston Pike. Treat as look from the road unless the owner announces open days; none could be checked. Parking not checked.',
  [NRR('84000369'), W('Bleak House (Knoxville, Tennessee)')],
  brick='?'),
N('candoro-marble-works-knoxville', 'Candoro Marble Works', 'Knoxville', 'tn', 'industry', 'standing', 35.93296, -83.91818, 'site', 'view', 'drive', '', '1914–1982',
  'The John J. Craig Company set up the Candoro Marble Company in 1914 to cut and polish its East Tennessee marble, and later imported marble, beside the railroad and Goose Creek, whose water fed the boiler that ran the cutting machines. The name joins the first letters of the four founders\' surnames. The works supplied marble for the Smithsonian\'s history and technology museum, the National Gallery of Art and the Knoxville post office, and closed in 1982. The preservation group South Knox Heritage bought it after independent fabricators stopped using it.',
  'On Maryville Pike and Candora Road: the 1914 steel-frame cutting building, the polishing and shipping building, the boiler and office building with marble floors and wainscot, four water towers, and the showroom and garage finished in 1923. The showroom, designed by Charles I. Barber of Barber and McMurry, is veneered in marble with a hand-carved cartouche and an iron door by the Philadelphia blacksmith Samuel Yellin; inside are pink marble walls and a black and white marble floor. The garage has four arched bays between marble columns. The site\'s own page says it holds events, tours and programs; dates were not listed.',
  'A marble mill whose showroom is itself a piece of the marble it cut.',
  'Owned by the preservation group South Knox Heritage (candoromarblebuilding.org), which opens it for events and tours; no regular hours could be read, so look from the road unless an event is announced. Parking not checked.',
  [['Candoro Marble Building', 'https://candoromarblebuilding.org'], NRR('96001399'), W('Candoro Marble Works')],
  brick='no', arch='Charles I. Barber (showroom and garage)', archw='Wikipedia: the 1923 showroom and garage were designed by Charles I. Barber of Barber and McMurry'),
N('old-city-hall-knoxville', 'Old City Hall (Tennessee School for the Deaf and Dumb)', 'Knoxville', 'tn', 'civic', 'standing', 35.96528, -83.92333, 'exact', 'view', 'drive', '', '1846–1848',
  'The state authorized a school for deaf children in 1844. Calvin Morgan gave the land and construction began in 1846, overseen by Jacob Newman, probably its architect; it opened in 1848. Confederate and then Union forces used it as a hospital in the Civil War, and an artillery battery stood behind it in 1863. The school moved out in 1924 and the city bought the buildings, using them as city hall from 1925 to 1980. Since 2008 Lincoln Memorial University\'s law school has leased them.',
  'A three-story main building with a four-column Ionic portico and a marble stair, and four later additions behind it of 1874 to 1899 (a classroom building by A. C. Bruce, a chapel and auditorium by Joseph Baumann, a second classroom building and a hospital building), all on a wooded knoll. Wikipedia says the interiors were extensively altered. It is a working law school, so look from the street.',
  'The city\'s first school for the deaf, then its city hall for 55 years.',
  'Leased by Lincoln Memorial University\'s Duncan School of Law at 601 West Summit Hill Drive. Look from the street; interior access not checked. Street parking and garages are nearby; none checked.',
  [NRR('72001241'), W('Old City Hall (Knoxville)')],
  brick='?', arch='A. C. Bruce (1874 classroom building); Joseph Baumann (1879 chapel and auditorium)', archw='Wikipedia names A. C. Bruce as designer of the 1874 classroom building and Joseph Baumann of the 1879 chapel and auditorium'),
N('lamar-house-bijou-theatre-knoxville', 'Lamar House Hotel and Bijou Theatre', 'Knoxville', 'tn', 'hotel', 'standing', 35.96222, -83.91667, 'site', 'open', 'drive', 'hotels', '1816–1909',
  'Thomas Humes began a three-story tavern and hotel in 1816 and his widow finished it; the "Knoxville Hotel" opened about July 1817. Wikipedia says Andrew Jackson stayed in 1819, the first of five presidents to lodge there. It was enlarged in the early 1850s and renamed Lamar House in 1856; the Union Army used it as a hospital, and General William P. Sanders died in its bridal suite on November 19, 1863. In 1909 the rear wings were replaced by the Bijou Theatre, which opened March 8, 1909. Preservationists bought and restored the building after the 1960s and early 1970s.',
  'The 1817 hotel front on Gay Street, altered in the 1850s when grading the street exposed the cellar, which became the entrance, and behind it the 1909 theater, about 700 seats, with Corinthian columns on its box levels, reclining muse pediments and grape-and-vine plaster on the balconies (Wikipedia). It is open for performances; the box office days and times were not read.',
  'A hotel five presidents slept in, with a vaudeville theater grafted on behind.',
  'A working theater on Gay Street; the one page of its own that opened listed only coming shows, so access is by ticket or event. Hours not checked. Garages and street parking nearby; none checked.',
  [['Bijou Theatre', 'https://www.knoxbijou.com'], NRR('75001763'), W('Bijou Theatre (Knoxville, Tennessee)')],
  brick='?', hours='?'),
N('knoxville-iron-company-nail-factory-the-foundry', 'Knoxville Iron Company nail factory ("The Foundry")', 'Knoxville', 'tn', 'industry', 'standing', 35.96538, -83.92645, 'exact', 'view', 'drive', '', '1875–1982',
  'The Knoxville Iron Company, organized February 1, 1868 by a Union officer, Hiram S. Chamberlain, with Welsh ironmasters, built this nail factory in 1875. Wikipedia calls it the last surviving building of the company\'s Second Creek valley works. It was renovated in 1982 as an event center for the World\'s Fair, and later was used by the Knoxville Children\'s Theatre.',
  'The 1875 nail factory at 715 Western Avenue, now an event space; the Register form includes interior photographs of the old processing and packaging area. Whether any machinery survives: not checked.',
  'The last piece of Knoxville\'s first big iron works.',
  'Private building on Western Avenue used as an event venue; look from the street. Parking not checked.',
  [NRR('82003980'), W('Knoxville Iron Company')],
  brick='?'),
]

PIN_NOTES = {
  'ramsey-house-knox-county-tn': 'Coordinate from the Wikipedia article for the house; checked against the aerial.',
  'marble-springs-sevier-home-knox-county-tn': 'Coordinate from the Wikipedia article for the site; checked against the aerial.',
  'bleak-house-confederate-memorial-hall-knoxville': 'Coordinate from the Park Service record, near the Wikipedia point; checked against the aerial.',
  'candoro-marble-works-knoxville': 'Coordinate from the Park Service record; the Wikipedia point lies a little west; checked against the aerial.',
  'old-city-hall-knoxville': 'Coordinate from Wikipedia; checked against the aerial.',
  'lamar-house-bijou-theatre-knoxville': 'Coordinate from Wikipedia for the Bijou; the Park Service record puts the hotel front a little north; checked against the aerial.',
  'knoxville-iron-company-nail-factory-the-foundry': 'Coordinate from the Park Service record; checked against the aerial.',
}
