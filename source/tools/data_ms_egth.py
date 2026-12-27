# December 27, 2026: Lawrence County, Mississippi (batch ms_egth), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and photographs, National Register
# nomination forms (MDAH copies, and the Park Service copy for River Road), historical marker pages (HMdb), the Town of
# Monticello's community page, the Lawrence County MSGenWeb history of New Hebron, OpenStreetMap, and USDA aerial pictures
# of August and September 2025 for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
HOUSE='A private home in the country. Look only from the public road, from which it may not be seen. Not visited.'
BATCH={'key':'ms_egth','label':'Lawrence County, Mississippi','added':'2026-12-27 12:55'}

PLACES=[
# Monticello
N('longino-house-monticello','Longino House (Fairlawn)','Monticello','ms','house','standing',31.55328,-90.10245,'exact','view','walk','','1884',
'A small, fancy frame cottage built in 1884 by Andrew H. Longino, who was governor of Mississippi from 1900 to 1904. He lived here until 1888 and '
'called it Bachelor\'s Ranch before his marriage and Fairlawn after. It is the last of several houses associated with him, and the county historical society restored it.',
look='Pale clapboard with dark green trim and shutters, a gabled porch on latticed posts, two small dormers and a brick walk to the steps (state photographs of 2008 and 2020). '
'A small porched building stands beside it, and two historical markers are close by.',
accn='On Caswell Street just north of East Broad Street. The town says the house and grounds host public events through the year; no regular hours were found. Look from the street otherwise.',
links=[HRI('18007'),NF('18007'),HM('70776','Gov. A.H. Longino House'),L('Town of Monticello: community','https://www.monticello.ms.gov/community')],
brick='some',bcol='red',stars=3),

N('monticello-depot-nogn','Monticello Depot (New Orleans Great Northern)','Monticello','ms','rail','standing',31.55564,-90.11276,'exact','view','walk','','about 1906',
'The town\'s wooden railroad depot, built about 1906 for the New Orleans Great Northern. The line passed to the Gulf, Mobile and Northern in 1929 and to the '
'Gulf, Mobile and Ohio in 1940. The National Register calls it a fairly rare survivor of a small-town passenger depot of those years.',
look='A long, low building painted deep red, with a wide roof carried on wooden brackets, right beside the tracks (state photographs).',
accn='South side of Hollis Street, west of West Broad Street (Highway 184). Look from the street side. Stay off the tracks.',
links=[HRI('18008'),NF('18008'),NR('95001193')],
brick='no',bcol='none',stars=3),

N('monticello-consolidated-school','Monticello Consolidated School (Civic Center and Museum)','Monticello','ms','school','standing',31.55423,-90.10793,'exact','open','walk','','1925–1926',
'A two-story brick school designed by the architect James M. Spain and built in 1925 and 1926. It was a school until 1987 and opened in 1990 as the '
'Lawrence County Civic Center, which holds the county museum.',
look='Buff brick under a low roof with wide eaves and bare rafter ends, a tall round-headed window over the door, little square windows with star-like panes and '
'floral terra cotta panels.',
accn='125 East Broad Street (Highway 84). The town says it holds relics and antiques and has an upstairs auditorium; no opening hours were found.',
links=[HRI('18009'),NF('18009'),NR('91000879'),L('Town of Monticello: community','https://www.monticello.ms.gov/community')],
brick='no',bcol='buff',hours='?',arch='James M. Spain',archw='State inventory and National Register nomination.',stars=3),

N('robinwood-road-house-monticello','Queen Anne house on Robinwood Road','Monticello','ms','house','standing',31.55035,-90.10481,'site','view','drive','','about 1895',
'The state inventory lists a Queen Anne house of about 1895 at 5973 Robinwood Road (Highway 587), on the south side of town. Nothing more was found about it.',
look='An aerial picture of 2025 shows a house with a many-gabled reddish roof. Not seen from the ground.',
accn='A private home at 5973 Robinwood Road. Look only from the road.',
links=[HRI('2145910407')],
brick='?',stars=2),

# Farmhouses of the 1980 Register survey that still show from the air
N('a-l-smith-house-monticello','A. L. Smith House','Monticello','ms','house','standing',31.59539,-90.10246,'site','view','drive','','about 1850',
'A frame planter\'s house in a plain Greek Revival manner, about four miles north of Monticello. Alvin L. Smith had the land from 1839; the plantation had '
'its own boat landing on the Pearl River about two miles off. The nomination of 1980 dates the house to about 1850 and the state inventory to about 1859, and '
'says the Smith family had held it ever since.',
look='One and a half stories under a steep roof, the porch set back under it on square columns that flare toward the bottom and stand on brick pedestals. '
'The front wall under the porch is smooth flush boarding.',
accn=HOUSE,
links=[HRI('18011'),NF('18011'),NR('80002265')],
brick='?',builder='A. L. Smith',archw='National Register nomination.',stars=3),

N('hilliard-house-wanilla','Hilliard House','Wanilla','ms','house','standing',31.66561,-90.12299,'site','view','drive','','about 1840',
'A two-story house of squared logs built about 1840 for John H. Hilliard, who bought the land in 1839. The 1980 nomination calls it the county\'s only '
'two-story log house of its plan and the only one of two stories then known in eastern Mississippi. The logs are numbered in Roman numerals to show their order.',
look='A 2020 photograph shows the two floors of squared logs in full view, with a long porch, a metal roof and end chimneys. In 1980 the logs were weatherboarded '
'and the front was faced in brick, so it has been taken back since. The 1980 nomination also describes a finely built log smokehouse.',
accn=HOUSE,
links=[HRI('18015'),NF('18015'),NR('80002278')],
brick='?',builder='John Hilliard',archw='National Register nomination.',stars=3),

N('johnson-white-house-sontag','Johnson-White House','Sontag','ms','house','standing',31.64815,-90.18498,'site','view','drive','','about 1820',
'A log dogtrot, two rooms with an open passage between them, built about 1820 by Andrew Johnson, Sr., who came from Tennessee. The 1980 nomination calls it the '
'earliest log dogtrot known in the county. Johnson died in 1849 and is buried on the land, which his descendants still held in 1980.',
look='The logs are covered in weatherboards and the roof was changed to take in the porch and rear rooms. A tall chimney climbs the gable end. '
'In 1980 there were also two log outbuildings. From the air a small roof shows among trees.',
accn='A private house on Malcolm Road east of Sontag, set back among trees. It may not be seen from the road. Not visited.',
links=[HRI('18019'),NF('18019'),NR('80002276')],
brick='?',builder='Andrew Johnson, Sr.',archw='National Register nomination.',stars=2),

N('newsom-smith-house-new-hebron','Newsom-Smith House','New Hebron','ms','house','standing',31.72110,-89.98366,'site','view','drive','','about 1830–1835',
'A raised frame cottage built by Isaac Newsom, who came to the county from North Carolina by way of Georgia about 1830. The Smith family had owned it since about '
'1865 when it was listed in 1980. A neighbouring Newsom house was built much like it.',
look='One story under a two-pitched roof that covers porches front and back, the ends of the porches closed in as small rooms, on brick piers. In 1980 a log '
'smokehouse with dovetailed corners stood with it.',
accn='A private home on Highway 43 South. Look only from the road. Not visited.',
links=[HRI('18038'),NF('18038'),NR('80002271')],
brick='?',builder='Isaac Newsom',archw='National Register nomination.',stars=2),

N('bush-house-new-hebron','Bush House','New Hebron','ms','house','standing',31.72683,-89.98017,'site','view','drive','','1878',
'Isaac Newton and Sarah Smith Bush settled here after the Civil War and built a one-room log house in 1878. About 1888 a second room was added and the whole '
'was weatherboarded under one roof with a porch set into it. The family still held it, as a vacation house, in 1980.',
look='One story with the porch under the main roof and flush boards on the front wall. From the air it is a broad metal roof at the end of a farm track.',
accn='A private house on Riley Lane. Look only from the public road. Not visited.',
links=[HRI('18036'),NF('18036'),NR('80002268')],
brick='?',builder='Isaac Newton Bush',archw='National Register nomination.',stars=2),

N('june-nora-thompson-house','June and Nora Thompson House','New Hebron','ms','house','standing',31.72739,-90.02080,'exact','view','drive','','1902',
'A farmhouse of heart pine cut on the property and built in 1902 by Albert Drummond, Nora Thompson\'s brother-in-law. Family tradition says the middle hall began '
'as an open passage, later closed in.',
look='Unpainted sawn clapboards, a metal cross-gable roof, a porch on plain posts and three chimneys. A 2025 aerial picture shows the house and a second rusty-roofed '
'building in open pasture.',
accn='Private property on Sutton Road, about 0.3 mile north of Crooked Creek Road; the house sits about 200 feet back. Look from the road only. Not visited.',
links=[HRI('41665'),NF('41665'),NR('05000739')],
brick='?',builder='Albert Drummond',archw='National Register nomination.',stars=2),

N('cannon-house-arm','Cannon House','Arm','ms','house','standing',31.51454,-90.03574,'exact','view','drive','','about 1830',
'It began about 1830 as a one-room log house of the Cannon family, early settlers from Georgia, and grew into a dogtrot with Greek Revival touches. Matthew '
'Cannon was probate judge in the 1830s. His son\'s daughter Fannie married Jasper Armstrong, who founded the village of Arm.',
look='One and a half stories with a long roof that comes down over a porch on square columns, a brick chimney on the gable end, and a small family cemetery on the '
'creek bank behind.',
accn='Private property on the west side of Highway 43, about 1.7 miles west of Arm. Look from the road only. Not visited.',
links=[HRI('18069'),NF('18069'),NR('80002263')],
brick='?',builder='Jesse D. Cannon',archw='National Register nomination.',stars=2),

N('rogers-house-silver-creek','Rogers House','Silver Creek','ms','house','standing',31.54653,-90.00150,'exact','view','drive','','about 1850–1863',
'The house of Elisha Rogers, an early settler whose family still owned it in 1980. The nomination calls it one of the county\'s finest of the cotton planters\' '
'time and dates it to 1850; the state inventory says 1863. It was standing empty when it was surveyed.',
look='One and a half stories, the porch set back under the roof on square columns, panelled boarding along the porch wall and a double front door. A 2025 aerial picture '
'shows it still standing under a rusty roof, half hidden by trees.',
accn='Private property on East St. Stephens Road, about 0.6 mile east of Highway 43A. Look from the road only; do not go in. Not visited.',
links=[HRI('18063'),NF('18063'),NR('80002274')],
brick='?',builder='Elisha Rogers',archw='National Register nomination.',stars=3),

# Bridges, the old road and a chapel
N('bahala-creek-truss-bridge','Bahala Creek Truss Bridge','Sontag','ms','bridge','standing',31.70502,-90.20007,'exact','view','walk','','1909',
'Two steel through trusses of 1909 across Bahala Creek, about 132 and 100 feet long, left standing when a new bridge was built beside them. A state bridge '
'survey of 1986 found the unpainted trusses in fair condition. The builder is not known.',
look='Rusty iron trusses on a long timber trestle next to the newer road bridge, over a sandy creek (photograph of 2004). A 2025 aerial picture shows them still in '
'place. Their condition today was not checked.',
accn='North of Sontag, about a mile north of the Tryus crossroads. Look from the road approach. The old span is closed to traffic: do not walk out on it.',
links=[HRI('18021'),NF('18021'),NR('88002417')],
brick='no',bcol='none',stars=4),

N('white-sand-creek-bridge','White Sand Creek Bridge','Oak Vale','ms','bridge','standing',31.45095,-90.01008,'exact','public','drive','','1913',
'A single iron pony truss that carries the old River Road over White Sand Creek, just above where the creek meets the Pearl. The Memphis Bridge Company built it '
'in 1913 under a contract of $3,100 with the county supervisors. It is a Mississippi Landmark, and one of three old iron bridges in the county.',
look='A low grey truss on both sides of a narrow deck, over a clear creek with a sand and gravel bed, in woods with tall magnolias and oaks.',
accn='On River Road, a county road, south of the China Lee community. Do not stop on the bridge. A 2009 county roads report called it in good or very good condition; '
'its state today was not checked, and the land along the creek is private.',
links=[HRI('18071'),L('National Register district nomination: River Road (Park Service)','https://npgallery.nps.gov/GetAsset/081df3a2-4d44-405e-867b-f8c544aa676f')],
brick='no',bcol='none',builder='Memphis Bridge Company',archw='State inventory.',stars=3,
apart='river-road-lawrence-county: the bridge is one structure on the road; the other entry is the old road itself'),

N('river-road-lawrence-county','Old River Road','Oak Vale','ms','landmark','standing',31.45507,-90.01392,'area','public','drive','','1812–1814',
'A stretch of the road laid out between 1812 and 1814 to run up the Pearl River to Monticello. Most of its fifty-odd miles were widened or built over; this '
'five and a half miles kept its old narrow bed, and was the last gravel road in the county to be paved, in 2004.',
look='A lane 16 to 18 feet wide with no centre line, in places sunk between earth banks under a roof of trees, and the 1913 White Sand Creek Bridge. The 2011 '
'nomination mentions a lone chimney of an 1820 home place beside the road.',
accn='A public road, kept by the county, from Highway 43 near China Lee to Conerly Road near Oak Vale. The land beside it is private. Drive slowly and do not stop in the lane.',
links=[NR('11000108'),L('National Register district nomination: River Road (Park Service)','https://npgallery.nps.gov/GetAsset/081df3a2-4d44-405e-867b-f8c544aa676f')],
brick='no',bcol='none',stars=2,name2='River Road Historic District'),

N('pretty-branch-bridge','Pretty Branch Bridge','Silver Creek','ms','bridge','standing',31.64308,-90.05613,'site','view','walk','','1909',
'A single-span iron pony truss of 1909 on an old, bypassed bed of Ella Bryant Road, made a Mississippi Landmark in 1989. It is one of three old iron '
'bridges in the county. Its builder was not found.',
look='A 2025 aerial picture shows a small rusty-brown span still crossing the branch in the trees, beside the newer road. Not seen from the ground, and its '
'condition is not known.',
accn='East of Ferguson Mill Road. The old roadbed may cross private land: look from the public road and do not walk onto the span.',
links=[HRI('18064'),L('National Register district nomination: River Road (Park Service)','https://npgallery.nps.gov/GetAsset/081df3a2-4d44-405e-867b-f8c544aa676f')],
brick='?',stars=2),

N('bethel-church-grange','Bethel Church','Grange','ms','worship','standing',31.69024,-89.97792,'exact','view','drive','','about 1882',
'A small one-story country church in the Grange community south of New Hebron, dated by the state inventory to about 1882. Nothing more was found about it.',
look='A plain little gabled building with a metal roof, standing beside rows of graves.',
accn='In the Grange community. Look from the road; whether the grounds are open and whether services are held were not checked.',
links=[HRI('18042')],
brick='?',stars=2),

# Silver Creek
N('homer-dale-house-silver-creek','Homer Dale House','Silver Creek','ms','house','standing',31.60620,-89.99746,'site','view','walk','','about 1898',
'A one-story Queen Anne house of about 1898, older than the incorporation of the town. The state inventory puts it at the east end of Main Avenue on the east side of Front Street.',
look='A 2025 aerial picture shows it among trees in a field. Not seen from the ground.',
accn='A private home on Front Street. Look from the street only.',
links=[HRI('18044')],
brick='?',stars=2),

N('myers-house-silver-creek','Myers House','Silver Creek','ms','house','standing',31.60459,-90.00140,'site','view','walk','','1905',
'A one-story Queen Anne house of 1905 at 436 Holmes Street, from the years when the new railroad made Silver Creek a shipping town. Nothing more was found about it.',
look='A 2025 aerial picture shows a house with a many-sided roof under large trees. Not seen from the ground.',
accn='A private home at 436 Holmes Street. Look from the street only.',
links=[HRI('18046')],
brick='?',stars=2),

# New Hebron
N('new-hebron-main-avenue','New Hebron Main Avenue','New Hebron','ms','town','standing',31.73108,-89.97925,'area','public','walk','','1904–1920s',
'A railroad town. When the Gulf and Ship Island built a branch through in 1903, the merchant Franklin L. Riley gave land on condition that the depot be put on it, '
'and people and businesses moved over from the older village of Hebron two miles east. The first train came in 1904. The new main avenue was laid out 100 feet wide.',
look='The very broad street with a row of one and two story store fronts along its south side. The two-story Gibson Building at the Franklin Street corner once had '
'an elaborate pressed-metal front, which the state inventory says was replaced by a plain metal one between 1980 and 1989. The old Masonic hall, New Hebron '
'Lodge No. 508, is on the north side east of Franklin Street.',
accn='Town streets and state highway, public at any time. The buildings are private: look from the sidewalk.',
links=[L('A short history of New Hebron (Lawrence County MSGenWeb)','https://msgw.org/lawrence/places/New_Hebron/0_New_Hebron.html'),HRI('18031'),HRI('18033')],
brick='?',stars=2),
]

