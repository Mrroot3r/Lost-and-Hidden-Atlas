#!/usr/bin/env python3
# Lonoke County, Arkansas (Lonoke, Carlisle, Cabot, Austin, Scott, Keo, Woodlawn), batch ar_umax, December 27, 2026.
# Sources: National Register forms and records, the Encyclopedia of Arkansas and Marlsgate's own page. Pins were looked at
# on August 2025 USDA aerial pictures.
from data_b import N

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')

BATCH={'key':'ar_umax','label':'Arkansas: Lonoke County','added':'2026-12-28 02:46'}

PLACES=[
N('keo-commercial-district','Keo, the gins and Main Street','Keo','ar','town','standing',34.60056,-92.00917,'site','view','walk','','1900',
'A cotton town that still has its gins beside its short Main Street. The National Register district takes in three blocks of Main Street and '
'two cotton gin yards, with 29 buildings and structures that count toward it, from about 1900 to 1961.',
look='The Cobb gin of 1946, sheathed in corrugated siding with a suction pipe under a little gable for pulling cotton out of the trucks, its '
'seed and bale houses of about 1900, the Morris gin of about 1940, and on Main Street brick and stucco store buildings of the 1920s, one with old painted lettering, H. A. Coleman among it, still showing '
'high on its front.',
accn='Main Street and Arkansas Highway 232. See it from the street; the gin yards and buildings are private.',
links=[FORM('2a4b5048-5252-4bbb-8205-f042467bfdf6','Keo Commercial Historic District')],
brick='some',stars='3',name2='Keo Commercial Historic District'),

N('lonoke-downtown-district','Lonoke, the old downtown','Lonoke','ar','town','standing',34.78362,-91.89960,'site','view','walk','','1900–1945',
'The store blocks around Front and Center streets, beside the railroad and the courthouse square. The National Register district counts '
'23 buildings from between 1900 and 1945, mostly plain brick storefronts, and in 1996 called it the best group of old commercial buildings '
'in Lonoke County. The town grew here after the Memphis and Little Rock Railroad arrived in 1862.',
look='Raised brick parapets and panels along Front Street; 109 West Front, the McCrary Building, 104 East Front and the Wheat Building for '
'their cornices and hood molds; an English Revival business building at 203 East Front; the rock-faced Sallie Wright Building at 123 North '
'Center; and at 105-107 West Front the two-story red brick Eagle and Boone building of 1905 by Charles L. Thompson, with its name stones.',
accn='Front and Center streets. Public streets; the buildings are private businesses. The Lonoke County Museum has its home in a building in '
'the district.',
links=[FORM('d3fc216f-ef79-45d9-b89c-89bd9b49bcd0','Lonoke Downtown Historic District'),FORM('6fab9e4f-2ce6-4a9b-80a6-4d2a69e07d1c','Eagle and Boone Building'),
  EOA('lonoke-county-museum-5124','Lonoke County Museum')],
brick='yes',arch='Charles L. Thompson',archw='the National Register form names him for the Eagle and Boone building at 105-107 West Front',stars='3',name2='Lonoke Downtown Historic District'),

N('marlsgate-scott','Marlsgate (Dortch Plantation)','Scott','ar','mansion','standing',34.71530,-92.05376,'exact','view','drive','','1904',
'William P. Dortch had this big brick house built in 1904, for $33,000, on a plantation facing Bearskin Lake. Charles L. Thompson of Little '
'Rock designed it. The Dortches lived here for more than a century; it is now a private home that also holds weddings and dinners.',
look='A two-and-a-half-story house of unusually thin brick from St. Louis, painted white in a 2016 photograph, with cut stone corners, a '
'two-story portico on four tall columns, an arched doorway with the initials of William and Nettie Dortch in its keystone, and an octagonal well house with a '
'pointed top at the southwest corner. Inside, the 1975 form records pressed tin ceilings with a different pattern in every room.',
accn='Bearskin Lake Road, Scott. A private house: see it from the road. It opens for booked events.',
links=[FORM('946a1451-f69d-420d-8e28-394a86b6d115','Dortch Plantation'),L('Marlsgate: its own page','https://marlsgate.com/?p=1040')],
brick='no',bcol='painted',arch='Charles L. Thompson',archw='National Register form',stars='4'),

N('thomas-sloan-boyd-house-lonoke','Thomas Sloan Boyd House','Lonoke','ar','house','standing',34.78211,-91.90167,'exact','view','walk','','1875',
'Thomas Sloan Boyd, a farmer, built this house in the early 1870s with bricks made from clay on his farm, and the family moved in late in '
'1874 or early 1875. It was then the only brick house in Lonoke. The two-story portico was added in 1913.',
look='A two-story solid brick house with walls 13 inches thick, white in a 2015 photograph, with a two-story front porch on four tall columns '
'and a small balcony above the door. An iron fence runs along the street.',
accn='220 Park Avenue. A private house: look from the street.',
links=[FORM('fd7f2cd4-9771-496d-b74c-fddbb91f0fba','Thomas Sloan Boyd House')],
brick='no',bcol='painted',builder='Thomas Sloan Boyd',archw='National Register form: Boyd supervised and helped with the building',stars='3'),

N('sears-house-austin','Sears House','Austin','ar','house','standing',34.98472,-91.96194,'site','view','drive','','1860',
'A small Greek Revival house of about 1860, thought to be the oldest home around Austin. It is what is left to show for Old Austin, a town '
'with stores, saloons, a hotel and mills before the Civil War, which Union troops partly pulled down for winter quarters and the railroad '
'then passed by.',
look='A one-story weatherboard house with a gable roof, a tall stepped brick chimney on the north end, and a porch under a molded gable on '
'paired octagonal columns, with Italianate trim.',
accn='Moss Lane, southeast of the junction of Highways 38 and 319. A private house under big trees: look from the road only.',
links=[FORM('1df00eb6-8ef9-42e4-ad7a-67d4b4faaea0','Sears House'),NR('92000952'),EOA('old-austin-lonoke-county-5600','Old Austin')],
brick='some',stars='2'),

N('camp-nelson-cemetery-cabot','Camp Nelson Confederate Cemetery','Cabot','ar','burial','standing',34.94611,-91.98028,'site','public','drive','','1906',
'Confederate troops from Texas and Arkansas camped here in 1862, and disease killed hundreds of them. Veterans gathered the scattered graves '
'into long furrows here, the state gave money in 1905, and the cemetery and its monument were dedicated on October 4, 1906.',
look='A rough limestone obelisk, about 12 feet high on its base, at the end of a short walk, and rows of small stones: the Register form '
'counts 429 graves, all of unknown soldiers.',
accn='Rye Drive, off Cherry Road, about 2 miles east of Cabot. The Register form says it is owned by local government and easy to reach.',
links=[FORM('945457f6-739c-4ee9-99a6-177ccb628452','Camp Nelson Confederate Cemetery'),L('Wikipedia: Camp Nelson Confederate Cemetery','https://en.wikipedia.org/wiki/Camp_Nelson_Confederate_Cemetery')],
brick='no',stars='3'),

N('lonoke-rock-island-depot','Lonoke Rock Island Depot','Lonoke','ar','rail','standing',34.78406,-91.90070,'exact','view','walk','','1912',
'The Rock Island\'s brick depot of 1912. Work began on May 16 and railroad officials were moving in by October 27. The city bought it in '
'1984, restored it and rededicated it in 1987, and by 2023 the Lonoke Chamber of Commerce had its offices here.',
look='A long one-story red brick depot under a steep red tile roof, with stepped gable ends capped in stone, a stone plaque reading '
'"Lonoke" at each end, and the telegrapher\'s bay rising through the roof on the track side.',
accn='West of Center Street between Front Street and the tracks. See the outside from the street and the park on its south side.',
links=[EOA('lonoke-rock-island-depot-18680','Lonoke Rock Island Depot'),FORM('7caaea11-c2ea-47bd-bfd7-1b0ef9d3225e','Lonoke Depot')],
brick='yes',builder='T. B. Davis',archw='Encyclopedia of Arkansas names him as the contractor',stars='3'),

N('carlisle-rock-island-depot','Carlisle Rock Island Depot','Carlisle','ar','rail','standing',34.78266,-91.74646,'exact','view','walk','','1920',
'A Rock Island passenger depot of about 1920, with its two waiting rooms, one for white and one for Black passengers, on either side of the '
'ticket window. It had become an insurance office when it was listed in 1990.',
look='Brick below and half-timbered stucco in the gables in the Tudor Revival style the Rock Island used in the 1920s, a low stone and brick '
'base, exposed rafter ends cut into shapes, and open waiting benches under the roof at the west end.',
accn='Main Street at Court Avenue. A private building: look from the street.',
links=[FORM('f26466c2-4ff5-42d7-9b44-8c51f36b006a','Carlisle Rock Island Depot')],
brick='some',stars='3'),

N('woodlawn-school-lonoke','Woodlawn School','Woodlawn','ar','school','standing',34.92274,-91.87519,'exact','view','drive','','1921',
'A white frame country school of 1921 behind a grove of big oaks, with two folding partition walls inside and a stage added later by the '
'WPA. The National Register form names John Prior as its builder or architect.',
look='One story of white drop siding on concrete piers, a hip-and-gable roof with curved, jigsawn braces under the eaves, large '
'three-over-three windows, little squares of stick work on the porch, and an old well with its hand pump just southeast.',
accn='Highway 31 at Bizzell Road. See it from the road.',
links=[FORM('b7a7c873-7172-4038-a448-f1b6715e8c01','Woodlawn School Building')],
brick='no',builder='John Prior',archw='National Register form, as architect or builder',stars='2',name2='Woodlawn School Building'),

N('dr-utley-house-cabot','Dr. E. F. Utley House','Cabot','ar','house','standing',34.97613,-92.01856,'exact','view','walk','','1914–1922',
'A big Colonial Revival foursquare built some time between 1914 and 1922, known in Cabot for Dr. E. F. Utley, a horse-and-buggy doctor who '
'lived here from about 1935 to about 1955 and saw patients at home. The Register form says it is the only one left of three nearly '
'identical houses.',
look='A two-story frame house with four gabled dormers shingled in a diamond pattern and a front door with oval beveled glass, a wide '
'transom and sidelights.',
accn='401 West Pine Street. Look from the street.',
links=[FORM('d51f78b5-a807-45bc-9920-2e67a4ab4a09','Dr. E. F. Utley House')],
brick='no',stars='2',name2='Utley House'),

N('eagle-house-lonoke','Eagle House','Lonoke','ar','house','standing',34.78273,-91.90206,'exact','view','walk','','1915',
'A large Craftsman house of about 1915 by Charles L. Thompson of Little Rock, on a corner lot close to downtown.',
look='Yellow brick and half-timbered stucco, three cross gables under a tile roof with exposed rafters, and a long front porch on wide brick '
'piers ending in giant curved brackets.',
accn='217 Ash Street. A private house: look from the street.',
links=[FORM('a7ac59d2-a63d-4cc5-b5fa-4c337ef60010','Eagle House')],
brick='no',bcol='buff',arch='Charles L. Thompson',archw='National Register form',stars='3'),

N('first-presbyterian-church-lonoke','First Presbyterian Church','Lonoke','ar','worship','standing',34.78160,-91.90050,'exact','view','walk','','1919',
'John Parks Almand of Little Rock designed this brick church in the Tudor Revival style, built in 1919, two blocks south of downtown. The '
'congregation\'s first building, of 1880, stood south of the railroad.',
look='A brick church in the Tudor Revival style on South Center Street, with later wings for education (1951) beside it.',
accn='304 South Center Street. Look from the street; service times not checked.',
links=[FORM('959710f7-ffac-4ab6-8039-6c878323c914','First Presbyterian Church')],
brick='yes',arch='John Parks Almand',archw='National Register form',stars='2'),

N('first-christian-church-lonoke','First Christian Church','Lonoke','ar','worship','standing',34.78540,-91.90130,'exact','view','walk','','1916',
'A frame church of 1916 in the Craftsman style with Tudor touches, by Charles E. Hamm, Sr. and Frank Goodbar. It has lost its steeple but '
'keeps its wood windows, stained pews and Tuscan columns inside.',
look='Two stories, dark weatherboard below and pale half-timbered stucco above, a red roof broken by a run of small gables, a belfry on top '
'and a Tudor porch over the pointed door.',
accn='Northwest corner of 2nd and Depot streets. Look from the street; service times not checked.',
links=[FORM('a07d4df7-a089-4d93-a6a7-0d3e3da46fe5','First Christian Church')],
brick='no',arch='Charles E. Hamm, Sr.; Frank Goodbar',archw='National Register record',stars='3'),

N('wheat-house-lonoke','Wheat House','Lonoke','ar','house','standing',34.77872,-91.90065,'exact','view','walk','','1910',
'One of the largest houses in Lonoke, designed by Charles L. Thompson in a plain Georgian Revival manner about 1910 (the 1982 form gives '
'both about 1900-1910 and about 1910), on half a city block shaded by big trees.',
look='A two-story weatherboard house (green in a 2016 photograph) with a central dormer under a curved parapet, star-shaped window bars in the front gable, paired '
'big sash windows, a porch on slender Tuscan columns and an iron fence around the lawn.',
accn='600 South Center Street. A private house: look from the street.',
links=[FORM('72624752-a8ac-4087-a9c3-f59109b86d46','Wheat House')],
brick='no',arch='Charles L. Thompson',archw='National Register form',stars='2'),

N('walls-house-lonoke','Walls House','Lonoke','ar','house','standing',34.78069,-91.90302,'exact','view','walk','','1913',
'A stately Colonial Revival house by Charles L. Thompson, built in 1913 on a corner lot shaded by water oaks.',
look='A two-story portico on four big Tuscan columns with a balustrade of urn-shaped posts on top, a long half-elliptical fanlight over the '
'door, and a pergola walk that runs south to a matching garage.',
accn='406 Jefferson Street. A private house: look from the street.',
links=[FORM('c08fdbce-d40d-428e-a6ee-eff6c3927bcf','Walls House')],
brick='some',arch='Charles L. Thompson',archw='National Register form',stars='2'),

N('w-p-fletcher-house-lonoke','W. P. Fletcher House','Lonoke','ar','house','standing',34.78726,-91.90560,'exact','view','walk','','1903',
'A small farmhouse of about 1880, probably a tenant\'s, became the back of this big Colonial Revival house when W. P. Fletcher added to it '
'in 1903-04. The National Register form calls it the only house of its type in the area.',
look='Two and a half stories of weatherboard with three porches nearly all round, round columns, dormers and pediments filled with '
'triangular and fish-scale shingles, and stained glass in the two big front windows.',
accn='604 West Fourth Street. A private house: look from the street.',
links=[FORM('fc8d289e-ea8d-4d93-ad04-5a164a19cdac','W. P. Fletcher House')],
brick='no',stars='2'),

N('j-m-bransford-house-lonoke','J. M. Bransford House','Lonoke','ar','house','standing',34.77966,-91.90054,'exact','view','walk','','1925',
'A Tudor cottage of about 1925 by John Parks Almand, just south of the city park. J. M. Bransford, a cotton man, went on to be Speaker of '
'the Arkansas House from 1938 to 1942.',
look='A one-story brick house with half-timbered gables, casement windows, a steep roof covered in flat clay tiles and a tall brick chimney '
'with clay pots.',
accn='506 South Center Street. A private house: look from the street.',
links=[FORM('6d48e6db-2ccd-4f68-a168-b9a1bc1b957f','J. M. Bransford House')],
brick='some',arch='John Parks Almand',archw='National Register form',stars='2'),

N('trimble-mccrary-house-lonoke','Trimble-McCrary House','Lonoke','ar','house','standing',34.77938,-91.90306,'exact','view','walk','','1885',
'Jacob B. Chapline, a judge who had led the effort in the legislature to create Lonoke County, built this Folk Victorian house about 1885. '
'Thomas C. Trimble lived in it while he was circuit judge from 1916 to 1920.',
look='A two-story wood house on a stuccoed brick foundation under a truncated hip roof, with a front porch rebuilt in 1994 from old '
'photographs, and a board-and-batten servant\'s quarters of about 1885 with a decorated gable.',
accn='516 Jefferson Street. A private house: look from the street.',
links=[FORM('e4064921-6540-47ce-ba7f-7b627748f069','Trimble-McCrary House')],
brick='no',stars='3'),

N('lonoke-confederate-monument','Lonoke Confederate Monument','Lonoke','ar','curio','standing',34.78582,-91.89988,'exact','public','walk','','1910',
'The T. C. Hindman Chapter of the United Daughters of the Confederacy put up this monument on the courthouse lawn in 1910, at a cost of about '
'$1,500, of which the county court gave $500.',
look='A marble soldier with a bedroll over his shoulder and his rifle butt on the ground, on top of a tall shaft marked "C.S.A.", with '
'crossed flags and 1861-1865 on the west face of the base.',
accn='Southwest lawn of the Lonoke County Courthouse, at Third and Center streets. Courthouse grounds, owned by the county.',
links=[FORM('d7ab0848-d42c-4498-a0a0-1928a05f7895','Lonoke Confederate Monument')],
brick='no',stars='2'),

N('dairymans-bank-carlisle','Dairyman\'s Bank Building','Carlisle','ar','bank','standing',34.78306,-91.74772,'exact','view','walk','','1902',
'A brick bank building of 1902 that helped pay for Lonoke County farming, and above all the young rice business around Carlisle.',
look='A one-story red brick front with a paneled parapet, two small arched openings high up, arched windows down the side and a metal porch '
'roof on white posts.',
accn='124 West Main Street. Look from the street.',
links=[FORM('d64d34e0-56fc-4421-9e37-3168c088c6c9','Dairyman\'s Bank Building')],
brick='yes',stars='2'),

N('bank-of-carlisle','Bank of Carlisle','Carlisle','ar','bank','standing',34.78339,-91.74689,'exact','view','walk','','',
'A small-town bank building on North Court Street, listed on the National Register in 2022 as one of the works of the Little Rock architect '
'Charles L. Thompson\'s office. No source read gives its year.',
look='A tall, narrow white brick front with a heavy red bracketed cornice, a row of three tall upper windows with small panes over them and a '
'red band above the shopfront.',
accn='113 North Court Street. Look from the street.',
links=[L('HistoryPointer: Bank of Carlisle (Register listing)','https://historypointer.com/nris/resource/100007317')],
brick='no',bcol='maybe',stars='3'),
]

