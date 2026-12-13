# Amsterdam and the Mohawk Valley, New York: what the Atlas still lacked in the Rug City and the Montgomery County
# villages west of it. Amsterdam: the six-storey Sanford carpet mill with its clock tower (later Coleco's plant),
# St. Ann's Episcopal Church (the successor of the 1712 Queen Anne Chapel at Fort Hunter) and the Gray-Jewett House
# with its ice house. Palatine Bridge: the village and its 2019 historic district. Canajoharie: the
# stone West Hill School of 1891-93, the 1937 post office with its paper-bag mural, and the Bragdon-Lipe House.
# Fort Plain: the 1931 post office. Stone Arabia and Nelliston: the Getman farmstead with its Dutch barn and
# limestone smokehouse, the stone Peter Ehle House and the 1869 Nelliston School.
# Read from Wikipedia, Wikimedia Commons, the Episcopal Diocese of Albany, the Living New Deal, Mohawk Valley
# Compass, the City of Amsterdam's Downtown Revitalization application, Montgomery County tourism, the National
# Park Service's Register record and HistoryPointer's copy of the Register records.
from data_b import N
from data_ma import W

def L(t, u): return [t, u]
def HP(n, t): return ['HistoryPointer (National Register record): ' + t, 'https://historypointer.com/nris/resource/' + n]

BATCH={'key':'cap_amst_putk','label':'Amsterdam and the Mohawk Valley, New York','added':'2026-12-13 23:45'}

