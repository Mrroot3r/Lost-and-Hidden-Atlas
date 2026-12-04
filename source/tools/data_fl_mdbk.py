# December 4, 2026: Miami-Dade County, Florida: thirteen places across the county, from downtown Miami and Coral Gables
# to the Redland farm country and Homestead. Florida was the state with the fewest places that nobody held.
# Sources read in this session: the National Park Service's records and nomination forms (tools/form.py), Wikipedia
# articles (tools/wiki_raw.py), and the operators' own pages read with tools/page.py (the Deering Estate,
# the Curtiss Mansion, Plymouth Congregational Church). Nothing was checked on the ground.
from data_b import N
from data_ma import W
BATCH={'key':'fl_mdbk','label':'Miami-Dade County, Florida: thirteen places','added':'2026-12-04 06:31'}

def NPS(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('miami-dade-county-courthouse','Miami-Dade County Courthouse (Dade County Courthouse)','Miami','fl','civic','standing',25.77461,-80.19514,'exact','view','walk','','1925–1928',
  'Built in 1925–28 on Flagler Street at a cost of about $4 million, around the county\'s 1904 limestone courthouse, which was taken apart once the new building rose. At 28 floors and about 360 feet it was the tallest building in Florida and the tallest south of Baltimore. Building stopped at ten storeys when the tower began to sink into the soft ground and the foundation piles had to be strengthened. The top nine floors were the county jail; a prisoner on the 21st floor picked his window lock and let himself down on a fire hose in 1934. It is on the National Register (1989).',
  'A stepped tower in Neoclassical dress with a terra-cotta facade, still the county\'s main civil courthouse. The lobby was restored in the 1980s. Which other rooms survive from 1928 was not checked.',
  'A skyscraper jail that a prisoner climbed out of on a fire hose.',
  'A working court, owned by Miami-Dade County, at 73 West Flagler Street. Public access to the lobby during court hours was not checked. Metered street parking and garages nearby; none checked.',
  [W('Miami-Dade County Courthouse'),NPS('88002983')],
  arch='A. Ten Eyck Brown; August Geiger',archw='National Register record lists Brown and Geiger; Wikipedia says Brown\'s plans were first drawn for Atlanta City Hall',brick='?'),

N('gesu-church-miami','Gesu Church','Miami','fl','worship','standing',25.7759,-80.19159,'exact','view','walk','','1922–1923',
  'The Jesuit parish church of downtown Miami, begun after Father Dufau came in January 1872 and a wooden church was raised on the Wagner family\'s homestead. The 1897 Holy Name church was moved aside and the cornerstone of the present church laid on the same ground on December 10, 1922; Archbishop Fumasoni-Biondi dedicated it on February 1, 1923. It was listed on the National Register in 1974.',
  'A large stuccoed church of about four storeys with an arcaded entrance portico on Doric columns, a stepped three-part tower over the porch and a large rose window; the form calls the style eclectic with a Venetian feeling. Inside are 16 German stained-glass windows, each 6 by 18 feet, showing Bible scenes.',
  'A Venetian-looking Jesuit church with sixteen German windows in downtown Miami.',
  'A parish church, 118 NE 2nd Street. Mass times were not read: its website would not open when this was written. Street parking and garages nearby; none checked.',
  [W('Gesu Church (Miami, Florida)'),NPS('74000617')],
  brick='?'),

N('olympia-theater-miami','Olympia Theater and Office Building','Miami','fl','civic','standing',25.77398,-80.19048,'exact','view','walk','','1925–1926',
  'John Eberson designed it for Paramount as an "atmospheric" theater, with an auditorium made to look like a Spanish garden under a night sky. Building began in May 1925 on the site of an open-air movie house, and it opened on February 18, 1926 as a silent-movie palace; the name was changed to Olympia to suit its Mediterranean style. It went on to vaudeville, talkies, concerts and the performing arts, and was restored in 2009–10. It is one of only four atmospheric theaters left in Florida and is on the National Register (1984).',
  'A Mediterranean Revival theater and office building on Flagler Street, with the theater wing on the east side. The auditorium keeps its proscenium arch, balcony and mezzanine; the 1983 Register photographs show them. Current condition inside was not checked.',
  'A theater built to look like a Spanish garden at night.',
  'A working venue at 174 East Flagler Street; doors open for ticketed shows, and no regular visiting hours were found. Street parking and garages nearby; none checked.',
  [W('Olympia Theater (Miami)'),NPS('84000839')],
  arch='John Eberson',archw='National Register record and Wikipedia',brick='?'),

N('coral-gables-city-hall','Coral Gables City Hall','Coral Gables','fl','civic','standing',25.74932,-80.26345,'exact','view','walk','','1927–1928',
  'The seat of government of the city George Merrick planned as a Spanish-Mediterranean town. Phineas Paist and Harold Steward were the architects and Denman Fink was the artistic advisor. It was finished in 1928 and added to the National Register in 1974.',
  'Three storeys of local limestone with a stuccoed exterior, a tile roof, a three-stage clock tower and a Corinthian colonnade on the east front.',
  'The limestone clock tower at the heart of Merrick\'s planned city.',
  'City-owned, 405 Biltmore Way. Whether the lobby can be visited on weekdays was not checked. Street parking nearby; none checked.',
  [W('Coral Gables City Hall'),NPS('74000616')],
  arch='Phineas Paist; Harold Steward',archw='Wikipedia; the National Register record lists Paist and Denman Fink',brick='no',bcol='none'),

N('coral-gables-congregational-church','Coral Gables Congregational Church','Coral Gables','fl','worship','standing',25.74271,-80.27852,'exact','view','drive','','1923–1924',
  'The first church built in Coral Gables. George Merrick, the city\'s founder and a charter member, gave the ground, and it honours his father, a Congregational minister who had owned the tract. Richard Kiehnel of Kiehnel and Elliott designed it in the Spanish Colonial Revival style; the form reflects the Miami-Biltmore Hotel across the park. It was listed on the National Register in 1978.',
  'A masonry church with stucco and a tile roof on a north-south axis, with a bellcote on the south gable, six small round clerestory windows and later one-storey wings at the north that echo a village of tile-roofed buildings round a tower.',
  'The first church in the City Beautiful, tied to its founder\'s father.',
  'A working church at 3010 DeSoto Boulevard. Service times were not read: its website would not open when this was written. Street parking nearby; none checked.',
  [W('Coral Gables Congregational Church'),NPS('78000937')],
  arch='Kiehnel and Elliott',archw='National Register form',brick='?'),

N('douglas-entrance-coral-gables','Douglas Entrance (La Puerta del Sol)','Coral Gables','fl','landmark','standing',25.7638,-80.25611,'site','view','drive','','1924–1927',
  'A gateway to Coral Gables begun in 1924, in the Mediterranean style of the day, called La Puerta del Sol, the Gate of the Sun. George Merrick spent over a million dollars on it; money troubles stopped it short of completion, and it was later saved and restored through private citizens and professional groups, with the firm of Ferendino, Grafton and Pancoast taking it as their offices. A library was dedicated in its Cathedral Room in 1927. It is on the National Register (1972).',
  'A pair of arched Mediterranean-style buildings at the junction of Douglas Road and the Tamiami Trail. Its present use and whether the public can go inside were not checked.',
  'The unfinished Gate of the Sun at the front door of a planned city.',
  'Seen from the roadside at the junction of Douglas Road and Tamiami Trail (US 41); the form puts it at the entrance to the city. Who owns it now and the parking were not checked.',
  [W('Douglas Entrance'),NPS('72000305')],
  arch='Phineas Paist',archw='Wikipedia (which also names Denman Fink and Walter De Garmo)',brick='?'),

N('plymouth-congregational-church-coconut-grove','Plymouth Congregational Church','Miami (Coconut Grove)','fl','worship','standing',25.72262,-80.24786,'exact','open','walk','','1917',
  'Plymouth Congregational Church began in 1897 as a small chapel; the present church at Devon Road and Main Highway was designed by Clinton MacKenzie and finished in 1917 on land given by George Spalding and George Merrick. Wikipedia says Felix Rebom built it alone with a hatchet, a trowel, a plumb line and a T-square; it was modelled on the old Spanish missions of Mexico. A 1941 guide called it a vine-covered stone building with a basilica-style interior and doors said to have come from a Mexican mission, one with a round cat-hole. It is on the National Register (1974).',
  'A stone mission-style church with a walled garden where weddings are held. What survives inside, beyond what the 1941 guide described, was not checked.',
  'A stone church said to have been built by one man with hand tools.',
  'A working church at 3429 Devon Road, Coconut Grove. Its website lists worship and a calendar but no times came up when the page was read; hours not checked. Street parking nearby; none checked.',
  [W('Plymouth Congregational Church (Miami)'),['Plymouth Congregational Church','https://www.plymouthmiami.org'],NPS('74000615')],
  arch='Clinton MacKenzie',builder='Felix Rebom',archw='Wikipedia and the National Register record (which spells the builder Phillippe Feliz Rebom)',
  hours='?',brick='no',bcol='none'),

N('ransom-school-pagoda-coconut-grove','Ransom School "Pagoda"','Miami (Coconut Grove)','fl','civic','standing',25.72259,-80.24425,'area','view','drive','','1902',
  'A two-storey pine house built in 1902 as the core of the Adirondack-Florida School, which Paul C. Ransom grew out of his Pine Knot Camp (begun 1895 on the site). The Register form calls it the nation\'s first two-campus migratory boarding school: half the school year in Florida, half in New York. The form says it is built in the shape of a Chinese pagoda, the smaller hip-roofed second storey sitting on the first. It is on the National Register (1973) and the school is now Ransom Everglades.',
  'Dade County pine walls, a chimney of brick and coral rock, 39 coral-rock piers under the floor and verandas facing the bay; the form says it held student functions, classes and a museum of the school\'s records and photographs. Its use today was not checked.',
  'A pine pagoda that began a school with a campus in Florida and one in the Adirondacks.',
  'On the private campus of Ransom Everglades School; this is a view-only entry unless the school opens it. Which building on the campus is the Pagoda was not checked. Parking not checked.',
  [W('Ransom Everglades School'),NPS('73000572')],
  brick='some'),

N('silver-palm-schoolhouse-redland','Silver Palm Schoolhouse','Redland','fl','civic','standing',25.55119,-80.44522,'site','view','drive','','1904',
  'Built in 1904 by local residents, the first and largest of seven rural schools in the Redland farm country; the school used the ground floor and the upstairs served as a church and meeting room. A one-room school of about 1902 came before it. The seven were merged into Redland Farm Life School in 1916 and the board sold the building in 1919. It was a boarding house of five apartments in the 1930s, then a family home and for some years a day-care centre. It lost a few porch railings in Hurricane Andrew in 1992 and is on the National Register (1987).',
  'A two-storey wooden schoolhouse with a porch, standing on Silver Palm Drive in the Silver Palm Historic District.',
  'A farm-country school where the upstairs doubled as the church.',
  'A private property in recent accounts: look from the road at Silver Palm Drive (SW 232nd Street) and Newton Road, and do not enter. Owner and present use not checked; parking not checked.',
  [W('Silver Palm Schoolhouse'),NPS('87000581')],
  brick='no',bcol='none'),

N('anderson-general-store-redland','William Anderson General Merchandise Store (Anderson\'s Corner)','Redland','fl','civic','standing',25.55083,-80.44564,'exact','view','drive','','1912',
  'Built in 1912 by a Mr. Rawls for William "Popp" Anderson, who had worked for Henry Flagler, as the general store of the Redland farm community. It sold a wide range of goods until the 1930s, when it was turned into apartments; it was condemned in 1975, reprieved and made the Harvest House restaurant. Hurricane Andrew shifted its second floor in 1992, it was partly restored, and it has stood vacant since. Miami-Dade County designated it a historic building in 1981; it is on the National Register (1977) and was on Dade Heritage Trust\'s list of the county\'s 12 most endangered sites in 2019.',
  'A two-storey wood-frame store at the corner. Condition now is not known beyond the 2019 listing.',
  'A farm-town store left empty after a hurricane.',
  'At 15700 SW 232nd Street. Described as vacant, so view it from the road. Owner not checked; parking not checked.',
  [W('William Anderson General Merchandise Store'),NPS('77000402')],
  builder='Mr. Rawls',archw='Wikipedia and the National Register record',brick='no',bcol='none'),

N('florida-pioneer-museum-florida-city','Florida Pioneer Museum and the Homestead depot','Florida City','fl','rail','standing',25.45715,-80.47806,'exact','open','drive','','1904',
  'The museum is in the Florida East Coast Railway station agent\'s house built in 1904, one of the first two buildings of Homestead, moved to Florida City in the 1960s (the record puts the move at February 6, 1964). The Homestead depot behind it was saved from demolition by local history buffs and moved here in 1976; Hurricane Andrew flattened it to its platform in 1992 and it was rebuilt from the railway\'s drawings. The museum was founded in 1962; the house is on the National Register (1973).',
  'The agent\'s house, built in a style Wikipedia calls Philippine and suited to the climate, now a local history museum, with the rebuilt depot beside it. The depot is owned by the City of Florida City and is not part of the museum.',
  'Homestead\'s first railroad houses, saved from the bulldozer.',
  'Krome Avenue (SR 27), a half mile south of Lucy Street, in Florida City. Opening times were not found: the museum\'s own address did not open, and the one site the search found under its name was not its own. Parking not checked.',
  [W('Florida Pioneer Museum'),NPS('73000574')],
  hours='?',brick='?'),

N('curtiss-mansion-miami-springs','Glenn Curtiss Mansion','Miami Springs','fl','landmark','standing',25.81014,-80.28302,'exact','open','drive','','1925',
  'Designed by Martin Hampton in the Pueblo Revival style and built in 1925 for the aviation pioneer Glenn Curtiss, who developed Hialeah, Opa-locka and Miami Springs. Curtiss lived here with his wife Lena until his death in 1930; she called it Dar-Err-Aha, "House of Happiness". It was the largest of the Pueblo-style houses of Country Club Estates, with a central patio and a lake with flamingos and swans; later it became the Miami Springs Villas. The City of Miami Springs has owned it since 1998 and a volunteer group runs it. It is on the National Register (1985).',
  'A two-storey stuccoed Pueblo Revival house round a patio on the edge of the golf course, restored by the volunteer group. Interior not checked.',
  'An adobe-style mansion built by a pioneer of flight.',
  'At 500 Deer Run, owned by the City of Miami Springs and managed by Curtiss Mansion, Inc. Its site advertises weddings and events and mentions a weekly tour, but gives no day or time; Wikipedia says private tours by arrangement. Parking not checked.',
  [W('Glenn Curtiss Mansion'),['Curtiss Mansion','https://www.curtissmansion.com'],NPS('85003579')],
  arch='Martin L. Hampton',archw='National Register record',hours='?',brick='?'),

N('deering-estate-cutler','Deering Estate (Richmond Cottage and Stone House)','Palmetto Bay (Cutler)','fl','inst','standing',25.61552,-80.30694,'exact','open','drive','','1900–1922',
  'Charles Deering\'s winter home on Biscayne Bay, 444 acres in the old pioneer town of Cutler. The three-storey wooden Richmond Cottage was built by S. Howard Richmond and made a 22-room hotel by 1900, the most southerly on the mainland; Deering bought it in 1916 and in 1922 finished a three-storey Mediterranean Stone House beside it, designed by Phineas Paist and built without a stove (the cooking was done in the cottage), with an elevator. Deering died here in 1927. The state bought the estate in 1985 for $22.5 million. The grounds hold one of the largest virgin coastal hardwood hammocks on the mainland and a prehistoric burial mound.',
  'Two historic houses and outbuildings on a nature preserve. The estate\'s page says the Stone House has been closed to the public since April 28, 2025 for restoration; the rest of the estate stays open, and the Richmond Cottage has been shown dressed for the holidays from November 27 to January 6.',
  'A pioneer hotel and a stoveless villa on a bayfront hammock.',
  'Owned by the State of Florida and run by Miami-Dade County Parks, at 16701 SW 72nd Avenue. A mapped lot is on SW 72nd Avenue. Regular opening times and prices were not found on the page that opened; hours not checked.',
  [W('Charles Deering Estate'),['Deering Estate','https://www.deeringestate.org']],
  th=[25.61467,-80.30865],thn='Deering Estate parking lot, SW 72nd Avenue',
  arch='Phineas Paist',archw='Wikipedia (the Stone House)',hours='?',brick='?'),

]

