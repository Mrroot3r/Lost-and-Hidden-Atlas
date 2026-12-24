# December 24, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: Power Plant and Dam No. 5 on the Potomac (West Virginia and Maryland); the old Claverack
# Free Library building, Claverack, New York; the Mahoney House, Tonkawa, Oklahoma; the Zurhorst House, Fairhope, Alabama.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_sjfw','label':'Leads settled: Potomac Dam No. 5, a Claverack library, a Tonkawa house and a Fairhope concrete-block house','added':'2026-12-24 07:53'}

PLACES=[
N('power-plant-dam-no-5-potomac','Power Plant and Dam No. 5 (Honeywood Dam)','Hedgesville','wv','canal','standing',39.60643,-77.92266,'site','public','walk','','1835; 1857–1870; about 1900',
  "The Chesapeake and Ohio Canal Company first dammed the Potomac here in 1835 with a crib dam of wood, to hold back water for the canal, Wikipedia says. Stonewall Jackson's Confederates tried twice in December 1861 to break it and cut off the coal boats to Washington, and failed. The National Park Service says the stone dam and its Maryland abutment were built between 1857 and 1870 to replace the crib dam; the abutment, of mortared limestone blocks, also held a guard lock that let boats pass between the slackwater above the dam and the canal. On the West Virginia bank a two-storey brick power plant went up about 1900 as the Honeywood paper mill, on the site of a mill begun with the dam in 1835 that burned twice, the second time in the Civil War. The plant still makes electricity. Dam and plant were listed on the National Register in 1980.",
  look="The long spillway across the river, the stone abutment and guard lock on the Maryland side by the towpath, and the brick power house on the far, West Virginia bank. The Park Service has been repairing the Maryland abutment since April 2024 (riprap, new masonry, a seepage system), with the work expected to run through the winter of 2026 to 2027.",
  hook='Stonewall Jackson twice tried to break this dam and failed.',
  accn="The Maryland side is in Chesapeake and Ohio Canal National Historical Park, near towpath mile 106.8 off Dam No. 5 Road, Clear Spring. While the abutment is repaired the Park Service has closed the Dam No. 5 parking lot and the towpath between miles 106 and 106.8, with a signed detour along Dam No. 5 Road and a wooden stair; it names Four Locks (mile 108.8) and Williamsport (mile 99.7) as the nearest open lots. Check the park's page before going. The power plant on the West Virginia bank is a working plant of FirstEnergy, seen across the river.",
  links=[W('Power Plant and Dam No. 5 (Potomac River)'),L('National Park Service: Potomac Dam No. 5, left abutment repairs','https://www.nps.gov/choh/planyourvisit/potomac-dam-5.htm'),L('C&O Canal Trust: Dam 5 parking','https://www.canaltrust.org/pyv/dam-5-parking/')],
  th=[39.60719,-77.92145],thn='Dam No. 5 parking lot, Dam No. 5 Road (closed during the repairs)',
  brick='some'),

N('old-claverack-free-library','Old Claverack Free Library building','Claverack','midh','library','standing',42.22277,-73.73549,'site','view','drive','','1932; wing 1951',
  "The Claverack Free Library, incorporated in 1891, rented rooms in houses nearby until this little wood-frame building with a Palladian window went up on the corner of Routes 9H and 23B, the library's own history says. The Hudson architect Lucius Moore adapted the design from models the State Education Department recommended; it was finished late in 1932, and a wing was added on the west end in 1951. It was listed on the National Register in 1998. In October 2019 the library moved next door into the renovated A. B. Shaw firehouse, and the old building was offered to lease or buy; the library says its board is exploring options for it.",
  look="A small frame building. When it was offered in 2019 the library described the main reading room inside: the Palladian window, a fireplace, built-in shelves and a barrel ceiling. Interior not seen; what has become of the building since then not checked.",
  hook='A one-room village library of 1932, Palladian window and all.',
  accn="Seen from State Route 23B at 629 Route 23B, next to the present library at 9 Route 9H, where there is parking during its hours. The old building was offered to lease or sell in 2019 and is not open; look from the road.",
  links=[L('Claverack Free Library: our history','https://claveracklibrary.org/about-us/about-the-library/'),W('Claverack Free Library'),L('98.5 The Cat: the old library offered for sale (2019)','https://985thecat.iheart.com/content/2019-08-14-want-to-buy-a-library-one-for-sale-in-claverack')],
  brick='no',bcol='none',arch='Lucius Moore',archw='Claverack Free Library, our history: "Hudson architect Lucius Moore adapted the library\'s design"'),

N('mahoney-house-tonkawa','Mahoney House and Garage','Tonkawa','ok','house','standing',36.68137,-97.30947,'site','view','drive','','1928',
  "A brick house of 1928 just north of downtown Tonkawa, listed on the National Register in 1984 for its architecture (the record files it as Italianate; it names no architect). The nomination describes a two-storey square house with a cross-hipped roof, two inside chimneys built like small bell towers capped in red tile, an arcaded front porch of paired arches on columns with low-relief carving, a porte-cochere with brick battlements on the north side, and arched windows in the Palladian manner all round. A detached double garage behind it is built of the same materials. In 1984 the form judged it excellent and unaltered.",
  look="The front porch's arches and carved columns, the tile-capped chimneys and the carriage porch on the north side. A photograph of 2013 on Wikimedia Commons shows it standing, of tan brick with white arches.",
  hook='Chimneys built like little bell towers, on a 1928 house in Tonkawa.',
  accn="A private home at 302 North Main Street. Look from the street; do not go onto the grounds.",
  links=[L('National Register record: Mahoney House and Garage','https://npgallery.nps.gov/AssetDetail/NRIS/84003074'),L('National Register nomination form (1984)','https://npgallery.nps.gov/GetAsset/da4f88e2-ca9c-4e27-88e8-607075102ce3')],
  brick='no',bcol='buff'),

N('zurhorst-house-fairhope','Zurhorst House (Zurhorst-Maumenee House)','Fairhope','al','house','standing',30.51877,-87.90613,'site','view','walk','','1906',
  "John Zurhorst, a German immigrant from St. Louis and a believer in Henry George's single tax, followed the Fairhope single-tax colony through its newspaper, visited, and in November 1905 applied for lots on Fels Avenue. The house was built for him by Charles E. Littlefield, an artist and architect from Pennsylvania who specialised in concrete block, and was finished by April 1906. That September a hurricane tore off its flat, balustraded roof and soaked the furniture, and a high hipped roof replaced it; the balusters were thrown into an artesian well on the lot, the 1988 nomination says. It calls the house the finest example of concrete-block building in Baldwin County. It was listed on the National Register in 1988.",
  look="Moulded concrete block worked like stone: latticework in the foundation, a water table, quoins, heavy window and door surrounds, a band at lintel height and a toothed cornice with a Greek key below, all under the hipped roof put on after the 1906 hurricane. The house sits a few feet above the sidewalk on a small rise. Photographs of 2012 on Wikimedia Commons show it standing, painted white, behind a low wall.",
  hook="A single-taxer's house of ornamental concrete block, unroofed by a hurricane in its first year.",
  accn="A private home at the corner of Fels Avenue and Summit Street, a short walk from downtown Fairhope. Look from the sidewalk.",
  links=[L('National Register record: Zurhorst House','https://npgallery.nps.gov/AssetDetail/NRIS/88001006'),L('National Register nomination form (1988)','https://npgallery.nps.gov/GetAsset/31a19b2d-32da-4128-8e98-9505cfabfaa9')],
  brick='no',bcol='none',arch='Charles E. Littlefield',archw='National Register form (1988): "Architect/Builder: Charles E. Littlefield"; "constructed by Charles E. Littlefield, an artist and architect from Pennsylvania"'),
]

PIN_NOTES={
 'power-plant-dam-no-5-potomac':"Moved from Wikipedia's coordinate, which fell in the river above the dam, onto the dam crest seen on the satellite picture; the power plant is on the West Virginia end of the dam, and the parking point is the Dam No. 5 lot OpenStreetMap maps on the Maryland side.",
 'old-claverack-free-library':"Address lookup of 629 State Route 23B.",
 'mahoney-house-tonkawa':"Address lookup of 302 North Main Street.",
 'zurhorst-house-fairhope':"Address lookup of 200 Fels Avenue.",
}
