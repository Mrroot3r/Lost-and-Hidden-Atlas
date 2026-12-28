# December 27, 2026: a scheduled leads run, six leads from the queue. Sources are linked on each entry.
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'leads_aesn','label':'From the leads queue: a rock post office and three more old buildings in Alabama','added':'2026-12-28 02:07'}
SURVEY=L('State list of building surveys (PDF)','https://ahc.alabama.gov/architecturalprogramsPDFs/2023-01-25_Architectural%20Survey%20Files.pdf')
REG=L('Alabama Historical Commission: Alabama Register of Landmarks and Heritage','https://ahc.alabama.gov/AlabamaRegister.aspx')
PLACES=[
N('cropwell-rock-post-office-al','Cropwell rock post office','Cropwell','al','shop','standing',33.55286,-86.26836,'exact','view','drive','','1929, or by 1901',
  'A rough rock building put up as a doctor\'s office and drug store, and later the Cropwell post office. A newspaper article of 1974 says it was built in 1929 and used by Dr. James P. Turner. A marker on it is engraved "Drug Co.", which confused so many strangers that the postmaster covered the words with heavy tape. The postmaster retired in 1970 after 44 years and lived in the store next door. A history written in 1953 says Cropwell had a drug store in 1901 and that its building was by then the post office, so it may be older.',
  'A photograph of 1974 shows a wide one-story front of rough field rock with a wooden porch across it and two doorways side by side. A government aerial picture of September 2025 shows roofs on this building and on the long store beside it. Whether the rock front and the cut words still show was not seen. Interior not checked.',
  'A rock post office with "Drug Co." cut on it.',
  'Private. See it from Mays Drive, near the corner of Hardwick Road.',
  [L('St. Clair News-Aegis, 1974, on small post offices (Pell City Library clippings, PDF, from page 6)','https://www.pellcitylibrary.com/wp-content/uploads/2020/09/Buildings.pdf'),
   L('History of Cropwell, 1953, in Places of St. Clair County (Pell City Library, PDF)','https://www.pellcitylibrary.com/wp-content/uploads/2022/02/Places-of-St.-Clair.pdf')],
  brick='no',bcol='none',stone='Drug Co.',stonew='St. Clair News-Aegis, 1974: "A marker on the building is engraved with the words Drug Co."',stars=2),
N('merry-oakes-inn-bukacek-house-riverside-al','Merry Oakes Inn (Bukacek House)','Riverside','al','house','standing',33.60631,-86.20252,'exact','view','drive','','1872',
  'A newspaper story of 1995 says Riverside was a logging town whose sawmill needed a doctor, and that about the only way to get one was to build him a very nice house. This is that house, of 1872. When the sawmill closed the doctor moved away, and the Bukacek family took it over. Alois Bukacek, an immigrant wood carver trained in Prague, had designed and finished the insides of passenger trains in Chicago. The house was sold in 1974 and was for a time a tea room. The state register lists it as the Merry Oakes Inn.',
  'A two-story weatherboard house with a cross gable roof, brackets under the eaves and a small entrance porch with a deck on top, chamfered posts and sawn trim. The state\'s survey of 2001 noted three brick chimneys, a brick foundation, retaining walls, a shed, a barn and a greenhouse. The 1995 story says the floors and windows are original and the entrance hall is paneled in pine, and that part of the old Riverside post office had been set up inside. Interior not checked.',
  'A house built to win a mill town a doctor.',
  'A private home on River Street, just north of Coleman Avenue. Look from the street and stay out of the yard.',
  [L('Daily Home, April 26, 1995: Historic Bukacek home (Pell City Library, PDF)','https://www.pellcitylibrary.com/wp-content/uploads/2022/02/Riverside.pdf'),REG,SURVEY],
  brick='?',builder='W.C. Scott; Frank Lathrop',archw='Alabama Register record, which lists them as architect or builder',stars=2),
N('nixons-texaco-pell-city-al','Nixon\'s Texaco station','Pell City','al','shop','standing',33.5873,-86.28361,'exact','view','drive','','about 1929',
  'A gas station that went up about 1929. In 1933 the Bankhead Highway, the paved road from Atlanta to Birmingham, was routed through Pell City, and the town made much of it. The National Register form for downtown Pell City called the station largely original inside and out.',
  'A low one-story station of painted brick under a wide hipped roof, with one service bay roofed out on a cast iron support, a two-bay garage and an office. The form lists a transom, six-over-six windows and a band of stone set in rope-like mortar across the front. The roof shows red on a government aerial picture of September 2025.',
  'An old filling station with its iron post.',
  'Private, at 2101 Cogswell Avenue. See it from the sidewalk.',
  [L('National Register form: Pell City Downtown District, building 22','https://npgallery.nps.gov/GetAsset/49ba9109-bb41-40f6-87f3-8bc378e53ea1')],
  brick='no',bcol='painted',stars=2),
N('alexander-house-moulton-al','Walter and Eaton Alexander House','Moulton','al','house','standing',34.48890,-87.29495,'exact','view','drive','','1936',
  'Walter A. and Eaton L. Alexander, who farmed on a large scale, left their country home after their children were grown and built this brick bungalow in town, completed in 1936. Walter died in 1938. The house later stood empty for many years; new owners bought it in 2020 to restore it. It went on the Alabama Register on September 16, 2021.',
  'A one-story brick bungalow with a hip roof. At the head of the drive stand two gate pillars and low walls of local stone, and the application for the state register says the stone base of a large round fountain still stands in front. It also lists a barn, a shed of the same brick as the house and a log or wooden servants\' house that was falling in. Interior not checked.',
  'A Depression-years brick house behind stone gate pillars.',
  'A private home at 3554 County Road 167, on the edge of downtown. Look from the road and stay off the drive and grounds.',
  [REG],
  brick='yes',bcol='red',stars=2),
]
PIN_NOTES={
 'cropwell-rock-post-office-al':'On the small flat-roofed building facing Mays Drive, just north of the long store on the corner; the state survey places the old post office and store here.',
 'merry-oakes-inn-bukacek-house-riverside-al':'On the roof of the house the state survey and register place here, on the aerial picture.',
 'nixons-texaco-pell-city-al':'On the red hipped roof with one bay reaching toward the street at Cogswell Avenue and 21st Street.',
 'alexander-house-moulton-al':'On the roof of the house at the state register\'s point, on the aerial picture.',
}
