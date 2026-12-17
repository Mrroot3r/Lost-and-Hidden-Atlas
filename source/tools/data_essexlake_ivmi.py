# Essex County, New York, the Lake Champlain side: National Register listings the Atlas did not yet have in Port Henry
# (Henry's Garage, the 1883 firehouse, the Lee House block), Whallonsburg (the county poorhouse), Willsboro and Willsboro
# Point (the Clark quarries at Ligonier Point, the stone church, the school, the Aiken house, Edgewater Farm), Boquet,
# Westport (Barber's Point Light, the fairgrounds), Keeseville (the village district and Rembrandt Hall) and Ticonderoga
# (the high school, the steamboat company's marine railway on Lake George).
# Read from Wikipedia, the National Park Service's Register records, the Register forms for Henry's Garage and Ligonier
# Point, Lakes to Locks Passage's Port Henry page, Abandoned Online's two pages on the county home, the Essex County Fair's
# history page, Essex County's fairgrounds page and lakegeorge.com's marine railway page.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
PH=L('Lakes to Locks Passage, Story of Iron, site 24: Port Henry','https://passageport.org/journey/the-story-of-iron-in-crown-point-moriah/24-port-henry/')

BATCH={'key':'essexlake_ivmi','label':'Essex County lake shore, New York','added':'2026-12-17 19:39'}

