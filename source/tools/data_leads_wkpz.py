# Leads settled from the queue (tools/leadq.py), December 12, 2026: the places that stood up.
# Sources read: National Register records and forms, Wikipedia, HMdb, Tennessee State Parks,
# Broken Sidewalk, the Ursuline Sisters of Louisville.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wkpz','label':'Leads: Newsom\'s Mill, the Ursuline chapel in Louisville, two Magdalena houses and a Selkirk brick house','added':'2026-12-12 18:50'}

def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('newsoms-mill-nashville','Newsom\'s Mill','Nashville','tn','industry','ruins',36.08046,-86.99624,'exact','public','walk','','1862',
  'Joseph Morton Newsom built this gristmill on the Big Harpeth River in 1862, of limestone from his family\'s quarry about a mile to the south. An earlier mill built by his father William Newsom a little upstream had been destroyed by a flood in 1808. The roof burned about 1960, and the family\'s 1858 stone house nearby, Harpeth Heights, was demolished in the early 1960s when Interstate 40 was built. The mill ruin was listed on the National Register in 1976 and is now a site of Harpeth River State Park.',
  look='The roofless limestone shell of the mill by the river, with the end of the dam beside it. The historical marker at the site says the blocks, up to 5 feet long and 32 inches thick, were laid without mortar, and that the stone cutters\' Roman numerals can still be seen on them. A blogger in 2010 described signs inside explaining the remnant machinery. The side-shot water wheel is believed to lie buried in the sediment inside the mill.',
  hook='A dry-laid limestone mill of 1862, numbered block by block by its masons.',
  accn='Newsom\'s Mill is one of the sites of Harpeth River State Park (Tennessee State Parks), at 8729 Newsom Station Road, Nashville; the park lists it among its attractions. There is a small parking lot on Newsom Station Road about 100 m south of the mill. Hours not checked: the park\'s page gives none for this site.',
  links=[['Tennessee State Parks: Harpeth River State Park','https://tnstateparks.com/parks/harpeth-river'],['HMdb: Newsom\'s Mill State Historic Area marker','https://www.hmdb.org/m.asp?m=198971'],NR('76001771','Newsom\'s Mill'),W('Harpeth River State Park'),['SeeMidTN: Newsom\'s Mill (2010)','https://seemidtn.blogspot.com/2010/01/newsoms-mill.html?m=1']],
  conf='', th=[36.07947,-86.99601], thn='Parking lot, Newsom Station Road', brick='no', bcol='none', hours='',
  arch='Joseph Morton Newsom', archw='The National Register record names Newsom, Joseph Morton; the marker says he built the mill in 1862'),

