#!/usr/bin/env python3
# Humphreys County, Mississippi (Belzoni, Isola, Deovolente and the Delta country around them), batch ms_xrbt,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record
# pages and survey photographs), the National Register form for the Humphreys County Courthouse, the Mississippi Mound
# Trail, Historical Marker Database pages, the Wister Gardens website and Wikipedia.
# Every pin was looked at on a USDA aerial picture of June or July 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
CRT=L('National Register form (2014), Humphreys County Courthouse','https://npgallery.nps.gov/GetAsset/77306c1c-b60d-405f-8672-fa89a34235a3')

BATCH={'key':'ms_xrbt','label':'Mississippi: Humphreys County','added':'2026-12-27 13:20'}

PLACES=[
# ---- Belzoni ----
N('belzoni-war-memorial-monument-1923','Humphreys County War Memorial','Belzoni','ms','curio','standing',33.17596,-90.48855,'exact','public','walk','','1923',
'A marble memorial of 1923 on the courthouse lawn, with three figures: a woman, a doughboy of the First World War and a '
'Confederate soldier. Its plaques honour the women of the Confederacy and the World War, the county\'s sons of the World War '
'and "the men who wore the grey". A later metal plaque at the base names county servicemen lost in the Second World War.',
look='In the northwest corner of the courthouse lawn, on a paved square: three marble figures on pedestals round a tall tablet '
'topped by a spread eagle.',
accn='On the lawn of the county courthouse (county property) at Castleman and Hayden Streets, open to walk up to.',
links=[MD(14579),CRT],
brick='no',bcol='none',stars='2',
stone='TO THE MEN WHO WORE THE GREY AND WERE FAITHFUL TO THE END 1861-1865',stonew='A state survey photograph of 2012 shows these words on the Confederate soldier\'s base; the National Register form quotes them'),

N('belzoni-post-office-1937','Belzoni Post Office','Belzoni','ms','post','standing',33.17644,-90.48723,'exact','view','walk','','1937',
'A Colonial Revival post office of 1937, built from a standard design of the Treasury\'s Supervising Architect, Louis A. Simon. '
'The state inventory says small-town post offices in Kentucky, Massachusetts, New York and Virginia used the same plan.',
look='At 30 Church Street: a one-story red brick building with a metal roof, a white cupola, tall windows and a pedimented '
'gable end with a half-round window.',
accn='A working post office. See it from the street; lobby hours are not checked.',
links=[MD(14580)],
brick='yes',bcol='red',stars='2',arch='Louis A. Simon',archw='The state inventory record: designed and built under the direction of Louis A. Simon, Supervising Architect of the Treasury'),

N('first-presbyterian-church-belzoni-1919','First Presbyterian Church','Belzoni','ms','worship','standing',33.18042,-90.48762,'exact','view','walk','','1919',
'A red brick church of 1919 with two square towers that end in battlements, like a small castle front.',
look='At 202 Pecan Street: a gable with a large arched three-part window between two towers, each with arched windows below '
'and a row of small openings under the battlements.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(14587)],
brick='yes',bcol='red',stars='3'),

N('first-united-methodist-church-belzoni-1927','First United Methodist Church','Belzoni','ms','worship','standing',33.17594,-90.48737,'exact','view','walk','','1927',
'A Neoclassical brick church of 1927 beside the courthouse, raised high above the street like a courthouse itself. '
'The cornerstone names S. P. Azwell as contractor.',
look='At 202 Castleman Street: four white columns and a pediment over a broad flight of steps flanked by two lamp posts, '
'with three rows of windows in red brick.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(14589),CRT],
brick='yes',bcol='red',stars='3',builder='S. P. Azwell',archw='The cornerstone, shown in a state survey photograph of 2008',
stone='BELZONI METHODIST CHURCH PASTOR — J. V. BENNETT CONTRACTOR — S. P. AZWELL CONST. SUPT. — R. L. EDWARDS 1927',
stonew='A state survey photograph of 2008 shows the cornerstone'),

N('st-thomas-episcopal-church-belzoni-1932','St. Thomas Episcopal Church','Belzoni','ms','worship','standing',33.17608,-90.48645,'exact','view','walk','','1932',
'A small Gothic church of dark brick, built in 1932.',
look='At 210 Castleman Street: a steep gable with a large pointed window, a gabled porch with a pointed wooden door, stepped '
'buttresses and a row of pointed windows down the side. Big old trees stand in front.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(14590)],
brick='no',bcol='dark',stars='2'),

N('coca-cola-bottling-plant-belzoni','Old Coca-Cola Bottling Plant','Belzoni','ms','industry','standing',33.17669,-90.48767,'exact','view','walk','','',
'An Art Deco bottling plant that still wears its name carved in stone. In a 2007 survey photograph a sign showed it in use '
'as an adult day care. The year it was built is not recorded.',
look='At 105 Church Street: a two-story brown brick building with a hip roof, a stone-framed centre door, stone panels '
'lettered "Coca-Cola" and a one-story brick wing.',
accn='See it from the street. Who uses it now is not checked.',
links=[MD(14591)],
brick='yes',bcol='red',stars='3'),

N('belzoni-old-city-hall-fire-station-jail-1928','Old Belzoni City Hall (Police Station)','Belzoni','ms','gov','standing',33.18011,-90.48898,'exact','view','walk','','1928',
'A Colonial Revival city building of 1928 that was Belzoni\'s first city hall, with the fire station and the jail in it. '
'The state inventory lists it as the police station.',
look='At 314 North Hayden Street, a two-story building. No photograph of its front was read.',
accn='A city building. See it from the street.',
links=[MD(2145882865)],
brick='?',stars='2',apart='bank-of-belzoni-city-hall: the 1928 city hall on Hayden Street and the older bank on Jackson Street that became city hall later are two buildings'),

N('belzoni-masonic-hall-1939','Belzoni Masonic Hall (Lodge No. 547)','Belzoni','ms','lodge','standing',33.17987,-90.48903,'site','view','walk','','1939',
'A two-story lodge hall of 1939 built for Belzoni Lodge No. 547, Free and Accepted Masons.',
look='At 120 Hayden Street. No photograph of its front was read; an aerial picture of 2025 shows a long building with a '
'rounded metal roof at the spot the state inventory marks.',
accn='See it from the street. Whether the lodge still meets here is not checked.',
links=[MD(14595)],
brick='?',stars='2'),

N('bank-of-belzoni-city-hall','Bank of Belzoni (City Hall)','Belzoni','ms','bank','standing',33.17790,-90.48924,'site','view','walk','','',
'A one-story Neoclassical bank building that became the city hall. The state inventory gives no date for it.',
look='At 102 West Jackson Street. No photograph of its front was read.',
accn='See it from the street. Whether the city still uses it is not checked.',
links=[MD(14584)],
brick='?',stars='2'),

N('belzoni-depot-catfish-museum','Belzoni Depot (Catfish Museum)','Belzoni','ms','rail','standing',33.17645,-90.48993,'exact','open','walk','','',
'The town\'s old railroad passenger depot, now the Catfish Museum and Visitors Center, which tells how Humphreys County came '
'to farm catfish. Wikipedia calls it a depot of the IB&B railroad. The state inventory lists a Yazoo and Mississippi Valley '
'passenger depot a few steps north, which may be a different building. No build date was found.',
look='A long low depot with a cross gable beside Magnolia Street, with sculptures outside.',
accn='111 Magnolia Street. A museum and visitor center; check the hours before going.',
hours='?',conf='mixed',
links=[MD(14585),W('Catfish Museum and Welcome Center'),L('Mississippi Delta Top 40: Catfish Museum','https://msdeltatop40.com/catfish-museum')],
brick='?',stars='2'),

N('turners-drug-store-block-belzoni','Turner\'s Drug Store Corner','Belzoni','ms','shop','standing',33.17745,-90.48879,'site','view','walk','','',
'A long old storefront block on Belzoni\'s main corner. In 1947 and 1948 Turner\'s Drug Store on this corner and the Easy Pay '
'Store across the street sponsored early blues radio: Sonny Boy Williamson and Elmore James played on the air from here, and '
'the drug store mixed a tonic called Tallyho that paid for the shows. When the block was built is not recorded.',
look='At South Hayden and East Jackson Streets: a one-story block with a patterned brick parapet full of small square vents, '
'painted a brown-pink in photographs of the 2010s. A Mississippi Blues Trail marker stands at the corner. Whether this is the '
'same building as the 1940s store is not proved by the marker.',
accn='A commercial building. Look from the sidewalk.',
links=[HM(77270,'Turner\'s Drug Store')],
brick='no',bcol='painted',stars='2'),

N('dr-joseph-higdon-house-belzoni','Dr. Joseph C. Higdon House','Belzoni','ms','house','standing',33.17803,-90.48625,'exact','view','walk','','c.1900',
'A house of about 1900 with a deep porch on white columns and an unusual roof of small dormers around a large central one.',
look='At 209 East Jackson Street: a one-and-a-half-story white house, a porch across the front, a big gabled dormer with a '
'three-part arched window and small low dormers on each side. In 2015 the yard and porch looked worn.',
accn='A private house. Look from the street only.',
links=[MD(2145893640)],
brick='no',stars='2'),

N('wister-gardens-belzoni','Wister Gardens','Belzoni','ms','park','standing',33.19647,-90.48412,'exact','open','walk','','1937',
'Fourteen acres of gardens that Frances and Wister Henry began in the late 1930s around their house, with a lake, an Italian '
'fountain over an artesian well and a six-sided wrought-iron gazebo.',
look='A white house with lacy ironwork along the porch and three dormers, brick paths through azaleas, daylilies and crape '
'myrtles, the fountain, the gazebo and Frances Lake.',
accn='1440 Highway 7, north of town. The gardens are open to the public, with no charge according to the state inventory; '
'they close for weddings and federal holidays. Phone 662-764-0019.',
hours='9am–5pm daily; closed for weddings and federal holidays',
links=[L('Wister Gardens','https://www.wistergardens.com/'),L('Wister Gardens: history','https://www.wistergardens.com/history'),MD(2117043274)],
brick='?',stars='3'),

# ---- Jaketown ----
N('jaketown-mounds-belzoni','Jaketown Mounds','Belzoni','ms','landmark','traces',33.23663,-90.48682,'site','view','drive','','c.1500 BC',
'Some of the oldest earthworks in the lower Mississippi Valley. People of the Poverty Point culture began the largest mound '
'around 1500 to 1350 BC, and later peoples built on it and added more until about AD 1600. Eighteen mounds were recorded; '
'three can still be seen, and others may lie under ten feet of flood silt. It is a National Historic Landmark.',
look='From the pull-off on Highway 7, about four miles north of Belzoni: a low mound under a thick clump of trees across the '
'field, and two state markers.',
accn='Private property. A sign at the pull-off says to view the site from there and not to trespass.',
th=[33.23673,-90.48608],thn='Mississippi Mound Trail pull-off on Highway 7',
links=[L('Mississippi Mound Trail: Jaketown Mounds','https://trails.mdah.ms.gov/jaketown'),HM(235137,'Jaketown Mounds'),HM(121110,'Jaketown Site'),W('Jaketown Site')],
brick='no',bcol='none',stars='3'),

# ---- Isola ----
N('isola-old-store-row','Isola\'s Old Store Row','Isola','ms','shop','standing',33.26200,-90.59190,'area','view','walk','','c.1910',
'The short main street of a Delta railroad town, lined with small one-story stores, at least one of two stories. The state '
'inventory recorded a dozen or so; one of them was already gone by 2005, and one is dated about 1910.',
look='Low flat-roofed store buildings facing each other across the street near Julia Street. From above (2025) most roofs are '
'whole, and one plot on the north side looks like walls with trees growing inside. No ground photograph was read.',
accn='See them from the street and sidewalk. The buildings are private.',
links=[MD(14601),MD(14608)],
brick='?',stars='2'),

N('isola-methodist-church-1926','Isola Methodist Church','Isola','ms','worship','standing',33.26308,-90.59330,'exact','view','walk','','1926',
'A one-story church of 1926 in Isola.',
look='At 117 West Edna Avenue. No photograph of it was read; from above it is a plain long building with a dark gabled roof.',
accn='A church. See it from the street; service times are not checked.',
links=[MD(14598)],
brick='?',stars='2'),

# ---- country ----
N('mount-arratt-church-deovolente','Mt. Arratt Church and Cemetery','Belzoni','ms','worship','standing',33.23349,-90.45112,'exact','view','drive','','c.1920',
'A small country church of about 1920 with its cemetery, in the fields north of Belzoni near the old Deovolente community.',
look='A small building alone in mown grass beside a gravel road. No ground photograph or description of it was read.',
accn='See it from the road. A church and burying ground; ask before walking in.',
links=[MD(2145887205)],
brick='?',stars='2'),
]

