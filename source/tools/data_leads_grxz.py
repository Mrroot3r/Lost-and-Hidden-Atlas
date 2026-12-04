# December 4, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: Wikipedia; the National Register records and forms; HMdb (Old Lime Kiln marker); Virginia State Parks;
# Kansas Department of Wildlife and Parks; the Pacific Coast Architecture Database; the Wisconsin Historical Society's
# property record; the National Park Service's pages on Chisana.
from data_b import N
from data_ma import W
BATCH={'key':'leads_grxz','label':'Leads settled: lime kiln, mill dam, Chisana and four more','added':'2026-12-04 10:51'}

PLACES=[
N('jenson-lime-kiln-richfield','Jens Larson Jenson Lime Kiln','Richfield','ut','industry','standing',38.79333,-112.08556,'site','view','walk','','1903',
  'A lime kiln about twenty feet high and twenty feet across, with walls eight feet thick, built of the local red rock into a hillside about two miles north of Richfield. Jens L. Jenson, the town\'s lime burner, had it built to plans by J. H. Kyhl, a local mason, and it was finished in the spring of 1903; its lime went into the mortar, plaster and whitewash of the valley\'s stone and brick buildings. The Sons of Utah Pioneers\' marker by it tells it differently: the best kept of seven kilns built north of Richfield in the late 1880s, out of use about 1905. It was listed on the National Register in 1978.',
  look='A squat stone kiln that seems part of the red hillside, with a large round-headed fire opening at its base. The 1978 Register form found the opening clear and the rock work inside and out plain to see. A marker of 2006 stands nearby, up a small hill.',
  accn='The Register form of 1978 gives the kiln as private land; the marker\'s page says the kiln can be seen from the road. Look from the road and the marker; who owns the land now was not checked.',
  links=[W('Jens Larson Jenson Lime Kiln'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78002693'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/e60bf519-b648-410e-8945-8b3441aed239'],['HMdb: Old Lime Kiln marker','https://www.hmdb.org/m.asp?m=74841']],
  conf='mixed', brick='no', bcol='none', hours='', arch='J. H. Kyhl', builder='Jens L. Jenson', archw='National Register form: "J. H. Kyhl, a local mason, submitted the plans to Jenson"; the Register record names Kyhl and Jenson'),

N('wilderness-road-state-park-ewing','Wilderness Road State Park (Martin\'s Station and Karlan Mansion)','Ewing','va','inst','standing',36.63389,-83.52361,'area','open','walk','forts','1870s',
  'A state park of about 310 acres round a stretch of the Wilderness Road, the road Daniel Boone opened through Cumberland Gap in 1775, which carried some 300,000 settlers west in its first 25 years. Its fort is a reconstruction of Martin\'s Station, the frontier station of fortified cabins that stood at nearby Rose Hill, run now as an outdoor living history museum of the 1775 frontier. Karlan, a 12-room mansion of the 1870s on the old Ely farm, stands in the park.',
  look='The reconstructed log fort of Martin\'s Station, the 1870s Karlan Mansion, and the old road\'s course kept inside the park. The fort is a modern copy; the mansion is rented for weddings and meetings and is not shown as a museum. Interior not checked.',
  accn='Virginia State Parks, 8051 Wilderness Road, Ewing, at Routes 58 and 923, five miles west of Ewing; a parking fee is charged. Hours from the park\'s own page, as given for 2026.',
  links=[W('Wilderness Road State Park'),['Virginia State Parks: Wilderness Road State Park','https://www.dcr.virginia.gov/state_parks/wil.shtml']],
  conf='', brick='?', hours='Park daily 8 a.m. to dusk; Martin\'s Station Wed to Sun 10 to 5, May to Oct (weekends in April); visitor center 8 to 4:30, winter Mon to Fri 10 to 4:30'),

N('rocky-ford-dam-manhattan','Rocky Ford Dam and mill ruins','Manhattan','ks','industry','ruins',39.23891,-96.58690,'site','public','walk','','1866',
  'A mill dam on the Big Blue River. The Rocky Ford mill and dam were built on the east bank in 1866: a dam 342 feet long of oak timbers and rock with a ten-foot fall, and a four-storey flour and saw mill on solid rock, its walls four feet thick up to the second floor. In the early 1900s the Rocky Ford Milling and Power Company rebuilt the dam in concrete as a hollow power dam, which the workers walked through between their houses and the power plant. The state wildlife agency says the dam and the mill\'s foundation still stand.',
  look='The concrete dam across the river and the mill\'s foundation beside it. A walkway built below the dam in 1988 is used by anglers.',
  accn='Rocky Ford Fishing Area, run by the Kansas Department of Wildlife and Parks, about four miles northeast of Manhattan; a parking lot at the fishing area, and a trail from the Rocky Ford campground of Tuttle Creek State Park. No camping, swimming or hunting. Boating the river needs each landowner\'s permission. Hours not given on the agency\'s page.',
  links=[['Kansas Wildlife and Parks: history of Rocky Ford Fishing Area','https://ksoutdoors.gov/KDWP-Info/Locations/State-Fishing-Lakes/Northeast-Region/Rocky-Ford/History'],['Kansas Wildlife and Parks: Rocky Ford Fishing Area','https://ksoutdoors.gov/KDWP-Info/Locations/State-Fishing-Lakes/Northeast-Region/Rocky-Ford']],
  conf='', brick='?', hours='', th=[39.23922,-96.58595], thn='Rocky Ford Fishing Area parking lot'),

N('may-company-building-broadway-los-angeles','Hamburger\'s Department Store (May Company Building)','Los Angeles','ca','civic','standing',34.04373,-118.25489,'site','view','walk','','1908',
  'A. Hamburger and Sons built this store at Broadway and Eighth, then outside the shopping district; work began in 1905 by Wikipedia\'s account (a 1906 newspaper headline, "Work begun on Hamburger\'s building", is cited by the Pacific Coast Architecture Database), and it opened in 1908 as "The Great White Store", the largest department store building west of Chicago. It held a 1,000-seat auditorium, a power plant in the basement and, from 1908 to about 1913, the city\'s public library. The May Company bought the business in 1923 and the store grew to fill the block to Hill Street; it closed in 1986. Later the California Broadway Trade Center, with shops and a garment factory, it was sold in 2014 for a mixed-use scheme that never came, and Wikipedia gives it as empty for about ten years as of 2025.',
  look='A big department store block filling the corner of Broadway and Eighth Street, a contributing building of the Broadway Theater and Commercial District and a Los Angeles Historic-Cultural Monument. Interior not checked; the building is shut.',
  accn='Private and empty; see it from the sidewalks of Broadway, Eighth and Hill streets.',
  links=[W('May Company Building (Los Angeles)'),['Pacific Coast Architecture Database: Hamburger Department Store','https://pcad.lib.washington.edu/building/1897']],
  conf='mixed', brick='?', hours='', arch='Albert C. Martin; Alfred F. Rosenheim', archw='Pacific Coast Architecture Database: A. C. Martin and A. F. Rosenheim, associated architects'),

N('galveston-city-hall-1916','Galveston City Hall','Galveston','tx','civic','standing',29.30084,-94.79518,'exact','view','walk','','1915–1916',
  'Galveston\'s city hall since 1916, on Rosenberg Avenue (25th Street), designed by C. D. Hill and Company, the firm that also drew a city hall for Dallas, in the Italian palazzo manner with a portico. It was meant as part of a City Beautiful civic centre and had a civic auditorium attached, which gave way to a fire station after Hurricane Carla in 1961. The city hall before it, Alfred Muller\'s market hall of 1888 on Market Street, was pulled down in 1966.',
  look='A palazzo-style city hall with its portico on Rosenberg Avenue, listed on the National Register in 1984. Interior not checked.',
  accn='The city\'s offices, at 823 Rosenberg Avenue; seen from the street. Whether the public may walk in and when was not checked.',
  links=[W('City Hall (Galveston, Texas)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84001676']],
  conf='', brick='?', hours='', arch='C. D. Hill & Company', archw='Wikipedia: "The architecture firm of C. D. Hill & Company"; the Register record: "Hill, C. D. et al."'),

N('maryland-block-superior','Maryland Block (Badger Building)','Superior','wi','civic','standing',46.723333,-92.104167,'site','view','walk','','1892',
  'A three-storey brick commercial block of 1892 at 1221 to 1227 Tower Avenue, put up by the Land and River Improvement Company as the town was laid out, with shops below and offices above. It has also been called the Badger Building and the Telegram Building. It was listed on the National Register in 1985, and the Wisconsin Historical Society\'s record gives it as standing.',
  look='A front 100 feet long on Tower Avenue in seven bays parted by two-storey brick pilasters on stone bases, a stone belt course and stone lintels and sills over the windows. The 1985 form found the upper floors intact apart from new windows; the shop fronts and windows have been changed. Interior not checked.',
  accn='Private; see it from Tower Avenue.',
  links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85001468'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/3a9553bf-9404-41cd-8845-e9c2cb2e8d64'],['Wisconsin Historical Society: property record','https://wisconsinhistory.org/Records/Property/HI17834']],
  conf='', brick='?', hours=''),

