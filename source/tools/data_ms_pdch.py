# December 26, 2026: Quitman County, Mississippi (batch ms_pdch), claimed by name with tools/choose.py --region ms.
# Sources opened: the MDAH Historic Resources Inventory records and survey photographs, the 2024 Marks Downtown Historic
# District nomination, MDAH's 2015 Mississippi Landmark report on the Marks Rosenwald school, the county's own pages at
# quitmancountyms.org, HMdb marker pages, and USDA aerial pictures of August 2025 to see what still stands.
from data_b import N
def L(t,u): return [t,u]
def M(k): return 'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%s&view=facts&y=900' % k
BATCH={'key':'ms_pdch','label':'Mississippi: Quitman County','added':'2026-12-26 21:39'}

PLACES=[
N('lambert-coaling-tower-ms','Lambert Coaling Tower','Lambert','ms','rail','standing',34.19820,-90.28252,'exact','view','drive','','c. 1926',
'A tall concrete tower standing over the railroad in Lambert, built to drop coal into steam locomotives. The county says an earlier one here was made of wood, that this concrete one went up in the early 1900s, and that it worked until the middle of the century, when diesel took over. The state inventory dates it to about 1926. The county notes that towers like this are often left because they cost so much to pull down.',
look='A rust-stained concrete shaft that steps up in stages to a narrow top, with small square openings, an arched passage at the foot where a track runs through, and a small flat-roofed room beside it. It was still standing in an aerial picture of August 2025.',
accn='Railroad property, between tracks. Look from the public street and stay off the tracks. The county gives the address as 640 Cutter Avenue.',
links=[L('Quitman County: Illinois Central Coaling Tower','https://quitmancountyms.org/illinois-central-coaling-tower/'),L('State inventory record 119-LMB-0007',M(2145893962))],
conf='mixed',brick='no',bcol='none',stars=4),

N('quitman-county-courthouse-marks-ms','Quitman County Courthouse','Marks','ms','gov','standing',34.25865,-90.27026,'exact','open','drive','','1910–1911',
'The courthouse put up after the county seat moved from Belen, where the old courthouse had burned in 1908. Leopold Marks, who gave the town its name, donated the land. It is a brick building with a row of eight tall columns and a low dome, and was made a Mississippi Landmark in 1990. '
'In the 1960s civil rights protesters marched here; a marker on the lawn says state troopers in riot gear met students and teachers with violence in 1968. The state inventory names W. Chamberlin & Company of Knoxville as architects; the National Register form says Walter W. Chamberlin\'s office of Birmingham.',
look='The words OBEDIENCE TO THE LAW IS LIBERTY across the top of the front, a second-floor iron balcony rail over the door, and on the west lawn a French 155 mm field gun of the First World War pattern.',
accn='A working county courthouse at 200 Chestnut Street. Office hours not checked. The county won $400,000 in state bonds for repairs, a lift and window restoration, so part of it may be under work.',
links=[L('State inventory record 119-MKS-0006.1',M(25760)),L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf'),L('Quitman County: courthouse bond','https://quitmancountyms.org/quitman-county-receives-400k-to-restore-historic-courthouse/')],
conf='mixed',brick='yes',bcol='red',hours='?',arch='W. Chamberlin & Company',builder='Falls City Construction Company',
archw='The state inventory: designed by W. Chamberlin & Company of Knoxville and built by Falls City Construction Company of Louisville. The National Register form places Chamberlin\'s office in Birmingham.',
stone='OBEDIENCE TO THE LAW IS LIBERTY',stonew='Read from the state inventory\'s photograph of the front, taken in 2016',stars=3),

N('savoy-hotel-marks-ms','Savoy Hotel (Marks Hotel)','Marks','ms','hotel','standing',34.25636,-90.27212,'exact','view','drive','','c. 1924',
'A three-story brick railroad hotel a few steps from the depot, built about 1924 to replace an earlier Savoy of about 1915. The National Register form says it served about 100 meals a day under J. M. Caruthers, who had managed the Memphis Country Club before buying the building. It was later called the Marks Hotel, and a service station was added to it as cars arrived.',
look='A flat red brick front three floors high with a stepped top. A survey photograph of 2022 shows it empty, with broken and boarded windows and a vine up one side.',
accn='Look from the street, at 405 Poplar Avenue. The owner was not checked. Do not go in.',
links=[L('State inventory record 119-MKS-0061.1',M(2145915311)),L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf'),L('Quitman County: Savoy Hotel','https://quitmancountyms.org/savoy-hotel/')],
brick='yes',bcol='red',stars=3),

N('marks-downtown-historic-district-ms','Marks Downtown Historic District','Marks','ms','town','standing',34.25680,-90.27085,'area','view','walk','','1910s–1970s',
'Marks is a small Delta county seat that grew up beside the Yazoo and Mississippi Valley Railroad, the line people called the Yellow Dog. It was incorporated in 1907 and became the county seat in 1911. The district, listed in 2024, takes in 88 buildings and structures, 67 of them counted as historic. '
'The tracks were the dividing line between Black and white Marks. In the 1960s there were sit-ins and marches here, and in May 1968 the Mule Train of the Poor People\'s Campaign set out from Marks for Washington.',
look='East and West Main Street, with one- and two-story storefronts; the old Masonic hall and bank at 200 East Main; the former Nobles Drug Store at 216 East Main; the old Pang family grocery at 136 West Main, one bay of which the form says was the front of Bob Young\'s Cafe, where the sit-ins were; the railroad depot; and the old cotton sheds below the water tower.',
accn='Public streets. The buildings are private or in other hands; look from the sidewalk. Some storefronts stand empty.',
links=[L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf'),L('Quitman County history','https://quitmancountyms.org/history/')],
brick='some',bcol='mixed',stars=2),

N('marks-rosenwald-school-ms','Marks Rosenwald High School','Marks','ms','school','standing',34.25507,-90.27807,'exact','view','drive','','1922',
'A one-story brick school for Black students, built in 1922 for $11,100, of which the Julius Rosenwald Fund gave $1,100. It had two classrooms beside a center hall and an auditorium with a stage. A state report of 2015 counted it as one of only 15 of Mississippi\'s 557 Rosenwald schools still standing. '
'Winter storms in 2015 brought down part of the auditorium wall and roof. It was braced, made a Mississippi Landmark that July, and the county says a first phase of restoration is finished.',
look='A low hip roof with a flat top, exposed rafter ends and an entrance framed by brick piers. The first windows and doors were taken out around 2005; photographs of 2014 show the brick painted. It was still standing in an aerial picture of August 2025.',
accn='On a school campus at about 450 Humphrey Avenue, owned by the county school district in 2015. Look from the street and ask the district before going onto the grounds.',
links=[L('State inventory record 119-MKS-0202.1',M(2145882918)),L('State Landmark report, 2015','https://www.apps.mdah.ms.gov/upload/rptdocs/prop/2145882918/Marks%20Rosenwald%20School.pdf'),L('Quitman County: Rosenwald School','https://quitmancountyms.org/rosenwald-school/')],
brick='no',bcol='painted',stars=2),

N('marks-ymv-depot-ms','Marks Y&MV Railroad Depot','Marks','ms','rail','standing',34.25700,-90.27254,'exact','view','drive','','c. 1915',
'The wooden depot of the Yazoo and Mississippi Valley Railroad, later part of the Illinois Central. The county owns it. It was last used as a restaurant, and a county funding sheet of 2024 calls it unusable as it stands, in fair to poor condition, and asks for money to restore it as a farmers market.',
look='A long low frame building beside the tracks with a shingled hip roof and deep eaves. The county sheet shows a sliding freight door and a transom still in the freight room. A 2022 photograph shows the walls covered in siding and a restaurant sign.',
accn='At 101 East Main Street. Look from the street; do not cross the tracks except at the road crossing.',
links=[L('State inventory record 119-MKS-0021',M(25763)),L('County depot funding sheet','https://quitmancountyms.org/wp-content/uploads/2024/05/Marks-Depot-Funding-Assistance-Flyer-1.pdf'),L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf')],
brick='no',bcol='none',stars=2),

N('citizens-bank-masonic-hall-marks-ms','Old Citizens Bank and Masonic Hall','Marks','ms','lodge','standing',34.25655,-90.27178,'exact','view','drive','','c. 1920',
'A two-story brick block that held the first Citizens Bank and Trust Company downstairs and the Marks Masonic lodge upstairs. The bank was started in 1917 and moved across the street in the 1930s. A sign on the front in a 2022 photograph reads The Village, by the (Re)claimed Project.',
look='A large square and compasses with the letter G set into the brick at the top of the stepped front, and an arched doorway with three keystones that leads upstairs.',
accn='At 200 East Main Street. Look from the sidewalk. Opening hours not checked.',
links=[L('State inventory record 119-MKS-0023',M(25762)),L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf')],
brick='yes',bcol='red',stars=2),

N('self-gin-cotton-sheds-marks-ms','Self Gin Company Cotton Sheds','Marks','ms','industry','ruins',34.25480,-90.27245,'exact','view','drive','','c. 1925–1930',
'What is left of the Self family\'s cotton business: a seed house of about 1925 and a cotton compress shed of about 1930, both of galvanized tin, below the Marks water tower. The gin itself is gone. The state survey calls the compress badly deteriorated.',
look='Two long tin buildings with gaps in their roofs, one with an open timber-framed end, and growth closing in. A concrete block that held the gin press stands at 515 Poplar Street, and an old Continental Gin Company steam engine, which the survey says probably came from here, is set out at 300 Cherry Street.',
accn='At East Walnut Street, numbers 101 and 188. Look from the street; do not go in. The owner was not checked.',
links=[L('State inventory record 119-MKS-0068',M(2145915323)),L('State inventory record 119-MKS-0072',M(2145915327)),L('National Register form, Marks Downtown','https://www.apps.mdah.ms.gov/nom/dist/1304.pdf')],
brick='no',bcol='none',stars=2),

N('eudora-ame-zion-church-marks-ms','Eudora A.M.E. Zion Church','Marks','ms','worship','standing',34.25450,-90.27481,'exact','open','drive','','c. 1911',
'The church where Dr. Martin Luther King Jr. spoke on March 18, 1968 to rally support for the Poor People\'s Campaign, and where Ralph Abernathy later met townspeople to plan a march on the courthouse. A state note says architects working on it date it to 1911, and that it was faced in brick in the 1960s or 1970s; the church\'s own sign says it was founded in 1919.',
look='A plain gabled church of red brick with a small porch over double doors and a long wing behind. A marker shaped like a wagon wheel, for the Mule Train, stands in front.',
accn='A working church on Martin Luther King Jr. Drive, just south of Humphrey Avenue.',
links=[L('State inventory record 119-MKS-0204',M(2145910330)),L('HMdb: Eudora A.M.E. Zion Church marker','https://www.hmdb.org/m.asp?m=253733'),L('Quitman County: Eudora church','https://quitmancountyms.org/eudora-ame-zion-church/')],
conf='mixed',brick='yes',bcol='red',hours='Sunday school 9:45, worship 11:00 (church sign, 2024 photo)',stars=2),

N('marks-methodist-church-ms','Marks Methodist Church','Marks','ms','worship','standing',34.25711,-90.26879,'exact','view','drive','','c. 1930',
'A brick church on East Main Street, dated by the state inventory to about 1930.',
look='A steep front gable of red brick with three tall pointed windows, an arched doorway in a smaller gable, and beside it an open metal bell tower topped by a cross. Interior not checked.',
accn='A church at 400 East Main Street. Look from the street. Service times not checked.',
links=[L('State inventory record 119-MKS-0201',M(2145882275))],
brick='yes',bcol='red',hours='?',stars=2),

N('first-baptist-church-lambert-ms','First Baptist Church of Lambert','Lambert','ms','worship','standing',34.20144,-90.28041,'exact','view','drive','','c. 1914',
'The Baptist church at Darby and Sixth, dated by the state inventory to about 1914 and recorded as Neoclassical.',
look='From above, a raised center roof, a columned front facing west and newer wings behind and beside it, seen in an aerial picture of August 2025. What survives inside was not checked.',
accn='A church at the southeast corner of Darby Avenue and Sixth Street. Look from the street. Whether it is in use, and when, was not checked.',
links=[L('State inventory record 119-LMB-0003',M(25757))],
brick='?',hours='?',stars=2),
]

PIN_NOTES={
'lambert-coaling-tower-ms':'The pin is on the tower, which shows over the middle track in aerial pictures from 2020 to 2025.',
'quitman-county-courthouse-marks-ms':"The pin is on the courthouse, from the state inventory's point, checked on an aerial picture.",
'savoy-hotel-marks-ms':"The pin is on the hotel, from the state inventory's point, checked on an aerial picture.",
'marks-downtown-historic-district-ms':'The pin marks East Main Street, near the middle of the district.',
'marks-rosenwald-school-ms':"The pin is on the school building, from the state inventory's point, checked on aerial pictures from 2018 to 2025.",
'marks-ymv-depot-ms':"The pin is on the depot beside the tracks, from the state inventory's point, checked on an aerial picture.",
'citizens-bank-masonic-hall-marks-ms':"The pin is on the building, from the state inventory's point, checked on an aerial picture.",
'self-gin-cotton-sheds-marks-ms':'The pin is on the seed house; the compress shed is about 60 m east of it.',
'eudora-ame-zion-church-marks-ms':"The pin is on the church, from the state inventory's point, checked on an aerial picture.",
'marks-methodist-church-ms':"The pin is on the church, from the state inventory's point, checked on an aerial picture.",
'first-baptist-church-lambert-ms':"The pin is on the church, from the state inventory's point, checked on an aerial picture.",
}
