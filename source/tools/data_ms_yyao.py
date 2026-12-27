#!/usr/bin/env python3
# Wayne County, Mississippi (Waynesboro, Winchester, Matherville, Eucutta, Wausau), batch ms_yyao, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), its post office and bridge nominations, the National Register form for the Downtown Waynesboro district,
# historical markers as printed by the Historical Marker Database, a 1925 county history and Wikipedia's article on
# Winchester. Every pin was looked at on a USDA or satellite aerial.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
DIST=L('National Register form, Downtown Waynesboro Historic District (PDF)','https://npgallery.nps.gov/GetAsset/e06d5468-a82c-4a71-a9fb-342e74f51a6a')
BRIDGE=L('National Register form, Yellow Creek Bridge (PDF)','https://npgallery.nps.gov/GetAsset/e3e3fe91-ffd6-4b6f-b323-43e244ddffe9')
PO=L('Mississippi nomination: U.S. Post Offices, 1931-1941 (PDF)','https://www.apps.mdah.ms.gov/t_nom/U.S.%20Post%20Offices,%201931-1941.pdf')
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
MSGW=L('MSGenWeb: Wayne County, from a 1925 state history','https://msgw.org/history/wayne.htm')

BATCH={'key':'ms_yyao','label':'Mississippi: Wayne County','added':'2026-12-27 15:50'}

