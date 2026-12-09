# December 9, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Every fact below comes from the linked sources, opened when this was written: Wikipedia read as raw text, National
# Register records from the Park Service, Cinema Treasures and Brownstoner (Bushwick), the Minnesota DNR's park guide and closure page (Banning), the Florida Park Service brochure (Egmont Key),
# Marfa Public Radio and HMdb (Shafter), the Connecticut DEEP boat launch page and the 1985 Register form (Messerschmidt
# Pond), the Asbury church's own site and the Episcopal Asset Map (Croton-on-Hudson).
from data_b import N
from data_ma import W
BATCH={'key':'leads_awmv','label':'Leads settled: a Brooklyn vaudeville house, two Croton churches, quarry and fort ruins, and more','added':'2026-12-09 14:59'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
CT_BUSH='https://cinematreasures.org/theaters/1322'
BS_BUSH='https://www.brownstoner.com/architecture/building-of-the-75'
DNR_GUIDE='https://hinckleymn.com/wp-content/uploads/2026/04/spk00103.pdf'
DNR_CLOSE='https://www.dnr.state.mn.us/state-parks/banning-state-park-construction.html'
EGK='https://www.floridastateparks.org/sites/default/files/media/file/egk-brochure.pdf'
MPR='https://marfapublicradio.org/blog/from-richest-acre-in-texas-to-ghost-town-the-story-of-shafter/'
CTL='https://portal.ct.gov/DEEP/Boating/Boat-Launches/Messerschmidt-Pond-Boat-Launch'
ASB='https://asburycroton.umcchurches.org'
STA='https://www.episcopalassetmap.org/node/314'
PLACES=[
N('bushwick-theatre-brooklyn','Bushwick Theatre (RKO Bushwick)','Brooklyn','nyc','civic','standing',40.68868,-73.92089,'exact','view','walk','',
  '1911',
  'A large vaudeville theatre at Broadway and Howard Avenue, opened on September 11, 1911 by Percy Williams, to designs by William H. McElfatrick, with later work by Thomas W. Lamb. It joined the RKO chain in 1930 and showed films until 1969, then served as a church and stood empty and decaying for decades. A high school opened inside the shell of the theatre in 2004.',
  'A Beaux-Arts front on the wedge of Broadway and Howard Avenue, with cherubs, Greek theatre masks and other ornament; the centre medallion has long been gone, and in 2010 some of the cherubs on the west side had been taken down. The city\'s landmarks commission found it too altered to designate. It is a school: look from the street; interior not checked.',
  'A 1911 vaudeville palace that came back as a school.',
  'A working public school building; look from the sidewalks of Broadway and Howard Avenue, under the elevated line. Do not enter the school.',
  [['Cinema Treasures: RKO Bushwick Theatre',CT_BUSH],['Brownstoner: Building of the Day, 1396 Broadway',BS_BUSH]],
  brick='no',bcol='buff',arch='William H. McElfatrick; Thomas W. Lamb',archw='Cinema Treasures and Brownstoner name McElfatrick, with later work by Lamb'),
N('asbury-church-bethel-chapel-croton','Asbury Methodist Church, Bethel Chapel and cemetery','Croton-on-Hudson','midh','worship','standing',41.20867,-73.88288,'site','open','drive','cemeteries',
  'c. 1790; 1883',
  'A Methodist church of 1883, a small chapel of about 1790 and a cemetery of some 5,000 graves, on land given to the Methodists by Pierre Van Cortlandt, the first lieutenant governor of New York. Francis Asbury is known to have visited the chapel on September 20, 1795. The earliest burial is of 1801, and the playwright Lorraine Hansberry is buried here. The three were listed together on the National Register in 2000.',
  'The 1883 church is a brick Gothic Revival building with a many-coloured slate roof, a square two-stage tower and large pointed stained and leaded glass windows added in 1891. Bethel Chapel is a one-and-a-half-storey clapboard building on a granite foundation. Interior of either not checked beyond services.',
  'A chapel Francis Asbury preached in, and Lorraine Hansberry\'s grave.',
  'An active United Methodist church at 17 Old Post Road South. Worship on Sundays in the sanctuary; in August it moves to the chapel (the church\'s own page). The cemetery\'s visiting hours were not found.',
  [W('Asbury United Methodist Church and Bethel Chapel and Cemetery'),NR('00000310'),['Asbury United Methodist Church, Croton',ASB]],
  brick='?',hours='Sunday 9:30 a.m.; in August the service is held in the chapel'),
N('st-augustines-church-croton','St. Augustine\'s Episcopal Church','Croton-on-Hudson','midh','worship','standing',41.20824,-73.88664,'exact','open','drive','',
  '1857; 1882; 1910',
  'An Episcopal church built in 1857, with a parish hall added in 1882 and joined to it by an enclosed passage, and a rectory finished in 1910. The church and hall are Gothic Revival and the rectory Colonial Revival. The complex was listed on the National Register in 2006; the Park Service names Seth Bird as architect.',
  'The Gothic Revival church and parish hall and the Colonial Revival rectory at 6 Old Post Road North. Interior not checked beyond services.',
  '',
  'An active Episcopal parish. Service times from the Episcopal Church\'s asset map page for the parish.',
  [W("St. Augustine's Episcopal Church Complex"),NR('06000648'),['Episcopal Asset Map: St. Augustine\'s Church, Croton-on-Hudson',STA]],
  brick='yes',bcol='red',hours='Sunday 8:30 and 10:30 a.m.; in summer one service at 9:30 a.m.',
  arch='Seth Bird',archw='National Register record (Park Service) names Bird, Seth'),
N('banning-quarry-ruins','Banning sandstone quarry ruins','Sandstone','mn','industry','ruins',46.15600,-92.84800,'area','public','hike','',
  '1892–about 1905',
  'Pink sandstone was quarried here beside the Kettle River from 1892, and a town grew up outside the quarry. The 1894 Hinckley fire set the work back; quarrying was over by about 1905, when the best stone was gone and builders had turned to steel. Nothing of the town can be seen now, but the quarry works can.',
  'Along the Quarry Loop Trail: the quarry wall, still marked by steam-powered drills, and the shells of the rock crusher and the power house (the park guide says to look for the power house ruins on the lower part of the loop).',
  'A quarry wall still scored by steam drills, beside Hell\'s Gate rapids.',
  'Banning State Park (Minnesota DNR). CLOSED: most of the park, every trail included, is shut from November 9, 2026 to October 2027 for construction (DNR closure page). When open: 8 a.m. to 10 p.m. daily, vehicle permit required; the Quarry Loop Trail (1.8-mile loop, mostly flat) starts from the picnic area, where there is parking. The pin marks the lower loop near the river, not a ruin seen on the aerial.',
  [W('Banning State Park'),['Minnesota DNR: Banning State Park map and guide',DNR_GUIDE],['Minnesota DNR: Banning State Park closure',DNR_CLOSE]],
  brick='no',th=[46.16438,-92.83945],thn='Quarry Loop Trail parking'),
N('fort-dade-egmont-key','Fort Dade ruins, Egmont Key','Egmont Key','fl','fort','ruins',27.60045,-82.76302,'site','boat','boat','forts',
  '1898–1923',
  'Fort Dade was built on Egmont Key at the mouth of Tampa Bay in 1898, as the Spanish-American War threatened, and stayed in use until 1923; it was a military community of about 300 people. The island is now a state park and national wildlife refuge, run together by the U.S. Fish and Wildlife Service and the Florida Park Service. The 1858 lighthouse still stands near the fort.',
  'Concrete gun batteries (Battery McIntosh and Battery Mellon are near the pin, others to the south), building ruins and roads of hundred-year-old brick. The fort\'s jail was rebuilt as a visitors\' centre in the early 2000s (Wikipedia).',
  'A whole Spanish-American War fort on an island you can only reach by boat.',
  'Egmont Key State Park, by boat only: the park brochure says private boat; Wikipedia says a ferry runs from the Bay Pier in Fort De Soto Park (ferry times and fares not checked with the operator). Open 8 a.m. to sunset every day; no entrance fee; no pets; fishing, boating and swimming in the marked areas only. Wikipedia adds that the island has no drinking water, toilets or shops.',
  [W('Egmont Key State Park and National Wildlife Refuge'),['Florida Park Service: Egmont Key brochure',EGK],NR('78000946')],
  brick='?',hours='Every day, 8 a.m. to sunset'),
N('shafter-ghost-town-tx','Shafter silver mining town','Shafter','tx','town','ruins',29.82028,-104.30333,'area','view','drive','',
  '1880s–1942',
  'A silver mining town in the Chinati Mountains on Cibolo Creek, about 18 miles north of Presidio. The Presidio mine began work in 1880, large-scale digging was under way by 1884 and the mine ran until 1942; the town had about 4,000 people in 1940. When the mine shut, the town was largely taken apart and hauled away. Sacred Heart church was built and consecrated in 1890, paid for and built by the miners. The mine was reopened by companies after 2012.',
  'Stone and adobe walls of the old town, Sacred Heart church, the miners\' cemetery and the old silver mill. A green sign on US 67 points to the ghost town, and a dirt road runs past the ruins. The area is the Shafter Historic Mining District on the National Register.',
  'What is left of "the richest acre in Texas".',
  'A few families still live here and the mine is private: the old silver mill is posted no trespassing. Look from US 67 and the public road through town. Who owns the church and cemetery, and whether they are open, was not checked.',
  [W('Shafter, Texas'),['Marfa Public Radio: From richest acre in Texas to ghost town',MPR],['HMdb: Shafter','https://www.hmdb.org/m.asp?m=60852'],['Texas Highways: four Texas ghost towns','https://texashighways.com/travel-news/four-texas-ghost-towns/']],
  brick='no'),
N('messerschmidt-pond-dam-mill-site','Doane\'s Sawmill site and dam, Messerschmidt Pond','Westbrook','ctsw','industry','traces',41.33838,-72.48339,'site','view','drive','',
  'about 1875–1987',
  'Russell Doane built a sawmill here about 1875, set into an earth dam on the Falls River. From the 1930s it was the Deep River Manufacturing Company\'s mill, making steel nutcrackers, nut picks and lobster forks with all its machinery in place. The state owned it when it was listed on the National Register in 1985, but the state demolished the mill in 1987 and the plating shed in 1988.',
  'The dam is all that is left: an earth embankment up to 22 feet high with a rubble core and a stone spillway now faced with concrete, with the remains of the mill race built into it. The pond behind it is about 73 acres.',
  'A Register-listed mill with all its machinery, torn down two years after listing.',
  'Messerschmidt Pond Wildlife Management Area, state land managed by Connecticut DEEP. The site is at the corner of Horse Hill and Winthrop roads; look from the road. The state boat launch is at 390 Stevenstown Road (Route 145), Westbrook, with a gravel ramp and parking.',
  [W("Doane's Sawmill/Deep River Manufacturing Company"),NR('85000313'),['CT DEEP: Messerschmidt Pond Boat Launch',CTL]],
  brick='no'),
]
PIN_NOTES={
'bushwick-theatre-brooklyn':'Address point for 1396 Broadway from the ArcGIS geocoder.',
'asbury-church-bethel-chapel-croton':'Address point for 17 Old Post Road South (the church\'s own address) from the ArcGIS geocoder; the Register point is about 230 m to the east.',
'st-augustines-church-croton':'Address point for 6 Old Post Road North from the ArcGIS geocoder, 40 m from the Register point.',
'banning-quarry-ruins':'Placed on the lower Quarry Loop Trail by the Kettle River, from the OpenStreetMap trail line; the ruins themselves were not found on the aerial. The pin marks the area.',
'fort-dade-egmont-key':'Battery McIntosh as OpenStreetMap maps it; the fort\'s ruins spread over the north part of the island.',
'shafter-ghost-town-tx':'Wikipedia\'s point for Shafter; it marks the town area.',
'messerschmidt-pond-dam-mill-site':'Moved 55 m from the National Register list point onto the dam beside the spillway, which shows on the aerial.',
}
