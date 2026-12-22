# Maryland county courthouses the Atlas did not have: Oakland, Cumberland, Hagerstown, Rockville, Towson, Ellicott City, Elkton, Centreville,
# Denton, Easton and Salisbury. Read from the National Register forms that open, SAH Archipedia, courthouses.co, the Maryland courts' own history
# pages and the pages named at each place.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def SA(n): return ['SAH Archipedia (Buildings of Maryland)', 'https://sah-archipedia.org/node/' + n]
def CO(n): return ['Courthouses.co', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_md','label':'County courthouses, Maryland','added':'2026-12-22 15:33'}

PLACES=[
N('garrett-county-courthouse-oakland','Garrett County Courthouse','Oakland','md','gov','standing',39.40751,-79.40666,'exact','view','drive','','1907–1908',
  'A mountain county\'s courthouse by a man who specialized in them. James Riely Gordon had made his name with courthouses in Texas, then moved to New York; he won this job by promising to keep it under $70,000, and one account gives the final figure as $60,692. It was built in 1907 and 1908 in place of an 1877 courthouse the county had outgrown.',
  look='A cross-shaped building of Indiana limestone and buff pressed brick on a rise in the middle of town, with a big dome and an eagle on top of it. The west porch has four columns and a clock in its pediment. Inside the dome, by the architectural guide, is a ring of oval skylights hung with glazed terra-cotta garlands. The grand outside stair and terraces were taken away about 1977; the plaza in front is the roof of the offices and jail put in their place.',
  hook='A courthouse specialist\'s domed temple in the Maryland mountains.',
  accn='A working county courthouse at 203 South 3rd Street, at East Alder Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Garrett County Courthouse'), SA('85736'), CO('18486'), NR('75000899','Garrett County Courthouse')],
  brick='no', bcol='buff',
  arch='James Riely Gordon; Tracy & Swartwout', builder='W. A. Liller', archw='SAH Archipedia; Courthouses.co (contractor)'),

N('allegany-county-courthouse-cumberland','Allegany County Courthouse','Cumberland','md','gov','standing',39.65073,-78.76693,'exact','view','drive','','1893–1894',
  'It stands on the ground of old Fort Cumberland, above the Potomac and Wills Creek. The courthouse before it burned on January 5, 1893, with nothing saved but the vaults; the cornerstone of this one was laid on October 5 of the same year. Wright Butler, a local man in his mid-twenties, designed it, borrowing from two of H. H. Richardson\'s most famous buildings, the courthouse in Pittsburgh and Trinity Church in Boston. It cost $97,000 and was his first big job.',
  look='Four stories of red brick heavily trimmed with sandstone, with a tall square corner tower, turrets and a steep point. The roof is slate in bands of red and gray. The round entrance arch is richly carved, though the doors in it are modern. Later brick wings of 1916 and 1925 stand well back on each side. Inside there is oak paneling.',
  hook='The county burned out in January 1893 and laid the new cornerstone by October.',
  accn='A working county courthouse at 30 Washington Street, at the top of the hill in the historic district; the grounds are public. Visiting hours were not checked.',
  links=[W('Allegany County Courthouse'), SA('85488'), CO('18450'), ['Maryland courts: the historic courthouse','https://www.mdcourts.gov/clerks/allegany/histcthouse']],
  brick='yes', bcol='red',
  arch='Wright Butler', builder='Garber Brothers', archw='SAH Archipedia; Courthouses.co (contractor)'),

N('washington-county-courthouse-hagerstown','Washington County Courthouse','Hagerstown','md','gov','standing',39.64271,-77.72273,'exact','view','drive','','1872–1874',
  'The courthouse on this corner before it was the work of Benjamin Henry Latrobe, an architect of the United States Capitol, and it burned on December 6, 1871. H. A. and J. P. Simms of Philadelphia designed the replacement; the cornerstone was laid on October 9, 1872 and the building dedicated in 1874. Limestone from Latrobe\'s courthouse went into the foundations, so a little of his building is still here.',
  look='A two-story red-brick block, seven windows wide, with brownstone trim, a mansard roof and a tower over the entrance that carries the state seal. The heavy cornice looks like carved stone and is galvanized iron. Interior not checked.',
  hook='Its foundations are made from the ruins of a courthouse by a U.S. Capitol architect.',
  accn='A working county courthouse at 95 West Washington Street, on the corner of Summit Avenue; seen from the street. Visiting hours were not checked.',
  links=[W('Washington County Courthouse (Maryland)'), NF('1b7a1a68-8997-4d96-808e-926f68d480ce'), NR('74000976','Washington County Courthouse')],
  brick='yes', bcol='red',
  arch='H. A. & J. P. Simms', builder='Robert C. Thornburg', archw='National Register form'),

