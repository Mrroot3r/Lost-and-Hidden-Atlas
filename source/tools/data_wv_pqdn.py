# November 29, 2026: West Virginia, first pass over the two thinnest counties: Pocahontas (Marlinton, Huntersville, Mill Point,
# Hillsboro, Seebert) and Brooke (Bethany, Wellsburg). Sources read in this session: Wikipedia articles (tools/wiki_raw.py), the
# National Register records and forms (tools/form.py), the Huntersville Historical Traditions page, and search-result text from
# the Pocahontas County tourism site and the Disciples of Christ Historical Society. Interiors were not visited by any source opened
# unless the entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'wv_pqdn','label':'West Virginia: Pocahontas and Brooke counties','added':'2026-11-29 21:30'}
PLACES=[
N('mcneel-mill-mill-point','McNeel Mill','Mill Point','wv','industry','standing',38.15722,-80.18194,'exact','view','drive','','1868–1947',
  'A three-storey wood-frame grist mill finished in 1868 by Isaac McNeel, run until 1947 with a 21-foot metal mill wheel. Wikipedia says it is the latest of a series of mills on this spot since 1778. The Pocahontas County Historical Society and other groups have raised money to keep the building and bring it back to working order for demonstrations.',
  'A weathered wooden mill beside the road at the crossing of US 219 and WV 39/55, two miles north of Hillsboro. Whether the machinery and wheel are still inside, and whether it can be entered, were not checked.',
  'A mill site older than the state.',
  'Seen from the road at the junction of US 219 with WV 39 and 55. Ownership and any visiting days were not found; treat it as look-only from the public way. Parking was not checked.',
  [W('McNeel Mill'),['National Register record 85001783','https://npgallery.nps.gov/AssetDetail/NRIS/85001783']],
  brick='no',arch='Isaac McNeel',archw='National Register record (architect field)'),

N('pearl-buck-birthplace-hillsboro','Pearl S. Buck Birthplace','Hillsboro','wv','landmark','standing',38.14167,-80.20528,'area','open','drive','','c.1875',
  'The three-storey house, built about 1875 by a Dutch refugee family, where the writer Pearl S. Buck was born in 1892 while her missionary parents were on leave from China. She won the Pulitzer Prize in 1932 and the Nobel Prize for Literature in 1938, and took part in saving the house. It is now a museum with guided tours; the grounds also hold a carpentry shop and barn with over 100 historic tools and the moved log home of her father\'s Sydenstricker family.',
  'A large frame farmhouse with period rooms, some of the original furniture and memorabilia, reached on guided tours of about 45 minutes. The log house and the barn stand on the grounds.',
  'A Nobel winner\'s first home, kept as she wished.',
  'A museum at 8129 Seneca Trail (US 219). Guided tours; the county tourism page gives the season and days, and a second listing disagrees, so call (304) 653-4430 before going. Parking was not checked.',
  [W('Pearl S. Buck Birthplace'),['Pocahontas County tourism: Pearl S. Buck Birthplace','https://pocahontascountywv.com/pearl-s-buck-birthplace/']],
  hours='Friday of Mother\'s Day weekend to last weekend of October: Fri, Sat and Mon 10–4, Sun 1–4; closed Memorial Day, July 4, Labor Day (county tourism page; call to confirm)',brick='?'),

N('pocahontas-county-courthouse-marlinton','Pocahontas County Courthouse and Jail','Marlinton','wv','civic','standing',38.21778,-80.08833,'exact','view','walk','','1894, jail ell 1926',
  'The county built this courthouse in 1894, three years after voters moved the county seat here from Huntersville. It is a 2½-storey brick Victorian Romanesque building on a raised stone basement. A brick two-storey jail, built at the same time as the jailer\'s residence, got a two-storey ell in 1926 to hold the jail itself. A courthouse annex was added in 1976. Listed on the National Register in 1994.',
  'A steep hip roof, irregular massing and two towers, one at each front corner (Wikipedia). The jail beside it is plainer Romanesque. The courthouse is still the county\'s; its public hours were not checked.',
  'A seat of government fetched from Huntersville.',
  'Public courthouse in the middle of Marlinton; look from the street. Street parking in town was not checked.',
  [W('Pocahontas County Courthouse and Jail'),['National Register record 94000724','https://npgallery.nps.gov/AssetDetail/NRIS/94000724']],
  brick='yes',arch='M. F. Giesey; Manley Manufacturing Company',archw='National Register record (architects field)'),

N('pocahontas-county-opera-house-marlinton','Pocahontas County Opera House','Marlinton','wv','civic','standing',38.2225,-80.09472,'exact','open','walk','','1907, 1910',
  'Wikipedia says court reporter J. G. Tilton built the original building in 1907 and the present one was added in 1910; another listing says it was built in 1910 by Tilton. It has been a newspaper office, a roller rink and a car dealer. The county landmarks commission bought it in 1991 and restored it; a foundation formed in 1998 runs it as a 250-seat theatre and community hall, one of the stops on the West Virginia Historic Theatre Trail.',
  'A restored small-town theatre used for a yearly performance series, jam sessions, movie nights, suppers, square dances and weddings. Performances are open to all; seating is first come, first served. The auditorium\'s original fittings were not checked.',
  'A car dealership that went back to being a theatre.',
  'At 818 Third Avenue, Marlinton; phone 304-799-6645. Open for events and shows; the foundation\'s site lists the calendar. Street parking was not checked.',
  [W('Pocahontas County Opera House'),['Pocahontas County Opera House','https://pocahontasoperahouse.org/'],['Opera House: history','https://www.pocahontasoperahouse.org/history']],
  hours='?',brick='?'),

N('hunter-house-museum-marlinton','Frank and Anna Hunter House (Pocahontas County Museum)','Marlinton','wv','landmark','standing',38.22056,-80.10083,'area','open','walk','','1903',
  'A two-storey square frame house of 1903 with a hipped roof, dormers and a captain\'s walk, trimmed with Victorian-Gothic "icing". The Pocahontas County Historical Society bought it in 1963 to use as the county museum. Listed on the National Register in 1976.',
  'Ornamented porch and gingerbread trim on the house, and on the grounds a log cabin of about 1850 moved here from Beards Mountain. What is shown inside and the opening days were not checked.',
  'A cabin from the mountain, in a Victorian front yard.',
  'A museum run by the county historical society; no page giving its days was read, so check before going. Street parking was not checked.',
  [W('Frank and Anna Hunter House'),['National Register record 76001945','https://npgallery.nps.gov/AssetDetail/NRIS/76001945']],
  hours='?',brick='?'),

N('huntersville-presbyterian-church','Huntersville Presbyterian Church and Masonic hall','Huntersville','wv','worship','standing',38.18972,-80.01833,'area','view','drive','','1854, tower 1896',
  'Built in 1854 in Huntersville, the county seat until 1891. Two storeys of frame under a gabled roof: the church below and, since 1896, the Huntersville Masonic Lodge No. 65\'s hall above, added when the three-tier bell tower went up. The Register form (1978) calls it vernacular architecture, with brackets of quarter-circle cutouts and a weathervane in the form of the Masonic symbol. A search result says it served briefly as a hospital in the Civil War.',
  'Inside, per the Register form: a sanctuary with a rear gallery, pews, wood-burning stoves midway along the side pews, four sets of supporting posts, and an upstairs lodge hall with raised platforms and Masonic furnishings. A local group, Huntersville Historical Traditions, says its restored historic sites are open for tours several times a year (Huntersville Traditions Day); outside those days treat it as look-only.',
  'A church with a Masonic lodge on its second floor.',
  'In the middle of the village, at County Road 21 and WV 39. The owner was not stated in the pages read. Open on Traditions Day; otherwise view from the road.',
  [W('Huntersville Presbyterian Church'),['National Register record 78002809','https://npgallery.nps.gov/AssetDetail/NRIS/78002809'],['Huntersville Historical Traditions: historical sites','https://huntersvillehistorical.com/?p=284']],
  brick='no',arch='E. O. McKeever',archw='National Register record (architect field)'),

N('huntersville-old-jail','Huntersville Old County Jail and Clerk\'s Office','Huntersville','wv','civic','standing',38.19056,-80.01722,'area','view','drive','','early 1880s',
  'The last remains of the first county seat. Two buildings stand in a grassy field where the original Pocahontas County courthouse was: a substantial Italianate stone jail of the early 1880s with four cells, iron doors and barred windows, and a shed-like Old Clerk\'s Office of brick and wood of unknown date. Listed on the National Register in 2023.',
  'A small stone jail with its cell doors and bars. Wikipedia says the lot is grassy; whether the jail can be entered was not checked beyond the group\'s tour days (see the church entry).',
  'Where the county government stood before it moved.',
  'In a field in the village, near the church (County Road 21 and WV 39). Look from the public road; tours on Huntersville Traditions Day, per the local group.',
  [W('Huntersville Old County Jail'),['Huntersville Historical Traditions: historical sites','https://huntersvillehistorical.com/?p=284']],
  apart='huntersville-presbyterian-church: a jail and clerk\'s office in the old courthouse field, not the church',brick='no'),

N('seebert-lane-colored-school','Seebert Lane Colored School','Seebert','wv','civic','standing',38.14639,-80.19417,'exact','view','drive','','c.1898',
  'A one-room school for Black children, built about 1898: a one-storey front-gable frame building of about 24 by 40 feet with a small porch on two rounded columns and a cupola, and a fuel shed on the lot. Lewis W. Hine photographed its pupils in 1921 for the National Child Labor Committee. It probably closed with desegregation in 1954 (no reliable date). Listed on the National Register in 2012; also called Pleasant Green School.',
  'A plain white frame schoolhouse with a cupola and a fuel shed. Whether it can be entered was not checked.',
  'A schoolhouse Lewis Hine pointed his camera at in 1921.',
  'Ownership and visiting arrangements were not found; view from the road. Parking not checked.',
  [W('Seebert Lane Colored School'),['National Register record 12001053','https://npgallery.nps.gov/AssetDetail/NRIS/12001053']],
  brick='no'),

N('old-bethany-church-bethany','Old Bethany Church (Old Meeting House)','Bethany','wv','worship','standing',40.20639,-80.55417,'exact','view','walk','','1852',
  'A two-by-five-bay brick meeting house of 1852 on a fieldstone and sandstone foundation, the second church on this site and notable for its link with Alexander Campbell (1788–1866), founder of the Disciples of Christ movement. Listed on the National Register in 1976; recorded by the Historic American Buildings Survey.',
  'A plain brick meeting-house building at Main and Church Streets in the village, close to Bethany College. A search found no posted hours, so check with the Disciples of Christ Historical Society or Historic Bethany before expecting to go in.',
  'The meeting house of the founder of a church.',
  'In the village of Bethany at Main and Church Streets; street parking not checked. View from the street unless a tour opens it.',
  [W('Old Bethany Church'),['National Register record 76001932','https://npgallery.nps.gov/AssetDetail/NRIS/76001932']],
  brick='yes'),

N('alexander-campbell-mansion-bethany','Alexander Campbell Mansion','Bethany','wv','landmark','standing',40.20764,-80.54764,'exact','open','drive','','1793, enlarged',
  'A rambling 2½-storey frame house whose central part was built in 1793 by John Brown, later Alexander Campbell\'s father-in-law, in high-quality Federal style. Campbell lived here from 1811, enclosed the west porch in 1819 to add a second storey for student rooms, and founded Bethany College in 1840. A National Historic Landmark since 1994, the house is a museum kept by Bethany College. The small Campbell cemetery and an orchard lie across the road.',
  'The house and its outbuildings stand on the north side of WV 67 east of town. A search shows tours are now by reservation, booked at least 24 hours ahead on (304) 829-6027, and that the mansion has been under restoration, so confirm it is open first.',
  'The home of the "sage of Bethany".',
  'On WV 67 just east of Bethany. Tours by reservation through the Disciples of Christ Historical Society / Historic Bethany; admission was reported charged. Parking not checked.',
  [W('Alexander Campbell Mansion'),['Disciples of Christ Historical Society: Historic Bethany tours','https://discipleshistory.org/historic-bethany-tours/']],
  hours='Guided tours by reservation, 24 hours ahead: (304) 829-6027 (search result quoting the Historical Society; mansion under restoration, confirm)',brick='no'),

N('nicholls-house-woolen-mill-wellsburg','Nicholls House and woolen mill site','Wellsburg','wv','industry','standing',40.2575,-80.60083,'area','ask','drive','','1795, house 1893',
  'A Second Empire house of 1893, 2½ storeys of red-glazed brick with a tower, a mansard roof and a full front porch on Doric-order columns. The listing also covers the site of a mill for carding and making wool cloth that dates from 1795.',
  'The brick house with its tower and mansard roof. The mill site was not located; no stones of it are described in the pages read. Whether anything shows of it was not checked.',
  'A tower house on a 1795 mill site.',
  'Appears to be a private home on a road outside Wellsburg: look only from the public road and ask the owner before going on the land. Not checked further.',
  [W('Nicholls House and Woolen Mill Site'),['National Register record 97001416','https://npgallery.nps.gov/AssetDetail/NRIS/97001416']],
  brick='yes',bcol='red'),

N('wellsburg-wharf','Wellsburg Wharf','Wellsburg','wv','landmark','traces',40.26917,-80.61415,'area','public','walk','','1836',
  'A public wharf built in 1836 on the Ohio River. What is left is cobblestones along the riverbank and the foundations of two warehouses, one built by Danforth Brown. Listed on the National Register in 1979.',
  'Cobbled riverbank at the foot of town. Where the warehouse foundations lie was not checked.',
  'The cobbles where Ohio River trade landed.',
  'On the river bank at Wellsburg; public riverfront, but parking and exact access were not checked.',
  [W('Wellsburg Wharf'),['National Register record 79002572','https://npgallery.nps.gov/AssetDetail/NRIS/79002572']],
  brick='?'),
]
PIN_NOTES={
 'mcneel-mill-mill-point':'Wikipedia coordinate.','pearl-buck-birthplace-hillsboro':'Wikipedia coordinate; on the aerial the building could not be told from its neighbours, so the pin marks the area.',
 'pocahontas-county-courthouse-marlinton':'Wikipedia coordinate.','pocahontas-county-opera-house-marlinton':'Wikipedia coordinate.',
 'hunter-house-museum-marlinton':'Wikipedia coordinate; on the aerial the building could not be told from its neighbours, so the pin marks the area.','huntersville-presbyterian-church':'Wikipedia coordinate; on the aerial the building could not be told from its neighbours, so the pin marks the area.',
 'huntersville-old-jail':'Wikipedia coordinate; on the aerial the building could not be told from its neighbours, so the pin marks the area.','seebert-lane-colored-school':'Wikipedia coordinate.',
 'old-bethany-church-bethany':'Wikipedia coordinate.','alexander-campbell-mansion-bethany':'Wikipedia coordinate.',
 'nicholls-house-woolen-mill-wellsburg':'Wikipedia coordinate for the Register site; the pin marks the property, not necessarily the mill.',
 'wellsburg-wharf':'Wikipedia coordinate fell in the river on the aerial; moved a few metres to the bank. The pin marks the riverfront, not the cobbles themselves.',
}
