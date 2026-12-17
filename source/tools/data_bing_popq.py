# Binghamton and Port Dickinson, New York (Broome County): National Register listings the Atlas did not yet have.
# The Kilmer family's Swamp Root fortune (Jonas M. Kilmer's mansion and the 1903 laboratory building), the First Ward's
# immigrant and factory buildings (the Lithuanian National Association Hall, the Endicott-Johnson clinic, the General Cigar /
# Ansco camera factory and Ansco's Charles Street plant, the Slovak parish school), the Cameo Theatre, the Marlborough hotel,
# three West Side houses (General Edward F. Jones, J. Stuart Wells, Alfred Dunk), Emmanuel Evangelical church, the
# Binghamton Railway Company's State Street complex, Spring Forest Cemetery and the Bevier-Wright House in Port Dickinson.
# Read from Wikipedia, the National Register records and forms (the Park Service's copies of the Lithuanian hall and the
# clinic, the National Archives' copy of the Kilmer House form, Broome County's industrial survey for the Ansco buildings),
# the City of Binghamton's list of its Register properties, the Friends of Kilmer Mansion, Clio, WSKG, WICZ, WNBF,
# Cinema Treasures, Yahoo News (2025), the Community Preservation Corporation and HMdb.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
REG = W('National Register of Historic Places listings in Broome County, New York')
MPS = ['Broome County industrial resources survey: individual Register forms (Ansco buildings)', 'https://gis.broomecountyny.gov/website/gisweb/docs/MRS/(6)%2011-014%20Broome%20County%20MPS%20-%20Section%204.0%20Individual%20NR%20Forms.pdf']

BATCH={'key':'bing_popq','label':'Binghamton, New York','added':'2026-12-17 16:42'}