N('montgomery-county-courthouses-rockville','Montgomery County\'s Red Brick and Grey Courthouses','Rockville','md','gov','standing',39.08358,-77.15152,'exact','view','drive','','1891 and 1931',
  'Two courthouses from two ages, joined back to back. The Red Brick Courthouse was finished in 1891 to designs by Frank E. Davis of Baltimore, at about $45,000. Rockville was then known as a "Gretna Green": as many as 150 couples a month were married at the courthouse. From 1922 to 1926 the town\'s fire engine was kept in the building. The Grey Courthouse was added in 1931 when the county had outgrown the red one.',
  look='The older building is pressed red brick trimmed with dark Seneca sandstone on a granite base, with a six-story tower and stained glass; the form describes a courtroom with a vaulted ceiling 25 feet high. The newer one is pale Indiana limestone with six Ionic columns, and its name and date, 1931, cut above them. A brick link connects the two.',
  hook='Red Victorian castle on one side, white Roman temple on the other.',
  accn='Public buildings on Courthouse Square in the middle of Rockville; the square is open. Visiting hours were not checked.',
  links=[W('Montgomery County Circuit Courthouses'), NF('6747eca4-afcd-49e6-ada8-33d3fd047cd3'), NR('86003352','Montgomery County Courthouse Historic District')],
  brick='yes', bcol='red',
  arch='Frank E. Davis; Delos H. Smith; Thomas H. Edwards', builder='Thomas P. Johns; J. J. McDevitt Company', archw='National Register form'),

N('baltimore-county-courthouse-towson','Baltimore County Courthouse','Towson','md','gov','standing',39.40046,-76.60631,'exact','view','drive','','1854–1855',
  'When Baltimore City cut itself off from Baltimore County in 1851, the county was left without a courthouse, and Towson won it. Dixon, Balbirnie & Dixon designed the building. John Ridgely of Hampton, the great house three miles north, gave the county a forty-acre farm, and the cupola is almost a direct copy of the one on his roof. It was started in 1854 and finished in 1855, and has been enlarged three times, in 1910, 1925 and 1958, without losing its front. It cost $30,000.',
  look='A two-story building of sandstone and marble with a Greek porch of fluted Doric columns and a cupola under a copper dome, now in the shape of a letter H, on a tree-shaded green. The wings of 1910 use the same stone and the same windows. Interior not checked.',
  hook='Its cupola was copied from the roof of a nearby mansion.',
  accn='Working county offices at 400 Washington Avenue; the grounds are public. Visiting hours were not checked.',
  links=[W('Baltimore County Circuit Courthouses'), NF('b04f1196-9430-4b51-b372-a24a9a18dbae'), NR('72000569','Baltimore County Courthouse')],
  brick='no', bcol='none',
  arch='Dixon, Balbirnie & Dixon; Baldwin & Pennington', archw='National Register form'),

N('howard-county-courthouse-ellicott-city','Old Howard County Courthouse (Capitoline Center)','Ellicott City','md','gov','standing',39.26848,-76.7984,'site','open','drive','','1840–1843',
  'A granite courthouse on a hill once named Capitoline Hill and nicknamed Mount Misery, most likely for the pain of hauling granite blocks up it. It was built between 1840 and 1843, and the first court sat in September 1843; another account dates it a year later. Samuel Harris is usually given as the architect and Charles Timanus as the builder, though one record gives Timanus the design as well. The courts moved out in 2021, and after a rebuilding of about $20 million it opened again in March 2026 as an arts and community center.',
  look='A two-story temple of gray granite with an eight-sided lantern and a gilded dome in the middle of the roof. A wing of 1938 and much larger ones of the 1980s are joined to it. Inside now are two galleries, artists\' studios and a small theater.',
  hook='A granite courthouse from 1843 that reopened in 2026 full of artists.',
  accn='The county\'s Capitoline Center, 8360 Court Avenue; park in the Court House Lot off Court House Drive.',
  hours='Monday to Friday 9 a.m. to 6 p.m.; Saturday 10 a.m. to 4 p.m. and Sunday noon to 4 p.m. for rentals; closed on major holidays',
  links=[W('Howard County Courthouse (Maryland)'), ['Howard County: Capitoline Center','https://www.howardcountymd.gov/capitoline-center'], ['Maryland Historical Trust: HO-51','https://apps.mht.maryland.gov/medusa/PDF/Howard/HO-51.pdf'], ['Patch: the Capitoline Center opens (2026)','https://new.patch.com/maryland/ellicottcity/leaders-celebrate-opening-capitoline-center'], CO('34343')],
  conf='mixed', brick='no', bcol='none',
  arch='Samuel Harris', builder='Charles Timanus', archw='Maryland Historical Trust record; Courthouses.co'),

