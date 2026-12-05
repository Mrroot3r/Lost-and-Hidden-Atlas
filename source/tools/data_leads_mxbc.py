# December 5, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Facts from the linked sources only, read when this batch was written.
from data_b import N
from data_ma import W

BATCH={'key':'leads_mxbc','label':'Leads: Atlanta, Taylors Island, Fort Pierre, Leavenworth','added':'2026-12-05 07:50'}

PLACES=[
N('girls-high-school-atlanta','Girls\' High School (Roosevelt High School), Atlanta','Atlanta','ga','civic','standing',33.73882,-84.36335,'exact','view','walk','','1924–1985',
  'Atlanta\'s public high school for girls began in 1872 in the Neal–Lyon mansion, which General Sherman had used as his headquarters, on the site of today\'s City Hall. This building, paid for by a 1921 bond issue, was built in 1924 and opened in January 1925 with 104 rooms. The school took boys in 1947 and was renamed Roosevelt High School; it closed in 1985, when it merged with Hoke Smith Technical School. The building was turned into apartments in 1986 to 1988.',
  'A three-storey red brick school with terra-cotta trim and an unusual Byzantine-style copper dome, its most striking feature, over a round-arched entrance portico with columns. The 1937 cafeteria and boiler house (a WPA project) and the 1950 gymnasium stand behind it. Interior not checked.',
  '',
  'Private apartments at 745 Rosalia Street SE, in the Grant Park Historic District; an Atlanta landmark building (exterior), designated 1995. Look from the street.',
  [['City of Atlanta: Roosevelt High School (Girls\' High)','https://www.atlantaga.gov/government/departments/city-planning/historic-preservation/property-district-information/roosevelt-high-school-girls-high'],W('Girls High School (Atlanta)')],
  conf='', brick='yes', bcol='red', arch='Edwards and Sayward',
  archw='City of Atlanta landmark page: Edwards & Sayward designed the main building, cafeteria and boiler house; Sayward, Logan & Williams the 1950 gymnasium'),

N('grace-episcopal-church-complex-taylors-island','Grace Episcopal Church, chapel of ease and old schoolhouse, Taylors Island','Taylors Island','md','worship','standing',38.47103,-76.30863,'site','view','drive','','1785–',
  'Three wooden buildings stand together on Taylors Island. Grace Episcopal Church, in the Victorian Gothic style, was built in 1873 for $3,500 to replace the older chapel of ease of Dorchester Parish. The chapel of ease was moved here in 1951 by the Grace Foundation and restored; the Register form dates it to about 1820, while the foundation\'s marker says it was built between 1707 and 1720, so its age is not settled. The small schoolhouse, believed to be the first in Dorchester County and dated 1785 by the marker, was used as a smokehouse, moved here in the 1950s (1955 says the Register summary, 1959 the marker) and restored in 1984.',
  'Three frame buildings on brick piers: the steep-roofed church with a brick chimney on its side, the 20 by 30 foot chapel with sash windows and a balcony said to be built of ship timber, and the hand-hewn schoolhouse. Markers stand by each. The church opens only for occasional services and the foundation\'s yearly spring meeting; interior not checked.',
  '',
  'The church and graveyard have been looked after by the Grace Foundation of Taylors Island since 2009, when the parish handed them over. At 4401 Hooper Neck Road, about a mile past the bridge onto the island; look from the road and the churchyard.',
  [['HMdb: Grace Episcopal Church','https://www.hmdb.org/m.asp?m=114986'],['HMdb: Chapel of Ease','https://www.hmdb.org/m.asp?m=114987'],['HMdb: Old Schoolhouse','https://www.hmdb.org/m.asp?m=115033'],['Maryland Historical Trust: National Register summary','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=544'],['Old Trinity Church: Grace Foundation of Taylors Island','https://oldtrinity.net/grace-foundation-of-taylors-island/'],W("Grace Episcopal Church Complex (Taylor's Island, Maryland)")],
  conf='mixed', brick='?'),

N('stockgrowers-bank-fort-pierre','Stockgrowers Bank Building','Fort Pierre','sd','civic','standing',44.35388,-100.37291,'site','view','walk','','1903',
  'Charles L. Millett opened the Stockgrowers Bank on this corner of Deadwood and Main in 1890, when the Great Sioux Reservation was opened to settlers. In 1903 he, Gaylord Sumner and the rancher James "Scotty" Philip put up the present building, the town\'s only Romanesque Revival building, and the bank was the centre of a chain across western South Dakota until it was wound up in 1923. The entrances were changed in a remodelling in the late 1920s.',
  'A two-storey brick bank on a cut sandstone base with a polygonal corner tower, decorative brickwork, round-arched windows with brick keystones and festoons round the base of the tower roof. The 1977 Register form calls the facing buff brick with darker brick for decoration, but a 2010 photograph shows warm orange-red brick; the main door now has two Doric columns. Interior not checked.',
  '',
  'At 34 East Main, at the corner of Deadwood Street, in the middle of town. Look from the street.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/77001256'],['National Register form','https://npgallery.nps.gov/GetAsset/b52420e9-5bcb-4580-8cf2-ded33dd1a883'],['Fort Pierre Historic Homes and Buildings (driving tour, 2020)','https://historicpierrefortpierre.com/wp-content/uploads/2021/04/Fort-Pierre-Historic-Homes-Buildings.pdf']],
  conf='', brick='yes', bcol='red'),

