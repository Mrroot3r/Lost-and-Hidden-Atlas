# December 26, 2026: Attala County, Mississippi (batch ms_zdtd), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, National Register
# nomination forms (MDAH and Park Service copies), historical marker pages (HMdb), MDAH's finding aid for Bethel Lodge,
# the City of Kosciusko's cemetery page, a 2012 Star Herald article quoted on a blog, msrailroads.com, and the 2025 USDA aerial
# and USGS LiDAR for what still stands. Stars are this session's own judgement.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
BATCH={'key':'ms_zdtd','label':'Attala County, Mississippi','added':'2026-12-26 20:35'}

PLACES=[
N('kosciusko-historic-district','Kosciusko Historic District','Kosciusko','ms','town','standing',33.05768,-89.58975,'site','public','walk','','1837–1958',
'The old centre of Kosciusko, the county seat of Attala County, spreading out from the courthouse square. The town was first called Redbud Springs and was '
'chartered in 1836. The National Register district counts 379 contributing buildings. The railroad from Durant arrived in June 1874, and most of the '
'Queen Anne houses followed. An 1886 fire burned the whole east side of the square but one building. Urban renewal in the early 1970s pulled down an old hotel, '
'a three-story high school and more.',
look='The square has the 1897 courthouse in the middle and, on its sides, one and two story brick store blocks put up from the 1880s on. Walk out along East Jefferson, '
'North Huntington, North Wells and South Natchez streets for the old houses. The nomination names a one-story Greek Revival cottage of about 1837 at 109 South Natchez Street '
'as the oldest building in the district, and lists the Strand Theater (about 1926, 211 North Madison), the old post office of about 1930 that is now City Hall '
'(222 East Washington) and the two-story brick "City Hall" block of about 1897 (105 West Jefferson). Their condition today was not checked one by one.',
accn='City streets, open to walk at any time. Most buildings are businesses or private homes: look from the sidewalk.',
links=[NR('08001084'),L('Nomination form (Park Service, 2009)','https://npgallery.nps.gov/GetAsset/9f45a40e-34bf-4c9c-a382-feac8fc3ec62'),
L('Historical marker: Kosciusko (HMdb)','https://www.hmdb.org/m.asp?m=140798')],
brick='some',bcol='mixed',stars=3),

N('laura-kelly-statue-kosciusko','The Lady in the Cemetery (Laura Kelly statue)','Kosciusko','ms','curio','standing',33.05315,-89.58708,'area','public','walk','','after 1890',
'A tall stone statue of a woman stands over a grave in the Kosciusko City Cemetery. It is for Laura Mitchell Kelly, who died in November 1890 at 38. The town story is that '
'her husband, the banker Clement Clay Kelly, sent photographs of her in her wedding dress to a sculptor in Italy, and had a third story put on the house he was building '
'so he could see the statue from it. A writer who looked into the story doubts that part: the house is a long way from the cemetery. No source read names the sculptor or '
'says what year the statue was set up.',
look='The tallest monument in the cemetery, 15 to 20 feet high with its base, showing a woman in Victorian dress. The family plot inside an iron fence also holds two sons who '
'died before their mother, under angels. Her right hand has been broken off more than once; it was restored in 2012.',
accn='Kosciusko City Cemetery, South Huntington Street, run by the city. Drive or walk in on the cemetery lanes. No posted hours were found. Do not climb on or touch the statue.',
links=[L('City of Kosciusko: cemeteries','https://kosciusko.ms/?p=224'),
L('The Late Mrs. Kelly, with the Star Herald\'s 2012 report','https://andspeakingofwhich.blogspot.com/2012/03/late-mrs-kelly.html'),
L('The Haunted Librarian: Laura Mitchell Kelly','https://thehauntedlibrarian.com/2021/09/07/the-lady-in-the-cemetery-laura-mitchell-kelly')],
brick='no',bcol='none',stars=3),

N('david-l-brown-house-kosciusko','David L. Brown House','Kosciusko','ms','house','standing',33.05894,-89.58850,'exact','view','walk','','1900',
'A Queen Anne house built in 1900 for David Lockett Brown, a hardware merchant, and Virginia Niles Brown, on the home site her father Judge Jason Niles gave them as a wedding '
'present. It was finished in time for Thanksgiving dinner that year. The original blueprints and specifications were still in the house when it was listed in 1977, and '
'showed how little it had been changed.',
look='Two stories of white frame with a two-tier front gallery, a round shingled turret at the southeast corner, gables with keyhole-shaped windows and two brick chimneys '
'with ornamental caps. The nomination also records an older brick cellar under the kitchen and patterned brick walks. Present condition seen only from the air, where the house stands.',
accn='200 East Washington Street. A private home when listed: look from the sidewalk.',
links=[NR('77000784'),NF('2969'),HRI('2969')],
arch='Martin E. Parmelee',archw='National Register nomination: designed by Martin E. Parmelee of Knoxville, Tennessee, whose plans survive.',
brick='?',stars=3),

N('jackson-browne-house-kosciusko','Jackson-Browne House','Kosciusko','ms','house','standing',33.05717,-89.59370,'exact','view','walk','','c. 1882',
'A two-story Victorian house built about 1882, believed to have been for Susan Zollicoffer Jackson, a widow who came to the county as a child about 1835. The nomination calls it '
'an unusually lavish local example of the Queen Anne style and one of the first two-story ones built in town after the Civil War.',
look='A two-tier gallery with turned posts and jigsaw-cut trim, a bay window topped by a small balcony on the front and another on the south side, fish-scale shingles in the gables '
'and the original herringbone brick walk. Condition described as of the listing; only the roof could be checked from the air.',
accn='107 North Wells Street. Private house: look from the sidewalk.',
links=[NR('87000038'),NF('2972'),HRI('2972')],
brick='?',stars=2),

N('jackson-niles-house-kosciusko','Jackson-Niles House','Kosciusko','ms','house','standing',33.05889,-89.59368,'exact','view','walk','','1884',
'A Queen Anne house put up in 1884 by Samuel Anderson Jackson, a leading merchant. The nomination calls it one of the earliest and the most picturesque of its style left in '
'Kosciusko, preserved inside and out when it was listed in 1984. It was painted in the many colours of the late 1800s.',
look='A gallery across the whole front that curves round the corner, spindle friezes and carved brackets, and a three-sided bay with an oriel above it. Inside, the form records '
'a double arch of spindles across the hall. Interior not open; present condition seen only from the air.',
accn='121 North Wells Street. Private property: look from the sidewalk.',
links=[NR('84002127'),NF('2966'),HRI('2966')],
brick='?',stars=2),

N('storer-house-kosciusko','Storer House','Kosciusko','ms','house','standing',33.05976,-89.58746,'exact','view','walk','','1913',
'A solid red brick house built in 1913 by Aaron M. Storer for his own family. Born in New Brunswick in 1857, Storer came to Kosciusko in 1886, owned two brickyards and a steam '
'mill, and was a well-known contractor who supervised brick buildings around the courthouse square.',
look='Two stories on a terraced corner lot at the top of a hill: red brick in English bond with cast stone bands and arches, a low hip roof with wide eaves, a wraparound porch '
'on heavy brick pillars with a deck over it, and stained glass in the stair window and doors. The nomination calls it unaltered. Once run as the Maple Terrace Inn (the state '
'inventory gives that name); whether it takes guests now was not checked.',
accn='300 North Huntington Street, at Adams Street. Treat as private: look from the street.',
links=[NR('03000688'),NF('2979'),HRI('2979')],
builder='Aaron M. Storer',archw='National Register nomination: built by Aaron M. Storer, a contractor, for his family.',
brick='yes',bcol='red',stars=2),

N('john-c-lucas-house-kosciusko','John Copeland Lucas House','Kosciusko','ms','house','standing',33.06201,-89.58708,'exact','view','drive','','c. 1866',
'One of the oldest houses in Kosciusko, built about 1866 by John Copeland Lucas, who ran a sawmill and probably planned it himself. The nomination calls it the only house in town '
'that can clearly be put in the 1860s.',
look='A white two-story Greek Revival house with a two-level gallery across the whole front on six tall square columns, and a flushboard wall behind them. It faces west on a large lot.',
accn='500 North Huntington Street. Private house: look from the street.',
links=[NR('93000573'),NF('2983'),HRI('2983')],
brick='?',stars=2),

N('palmers-hall-hesterville','Palmer\'s Hall (Bethel Masonic Lodge)','Hesterville','ms','lodge','standing',33.16346,-89.65380,'exact','view','drive','','1851',
'A two-story wooden Masonic hall of 1851 standing by itself beside a country road at Hesterville, once called Palmer\'s Springs. Bethel Lodge No. 107 was chartered in 1850 '
'and first met at Burkettsville; its minute books show it moved to Palmer\'s Spring in May 1851, and they run on there, with a gap in the Civil War, to 1870. The lodge\'s early '
'record books are now in the state archives.',
look='A plain white clapboard block with its gable to the front, a metal roof and rows of small windows upstairs and down, as photographed for the state inventory. It still stands '
'on the 2025 aerial. Whether the lodge still meets here, and the inside, were not checked.',
accn='At Hesterville, northwest of Kosciusko. Look from the road; no page offering visits was found.',
links=[HRI('3017'),L('Bethel Lodge No. 107 records (MDAH)','https://finding.mdah.ms.gov/manuscripts/z0086000')],
brick='no',bcol='none',stars=3),

N('brick-arch-railroad-bridge-kosciusko','Brick arch railroad bridge','Kosciusko','ms','rail','standing',33.02254,-89.63463,'site','ask','hike','','c. 1872',
'A brick arch that carries a creek under a high railroad bank southwest of Kosciusko, listed in the state inventory as built about 1872. The line was the branch from Durant to '
'Kosciusko, opened in 1874 and later part of the Illinois Central. The rails are gone here and trees have grown over the bank. The inventory lists a second brick arch about a '
'mile and a half up the line, which could not be picked out from above.',
look='The tall earth bank shows plainly on LiDAR, with the creek running into it on one side and out on the other. No photograph of the arch was found, so its size and condition '
'are not known.',
accn='Woods, owner not checked, with no marked path or parking. Ask the landowner before going in. Old brickwork and creek banks can be unsafe: do not climb on the arch.',
links=[HRI('3015'),L('Mississippi Rails: Canton, Aberdeen & Nashville','https://www.msrailroads.com/CA&N.htm'),
L('Kosciusko district nomination, on the 1874 railroad (Park Service)','https://npgallery.nps.gov/GetAsset/9f45a40e-34bf-4c9c-a382-feac8fc3ec62')],
brick='?',stars=3),

N('mccool-lookout-tower','McCool Lookout Tower','McCool','ms','tower','ruins',33.10929,-89.31915,'exact','ask','drive','','c. 1945',
'The steel frame of an old fire lookout tower in the woods southwest of McCool, once part of the state\'s network of lookouts. The state inventory dates it about 1945, '
'somewhere between 1935 and 1960. The observation cab on top had been taken off when it was recorded, and no cabin or sheds were found with it.',
look='The legs with their X bracing and parts of the inside stair, as the inventory described them. The frame still stands on recent aerial pictures. Do not climb it.',
accn='Off County Road 5203. Owner not checked: look from the road, and ask before walking in.',
links=[HRI('2145902480')],
brick='no',bcol='none',stars=2),

N('new-hope-lutheran-church-attala','New Hope Lutheran Church and cemetery','Sallis','ms','worship','standing',32.98420,-89.75501,'exact','view','drive','','c. 1870',
'A country Lutheran church south of Sallis, with its graveyard behind it. The congregation was founded in 1846, and the first Mississippi Lutheran Synod was organized here on '
'July 22, 1855. The state inventory dates the present building to about 1870.',
look='A small church with a large burying ground to the north, seen on the aerial. No photograph or description of the building was read, so its materials and interior are not known.',
accn='5219 Attala County Road 4137. Service times were not checked: look from the road, and visit the graves quietly.',
links=[HRI('3009'),L('Historical marker: New Hope Lutheran Church (HMdb)','https://www.hmdb.org/m.asp?m=140802')],
brick='?',stars=2),

N('shrock-store-attala','Shrock Store','Goodman','ms','shop','standing',32.89287,-89.87296,'exact','view','drive','','c. 1865',
'An old country store at a fork of dirt roads in the southwest corner of Attala County. Joseph K. Shrock, a German American who came from South Carolina, built a steam saw and '
'grist mill here in 1859 and this general store in 1865, which traded as Shrock Bros. & Co.',
look='A one-story building with a rusty metal roof, standing on the 2025 aerial among the trees at the road fork. No photograph from the ground was found. Joseph Shrock\'s house '
'of 1858, a raised cottage listed on the National Register, stands a few hundred yards to the south and is a private home.',
accn='On a public dirt road; the building is private property. Look from the road.',
links=[HRI('3010'),NF('3008'),NR('85003520')],
builder='Joseph K. Shrock',archw='The Shrock House National Register nomination: Joseph K. Shrock built a general merchandise store in 1865.',
brick='?',stars=2),

N('bluff-springs-manor-sallis','Bluff Springs Manor (Coffey House)','Sallis','ms','house','standing',33.03427,-89.73189,'exact','view','drive','','c. 1833',
'A two-story Greek Revival farmhouse put up about 1833 by Magnus Teague\'s family, two years after the county was organized. It and an old cemetery are what is left of the Bluff '
'Springs settlement, which had a school, a post office and one of the county\'s first Presbyterian churches. The house stayed with the Teagues until 1948.',
look='A five-bay front with flushboard walls behind a two-level gallery on six square cypress columns, with a chimney at each end. The nomination describes the house as of 1978; '
'it stands on recent aerial pictures.',
accn='At the corner of County Roads 4114 and 4153, east of Sallis. A private home: look from the road.',
links=[NR('79001306'),NF('3026'),HRI('3026')],
builder='Magnus Simerson Teague',archw='State historic resources inventory: constructed by Magnus Simerson Teague.',
brick='?',stars=2),
]

PIN_NOTES={
'kosciusko-historic-district':'Near the southeast corner of the courthouse square, the middle of the district.',
'laura-kelly-statue-kosciusko':'The middle of the City Cemetery. The statue\'s own spot was not found: look for the tallest monument.',
'david-l-brown-house-kosciusko':'On the house, moved about 20 m north of the state inventory point onto the roof seen from the air.',
'jackson-browne-house-kosciusko':'On the house at North Wells Street, seen from the air.',
'jackson-niles-house-kosciusko':'On the house, seen from the air.',
'storer-house-kosciusko':'On the house at Huntington and Adams streets.',
'john-c-lucas-house-kosciusko':'On the house, moved about 20 m east of the state inventory point onto the roof.',
'palmers-hall-hesterville':'On the hall, which shows clearly on the 2025 aerial.',
'brick-arch-railroad-bridge-kosciusko':'Where the creek passes under the old railroad bank on LiDAR. The arch is under trees and cannot be seen from above.',
'mccool-lookout-tower':'On the tower, which shows on aerial pictures.',
'new-hope-lutheran-church-attala':'On the church, with the graveyard to the north.',
'shrock-store-attala':'On the store roof at the road fork.',
'bluff-springs-manor-sallis':'On the house.',
}
