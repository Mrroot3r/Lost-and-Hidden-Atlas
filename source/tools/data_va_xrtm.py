# December 4, 2026: Virginia, Fauquier County (Virginia had 118 places, the fewest of any state or province nobody else
# held; claimed with tools/choose.py --thinnest). Twelve places from the National Register listings the Atlas lacked:
# houses of the Marshall family and of Warrenton, a farm museum, two historic villages (one a Reconstruction-era Black village).
# Sources read in this session: Wikipedia articles (tools/wiki_raw.py), the National Park Service's Register records and the
# Virginia Department of Historic Resources' register page for Monterosa. Hours for Weston come from web-search results quoting
# the Warrenton Antiquarian Society and the county tourism brochure. Nothing was checked on the ground. Most houses are private.
from data_b import N
from data_ma import W
BATCH={'key':'va_xrtm','label':'Virginia: Fauquier County','added':'2026-12-04 09:27'}

PLACES=[
N('oak-hill-marshall-delaplane','Oak Hill (the Marshall family home)','Delaplane','va','landmark','standing',38.88868,-77.90338,'site','view','drive','','1773–1819',
  'Two houses joined by a passage. The earlier, a Colonial farmhouse, was built in 1773 by Colonel Thomas Marshall, father of Chief Justice John Marshall, who lived there until his marriage in 1783. In 1819 John Marshall built the larger temple-form Classical Revival house next to it for his eldest son Thomas. The Marshalls lost the property after 1864 and it is now a private home and working farm.',
  'The small 1773 farmhouse beside the larger 1819 temple-form house, on a slope facing the Blue Ridge. It is a private residence; nothing of the interior was checked.',
  '',
  'Private home and farm just north of I-66 near the Delaplane exit, next to a winery. Look from public roads only; no visiting hours were found.',
  [W('Oak Hill (Delaplane, Virginia)'),['National Register record 73002013','https://npgallery.nps.gov/AssetDetail/NRIS/73002013']],
  brick='?'),

N('waveland-marshall','Waveland','Marshall','va','landmark','standing',38.83333,-77.86333,'area','view','drive','','c.1835–1859',
  'A Greek Revival plantation house on a farm of 866 acres, built by the physician Dr. James Henry Loughborough between about 1835 and 1839 on land once granted by Lord Fairfax in 1727. He sold his local practice in 1837 and moved to Louisiana in 1844. The house is listed for the architect Edmund George Lind and for work of 1859, and the farm lies in the Carter\'s Run Rural Historic District.',
  'A mansion in the Greek Revival style on a large farm. Private; the interior was not checked.',
  '',
  'Private farm near Marshall. No visiting hours were found; view from public roads only.',
  [W('Waveland (Marshall, Virginia)'),['National Register record 04000888','https://npgallery.nps.gov/AssetDetail/NRIS/04000888']],
  arch='Lind, Edmund George',archw='National Register record: architect Edmund George Lind; years 1835, 1859.',brick='?'),

N('morven-markham','Morven','Markham','va','landmark','standing',38.8725,-77.9975,'site','view','drive','','late 1700s–1850s',
  'A farmhouse built in stages from the late 18th century to the mid-19th: four small gable-roofed Federal-style houses of log, frame and stone set at right angles, so that the whole forms a cross with an open courtyard in the middle. A meat house and a stone summer kitchen of about 1820 also stand.',
  'The cross-shaped group of four joined houses, each built in a different material, with the stone summer kitchen and meat house. Private; interior not checked.',
  '',
  'Private property near Markham. No visiting hours were found; view from public roads only.',
  [W('Morven (Markham, Virginia)'),['National Register record 02000597','https://npgallery.nps.gov/AssetDetail/NRIS/02000597']],
  brick='?'),

N('belle-grove-delaplane','Belle Grove (Delaplane)','Delaplane','va','landmark','standing',38.98083,-77.95389,'area','view','drive','','c.1812',
  'A Federal-style farm: the manor house of about 1812 is a brick and stuccoed-stone house of two and a half storeys, joined by a hyphen to a summer kitchen of about 1850. Around it are a meat house, a barn of about 1830, a family cemetery used from 1826 to 1940, and ruins: a stone spring house and a tenant house.',
  'The manor house and summer kitchen, the old barn and meat house, the cemetery, and the ruined spring house and tenant house. Private; interior not checked.',
  '',
  'Private farm near Delaplane. No visiting hours were found; view from public roads only. Not to be confused with Belle Grove near Middletown.',
  [W('Belle Grove (Delaplane, Virginia)'),['National Register record 06000756','https://npgallery.nps.gov/AssetDetail/NRIS/06000756']],
  brick='some',bcol='mixed'),

N('mount-hope-new-baltimore','Mount Hope','New Baltimore','va','landmark','standing',38.79167,-77.73389,'site','view','drive','cemeteries','1829–early 1900s',
  'A frame farmhouse in the Greek Revival style on a stone foundation, built in four periods from the early 19th to the early 20th century. It has a two-storey hipped-roof porch on square wooden columns. The farm keeps a bank barn, machine shed, smokehouse and spring house of the 19th century, and the Hunton family cemetery.',
  'The two-storey porch and the group of farm buildings, with the family graveyard. Private; interior not checked.',
  '',
  'Private farm near New Baltimore. No visiting hours were found; view from public roads only.',
  [W('Mount Hope (New Baltimore, Virginia)'),['National Register record 05001625','https://npgallery.nps.gov/AssetDetail/NRIS/05001625']],
  brick='no',bcol='none'),

N('weston-farmstead-casanova','Weston Farmstead','Casanova','va','landmark','standing',38.66306,-77.69861,'area','open','drive','','c.1810–1893',
  'A farm that grew from a log house of about 1810 into an L-shaped house, with additions in 1860, 1870 and 1893; the last, with steeply pitched gables and sawn bargeboards, is Carpenter Gothic. The kitchen or wash house, smokehouse, spring house, tool house, blacksmith shop, stable and barn also survive. It is run as a house and farm museum by the Warrenton Antiquarian Society.',
  'The original log core under later frame additions, and a full set of 19th-century farm outbuildings including a blacksmith shop. Interior not checked.',
  'A whole 19th-century farmstead with its blacksmith shop.',
  'Run by the Warrenton Antiquarian Society, Weston Road, Casanova. Tours are by appointment (540-788-9220), with an annual open house; the 2025 one ran 1 to 4 pm in May. Sources disagree on the street number (4447 or 4477) and on admission, so call first.',
  [W('Weston (Casanova, Virginia)'),['Warrenton Antiquarian Society','https://historicwestonva.org'],['National Register record 96001447','https://npgallery.nps.gov/AssetDetail/NRIS/96001447']],
  brick='no',bcol='none',hours='By appointment, 540-788-9220; annual open house'),

N('monterosa-warrenton','Monterosa','Warrenton','va','landmark','standing',38.70762,-77.80035,'site','view','drive','','1847–1848',
  'The Warrenton home of William "Extra Billy" Smith, twice governor of Virginia and a Confederate general, built in 1847–48. It is a stuccoed brick house with a side-passage plan, later altered toward Colonial Revival, with an Italianate brick stable, a brick smokehouse and a small office. Wikipedia says that in the Civil War the house changed hands between the two armies 67 times.',
  'The stuccoed house with its Italianate brick stable, smokehouse and office, at 343 Culpeper Street. Interior not checked.',
  '',
  'Private property in Warrenton. The state register notes that many listed homes are private but visible from the public right-of-way; no visiting hours were found.',
  [W('Monterosa (Warrenton, Virginia)'),['Virginia DHR: Monterosa','https://www.dhr.virginia.gov/historic-registers/156-0020/'],['National Register record 90002193','https://npgallery.nps.gov/AssetDetail/NRIS/90002193']],
  brick='?'),

N('ashleigh-delaplane','Ashleigh','Delaplane','va','landmark','standing',38.9021,-77.9187,'site','view','drive','','1840',
  'A one-storey Greek Revival house of stuccoed stone built in 1840 for Margaret Marshall, granddaughter of John Marshall, on part of the Oak Hill estate; by the account on Wikipedia she designed it and a man named Sutton built it. It has a Greek Doric portico and wings either side. In 1929 Dr. Edmund Horgan renovated it and installed pine paneling taken from the White House in a lower room.',
  'A low stuccoed house with a Greek Doric portico, wings and a boxwood hedge garden. Private; interior not checked.',
  '',
  'Private home near Delaplane. No visiting hours were found; view from public roads only.',
  [W('Ashleigh (Delaplane, Virginia)'),['National Register record 73002012','https://npgallery.nps.gov/AssetDetail/NRIS/73002012']],
  brick='no',bcol='none'),

N('the-oaks-warrenton','The Oaks (Innes Hill)','Warrenton','va','landmark','standing',38.68444,-77.84778,'area','view','drive','','1931–1933',
  'A Classical Revival house built in 1931–33, notable for a two-storey portico with four fluted Tower of the Winds columns. The grounds were the scene in September 1881 of one of the last four duels fought in Virginia before dueling was outlawed in 1882. The farm keeps a windmill and many outbuildings of 1928 to 1945, and an Italianate brick stable of about 1847.',
  'The Tower of the Winds portico, the old brick stable, the windmill and the duel site on the grounds. Private; interior not checked.',
  '',
  'Private farm near Warrenton. No visiting hours were found; view from public roads only.',
  [W('The Oaks (Warrenton, Virginia)'),['National Register record 02000585','https://npgallery.nps.gov/AssetDetail/NRIS/02000585']],
  brick='?'),

N('hopefield-warrenton','Hopefield','Warrenton','va','landmark','standing',38.75278,-77.78778,'area','view','drive','','c.1855–1924',
  'A late Federal house of about 1855, also called Brick House Place and Chestnut Grove, remodelled in 1924 into an unusual asymmetrical Colonial Revival form. The farm keeps a brick summer kitchen, a stone-walled well, an icehouse with an iron door, a crib barn, a pump house inside a stone ha-ha wall, and a house ruin of about 1890 on Cedar Run.',
  'The icehouse with its iron door, the ha-ha wall and the ruined house by Cedar Run, besides the main house. Private; interior not checked.',
  '',
  'Private property near Warrenton. No visiting hours were found; view from public roads only.',
  [W('Hopefield (Warrenton, Virginia)'),['National Register record 09000120','https://npgallery.nps.gov/AssetDetail/NRIS/09000120']],
  brick='?'),

N('morgantown-historic-district','Morgantown Historic District','Marshall','va','town','ruins',38.84028,-77.87639,'area','view','drive','','1891–1902',
  'A small rural village founded by Black families after the Civil War. Seven buildings and two sites remain: four dwellings, Mount Nebo Baptist Church of 1902, an abandoned school of about 1891, a meat house, the ruins of an outbuilding and a cemetery.',
  'The 1902 church, the abandoned school, the cemetery and the outbuilding ruins. The pin marks the district\'s middle only.',
  '',
  'Houses are private, and the owner of the church, school and cemetery was not found; treat all as view-only from public roads and ask before going on any land.',
  [W('Morgantown Historic District (Marshall, Virginia)'),['National Register record 04000045','https://npgallery.nps.gov/AssetDetail/NRIS/04000045']],
  brick='?'),

N('marshall-historic-district','Marshall Historic District','Marshall','va','town','standing',38.86639,-77.85472,'area','view','drive','','c.1771–1950s',
  'The old village of Marshall: 314 buildings from the late 1700s to the mid-20th century. Wikipedia names a building of about 1771, the hosteller\'s house of Rector\'s Ordinary (c.1800), a store that served as a Confederate post office (c.1805), the Gothic Revival Trinity Episcopal Church (1849), and the Marshall Ford Company building (1916), said to be the oldest purpose-built Ford dealership in the United States still working as one.',
  'Walk the main streets for the early buildings, the 1849 church and the 1916 dealership. Interiors were not checked.',
  '',
  'A working village; walk the public streets and look from them. Individual buildings are private or businesses with their own hours, which were not checked.',
  [W('Marshall Historic District (Marshall, Virginia)'),['National Register record 07000191','https://npgallery.nps.gov/AssetDetail/NRIS/07000191']],
  brick='?'),
]
PIN_NOTES={
'oak-hill-marshall-delaplane':'Wikipedia gives the coordinate; not moved after looking at the aerial.',
'waveland-marshall':'The coordinate comes from Wikipedia and falls near the farm on the aerial, not on a visible building; the pin marks the vicinity only.',
'morven-markham':'Wikipedia gives the coordinate for the house.',
'belle-grove-delaplane':'The coordinate comes from Wikipedia and falls near the farm on the aerial, not on a visible building; the pin marks the vicinity only.',
'mount-hope-new-baltimore':'Wikipedia gives the coordinate for the house.',
'weston-farmstead-casanova':'The coordinate comes from Wikipedia and falls near the farm on the aerial, not on a visible building; the pin marks the vicinity only.',
'monterosa-warrenton':'Wikipedia gives the coordinate; the house is on Culpeper Street.',
'ashleigh-delaplane':'Wikipedia gives the coordinate for the house.',
'the-oaks-warrenton':'The coordinate comes from Wikipedia and falls near the farm on the aerial, not on a visible building; the pin marks the vicinity only.',
'hopefield-warrenton':'The coordinate comes from Wikipedia and falls near the farm on the aerial, not on a visible building; the pin marks the vicinity only.',
'morgantown-historic-district':'Wikipedia gives a point in the village; the pin marks the district only.',
'marshall-historic-district':'The pin is in the middle of the village.',
}
