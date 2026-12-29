#!/usr/bin/env python3
# Columbia County, Arkansas (Magnolia, Waldo, McNeil, Bussey, Atlanta, Calhoun, Spotville), batch ar_awgk, December 28, 2026.
# Sources: National Register records and nomination forms, the Encyclopedia of Arkansas, Southern Arkansas University's news
# page and Wikimedia Commons photographs. Pins were looked at on 2025 aerial pictures.
from data_b import N

def L(t,u): return [t,u]
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def REC(n,t): return L('National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')

BATCH={'key':'ar_awgk','label':'Arkansas: Columbia County','added':'2026-12-28 06:12'}

PLACES=[
N('magnolia-downtown-square','Downtown Magnolia and the Courthouse Square','Magnolia','ar','town','standing',33.26655,-93.24085,'area','public','walk','','1899–1958',
'The county seat was laid out in 1853 and its stores face the courthouse on all four sides. Fourteen brick buildings went up around the '
'square between 1900 and 1904. The oldest is thought to be 111 South Court Square, built in 1899 for a drugstore. The oil boom that '
'began in 1938 brought a second round of building, including the Magnolia Inn of 1947 and the five-story McAlester Building of 1949.',
look='One and two story brick fronts around the courthouse lawn. The Columbia County Bank of 1908, at 105 South Court Square, has a '
'mosaic tile floor in its recessed front porch. Large painted murals cover some side walls.',
accn='The square and its sidewalks are public city streets around the county courthouse, with street parking. The stores are private businesses.',
links=[FORM('0513325e-17fa-4017-abb9-62f7ccaef630','Magnolia Commercial Historic District'),EOA('magnolia-855','Magnolia')],
brick='some',bcol='mixed',stars='3'),

N('columbia-county-old-jail','Old Columbia County Jail','Magnolia','ar','jail','standing',33.26566,-93.24164,'exact','view','walk','','1930–1931',
'A county jail drawn to look like an Italian palace. The Little Rock architects Thompson and Harding designed it, C. A. and J. M. O\'Neil '
'of Hope built it for $48,900, and the first prisoners crossed the street from the 1894 jail in June 1931. Most of the cells are on the '
'second floor. The county sold it as surplus in 2006. A buyer announced plans for a small hotel in 2018, but the building was still empty '
'in 2025, and in 2026 Preserve Arkansas named it one of the state\'s most endangered places. The National Register form dates it to about '
'1920; the Encyclopedia of Arkansas gives the 1930 contract and the 1931 finish.',
look='Cream brick with a tile roof edge, a porch of three round arches on thin stone columns, carved shell ornaments over the windows '
'and gargoyles at the corners of the porch.',
accn='At the southwest corner of South Jefferson and West Calhoun streets. Privately owned, empty and fenced when photographed in 2015: '
'look from the sidewalk.',
links=[EOA('columbia-county-jail-20303','Columbia County Jail'),FORM('59b68caf-4683-421f-b2af-9f1e8945c7a2','Columbia County Jail')],
brick='no',bcol='buff',arch='Thompson & Harding',builder='C. A. and J. M. O\'Neil',archw='The Encyclopedia of Arkansas and the National Register form',conf='mixed',stars='3'),

N('frog-level-bussey','Frog Level','Bussey','ar','mansion','standing',33.27890,-93.35351,'exact','view','drive','','1852–c. 1854',
'The planter William Frazier, born in Ireland in 1805, built this house as Columbia County was being formed. A young lawyer suggested the '
'name for the crowds of frogs in the bottoms nearby. The first county court met in March 1853 at a store a short way off. The house stood '
'deserted for some years and was later restored.',
look='A white two-story house with a two-story portico, four columns below and four above, an upstairs gallery and a tall brick chimney '
'at each end.',
accn='A private house off County Road 27 near Bussey. Look from the road as far as the trees allow; do not go up the drive.',
links=[FORM('f5a280ee-f4a2-4087-8de9-8eb55bc5c238','Frog Level'),EOA('columbia-county-758','Columbia County')],
brick='some',bcol='red',builder='William Frazier',archw='The National Register form and record',stars='3'),

N('w-h-allen-house-spotville','W. H. Allen House','Spotville','ar','farm','standing',33.19213,-93.02380,'exact','view','drive','','1873, enlarged 1907',
'W. H. Allen built four rooms with an open passage through the middle in 1873, with lumber hauled from Camden by ox wagon. In 1907 his '
'son added five rooms, closed in the passage and put the long porch across the front, using timber sawn at a water-powered mill a mile '
'down the road. The family also ran a general store here. The Allens still held the house when it was listed in 1976.',
look='A broad porch with slender turned posts and scroll brackets, and two front gables covered in diamond-shaped shingles.',
accn='A private house off Arkansas 98 northwest of Spotville: look from the road.',
links=[FORM('4a8c11b4-0bf5-44e0-81cc-adac8a752352','W. H. Allen House'),REC('76000395','Allen, W. H., House')],
brick='some',bcol='red',builder='W. H. Allen',archw='The National Register form and record',stars='2'),

N('william-h-smith-house-atlanta-ar','William H. Smith House','Atlanta','ar','house','standing',33.12010,-93.05358,'exact','view','drive','','c. 1857',
'A Greek Revival house from before the Civil War, framed with braces and put together with square nails. Local tradition says William H. '
'Smith and his brother built two houses alike, and two churches alike because they were of different religions, and that one of the houses '
'served as a hospital for wounded Confederates. The National Register form calls this house the only visible link left to Atlanta\'s '
'first years.',
look='A one-story white house with a gabled porch in the middle and a wide band of trim running all the way round under the roof.',
accn='A private house set about 400 feet back from the meeting of Arkansas 98 and County Road 85: look from the road.',
links=[FORM('25a5dc12-617f-4202-add9-cd0285a4c3f5','William H. Smith House'),REC('92001630','Smith, William H., House')],
brick='some',bcol='red',stars='2'),

N('couch-marshall-house-magnolia','Couch-Marshall House','Magnolia','ar','house','standing',33.26480,-93.24486,'exact','view','walk','','c. 1840, enlarged c. 1890',
'It began as a small Greek Revival cottage and grew, about 1890, into a long rambling house for Thomas G. Couch, who had gone into the '
'grocery business in town. The National Register form calls it the best house of its kind left in Magnolia.',
look='Two tall pointed wall gables, a porch with turned posts and jigsawn trim, and four brick flues.',
accn='505 West Monroe Street. A private house: look from the street.',
links=[FORM('12fa8ab9-7209-4883-996c-7c13703fb41f','Couch-Marshall House')],
brick='no',stars='2'),

N('dr-longino-house-magnolia','Dr. H. A. Longino House','Magnolia','ar','house','standing',33.26688,-93.24323,'exact','view','walk','','1910',
'Built for a physician who came to Magnolia in 1892 and became a partner in a drugstore. Eugene C. Seibert of the Texarkana firm Witt, '
'Seibert and Halsey designed it, mixing formal symmetry with the newer Craftsman taste.',
look='Salmon-colored brick with brick corner blocks, a red clay tile roof with ridge crests, and a deep front porch on brick piers that '
'runs out into a covered drive.',
accn='317 West Main Street, just west of the courthouse square. A private house: look from the sidewalk.',
links=[FORM('884c2ebb-c24e-4bfd-ae57-de61d8848fbd','Longino House')],
brick='yes',bcol='red',arch='Witt, Seibert & Halsey',archw='The National Register form',stars='2'),

N('kate-turner-house-magnolia','Kate Turner House','Magnolia','ar','house','standing',33.26701,-93.24826,'exact','view','walk','','1904',
'J. W. Turner, who owned a hardware company, and Kate Kelso Turner built on land her father gave her. Local carpenters worked from '
'plans by the Texarkana architects Sidney and Stewart, and the town paper called it one of the handsomest and costliest homes in Magnolia.',
look='A rounded corner bay capped by a bell-shaped roof like a small tower, a steep hip roof with gables, and a porch that sweeps round '
'the front and side.',
accn='709 West Main Street. A private house: look from the sidewalk.',
links=[FORM('7c372e8d-0202-45a4-8513-aeda5c8e89cc','Kate Turner House')],
brick='no',arch='Sidney & Stewart',archw='The National Register form',stars='3'),

N('rushton-clinic-magnolia','Rushton Clinic','Magnolia','ar','civic','standing',33.26908,-93.24062,'exact','view','walk','','1938',
'A small Art Moderne doctor\'s office built in 1938 for Dr. Joe Rushton. It was still in use as an eye clinic when it was listed in 2013.',
look='Buff brick under a pale stone coping, glass block at the corners and round the entrance, and a front door with a round porthole window.',
accn='219 North Washington Street, at East North Street. A private office: look from the street.',
links=[FORM('f29450d2-1617-4d0a-b05b-7549c0607bff','The Rushton Clinic')],
brick='no',bcol='buff',stars='2'),

N('magnolia-colored-school','Magnolia Colored School','Magnolia','ar','school','standing',33.26202,-93.24360,'exact','view','walk','','1940–1965',
'The campus where Black students of Magnolia went to school until integration closed it in 1969. A two-story brick school built in '
'1939 burned on January 26, 1948. The shop building and the home economics building of 1940 came through the fire, classes moved to '
'local churches, and the long high school building went up in 1948. The auditorium was added in 1965.',
look='A long low brick building with a small gable over the door, with the older shop and home economics buildings around it.',
accn='611 South Madison Street. The grounds were fenced when photographed in 2015: look from the street.',
links=[FORM('fdcd8b16-1ccc-4586-ac92-f77f57344527','Magnolia Colored School Historic District')],
brick='some',bcol='red',stars='2'),

N('alexander-ozmer-farmstead-sau','Alexander-Warnock and Ozmer Farmstead','Magnolia','ar','farm','standing',33.29272,-93.23815,'exact','view','walk','','c. 1855 and 1883',
'Two old farm houses moved onto the Southern Arkansas University campus and opened as a teaching farmstead in March 2020. Samuel '
'Alexander, from South Carolina, built the Alexander-Warnock House about 1855, a raised house with an open passage through the middle; '
'it stood in the woods northeast of town until it was moved here. Henry Ozmer built his board-and-batten house in 1883 and lived in it '
'until 1941; it was moved in 1982 to save it from being built around.',
look='Two frame houses with open breezeways. The Alexander house sits high on piers. The Ozmer house is board and batten inside and '
'out, with brick chimneys at both ends. A barn for the university\'s mule stands with them.',
accn='On the university campus off North Washington Street. See the houses from outside; no page read gives hours for going inside.',
links=[L('Southern Arkansas University: the farmstead dedicated','https://web.saumag.edu/news/2020/sau-dedicates-historic-farmstead-and-learning-center-preserving-ancestral-homes/'),
FORM('fe1f31bd-d6e1-4ef7-8cb6-8a72ee39c667','Ozmer House'),FORM('2f64272c-a28a-4fa5-a369-4e6f4ab71db6','Old Alexander House')],
brick='some',bcol='red',name2='Old Alexander House and Ozmer House',stars='3'),

N('sau-greek-amphitheatre','Greek Amphitheatre','Magnolia','ar','theatre','standing',33.28923,-93.23432,'exact','public','walk','','1936–1938',
'The class of 1936 and the National Youth Administration built this open-air theatre as a class gift to the college. It was needed to stage '
'the Greek play Antigone for the Arkansas centennial on May 14, 1936, when the actor playing Antigone delivered her last speech from '
'the top of the middle columns, before the stage was finished.',
look='A concrete oval about 103 feet across, with tiers of seats facing a stage set with three groups of fluted columns. Students\' names '
'are cut into the stage floor.',
accn='Open-air, on the southeast corner of the campus by East Lane Drive and East University Street. The ground belongs to Southern Arkansas University, a state university.',
links=[FORM('982e922e-ef52-4e3e-be25-5a4e22c4a7d0','Greek Amphitheatre')],
brick='no',arch='S. D. Dickinson',builder='National Youth Administration',archw='The National Register form and record',
stone='BUILT BY NATIONAL YOUTH ADMINISTRATION IN COOPERATION WITH A & M COLLEGE MAGNOLIA ARKANSAS 1937-1938',
stonew='The National Register form quotes the obelisk at the entrance',stars='3'),

N('overstreet-hall-sau','Overstreet Hall','Magnolia','ar','school','standing',33.28962,-93.23610,'exact','view','walk','','1941–1943',
'The main building of Southern Arkansas University, and the last thing the New Deal built on the campus. The Works Progress '
'Administration put it up in brick and concrete to be fireproof, with offices, classrooms, laboratories and an auditorium. It was '
'named in 1945 for Charles A. Overstreet, the school\'s first president.',
look='Three floors of red brick behind a tall portico of six plain Doric columns, with the name across the top and dormers in the roof.',
accn='At East University and North Jackson streets, on the university campus.',
links=[FORM('803740a6-a159-4c4a-8b6c-1b6279a71d42','Overstreet Hall')],
brick='yes',bcol='red',arch='Wittenberg & Delony',builder='Works Progress Administration',archw='The National Register form',stars='2'),

N('cross-and-nelson-halls-sau','Cross Hall and Nelson Hall','Magnolia','ar','school','standing',33.29038,-93.23680,'exact','view','walk','','1936',
'A pair of dormitories built at the same time by the Public Works Administration, Cross Hall for men and Nelson Hall for women. Both '
'have been changed somewhat since.',
look='Two-story L-shaped buildings of tan brick with parapets and the hall name over each door. This pin is on Cross Hall; Nelson Hall '
'is about 150 yards east.',
accn='On the Southern Arkansas University campus. See them from outside.',
links=[FORM('d29eb194-a43f-4dc2-b6f1-b2fb030c44b3','Cross and Nelson Hall Historic District')],
brick='no',bcol='buff',builder='Public Works Administration',archw='The National Register form',stars='2'),

N('harvey-c-couch-school-calhoun','Harvey C. Couch School','Calhoun','ar','school','standing',33.22010,-93.15380,'exact','view','drive','','1928',
'Harvey C. Couch, who was born in Calhoun and went on to found the power company that became Arkansas Power and Light, gave $10,000 '
'for a new school for his home community. Richard Curzon designed it and Guy Wilson built it. Rolling doors divided the classrooms and '
'set off the stage.',
look='A one-story red brick school with a gabled porch, a fan window high in the front gable, wooden knee braces and three tall chimneys.',
accn='Northeast of the meeting of County Roads 11 and 25 in Calhoun. Privately owned: look from the road.',
links=[FORM('b540d373-8dbd-42ca-bf80-485e52953891','Harvey C. Couch School')],
brick='yes',bcol='red',arch='Richard Curzon',builder='Guy Wilson',archw='The National Register form',
stone='Calhoun Dist. No. 3 Harvey C. Couch School',stonew='The National Register form quotes the concrete sign over the entrance',stars='2'),

N('waldo-water-tower-ar','Waldo Water Tower','Waldo','ar','civic','standing',33.35320,-93.29329,'exact','view','walk','','1935–1936',
'A steel water tank on four legs, put up by the Pittsburgh Des Moines Steel Company with help from the Public Works Administration. It '
'was still in service when it was listed in 2007.',
look='A tank with a cone roof and a walkway round its bowl-shaped bottom, painted with the name of the town.',
accn='Behind Waldo City Hall. Look from the street; the tower is a working part of the town water system.',
links=[FORM('271c066a-1e7b-4335-9655-0193a1e5d38e','Waldo Water Tower'),EOA('waldo-columbia-county-856','Waldo')],
brick='no',builder='Pittsburgh Des Moines Steel Company',archw='The National Register form and record',stars='2'),

N('mcneil-overpass','McNeil Overpass','McNeil','ar','bridge','standing',33.34828,-93.20078,'exact','view','drive','','1936–1937',
'A concrete highway bridge that carries U.S. 79 over the railroad just east of McNeil, built to take traffic off two grade crossings in the '
'middle of town. John William Hecker of Camden had the contract. It is 302 feet long with seven spans.',
look='Low concrete railings pierced by shallow arched openings, with a metal plaque at the ends naming the railway, the contractor and 1936.',
accn='A working highway bridge on U.S. 79. See it from a safe spot off the road; do not stop on the bridge.',
links=[EOA('mcneil-overpass-20823','McNeil Overpass')],
brick='no',builder='John William Hecker',archw='The Encyclopedia of Arkansas',
stone='ST. L. S. W. RY. J.W. HECKER CONTRACTOR 1936',stonew='The Encyclopedia of Arkansas quotes the metal plaques set into the ends of the railings',stars='2'),
]

