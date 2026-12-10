# December 10, 2026: places finished from the leads queue (tools/leadq.py, sixteen leads handed out to a scheduled session).
# Every fact below comes from a page opened in this session: Wikipedia read as raw text, National Register records and forms
# (npgallery), and the local histories named in each entry's links. Leads that came from videos were tips only.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
ST='On a city street: look from the pavement. Street parking only; no lot was looked for.'

BATCH={'key':'leads_qrgw','label':'Leads finished: Walla Walla, Denver, Indianapolis, Heber Springs','added':'2026-12-10 07:52'}

PLACES=[
N('third-national-bank-walla-walla','Third National Bank building (2 West Main Street)','Walla Walla','wa','civic','standing',46.06687,-118.33971,'site','view','walk','','1876, front 1920',
  'The corner building at Main and Second, part of the Quinn Building, held a dry-goods store from 1876 and a drugstore from 1901. The Third National Bank of Walla Walla, chartered in 1908, bought the Quinn property in 1912 and moved in; in 1920 it remodelled the building and gave it the heavily ornamented front seen today. The bank was gone by 1928, when it was liquidated and succeeded by the Union Bank & Trust Co. The building then held a jeweller, barbecue places and, from 1941 to 1973, the Corner Cafe, and is now offices.',
  'The two-storey corner front of 1920 at 2 West Main Street, covered in ornament that a local historian likens to the decoration on a cake. The inside is offices today and nothing of the bank or the cafe is said to survive there. Interior not checked.',
  '',
  'Private offices: look from the street. '+ST,
  [L('Historic Walla Walla and Its Buildings (Susan Monahan, 2012): The Corner Cafe','https://smonahan48.blogspot.com/2012/03'),
   L('Society of Paper Money Collectors bank lookup: Third National Bank of Walla Walla, charter 9068','https://banklookup.spmc.org/bank/9068')],
  brick='?'),

N('cheesman-memorial-pavilion-denver','Cheesman Memorial Pavilion, Cheesman Park','Denver','co','inst','standing',39.7323,-104.96514,'exact','public','walk','','1908',
  'Cheesman Park was laid out on the old Prospect Hill Cemetery, opened in 1858. When the city turned it into a park, the bodies were to be moved, but the work stopped in scandal and more than 5,000 burials are said to have been left in the ground; the park opened in 1907. Walter Cheesman\'s family paid for the neoclassical marble pavilion at the park\'s highest point after his death, and it was built in 1908 of Colorado Yule marble, on a raised platform with balustrades, fountains and stairs. From 1934 to 1972 the Denver Post staged open-air musicals and operas there. By the 1970s it was in bad repair; the city restored the pavilion but replaced the platform with lawns and plain steps.',
  'The white marble colonnade and its reflecting pools on the east side of the park, with long views west over the meadow toward the mountains. The original platform, fountains and grand stairs are gone; only the pavilion and the pools are left of the first design.',
  '',
  'A Denver city park (Denver Parks and Recreation), open to all; Cheesman Park is listed on the National Register as part of the Denver park and parkway system. Park hours not checked. Street parking round the park; the nearest mapped lot is at the Denver Botanic Gardens to the east.',
  [W('Cheesman Park, Denver'),
   L('History Colorado: Cheesman Park (National Register, 1986)','https://historycolorado.org/node/6040'),
   L('Denver Parks and Recreation: Cheesman Park improvements','https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Planning-Design-Construction-Community-Engagement/Park-Facility-Projects/Cheesman-Park-Playground-Picnic-Area-Walk-Improvements')],
  brick='no',bcol='none'),

N('ambassador-apartments-indianapolis','The Ambassador','Indianapolis','in','landmark','standing',39.77907,-86.15614,'exact','view','walk','','1924',
  'A six-storey building of shops and apartments at 39 East 9th Street, the last of seven apartment houses built along a block and a half of North Pennsylvania Street. The Register form calls it Thomas A. Moynahan\'s building: it was ready for its elevators in January 1924 and for tenants that fall, and was at once one of the most fashionable addresses downtown. It was listed on the National Register in 1983 and is still apartments.',
  'The long north front on 9th Street in tan brick and terra cotta: a round-arched entrance with little columns carved in chevrons, spirals and stars, pilasters with terra cotta capitals in the manner of Louis Sullivan, and a richly ornamented band round the top-floor windows. The shop fronts on the ground floor have newer plate glass, and a few original glass transoms are left. Interior not checked.',
  '',
  'A private apartment building: look from the street. '+ST,
  [W('The Ambassador (Indianapolis, Indiana)'),NR('83000054','Ambassador'),
   L('Downtown Indy: The Ambassador at Library Square','https://downtownindy.org/go/the-ambassador-at-library-square')],
  brick='no',bcol='buff'),

N('cleburne-county-farm-cemetery','Cleburne County Farm Cemetery','Heber Springs','ar','burial','standing',35.45534,-92.03722,'site','view','drive','','1896–1943',
  'The burying ground of Cleburne County\'s poor farm, where the county kept people with nowhere else to go from 1896 until 1936, when the main house burned and the farm closed. Seventeen people are buried here. From 1935 to 1942 Civilian Conservation Corps Camp Heber (No. 3782) stood on part of the farm land to the north-west; the county sold the land in 1943, and a housing subdivision was begun on it about 1990. The cemetery is the last piece of the county farm, and was listed on the National Register in 2005.',
  'A small plot behind a wood and wire fence with about ten fieldstone grave markers and a granite monument, put up about 1982 by the Cleburne County Historical Society, reading "CLEBURNE COUNTY FARM CEMETERY 1896-1943" with the names of those buried. The Register form says a few features of the CCC camp are left to the north-west, without saying what they are.',
  '',
  'On private land at the south-east corner of Plantation Drive East and Deer Run in the Mountainair subdivision, about 2.5 miles south of downtown Heber Springs, among houses. Look from the street; do not go onto the lots round it. Whether the subdivision streets are public was not checked.',
  [W('Cleburne County Farm Cemetery'),NR('05001066','Cleburne County Farm Cemetery'),
   L('National Register nomination form (Arkansas, 2005)','https://npgallery.nps.gov/GetAsset/49fa14e4-fc7f-4937-852e-4d3a1eb4ee0b')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'third-national-bank-walla-walla':'Address lookup of 2 West Main Street; on the aerial it falls on the corner block of Main and Second, which could not be told apart from its neighbours from above, so the pin marks the site.',
 'cheesman-memorial-pavilion-denver':'OpenStreetMap\'s building for the Cheesman Park Pavilion.',
 'ambassador-apartments-indianapolis':'Address lookup of 39 East 9th Street.',
 'cleburne-county-farm-cemetery':'The Register form puts the cemetery at the south-east corner of Plantation Drive East and Deer Run. Wikipedia\'s coordinate fell on the road junction on the aerial; the pin was moved about 35 m into the wooded corner south-east of it. The fence and stones could not be told apart under the trees, so the pin marks the site.',
}