PIN_NOTES={
'belzoni-war-memorial-monument-1923':'On the paved square in the northwest corner of the courthouse lawn, where the National Register form places it; the white memorial shows there on a June 2025 aerial picture.',
'belzoni-post-office-1937':'On the post office roof at 30 Church Street on the aerial picture.',
'first-presbyterian-church-belzoni-1919':'On the church roof at Pecan Street on the aerial picture.',
'first-united-methodist-church-belzoni-1927':'On the church roof beside the courthouse parking lot on the aerial picture.',
'st-thomas-episcopal-church-belzoni-1932':'On the cross-shaped church roof at 210 Castleman Street on the aerial picture.',
'coca-cola-bottling-plant-belzoni':'On the hip roof of the two-story part, standing on a June 2025 aerial picture.',
'belzoni-old-city-hall-fire-station-jail-1928':'Address lookup of 314 North Hayden Street, on a building roof on the aerial picture.',
'belzoni-masonic-hall-1939':'State inventory point, on a long building with a metal roof on a June 2025 aerial picture; no ground photograph was read to confirm which building it is.',
'bank-of-belzoni-city-hall':'State inventory point on a building north of West Jackson Street on the aerial picture; no ground photograph was read.',
'belzoni-depot-catfish-museum':'On the long depot roof beside Magnolia Street on a June 2025 aerial picture.',
'turners-drug-store-block-belzoni':'On the store block southeast of Hayden and Jackson Streets, by the Blues Trail marker\'s position.',
'dr-joseph-higdon-house-belzoni':'Address lookup of 209 East Jackson Street, on the house roof on the aerial picture.',
'wister-gardens-belzoni':'On the house inside the gardens, seen on a June 2025 aerial picture.',
'jaketown-mounds-belzoni':'On the wooded mound west of Highway 7 on a June 2025 aerial picture; the parking point is the gravel pull-off, which matches the marker position.',
'isola-old-store-row':'On the main street between the two lines of stores on a June 2025 aerial picture; the pin covers the row, not one building.',
'isola-methodist-church-1926':'On the church roof at West Edna Avenue on a June 2025 aerial picture.',
'mount-arratt-church-deovolente':'State inventory point, on a building in a grass lot on a June 2025 aerial picture.',
}
