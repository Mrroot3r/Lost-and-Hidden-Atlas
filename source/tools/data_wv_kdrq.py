# December 3, 2026: West Virginia, Pendleton County (Franklin and the South Branch valley). West Virginia had 109 places, one
# in Pendleton County's old mill and church country. Ground claimed with tools/choose.py --thinnest (wv).
# Sources read: the National Register records and forms (tools/form.py) for every listing, Wikipedia articles (tools/wiki_raw.py),
# and a web search for hours that found only the Pendleton County Public Library's page. No page of the mills' owners could be
# found, so mill hours are not recorded. No interior was seen by any source opened unless the entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'wv_kdrq','label':'West Virginia: Pendleton County mills, log churches and Franklin','added':'2026-12-03 05:27'}

PLACES=[
N('mccoy-mill-franklin','McCoy Mill','Franklin','wv','industry','standing',38.61009,-79.35156,'area','view','drive','','1845',
  'A grist mill has stood where Thorn Creek meets the South Branch of the Potomac since about the time of the French and Indian War; Wikipedia credits the first to Ulrich Conrad, a Swiss settler. General William McCoy (1768-1835) owned an earlier mill here, and his nephew William McCoy bought the property in 1835 and built the present mill in 1845. It is a 2½-story T-shaped frame building with a late 19th or early 20th century addition, and it made flour and meal into the 1900s. The Register form calls it one of the few mills in the valley still standing in its setting. Listed 1986.',
  'A tall weatherboarded frame mill beside the creek, close to US 220 south of Franklin. Whether the wheel, stones or machinery are still inside was not checked.',
  'A mill site older than the county, rebuilt in 1845 and still on its creek.',
  'Ownership and use were not found; the Register form says it had passed into other hands. Treat it as private and look from US 220 or a public pull-off. No hours found. Parking not checked.',
  [W('McCoy Mill'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86000780']],
  brick='no',bcol='none',builder='William McCoy; James William Byrd',archw='National Register form (1984): architect/builder William McCoy and James William Byrd'),

N('priest-mill-franklin','Priest Mill','Franklin','wv','industry','standing',38.63955,-79.33031,'area','view','drive','','1900–1916',
  'Samuel Priest and his sons leased the "Factory Property" on the South Branch in 1895. A fire destroyed the mill in 1899 and they rebuilt on the same site in 1900, making flooring, moulding and trim for Franklin houses and churches, wagons and carriages, and carding wool. The family began making electricity here in 1911, and in 1913 Paul Priest\'s house became the first in Pendleton County with electric light; a 1916 addition holds the generator. The mill race runs 988 feet from the dam. It is a three-story T-shaped wooden mill; it carded wool until the 1950s and reopened in the 1980s. Listed 2000.',
  'A plain three-story wooden mill with a metal roof and its long mill race (Wikipedia and the Register form). Whether the 1911 power plant equipment survives was not checked.',
  'The wood mill that lit Pendleton County\'s first house.',
  'Private; the Register form named its owners in 1999. Look from the road near the Low-Water Bridge off US 220. No hours or tours found. Parking not checked.',
  [W('Priest Mill'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/00000250']],
  brick='no',bcol='none',builder='Samuel B. Priest',archw='National Register record: architect/builder Priest, Samuel B.'),

N('mccoy-house-franklin','McCoy House','Franklin','wv','civic','standing',38.64139,-79.33111,'exact','view','walk','','1848',
  'William McCoy, a deputy sheriff, justice and legislator, began this Greek Revival brick house in 1848, built mostly with enslaved labor according to the Register form. In 1862 the Union army set up a telegraph office in a second-floor room, and Franklin was a Union headquarters for a time after the Battle of McDowell. It is L-shaped, two to three stories, with a portico of paired Ionic columns on Main Street across from the courthouse. It has been the town office. Listed 1982.',
  'A big brick Greek Revival house with a two-level Ionic portico (Wikipedia). The brick colour was not stated in the sources opened. The interior was not checked.',
  'A telegraph office for the Union army in a Greek Revival house.',
  'A town building on South Main Street (a 2019 marker gives 17 South Main, per a search result). The Pendleton County library, once here, has moved to 256 North Main; its hours are Tuesday to Friday 10 to 5 and Saturday 9 to 3 (library page, as quoted in a search result). Whether the town office lets visitors in was not checked. Street parking not checked.',
  [W('McCoy House (Franklin, West Virginia)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/82004328']],
  brick='?',builder='William McCoy',archw='National Register form: builder/architect William McCoy'),

N('old-propst-church-brandywine','Old Propst Church','Brandywine','wv','worship','standing',38.5982,-79.25663,'area','view','drive','','1769 site; c. 1887 building',
  'The first Lutheran church in Pendleton County. John Michael Propst deeded the land in 1769 to the congregation of the Lutheran Church on the South Fork of the Potomac. Two log churches stood here before the present plain frame building, which was put up about 1887 to plans by the local builder Eugene Keister and used until 1892. The graveyard beside it holds Propst, who died in 1789, and other burials from the late 1700s. Listed 1986.',
  'A simple frame church with two doors in its gable end and a raised goblet-shaped pulpit, the plain old German Lutheran way (Register form). The pews and glass were not described in what was read.',
  'The oldest Lutheran church ground in the county, with a goblet pulpit.',
  'The form named a private owner in 1984; current ownership and any open days were not found. Look from the county road. No hours. Parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86000779']],
  brick='no',bcol='none',arch='Eugene Keister',archw='National Register form: built to the plans and specifications of Eugene Keister'),

N('old-judy-church-petersburg','Old Judy Church','Petersburg','wv','worship','standing',38.86668,-79.2184,'exact','open','drive','','1836–1838',
  'A hewn-log Methodist church, 24 by 28 feet, in a bend of North Mill Creek. The Register form gives its building date as 1836 to 1838 or 1848. It was used until 1910, stood empty until 1936, and was then repaired and rededicated by a Methodist congregation. A rear gallery, called the slave gallery, hangs over the door, and the twelve rustic benches and the pulpit are handmade. Listed 1976.',
  'A small log church, very dark inside because of its few small windows, with a pine ceiling, a rear gallery, a handmade pulpit on a platform and twelve plain benches (Register form).',
  'A hewn-log church with its own gallery, benches and pulpit.',
  'Used by the community for gatherings; a marker stands on US 220 (Wikipedia). Who runs it and when it is open were not found, so no hours are recorded. Parking not checked.',
  [W('Old Judy Church'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76001944']],
  brick='no',bcol='none',hours='?'),

N('circleville-school-wv','Circleville School','Circleville','wv','civic','standing',38.67095,-79.49116,'area','open','drive','','1937–1938',
  'Designed by the West Virginia architect Ernest C. S. Holmboe and built in 1937 and 1938 by the Works Progress Administration on the foundation of a school that burned. Wikipedia says its construction was authorised in May 1937, making it one of the last WPA buildings. It is two stories of hollow tile faced with red brick in the Georgian Revival style, with a two-story pedimented front and Doric pilasters, under a wooden cupola. Listed 1995.',
  'A red brick Georgian school with Doric pilasters and a cupola (Wikipedia). It is now a community centre with a commercial kitchen, a workout room and a few small businesses.',
  'One of the last buildings the WPA put up, now the village\'s community centre.',
  'Used as a community centre (Wikipedia); the managing body and its hours were not found, so none are recorded. Parking not checked.',
  [W('Circleville School'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/95001323']],
  brick='yes',bcol='red',arch='Ernest C. S. Holmboe',builder='Works Progress Administration',archw='National Register record: architect Ernest C.S. Holmboe; Works Progress Administration',hours='?'),

N('boggs-mill-seneca-rocks','Boggs Mill','Seneca Rocks','wv','industry','standing',38.81919,-79.38573,'exact','view','drive','','c. 1820–1966',
  'A water-powered grist mill on the North Fork River, built about 1830 according to Wikipedia; the Register form says it was standing by 1820, when Jacob Carr sold it to John Boggs. A dam upstream fed a race to the mill, where a pipe filled the buckets of a wooden wheel; it shut down when the river ran low. It is a 3½-story braced frame building with weatherboards, a stone foundation and a standing-seam metal roof. It ran until 1966 and was damaged by a flood in 1985. Listed 2004.',
  'A tall gable-fronted mill on a stone base beside the North Fork. What is left of the wheel, race and machinery was not checked.',
  'A river mill that ground grain until 1966.',
  'Ownership and access not found; treat it as private and look from the public road. No hours. Parking not checked.',
  [W('Boggs Mill'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/04000915']],
  brick='no',bcol='none'),

N('franklin-historic-district','Franklin Historic District','Franklin','wv','town','standing',38.64427,-79.33274,'area','view','walk','','1800s–1925',
  'The county seat\'s old centre: 111 contributing buildings, mostly houses, in Queen Anne and American Foursquare styles, with Greek Revival and Italianate shops. Much of the business district was rebuilt after a fire in 1924. Wikipedia names an early 19th-century stuccoed stone farmhouse and barn, five Queen Anne houses from about 1890 to 1900, and the 1924-1925 Pendleton County Court House. The McCoy House stands in it. Listed 1986.',
  'Walk Main Street from the courthouse past the McCoy House and the old shops and houses. The buildings are mostly in use or lived in.',
  'A mountain county seat rebuilt after the 1924 fire.',
  'Town streets and sidewalks; the buildings are private homes, shops and public offices, so look from the street. Street parking not checked.',
  [W('Franklin Historic District (West Virginia)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86000773']],
  brick='?',apart='mccoy-house-franklin: the district is the whole town centre; the house is one separately listed building in it'),

N('pitsenbarger-farm-franklin','Ananias Pitsenbarger Farm','Franklin','wv','landmark','standing',38.57335,-79.32122,'area','ask','drive','','c. 1845',
  'A farm of log, weatherboarded and stone buildings. The 2011 Register form finds it locally significant as a centre of German culture and customs in Pendleton County, as a self-sufficient farm, and for farm buildings showing the pioneer building methods of the county. The record names John Propst and the WPA among its builders and dates it to 1845. Listed 2011.',
  'Log and weatherboard farm buildings on a stone base (Register form); which ones survive today was not checked.',
  'A German farmstead kept almost as it was.',
  'Private land; the form lists private owners. Look from a public road only; ask first. Parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/11000557']],
  brick='no',bcol='none',builder='John Propst; Works Progress Administration',archw='National Register record: builder names Propst, John; WPA'),

N('pendleton-poor-farm-upper-tract','Pendleton County Poor Farm','Upper Tract','wv','inst','standing',38.74976,-79.28724,'exact','view','drive','','c. 1900',
  'The county bought this 281-acre farm in 1882 and 1886 to house its poor. The present house dates from about 1900: a long seven-bay frame building with a hipped roof, American Foursquare in type, large because it held many residents. The form values it for what it shows of county government and social care. Listed 1986.',
  'A long, plain 2½-story frame house with a full-width porch and dormers (Wikipedia and the Register form).',
  'A county home for the poor, still standing on its farm.',
  'The form named a private owner in 1984; look from US 220. No hours. Parking not checked.',
  [W('Pendleton County Poor Farm'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86000775']],
  brick='no',bcol='none'),

N('cunningham-hevener-house-upper-tract','Cunningham-Hevener House','Upper Tract','wv','landmark','standing',38.77801,-79.28438,'exact','view','drive','','c. 1860–1880',
  'A large brick Italian Villa house with projecting gabled pavilions at the front, a low roof with brackets and a wide frieze, and a two-story porch on Ionic columns. The form calls it a plain version of the style and a sign of a prosperous farm family of the South Branch valley. The Register record gives 1880; the form says about 1860. Listed 1985.',
  'Brick walls, brackets and frieze, and a porch with Ionic columns (Register form and Wikipedia). Brick colour not stated.',
  'A brick Italian Villa beside US 220.',
  'Private (the form named an owner in 1984). Look from US 220. Parking not checked.',
  [W('Cunningham-Hevener House'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85001595']],
  brick='?'),

N('bowers-house-sugar-grove','Bowers House','Sugar Grove','wv','landmark','standing',38.51211,-79.30998,'exact','view','drive','','1898',
  'A big 2½-story Queen Anne frame house with two uneven polygonal towers, herringbone siding, projecting gables and bays, and large brackets in contrasting colours. The form calls it an excellent rural Queen Anne house of the South Branch valley. Listed 1985.',
  'Towers, patterned siding and brackets (Wikipedia). Interior not checked.',
  'A Queen Anne house with two towers in a mountain valley.',
  'Private; look from the road. Parking not checked.',
  [W('Bowers House (Sugar Grove, West Virginia)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85001593']],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'mccoy-mill-franklin':'Moved from the National Register point, which fell in trees, to the pale building by the creek on the aerial; the building was not confirmed as the mill.',
 'priest-mill-franklin':'The National Register point, on the South Branch near the dam; the mill building could not be told apart on the aerial, so the pin marks the general spot.',
 'mccoy-house-franklin':'Placed at the National Register point on Main Street, checked against the aerial.',
 'old-propst-church-brandywine':'The National Register point, by the river; the church could not be picked out under the trees on the aerial, so the pin marks the general spot.',
 'old-judy-church-petersburg':'Placed at the National Register point, checked against the aerial.',
 'circleville-school-wv':'The Register and Wikipedia point fell in woods, so the pin is the hamlet of Circleville (OpenStreetMap); the school itself was not located.',
 'boggs-mill-seneca-rocks':'Placed at the National Register point, checked against the aerial.',
 'franklin-historic-district':'Placed on Main Street at the centre of the district.',
 'pitsenbarger-farm-franklin':'The National Register point, which falls in woods on the aerial; the pin marks the general area of the farm.',
 'pendleton-poor-farm-upper-tract':'Placed at the National Register point, checked against the aerial.',
 'cunningham-hevener-house-upper-tract':'Placed at the National Register point, checked against the aerial.',
 'bowers-house-sugar-grove':'Placed at the National Register point, checked against the aerial.',
}
