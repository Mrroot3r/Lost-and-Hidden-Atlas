#!/usr/bin/env python3
# Oktibbeha County, Mississippi (Starkville, the Mississippi State University campus and the country round them), batch
# ms_jzkw, December 26, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory
# (record pages and survey photographs), the National Register forms for the downtown district, the Greensboro Street
# district, the Textile Building, the Gay, Bell and Rogers houses and the Meadow Woods and Outlaw plantation houses, the
# Oktibbeha County Heritage Museum's own pages, the Historical Marker Database and a 2009 article in The Reflector. Every
# pin was looked at on a US aerial; no place was visited.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NOM(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)

BATCH={'key':'ms_jzkw','label':'Mississippi: Oktibbeha County','added':'2026-12-26 23:46'}

PLACES=[
N('downtown-starkville','Downtown Starkville historic district','Starkville','ms','town','standing',33.46385,-88.81520,'site','public','walk','','c.1874–1962',
'The old business blocks of Starkville, laid out in 1835 when it was picked as the county seat. The railroad arrived in 1874, and '
'most of the commercial buildings went up between the late 1880s and the early 1900s with money from cotton, farming and later '
'dairying. The district was listed on the National Register in 2012.',
look='One to three story masonry fronts along Main Street and the side streets. Look for the former People\'s Savings Bank of 1919 '
'with its two Ionic columns at 200 East Main, the brick theatre and Masonic hall of 1931 at 101 West Main, the old State Theatre with '
'its tall upright sign at 217 East Main, the small City Hall of about 1901 at 108 South Lafayette, and the 1926 Hotel Chester. The '
'county courthouse is from 1963–64.',
accn='See it from the public sidewalks of Main Street and the streets around it. The buildings are businesses and private property.',
links=[DIST(225,'Downtown Starkville'),MD(24421,'State inventory: People\'s Savings Bank'),MD(24426,'State inventory: Rex Theatre and Masonic Temple'),MD(33205,'State inventory: Old City Hall')],
brick='some',bcol='mixed',stars='3'),

N('first-baptist-church-starkville-old-sanctuary','First Baptist Church, old sanctuary','Starkville','ms','worship','standing',33.46244,-88.81551,'exact','view','walk','','1889',
'A Gothic Revival brick church of 1889, built for $12,000 in place of a frame church of 1842. The church\'s own anniversary booklet '
'says it was patterned after the Baptist church at West Point. Flat-roofed wings added in the 1920s were later taken off again.',
look='A dark red brick front at the top of a broad flight of steps: a tall square tower on the left, a lower turret on the right, a '
'round window above a wide pointed doorway and smaller round windows beside it. The newer sanctuary with the white steeple stands '
'next door. The interior was not checked.',
accn='106 East Lampkin Street, at Lafayette Street. Church property; see it from the sidewalk.',
links=[MD(33208),L('Historical marker: First Baptist Church','https://www.hmdb.org/m.asp?m=140704'),DIST(225,'Downtown Starkville')],
brick='yes',bcol='red',stars='3'),

N('church-of-the-resurrection-starkville','Church of the Resurrection (Episcopal)','Starkville','ms','worship','standing',33.46454,-88.81051,'exact','view','walk','','1913',
'A small brick Gothic Revival church of 1913. The National Register form says its design, like that of Grace Church in Okolona, is '
'based on St. Columb\'s Chapel in Jackson. About 2003 an apse was added at the south end and the entrance porch was enclosed.',
look='Red brick on a high bank above the street: a square tower with an open top over the door, pointed windows and a flight of steps '
'up from the sidewalk.',
accn='105 North Montgomery Street. Church property; see it from the sidewalk. Service times were not checked.',
links=[MD(24410),DIST(225,'Downtown Starkville')],
brick='yes',bcol='red',stars='2'),

N('first-methodist-church-starkville','First United Methodist Church','Starkville','ms','worship','standing',33.46306,-88.81810,'exact','view','walk','','1925',
'A large Neoclassical Revival church built in 1925. The state inventory notes that it looks much like the First Presbyterian Church '
'of the same years farther east.',
look='Red brick with a portico of tall white columns under a pediment, two rows of windows behind it, and a high flight of steps with '
'doors at ground level on either side.',
accn='200 West Lampkin Street. Church property; see it from the sidewalk.',
links=[MD(24418),DIST(225,'Downtown Starkville')],
brick='yes',bcol='red',stars='2'),

N('armory-city-hall-starkville','Old Armory and City Hall','Starkville','ms','gov','standing',33.46298,-88.81596,'exact','view','walk','','1939–1941',
'Built as a National Guard armory and city hall to a design by N. W. Overstreet and T. H. Johnson Jr., possibly as a WPA job. It '
'was the city hall from 1941 until 2015 and was made into the police station in 2017. It is a Mississippi Landmark. The dates '
'differ: the state inventory gives 1939–40 in one line and 1940–41 in another, and the downtown district form says about 1930.',
look='A plain Art Moderne front of pale stucco: a two-story middle with a round seal over the door and lower wings on each side, with '
'a barrel-vaulted roof behind.',
accn='101 East Lampkin Street. It is a working police station: see it from the street.',
links=[MD(35945),DIST(225,'Downtown Starkville')],
arch='N. W. Overstreet; T. H. Johnson Jr.',archw='The state inventory record names both as architects.',
brick='no',bcol='maybe',stars='2',conf='mixed'),

N('old-post-office-starkville','Old Starkville Post Office','Starkville','ms','post','standing',33.46364,-88.81331,'exact','view','walk','','1935',
'A Colonial Revival post office of 1935, built from a standard design of the Treasury\'s architects under Louis A. Simon that was '
'also used in towns such as Haddonfield, New Jersey, and Worthington, Minnesota. It was turned into a shop after the post office '
'moved out.',
look='One story of red brick on a raised base, with a slate hip roof, brick corner blocks, a broken pediment over the door and tall '
'windows of 24 panes. The 1935 cornerstone is at the right corner. The National Register form mentions a coloured tile floor in the '
'entrance.',
accn='302 East Main Street. A private business building now; see it from the sidewalk.',
links=[MD(25823),DIST(225,'Downtown Starkville')],
arch='Louis A. Simon',archw='The state inventory and the cornerstone as quoted in the downtown National Register form name Simon as supervising architect.',
stone='HENRY MORGENTHAU JR / SECRETARY OF THE TREASURY / JAMES A FARLEY / POSTMASTER GENERAL / LOUIS A SIMON / SUPERVISING ARCHITECT / NEAL A MELICK / SUPERVISING ENGINEER / 1935',
stonew='Quoted in the Downtown Starkville National Register form.',
brick='yes',bcol='red',stars='2'),

N('mobile-ohio-depot-museum-starkville','Old Mobile & Ohio Depot (Oktibbeha County Heritage Museum)','Starkville','ms','rail','standing',33.46015,-88.80747,'exact','open','drive','','c.1874–c.1890',
'A small frame railroad depot that has housed the county\'s history museum, founded in 1976. The museum says the depot was built in '
'1874 for the Mobile and Ohio Railroad; the state inventory, which calls it a GM&O depot, dates it about 1890.',
look='A gray one-story depot with wide eaves and a ramp up to the porch. Inside are exhibits on Native American and early county '
'history, the Civil War, aviation, home life, schools and churches.',
accn='206 Fellowship Street, across from the cemetery. Admission is free and donations are welcome. Tours can be arranged.',
hours='Tue–Thu 10–5',
links=[L('Oktibbeha County Heritage Museum: visit','https://www.oktibbehaheritagemuseum.com/visit'),L('Museum history','https://www.oktibbehaheritagemuseum.com/museum-history'),MD(33207)],
brick='no',stars='2',conf='mixed'),

N('borden-condensery-starkville','Borden milk condensery (Central Station)','Starkville','ms','industry','standing',33.46209,-88.81132,'exact','view','walk','','1926',
'The Borden Company opened this milk condensing plant in April 1926. The state marker says it brought more than 1,200 dairy farms '
'and milk distributing operations to the county. It closed in 2005, was sold in 2009 and was rebuilt as Central Station, with '
'shops, offices and a restaurant.',
look='The long old factory block between Lampkin Street and the railroad, two stories, with the state historical marker on South '
'Montgomery Street. A 2009 article described exposed brick and cedar beams. How much of the old front shows today was not checked.',
accn='At Lampkin and Montgomery Streets. Private commercial building; businesses inside keep their own hours, not checked.',
links=[L('Historical marker: The Borden Milk Plant','https://www.hmdb.org/m.asp?m=102644'),L('The Reflector (2009): Old place, new face','https://reflector-online.com/?p=17791'),MD(24417)],
brick='?',stars='2'),

N('old-starkville-high-school','Old Starkville High School (Greensboro Center)','Starkville','ms','school','standing',33.46169,-88.82208,'exact','view','walk','','1927',
'The Jacobean Revival high school of 1927, designed by C. H. Lindsley. It later served as the middle school and is now called the '
'Greensboro Center. It is a Mississippi Landmark and the chief building of the Greensboro Street Historic District. Its present '
'use was not checked.',
look='A long brick school on a raised basement, with a stone entrance bay between two eight-sided towers with notched tops, a pointed '
'arch over the door, a curved gable above and diamond patterns in the brickwork of the end pavilions.',
accn='401 Greensboro Street. See it from the street; whether the grounds are open was not checked.',
links=[MD(24445),DIST(104,'Greensboro Street')],
arch='C. H. Lindsley',archw='The state inventory record names Lindsley as architect.',
brick='yes',bcol='red',stars='2'),

N('textile-building-msu','Textile Building, Mississippi State University','Starkville','ms','school','standing',33.45247,-88.78664,'exact','view','drive','','1900',
'Built in 1900 for the college\'s short-lived Textile School and made to look like a cotton mill of its day. The North Carolina mill '
'engineer Daniel A. Tompkins drew the plans. It was later the Industrial Education Building, and the state inventory calls it the '
'oldest academic building left on campus.',
look='A long two-story brick block with a pair of square four-story towers in the middle, tiled tower roofs and terra cotta and stone '
'trim. Between the towers is a porch of three arches on stone columns with the state seal above.',
accn='On the university campus. See it from the campus walks; the inside and visitor parking rules were not checked.',
links=[MD(24687),NOM(24687,'Textile Building'),W('Textile Building (Starkville, Mississippi)')],
arch='Daniel A. Tompkins',archw='The National Register form, quoting a newspaper of April 1900, says Tompkins furnished the plans.',
brick='yes',bcol='red',stars='3'),

N('lee-hall-msu','Lee Hall, Mississippi State University','Starkville','ms','school','standing',33.45485,-88.78895,'exact','view','drive','','1909–1910',
'Built in 1909–10 to a design by R. H. Hunt and Company and named for Stephen D. Lee, the college\'s first president. It is a '
'Mississippi Landmark.',
look='A big red brick hall facing the Drill Field, with a columned entrance in the middle, projecting end wings and a tall slate roof.',
accn='On the university campus. See it from the campus walks; the inside and visitor parking rules were not checked.',
links=[MD(24690)],
arch='R. H. Hunt',archw='The state inventory record names R. H. Hunt & Company.',
brick='yes',bcol='red',stars='2'),

N('perry-cafeteria-msu','Perry Cafeteria, Mississippi State University','Starkville','ms','school','standing',33.45456,-88.79107,'exact','view','drive','','1921',
'A Gothic Revival dining hall of 1921 by the architect Theodore C. Link. It is a Mississippi Landmark.',
look='A very long, low hall of brick under a steep slate roof, with a pointed stone doorway, a heavy wooden door and gables with '
'arched windows.',
accn='On the university campus. See it from the campus walks; what it is used for now and whether it is open were not checked.',
links=[MD(24694)],
arch='Theodore C. Link',archw='The state inventory record names Link as architect.',
brick='yes',bcol='red',stars='3'),

N('ymca-building-msu','Old Y.M.C.A. Building, Mississippi State University','Starkville','ms','school','standing',33.45575,-88.78990,'exact','view','drive','','1914',
'The college Y.M.C.A. building of 1914, designed by N. W. Overstreet. The state inventory calls its style Prairie. It is a '
'Mississippi Landmark.',
look='Red brick with deep porches on two floors held by square brick piers, wide eaves, a shaped parapet on top and arched openings at '
'ground level.',
accn='On the university campus. See it from the campus walks; the inside and visitor parking rules were not checked.',
links=[MD(24693)],
arch='N. W. Overstreet',archw='The state inventory record says Overstreet designed it, as a member of Overstreet, Spencer & Paine.',
brick='yes',bcol='red',stars='2'),

N('old-dairy-building-msu','Old Dairy Building (Middleton Hall)','Starkville','ms','school','standing',33.45462,-88.78675,'exact','view','drive','','1905',
'The college dairy building of 1905, designed by R. H. Hunt and later used by the ROTC as Middleton Hall. It is a Mississippi '
'Landmark.',
look='A two-story red brick Colonial Revival building. Set in the wall is a stone that names the building, the year, the college '
'president, the architect, the builder and the superintendent.',
accn='On the university campus. See it from the campus walks; the inside and visitor parking rules were not checked.',
links=[MD(24692)],
arch='R. H. Hunt',builder='N. N. Christopher',archw='The stone on the building, as photographed for the state inventory, and the inventory record.',
stone='DAIRY BUILDING / ERECTED IN 1905 / J.C. HARDY, PRESIDENT / R.H. HUNT, ARCHITECT / N.N. CHRISTOPHER, BUILDER / C.E. ARD, SUPERINTENDENT',
stonew='A state inventory photograph of the stone on the building, taken February 2012.',
brick='yes',bcol='red',stars='2'),

N('mobile-ohio-depot-msu','Campus Mobile & Ohio Depot','Starkville','ms','rail','standing',33.45220,-88.78785,'exact','view','drive','','1928',
'The Mobile and Ohio Railroad\'s depot of 1928 on the edge of the college campus, later used by the university\'s Stennis '
'Institute. It is a Mississippi Landmark.',
look='A long one-story depot with a broad hip roof and deep eaves on brackets, pale stucco walls above a red brick base, and a brick '
'plaza beside it.',
accn='On the university campus. See it from outside; present use and visitor parking rules were not checked.',
links=[MD(24697)],
brick='some',bcol='red',stars='2'),

N('gay-house-starkville','C. E. Gay House','Starkville','ms','house','standing',33.45760,-88.81558,'exact','view','walk','','c.1895',
'A two-story Queen Anne frame house of about 1895 on a wooded hilltop corner. The National Register form (1990) counts it among '
'the few Queen Anne houses left in town.',
look='A porch on turned and chamfered posts wrapping around the front and side, jigsawn brackets and gable boards, scalloped '
'shingles, a two-story bay and two brick chimneys with stepped caps.',
accn='110 East Gillespie Street. A private home: look from the street only.',
links=[MD(24503),NOM(24503,'C. E. Gay House')],
brick='some',bcol='red',stars='3'),

N('robert-bell-house-starkville','Robert Bell House (Bell-Carpenter House)','Starkville','ms','house','standing',33.43744,-88.81715,'exact','view','drive','','c.1838',
'A two-story, five-bay frame farmhouse of about 1838, from the first years of settlement in the county. It stood empty from 1888 '
'to 1915, was repaired in 1923 and was restored in 1992. It once headed a farm of 560 acres; newer houses now surround it.',
look='A plain Greek Revival front with an end chimney at each side, a one-story porch on square columns and a narrow upper porch over '
'the middle of it. The National Register form says the form of porch is rare in Mississippi.',
accn='1280 Old Highway 25, South. A private home: look from a public road only. How much shows from the road was not checked.',
links=[MD(24415),NOM(24415,'Bell House')],
brick='?',stars='2'),

N('emma-ed-rogers-house-starkville','Emma and Ed Rogers House','Starkville','ms','house','standing',33.40333,-88.85676,'exact','view','drive','','c.1880–1885',
'A small frame farm cottage of about 1885 (the state inventory also says about 1880), with three rooms and a centre hall. It was '
'listed on the National Register in 2017 with 26 acres.',
look='A one-story L-shaped cottage on brick piers with a metal roof, a porch in the angle of the L and a brick chimney at one end. '
'State survey photographs of 2013 show bare weathered boards; a 2022 photograph shows the trim painted green.',
accn='On Longview Road near its corner with Highway 25, southwest of Starkville. Private land: look from the public road only.',
links=[MD(2145889427),NOM(2145889427,'Emma and Ed Rogers House')],
brick='some',bcol='red',stars='2'),

N('meadow-woods-plantation-house','Meadow Woods plantation house','Starkville','ms','house','standing',33.36690,-88.76010,'exact','view','drive','','1839–1841',
'A two-story frame house in the Federal and Greek Revival manner, built as the centre of a large cotton plantation worked by '
'enslaved people. The state inventory dates it 1839 and the National Register form (2001) 1839–41. The form says houses from '
'before the Civil War are rare in this county.',
look='Five bays with a two-story centre porch on wooden Doric columns, wide double doors on both floors, an L-shaped plan and brick '
'chimneys. The form says shrubs and trees screen the house from the road.',
accn='2479 Oktoc Road, about six miles south of Starkville. A private home: look from the road only, and do not enter the drive.',
links=[MD(24711),NOM(24711,'Meadow Woods')],
brick='?',stars='2'),

N('outlaw-plantation-house-oktoc','Dossey A. Outlaw plantation house','Starkville','ms','house','standing',33.38806,-88.76939,'exact','view','drive','','c.1833–1836',
'A two-story frame house built for Dossey A. Outlaw on newly taken Choctaw land, by some of the same enslaved carpenters and brick '
'masons who worked on Meadow Woods, down the road. The state inventory dates it about 1833, the National Register form (2002) '
'about 1836. Also called the Outlaw-Page House.',
look='White clapboards and green shutters behind a brick walk, a two-story centre porch on wooden Doric columns, a wide double door '
'in a frame carved with chevrons under a fan-like panel, and an old grove of cedars, oaks and crape myrtles.',
accn='6149 Oktoc Road, south of Starkville. A private home: look from the road only. How much shows from the road was not checked.',
links=[MD(24710),NOM(24710,'Outlaw Plantation')],
brick='?',stars='2'),
]