N('ursuline-academy-convent-louisville','Ursuline Academy and Convent (The Cloister) and its chapel','Louisville','ky','worship','standing',38.24676,-85.73901,'site','view','walk','','1867–1901',
  'The Ursuline Sisters came from Straubing in Bavaria to Louisville in 1858 and opened their academy for girls here, on East Chestnut Street, in 1859; their first convent, begun in 1859, was razed in 1899. The chapel on the corner of Chestnut and Shelby was built in 1867 and 1868 to the design of John Bast of Cincinnati, and the three-story brick convent and academy beside it in 1900 and 1901 to the design of Cornelius A. Curtin. The academy\'s last class graduated in 1972, the buildings were sold to a developer in 1976 and became the Cloister apartments, and the complex was listed on the National Register in 1978. The chapel was damaged by fire in the late 1980s and by a wind storm in 2008; in 2017 Broken Sidewalk reported it long abandoned and bought by a developer who planned to restore it as offices.',
  look='The chapel is dark red brick with limestone trim in the Romanesque Revival manner, with a stained-glass rose window over the entry and an octagonal spire; the 1977 nomination also describes original wall paintings of 1868 by Johann Schmitt inside, but in 2017 the restoration architect said much of the interior detail had been lost. East of it the plain brick convent of 1900 to 1901 stands behind a brick wall with an arched gateway and iron gates, and beyond that an Italianate brick house with carved stone window hoods. Whether the chapel\'s restoration went ahead was not checked. Interior not open to the public, as far as anything read says.',
  hook='A Bavarian nuns\' chapel of 1868, painted inside, left empty for decades.',
  accn='Private: the convent buildings are apartments and the chapel belonged to a private developer in 2017. Look from the sidewalks of East Chestnut and South Shelby Streets in Phoenix Hill. Street parking; not checked.',
  links=[NR('78001369','Ursuline Academy and Convent'),['National Register nomination form (1977)','https://npgallery.nps.gov/GetAsset/ba57d966-655e-48b3-b848-c43c9efa2fc8'],['Broken Sidewalk: the Ursuline chapel (2017)','https://brokensidewalk.com/?p=22671'],['Ursuline Sisters of Louisville: Ursuline Academy','https://ursulinesisterslouisville.org/ursuline-academy-louisville/'],['Kentucky Historical Society: Ursuline Sisters & Academy marker','https://history.ky.gov/markers/ursuline-sisters-academy']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='John Bast; Cornelius A. Curtin', archw='The 1977 National Register nomination: the chapel designed by John Bast of Cincinnati, the convent and academy of 1900 to 1901 by Cornelius A. Curtin of Louisville'),

N('aragon-house-magdalena-nm','Aragon House, Magdalena','Magdalena','nm','landmark','standing',34.115273,-107.245529,'site','view','walk','','c. 1915',
  'A one-and-a-half-story house of stucco-covered adobe on a stone foundation at the northwest corner of Second and Oak Streets. It first appears on the Sanborn map of 1919, so the National Register form dates it to about 1915, Magdalena\'s wealthiest years; the owner in 1982 said it had cost $3,000 to build. It was listed on the National Register in 1982.',
  look='A cross-gabled roof with a bell-cast front gable and fishscale shingles, a front veranda with round posts and a spindle balustrade, two front doors with classical mouldings and transoms, and front windows whose upper sashes have elaborate stained glass. In 1982 the form called it in good condition with most of its original features; its condition today was not checked. Interior not checked.',
  hook='',
  accn='A private house: look from Second and Oak Streets. Street parking.',
  links=[NR('82003327','Aragon House'),W('Aragon House (Magdalena, New Mexico)')],
  conf='', th=None, thn=None, brick='no', hours=''),

N('hilton-house-magdalena-nm','Hilton House, Magdalena','Magdalena','nm','landmark','standing',34.12019,-107.233054,'exact','view','drive','','c. 1900–1902',
  'A one-and-a-half-story brick house on a terraced hill at the east edge of Magdalena, above U.S. 60, which the National Register form of 1982 calls one of the finest and most prominent houses in the town. The form dates it to about 1900 and Wikipedia to about 1902; local sources told the form it was built by someone named Phillips, and among later owners was the Hilton family, who ran a hotel in Magdalena.',
  look='A hip roof with a front gable and side dormers, segmental arches over the windows, a broad front window under a stained-glass panel, an oval-windowed door, and a veranda with classical posts, all inside a square retaining wall. The dormers and the upper front wing were covered in aluminium siding by 1982. Condition today not checked; the colour of the brick not checked. Interior not checked.',
  hook='',
  accn='A private house on the south side of U.S. 60 at the east edge of town: look from the highway. Road shoulder; parking not checked.',
  links=[NR('82003331','Hilton House'),W('Hilton House (Magdalena, New Mexico)')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('babcock-house-selkirk','Dr. John Babcock House','Selkirk','albco','landmark','standing',42.54983,-73.81188,'site','view','drive','','1840–1851',
  'A two-story red brick house of 1851 at Becker\'s Corners in Selkirk, three bays square under a hipped roof on a limestone ashlar foundation, in a style between Greek Revival and Italianate, with a one-story summer kitchen. Its basement held a cistern and a fireplace that served as the winter kitchen. Behind it stands a barn dated 1840. Dr. Babcock married Hester Vanderzee, whose parents owned the farm next door. It was listed on the National Register in 2003 and sold in 2023 to the third family to own it.',
  look='The red brick house, set back about 60 m from the road among trees, and the 1840 barn behind it. Interior not checked.',
  hook='',
  accn='A private home at 101 Lasher Road: look from the road only. Road shoulder; parking not checked.',
  links=[W('Dr. John Babcock House'),NR('03001278','Babcock, Dr. John, House')],
  conf='', th=None, thn=None, brick='yes', bcol='red', hours=''),
]

PIN_NOTES={
 'newsoms-mill-nashville':'OpenStreetMap\'s watermill point for Newsom\'s Mill, by the river among trees on the aerial; the parking point is the mapped lot on Newsom Station Road, on the state historic site\'s land.',
 'ursuline-academy-convent-louisville':'The address point for 800 East Chestnut Street; on the aerial it falls on the buildings at the corner block of Chestnut and Shelby.',
 'aragon-house-magdalena-nm':'The National Register list point as given in Wikipedia\'s county list; on the aerial it falls on a house at a street corner in the grid.',
 'hilton-house-magdalena-nm':'The National Register list point; on the aerial it falls on a house inside a square walled plot beside U.S. 60, as the Register form describes.',
 'babcock-house-selkirk':'The address point for 101 Lasher Road; on the aerial it falls on a house in a clearing about 60 m west of the road.',
}
