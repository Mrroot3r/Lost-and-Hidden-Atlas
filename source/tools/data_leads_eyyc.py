# December 6, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Sources opened: the National Register records and forms for Sengelmann Hall (09000451, the Texas Historical Commission's
# copy), the Madison Hotel and the Kennedy Building at West Yellowstone (83001067, 83001065), the Excelsior Flour Mill at
# Yankton (76001757, record only) and the Chapel Street Commercial Historic District at New Haven (84001123); Arizona State
# Parks' history, lodge, tour and facility pages for Tonto Natural Bridge; the City of San Diego's digital archives and
# Wikipedia's list of Gaslamp Quarter historic buildings; Historic Montana and the Madison Hotel's own site; South Dakota
# Magazine; the New Haven Independent; Wikipedia and imtl.org on the Bell Telephone Building in Montreal; the National Trust.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_eyyc','label':'Leads settled: Schulenburg, Tonto Natural Bridge, San Diego, West Yellowstone, Yankton, Montreal, New Haven','added':'2026-12-06 19:51'}

PLACES=[
N('sengelmann-hall-schulenburg','Sengelmann Hall and City Meat Market','Schulenburg','tx','civic','standing',29.68007,-96.90591,'exact','view','walk','','1894',
  "A two-storey brick hall the Sengelmann family put up on North Main Street in 1894, after a fire of 1893 had taken most of the block, with a saloon and shop rooms below and a dance hall upstairs. The Register form says a builder remembered only as Bohlmann may have designed it. The one-storey City Meat Market next door, also of brick, was a saloon and then a butcher's until the market moved out in 1975. The artist Dana Harper bought the hall in 1999 and restored it as a dance hall, finished in 2009 (National Trust).",
  look="The front is a showpiece of brickwork: red brick with buff accents in at least nine patterns of corbels, a carved limestone tablet reading SENGELMANN BROS. in the raised centre, four limestone finials, cast-iron pilasters at street level and coloured leaded glass in every arched upper window. The Register form says the upstairs dance floor of quarter-sawn pine, the raised seating platforms, the wainscot and the beaded ceiling survive; a date of 1894 at the foot of a pilaster was partly chiselled away in the 1970s.",
  hook="An 1894 Texas dance hall with its original pine floor and every pane of its coloured glass.",
  accn="Privately owned. Look from North Main Street, across from the railroad tracks; street parking. It was restored as a dance hall and event place, but whether and when it opens now was not checked: no page of the owner's could be found.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/09000451'),L('National Register nomination form (Texas Historical Commission)','https://atlas.thc.texas.gov/NR/pdfs/09000451/09000451.pdf'),L('National Trust: Restored dance hall brings the two-step back (2017)','https://savingplaces.org/stories/restored-dance-hall-two-step-small-texas-town')],
  conf='', th=None, thn=None, hours='?', brick='yes', bcol='red',
  stone='SENGELMANN BROS.', stonew='The National Register form: an arch-topped limestone slab in the parapet bearing the carved name "SENGELMANN BROS."'),

N('goodfellow-lodge-tonto-natural-bridge','Goodfellow Lodge (Tonto Natural Bridge Lodge)','Payson','az','hotel','standing',34.32233,-111.45374,'site','open','drive','','1925–1926',
  "A three-storey cabin-style lodge in Pine Canyon above Tonto Natural Bridge, which Arizona State Parks calls the largest travertine bridge in the world. The Goodfellow family, kin of the prospector David Gowan who found the bridge, built guest cabins and then this ten-room lodge with running water in 1925 and 1926; a relative dug the spring-fed swimming pool in 1928. The lodge was put to rights in 1987 and nominated to the National Register, and the bridge became a state park in 1990.",
  look="The lodge keeps much of its 1920s look, with ten furnished bedrooms and a basement suite (Arizona State Parks). It is not let for overnight stays at present, but rangers or volunteers lead a half-hour walk through it.",
  hook="A 1920s family lodge at the top of the world's largest travertine bridge.",
  accn="Tonto Natural Bridge State Park, run by Arizona State Parks, off AZ 87 north of Payson. Entrance fee (the park's page gives $10 for adults, $5 for ages 7 to 13). Dogs are allowed on the paved path and viewpoints only. Some trails below the bridge were shut for flood damage when this was written: check the park's page before going.",
  links=[L('Arizona State Parks: Tonto Natural Bridge park history','https://azstateparks.com/tonto/explore/park-history'),L('Arizona State Parks: Goodfellow Lodge','https://azstateparks.com/tonto/the-lodge/goodfellow-lodge'),L('Arizona State Parks: tours of Goodfellow Lodge','https://azstateparks.com/tonto/events/tours-of-goodfellow-lodge-at-tonto-natural-bridge'),L('Arizona State Parks: facility information and hours','https://azstateparks.com/tonto/explore/facility-information')],
  conf='', th=None, thn=None, brick='?',
  hours='Park daily 9 a.m. to 5 p.m., last entry 4 p.m., closed Christmas; lodge tours Tuesdays 11:45 a.m.'),

N('old-city-hall-san-diego','Old City Hall (Commercial Bank Building)','San Diego','ca','civic','standing',32.712457,-117.160282,'exact','view','walk','','1874',
  "Built in 1874 at Fifth Avenue and G Street as a two-storey brick building, which housed the Commercial Bank of San Diego. Two more storeys were added in 1887, and the public library moved into the third floor. The city bought it from Ralph Granger in 1891 and kept its offices there for 35 years: police on the ground floor, offices on the second and third, and the council chamber on the fourth (City of San Diego archives).",
  look="A four-storey Italianate front at 664 Fifth Avenue, painted pale grey in recent photographs, with rows of arched windows between pilasters and a bracketed cornice, in the Gaslamp Quarter, listed as building 46 of the district's historic buildings. Interior and present use not checked.",
  accn="Who owns it now was not checked. Look from Fifth Avenue; metered street parking and garages nearby.",
  links=[L('City of San Diego archives: Old City Hall with flags, 1912','https://sandiego.gov/digital-archives-photos/old-city-hall-flags-and-bunting-664-fifth-avenue-g'),L('City of San Diego archives: Old City Hall, 1980','https://sandiego.gov/digital-archives-photos/1980-photo-old-city-hall-building-664-fifth-g'),W('List of Gaslamp Quarter historic buildings')],
  conf='', th=None, thn=None, hours='', brick='no', bcol='painted'),

N('madison-hotel-west-yellowstone','Madison Hotel and Cafe','West Yellowstone','mt','hotel','standing',44.65941,-111.10170,'exact','open','walk','','1912',
  "A two-storey log hotel across the street from the Union Pacific depot, the only hotel left from West Yellowstone's first years of tourism. Jess Pierman had a Forest Service permit for a hotel here from 1910 and kept guests in a large tent until the present building went up in the fall of 1912; his cook Doll Bartlett and her husband bought the business soon after. Fourteen rooms were added in 1921, and Historic Montana says President Harding stayed in 1923.",
  look="Logs with saddle-notched corners and neatly trimmed ends, a front dormer and paired windows framed in log. Historic Montana and the Register form say the log columns and beams, wood floors, light fixtures, stone fireplace and many room furnishings are original; a second-floor porch is gone and a block addition of about 1970 stands behind.",
  hook="The last of West Yellowstone's first hotels, still taking guests in its 1912 logs.",
  accn="Privately owned and run as a hotel, hostel and gift shop (the hotel's own site). Opening season and times were not on the pages read. Street parking on Yellowstone Avenue.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83001067'),L('National Register form (Montana inventory)','https://npgallery.nps.gov/GetAsset/57ffeaa9-eeb9-47ec-bafd-49d63ac6b355'),L('Historic Montana: Madison Hotel and Cafe','https://historicmt.org/items/show/612'),L('The Historic Madison Hotel','https://www.madisonhotelmotel.com/')],
  conf='', th=None, thn=None, hours='?', brick='no', bcol='none', builder='Jess Pierman', archw='The National Register form names Jess Pierman as builder and original owner; Historic Montana says he built the hotel'),

N('kennedy-building-west-yellowstone','Kennedy Building','West Yellowstone','mt','civic','standing',44.65891,-111.10114,'exact','view','walk','','1911',
  "A log building of 1911 on West Yellowstone's first main street, put up as a dance hall for tourists, railroad men and townspeople. The Register form says it held a summer restaurant from 1913 to 1916, stood empty for some years, served as a basketball court in 1919, and became the Eagle family's curio shop when they took it over in 1933.",
  look="A heavy rustic front: log columns two feet thick hold up a gabled roof that reaches out over the sidewalk, with half-log siding laid as decoration. The form says the shop windows were replaced with aluminium and plate glass, and that inside are beadboard walls and a pressed-metal ceiling, opening into the buildings on either side.",
  accn="Privately owned shop building at 127 Yellowstone Avenue. Look from the street; whether and when it is open was not checked.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83001065'),L('National Register form (Montana inventory)','https://npgallery.nps.gov/GetAsset/8011681b-bcb9-46a6-90fc-3cfbd98fedd3')],
  conf='', th=None, thn=None, hours='', brick='no', bcol='none'),

N('excelsior-flour-mill-yankton','Excelsior Flour Mill (Old Mill)','Yankton','sd','industry','standing',42.86773,-97.39015,'site','view','walk','','1872',
  "Two brick and stone buildings put up in 1872 as a flour mill near the Missouri River in downtown Yankton. South Dakota Magazine says its flour went by the sack to prairie towns, forts, reservations and the Black Hills gold camps, and that the mill later became part of the Gurney Seed and Nursery complex. The National Register lists it with the dates 1872 and 1923 and names William Gabriel Bordeno.",
  look="Two tall mill buildings with low hipped roofs on the east side of Capital Street between Second and Levee Streets: one of red brick, one with pale walls and a datestone reading 1872, joined by a darker brick section (photographs on Wikimedia Commons). In 2011 South Dakota Magazine said they had been taken over by a local businessman and that the Old Mill had opened as a tavern on Friday nights; whether it is open now, and what survives inside, was not checked.",
  accn="Privately owned. Look from Capital Street; street parking downtown.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76001757'),L('South Dakota Magazine: Oldest beer joint in South Dakota (2011)','https://www.southdakotamagazine.com/oldest-beer-joint-in-south-dakota')],
  conf='', th=None, thn=None, hours='', brick='some', bcol='mixed', stone='1872', stonew='A datestone in the wall of the pale building, shown in a photograph on Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Excelsior_Flour_Mill_(Yankton_SD)_date_1.JPG', arch='William Gabriel Bordeno', archw='The National Register record lists William Gabriel Bordeno under architects'),

N('bell-telephone-building-montreal','Bell Telephone Building (Beaver Hall Hill)','Montreal','qc','civic','standing',45.50227,-73.5645,'site','view','walk','','1927–1929',
  "A neoclassical office tower of 22 floors and 96 metres on Beaver Hall Hill, built on a steel frame between 1927 and 1929 as the head office of the Bell Telephone Company of Canada. It was renovated in 1980 and is still offices (Wikipedia).",
  look="The tower at 1050 Côte du Beaver Hall, best seen from the slope of Beaver Hall Hill. Imtl.org dates a 15-storey annex beside it to 1931. Interior not checked.",
  accn="An office building. Look from Côte du Beaver Hall; Square-Victoria–OACI metro station is a short walk.",
  links=[W('Bell Telephone Building (Montreal)'),L('Imtl.org: Édifice Bell, Beaver Hall','https://imtl.org/montreal/building/Edifice-Bell-beaver-Hall.php')],
  conf='', th=None, thn=None, hours='', brick='?'),

N('hotel-duncan-new-haven','Hotel Duncan (Hotel Majestic)','New Haven','ctsw','hotel','standing',41.30891,-72.93246,'exact','open','walk','','1894',
  "A six-storey Romanesque block on Chapel Street built in 1894 as the Hotel Majestic, one of the first private dormitories for Yale students, to designs by Foote and Townsend (National Register district form). As the Hotel Duncan it was for many years a hotel and rooming house; AJ Capital Partners bought it in 2017 and reopened it in October 2019 as the Graduate New Haven, a 72-room hotel.",
  look="Polychrome brick with rounded and angled bays either side of a canopied central entrance; the New Haven Independent says the neon marquee was kept. Inside, the lobby keeps its checkered tile floor, pressed-tin ceiling, wood panelling and a century-old elevator.",
  hook="An 1894 Yale dormitory hotel that kept its hand-run elevator.",
  accn="A working hotel at 1151 Chapel Street, in the Chapel Street Historic District, a block from Yale's art galleries. Street parking and city garages nearby.",
  links=[L('National Register form: Chapel Street Commercial Historic District','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84001123_text'),L('New Haven Independent: Duncan rebuilders vow to preserve history (2017)','https://www.newhavenindependent.org/article/new_duncan_hotel_owners_'),L('New Haven Independent: Duncan reborn as Graduate New Haven (2019)','https://www.newhavenindependent.org/article/hotel_duncan_graduate')],
  conf='', th=None, thn=None, hours='?', brick='?', arch='Foote and Townsend', archw='National Register form for the Chapel Street Commercial Historic District: "apartment block designed by Foote & Townsend"'),
]