PIN_NOTES={
'longino-house-monticello':'On the house under the trees.',
'monticello-depot-nogn':'On the depot roof beside the tracks.',
'monticello-consolidated-school':'On the school roof.',
'robinwood-road-house-monticello':'On the many-gabled house west of Robinwood Road; the house number was not confirmed on the ground.',
'a-l-smith-house-monticello':'On the house seen from the air beside the road.',
'hilliard-house-wanilla':'On the house seen from the air.',
'johnson-white-house-sontag':'On a small roof among trees at the spot the state gives; not confirmed on the ground.',
'newsom-smith-house-new-hebron':'On the metal-roofed house east of Highway 43.',
'bush-house-new-hebron':'On the broad metal roof at the end of the track.',
'june-nora-thompson-house':'On the house in the pasture; the second building east of it is not the house.',
'cannon-house-arm':'On the house west of the highway.',
'rogers-house-silver-creek':'On the house beside the road, partly hidden by trees.',
'bahala-creek-truss-bridge':'On the old trusses, just east of the newer bridge.',
'white-sand-creek-bridge':'On the bridge where River Road crosses the creek.',
'river-road-lawrence-county':'On the narrow stretch of River Road about 600 m north of the White Sand Creek bridge; the district runs about five and a half miles.',
'pretty-branch-bridge':'On the span seen among the trees on the aerial.',
'bethel-church-grange':'On the church beside the graves.',
'homer-dale-house-silver-creek':'At the house among the trees; which roof is the house was not settled from the air.',
'myers-house-silver-creek':'On the house under the trees.',
'new-hebron-main-avenue':'On Main Avenue at Franklin Street.',
}