PIN_NOTES={
 'miami-dade-county-courthouse':'The Register point (25.77461, -80.19514), checked on the aerial.',
 'gesu-church-miami':'The Esri address point for 118 NE 2nd Street.',
 'olympia-theater-miami':'The Register point, a short way from the Flagler Street front.',
 'coral-gables-city-hall':'The Register point for 405 Biltmore Way, moved 80 m north onto the clock tower seen on the aerial.',
 'coral-gables-congregational-church':'The Register point for 3010 DeSoto Boulevard, moved 44 m onto the church roof seen on the aerial.',
 'douglas-entrance-coral-gables':'The Register point at Douglas Road and the Tamiami Trail, moved 36 m onto the arched building seen on the aerial.',
 'plymouth-congregational-church-coconut-grove':'The Esri address point for 3429 Devon Road; the Register list\'s own point was about 1 km east of the church.',
 'ransom-school-pagoda-coconut-grove':'The Esri address point for the school, 3575 Main Highway; the Register point lay in Biscayne Bay, so the pin marks the campus, not the house.',
 'silver-palm-schoolhouse-redland':'The Esri address point for 15655 SW 232nd Street; the Wikipedia point lay 40 m south on the road.',
 'anderson-general-store-redland':'The Esri address point for 15700 SW 232nd Street.',
 'florida-pioneer-museum-florida-city':'The OpenStreetMap point for the museum; the Register point lay 180 m south in an empty field.',
 'curtiss-mansion-miami-springs':'The Esri address point for 500 Deer Run; the Wikipedia point lay on the golf course.',
 'deering-estate-cutler':'The Wikipedia point, moved 48 m west onto the house seen on the aerial.',
}
