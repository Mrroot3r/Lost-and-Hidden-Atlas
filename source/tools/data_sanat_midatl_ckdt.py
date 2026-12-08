# December 8, 2026: Tuberculosis sanatoriums of New Jersey, Maryland, Virginia and West Virginia, a batch of the themed
# pass on TB sanatoria. Delaware's Brandywine Sanatorium (Emily P. Bissell Hospital) could not be settled and is a lead.
# Sources opened in this session: Wikipedia's articles on Blue Ridge Sanatorium, Pine Camp Tuberculosis Hospital, Pine Bluff
# State Hospital and the two Victor Cullen listings; the Maryland Historical Trust's National Register pages for the Victor
# Cullen buildings; the Maryland Department of Juvenile Services page for the Victor Cullen Center; the National Register
# record for Pine Camp; the UVA Foundation's and cvillepedia's Blue Ridge pages; SAH Archipedia and the Virginia DBHDS history
# page on Catawba; the Hunterdon County Historical Society, the New Jersey Natural Lands Trust and Asylum Projects on Glen
# Gardner; the West Virginia Encyclopedia (e-WV) on Hopemont and Denmar; the West Virginia health facilities office's history
# pages for Hopemont and Jackie Withrow Hospital; Clio on Denmar; the Living New Deal on Pinecrest.
from data_b import N
from data_ma import W
BATCH={'key':'sanat_midatl_ckdt','label':'Tuberculosis sanatoriums, New Jersey, Maryland, Virginia and West Virginia','added':'2026-12-08 05:15'}
def L(t,u): return [t,u]
AP='Asylum Projects: '
EWV='West Virginia Encyclopedia (e-WV): '
VC_MHT1=L('Maryland Historical Trust: Victor Cullen Center Old Administration Building','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=1067')
VC_MHT2=L('Maryland Historical Trust: Victor Cullen School Power House','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=976')
VC_DJS=L('Maryland Department of Juvenile Services: Victor Cullen Center','https://djs.maryland.gov/Pages/facilities/Victor-Cullen-Center.aspx')
VC_ACC='The Victor Cullen Center, 6000 Cullen Drive, is a secure treatment center for court-ordered boys run by the Maryland Department of Juvenile Services: not open to visitors. Look from the public road only.'
PLACES=[
# ---- New Jersey ----
N('nj-state-sanatorium-glen-gardner-nj','New Jersey State Sanatorium for Tuberculous Diseases (Hagedorn Hospital)','Glen Gardner','njc','inst','standing',40.69250,-74.91940,'site','view','drive','','1907–2012',
  "New Jersey's only state-owned and state-run tuberculosis sanatorium opened in 1907 on a hillside outside Glen Gardner, a cottage-plan campus on about 600 acres; it treated more than 10,000 people by 1929. In 1950 it took all chest diseases and became the New Jersey Hospital for Chest Diseases. The state closed it about twenty years later, and in 1977 it reopened as the Senator Garret W. Hagedorn geriatric psychiatric hospital, later taking adults of any age. The state closed Hagedorn in 2012, and the buildings have stood empty since; in 2000 the spare woodland round it became the New Jersey Natural Lands Trust's Hagedorn Preserve.",
  "The empty hospital buildings on the hill, among old spruce and pine plantings. A 1939 map and photographs of the 1930s show a main building flanked by buildings with rounded fronts, separate dormitories for men, women and children and a superintendent's house; which of these still stand was not checked, and nothing was read on the brick or the style.",
  "New Jersey's one state TB sanatorium, empty since 2012 inside a nature preserve.",
  "The hospital buildings are state property, closed and decommissioned, and the Natural Lands Trust says all access to them is prohibited (they are managed by the state Treasury's property office). The Trust owns the 325-acre Hagedorn Preserve round them; its page gives no parking, trails or hours, and allows bow hunting only, by registration. Look from the public road.",
  [L('Hunterdon County Historical Society: the State Sanatorium at Glen Gardner','https://hunterdonhistory.org/?p=5675'),
   L('New Jersey Natural Lands Trust: Hagedorn Preserve','https://deptest.nj.gov/njnlt/?p=564'),
   L(AP+'Hagedorn Psychiatric Hospital','https://asylumprojects.org/index.php/Hagedorn_Psychiatric_Hospital')],
  brick='?'),
# ---- Maryland ----
N('maryland-tb-sanatorium-admin-sabillasville-md','Maryland Tuberculosis Sanatorium, Old Administration Building (Victor Cullen Center)','Sabillasville','md','inst','standing',39.71111,-77.45722,'exact','view','drive','','1907–',
  "In 1906 the General Assembly paid for Maryland's first state tuberculosis sanatorium, on a hillside at Sabillasville near the Pennsylvania line, and building began in 1907 with this administration building to designs by the Baltimore firm of Wyatt and Nolting. Eight T-shaped frame patient pavilions flanked it; they are gone, and this building and the power house are all that is left of the sanatorium. The Maryland Historical Trust says four state institutions of the 1920s were modelled on it. It became a reform school for boys in 1965 and is now the Victor Cullen Center, a secure treatment center of the Department of Juvenile Services; the Department calls the first institution Hilltop State Hospital. The building was put on the National Register in 1990.",
  "A seven-bay, two-and-a-half-storey Colonial Revival building facing south down the hill: a stone first floor under a frame second floor, four stone chimneys joined in pairs by a parapet with a lunette window at each gable end, a slate roof with dormers, a modillion cornice and a pedimented entrance porch on Roman Doric columns with a fanlight and leaded sidelights. The original dining hall and kitchen are in the hip-roofed rear wing. Newer buildings round it have changed its setting. Interior not checked.",
  "The first building of Maryland's first state TB sanatorium, now inside a youth detention center.",
  VC_ACC,
  [W('Victor Cullen Center, Old Administration Building'),VC_MHT1,VC_DJS],
  brick='no',arch='Wyatt and Nolting',archw='Maryland Historical Trust National Register page and Wikipedia: designed by Wyatt & Nolting of Baltimore',
  apart='maryland-tb-sanatorium-power-house-sabillasville-md: the sanatorium\'s power house, a separate Register listing about 450 m away'),
N('maryland-tb-sanatorium-power-house-sabillasville-md','Maryland Tuberculosis Sanatorium Power House (Victor Cullen School Power House)','Sabillasville','md','industry','standing',39.71444,-77.46194,'area','view','drive','','1908–',
  "The power house of Maryland's first state tuberculosis sanatorium was finished in 1908, a year after the administration building, to designs by Wyatt and Nolting of Baltimore. Besides the sanatorium it supplied coal heat and light to northwestern Frederick County, the Maryland Historical Trust says. It and the administration building are the only sanatorium buildings left on the grounds of what became the Victor Cullen School and is now the Victor Cullen Center, a secure treatment center for boys. It was put on the National Register in 1987.",
  "A two-and-a-half-storey Renaissance Revival building of local rubble stone under a hip roof, on a fully exposed basement, with round-headed first-floor openings holding wooden casements, three-over-one sash windows above, a masonry belt course and a stone chimney on the west side; the north wing is sided in wood. Inside, the Register description gives large connected rooms below and smaller living and office rooms upstairs; not checked as it is now.",
  "A stone power house that lit a corner of the county as well as the sanatorium.",
  VC_ACC,
  [W('Victor Cullen School Power House'),VC_MHT2,VC_DJS],
  brick='no',arch='Wyatt and Nolting',archw='Maryland Historical Trust National Register page and Wikipedia: designed by Wyatt & Nolting of Baltimore',
  apart='maryland-tb-sanatorium-admin-sabillasville-md: the sanatorium\'s administration building, a separate Register listing about 450 m away'),
N('pine-bluff-sanatorium-salisbury-md','Pine Bluff Sanatorium (Pine Bluff State Hospital)','Salisbury','md','inst','standing',38.3433,-75.62489,'site','view','drive','','1912–1977',
  "The Pine Bluff Sanatorium Company opened a private tuberculosis sanatorium at Salisbury in 1912, with state money toward the building, and outdoor shacks for Black patients. New sanatorium buildings went up in 1923 under Dr. George W. Todd, and in 1925 it became the second state-owned health institution on the Eastern Shore, with 65 patients. It stopped being a TB sanatorium in 1972, became an annex of Deer's Head Hospital and closed in 1977; its buildings were then made into an elderly care center and retirement apartments. The Maryland Historical Trust looked at the buildings in 2012 and did not list them, and the land was sold to Pine Bluff Associates in 2012 and to Pine Bluff Estates, LLC in 2014.",
  "The old sanatorium buildings, converted into retirement apartments, and on a small separate parcel an office building of 1935, empty since 2011. Which buildings are of 1912 and which of 1923, and what they are built of, was not checked.",
  "A small Eastern Shore sanatorium that became a retirement home.",
  "Private property (Pine Bluff Estates, LLC, by the Wikipedia article): look from the street.",
  [W('Pine Bluff State Hospital'),L(AP+'Pine Bluff State Hospital','https://www.asylumprojects.org/index.php/Pine_Bluff_State_Hospital')],
  brick='?',conf='mixed'),
# ---- Virginia ----
N('catawba-sanatorium-va','Catawba Sanatorium (Catawba Hospital) and the Roanoke Red Sulphur Springs gazebo','Catawba','va','inst','standing',37.39143,-80.10993,'area','view','drive','','1858; sanatorium 1908–',
  "The Roanoke Red Sulphur Springs resort opened on Catawba Mountain in June 1858, its spring water sold for lung disease, and ran until 1908, when the Commonwealth bought it and set up Virginia's first tuberculosis sanatorium; patients were treated there by 1909, first in wooden pavilions. Brauer Chapel, of Catawba stone in the Gothic Revival style, was built in 1914 to Clarence H. Hinnant's design and is named for the person who led the fundraising for it. With tuberculosis under control the place became a state mental health center in 1972, and it is still Catawba Hospital, a state psychiatric hospital. Its tall Nichols Building of 1953 is International Style and is not the reason to come.",
  "From the resort: an octagonal iron gazebo over the spring, behind the Garst Building at the northeast point of the campus, with a marble fountain carved with the names of former patients, and an old two-storey frame building uphill in the woods. From the sanatorium: the 1914 stone Brauer Chapel with its gabled front, low parapet and gabled vestibule, and modest frame buildings and a few brick ones. Interiors not checked.",
  "A spa for the lungs that became Virginia's first TB sanatorium; the spring gazebo is still there.",
  "5525 Catawba Hospital Drive, Catawba. A working state psychiatric hospital run by Virginia's behavioral health department: whether visitors may walk to the chapel or the gazebo was not checked; treat it as private and look from the road.",
  [L('Virginia DBHDS: Catawba Hospital began as a health resort','https://dbhds.virginia.gov/facilities/catawba/?p=100'),
   L('SAH Archipedia: Catawba Hospital','https://sah-archipedia.org/node/2594'),
   L(AP+'Catawba Sanatorium','https://www.asylumprojects.org/index.php/Catawba_Hospital')],
  brick='some',arch='Clarence H. Hinnant',archw='SAH Archipedia: Brauer Chapel (1914) designed by Clarence H. Hinnant; the 1953 Nichols Building, by Brown, Wells, Meagher with Joseph H. Saunders Jr., is not this entry\'s subject'),
N('blue-ridge-sanatorium-charlottesville-va','Blue Ridge Sanatorium (Blue Ridge Hospital)','Charlottesville','va','inst','standing',38.00889,-78.4725,'area','view','drive','','1875; sanatorium 1920–1962',
  "The ground at the foot of Monticello Mountain was Moore's Brook, a private mental institution, whose Lyman Mansion dates from 1875. The state bought the 142 acres in 1914 and opened Blue Ridge Sanatorium in 1920 with room for 382 patients, white patients only; Black patients had to go to Piedmont Sanatorium at Burkeville until 1965. The George W. Wright Pavilion, by the architects Charles M. Robinson and Marcellus E. Wright Sr., was finished in 1927, paid for by the Grand Lodge of Virginia on condition that its members be admitted first, and Paul Goodloe McIntire gave toward the chapel. New patients stopped in 1962; the University of Virginia ran it as Blue Ridge Hospital from 1978 until 1996, and the UVA Foundation took the site in 2001.",
  "The UVA Foundation stabilized eleven buildings, mothballed to National Park Service standards: a barn, silos, the Wright Pavilion (Wright Hall), the chapel, Lyman Mansion and the Bradbury houses. They are held for the university's future use. Interiors not checked.",
  "A Masonic-funded pavilion and a donor's chapel, mothballed at the foot of Monticello.",
  "UVA Foundation property, Lyman Mansion Road. Wikipedia says the site is not open to the public, and the Foundation posted a resident overseer to keep trespassers out. The Foundation's page gives no visiting arrangements.",
  [W('Blue Ridge Sanatorium'),L('UVA Foundation: Blue Ridge','https://www.uvafoundation.com/blue-ridge'),
   L('cvillepedia: Blue Ridge Sanatorium','https://www.cvillepedia.org/Blue_Ridge_Hospital')],
  brick='?',arch='Charles M. Robinson; Marcellus E. Wright Sr.',archw='Wikipedia: the 1927 George W. Wright Pavilion was a collaboration between architects Charles M. Robinson and Marcellus E. Wright Sr.'),
N('pine-camp-tb-hospital-richmond-va','Pine Camp Tuberculosis Hospital (Pine Camp Cultural Arts and Community Center)','Richmond','va','inst','standing',37.59944,-77.44581,'site','open','drive','','1910–1957',
  "The Pine Camp Home for Consumptives was founded privately in 1910 on part of Richmond's 167-acre City Farm, and the city took over running and enlarging it in 1917. Its first buildings were replaced: the two-storey Central Building and the one-storey Administration Building, in the Bungalow style, both date from 1932, and a laundry and garage from 1922. After 1957 the city made it a recreation center. It was put on the Virginia Landmarks Register in 2002 and the National Register in 2003.",
  "Three buildings of the city hospital: the 1932 Central and Administration buildings, of structural tile covered with plaster, and the stuccoed 1922 laundry and garage. Interior not checked.",
  "A city TB hospital now used for arts classes.",
  "4901 Old Brook Road. The Pine Camp Cultural Arts and Community Center is a City of Richmond Parks and Recreation building; its page could not be read in full, so hours were not checked.",
  [W('Pine Camp Tuberculosis Hospital'),L('National Register record: Pine Camp Tuberculosis Hospital','https://npgallery.nps.gov/AssetDetail/NRIS/03000190'),
   L('Virginia Department of Historic Resources: Pine Camp Tuberculosis Hospital','https://www.dhr.virginia.gov/historic-registers/127-0829/'),
   L('City of Richmond: Pine Camp Cultural Arts and Community Center','https://rva.gov/parks-recreation/pine-camp-cultural-arts-and-community-center')],
  th=[37.60000,-77.44556],thn='Parking lot beside the center, off Old Brook Road',brick='no',hours='?'),
# ---- West Virginia ----
N('hopemont-sanitarium-terra-alta-wv','Hopemont Sanitarium (West Virginia State Tuberculosis Sanitarium)','Terra Alta (Hopemont)','wv','inst','standing',39.43773,-79.51905,'site','view','drive','','1911–',
  "West Virginia's first tuberculosis sanitarium was set up by a law of 1911 won by the Anti-Tuberculosis League, on a farm near Terra Alta that W. T. White conveyed to the state on November 11, 1911; high, cold ground was then thought best for the disease. Three cottages for 60 patients were built in 1913, the place grew to hold 475, and its name became Hopemont when a post office came in 1921. The Conley unit was dedicated in 1929 for children. In 1965 it became Hopemont Hospital, a long-term care hospital, and many buildings were pulled down or left empty; it is now a 98-bed state long-term care home. In August 2025 the governor announced the sale of Hopemont and three other state hospitals to Marx Development Group, which plans new buildings.",
  "The hospital buildings on the hill east of Terra Alta. The sanitarium's buildings had long open porches for the cure in all weathers (e-WV); which old buildings still stand, and what they are built of, was not checked, and the 2025 sale may change the place.",
  "West Virginia's first TB sanitarium, sold off in 2025.",
  "150 Hopemont Drive. A working state long-term care hospital: not open to sightseers. Look from the road.",
  [L(EWV+'Hopemont Sanitarium','https://wvencyclopedia.org/entries/459'),
   L('West Virginia Office of Health Facilities: Hopemont Hospital history','https://dhhr.wv.gov/officeofhealthfacilities/Pages/Hopemont-Hospital-History.aspx'),
   L(AP+'Hopemont State Hospital','https://asylumprojects.org/index.php/Hopemont_State_Hospital')],
  brick='?'),
N('denmar-sanitarium-wv','Denmar Sanitarium (West Virginia Colored Tuberculosis Sanitarium)','Denmar (Hillsboro)','wv','inst','standing',38.08620,-80.22106,'area','view','drive','','1917–1990',
  "The legislature set up a tuberculosis sanitarium for Black West Virginians on February 16, 1917, and the state bought the Maryland Lumber Company's mill town of Denmar on the Greenbrier River, 185 acres, as its logging ended. The company boarding house became the main hospital, houses became wards for men, women and children and staff homes, and the mill and railroad shop served the hospital farm and dairy; the first patients came on January 31, 1919. Work on a three-storey building to replace the worn-out lumber company buildings began in January 1938, patients moved in in January 1939, and a wing followed in 1952. It became a state hospital for the chronically ill of any race in 1957, closed in July 1990, and reopened in November 1993 as Denmar Correctional Center.",
  "The 1938 hospital building and its 1952 wing, now a medium-security prison; a birthing center for federal prisoners is in the old nurses' quarters. More than 300 people are known to be buried in the hospital cemetery, among them the second superintendent, Dr. Samuel J. Bampfield (died 1940). Where the cemetery is and whether it can be visited was not checked, nor what the building is built of.",
  "A lumber town turned into the state's TB sanitarium for Black patients, now a prison.",
  "Denmar Correctional Center, 4319 Denmar Road, near Hillsboro: an active state prison. Look from the public road only.",
  [L(EWV+'Denmar Hospital','https://wvencyclopedia.org/entries/1820'),
   L('Clio: West Virginia Colored Tuberculosis Sanitarium','https://theclio.com/entry/15915'),
   L(AP+'Denmar Sanitarium','https://asylumprojects.org/index.php/Denmar_Sanitarium')],
  brick='?'),
N('pinecrest-sanitarium-beckley-wv','Pinecrest Sanitarium (Jackie Withrow Hospital)','Beckley','wv','inst','standing',37.78375,-81.16766,'area','view','drive','','1930–',
  "A law of 1927 set up a state tuberculosis sanitarium at Beckley, and Pinecrest opened in March 1930. The Public Works Administration paid for an addition, and the capacity grew in 1938; in March 1953 it had 655 beds and 631 patients, with 81 more waiting. From December 1970 it turned to long-term care of the elderly, keeping a small TB unit, and on November 4, 2009 it was renamed Jackie Withrow Hospital for the first woman elected to the West Virginia House of Delegates, who spent years speaking for patients in state institutions.",
  "A working state long-term care hospital of 144 beds. Which buildings date from 1930 and the PWA years, and what they are built of, was not checked.",
  "",
  "105 South Eisenhower Drive. A working state hospital: not open to sightseers. Look from the street.",
  [L('West Virginia Office of Health Facilities: Jackie Withrow Hospital history','https://dhhr.wv.gov/officeofhealthfacilities/Pages/Jackie-Withrow-Hospital-History.aspx'),
   L('Living New Deal: Pinecrest Sanitarium addition','https://livingnewdeal.org/sites/pine-crest-sanitarium-building-beckley-wv/'),
   L(AP+'Pinecrest Sanitarium','https://asylumprojects.org/index.php/Pinecrest_Sanitarium')],
  brick='?'),
]
PIN_NOTES={
 'nj-state-sanatorium-glen-gardner-nj':'The address lookup of 200 Sanatorium Road fell in woods 1 km west; moved by eye on the 2020 leaf-off aerial onto the central red-roofed complex of long connected buildings, east of the star-shaped building that OpenStreetMap names Veterans Haven North.',
 'maryland-tb-sanatorium-admin-sabillasville-md':'Wikipedia coordinate for the Register listing; on the aerial it sits on a gabled building with a rear wing on the hillside, which fits the Register description.',
 'maryland-tb-sanatorium-power-house-sabillasville-md':'Wikipedia coordinate for the Register listing, which falls on a road junction in the federal land map\'s unit named for the power house; a gabled building about 60 m east may be it, but the aerial cannot tell, so the pin stays and marks the area.',
 'pine-bluff-sanatorium-salisbury-md':'Wikipedia coordinate for the hospital; on the aerial it sits on a cross-shaped building among pines, off a looping drive.',
 'catawba-sanatorium-va':'Address lookup of 5525 Catawba Hospital Drive; it falls on the long white 1953 Nichols Building in the middle of the campus. The chapel and the spring gazebo could not be picked out, so the pin marks the campus.',
 'blue-ridge-sanatorium-charlottesville-va':'Wikipedia coordinate for the sanatorium; on the aerial it falls among small houses on lawns with a large building to the north; which is which was not settled, so the pin marks the area.',
 'pine-camp-tb-hospital-richmond-va':'The address lookup of 4901 Old Brook Road fell on the street; moved by eye onto the large white flat-roofed building inside the park OpenStreetMap names Pine Camp Cultural Arts and Community Center, with its lot to the north.',
 'hopemont-sanitarium-terra-alta-wv':'OpenStreetMap point for Hopemont Hospital, 150 Hopemont Drive; on the aerial it sits on the large L-shaped hospital building on the hilltop.',
 'denmar-sanitarium-wv':'OpenStreetMap point for Denmar Correctional Center fell on a fenced yard; moved by eye onto the largest building, three-storey with wings, which may be the 1938 hospital building (not settled), so the pin marks the area.',
 'pinecrest-sanitarium-beckley-wv':'OpenStreetMap point for Jackie Withrow Hospital; on the aerial it falls on the lawn in the middle of the hospital\'s large group of connected buildings, so the pin marks the area.',
}
