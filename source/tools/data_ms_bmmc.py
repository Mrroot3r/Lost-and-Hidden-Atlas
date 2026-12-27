#!/usr/bin/env python3
# Harrison County, Mississippi (Biloxi, Gulfport, Pass Christian, Long Beach, Ship Island), batch ms_bmmc,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory
# (record pages, survey photographs and National Register forms), the National Park Service, Wikipedia, the Historical
# Marker Database, the Mississippi Gulf Coast National Heritage Area, the Castle Sherman family page and the places'
# own operators. Every pin was looked at on an aerial picture (Esri); Castle Sherman's on a 2025 USDA picture too.
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NOM(n,t='National Register nomination form'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def HM(n,t='Historical marker (Historical Marker Database)'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def WP(t,u): return L('Wikipedia: '+t,'https://en.wikipedia.org/wiki/'+u)

BATCH={'key':'ms_bmmc','label':'Mississippi: Harrison County','added':'2026-12-27 10:09'}

PLACES=[
N('fort-massachusetts-ship-island','Fort Massachusetts, Ship Island','Gulfport','ms','fort','standing',30.21238,-88.97217,'exact','boat','boat','forts','1859–1866',
'A brick fort on a barrier island about a dozen miles out from the coast. The Army started it in 1859; Mississippi '
'militia held it unfinished for much of 1861, and Union forces then took the island, finished the fort by 1866 and held '
'thousands of prisoners there. It stayed in use until 1903.',
look='A curved brick wall standing alone on white sand near the boat pier, with arched gun rooms inside, the gun floor '
'above and the open parade in the middle.',
accn='Gulf Islands National Seashore, National Park Service. Reached only by boat: the passenger ferry leaves from the '
'harbor at Jones Park, Gulfport (where US 49 meets US 90; the ferry operator says parking is free), from about mid-March '
'through October. Fort tours are free with a paid ferry ticket. The Park Service page lists the fort as open Wednesday to Sunday, 10:15 a.m. to 2:15 p.m., and closed from November through '
'February. It can also close after hard rain floods it.',
links=[L('National Park Service: Ship Island','https://www.nps.gov/guis/planyourvisit/ship-island.htm'),
L('Ship Island ferry: times and fares','https://msshipisland.com/round-trip-ferry/'),
L('National Park Service: Fort Massachusetts','https://www.nps.gov/guis/learn/historyculture/fort-massachusetts.htm'),
L('American Battlefield Trust: Fort Massachusetts','https://www.battlefields.org/visit/heritage-sites/fort-massachusetts-west-ship-island'),
L('Mississippi Gulf Coast National Heritage Area: Fort Massachusetts','https://msgulfcoastheritage.ms.gov/?p=412'),
WP('Fort Massachusetts','Fort_Massachusetts_(Mississippi)')],
hours='Mid-March to October, by ferry; the fort is listed Wed–Sun 10:15 a.m.–2:15 p.m.',brick='yes',bcol='red',stars='4'),

N('castle-sherman-pass-christian','Castle Sherman','Pass Christian','ms','mansion','standing',30.30593,-89.27647,'exact','view','drive','','1921–1945',
'A homemade concrete castle facing the beach. James M. Sherman, a horticulturist and author, designed it and began '
'pouring it in his late sixties with a young helper, McKinley Bradley, who went on looking after it for 53 years. '
'Sherman died in 1937 with most of it built, and his daughter Jessie Gundlach finished it and lived there. The family’s '
'page dates the start to 1921; the state inventory says 1927, with completion in 1945.',
look='A round turret with battlements, stepped parapets, small arched windows and bands of red brick set into the pale '
'concrete walls, which the family page says are nine inches thick. It came through Hurricanes Camille and Katrina.',
accn='1012 West Beach Boulevard (US 90). A private property: look from the beach side of the road or the sidewalk and '
'do not go onto the grounds. Trees hide part of it.',
links=[L('Castle Sherman: the family’s page','https://sherman.passchristian.net'),MD(10928)],
brick='some',bcol='red',stars='4'),

N('polar-star-lodge-handsboro','Polar Star Masonic Lodge, Handsboro','Gulfport','ms','lodge','standing',30.39783,-89.02970,'exact','view','walk','','c. 1852',
'The hall of Polar Star Lodge, founded in 1852 in Handsboro, then a busy town of foundries, sawmills and a shipyard and '
'now part of Gulfport. A state marker says Jefferson Davis attended the lodge. The state inventory dates the building '
'to about 1852.',
look='A tall two-story white clapboard hall with a plain gable front, raised on red brick piers under live oaks. Survey '
'pictures of December 2023 show it with a lodge sign, shuttered windows and leasing signs on the lawn.',
accn='1229 Pass Road. A private building: see it from the sidewalk. Interior not checked.',
links=[MD(10759),HM(81006,'Handsboro state marker (Historical Marker Database)')],
brick='some',bcol='red',stars='3'),

N('old-brick-house-biloxi','Old Brick House','Biloxi','ms','house','standing',30.41183,-88.88276,'exact','view','walk','','c. 1835–1850',
'A story-and-a-half brick cottage on Back Bay, on land first granted in Spanish times. John L. Henley, later Biloxi’s '
'Civil War mayor, owned it from 1850. Garden clubs rescued it in the 1950s. Katrina put seven feet of water into it; it '
'was restored and rededicated in 2011. The state inventory dates it to about 1850, a heritage page to 1835–1840.',
look='Soft red brick, three layers thick in the outer walls, with a long gallery and dormers. The front faces the water, '
'not the street: the house is older than the road.',
accn='622 Bayview Avenue. Owned by the City of Biloxi and used for receptions and gatherings. See the outside from the '
'street; no page read gave visiting hours.',
links=[MD(9462),NOM(9462),WP('Old Brick House','Old_Brick_House_(Biloxi,_Mississippi)'),
L('Mississippi Gulf Coast National Heritage Area: Old Brick House','https://msgulfcoastheritage.ms.gov/historic/historic-homes/old-brick-house/')],
brick='yes',bcol='red',stars='3'),

N('barqs-bottling-works-biloxi','Biloxi Artesian Bottling Works (birthplace of Barq’s)','Biloxi','ms','brewery','standing',30.39597,-88.87813,'exact','view','walk','','c. 1898',
'The little wooden bottling house where Edward C. Barq first bottled Barq’s root beer. He made soft drinks here until '
'the works moved in the 1930s. Hurricane Zeta nearly wrecked it in 2020; it has since been restored as a bed and '
'breakfast.',
look='A small white clapboard building with a gable front lettered BILOXI ARTESIAN BOTTLING WORKS, Barqs Pop, '
'JerseyCreme, and a state marker on the wall.',
accn='140 Keller Avenue. Private: see it from the street. The inside is for overnight guests.',
links=[MD(10018),L('City of Biloxi walking tour: Barq’s Pop Factory','https://discover.biloxi.ms.us/barqs-pop-factory/'),
L('WXXV News 25: restored as a bed and breakfast','https://www.wxxv25.com/?p=3049380')],
brick='no',bcol='none',stars='3'),

N('brunet-fourchy-house-biloxi','Brunet-Fourchy House (Mary Mahoney’s Old French House)','Biloxi','ms','house','standing',30.39440,-88.88872,'exact','open','walk','','c. 1835',
'A brick Creole cottage of about 1835, often called the oldest house in Biloxi; the state inventory calls it the oldest '
'documented building in the city and says tales of a 1737 date have no basis. It has been Mary Mahoney’s restaurant '
'since 1964.',
look='A story-and-a-half cottage under plaster, with end walls that rise above the roof, paired chimneys and a great '
'live oak over the courtyard. Later restaurant wings surround it.',
accn='Rue Magnolia, just off Beach Boulevard. A working restaurant.',
links=[MD(9846),L('Mary Mahoney’s: hours','https://www.marymahoneys.com/hours/'),
L('Mississippi Gulf Coast National Heritage Area: the house','https://msgulfcoastheritage.ms.gov/mary-mahoneys-old-french-house/')],
hours='Mon–Sat from 11 a.m.; closed Sundays',brick='no',bcol='maybe',stars='3'),

N('scherer-house-biloxi','Scherer House (the Spanish House)','Biloxi','ms','house','standing',30.39485,-88.88845,'exact','view','walk','','c. 1846',
'A town house of the mid-1840s. John Scherer, who came from Switzerland, bought it, and his family lived here from 1847 '
'to 1894.',
look='Two stories of plastered brick with a double gallery across the front and end walls stepped like a staircase '
'above the roof. The pictures the state has are from 1977 and 1988; the building is on the aerial today.',
accn='782 Water Street. See it from the street.',
links=[MD(9864)],
brick='no',bcol='maybe',stars='2'),

N('biloxi-city-hall-old-post-office','Biloxi City Hall (old Post Office and Courthouse)','Biloxi','ms','gov','standing',30.39542,-88.88697,'exact','view','walk','','1905–1908',
'Built by the federal government as a post office, courthouse and customhouse and finished in June 1908. Federal court '
'sat here until 1959, and the building became the city hall in the 1960s.',
look='Gray marble on three floors: a rough arched base, then six tall Corinthian columns, tall windows capped with '
'pointed and rounded hoods, and round windows above.',
accn='140 Lameuse Street. A working city hall: see it from the sidewalk; the upstairs courtroom was not checked.',
links=[MD(9836),NOM(9836),WP('U.S. Post Office, Courthouse, and Customhouse (Biloxi)','United_States_Post_Office,_Courthouse,_and_Customhouse_(Biloxi,_Mississippi)')],
arch='James Knox Taylor',archw='The state inventory record: designed under James Knox Taylor, Supervising Architect of the Treasury.',
brick='no',bcol='none',stars='3'),

N('nativity-cathedral-biloxi','Cathedral of the Nativity of the Blessed Virgin Mary','Biloxi','ms','worship','standing',30.39722,-88.89124,'exact','open','walk','','1902',
'The third church of the parish, dedicated in September 1902: a hurricane took the first in 1869 and a fire the second '
'in 1900. It became a cathedral when the Diocese of Biloxi was made in 1977.',
look='Gothic Revival brickwork with a tall square clock tower, a rose window over pointed doors, and stained glass made '
'in 1906 by Reis and Reis of Munich.',
accn='870 Howard Avenue. A working cathedral. Mass and visiting times were not checked.',
links=[MD(9813)],
hours='?',brick='no',bcol='buff',stars='3'),

N('saenger-theatre-biloxi','Saenger Theatre','Biloxi','ms','theatre','standing',30.39725,-88.89017,'exact','open','walk','','1928–1929',
'A movie palace that also played vaudeville, built for $200,000. The city bought it in 1975 and ran it as a performing '
'arts center. After a long closure it was due to reopen in June 2026.',
look='A red brick front with stone corner blocks, tall pilasters, urns along the parapet and an upright SAENGER sign over '
'the canopy.',
accn='170 Reynoir Street. City-owned theatre: the inside is seen at performances.',
links=[MD(9795),L('Gulf Coast Weekend: the 2026 reopening','https://www.gulfcoastweekend.com/2026/05/05/saenger-theatre-set-reopen-june-with-homecoming-performance/')],
hours='Open for performances',brick='yes',bcol='red',stars='3'),

N('old-biloxi-library','Old Biloxi Library','Biloxi','ms','library','standing',30.39449,-88.88688,'exact','view','walk','','1924',
'Built in 1924 for $19,508 to a design by Carl E. Matthes, this was the city’s library until 1977. The city sold it in '
'1985 and bought it back in 2011 for offices.',
look='A small Mission-style building lifted on a high basement, with a curving scrolled gable and a pair of staircases '
'climbing to the arched front door.',
accn='124 Lameuse Street. City offices: see it from the sidewalk.',
links=[MD(9833)],
arch='Carl E. Matthes',builder='Manuel & Wetzel',archw='The state inventory record.',
brick='no',bcol='maybe',stars='2'),

N('old-biloxi-cemetery','Old Biloxi Cemetery','Biloxi','ms','burial','standing',30.39557,-88.90729,'area','public','walk','','1841',
'Burials were being recorded here by 1841, and the ground may have been used much earlier; the Fayard heirs deeded it to '
'the town in 1844. The potter George Ohr and Confederate General Joseph R. Davis are buried here.',
look='About thirty acres of headstones, box tombs, mausoleums and iron plot fences under old trees, with the oldest part '
'nearest the beach. Some stones were repaired after Katrina.',
accn='1166 Irish Hill Drive, just back from Beach Boulevard. The heirs deeded the ground to the town in 1844, and the city publishes a tour of it: visit in daylight. Posted hours were not '
'checked. Self-guided tours with costumed readers have been held some years.',
links=[MD(10230),L('City of Biloxi: Old Biloxi Cemetery Tour','https://discover.biloxi.ms.us/old-biloxi-cemetery-tour/')],
brick='?',stars='3'),

N('gulf-ship-island-office-building-gulfport','Gulf and Ship Island Railroad office building','Gulfport','ms','rail','standing',30.36686,-89.09410,'exact','view','walk','stations','1903',
'The headquarters of the railroad that carried Mississippi pine to the new port of Gulfport. It opened in March 1903, '
'built of stones that ships had dumped as ballast at the pier when they loaded lumber. Metal panels hid it from the '
'1950s until 1984.',
look='Three stories of stone and stucco with a row of arched windows along the top floor, a heavy cornice on brackets and '
'the railroad’s name across the front.',
accn='2605 13th Street. See it from the sidewalk; its present use was not checked.',
links=[MD(10608)],
arch='Thomas Sully',archw='The state inventory record.',
stone='GULF & SHIP ISLAND R R OFFICE',stonew='The state inventory record quotes the sign board, and its 2012 survey photograph shows it.',
brick='no',bcol='none',stars='3'),

N('gulfport-union-depot','Gulfport Union Depot','Gulfport','ms','rail','standing',30.36882,-89.09509,'exact','view','walk','stations','1904',
'Built in 1904 where the Gulf and Ship Island Railroad crossed the Louisville and Nashville, serving both lines from one '
'corner.',
look='A long one-story red brick depot bent in an L, with a curved front at the angle, wide eaves on big brackets and '
'freight doors with chevron boards. Amtrak’s platform is on the north side.',
accn='1419 27th Avenue. See it from the street and the parking area; whether any room is open to visitors was not '
'checked. Stay off the tracks.',
links=[MD(10670),L('Great American Stations: Gulfport','https://www.greatamericanstations.com/stations/gulfport-ms-guf/')],
brick='yes',bcol='red',stars='2'),

N('gulfport-post-office-customhouse','Old Gulfport Post Office and Customhouse','Gulfport','ms','post','standing',30.36686,-89.09257,'exact','view','walk','','1909–1910',
'A federal post office and customhouse from the young port’s first years, finished in 1910. A rear wing was added in '
'1963.',
look='Pale cut stone in Italian Renaissance style, with an arcade of arches along the front, a balcony above it and a red '
'tile roof.',
accn='2421 13th Street. See it from the sidewalk; its present use was not checked.',
links=[MD(10672),WP('US Post Office and Customhouse (Gulfport)','United_States_Post_Office_and_Customhouse_(Gulfport,_Mississippi)')],
arch='James Knox Taylor',archw='The state inventory record: designed and built under James Knox Taylor, Supervising Architect of the Treasury.',
brick='no',bcol='none',stars='2'),

N('old-gulfport-high-school','Old Gulfport High School','Gulfport','ms','school','standing',30.36974,-89.08675,'exact','view','walk','','1923',
'Gulfport’s high school of 1923, later the central junior high. It now serves the federal court.',
look='A very long two-story brick building in Tudor style around a courtyard, its bays marked by brick pilasters, with '
'patterned brickwork and a stone-trimmed center.',
accn='2016 15th Street. Federal court offices: see it from the public sidewalk, and expect security rules about cameras '
'near the doors.',
links=[MD(35786)],
arch='N. W. Overstreet',archw='The state inventory record.',
brick='yes',bcol='red',stars='2'),

N('centennial-plaza-gulfport','Centennial Plaza (old Gulfport Veterans Hospital)','Gulfport','ms','inst','standing',30.37739,-89.05159,'exact','open','walk','','1922–1950',
'The ground was laid out in 1916 for Mississippi’s centennial fair, which the First World War cancelled. It became a '
'veterans’ hospital, built from 1922. Katrina closed it in 2005, and the old buildings were restored as a resort that '
'opened in 2019.',
look='A campus of white stucco buildings in Spanish Colonial style with red tile roofs and porches, set round a wide green '
'of old live oaks facing the Gulf.',
accn='200 East Beach Boulevard. A working hotel resort: its restaurants take visitors; ask at the desk before walking the '
'grounds. The water park and rooms are for guests.',
links=[MD(10748),WP('Gulfport Veterans Administration Medical Center Historic District','Gulfport_Veterans_Administration_Medical_Center_Historic_District'),
L('Centennial Plaza Resort','https://www.centennialplazams.com/')],
hours='A working hotel',brick='no',bcol='maybe',stars='3'),

N('soria-city-lodge-gulfport','Soria City Lodge No. 542','Gulfport','ms','lodge','standing',30.37605,-89.07758,'exact','view','walk','','1937',
'A Prince Hall Masonic hall put up in 1937, on a $1,000 building permit, in Soria City, a Black neighborhood of the '
'segregation years. Katrina damaged it badly and it was restored.',
look='A two-story white frame hall with a broad gable front, bracketed eaves and rows of arched windows and doors.',
accn='1438 20th Street. A private lodge hall: see it from the street.',
links=[MD(101942)],
brick='no',bcol='none',stars='2'),

N('handsboro-presbyterian-church','Handsboro Presbyterian Church','Gulfport','ms','worship','standing',30.39890,-89.02822,'exact','view','walk','','1891',
'A wooden Carpenter Gothic church built in 1891 after a fire in 1889 destroyed the first one. It was damaged by Katrina '
'and repaired.',
look='White clapboard, a center tower with a small pyramid-roofed cupola, pointed windows with working shutters and '
'scalloped wooden trim over the doors.',
accn='1304 Pass Road. See it from the sidewalk. Service times and interior not checked.',
links=[MD(10760),HM(81007,'Church’s state marker (Historical Marker Database)')],
brick='no',bcol='none',stars='2'),

N('randolph-school-pass-christian','J. W. Randolph School','Pass Christian','ms','school','standing',30.31892,-89.25013,'exact','view','walk','','1927–1928',
'Built for $24,000 as a school for Black children, with help from the Rosenwald Fund, and later named for its principal '
'J. W. Randolph. Katrina wrecked it and demolition was weighed, but former pupils and preservationists saved it; it '
'reopened in 2013 as a senior center.',
look='A low stucco school built round a courtyard, with a hipped roof, tall banks of windows and arched entries.',
accn='315 Clark Avenue. A public senior center: see it from the street, or ask inside.',
links=[MD(11277),WP('J. W. Randolph School','J._W._Randolph_School')],
brick='no',bcol='maybe',stars='2'),

N('scenic-drive-pass-christian','Scenic Drive, Pass Christian','Pass Christian','ms','town','standing',30.31790,-89.24110,'area','public','drive','','c. 1830s–1912',
'Pass Christian was a summer resort for planters and New Orleans families from the 1830s, and their raised beach houses '
'line the drive above the Gulf. Camille in 1969 and Katrina in 2005 took many: of 135 historic properties in the listed '
'district, 70 were destroyed or pulled down after Katrina. The grand hotels are all gone.',
look='Deep galleried cottages and large villas among live oaks, set back from the road, between newer houses and empty '
'lots. Downtown, two small columned bank buildings survive.',
accn='Scenic Drive is a city street along the beach: drive or walk it and see the houses from the road. They are private homes.',
links=[L('National Register nomination: Scenic Drive Historic District','https://www.apps.mdah.ms.gov/nom/dist/66.pdf'),
WP('National Register listings in Harrison County','National_Register_of_Historic_Places_listings_in_Harrison_County,_Mississippi'),
MD(11067,'Inventory record: the old Hancock Bank of 1905')],
brick='?',stars='3'),

N('quarles-house-long-beach','W. J. Quarles House','Long Beach','ms','house','standing',30.35249,-89.15200,'exact','view','walk','','1892',
'The house of W. J. Quarles, one of the first leading settlers of Long Beach, built in 1892 across from the railroad. '
'After Katrina it was moved about 400 feet, in 2011, and restored.',
look='A two-story white wooden house on piers with a gable in the middle of the front, with a small older cottage on the same lot, which a 2013 photograph shows in poor shape.',
accn='181 Old Pass Road East. See it from the street. Its present use was not checked.',
links=[MD(10793),NOM(10793)],
builder='H. Y. Quarles; C. B. Gates',archw='The National Register nomination form.',
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
'fort-massachusetts-ship-island':'On the fort on the aerial picture.',
'castle-sherman-pass-christian':'On the castle’s roof on a July 2025 aerial picture.',
'polar-star-lodge-handsboro':'State inventory point, on the hall.',
'old-brick-house-biloxi':'State inventory point, on the house.',
'barqs-bottling-works-biloxi':'State inventory point, on the building.',
'brunet-fourchy-house-biloxi':'At the restaurant buildings on Rue Magnolia; the old cottage is partly hidden by its oak.',
'scherer-house-biloxi':'State inventory point, on the house.',
'biloxi-city-hall-old-post-office':'State inventory point, on the building.',
'nativity-cathedral-biloxi':'State inventory point, on the cathedral.',
'saenger-theatre-biloxi':'State inventory point, on the theatre.',
'old-biloxi-library':'State inventory point, on the building.',
'old-biloxi-cemetery':'In the middle of the old part of the cemetery.',
'gulf-ship-island-office-building-gulfport':'State inventory point, on the building.',
'gulfport-union-depot':'State inventory point, on the depot.',
'gulfport-post-office-customhouse':'State inventory point, on the building.',
'old-gulfport-high-school':'State inventory point, on the school.',
'centennial-plaza-gulfport':'On the old administration building.',
'soria-city-lodge-gulfport':'State inventory point, on the hall.',
'handsboro-presbyterian-church':'State inventory point, on the church.',
'randolph-school-pass-christian':'State inventory point, on the school.',
'scenic-drive-pass-christian':'Near the middle of the listed district; the houses run for miles along the drive.',
'quarles-house-long-beach':'State inventory point, on the house.',
}
