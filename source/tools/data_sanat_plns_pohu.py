# December 8, 2026: tuberculosis sanatoriums of Iowa, Missouri, Kansas, Nebraska, North Dakota and South Dakota, a batch of
# the themed sanatorium pass. Only the Nebraska state tuberculosis hospital at Kearney could be written up from sources
# that could be opened; the state sanatoria of the other five states are in the batch note's Leads table.
# Sources opened in this session: Wikipedia's article on the George W. Frank House; the National Register record and
# nomination form for the Frank House (73001054); Wikipedia's University of Nebraska at Kearney article; the G.W. Frank
# Museum's own front page (frank.unk.edu).
from data_b import N
from data_ma import W
BATCH={'key':'sanat_plns_pohu','label':'Tuberculosis sanatoriums, Nebraska','added':'2026-12-08 05:46'}
def L(t,u): return [t,u]
FRANK=[W('George W. Frank House'),
   L('National Register record: George W. Frank House','https://npgallery.nps.gov/AssetDetail/NRIS/73001054'),
   L('National Register nomination form (1973)','https://npgallery.nps.gov/GetAsset/278dbc9f-125e-475f-832b-16c3c63f4c3c'),
   L('G.W. Frank Museum of History and Culture','https://frank.unk.edu/frank/')]
PLACES=[
# ---- Nebraska ----
N('frank-house-kearney-ne','George W. Frank House (first building of the Nebraska State Hospital for Tuberculosis)','Kearney','ne','landmark','standing',40.70095,-99.10861,'exact','open','walk','','1886–',
  "George W. Frank, the Kearney canal and power promoter, had this mansion built between 1886 and 1889 to designs by his son's firm, Frank, Bailey and Farmer, and lost it after the Panic of 1893. A doctor ran a private sanitarium on its second floor from 1907, and the state then took it for the Nebraska State Hospital for Tuberculosis: Wikipedia says Georgina Grothan sold it to the state in 1911 and the hospital opened in 1912, while the 1973 Register form says it was sold to the hospital in 1907. The museum calls it the original Nebraska Hospital for the Tuberculous. When the hospital's own buildings went up round it, the house became the staff residence, with the medical superintendent on the main floor, the matron on the second and nurses on the third, and much of its oak woodwork was painted white to look sterile. The hospital closed in 1972, its grounds went to Kearney State College (now the University of Nebraska at Kearney), and the house was restored and opened as a museum.",
  "A two-storey house of Colorado red sandstone in the Shingle style with Richardsonian touches, its deep roof carried out over a veranda along the front. Inside, Wikipedia describes carved golden oak by the local carver John Peter Lindbeck, a staircase with six differently carved newel posts, a stained glass window on the landing nine feet tall, and seven of the ten fireplaces left. The Register form lists what the hospital years took away: the tile roof, the five chimneys, and the porches and porte-cochere, which were enclosed. It is open as a museum; its days and times were not found.",
  'The mansion that became a tuberculosis hospital, and the woodwork painted white to look sterile.',
  '2010 University Drive, on the west end of the University of Nebraska at Kearney campus; the university runs it as the G.W. Frank Museum of History and Culture. The museum\'s front page, read here, gives no days or hours, and parking was not checked.',
  FRANK,
  hours='?',brick='no',arch='Frank, Bailey and Farmer',archw='National Register record and Wikipedia: Frank, Bailey & Farmer, the firm of George W. Frank\'s son George William Frank',conf='mixed'),
N('nebraska-state-tb-hospital-kearney-ne','Nebraska State Hospital for Tuberculosis (University of Nebraska at Kearney West Campus)','Kearney','ne','inst','standing',40.70140,-99.10731,'site','view','walk','','1912–1972',
  "Nebraska's state tuberculosis hospital opened in 1912 in and around George W. Frank's mansion on the west side of Kearney. A one-and-a-half-storey pavilion north of the house was its first hospital building; in 1914 a much larger brick hospital was built, and by 1925 a second, the East Sun building, stood southeast of the house, added to in the 1930s and 1940s. Wikipedia says the patients had dwindled to sixteen by 1971 and the hospital closed in 1972, when its grounds were handed to Kearney State College, now the University of Nebraska at Kearney.",
  "Wikipedia says the 1914 brick hospital is now the Communications Building of the university's West Campus and the East Sun building is West Center, home of the business and technology department; the pin is on the first. Augustus Frank's house, used as a nurses' pavilion, was pulled down in the 1950s for Greer Cottage, now Welch Hall. Which parts of West Center are the 1925 building and which the later additions, and the interiors, were not checked.",
  '',
  "University buildings in use on the University of Nebraska at Kearney's West Campus, by University Drive and West 24th Street; look from the campus walks. Whether visitors may go in was not checked. The Frank House museum stands beside them.",
  [W('George W. Frank House'),W('University of Nebraska at Kearney')],
  brick='?',apart='frank-house-kearney-ne: the hospital\'s own buildings, apart from the mansion it began in'),
]
PIN_NOTES={
 'frank-house-kearney-ne':'OpenStreetMap\'s mapped Frank House building, 30 m from the Wikipedia coordinate; on the aerial it is the house among trees west of the campus road.',
 'nebraska-state-tb-hospital-kearney-ne':'The ArcGIS geocoder\'s point for the Communications Center Building on the West Campus; on the aerial it falls on a red-roofed building 120 m northeast of the Frank House, with West Center, mapped in OpenStreetMap, the large dark-roofed building to the south-east.',
}
