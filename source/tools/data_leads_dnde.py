# December 7, 2026: leads from the queue (tools/leadq.py), settled one at a time by a scheduled leads session.
# Facts come from the pages named in each place's links, read when this was written. Pins are looked at on the aerial,
# as each pin note says.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_dnde','label':'Leads settled, December 7','added':'2026-12-07 22:00'}
PLACES=[
N('moulin-michel-gentilly-becancour','Moulin Michel de Gentilly (seigneurial grist mill)','Bécancour','qc','industry','standing',46.41299,-72.24745,'exact','open','drive','','1774 or 1783–',
  'The first seigneurial grist mill (moulin banal) of the seigneury of Gentilly, a fieldstone mill in the French tradition on the Rivière du Moulin, now part of Bécancour. Sources disagree on its date: the Société des musées du Québec\'s listing gives both 1783 and 1774, and a Quebec history site gives about 1774; the mill\'s own site calls it 250 years old. It was classified as a historic monument in 1985, after local people banded together and formed the Société des amis du Moulin Michel.',
  'A large stone mill on the river bank, still powered by water and still grinding its own flour: the millstones turn out buckwheat flour, and the machinery shows the change from the water wheel to the turbine. Guided visits of the building and the milling floor, an exhibition, a café and bakery with a terrace, a performance hall upstairs with stone walls, and a 1.2 km trail across the river.',
  '',
  'A museum run by the Société des amis du Moulin Michel at 675 boulevard Bécancour. Free parking on site (Bonjour Québec listing), which also says it is open all year with signed access from the road. Hours from the mill\'s own home page; summer hours were not given there and were not checked.',
  [L('Moulin Michel (own site)','http://www.moulinmichel.com'),L('Société des musées du Québec: Moulin Michel de Gentilly','https://www.musees.qc.ca/en/museums/guide/moulin-michel-de-gentilly.html'),L('Bonjour Québec listing','https://www.bonjourquebec.com/en-ca/listing/to-see-and-do/moulin-michel-de-gentilly/0p0l'),L('Médiat-Muse: Moulin Michel de Gentilly','https://mediat-muse.org/museum/moulin-michel-de-gentilly'),L('Grand Québec: moulins','https://grandquebec.com/tag/moulin/')],
  conf='mixed',brick='no',bcol='none',hours='September to May: Thursday to Sunday 10 a.m. to 5 p.m. (summer hours not checked)'),
N('kinishba-ruins','Kinishba Ruins','Fort Apache','az','town','ruins',33.81510,-110.05500,'site','permit','walk','','late 1100s–about 1400',
  'A great pueblo of about 600 rooms in nine masonry room blocks, some once three storeys high, built by the Mogollon people from the late 12th or early 13th century and left in the late 14th or early 15th century. It is a National Historic Landmark (1964) on the Fort Apache Indian Reservation, administered by the White Mountain Apache Tribe, about 4 miles west of Fort Apache near Canyon Day. Byron Cummings of the Arizona State Museum excavated and partly restored it with students and Apache workers from 1931 to 1940; it then fell into disrepair, and had limited clean-up and restoration in 2005 to 2007.',
  'The masonry room blocks and courtyards at the upper end of a grassy valley. The Fort Apache Heritage Foundation, chartered by the tribe, describes nine masonry buildings that once had 400 to 500 ground-floor rooms. How much of the walls stands today was not checked.',
  '',
  'Tribal land of the White Mountain Apache Tribe. The Fort Apache Heritage Foundation\'s visitor page says visitors to Kinishba must first check in at the Nohwike\' Bágowa museum at Fort Apache (104 General Crook Street), where interpretive guides are available, and that admission to the museum and historic park includes access to the ruins; Wikipedia and the Gila County visitor site say a permit from the tribe is needed and to call ahead. Museum hours from the Foundation\'s page. Do not go to the ruins without checking in.',
  [W('Kinishba Ruins'),L('Fort Apache Heritage Foundation: visiting Fort Apache and Kinishba','https://www.fortapachearizona.org/?p=227'),L('Fort Apache Heritage Foundation: about','https://www.fortapachearizona.org/?p=210'),L('Discover Gila County: Kinishba Ruins','https://discovergilacounty.com/kinishba-ruins/')],
  brick='?',hours='Check in at the Fort Apache museum: Monday to Friday 8 a.m. to 5 p.m., closed weekends'),
N('middle-mill-historic-district-new-york-mills','Middle Mill Historic District (Mill No. 2)','New York Mills','mohw','town','standing',43.10460,-75.29232,'area','view','walk','','1827–',
  'A cluster of buildings round the Middle Mills, Mill Number 2, one of the three mills that gave the village of New York Mills its name: the mill complex, two churches, rows of factory workers\' houses and a commercial block, 31 contributing buildings in all, listed on the National Register in 1976 (the Register record gives 1827 as its key year). The mill itself stood empty for years and was rebuilt by the village and a nonprofit developer (a project the state conference of mayors gave an award in 2008) as 33 flats for older people and a community centre, in a new building made to look like the old one, with bricks and stones from the old mill built into it.',
  'The rows of mill-workers\' houses, the churches and the commercial block along the streets round the mill site; the senior housing in the mill\'s likeness, with its old brick and stone. Which buildings of the district survive was not checked one by one.',
  '',
  'A village neighbourhood of homes, churches and the senior housing: look from the public streets. The pin marks the district\'s listed point, not one building.',
  [W('Middle Mill Historic District'),L('National Register record: Middle Mill Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/76001254'),L('NYCOM: #2 Mill site re-development (2008 award)','https://nycom.org/component/content/article/1269-2-mill-site-re-development-new-york-mills-senior-center-2008-lgaa?catid=99')],
  brick='?'),
N('first-presbyterian-church-oklahoma-city','First Presbyterian Church, Oklahoma City','Oklahoma City','ok','worship','standing',35.49589,-97.52921,'exact','open','drive','','1954–1964',
  'The present home of a congregation that first gathered for worship round the well at Main Street and Broadway and built in turn on Main Street, at Sixth and Broadway (1902) and at Robinson and Ninth (cornerstone September 25, 1909). The church moved out to Northwest 25th Street and Western Avenue in the 1950s and built this church in two phases between 1954 and 1964, the congregation worshipping for eight years in Watchorn Hall while the sanctuary went up. The church calls its style modified Gothic, for the sloping floor of the sanctuary.',
  'Built entirely of Crab Orchard limestone from Tennessee, with a slate roof on laminated oak planking. The sanctuary seats 1,400 under an 80-foot ceiling, and its spire rises to 170 feet with a Celtic cross; stained glass in the sanctuary and in the chapel (the Christ Triumphant, Moses, David, Paul and Good Shepherd windows), all as the church\'s own page describes them. Interior seen at services.',
  '',
  'An active church at 1001 NW 25th Street, on about 8 acres. Its home page gives Sunday worship at 11 a.m., in person and online; anyone may attend. The church\'s own pages give the history and building facts.',
  [L('First Presbyterian Church: Our Sacred Spaces','https://fpcokc.org/?p=3167'),L('First Presbyterian Church: history','https://fpcokc.org/?p=3156'),L('First Presbyterian Church (home page)','https://fpcokc.org/')],
  brick='no',bcol='none',hours='Sunday worship 11 a.m.'),
]
PIN_NOTES={
 'moulin-michel-gentilly-becancour':'OpenStreetMap\'s point for the Moulin Michel attraction at 675 boulevard Bécancour, matching the Quebec heritage register\'s point for it.',
 'kinishba-ruins':'Moved 67 m from Wikipedia\'s coordinate onto the walled room blocks the satellite picture shows north-west of it.',
 'middle-mill-historic-district-new-york-mills':'Wikipedia\'s coordinate for the district fell among houses; moved 58 m onto the main street through the village beside it. The pin marks the district, not one building: which of the large buildings nearby is the rebuilt mill was not settled from the aerial.',
 'first-presbyterian-church-oklahoma-city':'OpenStreetMap\'s point for First Presbyterian Church of Oklahoma City at 1001 NW 25th Street.',
}