N('cecil-county-courthouse-elkton','Cecil County Circuit Courthouse','Elkton','md','gov','standing',39.60854,-75.82909,'exact','view','drive','','1939–1940',
  'Elkton was so popular as a place to get married by the early 1930s that the paperwork from the weddings helped fill up the old courthouse. It was a New Deal job: the cornerstone was laid in May 1939 and the doors opened on July 26, 1940. Malone & Williams of Salisbury gave it clean modern lines in local stone. The travel writer Hulbert Footner looked at it in 1942 and called it hopelessly out of character with the town.',
  look='A sleek late-1930s front with hardly any ornament, faced in rough blocks of Port Deposit granite laid at random. Office buildings of the 1960s make a plaza with it on Main Street. Parts of the old courtroom of the 1790s were saved and put into Elkton\'s town hall. Interior not checked.',
  hook='Outgrown by weddings: a courthouse built because too many people came to get married.',
  accn='A working county courthouse at 129 East Main Street; the plaza is public. Visiting hours were not checked.',
  links=[W('Cecil County Circuit Courthouse'), SA('85569'), ['Maryland courts: the historic courthouse','https://www.mdcourts.gov/clerks/cecil/historiccthouse'], ['Courthouses.co: Cecil County','https://courthouses.co/us-states/m/maryland/cecil-county/']],
  brick='no', bcol='none',
  arch='Malone & Williams', builder='Lacchi Construction Company', archw='SAH Archipedia; Courthouses.co (contractor)'),

N('queen-annes-county-courthouse-centreville','Queen Anne\'s County Courthouse','Centreville','md','gov','standing',39.04523,-76.06562,'exact','view','drive','','1791–1796',
  'For more than two centuries this was the oldest courthouse in steady use in Maryland. The county court accepted it on June 1, 1796, when Centreville was being laid out around it on the family land of Joseph Hopper Nicholson, later the judge who saw to it that his brother-in-law Francis Scott Key\'s "Star-Spangled Banner" had a tune. J. Crawford Neilson enlarged it in 1876 for $6,800. The circuit court moved to a new building close by in June 2019, after 224 years.',
  look='A white-painted brick courthouse with a gold eagle in the gable, a cast-iron balcony and lower wings, facing a green. The wings were raised to two stories in 1876. A statue of Queen Anne, unveiled in 1977, stands in the middle of the green. Interior not checked.',
  hook='Court sat here from 1796 to 2019.',
  accn='100 Court House Square; the green is public and often used for town events and weddings. What the county now does with the inside, and whether it opens, was not found.',
  links=[W("Queen Anne's County Courthouse"), SA('85516'), ['Maryland courts: the historic courthouse',"https://www.mdcourts.gov/clerks/queenannes/histcthouse"], ['Maryland courts: the move of 2019','https://www.mdcourts.gov/media/newsitem/2019/item20190613'], ['Town of Centreville: the historic courthouse','https://www.townofcentreville.org/main-street/page/queen-annes-county-historic-courthouse'], CO('34106')],
  conf='mixed', brick='no', bcol='painted',
  arch='J. Crawford Neilson', builder='James Smith', archw='SAH Archipedia (the 1876 enlargement); Courthouses.co (its contractor); the first designer is not known'),

N('caroline-county-courthouse-denton','Caroline County Courthouse','Denton','md','gov','standing',38.88693,-75.833,'exact','view','drive','','1895–1896',
  'A courthouse on a green, put up in 1895 and 1896 for $21,000 by Stemmons & Lankford to designs by Joseph H. Bernard; the same builders did the similar one in Worcester County. It took the place of a courthouse of about 1797 that is credited to William Buckland, an architect of Annapolis. On Labor Day 1938 Franklin D. Roosevelt spoke on the radio to the whole country from in front of it, trying to unseat one of Maryland\'s senators; it did not work. In 1966 a remodeling put a new front over the old one.',
  look='Red brick on a granite foundation, with a square white tower, a clock and a bell-shaped roof. The four-column porch and much of the front you see are from the 1966 work. Interior not checked.',
  hook='Franklin Roosevelt campaigned from in front of it in 1938, and his man lost.',
  accn='A working county courthouse at 109 Market Street; the green around it is public. Visiting hours were not checked.',
  links=[W('Caroline County Courthouse (Maryland)'), CO('34115'), NF('e9181cfc-5f19-40ac-8670-3f3595458681'), ['Visit Caroline County: the courthouse','https://visitcaroline.org/?p=705']],
  brick='yes', bcol='red',
  arch='Joseph H. Bernard; Walton & Madden', builder='Stemmons & Lankford', archw='Courthouses.co'),