PLACES=[
N('kilmer-mansion-binghamton','Jonas M. Kilmer House (Kilmer Mansion)','Binghamton','cny','landmark','standing',42.09243,-75.92146,'site','open','drive','','1898',
  'Jonas M. Kilmer came from New York City to help his brother Andral sell Swamp Root, a patent "Kidney, Liver and Bladder Cure" that made the family very rich, and in 1898 he and his wife Julia Sharpe Kilmer built this house on Riverside Drive to designs by the architect C. Edward Vosbury, one of three Vosbury houses put up on the block between 1896 and 1898. Their son Willis Sharpe Kilmer made Swamp Root a household name and bred the 1928 Kentucky Derby winner Reigh Count; his Sun Briar Court racing stables stood behind the houses until 1952. The other mansions are gone; Jane Kilmer Ellison sold this one to Temple Concord in 1950, and the congregation added a synagogue on its west side in 1964.',
  look='A big 3½-story house mostly of stone, with gables of many sizes faced in glazed ceramic tile, turrets, and a high hipped roof; the towers on the east side keep terra cotta tile roofs with flared eaves. Inside, the Register form describes a central hall with an arcaded stair, a grand parlor with exposed beams and a Renaissance-style overmantel, a panelled dining room with built-in cabinets, a small parlor with an oval ceiling mural, and a third-floor ballroom later partitioned into classrooms. The 1964 synagogue wing joins it through the old porte-cochere; the carriage house was pulled down in 1955.',
  hook='The house that Swamp Root built, open for tours a few weekends a month.',
  accn='Temple Concord has been steward of the house since 1950, and the Friends of Kilmer Mansion run guided tours (their own pages): select weekends, once or twice a month, $12, reservations at least 24 hours ahead through their events calendar; the first floor is reached by a ramp at the back, the upper floors by stairs only. At other times it is part of an active synagogue at 9 Riverside Drive: look from the street. Parking not checked.',
  links=[W('Jonas M. Kilmer House'), NR('06000885','Kilmer, Jonas M., House'), ['National Register nomination: Jonas M. Kilmer House (National Archives copy)','https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/06000885.pdf'], ['Friends of Kilmer Mansion: history','https://kilmermansion.org/kilmer-mansion/history/'], ['Friends of Kilmer Mansion: tours','https://kilmermansion.org/experience/tours/'], W('Willis Sharpe Kilmer')],
  conf=None, th=None, thn=None, brick='no', hours='Guided tours on select weekends, once or twice a month, by reservation',
  arch='Charles Edward Vosbury', archw='National Register record (architect Vosbury, Charles Edward) and the nomination (C. Edward Vosbury)'),

N('kilmer-building-binghamton','Kilmer Building (the Swamp Root laboratory)','Binghamton','cny','industry','standing',42.10333,-75.90916,'exact','view','drive','','1903',
  'In 1903 the Kilmers built this six-story building at Lewis and Chenango Streets as the manufacturing plant and headquarters for Dr. Kilmer\'s Swamp Root, a mixture of herbs, oils and grain alcohol sold as a kidney, liver and bladder cure; Clio calls it Binghamton\'s first skyscraper. The patent medicine trade fell off after the Pure Food and Drug Act of 1906. The Lander Company later made and bottled perfume here, and after nearly twenty years empty the building was bought and renovated in 2004.',
  look='A six-story white building, described in 1917 as fireproof, with columns of solid marble, hand-carved mouldings, cornices and ceiling, and a marble mosaic floor. Shops and a restaurant use the ground floor; the restaurant is called Remlik\'s, which is Kilmer spelled backwards, as Willis Kilmer named his yacht. It stands in the Railroad Terminal Historic District, a block from the Lackawanna railroad station.',
  hook='Binghamton\'s first skyscraper was a patent-medicine factory.',
  accn='Privately owned, at 31 Lewis Street at Chenango Street. The jewelry store and restaurant on the ground floor are open to customers; their hours were not checked. The upper floors are private: look from the street.',
  links=[['Clio: Kilmer Building','https://theclio.com/tour/399/12'], ['WSKG: Swamp Root assembly line (2016)','https://www.wskg.org/history/2016-04-14/swamp-root-assembly-line-tbt'], W('Willis Sharpe Kilmer'), W('Railroad Terminal Historic District (Binghamton, New York)')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='binghamton-dlw-station: the station is its own building a block to the east'),

N('cameo-theatre-binghamton','Cameo Theatre','Binghamton','cny','civic','standing',42.10763,-75.88356,'exact','view','drive','','1928',
  'A one-screen neighbourhood movie house on Robinson Street on the East Side, which opened on April 21, 1928, with 740 seats. Ken and Fran Robinson ran it from 1954 and bought it in 1957; later it passed through the Carroll\'s, CinemaNational, USA Cinemas and Loews chains, Loews closed it in 1993, and an independent operator reopened it for a time. Cinema Treasures says it closed for good in 2002; Yahoo News (2025) says it has been empty since the 1990s. It is listed on the National Register, and in February 2025 the Broome County Urban League and the owner announced plans to make it the Cameo Center for Community Engagement, with a comedy room, a day care, offices, a cafe and two apartments.',
  look='The old theatre front on Robinson Street; Cinema Treasures says the lobby had a birdcage-style box office, and a 2018 comment there described it as boarded up with peeling paint. Not open inside.',
  hook='A 1928 East Side movie house waiting to become a community center.',
  accn='Privately owned, at 234 Robinson Street; empty while plans for its reuse go ahead (2025). Look from the sidewalk.',
  links=[['Cinema Treasures: Cameo Theatre','https://cinematreasures.org/theaters/10411'], ['Yahoo News (February 2025): Cameo Theater to become a community space','https://www.yahoo.com/news/local-entrepreneur-converting-cameo-theater-221040553.html'], REG],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('ansco-camera-factory-binghamton','General Cigar Company / Ansco Camera Factory (Ansco Lofts)','Binghamton','cny','industry','standing',42.11112,-75.94227,'site','view','drive','','1927–1977',
  'Binghamton was a cigar city: by the late 1880s nearly 50 cigar firms employed some 6,000 people. The General Cigar Company broke ground for this plant on June 15, 1927, and opened it on May 5, 1928, billed as one of the largest and most modern cigar factories of its day; a planned sister factory was never built because of the Depression, and General Cigar left about 1936. Ansco bought it in 1937 and moved its camera making here from Johnson City, adding a wing in 1950; the plant closed about 1977, when GAF left consumer photography. Paulus Development turned it into 100 loft apartments with commercial space on the ground floor; its completion was celebrated in 2023.',
  look='A four-story factory about 402 feet long and 62 wide, of brick over a steel frame on a raised concrete foundation, with a concrete belt course, concrete pilasters, a tan stone surround at the main door, big industrial steel windows and a steel-framed cylindrical water tank of 40,000 gallons on the roof; a one-story brick power house stands beside it. The redevelopment kept the oversized factory windows, steel beams and the building\'s signs.',
  hook='Cigars, then cameras, then lofts: one long factory in the First Ward.',
  accn='Privately owned apartments with commercial space on the ground floor, at 16 Emma Street. Look from Emma Street; the apartments are private homes.',
  links=[W('General Cigar Company–Ansco Camera Factory Building'), NR('12000532','General Cigar Company--Ansco Camera Factory Building'), MPS, ['Community Preservation Corporation: Ansco Camera Factory lofts (2023)','https://communityp.com/?p=16621']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Alfred Freeman', builder='Bowie-Clark Construction Co.', archw='National Register record (Freeman, Alfred; Bowie-Clark Construction Co.) and the Register form in the county survey (Alfred Freeman, General Cigar\'s own architect; Bowie-Clark Construction Co. of Binghamton, contractor)'),

N('ansco-charles-street-factory-binghamton','Ansco Company Charles Street Factory Buildings','Binghamton','cny','industry','standing',42.10694,-75.93111,'area','view','drive','','1910–1954',
  'Ansco made photographic film and paper here, and kept administrative and research offices at the plant. Two early factory buildings went up in 1910–1911 and a warehouse in 1953–1954; Ansco also put up reinforced concrete buildings here in the mid-1930s. The firm later went by Agfa-Ansco, General Aniline and Film (GAF) and Anitec; the county survey of about 2011 found the buildings in use for industrial storage.',
  look='The larger factory is a three-story brick building of heavy timber framing, about 45 by 230 feet; the power house is two stories, of reinforced concrete, steel and brick, about 60 feet square. Present use not checked beyond the survey; interior not checked.',
  hook='Where Binghamton made photographic paper.',
  accn='Privately owned, at 15 and 17 Charles Street and 219 Clinton Street. Look from the street.',
  links=[W('Ansco Company Charles Street Factory Buildings'), NR('12000531','Ansco Company Charles Street Factory Buildings'), MPS],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Frank W. O\'Connell Inc.', archw='National Register record: O\'Connell, Frank W. Inc., contractor'),

N('lithuanian-national-association-hall-binghamton','Lithuanian National Association Hall (Tri-Cities Opera)','Binghamton','cny','civic','standing',42.10985,-75.93666,'exact','view','drive','','1917–1964',
  'Lithuanians came to Binghamton\'s First Ward from the 1880s, drawn by the city\'s growing industries. St. Joseph\'s Lithuanian Society bought this lot in 1911 and began a church, but gave it up in 1917 and sold the work in progress; the Lithuanian National Association built its hall that year on the church\'s foundation, the Register form says. For nearly fifty years it held concerts, plays and mass meetings, many about Lithuanian independence and socialism; in 1964 the association sold it to the Tri-Cities Opera, which still uses it.',
  look='A two-story hall 50 by 115 feet with a symmetrical front of buff brick, a broad Romanesque arch over the double doors, small diamond-patterned stone inserts in a brick band under the eave, and a stepped gable with "Lithuanian Nat\'l Association" in a panel; the long side walls are red brick. No architect is known. The Endicott-Johnson clinic is next door to the east.',
  hook='An immigrant hall of 1917 that became an opera house.',
  accn='Owned by the Tri-Cities Opera, 315 Clinton Street; its performances and hours were not checked. Look from Clinton Street.',
  links=[W('Lithuanian National Association Hall'), NR('15000673','Lithuanian National Association Hall'), ['National Register form: Lithuanian National Association Hall','https://npgallery.nps.gov/GetAsset/6fb15745-04d9-48cb-85f2-dcec28f44a13']],
  conf=None, th=None, thn=None, brick='some', bcol='mixed', hours='',
  apart='ej-medical-clinic-binghamton: the clinic is the next building to the east'),

N('ej-medical-clinic-binghamton','Endicott-Johnson Medical Clinic (E-J Workers Hospital)','Binghamton','cny','inst','standing',42.10944,-75.93608,'exact','view','drive','','1928–1942',
  'George F. Johnson\'s Endicott-Johnson shoe company gave its workers medical and dental care as part of its "Square Deal", and built this Medical Relief building in the First Ward, where many of them lived; the Register form says 1928, WNBF says 1925. The company closed it in 1942 and sold it in 1946 to Wilson Memorial Hospital, which used it as an annex; New York State bought it in 1967 as a day care center for the Binghamton Psychiatric Center, and it then stood empty for years. The First Ward Action Council turned it into 20 apartments for seniors, with work under way in December 2017.',
  look='A two-story, T-shaped red brick building on a steel frame, with a cast-stone belt course and cornice, granite window sills, and a one-story entrance porch with granite piers. The old rooftop sign "E-J Workers Hospital" was uncovered in the renovation (WNBF, 2017).',
  hook='A shoe company\'s free clinic for its workers, now senior apartments.',
  accn='Apartments of the First Ward Action Council at 305 Clinton Street (WNBF, 2017): private homes, look from the street.',
  links=[W('Endicott-Johnson Medical Clinic'), NR('15000672','Endicott--Johnson Medical Clinic'), ['National Register form: Endicott-Johnson Medical Clinic','https://npgallery.nps.gov/GetAsset/75fe00c0-d255-43f2-81fa-122d92395547'], ['WNBF (December 2017): former Endicott Johnson building converted to apartments','https://wnbf.com/former-endicott-johnson-building-converted-to-apartments/']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  apart='lithuanian-national-association-hall-binghamton: the hall is the next building to the west'),

N('marlborough-building-binghamton','Marlborough Building (Marlborough Hotel)','Binghamton','cny','hotel','standing',42.10497,-75.92191,'exact','view','drive','','1914',
  'Built in 1914 as a hotel, to designs by T. I. Lacey & Son of Binghamton, with the State Bank of Binghamton on the ground floor until 1930. It was also the State Hotel and the Marble Grill; from the 1940s to the 1990s shops used the ground floor, with apartments above.',
  look='A three-story, five-bay commercial building with a stepped parapet and a cast cartouche ornamented with foliage, flanked by cast stone foliage; a one-story addition and stacked porches project from the rear. Interior not checked.',
  accn='Privately owned, at 81 Clinton Street. Present use not checked: look from the street.',
  links=[W('Marlborough Building'), NR('08000036','Marlborough Building')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='T. I. Lacey & Son', archw='National Register record (Lacey, T.I. & Sons) and Wikipedia (T. I. Lacey & Son)'),

N('edward-f-jones-house-binghamton','Gen. Edward F. Jones House','Binghamton','cny','landmark','standing',42.09948,-75.92649,'exact','view','drive','','1872',
  'Edward F. Jones commanded the 6th Massachusetts Militia on its march through Baltimore, which sparked the first bloodshed of the Civil War, then moved to Binghamton and made scales. He became known as "Jones of Binghamton" for his advertising slogan "Jones, he pays the freight", meaning buyers paid no delivery charge, and was Lieutenant Governor of New York from 1886 to 1891. This house of 1872 was part of the estate he had put together by 1883.',
  look='A large 2½-story Queen Anne house of mixed materials: a brick foundation and first floor, with upper stories of wood in shingle, beaded board and clapboard. Use today not checked; interior not checked.',
  hook='Home of the scale maker who paid the freight.',
  accn='At 9 Asbury Court on the West Side; private property, look from the street.',
  links=[W('Gen. Edward F. Jones House'), NR('05000020','Jones, Gen. Edward F., House'), W('Edward F. Jones')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('j-stuart-wells-house-binghamton','J. Stuart Wells House (Parsons Funeral Home)','Binghamton','cny','landmark','standing',42.09943,-75.92264,'exact','view','drive','','1867–1870',
  'A brick house built in 1867–1870 for J. Stuart Wells to designs by Isaac G. Perry, whom Wikipedia calls a noted New York State architect. It was enlarged in the 1940s and 1950s and is now the Ernest H. Parsons Funeral Home.',
  look='A 2½-story brick house on a cut stone foundation under a hipped, cross-gabled roof, with a wrap-around porch, and a two-story brick carriage house on the lot. Interior not checked.',
  accn='A working funeral home at 71 Main Street; look from the street and do not intrude on services.',
  links=[W('J. Stuart Wells House'), NR('09000628','Wells, J. Stuart, House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Isaac G. Perry', archw='National Register record (architect Perry, Isaac) and Wikipedia (designed by Isaac G. Perry)'),

N('alfred-dunk-house-binghamton','Alfred Dunk House (Brinker House)','Binghamton','cny','landmark','standing',42.10033,-75.90777,'exact','view','drive','','1853–1854',
  'A Carpenter Gothic house built in about 1853 or 1854 for Alfred Dunk, who went on to found the Binghamton Iron Works; in 1889 he put up a commercial building at 140–144 Court Street, about a block away, which also survives.',
  look='A two-story wood-frame house with an attic over a stone basement, marked by the very steep pitch of its front gable, its scroll-sawn bargeboards and the original finial and pendant at the peak. Interior not checked.',
  hook='A steep Gothic gable downtown, older than the city.',
  accn='At 4 Pine Street, downtown; private, look from the street.',
  links=[W('Alfred Dunk House'), NR('85000593','Dunk, Alfred, House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('sts-cyril-methodius-school-binghamton','Saints Cyril and Methodius Slovak School (Schoolhouse Apartments)','Binghamton','cny','civic','standing',42.10586,-75.92453,'exact','view','drive','','1910',
  'The parish school of Binghamton\'s Slovak Catholic parish, built in 1910 to designs by the Binghamton firm T. I. Lacey & Son. It is now the Schoolhouse Apartments.',
  look='A two-story brick school over a raised basement, on a steel frame, 85 feet wide and 45 deep. Interior not checked.',
  accn='Apartments at 144–146 Clinton Street; private homes, look from the street.',
  links=[W('Saints Cyril and Methodius Slovak Roman Catholic School'), NR('07000095','Saints Cyril and Methodius Slovak Roman Catholic School')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='T. I. Lacey & Son', archw='National Register record (Lacey, T.I., and Sons) and Wikipedia (T. I. Lacey & Son)'),

N('bevier-wright-house-port-dickinson','Bevier-Wright House','Port Dickinson','cny','landmark','standing',42.13745,-75.89537,'exact','view','drive','','about 1853',
  'A Greek Revival farmhouse of about 1853 on Chenango Street in Port Dickinson, built in three parts, with its barn.',
  look='A frame house of a two-story main block three bays by two, a narrower two-story cross-gabled wing three bays deep, and a 1½-story rear wing; a 1½-story gable-roofed barn stands on the lot. Interior not checked.',
  accn='At 776 Chenango Street; private, look from the street.',
  links=[W('Bevier-Wright House'), NR('08000446','Bevier--Wright House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('spring-forest-cemetery-binghamton','Spring Forest Cemetery','Binghamton','cny','burial','standing',42.11071,-75.92478,'site','view','walk','cemeteries','1866',
  'Founded in 1866, the first of the region\'s park-like cemeteries (WICZ), laid out as a rural cemetery by the landscape designer Howard Daniels (The Cultural Landscape Foundation). Joshua Whitney Sr. and Jr., who shaped early Binghamton, are here (the elder moved from Philadelphia), beside the family obelisk and his original headstone; so are the architect Isaac G. Perry, who designed the Mygatt Street gates, Sherman Phelps, and Daniel Dickinson, former mayor, state senator and 1864 vice-presidential contender. Victims of the Binghamton Clothing Company fire of July 22, 1913, are buried in a circle round their monument, and remains from the old Alms House burial ground, found when Interstate 81 was built, lie under a mass-grave marker.',
  look='Winding drives and old monuments: the Whitney obelisk, the large Dickinson monument, Perry\'s gates on Mygatt Street, and the 1913 fire memorial put up by the City of Binghamton, which names twenty victims and says twenty-one unidentified victims are buried there (WICZ counts 18 women round the monument).',
  hook='Perry\'s gates, the city\'s founders and the 1913 clothing factory fire.',
  accn='The main gate is on Mygatt Street (51 Mygatt Street is the address HMdb gives); the fire memorial is reached from Saint Cyril Avenue. Who owns it and its visiting rules and hours were not read on any page of the cemetery\'s own; WICZ says the historian Gerry Smith leads tours. It is a working cemetery: check before walking the grounds, and keep to the drives.',
  links=[['WICZ: Spring Forest Cemetery, a walk through Binghamton\'s past','https://www.wicz.com/story/40628169/spring-forest-cemetery-a-walk-through-binghamtons-past'], ['The Cultural Landscape Foundation: Spring Forest Cemetery','https://www.tclf.org/landscapes/spring-forest-cemetery'], ['HMdb: 1913 Binghamton Clothing Company Fire Victims','https://www.hmdb.org/m.asp?m=256771']],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='Howard Daniels; Isaac G. Perry', archw='The Cultural Landscape Foundation (designer Howard Daniels) and WICZ (Isaac Perry, architect who designed the Mygatt Street gates)'),

N('emmanuel-evangelical-church-binghamton','Emmanuel Church of the Evangelical Association (Our Free Will Baptist Church)','Binghamton','cny','worship','standing',42.09743,-75.91764,'exact','view','drive','','1884',
  'Built in 1884 for Binghamton\'s Emmanuel congregation of the Evangelical Association, later Emmanuel Evangelical United Brethren; the stone siding was added about 1952, when a rear addition was built. It is now Our Free Will Baptist Church.',
  look='A wood-frame church three bays wide and seven deep on a stone foundation, two stories tall at the front and four at the sides and back where the ground drops away, with a steep gable roof, an engaged bell tower and variegated random ashlar stone siding of about 1952. Interior not checked.',
  accn='An active church at 80 Front Street; its service times were not read. Look from Front Street.',
  links=[W('Emmanuel Church of the Evangelical Association of Binghamton'), NR('09000941','Emmanuel Church of the Evangelical Association of Binghamton')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('binghamton-railway-company-complex','Binghamton Railway Company Complex','Binghamton','cny','rail','standing',42.10667,-75.90905,'site','view','drive','','1893–1937',
  'A railway company\'s complex on State Street, built from 1893 according to Wikipedia; the Register record gives 1893, 1906 and 1937 as its significant years. It was listed on the National Register in 2006 for its transportation history and architecture; no description of the buildings was read.',
  look='The Register counts one contributing building on about 1.4 acres at 375 State Street. Its present use and the interior were not checked.',
  accn='Privately owned, at 375 State Street just north of downtown. Look from the street.',
  links=[W('Binghamton Railway Company Complex'), NR('06001076','Binghamton Railway Company Complex')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'kilmer-mansion-binghamton':'OpenStreetMap point for Temple Concord at 9 Riverside Drive; the aerial shows an irregular dark-roofed building there, beside a large white flat-roofed building to the east, so site only.',
 'kilmer-building-binghamton':'OpenStreetMap building for 31 Lewis Street (Remlik\'s restaurant), at Lewis and Chenango Streets.',
 'cameo-theatre-binghamton':'OpenStreetMap address point for 234 Robinson Street (Cinema Treasures address); the Register list point is 30 m away.',
 'ansco-camera-factory-binghamton':'OpenStreetMap building for 16 Emma Street, the long factory.',
 'ansco-charles-street-factory-binghamton':'Wikipedia point for the Charles Street plant (the Register gives no position); area only.',
 'lithuanian-national-association-hall-binghamton':'OpenStreetMap building tagged Tri Cities Opera, 315 Clinton Street.',
 'ej-medical-clinic-binghamton':'OpenStreetMap building for 305 Clinton Street.',
 'marlborough-building-binghamton':'OpenStreetMap address point for 81 Clinton Street.',
 'edward-f-jones-house-binghamton':'OpenStreetMap building for 9 Asbury Court.',
 'j-stuart-wells-house-binghamton':'OpenStreetMap building for 71 Main Street.',
 'alfred-dunk-house-binghamton':'OpenStreetMap address point for 4 Pine Street; the Register list point is 1 km east and wrong.',
 'sts-cyril-methodius-school-binghamton':'OpenStreetMap building tagged Schoolhouse Apartments, 144 Clinton Street.',
 'bevier-wright-house-port-dickinson':'OpenStreetMap address point for 776 Chenango Street.',
 'spring-forest-cemetery-binghamton':'Moved from the middle of the OpenStreetMap cemetery outline, which fell in trees, onto rows of headstones beside a drive seen on the leaf-off aerial; the gate is on Mygatt Street.',
 'emmanuel-evangelical-church-binghamton':'OpenStreetMap address point for 80 Front Street.',
 'binghamton-railway-company-complex':'OpenStreetMap address point for 375 State Street; the aerial shows a large flat-roofed building there beside an electric substation yard.',
}