PLACES=[
# ---- Port Henry ----
N('henrys-garage-port-henry','Henry\'s Garage (Port Henry fire station)','Port Henry','adk','civic','standing',44.04714,-73.46068,'exact','view','drive','','1911–c. 1915',
  'Charles W. Henry started a horse livery in Port Henry in 1903; his teams hauled hay from Vermont farms across the frozen lake in winter and carried mail, goods and passengers round the region, and by 1909 the family had added three automobiles. His son Earl designed this building as his senior thesis at Rensselaer Polytechnic Institute: a garage with room for horses as well as cars, built in 1911 and enlarged northward about 1915. It served as livery, car showroom, repair shop and storage, and at one time carried a Dodge-Plymouth dealership sign, until the family business closed in the late 1960s as the mines failed; since 1971 it has been the village fire station.',
  look='Four floors built into the slope, with walls of coursed concrete block made to look like cut stone. The block and mortar of 1911 were made on the site from cement and mine tailings, and cedar bracing was bolted across the south wall when the mortar mix proved weak. Raised letters in the parapet read "HENRY\'S GARAGE 1911", and inside the later addition the old cornice still carries the ghost of "HENRY BUILDING 1911". The car elevator survives in the tower that rises above the roof; the ground-floor showroom bays were opened up for fire engines. Inside, the form describes pressed-metal ceilings and steel beams marked by Carnegie; it is a working firehouse, not open to visitors.',
  hook='A Rensselaer student\'s thesis, built of mine tailings, with a car elevator.',
  accn='At 14 Church Street, used by the Port Henry Fire Company and for village storage. Look from the street and keep the engine doors clear. The Sherman Free Library and Mount Moriah Presbyterian Church are a few doors along Church Street.',
  links=[NR('100000996','Henry\'s Garage'),L('National Register form: Henry\'s Garage (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/100000996_text'),PH],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Earl Henry', archw='National Register record and form: designed by Earl Henry as his senior thesis at Rensselaer Polytechnic Institute',
  stone='HENRY\'S GARAGE 1911', stonew='National Register form: a large panel with raised lettering in the parapet of the Church Street front reads "HENRY\'S GARAGE 1911"'),

N('port-henry-fire-department-1883','Port Henry Fire Department Building (1883)','Port Henry','adk','civic','standing',44.04853,-73.45978,'site','view','drive','','1883',
  'Port Henry\'s firehouse of 1883, in the Romanesque style. It stopped being a fire station in 1970; since 1971 the fire company has been in Henry\'s Garage on Church Street.',
  look='A square two-storey brick building about 38 feet each way, with round arches, recessed panels and decorative corbelling in the Romanesque manner, under a flat roof. Its present use and the inside were not checked.',
  accn='At 33 Broad Street (the Park Service\'s address). Look from the street.',
  links=[W('Port Henry Fire Department Building'),NR('95000590','Port Henry Fire Department Building')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('lee-house-van-ornam-block-port-henry','Lee House and the Van Ornam & Murdock Block','Port Henry','adk','civic','standing',44.04825,-73.45932,'site','view','drive','','1874–c. 1880',
  'The heart of Port Henry\'s business street: four joined Italianate buildings put up between 1874 and about 1880, when the iron mines were at their height. The Van Ornam Block and the four-storey Lee House hotel both date from 1874; Lakes to Locks Passage says the hotel had about fifty rooms, one of the first Otis elevators in the country, and put up Rensselaer students on school trips to the mines and furnaces. Then come a wooden building of about 1880 with a stamped-metal front and the flat-roofed brick Harlan building of the same years.',
  look='The 3½-storey Van Ornam Block with its heavy bracketed wooden cornice, the four-storey brick Lee House, the pressed-metal front and the Harlan building, one after another on Main Street. The Lee House is senior apartments; inside not checked.',
  accn='On Main Street in the village; look from the sidewalk. The Lee House is a home for older people: do not go in.',
  links=[W('Van Ornam & Murdock Block'),NR('82001172','Van Ornam & Murdock Block'),PH],
  conf=None, th=None, thn=None, brick='?', hours=''),

# ---- Whallonsburg ----
N('essex-county-home-whallonsburg','Essex County Home and Farm (the county poorhouse)','Whallonsburg','adk','inst','standing',44.25651,-73.41156,'site','view','drive','','1860–1980',
  'After an 1824 state law, Essex County bought a 45-acre farm south of Whallonsburg in 1832 for its poor. Its first building was condemned as decayed in 1858, and the brick Home Building, by Dowling and Prescott, opened in March 1860; a kitchen and dining building followed in 1873, an east wing in 1874, and an infirmary in 1899 after the home began taking in the old and sick. The state condemned the infirmary in 1964 as a fire hazard; the home closed in 1980. Daytop Village owned it next, then from 2002 the Leaveners Community Foundation, which meant to make it a respite center; in 2020 a caretaker was repairing the Home Building.',
  look='A tight cluster of four brick buildings on fieldstone foundations (the two-storey Home Building, the milk house, the kitchen and dining building and the 2½-storey infirmary), with an equipment shed, a dairy barn and a hog and chicken house, and the home\'s burial ground, which is part of the listing. Abandoned Online\'s 2020 visit found old balsam-fir woodwork and pressed-tin walls in the Home Building and the other two big buildings used for storage.',
  hook='Essex County\'s poor farm, 120 years of it, in four brick buildings by the highway.',
  accn='Private land of a foundation (2002 owner, as of 2020), beside NY 22 south of Whallonsburg (1447 Route 22). Look from the road; do not go onto the grounds or into the buildings. Where the cemetery lies was not checked.',
  links=[W('Essex County Home and Farm'),NR('82003357','Essex County Home and Farm'),
         L('Abandoned Online: The Essex County Home and Farm (2020)','https://abandonedonline.net/the-essex-county-home-and-farm'),
         L('Abandoned Online: Essex County Home','https://abandonedonline.net/location/essex-county-home')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Dowling & Prescott', archw='National Register record (architects Dowling & Prescott); Abandoned Online says Dowling & Prescott built the Home Building in 1859-1860 for $3,000'),

# ---- Boquet, Willsboro, Willsboro Point ----
N('boquet-chapel-essex','Boquet Chapel (Foothills Baptist Church, the Register\'s Church of the Nazarene)','Essex','adk','worship','standing',44.30194,-73.40194,'site','view','drive','','1855',
  'Built in 1855 for St. John\'s Episcopal Church, three years after Richard Upjohn published its design in his book Rural Architecture; Wikipedia quotes the Register\'s praise of it as a remarkably untouched example of the simplest of Upjohn\'s standard church designs. St. John\'s moved to a new church in Essex in 1880 and sold the chapel to a union church of Presbyterians and Baptists, who used it until 1922. It reopened as the Church of the Nazarene in 1949 and became Foothills Baptist Church in 2005.',
  look='A small Carpenter Gothic wooden church on NY 22 in the hamlet of Boquet, about 200 m from the stone Octagonal Schoolhouse. Interior not checked.',
  accn='An active church at 2172 NY Route 22, west of Essex village; look from the road. Service times were not checked.',
  links=[W('Foothills Baptist Church (Essex, New York)'),NR('73001189','Church of the Nazarene')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Richard Upjohn', archw='Wikipedia: follows a design Richard Upjohn published in Rural Architecture (1852); the Register record lists the architect as unknown',
  apart='octagonal-schoolhouse-boquet: a church and a schoolhouse, two buildings about 200 m apart'),

N('willsboro-congregational-church','Willsboro Congregational Church','Willsboro','adk','worship','standing',44.36365,-73.39282,'exact','view','drive','','1834',
  'Willsboro\'s Congregational church, built in 1834 of limestone, a plain rectangle with a gable roof and a bell tower set into its east end.',
  look='The stone church on NY 22 in the village, with its engaged bell tower. Interior not checked.',
  accn='An active church on NY 22 (Main Street) in Willsboro; look from the street. Service times were not checked.',
  links=[W('Willsboro Congregational Church'),NR('84002391','Willsboro Congregational Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('willsboro-school','The Willsboro School (Champlain Valley Senior Community)','Willsboro','adk','civic','standing',44.36474,-73.3901,'exact','view','drive','','1927',
  'A three-storey red brick school of 1927, built to the state\'s standard school plans of the time, 130 by 60 feet, with an addition of 1952. It closed in 2001. Facing demolition, it was bought by the developer Eli Schwartzberg, who had it listed on the Register in 2010 and turned it into the Champlain Valley Senior Community, opened in 2013.',
  look='A Neoclassical red brick front of 1927 with the 1952 wing behind. It is a home for older people; inside not checked.',
  accn='At 10 Gilliland Lane (formerly 29 School Street); a residence for older people. Look from the street.',
  links=[W('The Willsboro School'),NR('10000135','The Willsboro School')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Walter P. Pember', archw='National Register record (architect Pember, Walter P.)'),

N('abraham-aiken-house-willsboro','Abraham Aiken House','Willsboro','adk','landmark','standing',44.34333,-73.36278,'area','view','drive','','c. 1807',
  'A Georgian brick house of about 1807. With it on the property are a horse barn of about the same date, a tenant\'s cottage of about 1840 and five stone-lined wells.',
  look='A 2½-storey brick house with a gable roof and a Palladian window in the middle of the upper floor. Private; inside not checked.',
  accn='A private house near NY 22 and Lakeshore Road (the Park Service\'s location) south of Willsboro village. Look from the road only.',
  links=[W('Abraham Aiken House'),NR('89000465','Abraham Aiken House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Abraham Aiken', archw='National Register record (architect Aiken, Abraham)'),

N('edgewater-farm-willsboro-point','Edgewater Farm (Rowley house)','Willsboro Point','adk','landmark','standing',44.40139,-73.38444,'area','view','drive','','c. 1796–c. 1820',
  'A lakeside farm on Willsboro Point whose main house, the Rowley house, dates from about 1812 and was raided by the British in the War of 1812; its service wings are older and newer, about 1796 and about 1820. A horse barn, a cow and hay barn, a creamery and a family cemetery are on the property.',
  look='A two-storey, five-bay frame house with an elaborate Greek Revival doorway and portico, and behind it a kitchen wing and a shop and carriage barn in one long ell. Private; inside not checked.',
  accn='A private farm at 470 Point Road (the Park Service\'s address). Look from the road only.',
  links=[W('Edgewater Farm'),NR('88000035','Edgewater Farm')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('ligonier-point-clark-quarry-willsboro','Ligonier Point: the Clark quarries and quarry village','Willsboro','adk','industry','ruins',44.41556,-73.37528,'area','boat','boat','','c. 1823–c. 1894',
  'For about seventy years the Clark family quarried Chazy limestone on Ligonier Point and shipped it from their own wharf. The Register form says the stone went into the piers of the Brooklyn Bridge and the foundations of the State Capitol at Albany, and into Champlain Canal locks, the Troy waterworks, breakwaters at Burlington and Plattsburgh, lighthouses on the lake (Bluff Point among them) and churches in Albany and Troy; a second quarry was opened in 1877-78 to finish the Brooklyn Bridge contract. The family also farmed and built boats here, and their houses stand: Old Elm, a limestone house of 1841, and Scragwood, built in stages from the 1830s to the 1870s.',
  look='The form describes the principal quarry, about a tenth of it flooded, with drill marks, wedges and the anchors of its derrick guy-wires; the second and third quarries; the cellar holes of the quarry village (store, blacksmith, cutting shop and stone shed) in a walled field near Old Elm; the stone foundation of a boarding house near the old wharf; drill holes from the boatyard\'s marine railway; and the remains of the racing yacht Narragansett, about 1880. None of this was seen for this entry, and whether any of it shows from the water was not checked.',
  hook='The quiet point on Lake Champlain that holds up the Brooklyn Bridge.',
  accn='A Register district of houses on private land with several owners at the end of Point Road on Willsboro Point; no public way in was found. The shore is seen from Lake Champlain by boat; do not land or walk onto the properties.',
  links=[W('Ligonier Point Historic District'),NR('12001129','Ligonier Point Historic District'),
         L('National Register form: Ligonier Point Historic District (PDF, National Archives)','https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/12001129.pdf')],
  conf=None, th=None, thn=None, brick='no', hours='',
  builder='Warren Gibbs', archw='National Register record: Gibbs, Warren, mason of Old Elm'),

# ---- Westport ----
N('barbers-point-light-westport','Barber\'s Point Light','Westport','adk','light','standing',44.15435,-73.40441,'exact','boat','boat','','1872–1935',
  'Hezekiah Barber settled the point from 1785 and ran a ferry from it. The Lighthouse Board asked for a light here in 1868, but trouble getting title to the land held building back until 1872. It used the Second Empire design of the Colchester Reef light across the lake, built here in blue limestone instead of the usual granite, with a barn for the keeper\'s horse because the station was so isolated. The light was put out in 1935 in favour of an automatic beacon on a steel tower at the water\'s edge, and the old lighthouse became a private home.',
  look='The Second Empire lighthouse in blue limestone; its roof, once brown, is now painted white, and a small addition of the mid-1950s left its look largely as it was. Private; inside not checked.',
  hook='A lighthouse in blue limestone that became somebody\'s house.',
  accn='A private residence on Barber Lane, inside the Camp Dudley Road Historic District south of Westport. Seen best from the lake; whether Barber Lane is a public road was not checked. Do not walk onto the property.',
  links=[W('Barber\'s Point Light (New York)'),W('Camp Dudley Road Historic District'),NR('93001136','Camp Dudley Road Historic District')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('essex-county-fairgrounds-westport','Essex County Fairgrounds','Westport','adk','amuse','standing',44.18594,-73.44686,'site','view','drive','','1885',
  'The fair\'s own page traces it to an Essex and Clinton County fair of 1848, and gives Elkanah Watson as its founder. The Essex County Agricultural Society bought the present grounds in parcels between 1885 and 1889 and spent another $1,700 on the racetrack and buildings. The grandstand, the judges\' stand, Floral Hall and the racetrack were among the first things on the ground when the fair opened here in 1885 (Wikipedia, from the Register); the fair\'s own page dates the grandstand and agricultural building to just after 1900. The Cooperative Extension building of about 1923 has an octagonal cupola, and 4-H barns have been added by volunteers since 1941.',
  look='The old grandstand facing the oval racetrack, the judges\' stand, Floral Hall (completely renovated in 2004 to its old look), the two-storey Colonial Revival extension building with its octagonal cupola, and the barns: 15 buildings and seven structures count toward the listing. The county\'s page also names a firemen\'s museum on the grounds.',
  accn='The county\'s fairgrounds at 3 Sisco Street, rented out for events through Essex County\'s public works department; the Essex County Agricultural Society runs the fair each summer (dates and admission on its site, not read). Outside the fair and events, look from Sisco Street.',
  links=[W('Essex County Fairgrounds'),NR('05000993','Essex County Fairgrounds'),
         L('Essex County Fair: history','https://www.essexcountyfair.org/history'),L('Essex County: Fairgrounds','https://essexcountyny.gov/fairgrounds/')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

# ---- Keeseville ----
N('keeseville-historic-district','Keeseville village (Keeseville Historic District)','Keeseville','adk','town','standing',44.50444,-73.48278,'area','public','walk','','1820–1936',
  'A water-powered mill village on the Ausable River, which runs through its middle and is the line between Essex and Clinton counties. The Register district, listed in 1983, holds 142 buildings of 1820 to 1936 on the streets near the river: mills and shops, workers\' houses and the houses of the men who owned them, and two old bridges. Many are of the local river sandstone, and many were designed and built by the local craftsmen Seneca and Isaac Perry. Isaac Perry grew up here and was later the architect in charge of the State Capitol at Albany, from 1883 to its completion in 1899.',
  look='Classical, Gothic Revival and Italianate houses and commercial buildings, many in sandstone, on the streets either side of the river, with the 1823 Richard Keese II house among them. The stone arch bridge, the swing footbridge and the double-span truss bridge each have their own entries.',
  hook='A sandstone mill village where the State Capitol\'s architect grew up.',
  accn='Public streets of the village, roughly bounded by Vine, Chesterfield, Clinton, Hill, Pleasant, Front and Beech streets. Most buildings are private: look from the street.',
  links=[W('Keeseville Historic District'),NR('83001666','Keeseville Historic District'),W('Isaac G. Perry')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart=['upper-bridge-keeseville: the bridge is one structure inside the village district','swing-bridge-keeseville: the footbridge is one structure inside the village district','stone-arch-bridge-keeseville: the bridge is one structure inside the village district']),

N('rembrandt-hall-keeseville','Rembrandt Hall','Keeseville','adk','landmark','standing',44.50194,-73.4775,'area','view','walk','','1851',
  'A Gothic Revival cottage of 1851 built for Emma Clara Peale Barton, the daughter of the painter Rembrandt Peale and wife of Caleb D. Barton. Wikipedia\'s article on the house and the Register record give it to Isaac G. Perry, the Keeseville builder who later finished the State Capitol at Albany; Wikipedia\'s article on Perry says his Keeseville work is not well documented and that the house has a spiral staircase by the Perrys.',
  look='A 1½-storey brick cottage with a two-storey entrance pavilion in the middle between two matching bay windows. The noted rounded staircase is inside; private, not open.',
  accn='A private house on Clinton Street (the Park Service\'s location). Look from the street only.',
  links=[W('Rembrandt Hall'),NR('83001677','Rembrandt Hall'),W('Isaac G. Perry')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Isaac G. Perry', archw='National Register record (architect Perry, Isaac) and Wikipedia, Rembrandt Hall'),

# ---- Ticonderoga ----
N('ticonderoga-high-school','Ticonderoga High School','Ticonderoga','adk','civic','standing',43.84225,-73.42753,'site','view','drive','','1928–1930',
  'Built in 1928-1930 and still the town\'s public high school, run by the Ticonderoga Central School District.',
  look='A three-storey neo-Georgian building with brick walls and a slate roof, a half-round portico of Corinthian columns with a balustrade, and a copper cupola. A working school: not open to visitors.',
  accn='On Calkins Place; a public school in use. Look from the street, and not during school arrivals and dismissals.',
  links=[W('Ticonderoga High School'),NR('88002201','Ticonderoga High School')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Tooker & Marsh', archw='National Register record (architects Tooker & Marsh)'),

N('crandall-marine-railway-ticonderoga','Crandall Marine Railway (Lake George Steamboat Company dry dock)','Ticonderoga','adk','industry','standing',43.80767,-73.44845,'site','view','drive','','1927',
  'The Lake George Steamboat Company built this marine railway in September 1927 at Heart\'s (Hart) Bay, on Lake George about three miles south-west of Ticonderoga, as its main yard for building, repairing and keeping its boats. A cradle on rails hauls a vessel out of the lake into the dry dock and lets it back down; lakegeorge.com calls it one of the last of its kind still working in the country, and names the Sagamore among the boats hauled here.',
  look='The head house, the tracks running down into the lake and the cradle count toward the listing. Its chains and underwater track are serviced every year. What can be seen from outside the yard was not checked.',
  accn='A working boatyard of the Lake George Steamboat Company at 11 Dry Dock Lane; private. Whether it can be seen from a public road was not checked; do not enter the yard.',
  links=[W('Crandall Marine Railway'),NR('11000251','Crandall Marine Railway'),L('lakegeorge.com: Marine railway','https://lakegeorge.com/history/marine-railway')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'henrys-garage-port-henry':'OpenStreetMap building at 14 Church Street, the address in the Park Service record; the leaf-off aerial shows a large flat-roofed block there.',
 'port-henry-fire-department-1883':'ArcGIS street-address match (interpolated) for 33 Broad Street, the Park Service address; on the leaf-off aerial it falls at the corner of Broad and Main streets beside buildings, and which one is the firehouse was not settled.',
 'lee-house-van-ornam-block-port-henry':'OpenStreetMap point for the Lee House Senior Apartments on Main Street; the leaf-off aerial shows it on the large block on the east side of the street.',
 'essex-county-home-whallonsburg':'The ArcGIS point for 1447 NY Route 22 fell on the highway; moved 48 m west onto the cluster of buildings beside the road on the leaf-off aerial, which fits the source\'s cluster of brick buildings.',
 'boquet-chapel-essex':'Wikipedia coordinate; on the leaf-off aerial it is in a cleared lot on the east side of NY 22 with small buildings next to it, and which is the chapel was not settled.',
 'willsboro-congregational-church':'The Wikipedia coordinate fell in trees; moved 20 m east onto the building beside the parking lot at the road junction on the leaf-off aerial, the one building there of church size.',
 'willsboro-school':'ArcGIS address point for 10 Gilliland Lane, the Park Service address; the leaf-off aerial shows it on the large white-roofed school by the Boquet River.',
 'abraham-aiken-house-willsboro':'Wikipedia coordinate; the leaf-off aerial shows it on a house with a red roof and outbuildings in open fields.',
 'edgewater-farm-willsboro-point':'Wikipedia coordinate; the leaf-off aerial shows only fields and woods at the pin, with houses to the north-east along Point Road, so the farm buildings were not found: kept as area.',
 'ligonier-point-clark-quarry-willsboro':'Wikipedia coordinate for the district, beside a house on the road down the point; the quarries were not picked out on the leaf-off aerial: kept as area.',
 'barbers-point-light-westport':'OpenStreetMap lighthouse point (122 Barber Lane), 10 m from the Wikipedia coordinate; the leaf-off aerial shows the building on the shore of the point.',
 'essex-county-fairgrounds-westport':'The ArcGIS point for 3 Sisco Street fell at a road junction; moved about 90 m north into the grounds, between the oval racetrack and the long red barns seen on the leaf-off aerial.',
 'keeseville-historic-district':'Wikipedia coordinate for the district; on the leaf-off aerial it is on the street beside the Ausable River falls in the middle of the village.',
 'rembrandt-hall-keeseville':'Wikipedia coordinate; on the leaf-off aerial it falls in trees with a house about 50 m east, so the house was not settled: kept as area.',
 'ticonderoga-high-school':'OpenStreetMap school point at 5 Calkins Place; the leaf-off aerial shows it on the big school with the half-round drive in front.',
 'crandall-marine-railway-ticonderoga':'ArcGIS address point for 11 Dry Dock Lane, the Park Service address; the leaf-off aerial shows the long shed and the rails running down into the bay there.',
}
