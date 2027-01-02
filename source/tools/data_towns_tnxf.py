# January 2, 2027: four old village centres from the National Register's list of Rhode Island historic districts that the
# Atlas lacked. Read from the National Register records and the text of the Park Service's nomination forms, with the Warren
# article of New England Today, the Cranston historic district commission's page and historical markers as printed by HMdb.
# Pins looked at on the March 2026 state aerial; stars and brick judged from Wikimedia Commons photographs of the
# buildings. Nothing was visited.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(a, t): return ['National Register nomination form: ' + t, 'https://npgallery.nps.gov/GetAsset/' + a]

BATCH={'key':'towns_tnxf','label':'Old village centres: Warren, Pawtuxet, Tiverton Four Corners, Lafayette','added':'2027-01-02 13:53'}

PLACES=[
N('warren-waterfront-historic-district','Warren waterfront (Warren Waterfront Historic District)','Warren','ribay','town','standing',41.73093,-71.28395,'site','public','walk','','c.1743–1900s',
  'Warren grew on the deep channel of its river, where English settlers came in numbers after King Philip\'s War of 1675, on land bought from the Wampanoag in 1653. Shipwrights, coopers and merchants settled along the Main Street trail and the ways cut from it down to the water. A British raid in May 1778 burned buildings, among them the Baptist meeting house, and wrecked the shipyards. The town recovered with shipbuilding, trade and whaling, which peaked in the 1840s with 26 whalers calling Warren home, and then turned to cotton mills. The Register nomination of 1973 counted close to 300 buildings in the district.',
  look='Walk between Main Street and the water. The James Maxwell house at 59 Church Street is brick, dated 1743 or before by the nomination, which calls it probably the oldest house in the district. The Masonic hall on Baker Street (1796) is said to be framed with oak from British frigates sunk in Newport Harbor. St. Mark\'s Church on Lyndon Street (1829, by Russell Warren) has a massive Ionic portico, and the Gothic stone Baptist church on Main Street (1844) is by the same architect. The First Methodist Church of 1844 on Church Street raises its steeple 130 feet over a temple portico. The George Hail Free Library (1888–89) and the Town Hall (1890–94), both by William R. Walker & Son, are the show buildings of the later town. On Water Street are old stone warehouses, among them number 383 of 1842, known as Gladding\'s Sail Loft. The present use of each building was not checked.',
  hook='A seaport of small wooden houses, sea captains\' doorways and stone whale-oil stores.',
  accn='The pin is in the town\'s streets, which the federal public-land map does not cover. Public streets; the houses are private, and a church, the library or a shop is entered only when it is open (hours not checked). Parking: New England Today mentions a free municipal lot behind the Town Hall; OpenStreetMap maps several lots near the pin.',
  links=[W('Warren Waterfront Historic District'),NR('74000035','Warren Waterfront Historic District'),NF('673a4522-842e-4284-8c91-c4fa04720c66','Warren Waterfront Historic District'),L('New England Today: Exploring Warren, Rhode Island','https://newengland.com/travel/rhode-island/exploring-warren-rhode-island/')],
  conf=None, brick='some', bcol='red', stars=3),

N('pawtuxet-village-historic-district','Pawtuxet Village (Pawtuxet Village Historic District)','Warwick and Cranston','riprov','town','standing',41.76361,-71.39073,'site','public','walk','','early 1700s–1920s',
  'Pawtuxet grew around the falls and cove at the mouth of the Pawtuxet River, with a grist mill and a hamlet here by 1638. The village was burned in King Philip\'s War in January 1676. By 1772, when Rhode Islanders burned the British schooner Gaspee just south of the cove, it was a busy seaport and a stop on the Post Road between Boston and New York. The Rhodes brothers built textile mills at the falls from about 1800; none of them is left. After the Warwick Railroad failed in 1876 the village turned into a summer resort. It lies in both Warwick and Cranston, with the river bridge between them.',
  look='Follow Post Road south of the bridge and Broad Street north of it. The Carder Tavern at 118 Post Road, built in 1740, was a stagecoach stop. The James and Malachi Rhodes house at 27–29 Post Road was begun in 1734 and enlarged in 1774, and Christopher Rhodes\'s Federal house of 1800 is beside it at 23–25. At 40 Post Road is the brick building of the Pawtuxet Bank of 1814, given a mansard roof and veranda in 1866. On Broad Street are the Colonial Revival Baptist church of 1895 by Frank W. Angell and the Odd Fellows Hall of 1893. The building descriptions come from the nomination\'s survey and what each is used for now was not checked.',
  hook='A colonial seaport village that straddles two cities.',
  accn='The pin is on the village street, which the federal public-land map does not cover. Public streets; the houses are private. Parking: OpenStreetMap maps a lot in Pawtuxet Park, off East View Street, about 200 m southeast.',
  links=[W('Pawtuxet Village'),NR('73000050','Pawtuxet Village Historic District'),NF('c01fb913-29c9-49ff-93fb-fb35c65de6d2','Pawtuxet Village Historic District'),L('City of Cranston, Historic District Commission: Pawtuxet Village','https://cranstonri.gov/residents/historic-district-commission/historic-locations/pawtuxet-village-historic-district')],
  conf=None, th=[41.76230,-71.38902], thn='Lot in Pawtuxet Park, off East View Street', brick='some', bcol='red', stars=2),

N('tiverton-four-corners-historic-district','Tiverton Four Corners (historic district)','Tiverton','ribay','town','standing',41.57145,-71.18777,'site','public','walk','','c.1730–1875',
  'Tiverton Four Corners is a country crossroads where Main Road meets East Road and the road to Fogland Point, where a ferry crossed to Aquidneck Island. A marker in the village says 30 house lots were laid out in 1710. Water power at Nonquit Pond, good farm land and the two roads made it a place of stores, mills and shops, and many of its families went whaling or to sea. During the Revolution it was a point of assembly. The nomination of 1974 counted sixteen historic buildings along the main road.',
  look='The Chace-Cory House (about 1730, gambrel roof) stands at the southeast corner and belongs to the Tiverton Historical Society; a marker photographed in 2019 gave visiting hours of Sundays 2 to 4:30, June to September, which were not checked for this year. The Soule-Seabury House on the northwest corner was begun about 1770 and enlarged in 1809 by a sea captain, Cornelius Soule. The A. P. White Store of 1875 has a mansard roof, a cupola and a bracketed porch. North are the Congregational church (1811, remade in 1846) and the Union Public Library of 1868. South, by the mill pond, are a stone grist mill of about 1850 and the wheelwright shop of about 1800, whose water wheel is gone.',
  hook='A whalers\' crossroads with gambrel roofs and a stone mill by the pond.',
  accn='The pin is at the crossroads, which the federal public-land map does not cover. Public roads; the houses and shops are private or in business use, and the museum house opens only at its own hours. Parking: OpenStreetMap maps small lots on Neck Road and East Road beside the corners; whose they are was not checked, and they may be for a business\'s customers.',
  links=[W('Tiverton Four Corners Historic District'),NR('74000042','Tiverton Four Corners Historic District'),NF('37266641-cb1e-47db-b781-0b71d903aea1','Tiverton Four Corners Historic District'),L('HMdb: marker "Historic Tiverton Four Corners"','https://www.hmdb.org/m.asp?m=312349'),L('HMdb: Tiverton Historical Society marker at the Chace-Cory House','https://www.hmdb.org/m.asp?m=262017')],
  conf=None, brick='no', stars=2),

N('lafayette-village-historic-district','Lafayette mill village (Lafayette Village Historic District)','North Kingstown','risouth','town','standing',41.57272,-71.48472,'site','public','walk','','c.1843–1890s',
  'Lafayette is a mill village on Ten Rod Road, renamed in 1824 in honor of Lafayette\'s tour. Robert Rodman bought its factory in 1847 and turned it to woolen cloth. From the 1860s he built much of the village: a new brick mill from 1877, worker houses, a boarding house, a store and post office, a church, schools and mansions for his children. The Rodman company employed 500 people by 1900 and lasted until the late 1940s, still owned by the family. A community hall burned in the 1950s.',
  look='The brick mill complex is the heart of it, with two red brick towers under mansard tops and iron cresting, and brick outbuildings, among them warehouses, a barn and Rodman\'s office. Across Ten Rod Road are the boarding house of about 1878 (number 611) and the store and post office of 1882 (number 645). Farther along are the Rodman mansions, among them number 781, with a turreted tower, and number 715, mansarded, with a barn and cupola behind. The Gothic Revival Advent church of 1883 has its steeple on Advent Street, and the older chapel it replaced, of about 1848, stands at 714 Ten Rod Road. Descriptions are from the 1978 nomination; the present use of each building was not checked.',
  hook='A mill owner\'s whole village: mill towers, boarding house, store, church and mansions.',
  accn='The pin is on the village road, which the federal public-land map does not cover. Public roads; the mill, houses and mansions are private, so look from the road and stay off the grounds. No public parking lot was found mapped near the village.',
  links=[W('Lafayette Village'),NR('78000019','Lafayette Village Historic District'),NF('37cf5b58-bce5-41db-9ae3-93f34ad9eb9a','Lafayette Village Historic District'),L('HMdb: marker "Robert Rodman\'s Village"','https://www.hmdb.org/m.asp?m=222662'),L('HMdb: marker "The New Mill and New Beginnings"','https://www.hmdb.org/m.asp?m=300555')],
  conf=None, brick='some', bcol='red', stars=3),
]

PIN_NOTES={
'warren-waterfront-historic-district':'In the old village by the waterfront, at the center the nomination\'s district surrounds.',
'pawtuxet-village-historic-district':'In the middle of the village, by the bridge over the Pawtuxet River.',
'tiverton-four-corners-historic-district':'At the crossroads of Main Road and East Road.',
'lafayette-village-historic-district':'On Ten Rod Road in front of the brick mill, which shows on the March 2026 state aerial.',
}
