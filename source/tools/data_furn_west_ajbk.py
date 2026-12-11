# Iron furnaces of the Midwest edge and the West: the Oregon Iron Company's furnace, workers' cottage, second-furnace
# crucible and first pig at Lake Oswego; the Iron Mission sites of Cedar City and Enoch, Utah; the brick blocks of Peter
# Kirk's steel-mill boom in Kirkland, Washington; the drowned Heroult electric iron furnace in California (its marker);
# and the St. Joseph Iron Works marker in Mishawaka, Indiana.
# Read from Wikipedia, the Oregon Encyclopedia, the National Register records and forms, the City of Lake Oswego,
# Travel Oregon, Utah State Parks, the Utah History Encyclopedia, HMdb marker pages, the Sons of the Utah Pioneers
# monument sheets, the Kirkland Arts Center, the Indiana Historical Bureau and the Indiana Department of Transportation.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
OE_FURN = ['Oswego Iron Furnace (Oregon Encyclopedia)', 'https://oregonencyclopedia.org/articles/oswego_iron_furnace/']
LO_PARK = ['George Rogers Park (City of Lake Oswego)', 'https://www.ci.oswego.or.us/parksrec/george-rogers-park']
UT_FH = ['Frontier Homestead State Park Museum (Utah State Parks)', 'https://stateparks.utah.gov/parks/frontier-homestead/']
UEN = ['The Iron Mission (Utah History Encyclopedia)', 'https://uen.org/utah_history_encyclopedia/i/IRON_MISSION.shtml']

BATCH={'key':'furn_west_ajbk','label':'Iron furnaces, Illinois, Indiana and the West','added':'2026-12-11 13:04'}

