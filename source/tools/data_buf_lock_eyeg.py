# Lockport and rural Niagara County, New York: the Holly water-power tunnel under Lockport (the Lockport Cave), the 1823
# Bond house museum, Cold Springs Cemetery, the county courthouse and clerk's office, the Bewley Building, the F&M bank tower,
# the 1902-1904 post office, the Lowertown district, the empty stone Pound-Hitchins house and the canal engineer's Hopkins
# House; north of the escarpment, the cobblestone country of Hartland, Newfane and Cambria (a schoolhouse, two churches, three
# farmhouses), the 1823 Van Horn Mansion and Middleport's sandstone William Taylor House.
# Read from Wikipedia, the National Register records and two Register forms (Bewley Building, Pound-Hitchins House), the
# Cobblestone Society's catalog, the Historical Marker Database, Clio, Discover Niagara, the cave's, the Niagara County
# Historical Society's and the Newfane Historical Society's own pages, the Governor's 2025 release and WKBW news.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def CS(f, t): return ['Cobblestone Society catalog: ' + t, 'https://www.cobblestonemuseum.org/CobblestoneStructuresCatalog/' + f]

BATCH={'key':'buf_lock_eyeg','label':'Lockport and rural Niagara County, New York','added':'2026-12-17 14:07'}

PLACES=[
N('lockport-cave-holly-tunnel','Lockport Cave (the Holly water-power tunnel)','Lockport','wny','industry','ruins',43.17185,-78.69256,'site','open','walk','canal','1858–1941',
  'Not a natural cave but a water-power tunnel. In 1858 the hydraulic engineer Birdsill Holly, inventor of the fire hydrant and of district steam heating, proposed a tunnel that would draw water from the Erie Canal above the locks; Irish laborers spent eight years cutting it through the dolomite under the town, and it drove three factories overhead, Holly\'s own Holly Manufacturing Company among them. The last factory and the tunnel closed in 1941. It reopened in 1977 as a tour, the Lockport Cave and Underground Boat Ride. Its length is given two ways: 2,100 feet by the tour company, half a mile by Discover Niagara.',
  look='A guided tour from the ticket office on Gooding Street passes the ruins of the canal-side factories and goes underground into the rock-cut tunnel, 20 feet high, with stalactites and flowstone grown since, tools and other things the workers left, and a boat ride along the flooded part. About 70 stairs with three landings; not wheelchair accessible.',
  hook='A tunnel blasted for water power, now a boat ride in the dark under Lockport.',
  accn='Run by Lockport Cave and Underground Boat Ride; tickets and tours start at 5 Gooding Street, beside the Pine Street bridge. Its contact page says the tour is not handicapped accessible, strollers and animals are not allowed underground, and walking shoes are advised. Its schedule page was not read, so the season and times are not given here: check the company\'s site.',
  links=[['Lockport Cave and Underground Boat Ride','https://lockportcave.com/'],['Discover Niagara: Lockport Caves','https://www.discoverniagara.org/lockport-caves'],W('Birdsill Holly')],
  conf='mixed', th=None, thn=None, brick='no', hours='?'),

N('bond-hawley-house-lockport','Col. William Bond and Jesse Hawley House','Lockport','wny','landmark','standing',43.17146,-78.69856,'exact','open','drive','','1823',
  'Col. William Bond, a New Hampshire militia colonel, began this house in 1823 with bricks made on the spot; the county historical society calls it the first brick house in Lockport. Bond went bankrupt in 1831 and lost it, and it passed to his brother-in-law Jesse Hawley, the man a 1936 state marker credits with first proposing the Erie Canal, in 1805; Hawley renamed Bond Street Hawley Street. The Niagara County Historical Society runs it as a house museum. Wikipedia calls it two stories with a 1½-story side wing; the society says three stories.',
  look='A late Federal and early Greek Revival brick house with a lower side wing, furnished as a museum. Interior not checked.',
  hook='The house of the man who dreamed up the Erie Canal, in the town the canal made.',
  accn='Niagara County Historical Society, 143 Ontario Street. Its own page says the house is open by appointment: call the society on 716-434-7433. The society\'s History Center at 215 Niagara Street keeps regular hours.',
  links=[W('Col. William M. and Nancy Ralston Bond House'),NR('95000529','Bond, Col. William M. and Nancy Ralston, House'),['Niagara County Historical Society: Bond House','https://niagarahistory.org/Bond_House.html']],
  conf='mixed', th=None, thn=None, brick='?', hours='By appointment only: call the Niagara County Historical Society'),

N('cold-springs-cemetery-lockport','Cold Springs Cemetery','Lockport','wny','burial','standing',43.18430,-78.65650,'site','public','drive','cemeteries','c1815',
  'A burying ground behind Charles Wilber\'s tavern from about 1815, overgrown by 1839, when a committee took it in hand; the Legislature incorporated the Cold Springs Cemetery Association in 1840 (Wikipedia gives 1841). It grew from 10½ acres into a Victorian rural cemetery of about 45 acres on the slope of the Niagara Escarpment, named for the cold spring that runs through it. Jesse Hawley, who first argued for the Erie Canal in 1805, is buried here, with Cuthbert W. Pound, chief judge of New York\'s Court of Appeals, and the World War II Medal of Honor recipient William F. Leonard.',
  look='Winding carriage paths, old trees and planting on the escarpment slope, and a stone wall along Cold Springs Road built by trustee James D. Shuler, who owned a quarry nearby. A 1936 state marker for Hawley stands by the road.',
  hook='Where the man who thought up the Erie Canal is buried, above the escarpment it climbs.',
  accn='4849 Cold Springs Road, just north of Route 31, run by the Cold Springs Cemetery Association (incorporated 1840, per Clio). A working cemetery: visit in daylight and keep off fresh graves. Hours were not checked.',
  links=[W('Cold Springs Cemetery'),NR('04000989','Cold Springs Cemetery'),['Clio: Cold Springs Cemetery','https://theclio.com/entry/124893'],['Historical Marker Database: Cold Springs Cemetery','https://www.hmdb.org/m.asp?m=71199']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Fred E. Knight', archw='National Register record (architect: Knight, Fred E.); the record does not say what he designed'),

N('niagara-county-courthouse-lockport','Niagara County Courthouse and County Clerk\'s Office','Lockport','wny','civic','standing',43.16947,-78.70000,'exact','view','drive','','1856–1958',
  'Two county buildings face each other across Niagara Street on Hawley Street, named for Jesse Hawley. The County Clerk\'s Office is a one-story limestone office of 1856 in the Classical Revival style; the courthouse began in 1886 in the Second Empire style and was enlarged in 1915–1917 and 1955–1958. They were listed on the National Register together in 1997, and the state court system still lists the building at 175 Hawley Street as the Niagara County Courthouse.',
  look='The small limestone clerk\'s office north of Niagara Street, and the courthouse to the south with its 1886 core and later wings. Interior not checked.',
  accn='Working county court at 175 Hawley Street; the public goes in only on court business, through security. Look from Hawley and Niagara streets.',
  links=[W('Niagara County Courthouse and County Clerk\'s Office'),NR('97000417','Niagara County Courthouse and County Clerk\'s Office'),['NY Courts: Niagara County Courthouse','https://ww2.nycourts.gov/ACCESSIBILITY/counties/ADAbycounty-8jd-niagara-courthouse.shtml']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('bewley-building-lockport','Bewley Building','Lockport','wny','civic','standing',43.17054,-78.69034,'exact','view','walk','','1928–1929',
  'A five-story Italian Renaissance office and store block built in 1928–1929 by the Bewley-Truesdale Construction Company of Lockport to designs by Karl G. Schmill & Sons of Buffalo, and opened on March 9, 1929. It stands on the foundations of two earlier opera houses, and their rubble stone walls were kept as part of its side and rear walls. Sears, Roebuck anchored it until 1966, when the store left for a box among parking lots; offices and small shops have filled it since. It was listed on the National Register in 2018.',
  look='Two lower floors of carved-looking precast stone with a dentil cornice, then three floors of plain red brick under a terracotta cornice, at the corner of Main and Market streets on the edge of the escarpment above the canal. The upper floors keep their H-shaped corridors and office doors with half-glass and transoms; the windows were replaced about 1980.',
  hook='A 1929 office block standing on the walls of two lost opera houses.',
  accn='Private offices and shops at 4 Market Street. Look from the street; the hydraulic raceway runs behind it. Lockport Cave\'s ticket office is a block north.',
  links=[NR('100003153','Bewley Building'),['National Register form: Bewley Building','https://npgallery.nps.gov/GetAsset/441bb6db-9851-4cc2-81c5-9bab45518e20']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Karl G. Schmill and Sons', builder='Bewley-Truesdale Construction Company', archw='National Register form (2018): built by the Bewley-Truesdale Construction Company of Lockport to the designs of Karl Schmill & Sons'),

N('fm-building-lockport','Farmers and Mechanics Savings Bank (the F&M Building)','Lockport','wny','civic','standing',43.17023,-78.69000,'exact','view','walk','','',
  'A six-story bank tower at Main and Locust streets, on the Register list for Niagara County. The Farmers and Mechanics Bank had its ground floor until the 1960s, a bar used the basement until a few years before 2026, and the upper floors have long stood empty. In March 2026 WKBW reported that the developer Sam Savarino had bought it for $250,000 to make apartments above a restored ground floor, starting later in 2026; another report, dated August 25 with no year shown, says the sale fell through and the building was still for sale. When it was built and by whom was not found.',
  look='A tall vacant bank building on the corner, facing the Bewley Building across Main Street. Closed.',
  hook='Downtown Lockport\'s empty six-story bank tower, still waiting for its apartments.',
  accn='Private and empty at 116 Main Street. Look from the street.',
  links=[['WKBW (March 2026): F&M Building to be redeveloped','https://www.wkbw.com/niagara-county/great-opportunity-lockports-f-m-building-to-redevelop-into-luxury-apartments-commercial-space'],['F&M Building sale falls through','https://www.aol.com/finance/f-m-building-sale-falls-214800121.html']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('post-office-lockport','United States Post Office (Big Ditch Brewing)','Lockport','wny','civic','standing',43.17113,-78.68836,'exact','open','walk','','1902–1904',
  'One of the post offices designed by the Office of the Supervising Architect of the Treasury under James Knox Taylor, built in 1902–1904 in the Beaux-Arts style; the federal court for the Western District of New York sat in it from 1904 to 1916 (the Governor\'s 2025 release says it opened in 1902). Iskalo Development bought it in 2015 and finished a $9.7 million restoration in 2025, with stores and offices; Big Ditch Brewing opened a tap room and brewery in it in March 2025.',
  look='A three-story red brick and terracotta building with Beaux-Arts massing and classical and Renaissance detail. The release says its historic features inside and out were restored; the tap room is open to the public.',
  hook='Beer in Lockport\'s old federal courthouse and post office.',
  accn='1 East Avenue. Big Ditch Brewing\'s tap room is on the ground floor; its own hours page was not read (WKBW listed hours in March 2025). The rest is leased offices.',
  links=[W('United States Post Office (Lockport, New York)'),NR('88002345','US Post Office--Lockport'),['Governor\'s release (April 23, 2025)','https://www.governor.ny.gov/news/governor-hochul-announces-completion-renovated-historic-post-office-lockport-part-citys'],['WKBW: Big Ditch opens Lockport tap room','https://www.wkbw.com/news/local-news/niagara-orleans/nothing-like-this-big-ditch-brewing-company-opens-lockport-taproom']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='?',
  arch='James Knox Taylor', archw='National Register record (architect Taylor, James Knox, US Treasury Department) and Wikipedia'),

N('lowertown-historic-district-lockport','Lowertown Historic District','Lockport','wny','town','standing',43.17810,-78.68271,'area','public','walk','canal','1820s–1860s',
  'The lower town below the locks, where Lockport began: mostly houses of the 1820s to 1860s with some stores and canal warehouses, between the Erie Canal and the New York Central tracks. Its best houses line Market Street east of Chapel Street, facing the canal. Listed on the National Register in 1973.',
  look='On Market Street: the stone Western Block Company warehouse (before 1855), the 1829 Lockport Bank building at 315-319 Market, Governor Washington Hunt\'s 1831 house at 363 Market, the former Christ Episcopal Church at 425 Market, and the Italianate one-room Vine Street School of 1864. Nearly all private.',
  accn='The district is the public streets of the City of Lockport; walk Market Street. The buildings are private: look from the sidewalk.',
  links=[W('Lowertown Historic District (Lockport, New York)'),NR('73001225','Lowertown Historic District')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Hezekiah Eldredge', archw='National Register record (architects: Eldredge, Hezekiah, et al.)'),

N('pound-hitchins-house-lockport','Pound–Hitchins House (Mount Providence)','Lockport','wny','landmark','standing',43.15428,-78.70832,'exact','view','drive','','c1833',
  'Joseph Smith Pound, a Quaker who came to Lockport in 1822 and was head miller at the Spalding mill at the top of the Flight of Five, built this house about 1833 of limestone quarried on the land, perhaps as a country farm beside the canal while he kept a house in the village; the form says it is not clear he ever lived in it. Francis Hitchins, who owned a glass works and a sash and blind factory and worked on canal repairs in the 1860s, lived here from 1842 to 1868 and called the estate Mount Providence; a dairy followed under Michael Rogers until 1911. Its Register form (2014) says it had stood empty since the 1940s, so intact that it never got an indoor bathroom. Local lore says a slab in the cellar hides a tunnel to the canal used by the Underground Railroad; the form calls that unproven.',
  look='A five-bay Greek Revival house of large, close-fitted blocks of Gasport limestone, with an Ionic doorway, bull\'s-eye attic windows, four stone chimneys, a long stone kitchen wing and a stone greenhouse later made a garage. In the front lawn are a hitching post, pieces of a limestone carriage block and the old stone path, and the ruined foundations of stone barns lie on the land. The form describes original plaster, grained doors and marble fireplaces inside. Interior not open.',
  hook='A Quaker miller\'s limestone house, empty since the 1940s, with a tunnel story under its cellar floor.',
  accn='Private, 325 Summit Street, set about 160 feet back from the road on the east bank of the canal. In 2014 it was in private hands and empty; its state now is not known. Look from Summit Street only.',
  links=[W('Pound–Hitchins House'),NR('14001215','Pound--Hitchens House'),['National Register form (2014)','https://npgallery.nps.gov/GetAsset/bdd9f344-8ba5-4cad-847f-297688ed7b06']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('hopkins-house-lockport','Hopkins House','Lockport','wny','landmark','standing',43.17802,-78.69361,'exact','view','drive','','1833',
  'A two-story stone house built in 1833 by John Hopkins, an Erie Canal engineer and early settler, in the Greek Revival style and given Italianate touches about 1865. It is one of about 75 stone houses left in Lockport, a town of stonemasons who came to build the locks.',
  look='A stone Greek Revival house with Italianate trim at 83 Monroe Street. Private home.',
  accn='Private house; look from Monroe Street.',
  links=[W('Hopkins House (Lockport, New York)'),NR('03000480','Hopkins House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('district-10-schoolhouse-hartland','District No. 10 Cobblestone Schoolhouse','Hartland','wny','civic','standing',43.28161,-78.48848,'exact','open','drive','','1845–1947',
  'A one-room Greek Revival schoolhouse of field cobbles; the Hartland Historical Society\'s marker calls it the earliest cobblestone school in Niagara County, built in 1845 (two surveys quoted by the Cobblestone Society say 1852). It was a school until centralization in 1947, then a house, and the Hartland Historical Society now owns it as a schoolhouse museum. It is one of about 47 cobblestone buildings in the county.',
  look='Smooth, slightly irregular cobbles of many colours laid in plain vertical mortar joints, at the corner of Seaman and Carmen roads, with the society\'s marker. Interior not checked.',
  hook='The oldest cobblestone school in Niagara County.',
  accn='Hartland Historical Society, 9713 Seaman Road at Carmen Road. No opening times were found; look from the roadside.',
  links=[W('District 10 Schoolhouse'),NR('00001467','District #10 Schoolhouse'),CS('Har-3%20Corderman.htm','Har-3, District 10 school'),['Historical Marker Database: Cobblestone School','https://www.hmdb.org/m.asp?m=78634']],
  conf='mixed', th=None, thn=None, brick='no', hours='?'),

N('harrington-cobblestone-farm-hartland','Harrington Cobblestone Farmhouse and Barn Complex','Hartland','wny','landmark','standing',43.24388,-78.52598,'exact','view','drive','','c1843',
  'A 1½-story Greek Revival cobblestone farmhouse built for Harry Harrington, a Vermonter who was Hartland\'s town clerk and justice and died in 1849, with a full set of old farm buildings. The marker and Wikipedia give about 1843; a survey quoted by the Cobblestone Society gives 1845.',
  look='Cobbles of mixed sizes and colours, lake-washed and field stone, in heavy vertical mortar joints, with red sandstone corners, and the barns behind, on Ridge Road (Route 104). Private farm.',
  accn='Private, 8993 Ridge Road; look from the road. A Hartland Historical Society marker stands by it.',
  links=[W('Harrington Cobblestone Farmhouse and Barn Complex'),NR('05001396','Harrington Cobblestone Farmhouse and Barn Complex'),CS('Har-9%20Chapman.htm','Har-9'),['Historical Marker Database: Cobblestone House','https://www.hmdb.org/m.asp?m=78466']],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('bixby-cobblestone-house-hartland','Constant Riley W. Bixby House','Hartland','wny','landmark','standing',43.26073,-78.48933,'exact','view','drive','','c1845',
  'A two-story cobblestone house built by Constant Riley W. Bixby of Vermont, in what Wikipedia calls the Greek Revival and Exotic Revival style. Its date is given three ways: 1845 (Wikipedia, the Register), 1846 (a Cobblestone Society booklet on Hartland) and 1850–1852 (the Society\'s catalog).',
  look='The front wall is of small, smooth, even-coloured lake-washed stones set on edge; the other walls of larger field cobbles. Red sandstone corners and solid red stone lintels over the windows. Private home.',
  accn='Private, 2888 Carmen Road; look from the road.',
  links=[W('Constant Riley W. Bixby House'),NR('02001333','Bixby, Constant Riley W., House'),CS('Har-5%20Shannon.htm','Har-5'),['Cobblestone Society: Hartland\'s cobblestone houses','https://www.cobblestonemuseum.org/CobblestoneStructuresCatalog/CMPubs/Hartlands%20Cobblestone%20Houses.htm']],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('amzi-bradley-farmstead-hartland','Amzi Bradley Farmstead','Hartland','wny','landmark','standing',43.27069,-78.52202,'exact','view','drive','','1836',
  'A two-story Greek Revival cobblestone farmhouse built in 1836 by Amzi Bradley, who came from Connecticut, among the oldest of Hartland\'s cobblestone houses.',
  look='Cobbles of many colours, the smallest on the side walls, with quoins and a water table of red-banded sandstone. Private home.',
  accn='Private, 8915 Bradley Road; look from the road.',
  links=[W('Amzi Bradley Farmstead'),NR('02001332','Bradley, Amzi, Farmstead'),['Cobblestone Society: Hartland\'s cobblestone houses','https://www.cobblestonemuseum.org/CobblestoneStructuresCatalog/CMPubs/Hartlands%20Cobblestone%20Houses.htm']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('first-baptist-church-newfane','First Baptist Church of Newfane','Newfane','wny','worship','standing',43.28429,-78.70812,'exact','view','drive','','1843',
  'The congregation was founded on May 29, 1829, the oldest in the hamlet, and built this Greek Revival church of large smoothed field stones in 1843; it was repaired for $1,400 in 1856 and rededicated in 1857. Wikipedia says the church spoke against slavery and helped people escaping it in 1845, in defiance of the law. A steeple and vestibule were added to the front later. It is still the First Baptist Church, of the American Baptist Churches USA.',
  look='Cobblestone walls of large smoothed field stones behind a later steeple and vestibule. A 1981 Newfane Historical Society marker stands outside. Interior not checked.',
  accn='Active church at 6047 East Avenue, a block east of Main Street (Route 78). No service times were read; look from the street.',
  links=[W('First Baptist Church (Newfane, New York)'),NR('04000987','First Baptist Church'),CS('New-3%20Baptist%20Church.htm','New-3'),['Historical Marker Database: First Baptist Church','https://www.hmdb.org/m.asp?m=77841']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('north-ridge-methodist-church','North Ridge United Methodist Church','Cambria','wny','worship','standing',43.21254,-78.82806,'exact','view','drive','','1848',
  'A Greek Revival cobblestone church on land given by Reuben Wilson. The Cobblestone Society\'s catalog dates it 1848 and notes that an 1878 county history gives 1845. It is still a Methodist church.',
  look='Mostly round, evenly coloured lake-washed cobbles, four or five courses to each limestone corner block, on North Ridge Road. Interior not checked.',
  accn='Active church at 3930 North Ridge Road (Route 93), in the hamlet of North Ridge, Town of Cambria. No service times were read; look from the road.',
  links=[W('North Ridge United Methodist Church'),NR('02001649','North Ridge United Methodist Church'),CS('Cam-1%20N%20Ridge%20Methodist%20Church.htm','Cam-1')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('van-horn-mansion-newfane','Van Horn Mansion','Newfane','wny','landmark','standing',43.31192,-78.71428,'exact','open','drive','','1823',
  'Judge James Van Horn came from New Jersey in 1817 with nine children, built a gristmill and, in 1842, the county\'s first wool mill, and in 1823 built this brick Georgian house, the first brick house in Newfane; the town\'s first town meeting was held in it on April 6, 1824. After the family sold it in 1910 it was a skating rink, was damaged by fire in 1939, became the Green Acres restaurant, then apartments, and was left to vandals. A chemical company gave it to the Newfane Historical Society in 1987, which restored it. It has a name for ghosts, chiefly Malinda, wife of James Van Horn Jr., whose gravestone is on the grounds; the investigator Joe Nickell found ordinary causes for the stories.',
  look='A 16-room brick house of 1823 on Route 78, with Malinda Van Horn\'s gravestone on the grounds. Tours cover all four floors and the estate.',
  hook='Newfane\'s first brick house and first town hall, and its best-known ghost story.',
  accn='Newfane Historical Society, 2159 Lockport-Olcott Road (Route 78), Burt. The hours are from the society\'s Van Horn page, which gave the 2024 season: guided Sunday tours, about 90 minutes, $5, no reservation, and Christmas tours.',
  links=[W('Van Horn Mansion'),NR('91001149','Van Horn Mansion'),['Newfane Historical Society: Van Horn Mansion','https://newfanehistoricalsociety.com/vhm_events.html']],
  conf=None, th=None, thn=None, brick='?', hours='Sunday guided tours May to August; Christmas tours Sundays 1 to 4 p.m. in November and December (2024 schedule)'),

N('william-taylor-house-middleport','William Taylor House','Middleport','wny','landmark','standing',43.20588,-78.47599,'exact','view','drive','canal','c1830',
  'An L-shaped Greek Revival house of Medina sandstone built about 1830 on a limestone foundation, with a 1½-story side wing and a stone and clapboard addition of 1871, in the Erie Canal village of Middleport. Listed on the National Register in 2012.',
  look='Medina sandstone walls on a limestone foundation; its doors have porches on Doric columns. Private home.',
  accn='Private, 97 South Main Street; look from the street.',
  links=[W('William Taylor House (Middleport, New York)'),NR('12000998','William Taylor House')],
  conf=None, th=None, thn=None, brick='no', hours=''),
]

PIN_NOTES={
 'lockport-cave-holly-tunnel':'The cave company\'s building at 5 Gooding Street as OpenStreetMap maps it (the geocoder agrees within 10 m); the tunnel runs under the town from here, so the pin is the ticket office and tour start. The aerial shows a small building at the head of the lock flight, east of the Pine Street bridge.',
 'bond-hawley-house-lockport':'OpenStreetMap\'s museum point for the Bond-Hawley House, 143 Ontario Street; the geocoder agrees within 5 m. The aerial shows the ring over a house lot with lawn on Ontario Street.',
 'cold-springs-cemetery-lockport':'Between the address point (4849 Cold Springs Road) and OpenStreetMap\'s cemetery area, inside the grounds. The aerial shows rows of graves and curving drives round the pin.',
 'niagara-county-courthouse-lockport':'OpenStreetMap\'s courthouse point, 175 Hawley Street; the clerk\'s office is across Niagara Street to the north. The aerial shows the pin on a large building with a smaller square building across the street to the north.',
 'bewley-building-lockport':'Geocoder point for 4 Market Street. The aerial shows the pin on a tall corner building at Main and Market streets.',
 'fm-building-lockport':'Geocoder point for 116 Main Street. The aerial shows the pin on a corner building at Main and Locust streets.',
 'post-office-lockport':'Geocoder point for 1 East Avenue; Wikipedia\'s point is 30 m away. The aerial shows the pin on a large square building at the east end of downtown.',
 'lowertown-historic-district-lockport':"Wikipedia's point for the district fell on an apartment block by the woods east of the core, so the pin is the geocoder point for 363 Market Street, the Washington Hunt House, among the Market Street houses the district is known for; an area pin.",
 'pound-hitchins-house-lockport':"Wikipedia's point (43.15306, -78.70694) fell on a solar farm, so it was not used. The pin is the house as the aerial shows it, south of Summit Street with its rear wing, about 50 m back from the road, where the geocoder puts 325 Summit Street (the Register form's address) within 5 m.",
 'hopkins-house-lockport':'Geocoder point for 83 Monroe Street. The aerial shows the pin on a house among city lots.',
 'district-10-schoolhouse-hartland':"The geocoder put 9713 Seaman Road in the crossroads; the pin is the small gabled building on the northeast corner of Seaman and Carmen roads on the aerial, beside the marker's position. Not confirmed from the ground that it is the school.",
 'harrington-cobblestone-farm-hartland':'Geocoder point for 8993 Ridge Road; the Cobblestone Society\'s point is within 20 m. The aerial shows the pin on the house north of Ridge Road, with farm buildings behind.',
 'bixby-cobblestone-house-hartland':"The Cobblestone Society's point for 2888 Carmen Road, on the house west of the road (the geocoder point was on the road, 35 m east).",
 'amzi-bradley-farmstead-hartland':'Geocoder point for 8915 Bradley Road. The aerial shows the pin on a house on the north side of Bradley Road.',
 'first-baptist-church-newfane':"The Cobblestone Society's point for 6047 East Avenue; the geocoder agrees within 10 m. The marker's point, 40 m south, was on the street.",
 'north-ridge-methodist-church':'The Cobblestone Society\'s point for the church at 3930 North Ridge Road. The aerial shows the pin on a long building south of North Ridge Road with a parking lot beside it.',
 'van-horn-mansion-newfane':'The geocoder point for 2159 Lockport-Olcott Road, moved 22 m west onto the house on the aerial.',
 'william-taylor-house-middleport':"Wikipedia's point fell in trees west of South Main Street; the pin is the building OpenStreetMap maps at 97 South Main Street, the Register record's address, which the geocoder gives within 10 m.",
}