N('fort-pierre-congregational-church','Fort Pierre Congregational Church (United Church of Christ)','Fort Pierre','sd','worship','standing',44.35361,-100.37472,'site','view','walk','','1908–1909',
  'Built in 1908 and 1909 for about $12,000, the Congregational church is the only High Victorian Gothic building in Fort Pierre. It is built of locally made brick on a foundation of Hot Springs sandstone.',
  'A brick church with a square tower set into the corner of the front, pointed-arch windows with brick detailing above them, and a contrast of brick against the stone base and trim. Wikipedia counts fifteen stained glass windows. Interior not checked.',
  '',
  'At 114 West Main. Service times not checked; look from the street.',
  [W('Fort Pierre Congregational Church'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/77001258'],['Fort Pierre Historic Homes and Buildings (driving tour, 2020)','https://historicpierrefortpierre.com/wp-content/uploads/2021/04/Fort-Pierre-Historic-Homes-Buildings.pdf']],
  conf='', brick='yes', bcol='red', hours='?'),

N('leavenworth-landing-historic-district','Leavenworth Landing Historic District','Leavenworth','ks','civic','standing',39.31827,-94.91097,'site','view','walk','','1857–1887',
  'A single block of commercial buildings on the south side of Delaware Street, a block and a half from the old Missouri River steamboat landing, from the years when Delaware and Cherokee were the town\'s two business streets. The state register form of 1981 says most were probably built between 1857 and 1863, all before 1869 except one of 1886 to 1887, and calls the block the best surviving evidence of the city\'s first business centre. Three of them lost their third storey between 1924 and 1941, and the block was rehabilitated in 1976 and 1977.',
  'Italianate brick commercial fronts at 201 to 221 Delaware, each about 25 feet wide, with cast-iron shopfronts, arched and round window hoods and bracketed metal cornices. The brick walls were painted when the form was written. Interior not checked.',
  '',
  'Private shops and offices on a public street; look from the pavement.',
  [['Kansas Historical Society: register listing','https://www.kansashistory.gov/natreg/natreg_listings/search/county:LV'],['State register form, 1981 (scan)','https://www.kansashistory.gov/resource/national_register/nominationsNRDB/Leavenworth_LeavenworthLandingHistDistSR.pdf']],
  conf='', brick='no', bcol='painted'),
]

PIN_NOTES={
 'girls-high-school-atlanta':'An address lookup for 745 Rosalia Street SE, close to the Wikipedia coordinate; on the aerial it is on the dome of the school.',
 'grace-episcopal-church-complex-taylors-island':'The Register list coordinate for the complex; the three HMdb markers stand within about 20 m of it, and the aerial shows small buildings in a clearing beside Hooper Neck Road.',
 'stockgrowers-bank-fort-pierre':'An address lookup for 34 East Main Avenue; on the aerial it falls in the Main and Deadwood crossing, so it marks the corner and not one building.',
 'fort-pierre-congregational-church':'The Wikipedia coordinate for the church at 114 West Main; on the aerial it falls by the street among trees, and the church itself was not picked out.',
 'leavenworth-landing-historic-district':'An address lookup for 201 Delaware Street, the west end of the block; on the Kansas 2024 aerial it is on a row of buildings south of Delaware.',
}