PLACES=[
N('oregon-iron-company-furnace-lake-oswego-or','Oregon Iron Company Furnace (Oswego Iron Furnace)','Lake Oswego','or','industry','ruins',45.41098,-122.6607,'site','public','walk','','1866–1885',
  'Portland investors led by William S. Ladd formed the Oregon Iron Company in 1865 to smelt the brown ore found in the hills round Oswego. George D. Wilbur of Sharon, Connecticut, supervised building the charcoal blast furnace from 1866, copying the furnaces of the Barnum Richardson Company at Lime Rock; it was blown in on August 22, 1867, and the first iron was cast two days later. Wikipedia calls the Oregon Iron Company the first company west of the Rockies to smelt iron, though Utah\'s Mormon iron works at Cedar City had made iron in 1852. Run by a string of owners (Oswego Iron Company from 1878, Oregon Iron and Steel from 1882), it made about 42,000 tons of pig iron, sold as Oregon Iron in Portland and San Francisco, before its last blast on November 1, 1885. The city bought the ground for a park in 1945, and the stack was stabilised in a nine-month, $918,000 job finished in March 2010.',
  'A 32-foot stone stack shaped like a cut-off pyramid, about 34 feet square at the base, with Gothic arches on its four sides, built of basalt quarried on the north side of the lake and lined with fire brick brought from Britain. It stands in the lower part of George Rogers Park near the Willamette, with an interpretive kiosk; the city says one of the best river views is from beside it. It is the centrepiece of the Oswego Iron Heritage Trail and is called the only surviving charcoal iron furnace west of the Rockies.',
  'The only charcoal iron furnace left standing west of the Rockies.',
  'George Rogers Park, City of Lake Oswego, at Ladd Street and South State Street (shelter address 611 S. State Street). The city\'s park page lists ADA parking but gives no park hours or rules; hours not checked.',
  [OE_FURN, W('Oregon Iron Company Furnace'), W('Oregon Iron Company'), W('George Rogers Park'), LO_PARK],
  conf=None, th=None, thn=None, brick='no', fireb='Oregon Encyclopedia and Wikipedia: fire brick imported from Britain was used in the shaft, chimney and heat exchanger',
  builder='George D. Wilbur', archw='Oregon Encyclopedia and Wikipedia: George D. Wilbur of Sharon, Connecticut, supervised construction from 1866'),

N('iron-workers-cottage-lake-oswego-or','Iron Workers\' Cottage','Lake Oswego','or','landmark','standing',45.41273,-122.66338,'exact','open','drive','','about 1882',
  'A two-bedroom, single-storey front-gabled worker\'s house built by the Oregon Iron and Steel Company about 1882, when Oswego was a company town with workers\' cottages, boarding houses, halls and a company store round the iron works. The company owned it until 1922 and it stayed a private house after that. The city of Lake Oswego owns it now; it was added to the National Register in 2009, and Travel Oregon calls it the last remaining iron worker\'s cottage west of the Rockies.',
  'A plain weatherboarded cottage with a brick foundation in the Old Town neighbourhood, a few blocks from the furnace. It houses the Lake Oswego Preservation Society\'s History Center and Museum, in the city-owned building. Interior not checked.',
  '',
  'Owned by the City of Lake Oswego; the History Center and Museum is run by the Lake Oswego Preservation Society at 40 Wilbur Street. Neither the society\'s museum page nor Travel Oregon gave opening days or hours; hours not checked.',
  [NR('09000531','Iron Workers\' Cottage'), ['Lake Oswego Preservation Society History Center & Museum (Travel Oregon)','https://traveloregon.com/things-to-do/attractions/museums/lake-oswego-preservation-society-history-center-museum/'], ['History Center & Museum (Lake Oswego Preservation Society)','https://lakeoswegopreservationsociety.org/history-center-museum/'], W('Oregon Iron Company')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  builder='Oregon Iron and Steel Company', archw='National Register form: built by the Oregon Iron & Steel Company around 1882'),

N('oregon-iron-steel-crucible-roehr-park-or','Crucible of the 1888 Oregon Iron and Steel furnace (Roehr Park)','Lake Oswego','or','industry','ruins',45.41770,-122.65693,'site','public','walk','','1888–1894',
  'Under Simeon G. Reed the Oregon Iron and Steel Company built a second, much bigger furnace in 1888, about half a mile north of the first, with five times its capacity. It made 12,305 tons in 1890, its best year, and closed in 1894 after the Panic of 1893; the company ran a pipe foundry on the site until 1928. The furnace was taken down and sold for scrap in 1926, but its crucible was left.',
  'The crucible of the second furnace survives in Roehr Park on the Willamette, a solid mass of charcoal, slag and some iron. Its exact spot in the park was not confirmed from an official source.',
  '',
  'Roehr Park, a city park of about 7.5 acres on the Willamette River at 5065 Oswego Pointe Drive, Lake Oswego. Park hours and rules not checked.',
  [W('Oregon Iron Company'), OE_FURN],
  conf='mixed', th=None, thn=None, brick='?'),

N('first-oswego-pig-iron-marker-lake-oswego-or','First Oswego pig iron (street marker)','Lake Oswego','or','curio','marker',45.41212,-122.66268,'site','public','walk','','1867',
  'Two pigs of iron from the first casting at the Oswego furnace in 1867 were kept. One is in the Oregon Historical Society; Wikipedia says the other stands as a street marker at the north-west corner of Ladd and Durham streets in Lake Oswego.',
  'A pig of iron set at the street corner as a marker, a block from the furnace in George Rogers Park. Not checked on the ground.',
  '',
  'Public street corner at Ladd Street and Durham Street, Old Town, Lake Oswego.',
  [W('Oregon Iron Company')],
  conf='mixed', th=None, thn=None, brick='no'),

N('deseret-iron-works-site-cedar-city-ut','Deseret Iron Works site (Pioneer Iron Works blast furnace markers)','Cedar City','ut','industry','marker',37.68443,-113.05995,'site','public','walk','','1852–1858',
  'Brigham Young sent "Iron Missionaries" from England, Wales, Scotland, Ireland and the States to make iron in southern Utah; they reached Parowan on January 13, 1851, and set up at the mouth of Coal Creek, now Cedar City. The markers here say the first iron made west of the Mississippi came from a furnace on this site on September 30, 1852; the Utah History Encyclopedia dates that first, poor iron to September 29, 1852. The site held a blast furnace, foundry, coke and charcoal ovens, a water wheel and an office, and the works fired with coke as well as charcoal. Floods, a spongy creek bank, failing furnace linings, fuel and money troubles kept it from ever running steadily, and Brigham Young advised closing it on October 8, 1858.',
  'Two markers stand side by side: the Utah State Historical Society\'s Deseret Iron Works marker of 1978 and the Division of State History\'s Pioneer Iron Works Blast Furnace marker (S-89). A memorial to the pioneer iron workers is about 0.2 mile to the south. No furnace remains are described.',
  '',
  'Roadside markers on the public street corner at North 100 East and 400 North, Cedar City (HMdb gives the position beside the road). The furnace\'s replica and the town bell from the works are at the Frontier Homestead State Park Museum on North Main Street.',
  [['Deseret Iron Works marker (HMdb)','https://www.hmdb.org/m.asp?m=1288'], ['Pioneer Iron Works Blast Furnace marker (HMdb)','https://www.hmdb.org/m.asp?m=59545'], UEN, W('Frontier Homestead State Park Museum')],
  conf='mixed', th=None, thn=None, brick='?'),

N('frontier-homestead-iron-mission-museum-cedar-city-ut','Frontier Homestead State Park Museum (Iron Mission State Park)','Cedar City','ut','industry','standing',37.68862,-113.06251,'site','open','drive','','1973; museum 1980',
  'A state park museum opened in 1980 as Iron Mission State Park, for the Mormon settlers sent to make iron at Cedar City in the 1850s; it was renamed in 2009 as it grew round Gronway Parry\'s collection of horse-drawn vehicles. Its iron industry exhibit holds the only known surviving object from the first foundry, the town bell. The park also looks after the ruins of Old Irontown, 20 miles west.',
  'The museum shows horse-drawn vehicles from 1850 to 1920, pioneer objects, historic cabins and farm machinery, and has a replica blast furnace beside its iron mission exhibit. Staff at the front desk give directions to the Old Irontown ruins.',
  'The bell is all that is left of Utah\'s first foundry.',
  'Utah State Parks, 635 North Main Street, Cedar City; telephone 435-586-9290. Hours from the Utah State Parks page; closed Thanksgiving, Christmas and New Year\'s Day. A fee is charged under the state park fee schedule (amount not checked).',
  [UT_FH, W('Frontier Homestead State Park Museum'), UEN],
  conf=None, th=None, thn=None, brick='?', hours='April to September Monday to Saturday 9 a.m. to 6 p.m., Sunday 10 a.m. to 5 p.m.; October to March Monday to Saturday 9 a.m. to 5 p.m.',
  apart='deseret-iron-works-site-cedar-city-ut: the museum and the furnace site markers are about 500 m apart'),

N('jones-iron-works-park-enoch-ut','Jones Iron Works Park','Enoch','ut','industry','ruins',37.777222,-113.020833,'site','public','walk','','1869',
  'John P. Jones, an iron worker who had helped build Iron County\'s iron industry, moved with his sons from the Cedar City side to the bench above Johnson\'s Springs in 1869 (the town was renamed Enoch in 1890). He built a coke oven and a small blast furnace and melted iron into fire grates, dog irons, cogwheels and parts for molasses mills in Utah\'s Dixie, and made a 500-pound pile-driving hammer for a St. George irrigation dam. His descendants gave the ground to the city as a park.',
  'A small park with a monument and a structure the marker photographs label as the Jones Iron Works blast furnace. The HMdb marker text says the oven and furnace were made from the boiler of an old railroad engine; the Sons of the Utah Pioneers sheet does not say whether what stands is original. The marker sits about 100 yards back from the road and can be hidden by tall grass.',
  '',
  'Iron Works Park, on land the Jones family\'s descendants gave to the city of Enoch (HMdb marker text). From North Enoch Road go about 0.1 mile north of the Ravine Road junction, then 0.1 mile east on a dirt road (Sons of the Utah Pioneers sheet). No hours or rules found.',
  [['Jones Iron Works Park marker (HMdb)','https://www.hmdb.org/m.asp?m=59960'], ['John P. and John Lee Jones and Sons (Sons of the Utah Pioneers, Cedar City chapter)','https://swhchs.org/pdfs/Enoch_Monuments/221228_En-2_John_P_and_John_Lee_Jones_&_Sons.pdf']],
  conf='mixed', th=None, thn=None, brick='?',
  builder='John P. Jones', archw='HMdb marker text and Sons of the Utah Pioneers sheet: John P. Jones built a coke oven and blast furnace'),

N('peter-kirk-building-kirkland-wa','Peter Kirk Building (Kirkland Arts Center)','Kirkland','wa','civic','standing',47.68017,-122.20935,'exact','open','drive','','1889–1890',
  'Peter Kirk, the town\'s founder, put up this block as the centrepiece of the town he planned round the Great Western Iron and Steel Company\'s mill on Lake Washington, meant to make Kirkland a western Pittsburgh. Ground was broken in 1889 and it was finished in March 1890 for $8,000, with Kirk\'s land company offices upstairs and his own office in the corner turret; the Kirkland Arts Center\'s page says 1892. The Panic of 1893 ended the steel plans and the town\'s business moved to the waterfront. Saved from demolition by a group of local investors in 1961, it has been an arts centre since, and was listed on the National Register in 1973 and restored in 1977.',
  'A two-storey corner block of red brick pressed from local clay at Kirk\'s own brick works, with stone and plaster trim, a metal cornice, tall round-arched upper windows and a corner turret with a candle-snuffer roof and leaded stained glass. Wikipedia calls it the oldest commercial building on Lake Washington\'s east side. The ground-floor gallery is open to the public; the building is not fully accessible.',
  'The steel town that never made steel left its office block.',
  'Kirkland Arts Center, 620 Market Street; gallery hours from its Plan your visit page, closed between exhibitions. Free street parking round the building (arts center page).',
  [W('Peter Kirk Building'), NR('73001873','Peter Kirk Building'), ['Plan your visit (Kirkland Arts Center)','https://kirklandartscenter.org/plan-your-visit/']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='Tuesday to Friday 11 a.m. to 4 p.m., Saturday 11 a.m. to 2 p.m.; closed between exhibitions',
  builder='Peter Kirk', archw='Wikipedia: built by Peter Kirk, ground broken 1889; bricks from the Kirkland Brick Company'),

N('joshua-sears-building-kirkland-wa','Joshua Sears Building','Kirkland','wa','civic','standing',47.68074,-122.20981,'exact','view','drive','','1891',
  'Joshua Montgomery Sears II, a Boston millionaire who was the biggest investor in Peter Kirk\'s Great Western Iron and Steel Company and the town site\'s largest landowner, built this block across the corner from the Kirk Building in 1891 for $18,000, the costliest building in Kirkland outside the steel mill itself. It was fitted out for a bank, but after the Panic of 1893 the bank, like the mill, never opened. The building stood mostly empty for years and later held shops and flats; it was listed on the National Register in 1982.',
  'A two-storey red brick block, early Beaux-Arts in style, with cast concrete bands made to look like stone, a pressed metal cornice, and the corner bank door up three granite steps under a metal pediment, with the name SEARS in a cartouche above. Interior not checked; it holds private offices and flats.',
  '',
  'Private building at the north-west corner of Market Street and Seventh Avenue; seen from the street.',
  [W('Joshua Sears Building'), NR('82004225','Joshua Sears Building')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', stone='SEARS', stonew='Wikipedia: a rectangular cast concrete cartouche bearing the name "SEARS" above the corner entrance',
  builder='Joshua Sears', archw='Wikipedia: built in 1891 by Joshua Montgomery Sears II; the original architect is not known',
  apart='peter-kirk-building-kirkland-wa: two separate brick blocks on opposite corners of Market Street and Seventh Avenue'),

N('heroult-electric-iron-furnace-marker-shasta-ca','Heroult electric iron furnace marker (drowned town of Heroult)','Shasta Lake','ca','industry','marker',40.71569,-122.41597,'area','public','drive','','1907',
  'In 1907 the first electric arc furnace in the western hemisphere made iron here directly from local magnetite, charcoal and limestone, using hydroelectric power. It worked at the company town of Heroult, named for the French inventor Paul Heroult, who helped install it, where the Pit and McCloud rivers meet. The town site went under the water of Shasta Lake when Shasta Dam filled in 1945.',
  'A marker put up in 1998 by ASM International beside Shasta Dam Boulevard at the east end of Shasta Dam. The furnace site itself is under the reservoir.',
  '',
  'Roadside marker on Shasta Dam Boulevard (Route 151), address given as 16349 Shasta Dam Boulevard. The site of Heroult is under Shasta Lake.',
  [['Heroult Electric Arc Furnace marker (HMdb)','https://www.hmdb.org/m.asp?m=70327']],
  conf=None, th=None, thn=None, brick='?'),

N('st-joseph-iron-works-marker-mishawaka-in','St. Joseph Iron Works marker','Mishawaka','in','industry','marker',41.66313,-86.18348,'site','public','walk','','1833',
  'Alanson M. Hurd, a Detroit businessman, built what the state marker calls the first successful iron blast furnace in Indiana here, and in 1833 platted a town on the south bank of the St. Joseph River as the St. Joseph Iron Company. On February 17, 1838, the General Assembly joined it with Indiana City across the river to make the town of Mishawaka.',
  'An Indiana state historical marker at the Front Street and Spring Street roundabout. The marker does not say that anything of the furnace survives.',
  '',
  'State historical marker on the public street at the Front Street and Spring Street roundabout in Mishawaka (Indiana Historical Bureau).',
  [['St. Joseph Iron Works (Indiana Historical Bureau marker)','https://www.in.gov/history/state-historical-markers/find-a-marker/st-joseph-iron-works']],
  conf=None, th=None, thn=None, brick='?', builder='Alanson M. Hurd', archw='Indiana Historical Bureau marker: Alanson M. Hurd built the first successful iron blast furnace in Indiana at this site'),

]

PIN_NOTES={
 'oregon-iron-company-furnace-lake-oswego-or':'Wikipedia article coordinate, the same as the OpenStreetMap ruin; on Esri imagery it falls in the trees at the edge of a lawn above the river, and the stack itself cannot be picked out under the canopy, so the pin is kept as site.',
 'iron-workers-cottage-lake-oswego-or':'Address point for 40 Wilbur Street (ArcGIS geocoder); on Esri imagery it lands on a small house in the Old Town blocks north of the ballfields.',
 'oregon-iron-steel-crucible-roehr-park-or':'Coordinate from a Waymarking entry for the crucible (a reader-made listing), on the wooded riverbank of Roehr Park on Esri imagery; the crucible cannot be seen under the trees, so the pin is site.',
 'first-oswego-pig-iron-marker-lake-oswego-or':'Street intersection of Ladd and Durham streets (ArcGIS geocoder), beside the ballfield on Esri imagery; the marker is said to be on its north-west corner and is too small to see.',
 'deseret-iron-works-site-cedar-city-ut':'HMdb marker position for the paired markers at North 100 East and 400 North; on Esri imagery it is the tree-shaded corner on the east side of the street by the creek channel.',
 'frontier-homestead-iron-mission-museum-cedar-city-ut':'Address point for 635 North Main Street (ArcGIS geocoder); on Esri imagery it lands on the long museum building inside the state park grounds west of Main Street.',
 'jones-iron-works-park-enoch-ut':'Coordinate given on the Sons of the Utah Pioneers monument sheet; Esri imagery shows dirt paths in open scrub with a small square structure about 40 m south-east, which may be the furnace or the monument but could not be told apart, so the pin is site.',
 'peter-kirk-building-kirkland-wa':'Address point for 620 Market Street (ArcGIS geocoder); on Esri imagery it lands on the corner building on Market Street.',
 'joshua-sears-building-kirkland-wa':'National Register list coordinate (Wikipedia); on Esri imagery it lands on the corner building across Seventh Avenue from the Peter Kirk Building.',
 'heroult-electric-iron-furnace-marker-shasta-ca':'HMdb marker position; on Esri imagery it is on the road at the east end of Shasta Dam, and the marker itself is too small to see; the furnace site is under the lake.',
 'st-joseph-iron-works-marker-mishawaka-in':'Street intersection of Front and Spring streets (ArcGIS geocoder); on Esri imagery it is the roundabout where the Indiana Historical Bureau places the marker.',
}
