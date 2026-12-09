# December 9, 2026 (UTC): places that began as leads in the queue (tools/leadq.py), settled in one scheduled leads run.
# A former technical high school in Harrisburg, the National Academy of Sciences building in Washington, the 1915
# Lincoln High School in Nebraska, the Magog textile mills in Quebec and the Glendon iron furnace remains in Hugh
# Moore Park at Easton, Pennsylvania.
from data_b import N
from data_ma import W

NRHP_HTHS=['National Register record: Harrisburg Technical High School','https://npgallery.nps.gov/AssetDetail/NRIS/82001533']
NRHP_NAS=['National Register record: National Academy of Sciences','https://npgallery.nps.gov/AssetDetail/NRIS/74002168']
AO_NAS=['Atlas Obscura: National Academy of Sciences','https://atlasobscura.com/places/national-academy-of-sciences']
UNL_BD=['UNL Historic Buildings: Berlinghof & Davis','https://archives-spec.unl.edu/unl-historic-buildings/berlinghof-davis']
LPS_LHS=['Lincoln Public Schools: Lincoln High School','https://home.lps.org/pedia/glossary/lhs/']
PC_MAGOG=['Parks Canada: Magog Textile Mill National Historic Site','https://parks.canada.ca/culture/designation/lieu-site/magog-textile']
DFHD_MAGOG=['Directory of Federal Heritage Designations: Magog Textile Mill','https://pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=638']
HM_IRON=['HMdb: marker on the iron works of Hugh Moore Park','https://www.hmdb.org/m.asp?m=157274']
CANALS_WALK=['National Canal Museum: Industry and Iron walk','https://canals.org/events/hugh-moore-park-walk-industry-and-iron-3/']