PLACES=[
# ---- Waynesboro ----
N('downtown-waynesboro-ms','Downtown Waynesboro','Waynesboro','ms','town','standing',31.67510,-88.64590,'area','public','walk','','1881–1950',
'The old business streets of Waynesboro grew up facing the railroad station. The Mobile and Ohio line came through in 1854 and '
'laid out the town, and the county seat moved here from Winchester in the 1860s. Turpentine and lumber went out by rail. The '
'National Register district takes in the courthouse, the post office and rows of shops, most of them one or two stories.',
look='Along Station Street: a two-story brick block at number 718 with a keystone-shaped datestone reading 1906, the little '
'columned bank at number 722, and the former Watkins Department Store at 802 and Ellis-Chapman store at 716, both of about 1910. '
'Several upper windows are bricked in and many shop fronts have been replaced.',
accn='Public streets and sidewalks. The buildings are businesses or private.',
links=[DIST],
brick='some',bcol='mixed',stars='2'),

N('wayne-county-courthouse-waynesboro','Wayne County Courthouse','Waynesboro','ms','gov','standing',31.67383,-88.64855,'exact','view','walk','','1935–1936',
'A four-story Art Deco courthouse designed by E. L. Malvaney and built by I. C. Garber and Son. A bronze plaque inside dates it '
'1935 to 1936; the district history gives 1937. Courthouses of 1870, 1881 and 1893 came before it in Waynesboro, and all are '
'gone. A west wing was added later.',
look='At 609 Azalea Drive: a tall pale front with flat fluted pilasters two stories high, a plain band carved "Wayne County Court '
'House", and a stone base. A Confederate soldier statue of 1911 stands about a block east.',
accn='A working county courthouse. See it from the street; hours are not checked.',
links=[MD(29971),DIST],
brick='no',bcol='buff',stars='3',arch='E. L. Malvaney',builder='I. C. Garber & Son',archw='The bronze plaque in the courthouse, as photographed for the state inventory'),

N('us-post-office-waynesboro-ms','Waynesboro Post Office and its mural','Waynesboro','ms','post','standing',31.67543,-88.64517,'exact','open','walk','','1939',
'A red brick post office of 1939 in the Colonial Revival style, from a standard federal design under Louis A. Simon, the '
"Treasury's supervising architect. The same design was used in Belleville, Kansas, and Flandreau, South Dakota. A New Deal "
'mural, "Waynesboro Landscape" by Ross E. Braught, was installed in 1942.',
look='At 704 Azalea Drive: a hipped metal roof, a central door with a fanlight and a flat classical surround, and tall '
'12-over-8 windows. The mural is inside; the state inventory says it is still there.',
accn='A working post office. Ask before photographing inside.',
links=[MD(29970),PO,DIST],
brick='yes',bcol='red',hours='?',stars='3',arch='Louis A. Simon',archw='The state inventory record'),

N('bank-722-station-street-waynesboro','The old bank at 722 Station Street','Waynesboro','ms','bank','standing',31.67472,-88.64546,'exact','view','walk','','1925',
'A small Neoclassical bank of 1925. The head over its door carries two dates, 1908 and 1925. The Bank of Waynesboro was '
'founded in 1902 and local banks failed in the Depression; which bank built this front is not named in what was read.',
look='A recessed door inside a stone surround with plain Doric columns between brick piers, a molded stone cornice, and tall '
'glass-block windows on either side.',
accn='See it from the sidewalk.',
links=[MD(29943),DIST],
brick='?',stars='2'),

N('odom-house-waynesboro-ms',"John Wesley O'Dom House",'Waynesboro','ms','house','standing',31.67344,-88.64399,'exact','view','walk','','c.1881, c.1900',
"The only house in the downtown historic district. The merchant John Wesley O'Dom built it in 1881 and enlarged it about 1900, "
'after he became the bridge supervisor for the Mobile and Ohio Railroad. It is a two-story frame house in a Victorian folk style.',
look='At 604 Station Street: a corner tower with a hipped roof, a two-tier porch wrapping round the sides on turned posts with '
'sawn brackets, and plain weatherboarding on brick piers. Trees hide much of it.',
accn='A private house. Look from the street only. From the air in February 2025 only parts of its roof showed through the '
'trees; its condition now is not checked.',
links=[MD(2145884754),DIST],
brick='?',stars='3'),

# ---- the county ----
N('yellow-creek-bridge-waynesboro','Yellow Creek Bridge','Waynesboro','ms','bridge','standing',31.69701,-88.67050,'exact','view','drive','','1910',
'A one-span Pratt pony truss of 1910, 81 feet long, left in the woods when the county road was moved to a new bridge beside '
'it. It was made a Mississippi Landmark in 1987 and listed on the National Register in 1988. Its builder is not known.',
look='Just south of the newer road bridge over Yellow Creek, off Old River Road northwest of town: a rusty low truss on '
'concrete-filled metal cylinders. Summer leaves hide most of it.',
accn='Closed to everyone, walkers included (as a 2008 photograph note says); the state survey found the deck deteriorating when '
'the bridge was listed. Look from the present road or its shoulder, watching for traffic, and do not step onto it. Who owns the '
'ground around it is not checked.',
links=[MD(29988),BRIDGE],
brick='no',bcol='none',stars='3'),

N('winchester-church-cemetery-ms','Old Winchester: church and cemetery','Winchester','ms','worship','standing',31.61701,-88.59093,'exact','view','drive','','1939',
'Winchester was the first county seat of Wayne County, chartered in 1818 near the site of Patton\'s Fort of 1813, and a busy '
'trading town with a courthouse of 1822. It faded after the railroad passed it by, and the county seat moved to Waynesboro '
'(a marker says 1867, the district history 1868). By 1925 the old town had quite disappeared. The Winchester Methodist Church '
'here dates from 1939 and stands by a large old cemetery.',
look='Beside Old 45 Winchester Road: the church and its graveyard in a clearing in the woods. The state inventory also records '
'two old stores and houses of about 1820 and 1900 close by, on private land; which of them still stand is not checked.',
accn='A church and cemetery. Visit respectfully in daylight and keep to the church side of any fence. Service times are not '
'checked.',
links=[MD(30000),HM(80378,'Winchester'),W('Winchester, Mississippi'),MSGW],
brick='?',stars='2',apart=''),

N('philadelphus-church-waynesboro','Philadelphus Presbyterian Church','Waynesboro','ms','worship','standing',31.70076,-88.52359,'exact','view','drive','','c.1942, 1959',
'The first Presbyterian church in Wayne County, organized with eleven members on March 31, 1821, in John Keahey\'s home. Scots '
'from the Carolinas and Virginia settled along this creek, and a 1925 history says only Gaelic was spoken in the early '
'settlement. The congregation moved here about 1840. The sanctuary that stands dates from about 1942 and was remodeled in 1959; '
'an earlier church of 1885 is gone.',
look='At 133 Big Rock Road, northeast of Waynesboro: a white church with a fellowship hall called Scotland Hall, and the '
"congregation's cemetery beside it in the woods.",
accn='A church and its cemetery. Visit respectfully. Service times are not checked.',
links=[MD(29991),HM(80366,'Philadelphus Church'),MSGW],
brick='?',stars='2'),

N('eucutta-methodist-church-ms','Eucutta Methodist Church','Eucutta','ms','worship','standing',31.80510,-88.87160,'exact','view','drive','','1893',
'A one-story country church in the old community of Eucutta, which had a post office from 1835 to 1911. The state inventory '
'dates a church here to 1893, with a question mark against its name. How much of the 1893 building survives is not checked.',
look='On the Eucutta Sandersville Road: a long gable-roofed church with a wing at the back, on a grassy corner lot.',
accn='A church. See it from the road. Service times are not checked.',
links=[MD(30019),W('Eucutta, Mississippi')],
brick='?',stars='2',conf='mixed'),

N('wausau-lookout-tower-ms','Wausau Lookout Tower','Wausau','ms','tower','standing',31.52998,-88.89234,'exact','view','drive','','c.1935',
'A forest fire lookout of about 1935, standing in a work center of the De Soto National Forest. The state inventory records '
'the office and equipment shop of the same years around it.',
look='A tall tower inside a small fence in the middle of the Wausau Work Center, near Strengthford.',
accn='A working Forest Service site. Look from outside the work area or the road, and do not climb the tower. Public access to '
'the yard is not checked.',
links=[MD(30016),MD(30013,'Mississippi inventory record of the Wausau Work Center')],
brick='?',stars='2'),

N('log-dogtrot-house-matherville-diamond-road','Log dogtrot house on Matherville Diamond Road','Matherville','ms','house','standing',31.78684,-88.61845,'exact','view','drive','','c.1820',
'A log house of about 1820 whose old core is a dogtrot, two log rooms with an open passage between them, built of hand-hewn '
'timbers with dovetailed corners. Rooms and newer materials have been added around it. The state surveyed it in September 2024.',
look='At 1187 Matherville Diamond Road: a long front porch under a metal gable roof, with the hewn logs and their notched ends '
'showing along the front, and board siding on the added wings.',
accn='A private, lived-in house. Look from the road only; do not go onto the property.',
links=[MD(2145913571)],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
 'downtown-waynesboro-ms':'Station Street, in the middle of the district described on the National Register form.',
 'wayne-county-courthouse-waynesboro':'State inventory position, on the building on the aerial.',
 'us-post-office-waynesboro-ms':'State inventory position, on the building on the aerial.',
 'bank-722-station-street-waynesboro':'State inventory position, on the row on the aerial.',
 'odom-house-waynesboro-ms':'On the roof seen through the trees on a February 2025 satellite picture, a few metres from the state inventory position.',
 'yellow-creek-bridge-waynesboro':'Moved onto the old truss as it shows on aerials of 2010, 2017 and 2020 to 2025, beside the newer bridge.',
 'winchester-church-cemetery-ms':'OpenStreetMap position, on the church by the cemetery on the 2025 aerial.',
 'philadelphus-church-waynesboro':'On the church buildings on the 2025 aerial, by the state inventory position.',
 'eucutta-methodist-church-ms':'OpenStreetMap position, matching the state inventory, on the building on the 2025 aerial.',
 'wausau-lookout-tower-ms':'State inventory position, on the tower on the 2023 and 2025 aerials.',
 'log-dogtrot-house-matherville-diamond-road':'State inventory position, on the house on the aerial.',
}