PIN_NOTES={
'downtown-starkville':'The pin is on Main Street near the courthouse, in the middle of the district.',
'first-baptist-church-starkville-old-sanctuary':'The state inventory point at Lampkin and Lafayette Streets, looked at on a current aerial.',
'church-of-the-resurrection-starkville':'The state inventory point on North Montgomery Street, looked at on a current aerial.',
'first-methodist-church-starkville':'The state inventory point on West Lampkin Street, looked at on a current aerial.',
'armory-city-hall-starkville':'The state inventory point on East Lampkin Street, looked at on a current aerial.',
'old-post-office-starkville':'The state inventory point on East Main Street, looked at on a current aerial.',
'mobile-ohio-depot-museum-starkville':'The state inventory point on Fellowship Street, looked at on a current aerial.',
'borden-condensery-starkville':'The state inventory point by Lampkin and Montgomery Streets; a long building stands there on a current aerial.',
'old-starkville-high-school':'The state inventory point; on a current aerial it lies on the school building.',
'textile-building-msu':'The state inventory point on campus, looked at on a current aerial.',
'lee-hall-msu':'The state inventory point on campus, looked at on a current aerial.',
'perry-cafeteria-msu':'The state inventory point on campus, looked at on a current aerial.',
'ymca-building-msu':'The state inventory point on campus, looked at on a current aerial.',
'old-dairy-building-msu':'The state inventory point on campus, looked at on a current aerial.',
'mobile-ohio-depot-msu':'The state inventory point on campus, looked at on a current aerial.',
'gay-house-starkville':'The state inventory point; on a current aerial a house stands there among trees.',
'robert-bell-house-starkville':'The state inventory point; on a current aerial the old house stands in trees among newer houses.',
'emma-ed-rogers-house-starkville':'The state inventory point; a small roof shows there on a current aerial, north of Longview Road.',
'meadow-woods-plantation-house':'The state inventory point lay on the road. The pin is moved to the L-shaped house west of the road, inside the land the National Register form describes.',
'outlaw-plantation-house-oktoc':'The mapped address of 6149 Oktoc Road; a house stands there on a current aerial. The state inventory point lay in a field.',
}