PLACES=[
N('harrisburg-technical-high-school','Harrisburg Technical High School (Old City Hall)','Harrisburg','pac','civic','standing',40.2634,-76.8803,'site','view','walk','','1905–',
  'A four-storey Collegiate Gothic school of 1910 by the Harrisburg architect Charles Howard Lloyd, built on the front of the old DeWitt School site after a two-storey brick and iron shop wing went up behind it in 1905 for the city\'s new manual-training course. The school closed in 1926, and the city bought it and, to Lloyd\'s plans again, made it the City Hall in 1929. After City Hall moved out in the 1980s it became apartments, the Old City Hall Apartments.',
  'Brick front with brownstone trim on a brownstone foundation (Wikipedia, from the Register nomination). Apartments: the interior is private and was not checked.',
  'A trade school that became City Hall and then flats.',
  'Private apartment building at 423 Walnut Street, two blocks from the State Capitol. Look from the street; street parking and downtown garages.',
  [NRHP_HTHS,W('Harrisburg Technical High School')],
  arch='Charles Howard Lloyd',archw='National Register record (architect Lloyd, Charles Howard); Wikipedia: the 1910 front and the 1929 conversion to City Hall were both his design',brick='some',bcol='mixed'),
N('national-academy-of-sciences-building','National Academy of Sciences Building','Washington','dc','civic','standing',38.893,-77.0477,'site','open','walk','','1924–',
  'The home of the National Academy of Sciences on Constitution Avenue, designed by Bertram Grosvenor Goodhue and dedicated on April 28, 1924, when President Coolidge called it a "Temple of Science". Goodhue mixed classical elements with irregular forms, and worked with the architectural sculptor Lee Lawrie and the muralist Hildreth Meiere on the art that celebrates science. Wings were added later; the Register record also names Harrison and Abramovitz, for work of 1965 and 1970.',
  'The 1924 building\'s art and architecture, with changing art exhibitions inside (Atlas Obscura). The Einstein Memorial stands on its grounds by Constitution Avenue.',
  'A temple to science on the Mall.',
  'Owned by the National Academy of Sciences, 2101 Constitution Avenue NW. Atlas Obscura says the building is open weekdays 9 a.m. to 5 p.m. and closed on weekends and holidays; the Academy\'s own visiting page could not be opened when this was written, so check before going. No parking of its own was checked: Metro (Foggy Bottom) or street parking.',
  [NRHP_NAS,W('National Academy of Sciences Building'),AO_NAS],
  arch='Bertram Grosvenor Goodhue; Harrison and Abramovitz',archw='National Register record (architects Goodhue, Bertram Grosvenor; Harrison & Abramovitz); Wikipedia names Goodhue as the designer',brick='no',bcol='none',hours='?'),
N('lincoln-high-school-ne','Lincoln High School (1915 building)','Lincoln','ne','civic','standing',40.80667,-96.68861,'site','view','walk','','1915–',
  'Lincoln High School, founded in 1871, is the oldest of the city\'s public high schools. Its present building at 2229 J Street was opened in 1915, designed by Berlinghof and Davis, the partnership of George Berlinghof and the young Ellery Davis, among the firm\'s first commissions. Large additions followed in 1927, 1957, 1985 and 1996.',
  'The 1915 school with its later wings. A working school: interior not checked.',
  '',
  'Lincoln Public Schools, 2229 J Street. A working high school: look from the street, and keep off the grounds during the school day.',
  [W('Lincoln High School (Lincoln, Nebraska)'),LPS_LHS,UNL_BD],
  arch='Berlinghof and Davis',archw='UNL Archives and Special Collections, UNL Historic Buildings: Berlinghof & Davis\'s early commissions included Lincoln High School, completed in 1915',brick='no',bcol='buff'),
N('magog-textile-mill','Magog Textile Mill (Dominion Textile)','Magog','qc','industry','standing',45.2625,-72.1411,'site','view','walk','','1883–2011',
  'Alvin Moore and William Hobbs founded the Magog Textile and Print Company in 1883 on the Magog River, and in the spring of 1884 it printed the first cotton cloth made in Canada; until 1899 it was the country\'s only cotton print works. Spinning and weaving were added in 1888, making it the only nineteenth-century mill in Canada that spun, wove, bleached and printed on one site. Dominion Textile owned it from 1905 and grew it to some twenty buildings, with 2,300 workers by 1943; the print works closed in 2008 and the spinning mill in 2011.',
  'Some twenty buildings in the lower town between the river and Principale Street: the oldest are red brick industrial buildings of about 1900, the newer ones windowless and clad in sheet steel. The remains of the railway track that served the site run along it (Parks Canada). A national historic site plaque is at 270 Principale Street East. The satellite picture shows part of the riverside cleared to rubble: how many of the buildings still stand was not checked.',
  'The mill that printed Canada\'s first cotton.',
  'Closed mill complex at 160 Principale Street East; ownership today not checked. Look from Principale Street and the public ways; the federal plaque is at 270 Principale Street East.',
  [PC_MAGOG,DFHD_MAGOG],conf='mixed',brick='some',bcol='red'),
N('glendon-iron-works-hugh-moore-park','Glendon Iron Company furnace foundations (Hugh Moore Park)','Easton','pane','industry','ruins',40.6688,-75.23642,'area','public','walk','canal','1844–1894',
  'The English ironmaster William Firmstone built the Glendon Iron Company\'s first furnace beside the Lehigh Canal near Easton in 1844, and by 1860 its four anthracite furnaces made it one of the largest such iron works in America, with the village of Glendon across the canal. Competition and new methods closed it in 1894, and the furnaces were torn down for salvage; Wikipedia gives the demolition as finished by 1914. Three other iron works stood in or near what is now the park, among them the Lucy Furnace of 1872.',
  'Remains of the plant, among them several furnace foundations, in Hugh Moore Park (marker panel). The National Canal Museum leads walks to the ruins of the Lucy Furnace, the Glendon works and the Abbott Street industrial complex. Exactly where each foundation lies was not checked: the pin is the marker.',
  'Four iron furnaces fed by the canal.',
  'City of Easton\'s Hugh Moore Park, in the Lehigh Canal Register district. A lot on Hugh Moore Park land is mapped about 50 m north of the marker. The National Canal Museum says the Glendon Hill Road bridge into the park is closed and its museum and offices are closed for the rest of 2026; whether the ruins can be reached on foot from the D&L Trail was not checked.',
  [HM_IRON,CANALS_WALK,W('Glendon Iron Company')],conf='mixed',th=[40.66922,-75.23621],thn='Lot on Hugh Moore Park land (OpenStreetMap)',brick='?'),
]

PIN_NOTES={
 'harrisburg-technical-high-school':'Wikipedia infobox coordinate for 423 Walnut Street.',
 'national-academy-of-sciences-building':'Wikipedia infobox coordinate for 2101 Constitution Avenue NW.',
 'lincoln-high-school-ne':'Wikipedia infobox coordinate for the school at 2229 J Street.',
 'magog-textile-mill':'Wikipedia list coordinate, on a large mill building beside the Magog River on the satellite picture; rubble from cleared buildings shows on the riverside just east of it.',
 'glendon-iron-works-hugh-moore-park':'Position of the iron-works marker panel in Hugh Moore Park as given by HMdb; the foundations are somewhere in the park near it. The LiDAR shading shows small round hollows and mounds within about 50 m of the pin, which may be furnace bases.',
}

BATCH={'key':'leads_wdxp','label':'Leads settled December 9, 2026','added':'2026-12-09 07:00'}