PIN_NOTES={
 'magnolia-downtown-square':'Pin is on the south side of the courthouse square.',
 'columbia-county-old-jail':'Pin is on the jail building, seen on the 2025 aerial picture.',
 'frog-level-bussey':'Pin is on the house, seen on the 2025 aerial picture.',
 'w-h-allen-house-spotville':'Pin is on the house at the listed position, seen on the 2025 aerial picture.',
 'william-h-smith-house-atlanta-ar':'Pin is on the house, a little west of the listed position, seen on the 2025 aerial picture.',
 'couch-marshall-house-magnolia':'Pin is on the house, placed from the street address and checked on the 2025 aerial picture.',
 'dr-longino-house-magnolia':'Pin is on the house, placed from the street address and checked on the 2025 aerial picture.',
 'kate-turner-house-magnolia':'Pin is on the house, placed from the street address and checked on the 2025 aerial picture.',
 'rushton-clinic-magnolia':'Pin is on the building, placed from the street address and checked on the 2025 aerial picture.',
 'magnolia-colored-school':'Pin is on the long school building, seen on the 2025 aerial picture.',
 'alexander-ozmer-farmstead-sau':'Pin is between the two houses at the farmstead, seen on the 2025 aerial picture.',
 'sau-greek-amphitheatre':'Pin is in the pine grove where the curved edge of the theater shows on the 2025 aerial picture.',
 'overstreet-hall-sau':'Pin is on the building, checked on the 2025 aerial picture.',
 'cross-and-nelson-halls-sau':'Pin is on Cross Hall, the western of the two, checked on the 2025 aerial picture.',
 'harvey-c-couch-school-calhoun':'Pin is on the school, seen on the 2025 aerial picture.',
 'waldo-water-tower-ar':'Pin is on the tank, seen on the 2025 aerial picture. The listed map point for it is about half a mile off.',
 'mcneil-overpass':'Pin is on the bridge over the tracks, seen on the 2025 aerial picture.',
}