N('chisana-ghost-town','Chisana','Chisana','ak','town','ruins',62.06588,-142.04309,'area','public','hike','','1913',
  'The camp of Alaska\'s last important gold rush. Gold was found here in May 1913, thousands of stampeders came over rough country that year, and Chisana became known as "the largest log cabin town in the world". The boom was short, but mining went on until 1942. The district, two towns\' remains with tent camps, water ditches, diggings and trails across some 27,000 acres, is listed on the National Register as the Chisana Historic Mining Landscape; in the National Park Service\'s words about twenty-five people live here in summer.',
  look='Decaying log buildings and gold-rush relics scattered round the valley. The Park Service has restored four log buildings in the old townsite: the Woman\'s Jail and three cabins. Leave every relic where it lies.',
  accn='In Wrangell-St. Elias National Park and Preserve, reached only by small plane, mostly from Tok; there is a turf and gravel airstrip. Many of the old buildings are on private land: keep to the marked public easements. The Park Service\'s Too Much Johnson Cabin is a public-use cabin, first come, first served.',
  links=[W('Chisana, Alaska'),['National Park Service: Chisana','https://www.nps.gov/places/chisana.htm'],['National Park Service: Chisana history','https://www.nps.gov/wrst/learn/historyculture/chisana-history.htm']],
  conf='', brick='no', hours=''),
]

PIN_NOTES={
 'jenson-lime-kiln-richfield':'The National Register list point; the marker\'s own position is about 15 m away. Checked on the aerial.',
 'wilderness-road-state-park-ewing':'The park\'s point from Wikipedia; the park covers about 310 acres, so the pin marks the area.',
 'rocky-ford-dam-manhattan':'Moved from the parking point the wildlife agency gives for the fishing area onto the east end of the dam, seen on the 2024 Kansas aerial; the lot is given as the parking point.',
 'may-company-building-broadway-los-angeles':'Wikipedia\'s point for the building, at Broadway and Eighth.',
 'galveston-city-hall-1916':'The street address 823 Rosenberg Avenue looked up in a geocoder; it falls on a large red-roofed building on the aerial, about 60 m from the Register list point.',
 'maryland-block-superior':'The National Register list point on Tower Avenue.',
 'chisana-ghost-town':'Wikipedia\'s point for Chisana, moved about 120 m onto a cluster of buildings beside the airstrip seen on the aerial. The Park Service\'s own point fell in the woods 2.5 km east, where the aerial shows no buildings. Which building is which was not seen.',
}