PLACES=[
N('sanford-clock-tower-amsterdam','Sanford Clock Tower (the Sanford carpet mill)','Amsterdam','mohawk','industry','standing',42.94140,-74.18714,'exact','view','walk','','1922',
  'Amsterdam called itself the Carpet City, and the Sanford family\'s carpet works on the North Chuctanunda Creek was one of its two great mills. The Wikimedia Commons description of the building says this six-storey mill at 37 Prospect Street was built in 1922 for the Bigelow-Sanford Carpet Company, and was later the Hasbro plant and then the plant of Coleco Industries, which made Cabbage Patch dolls and the ColecoVision game console here in the 1970s and 1980s; Mohawk Valley Compass (2016) calls it Coleco\'s headquarters in those years and the head office of Stephen Sanford\'s carpet business early in the 1900s. After standing empty it was bought in 2001 by Brett McCarthy and Terry Barker, who have been filling it with small businesses floor by floor.',
  look='A long six-storey red brick mill with bands of large factory windows and a square clock tower over the corner, on Prospect Street. The city\'s 2016 revitalization application counted more than 22 tenants (shops, a barber, a dance school) and said a historic district for the Sanford Mills was being prepared; across the street stands the former Fiber Glass Industries mill, then empty and planned for loft housing. Inside, only the tenants\' own premises are open; interior not checked.',
  hook='The carpet mill where Cabbage Patch dolls were made, clock still on its tower.',
  accn='Privately owned (the Clock Tower Complex) and let to businesses; see it from Prospect Street, a city street. Its businesses keep their own hours; there are no visiting hours for the building.',
  links=[L('Wikimedia Commons: Sanford Clock Tower, Amsterdam (photograph and description)','https://commons.wikimedia.org/wiki/File:Sanford_Clock_Tower,_Amsterdam.jpg'),
         L('Mohawk Valley Compass (2016): Clock Tower owners hope to turn old Coleco offices into business incubator','https://mohawkvalleycompass.com/2016/07/clock-tower-owners-hope-to-turn-old-coleco-offices-into-business-incubator/'),
         L('City of Amsterdam: Downtown Revitalization Initiative application (PDF)','https://www.ny.gov/sites/default/files/atoms/files/DRIAmsterdamApplication.pdf'),
         W('Amsterdam, New York')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours=''),

N('st-anns-episcopal-amsterdam','St. Ann\'s Episcopal Church','Amsterdam','mohawk','worship','standing',42.93988,-74.19378,'exact','open','walk','','1851',
  'St. Ann\'s counts itself the heir of Queen Anne\'s Chapel, the Anglican mission to the Mohawks at Fort Hunter, which grew from the request five Mohawk sachems made of Queen Anne in 1702; the Episcopal Diocese of Albany says the parish marked the chapel\'s 300th anniversary in 2012. The congregation moved to Division Street in Amsterdam in 1851, and the church was enlarged and dedicated in 1888 (diocese page). Since 1984 the parish has kept a friendship with the Anglican parish of Tyendinaga in Ontario, whose people descend from the Mohawks who left the valley (Episcopal Asset Map).',
  look='The church at 37 Division Street, south of the downtown, with a parish hall. Its building materials, windows and fittings were not described by any page read; interior not checked beyond what the services allow.',
  hook='The town church that grew out of Queen Anne\'s 1712 chapel for the Mohawks.',
  accn='An active Episcopal parish (Diocese of Albany, Western Mohawk Deanery). The diocese\'s parish page gives Sunday services at 8 and 9:30 a.m.; the Episcopal Asset Map says the 9:30 service is in English and Spanish. Street parking on Division Street.',
  links=[L('Episcopal Diocese of Albany: St. Ann\'s Church, Amsterdam','https://albanyepiscopaldiocese.org/st-anns-church-montgomery-ny/'),
         L('Episcopal Asset Map: St. Ann\'s Episcopal Church','https://www.episcopalassetmap.org/node/1929')],
  conf=None, th=None, thn=None, brick='?', hours='Sunday services 8 and 9:30 a.m.'),

N('gray-jewett-house-amsterdam','Gray-Jewett House and its ice house','Amsterdam','mohawk','landmark','standing',42.93354,-74.19990,'exact','view','walk','','1890',
  'A brick house of 1890 at 80 Florida Avenue, built in a style between Queen Anne and Colonial Revival on a limestone foundation. It was listed on the National Register in 2005 together with its carriage house (later a garage) and its ice house (Wikipedia).',
  look='The two-and-a-half-storey brick house with the carriage house and the ice house on its lot. Which of the outbuildings can be seen from Florida Avenue was not checked. Private home; interior not checked.',
  hook='A Victorian house that kept its own ice house.',
  accn='Private home at 80 Florida Avenue; look from the street and do not go onto the lot.',
  links=[W('Gray-Jewett House'), W('Amsterdam, New York')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('palatine-bridge-village','Palatine Bridge village: Fort Frey, the stone houses and the Mahan Park fountain','Palatine Bridge','mohawk','town','standing',42.91053,-74.56938,'area','public','walk','','c. 1739–1966',
  'Palatine Bridge, across the Mohawk from Canajoharie, takes its name from the Palatine Germans who settled the valley (Wikipedia gives 1723) and from the bridge first built here in 1802, a wooden arch 330 feet long that fell in 1807; the covered bridge on stone piers that replaced it in 1808 was swept away by a flood in 1822, and its successor by another, replaced in 1833. The village was incorporated in 1867. Before the Civil War it was a fuelling and watering stop on the New York Central. In 2019 most of the village was listed as the Palatine Bridge Historic District: 212 contributing buildings along Grand Street (the old Mohawk Turnpike, now NY 5), Lafayette Street and the streets off them, from Fort Frey of 1739 to 1966. Two of its earlier listings are gone: the 1850s stone freight house, about 300 feet long, was pulled down about 1980, and the 1876 house of the railroad car magnate Webster Wagner at 15 East Grand Street in 2016 (the district form).',
  look='The district form names Fort Frey (1739), a stone house of the Palatine Germans at 9 Frey Drive, and the Frey mansion of about 1808 with its lime kiln and family burying ground; stone houses of about 1850 on West Grand Street; a large late-1800s mansion of rusticated limestone with a curving porch and Chateauesque detail, just east of the Italian villa at 154 West Grand Street; a former village schoolhouse of limestone at 59 West Grand Street; the Old Palatine Village Cemetery (about 1785) and the Palatine Bridge Cemetery (about 1855); and in Mahan Park, on the south side of East Grand Street, a castellated limestone fountain of about 1880 with Gothic arches on a six-sided plan. The Wagner house lot is now vacant.',
  hook='A Palatine village of limestone houses, with a little castle of a fountain.',
  accn='Public village streets (Village of Palatine Bridge); Mahan Park is a small village park. The houses are private: look from the sidewalk. Fort Frey and the Frey House are private.',
  links=[L('National Register form: Palatine Bridge Historic District (NPGallery PDF)','https://npgallery.nps.gov/GetAsset/f6bf1aba-2235-4fe0-8c7a-7f085204e6a7'),
         W('Palatine Bridge, New York'), W('Palatine Bridge Freight House'), W('Webster Wagner House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='frey-house-palatine-bridge: the Frey House is one listed house at the west end of the village; this pin is the village and its district'),

N('west-hill-school-canajoharie','West Hill School','Canajoharie','mohawk','civic','standing',42.90474,-74.57335,'exact','view','walk','','1891–1893',
  'A three-and-a-half-storey school of stone, designed by the architect Archimedes Russell and built from 1891 to 1893, with a stone tower whose open belfry still holds the school\'s first bell. It was used as a school for more than a hundred years. It stands on the site of the Canajoharie Academy, where Susan B. Anthony took charge of the girls\' department in 1846 (Wikipedia).',
  look='The stone school and its belfry tower at 3 Otsego Street on the hill above the village centre. Its present use was not checked; interior not checked.',
  hook='A stone school with its bell still in the tower, where Susan B. Anthony once taught.',
  accn='Seen from Otsego Street, a village street. Who owns and uses the building now was not checked.',
  links=[W('West Hill School (New York)'), W('Canajoharie Historic District')],
  conf=None, th=None, thn=None, brick='no', hours='',
  apart='canajoharie-historic-district: the district pin covers the whole village; this is one building in it, listed on its own',
  arch='Archimedes Russell', archw='Wikipedia: designed by local architect Archimedes Russell (1840-1915)'),

N('canajoharie-post-office','Canajoharie post office and its paper-bag mural','Canajoharie','mohawk','civic','standing',42.90639,-74.57300,'exact','open','walk','','1937',
  'A one-storey brick post office of 1937 in the Colonial Revival style, from the office of the Supervising Architect of the Treasury under Louis A. Simon, with a square flat-topped cupola set with Doric pilasters. In its lobby hangs Anatol Shulkin\'s 1942 mural, Invention of the Paper Bag in Canajoharie, oil on canvas, a New Deal commission (Wikipedia, the Living New Deal, the Postal Service). The building was listed on the National Register in 1988.',
  look='The brick post office on a stone base at 50 West Main Street, with its cupola; the mural is in the public lobby.',
  hook='A New Deal mural about the paper bag, in the village where it was invented.',
  accn='A working post office (United States Postal Service), open in its business hours; its hours were not checked. Street parking on West Main Street.',
  links=[W('United States Post Office (Canajoharie, New York)'),
         L('Living New Deal: Post Office mural, Canajoharie','https://livingnewdeal.org/projects/post-office-mural-canajoharie-ny/'),
         HP('88002464','US Post Office-Canajoharie')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  apart='canajoharie-historic-district: one listed building inside the village district',
  arch='Louis A. Simon', archw='Wikipedia: designed by the Office of the Supervising Architect of the Treasury Department under Louis A. Simon'),

N('bragdon-lipe-house-canajoharie','Bragdon-Lipe House','Canajoharie','mohawk','landmark','standing',42.90435,-74.57394,'exact','view','walk','','about 1860',
  'A timber-framed Italianate house of about 1860 at 17 Otsego Street, nearly square, with a two-storey kitchen wing behind, an ornate two-storey bay window and a square glassed-in belvedere on the roof. A carriage barn of about 1870 stands on the lot. It was listed on the National Register in 2005.',
  look='A white clapboarded house with heavy brackets, arched windows in the bay and the belvedere on top, as a 2010 photograph on Wikimedia Commons shows it; the carriage barn behind. Private; interior not checked.',
  hook='A bracketed Italianate house crowned by a little glass lookout.',
  accn='Private home on Otsego Street, beside the West Hill School; look from the street.',
  links=[W('Bragdon-Lipe House'), HP('05001123','Bragdon-Lipe House')],
  conf=None, th=None, thn=None, brick='no', hours='',
  apart='canajoharie-historic-district: one listed house inside the village district'),

N('fort-plain-post-office','Fort Plain post office','Fort Plain','mohawk','civic','standing',42.93177,-74.62276,'exact','open','walk','','1931',
  'A two-storey brick post office of 1931 in the Colonial Revival style, with a one-storey wing behind, from the office of the Supervising Architect of the Treasury under James A. Wetmore. Its front is a shallow projecting bay framed by four brick pilasters, with a pair of lamps with glass globes. It was listed on the National Register in 1989 and stands in the Fort Plain Historic District.',
  look='Red brick with stone trim and a pediment; UNITED STATES POST OFFICE is cut in the frieze, and the lamps stand either side of the steps at 41 River Street (a 2010 photograph on Wikimedia Commons). The lobby is public in business hours.',
  hook='',
  accn='A working post office (United States Postal Service) at 41 River Street, open in its business hours; its hours were not checked. Street parking.',
  links=[W('United States Post Office (Fort Plain, New York)'),
         L('Wikimedia Commons: US Post Office, Fort Plain (2010 photograph)','https://commons.wikimedia.org/wiki/File:US_Post_Office-Fort_Plain_NY_Apr_10.jpg')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='?',
  apart='fort-plain-village: the district pin covers the whole village; this is one building in it, listed on its own',
  arch='James A. Wetmore', archw='Wikipedia: designed by the Office of the Supervising Architect of the Treasury Department under James A. Wetmore'),

N('getman-farmstead-stone-arabia','Caspar Getman Farmstead','Stone Arabia','mohawk','landmark','standing',42.95961,-74.51260,'site','view','drive','','about 1790',
  'A farm at 1311 Stone Arabia Road with a set of buildings from three centuries: the clapboarded two-storey farmhouse and its ell, two English barns entered from the side, a New World Dutch barn of about 1790, a limestone smokehouse of about 1850 and a chicken coop of about 1920. It was listed on the National Register in 2010.',
  look='The farmhouse and barns along Stone Arabia Road; the Dutch barn, with its wide gable end, is the oldest building. How much can be seen from the road was not checked. Private farm; interior not checked.',
  hook='A farm with a Dutch barn of about 1790 and a stone smokehouse.',
  accn='Private farm; look from Stone Arabia Road and do not go onto the farm.',
  links=[W('Caspar Getman Farmstead'), HP('10000594','Caspar Getman Farmstead')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('peter-ehle-house-nelliston','Peter Ehle House','Nelliston','mohawk','landmark','standing',42.92341,-74.60106,'area','view','drive','','about 1826',
  'A two-storey stone house of about 1826 in the late Federal style, on East Main Street east of Nelliston, with chimneys inside its gable ends. With it go a large barn group (a big frame barn, two carriage houses and a small stone outbuilding) and the remains of a large barn that was partly of stone. It was listed on the National Register in 1980 with other Nelliston houses.',
  look='The stone house, the barns and the ruin of the stone barn. Whether the barn ruin can be seen from the road was not checked. Private; interior not checked.',
  hook='A Federal stone farmhouse with the ruin of its stone barn.',
  accn='Private property on East Main Street east of the village; which house it is along the road was not settled from the aerial, so the pin is on the road near the listed point. Look from the road.',
  links=[W('Peter Ehle House'), HP('80002655','Peter Ehle House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('nelliston-school','Nelliston School','Nelliston','mohawk','civic','standing',42.93560,-74.61310,'site','view','walk','','1869–1971',
  'A square two-storey brick schoolhouse of 1869 with a low gable roof on Stone Arabia Street, which taught Nelliston\'s children until 1971. It was listed on the National Register in 2002, and in 2022 a Montgomery County childcare centre opened in it (Wikipedia).',
  look='The brick school building. Now a childcare centre: look from the street; interior not checked.',
  hook='',
  accn='A childcare centre; see it from Stone Arabia Street and do not go in.',
  links=[W('Nelliston School'), HP('02001645','Nelliston School')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'sanford-clock-tower-amsterdam':'Address point for 37 Prospect Street (ArcGIS geocoder); the Commons photograph is located at 42.940752, -74.187209 looking north by west. The pin check (state leaf-off aerial) shows the long dark-roofed mill block in the ring.',
 'st-anns-episcopal-amsterdam':'Address point for 37 Division Street (ArcGIS geocoder), matching OpenStreetMap\'s Saint Ann\'s Episcopal Church. The pin check shows a building with a cross-shaped roof in the ring beside a parking lot.',
 'gray-jewett-house-amsterdam':'Address point for 80 Florida Avenue (ArcGIS geocoder). The pin check shows a house on a fenced lot in the ring, with small outbuildings behind.',
 'palatine-bridge-village':'OpenStreetMap\'s Mahan Park on East Grand Street, where the district form puts the fountain; an area pin for the village. The freight house\'s Register point fell in the river, and nothing 300 feet long shows by the tracks on the leaf-off aerial, which fits the form\'s word that it was demolished about 1980.',
 'west-hill-school-canajoharie':'OpenStreetMap\'s West Hill School building at 3 Otsego Street. The pin check shows a large building with a dark roof in the ring on the hillside.',
 'canajoharie-post-office':'Address point for 50 West Main Street (ArcGIS geocoder). Wikipedia\'s coordinate (42.90639, -74.56139) is about a kilometre east, off the building. The pin check shows a free-standing building with a dark roof on West Main Street in the ring.',
 'bragdon-lipe-house-canajoharie':'Address point for 17 Otsego Street (ArcGIS geocoder). The pin check shows a square house among trees in the ring.',
 'fort-plain-post-office':'Address point for 41 River Street (ArcGIS geocoder), the address on the door in the Commons photograph. The pin check shows a large square building with lawn round it in the ring.',
 'getman-farmstead-stone-arabia':'Address point for 1311 Stone Arabia Road (ArcGIS geocoder); Wikipedia\'s coordinate is about 480 m north. The pin check shows the farmhouse and its barns in the ring, north of Stone Arabia Road, so the address point was kept.',
 'peter-ehle-house-nelliston':'Wikipedia (National Register) coordinate fell in trees beside the road east of Nelliston, with a house about 50 m north-east and farm buildings near; which is the Ehle house could not be told, so the pin was moved onto the road (pix.py) and set to area.',
 'nelliston-school':'Wikipedia (National Register) coordinate, near the street point for Stone Arabia Street; the pin check shows a square building with a pale roof in the ring, which fits a square two-storey school, but the address was not confirmed, so precision is site.',
}