PIN_NOTES={
'keo-commercial-district':'Pin: the county Register list point, checked on a 2025 aerial among the gins and stores.',
'lonoke-downtown-district':'Pin: the store blocks at Front and Center streets on a 2025 aerial.',
'marlsgate-scott':"Pin: OpenStreetMap's point for Marlsgate, on the house on a 2025 aerial.",
'thomas-sloan-boyd-house-lonoke':'Pin: 220 Park Avenue, the address on the Register data sheet, geocoded; the house is there on a 2025 aerial.',
'sears-house-austin':'Pin: the county Register list point; trees cover it on the 2025 aerial.',
'camp-nelson-cemetery-cabot':'Pin: the county Register list point, on the clearing of the cemetery on a 2025 aerial.',
'lonoke-rock-island-depot':'Pin: the red tile roof between Front Street and the tracks on a 2025 aerial.',
'carlisle-rock-island-depot':'Pin: the depot roof south of Main Street on a 2025 aerial.',
'woodlawn-school-lonoke':"Pin: the school building and its gravel lot, west of the highway behind the oaks, on a 2025 aerial.",
'dr-utley-house-cabot':'Pin: street address geocoded and checked on a 2025 aerial: the ring is on the house.',
'eagle-house-lonoke':'Pin: 217 Ash Street, the house with the green roof on a 2025 aerial.',
'first-presbyterian-church-lonoke':'Pin: 304 South Center Street, on the church on a 2025 aerial.',
'first-christian-church-lonoke':'Pin: the northwest corner of 2nd and Depot streets, on the church on a 2025 aerial.',
'wheat-house-lonoke':'Pin: the large house across the side street from the Trimble House, on a 2025 aerial.',
'walls-house-lonoke':'Pin: street address geocoded and checked on a 2025 aerial: the ring is on the house.',
'w-p-fletcher-house-lonoke':'Pin: street address geocoded and checked on a 2025 aerial: the ring is on the house.',
'j-m-bransford-house-lonoke':'Pin: street address geocoded and checked on a 2025 aerial: the ring is on the house.',
'lonoke-confederate-monument':'Pin: the monument on its brick square on the courthouse lawn by Center Street, on a 2025 aerial.',
'trimble-mccrary-house-lonoke':'Pin: street address geocoded and checked on a 2025 aerial: the ring is on the house.',
'dairymans-bank-carlisle':'Pin: 124 West Main Street geocoded, on the building on a 2025 aerial.',
'bank-of-carlisle':'Pin: 113 North Court Street geocoded, on the building on a 2025 aerial.',
}