PIN_NOTES={
'sengelmann-hall-schulenburg':'Address lookup for 527 North Main Street; on the aerial the pin is on a two-storey commercial block facing Main Street, across from the railroad.',
'goodfellow-lodge-tonto-natural-bridge':'Coordinate from an earlier note on the National Register listing; on the aerial the pin is on a large building beside the lower parking loop of the park, which was not otherwise confirmed to be the lodge, so the pin marks the site.',
'old-city-hall-san-diego':"Wikipedia's coordinate for building 46 in its list of Gaslamp Quarter historic buildings; on the aerial it is on the corner building at Fifth Avenue and G Street.",
'madison-hotel-west-yellowstone':'Address lookup for 139 Yellowstone Avenue; on the aerial it is on a building in the block across from the old depot grounds.',
'kennedy-building-west-yellowstone':'Address lookup for 127 Yellowstone Avenue; on the aerial it is on a building fronting the street.',
'excelsior-flour-mill-yankton':'The National Register list coordinate for Second and Capital Streets; on the aerial it is on a group of old buildings by the tracks, and which of them are the mill was not confirmed, so the pin marks the site.',
'bell-telephone-building-montreal':"Wikipedia's coordinate for the building; from above the towers of the block cannot be told apart, so the pin marks the site.",
'hotel-duncan-new-haven':'Address lookup for 1151 Chapel Street; on the aerial it is on a block on the north side of Chapel Street.',
}
