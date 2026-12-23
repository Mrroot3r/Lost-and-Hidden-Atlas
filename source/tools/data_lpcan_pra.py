# National Historic Sites of Canada on the Prairies that the Atlas did not yet have: Alberta, Saskatchewan and Manitoba.
# Read from Wikipedia, the Canadian Register of Historic Places, the Manitoba Historical Society, and the pages of whoever runs each place.
from data_b import N
from data_ma import W

def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
def MHS(t,s): return ['Manitoba Historical Society: '+t,'https://mhs.mb.ca/docs/sites/'+s+'.shtml']

BATCH={'key':'lpcan_pra','label':'National Historic Sites of Canada, the Prairies','added':'2026-12-23 00:49'}

PLACES=[
N('horseman-of-the-plains-calgary','The Horseman of the Plains (South African War monument)','Calgary','ab','curio','standing',51.04116,-114.07023,'exact','public','walk','','1914',
  'A bronze rider half as big again as life, made by the Quebec sculptor Louis-Philippe Hébert and unveiled on June 20, 1914, for the Albertans who fought in the South African (Boer) War. Wikipedia tells how Hébert picked his model: standing on the steps of Sacred Heart Church he spotted a local man, Eneas McCormick, and sat him on the rancher Pat Burns\'s own pony. The city would not pay, so veterans and the Canadian Club asked the public for the $25,000; the Imperial Order Daughters of the Empire answered first, with Boy Scouts and Cadets helping.',
  look='The statue stands in the middle of Central Memorial Park, between two round fountains; its pedestal carries the dates 1899–1902. At the park\'s west end is the city\'s cenotaph, unveiled on November 11, 1928, with two granite benches cut with "May we live as nobly as they died" and "Pass not in sorrow, but with pride". The sandstone Carnegie library is at the east end. The park was set aside in 1889 and rebuilt in 2008–2010.',
  hook='A war memorial modelled on a man the sculptor spotted from the church steps, on a rancher\'s own pony.',
  accn='In Central Memorial Park, an open city park between 12th and 13th Avenues SW and 2nd and 4th Streets SW; the park and its library were named a National Historic Site together. Parking was not checked.',
  links=[W('Central Memorial Park'),['Veterans Affairs Canada: The Horseman of the Plains','https://www.veterans.gc.ca/en/node/158244']],
  conf=None, th=None, thn=None, brick='no', bcol='none'),

N('writing-on-stone-milk-river','Writing-on-Stone (Áísínai\'pi) rock art','Milk River','ab','curio','traces',49.08505,-111.61598,'area','public','walk','','carvings and paintings to the early 1900s; police post 1887–1918',
  'Áísínai\'pi is Blackfoot for "it is pictured": the sandstone cliffs of the Milk River hold what the Canadian Register calls the largest concentration of rock art images on the Great Plains, more than 50 sites and thousands of figures, cut and painted until the early twentieth century. The carvings record vision quests and events of the Niitsítapi (Blackfoot); the later ones show horses and goods from Europe. It is a sacred place to them, and has been a World Heritage Site since 2019.',
  look='Hoodoos and pale cliffs along the river, followed by the Matapiiksi (Hoodoo) interpretive trail, 2.5 km (1.6 miles) one way. A large part of the rock art is in a restricted preserve entered only with a park guide. The park also has the North-West Mounted Police outpost, rebuilt in 1973–1975 on the spot of the one set up in 1887, closed in 1918 and was burned soon after by persons unknown.',
  hook='Thousands of figures cut in the cliffs of the Milk River.',
  accn='An Alberta provincial park, about 44 km (27 miles) east of the town of Milk River; Alberta Parks invites visitors and runs the tours. Guided tours of the preserve run May to September, with tickets at the visitor centre. Its rules: photograph or sketch the rock art, leave everything in place, and do not enter the restricted area unless on a tour. Do not touch the carvings. The pin is the visitor centre, not a carving.',
  links=[W('Writing-on-Stone Provincial Park'),HP('Áísínai\'pi National Historic Site of Canada',10424),['Alberta Parks: visitor centre and hours','https://www.albertaparks.ca/parks/south/writing-on-stone-pp/information-facilities/park-contacts/writing-on-stone-visitor-centre/'],['Alberta Parks: Writing-on-Stone brochure','https://www.albertaparks.ca/media/3856198/writing-on-stone-brochure.pdf']],
  conf=None, th=[49.08548,-111.61506], thn='Visitor centre parking', brick='no', bcol='none',
  hours='Park grounds 7 a.m. to 11 p.m. daily. Visitor centre from 9:30 a.m. to 5 p.m. daily, May 15 to October 12 (later on Friday and Saturday in July and August)'),

N('head-smashed-in-buffalo-jump','Head-Smashed-In Buffalo Jump','Fort Macleod','ab','curio','traces',49.70586,-113.65405,'site','open','walk','','in use about 6,000 years ago to the 1800s',
  'For some 5,500 years the people of the plains drove bison over this sandstone cliff at the edge of the Porcupine Hills. Runners dressed as coyotes and wolves drew the herd between long lanes marked by hundreds of stone cairns, then set it galloping for the edge, 10 or 11 m (about 35 feet) above the ground below. The bones at the foot lie 12 m (39 feet) deep. It is a World Heritage Site.',
  look='The cliff, about 300 m (330 yards) long, from a 200 m path to a viewpoint on top and a 1.2 km (three-quarter mile) trail beneath it. The interpretive centre, opened in 1987, is built into the cliff and is a museum of Blackfoot culture. The drive lanes and camp ground are prairie to look at.',
  hook='A cliff used to hunt bison for 5,500 years, with bones 39 feet deep at its foot.',
  accn='A Government of Alberta historic site, 18 km (11 miles) north and west of Fort Macleod on paved Highway 785. Admission charged (adults $18 when read). Free parking, with room for buses. The lower trail stays open after closing; the upper one is locked at 4:45 p.m. Severe weather can close the site.',
  links=[W('Head-Smashed-In Buffalo Jump'),['Head-Smashed-In Buffalo Jump: visit','https://headsmashedin.ca/visit']],
  conf=None, th=[49.70514,-113.64828], thn='Car park on Highway 785', brick='no', bcol='none',
  hours='Victoria Day to Thanksgiving (October): daily 10 a.m. to 5 p.m. Rest of the year: Wednesday to Sunday 10 a.m. to 5 p.m. Closed at Christmas, New Year\'s Day and Easter Sunday'),

N('hycroft-china-factory-medicine-hat','Hycroft China Factory','Medicine Hat','ab','industry','standing',50.03055,-110.65574,'exact','view','drive','','1937–1938; closed late 1980s',
  'The pottery that turned out plates here from 1938 fired them in a round tunnel: a circular kiln more than 20 m (65 feet) across, said to have been the largest of its kind in Canada. J. Harlan "Hop" Yuill started it as Medicine Hat Potteries; it was sold in 1955 and renamed Hycroft China, passed about two years later to Harry Veiner, who added toilets and sinks to the souvenirs, and closed in the late 1980s. It stands in the clay district, a National Historic Site that takes in Medalta, the old brickyards and the railway spur that joined them.',
  look='A long red-brick factory in the Art Moderne manner, with curved walls, glass-block windows and rows of clerestories along the roof, a warehouse of 1947 across the old railway line, and two sheds of the natural gas works. The Canadian Register lists the round kiln, a salt-glaze kiln, drying ovens, moulds and even the punch clock and time cards still inside. Farther east along the spur are a down-draft kiln of Alberta Clay Products and the two brick chimneys of the brick and tile works.',
  hook='A round tunnel kiln 65 feet across, and the time cards still inside.',
  accn='At 701 Wood Street SE, in the Historic Clay District, about 400 m (a quarter mile) west of the Medalta museum, which tells its story. No page read says whether the factory itself is shown: ask at Medalta, and otherwise look from the street. Who owns it was not found.',
  links=[HP('Hycroft China Ltd. Factory',11505),HP('Medicine Hat Clay Industries National Historic Site of Canada',12133),['Medalta: Hycroft China','https://medalta.org/heritage/hycroft-china/']],
  conf=None, th=None, thn=None, brick='yes', bcol='red'),

N('battleford-court-house','Battleford Court House','Battleford','sk','gov','standing',52.73685,-108.31148,'exact','view','drive','','1907–1909',
  'Saskatchewan became a province in 1905 and gave the old territorial capital this court house a few years later. The Canadian Register dates it 1908 to 1909, by the architects Storey and Van Egmond; the town says 1907, and that it was part of the compensation when the railway was built. It is still a court.',
  look='A square three-storey block of brick trimmed in limestone under a mansard roof, with a five-bay front of Romanesque Revival work, a pediment and pilasters. The Register describes an octagonal lobby, a coffered ceiling in the foyer, wooden wainscoting, columns and toothed trim inside, kept "with great integrity". A link joins it to the old Land Titles Building next door.',
  accn='A working provincial court at 291 23rd Street West; look from the street. Whether visitors may see the lobby on a working day was not found. Parking not checked.',
  links=[W('Battleford Court House'),HP('Battleford Court House National Historic Site of Canada',7384),['Town of Battleford: Court House and Land Titles','https://battleford.ca/court-house-land-titles']],
  conf='mixed', th=None, thn=None, brick='?',
  arch='Storey and Van Egmond', builder='Saskatchewan Building and Construction Company', archw='Canadian Register of Historic Places: architect "Storey and Van Egmond", builder "Saskatchewan Building and Construction Company"'),

N('diefenbaker-house-prince-albert','Diefenbaker House (John and Olive Diefenbaker Museum)','Prince Albert','sk','house','standing',53.19607,-105.76205,'exact','open','drive','','1911–1912',
  'The plain home of a prime minister. The house went up in 1911, by the local historical society\'s account, for Harry Jaffray, manager of the Imperial Bank; the Canadian Register says about 1912. John Diefenbaker bought it in 1947, lived here until 1957 and gave it to the city in 1975. It opened as a museum in 1983.',
  look='A two-storey house with a steep gable roof, half-timbering upstairs and three dormers across a symmetrical front, which the Register calls a modest example of Tudor Revival. Most rooms are set in the 1950s, with the original wallpaper, built-in shelves, mouldings, stairs and radiators; much of the furniture came from the Diefenbakers\' home in Ottawa.',
  accn='Owned by the City of Prince Albert and run by the Prince Albert Historical Society, at 246 19th Street West, on a street of private houses. Visits are by guided tour. Admission charged; the amount was not read. Hours from the Museums Association of Saskatchewan\'s listing, which also gives winter weekday hours that do not match the society\'s own page: ring first outside summer. Parking not checked.',
  links=[W('Diefenbaker House'),HP('John and Olive Diefenbaker Museum National Historic Site of Canada',23437),['Prince Albert Historical Society: the museum','https://historypa.com/diefenbaker_house.html'],['Museums Association of Saskatchewan: hours','https://saskmuseums.org/places/john-and-olive-diefenbaker-museum-national-historic-site-of-canada/']],
  conf='mixed', th=None, thn=None, brick='?',
  hours='After the May long weekend to the end of August: daily 9 a.m. to 5 p.m. September to mid-May: by arrangement'),

N('canadian-pacific-railway-station-winnipeg','Canadian Pacific Railway Station, Winnipeg','Winnipeg','mb','rail','standing',49.90459,-97.13171,'exact','view','drive','stations','1904–1906',
  'The door to the Canadian West: thousands of homesteaders came through this station in its first ten years. Edward and W. S. Maxwell of Montreal designed it, and the Canadian Register calls it the first Beaux-Arts building put up in Canada. The railway\'s Royal Alexandra Hotel, built with it, was pulled down in 1971, and the last passengers left in 1978; since 1992 the building has been the Aboriginal Centre of Winnipeg.',
  look='Four storeys of red Wisconsin brick striped with pale Tyndall limestone from Manitoba, behind a giant columned portico. Inside is a four-storey barrel-vaulted hall on massive columns with a marble terrazzo floor and plaster rosettes. A plainer office wing stands to one side.',
  hook='A four-storey vaulted hall: the place where the homesteaders arrived.',
  accn='Owned by the Aboriginal Centre of Winnipeg, at 181 Higgins Avenue; look from the street. Whether visitors may walk into the great hall was not found. The sources give 1904, 1905 and 1906 for its completion, and an enlargement in 1915.',
  links=[HP('Canadian Pacific Railway Station (Winnipeg) National Historic Site of Canada',7402),MHS('Canadian Pacific Railway Station','cprwinnipeg'),['Manitoba Provincial Heritage Site No. 76','https://www.gov.mb.ca/chc/hrb/prov/p076.html']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red',
  arch='Edward and William Sutherland Maxwell', archw='Manitoba Historical Society: "Designed by the Montreal architectural firm of Edward and W. S. Maxwell"'),

N('exchange-district-winnipeg','Exchange District, Winnipeg','Winnipeg','mb','town','standing',49.89866,-97.14037,'area','public','walk','','1880–1913',
  'When Winnipeg was the gateway to the West and called itself the Chicago of the North, its grain dealers, banks and wholesalers filled these twenty blocks just north of Portage and Main. Most of it went up between 1880 and 1913, and about 150 of the buildings are still here. The name comes from the Winnipeg Grain Exchange.',
  look='Streets walled with warehouses three to seven storeys high, built right to the pavement in buff brick, red brick, Tyndall limestone and terracotta, with heavy cornices, old loading bays and early skyscrapers along Main Street. Look for the Ashdown Warehouse (1895–1911), the Stovel Block (1893), the Telegram Building, the Marshall-Wells Building (1905–06) and the tall Union Bank of 1903–04. Bannatyne, McDermot, Albert, Princess and King are the streets to walk; Old Market Square is at the middle. Film crews use the streets as a period backdrop, for The Assassination of Jesse James among others.',
  hook='Twenty blocks of warehouses and banks from the grain boom.',
  accn='Public city streets; the buildings are private, some with shops, galleries and restaurants. The Exchange District BIZ (492 Main Street) runs guided walks in the warm months, and says its 2027 season begins in May. The pin is Old Market Square. Paid street parking and lots were not checked.',
  links=[W('Exchange District'),HP('Exchange District National Historic Site of Canada',1208),['Exchange District BIZ: historic walking tours','https://exchangedistrict.org/tours/historic-walking-tours/']],
  conf=None, th=None, thn=None, brick='some', bcol='mixed'),

N('portage-la-prairie-indian-residential-school','Portage la Prairie Indian Residential School (National Indigenous Residential School Museum of Canada)','Portage la Prairie (Long Plain First Nation)','mb','inst','standing',49.96231,-98.32282,'exact','open','drive','','1914–1915; school until 1975',
  'From 1915 to 1975 Indigenous children taken from their families were kept and taught in this building, one of the residential schools that Canada and the churches ran to make them give up their languages and ways; the Truth and Reconciliation Commission called the system cultural genocide. The Presbyterian and then the United Church ran it, and the federal government from 1969. The land and the building have belonged to Long Plain First Nation since 1981. It is named the Rufus Prince Building for a survivor of the school.',
  look='A long brick and stone building in trees by Crescent Lake. The museum on the main floor, guided by survivors and their families, shows how children were brought in, where they slept, worked and were taught, with photographs, objects and survivors\' own accounts. The rest is the First Nation\'s resource centre.',
  accn='On Long Plain First Nation land at 5000 Crescent Road West. The museum invites visitors, with a guide or on their own; walk-ins are welcome and a guided Truth Walk can be booked, the last at 3 p.m. Free for residential school survivors, $20 for adults and $10 for students when read. Ask before taking photographs: some displays are culturally sensitive. It advises ages 8 and up. Free parking near the east entrance.',
  links=[W('Portage la Prairie Indian Residential School'),W('National Indigenous Residential School Museum of Canada'),['National Indigenous Residential School Museum of Canada: visit','https://nirsmuseum.ca/visit/'],MHS('Portage la Prairie Indian Residential School','portageresidentialschool')],
  conf=None, th=None, thn=None, brick='?',
  hours='Monday to Friday 8:30 a.m. to 4:30 p.m.; closed on weekends and statutory holidays',
  arch='Jean Dosithe Chene', builder='Brown Construction Company', archw='Manitoba Historical Society: Jean Dosithe Chene, "Department of Indian Affairs architect"; built by the "Brown Construction Company" of Winnipeg'),

N('st-boniface-hospital-nurses-residence-winnipeg','St. Boniface Hospital Nurses\' Residence','Winnipeg (St. Boniface)','mb','inst','standing',49.88571,-97.12412,'exact','view','walk','','1927–1928',
  'A school and a home in one for student nurses, put up from the middle of 1927 and opened on leap day, February 29, 1928, for about $275,000. It is a National Historic Site for what it says about nursing becoming a profession. The nursing school closed in 1997.',
  look='Five plain storeys of brick on an L-shaped plan, with limestone sills and bands and a twin limestone stair up to a pedimented door. The Canadian Register describes a teaching theatre with stepped seats, a formal parlour, dark-stained woodwork, terrazzo floors and, in the basement, a bronze-fronted mailbox for every student.',
  accn='Part of St. Boniface Hospital, at the north end of its grounds, 431 Taché Avenue; not open to visitors as far as was found, so look from the street. There is a plaque on the front lawn. The Grey Nuns\' convent museum and the ruined cathedral front are a short walk north.',
  links=[HP('St. Boniface Hospital Nurses\' Residence National Historic Site of Canada',13401),MHS('St. Boniface Hospital School of Nursing Building','stbonifacenursing')],
  conf=None, th=None, thn=None, brick='?',
  arch='Walter Percy Over; Ewart Fitz Munn', builder='Joseph Lorenzo Guay', archw='Manitoba Historical Society: architects Walter Percy Over and Ewart Fitz Munn, contractor Joseph Lorenzo Guay'),

N('winnipeg-law-courts','Winnipeg Law Courts','Winnipeg','mb','gov','standing',49.88680,-97.14640,'exact','view','walk','','1912–1916',
  'Manitoba\'s provincial architect, Victor W. Horwood, gave the courts a palace of carved grey limestone across from the Legislative Building. It was begun in 1912 and took four years. The plan gives judges and prisoners separate ways through the building.',
  look='Three Beaux-Arts storeys of limestone with a dome over the corner and a columned entrance on Kennedy Street. By the Canadian Register the halls are lined with grey marble under coffered ceilings touched with gold leaf and soft green, the courtrooms panelled in oak, and the brass door knobs carved with buffalo. A larger modern court building is joined on behind.',
  hook='Buffalo on the brass door knobs.',
  accn='The court house at 391 Broadway, at Kennedy Street; look from the street. Whether a visitor may walk in to see the halls was not found. Parking not checked.',
  links=[HP('Winnipeg Law Courts National Historic Site of Canada',12789),MHS('Winnipeg Law Courts Building','winnipeglawcourts')],
  conf=None, th=None, thn=None, brick='no', bcol='none',
  arch='Victor Horwood', builder='National Construction Company', archw='Canadian Register of Historic Places: "Victor W. Horwood", Provincial Architect; contractor from the Manitoba Historical Society'),
]

PIN_NOTES={
'horseman-of-the-plains-calgary':'On the pedestal in the middle of the park, picked out on the aerial between the two round fountains; the Veterans Affairs point is the library\'s address.',
'writing-on-stone-milk-river':'On the visitor centre from OpenStreetMap, seen on the aerial above the hoodoos; the carvings themselves are not pinned on purpose.',
'head-smashed-in-buffalo-jump':'On the cliff edge at the upper viewpoint beside the interpretive centre, found from OpenStreetMap and seen on the aerial; the Wikipedia point is about 5 km away.',
'hycroft-china-factory-medicine-hat':'On the green-roofed factory with clerestories, which OpenStreetMap dates 1938, with the 1947 warehouse just north of it on the aerial.',
'battleford-court-house':'On the larger square roof on the corner lot; the smaller building joined to it on the east is taken to be the old Land Titles Building. The aerial there is coarse.',
'diefenbaker-house-prince-albert':'On the house at the geocoded street number, north side of 19th Street West, with a front walk to the middle of its front on the aerial.',
'canadian-pacific-railway-station-winnipeg':'On the front block of the station roof facing Higgins Avenue, by OpenStreetMap and the aerial.',
'exchange-district-winnipeg':'On Old Market Square, the middle of the district, from OpenStreetMap; the district is about twenty blocks round it.',
'portage-la-prairie-indian-residential-school':'On the long roof OpenStreetMap names the Rufus Prince Building, seen on the aerial.',
'st-boniface-hospital-nurses-residence-winnipeg':'On the L-shaped roof at the north end of the hospital, at the Manitoba Historical Society\'s point, seen on the aerial.',
'winnipeg-law-courts':'On the old limestone wing at Broadway and Kennedy beside the green corner dome, seen on the aerial.',
}