N('talbot-county-courthouse-easton','Talbot County Courthouse','Easton','md','gov','standing',38.77493,-76.07688,'exact','view','drive','','1794–1795',
  'In April 1836 Frederick Douglass, not yet twenty, was locked in the jail behind this courthouse after his first try at escaping slavery; his statue now stands in front. On May 27, 1862, with court in session, Union soldiers and deputies surrounded the building, beat Judge Richard Carmichael unconscious with a pistol and carried him off to Fort McHenry for six months, without ever charging him. Cornelius West built it in 1794 and 1795, and Henry Brauns lengthened it and gave it its cupola in 1898. A Confederate monument of 1916 was taken off the lawn in 2022.',
  look='A long red-brick building with a white entrance and gable and an eight-sided white cupola with a clock, on a small landscaped square. Wings were added at the sides and back in 1958. An old stone jail stands to the northwest. The Douglass statue was set up in 2011 (Wikipedia says 2004). Interior not checked.',
  hook='Frederick Douglass was jailed behind it, and a judge was pistol-whipped inside it.',
  accn='A working county courthouse at 11 North Washington Street; the lawn is public. Visiting hours were not checked.',
  links=[W('Talbot County Courthouse (Maryland)'), SA('85812'), CO('34120')],
  conf='mixed', brick='yes', bcol='red',
  arch='Cornelius West; Henry Brauns', builder='Cornelius West', archw='Courthouses.co'),

N('wicomico-county-courthouse-salisbury','Wicomico County Courthouse','Salisbury','md','gov','standing',38.36579,-75.59995,'site','view','drive','','1878–1879',
  'The grandest building in Salisbury when it was new, designed by E. M. Butz, an architect from western Pennsylvania, and built by W. V. Hughes. A fire took most of the downtown in 1886 and this came through. Lightning struck the weathered clock tower in 2016, and it was rebuilt the next year. The main roof still stands on massive timber trusses hewn by hand.',
  look='Victorian Gothic in red pressed brick with black brick patterns and stripes of stone over the windows, and two corner towers with steep slate roofs, the taller with a clock. The back wing of 1936, paid for by the New Deal, has Art Deco panels in low relief. A modern courthouse is joined on by a glass hall.',
  hook='It outlived the great fire of 1886 and a lightning bolt in 2016.',
  accn='A working county courthouse at 101 North Division Street, at East Main Street; seen from the street. Visiting hours were not checked.',
  links=[W('Wicomico County Courthouses'), SA('85831'), CO('34137'), ['GMB: restoration of the 1878 courthouse','https://gmbnet.com/projects/restoration-of-historic-1878-wicomico-county-courthouse']],
  brick='yes', bcol='red',
  arch='E. M. Butz; Malone & Williams', builder='W. V. Hughes', archw='SAH Archipedia'),
]

PIN_NOTES={
 'garrett-county-courthouse-oakland':'OpenStreetMap position moved 18 m on the satellite picture onto the middle of the cross-shaped roof, where the round dome shows.',
 'allegany-county-courthouse-cumberland':'OpenStreetMap position of the courthouse; the satellite picture shows the ring on its red and gray roof on the south side of Washington Street.',
 'washington-county-courthouse-hagerstown':'OpenStreetMap position of the courthouse; the satellite picture shows the ring on the pale roof at the corner of Washington Street and Summit Avenue.',
 'montgomery-county-courthouses-rockville':'OpenStreetMap position of the Red Brick Courthouse; the satellite picture shows its pointed gray roof under the ring, with the flat white roof of the Grey Courthouse joined on the west.',
 'baltimore-county-courthouse-towson':'The OpenStreetMap point was a memorial on the lawn; moved 64 m on the satellite picture onto the east front of the letter-H building in the green.',
 'howard-county-courthouse-ellicott-city':'OpenStreetMap position of the Capitoline Center; the satellite picture shows the ring on the group of green roofs. Which roof is the 1843 building was not certain, so the pin marks the group.',
 'cecil-county-courthouse-elkton':'OpenStreetMap position moved 9 m on the satellite picture onto the flat-roofed main block behind the Main Street plaza.',
 'queen-annes-county-courthouse-centreville':'OpenStreetMap position moved 8 m on the satellite picture onto the middle of the hipped roof on the green.',
 'caroline-county-courthouse-denton':'OpenStreetMap position of the courthouse; the satellite picture shows the building alone on its green under the ring.',
 'talbot-county-courthouse-easton':'OpenStreetMap position moved 12 m on the satellite picture onto the roof with the white cupola.',
 'wicomico-county-courthouse-salisbury':'OpenStreetMap position moved on the satellite picture onto the block south of the modern courthouse, joined to it by a small link; the towers cannot be made out from above, so the pin marks the site.',
}
