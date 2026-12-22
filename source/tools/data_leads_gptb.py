# December 22, 2026: places finished from the leads queue (tools/leadq.py), one batch of a scheduled leads run.
# Each lead's own row, and a video where one named the place, was a tip only: every fact below is from a source opened
# for this batch (National Register records and forms, Wikipedia read as raw text, Iowa DOT, BikeIowa, the Sioux City
# Public Museum's walking tour, the Historic Districts Council, Brownstoner, Ann Arbor LocalWiki, a University of Michigan
# history page, coveredbridges.net, the Vermont Covered Bridge Society and a foliage writer's account).
from data_b import N
from data_ma import W
BATCH={'key':'leads_gptb','label':'Leads finished: Des Moines, Sioux City, Minneapolis, Ann Arbor, Brooklyn, Moroni, Cambridge (Vermont)','added':'2026-12-22 04:55'}

PLACES=[
N('southwest-fifth-street-bridge-des-moines','Southwest Fifth Street Bridge (Fifth Street Bridge)','Des Moines','ia','landmark','standing',41.57694,-93.61944,'site','public','walk','','1898',
  'A three-span pin-connected Pratt through truss over the Raccoon River, 401 feet long, finished on June 17, 1898 by J. H. Killmar with steel rolled in Pittsburgh by Jones and Laughlin. Killmar had underbid a "combine" of bridge contractors that kept bids high, and the losing bidders fought his contract in the courts, up to the Iowa Supreme Court, before he could build it for about $19,000. Iowa\'s Department of Transportation counts it among the state\'s few surviving pinned Pratt trusses of three or more spans, and one of only three such trusses in a city setting. The sources differ on when cars stopped using it: Wikipedia says it was closed to traffic in 1993 and used as part of a recreational trail, while the 1998 Register form says it still carried vehicles. It was slated for demolition in 2013, saved by money raised by neighbourhood groups, rehabilitated with a new deck as a trail bridge, and reopened on November 11, 2016.',
  'The three steel trusses on stone abutments and concrete-filled steel cylinder piers, with the pins at the joints; the deck is now a wide trail deck. Walk or ride across.',
  '',
  'Owned by the City of Des Moines; a trail bridge on Southwest Fifth Street (Jackson Avenue) at the south edge of downtown, open to people on foot and on bikes. Parking not checked on the ground; trail hours not checked.',
  [W('Southwest Fifth St. Bridge'),['Iowa DOT: Southwest Fifth Street Bridge','https://iowadot.gov/historicbridges/historic-bridges/southwest-fifth-street-bridge'],['National Register record 98000487','https://npgallery.nps.gov/AssetDetail/NRIS/98000487'],['BikeIowa: Fifth Street Bridge rededication','https://bikeiowa.com/News/7174/dm-progress-report-expect-fifth-street-bridge-rededication-this-fall']],
  conf='mixed',brick='no',bcol='none',
  builder='J. H. Killmar; Jones and Laughlin Steel Company',archw='Iowa DOT: "Kilmar finally completed the three-span through truss on June 17, 1898", with steel "rolled in Pittsburgh by Jones and Laughlin Steel Company"; the Register record lists the Des Moines City Engineer, Jones & Laughlin Steel Co. and Killmar'),

N('insurance-exchange-grain-exchange-sioux-city','Insurance Exchange Building (the Grain Exchange of 1916)','Sioux City','ia','civic','standing',42.49766,-96.40457,'exact','view','walk','','1916',
  'Built by the Davidson Realty Company in 1916 as the second home of the Sioux City Grain Exchange, which began in 1907 as the Sioux City Board of Trade and lost its first building, the old Garretson Hotel on 5th Street, to fire on May 24, 1914. The exchange moved out to the Warnock Building in 1928; the building took the name Insurance Exchange from the insurance companies that filled it. When the old city hall burned in 1944 the city\'s offices moved in here until the old Federal Building opened as the new city hall in 1948.',
  'A downtown office building at 507 7th Street, on the Sioux City Public Museum\'s Pierce Street walking tour. Interior not checked.',
  '',
  'A private office building; see it from the street. Street parking downtown; not checked on the ground.',
  [W('Sioux City Grain Exchange'),['Sioux City Public Museum: Pierce Street walking tour (PDF)','https://www.siouxcitymuseum.org/s/Walking-tour-Pierce-Street-2020-update.pdf']],
  brick='?',builder='Davidson Realty Company',archw='Sioux City Public Museum walking tour: "Built by the Davidson Realty Co. in 1916 as the Grain Exchange"'),

N('washburn-fair-oaks-mansion-district-minneapolis','Washburn-Fair Oaks Park and Mansion District (site of Fair Oaks)','Minneapolis','mn','town','standing',44.96013,-93.27404,'site','public','walk','','1884',
  'The park is named for Fair Oaks, the 40-room mansion that E. Townsend Mix built in 1884 for the miller and lawyer William D. Washburn on a landscaped lot two blocks square. Washburn left it to the Minneapolis Park Board when he died in 1912; the board found it too costly to keep and pulled it down in 1924. Around the park stand the mansions of the families who moved out from downtown between the 1870s and about 1930: the Eugene Merrill House of 1884 (the oldest), the Gale Mansion of 1912, two Pillsbury houses, the Crosby houses, and the George H. and Leonora Christian House, now the Hennepin History Museum. The Minneapolis Institute of Art, by McKim, Mead and White and finished in 1915, faces the park from the south.',
  'Nothing is left of Fair Oaks itself: the park is its grounds. Walk the streets round it for the mansions: the Merrill House at 2116 Second Avenue South, the Gale Mansion at 2115 Stevens Avenue South, the Charles S. Pillsbury House at 100 22nd Street East (Tudor Revival), and the Hennepin History Museum. Most are private or offices; interiors not checked.',
  '',
  'Washburn-Fair Oaks Park is a city park of the Minneapolis Park Board, open to the public; park hours not checked. The houses are seen from the street; the Hennepin History Museum is a museum whose hours were not checked. Street parking.',
  [W('Washburn-Fair Oaks Mansion District'),['National Register record 78001544','https://npgallery.nps.gov/AssetDetail/NRIS/78001544']],
  brick='?',arch='E. Townsend Mix',archw='Wikipedia, Washburn-Fair Oaks Mansion District: Fair Oaks was "Built in 1884 by E. Townsend Mix" (the lost mansion only)'),

N('west-engineering-building-ann-arbor','West Engineering Building (West Hall) and the Engineering Arch','Ann Arbor','mi','inst','standing',42.27591,-83.73636,'site','public','walk','','1901–1904',
  'The University of Michigan\'s New Engineering Building, later called West Engineering and now West Hall, was the first campus building designed by Albert Kahn, here in partnership with George D. Mason; work began in 1901. Its arch, built in 1904 and named the Denison Archway after the engineering professor Charles Denison, carries the building over the southeast corner of the Diag. Campus lore says a couple who kiss under the arch at midnight will marry; three old symbols under the arch are thought to be the letters of the engineering society Tau Beta Pi. The building holds university departments and the Marine Hydrodynamics Laboratory.',
  'Walk through the Engineering Arch from South and East University avenues onto the Diag and look up for the three symbols under its top. The building is in university use; interior not checked.',
  '',
  'Owned by the University of Michigan, on its central campus, at South University and East University avenues. The arch is a public walkway onto the Diag. Paid street parking and city garages nearby; not checked.',
  [W('University of Michigan Central Campus Historic District'),['University of Michigan campus histories: The Engineering Arch','https://umich-hist-399.github.io/campus-histories/blurbs/arch'],['Ann Arbor LocalWiki: West Hall','https://localwiki.org/ann-arbor/West_Hall']],
  brick='yes',bcol='red',arch='Albert Kahn; George D. Mason',archw='Wikipedia, University of Michigan Central Campus Historic District: "the West Engineering Building, the first campus building designed by Albert Kahn (in this case in partnership with George D. Mason)"'),

N('st-francis-xavier-church-park-slope','St. Francis Xavier Church, Park Slope','Brooklyn','nyc','worship','standing',40.67432,-73.9782,'exact','view','walk','','1900–1904',
  'The parish was founded in 1886 by the Rev. David J. Hickey, and first met in the parlour of a brownstone at Carroll Street and Sixth Avenue. Its first church, put up by the end of that year, was called the "tin church" for its galvanized metal skin; it was moved to President Street to make way for the present church and still stands there as the parish Lyceum. The Gothic Revival church, of granite trimmed with Indiana limestone and designed by Thomas Houghton, was begun in 1900 and dedicated in 1904. The Queen Anne rectory by Charles Werner, at the President Street corner, is older, of 1889.',
  'A granite Gothic Revival church on Sixth Avenue near President Street, with its 1889 Queen Anne rectory at the President Street corner, and round the corner on President Street the old "tin church", moved there and used as the parish Lyceum. Interior and service times not checked.',
  '',
  'An active Roman Catholic church; see it from the street. Mass times were not checked: the parish\'s own page was not read. Street parking in Park Slope; not checked on the ground.',
  [['Historic Districts Council: St. Francis Xavier R.C. Church','https://6tocelebrate.org/site/st-francis-xavier-r-c-church/'],['Brownstoner: Building of the Day, 225 Sixth Avenue','https://www.brownstoner.com/architecture/building-of-the-day-225-sixth-avenue']],
  brick='no',arch='Thomas Houghton',archw='Historic Districts Council: "225 6th Ave . 1900-04 . Thomas Houghton"; Brownstoner: "Gothic church designed by Thomas Houghton was begun in 1900, and was dedicated in 1904"'),

N('jabez-faux-house-moroni','Jabez Faux House and Barn','Moroni','ut','landmark','standing',39.52639,-111.59,'site','view','drive','','1867',
  'Jabez Faux, a blacksmith and farmer from Yorkshire who joined the Latter-day Saints and settled at Moroni in 1860, lived first in a dugout, then a log cabin, and in 1867 built this two-storey house, where he lived for more than 55 years. The Register listing calls it one of the first brick pioneer homes built in the Sanpete Valley. It stood empty from 1950 to 1970, when Wilsford Clark bought and renovated it.',
  'A two-storey pioneer brick house of 1867 with its barn, the first house south of North 80 Street on the east side of Utah Route 132. Interior not checked.',
  '',
  'A private house: see it from Utah Route 132 and do not go onto the property. Not checked on the ground.',
  [W('Jabez Faux House and Barn'),['National Register record 76001835','https://npgallery.nps.gov/AssetDetail/NRIS/76001835']],
  brick='?'),

N('gates-farm-covered-bridge-cambridge-vt','Gates Farm Covered Bridge','Cambridge','vtc','landmark','standing',44.64573,-72.87245,'exact','view','drive','','1897',
  'A single-span Burr arch truss covered bridge, 82.5 feet long, built in 1897 by George W. Holmes as the "Little Bridge" over the Seymour River where Route 15 crossed it near the Cambridge covered bridge; it is the last Burr arch bridge built in Vermont\'s historic covered-bridge era. The 1927 flood floated it 20 feet downstream before trees caught it. In 1950, when the highway was rebuilt and the Seymour River given a new course that cut the Gates family farm off from its fields, the bridge was moved over the new channel to carry the farm\'s traffic. It was restored in 1995 and raised 18 inches inside for bigger farm machines.',
  'A board-sided covered bridge with a metal roof on concrete abutments, in the fields south of Route 15 a short way east of Cambridge village. The Vermont Covered Bridge Society lists a page titled as a replacement of this bridge that could not be opened when this was written, so its present state is not confirmed.',
  '',
  'On a private working farm, reached only by a private farm track. A writer who visited saw it from the road and was told it should not be approached without the family\'s permission; look from Route 15. Not checked on the ground.',
  [W('Gates Farm Covered Bridge'),['coveredbridges.net: Gates Farm','https://www.new.coveredbridges.net/vermont-bridges/gates-farm'],['Vermont Covered Bridge Society: Little Covered Bridge (original)','https://www.vermontbridges.org/lamoille_county_gates_farm_original-wcg-phase1.shtml'],['New England Fall Foliage: You can\'t get there from here','https://jeff-foliage.com/?p=15571']],
  conf='mixed',brick='no',bcol='none',builder='George W. Holmes',archw='Wikipedia and the Vermont Covered Bridge Society: built by George W. Holmes in 1897'),
]

PIN_NOTES={
 'southwest-fifth-street-bridge-des-moines':'Wikipedia\'s coordinate for the bridge, on the truss over the Raccoon River on the aerial.',
 'insurance-exchange-grain-exchange-sioux-city':'Address point for 507 7th Street from the ArcGIS geocoder, on the building on the aerial.',
 'washburn-fair-oaks-mansion-district-minneapolis':'OpenStreetMap\'s point for Washburn Fair Oaks Park, the heart of the district.',
 'west-engineering-building-ann-arbor':'OpenStreetMap\'s point for West Hall, on the building at the southeast corner of the Diag.',
 'st-francis-xavier-church-park-slope':'OpenStreetMap\'s point for the church at 225 Sixth Avenue.',
 'jabez-faux-house-moroni':'Wikipedia\'s coordinate for the house beside Utah Route 132; the pin marks the site.',
 'gates-farm-covered-bridge-cambridge-vt':'OpenStreetMap\'s line for the covered bridge over the Seymour River, on the bridge on the aerial.',
}
