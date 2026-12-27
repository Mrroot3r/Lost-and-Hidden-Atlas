#!/usr/bin/env python3
# Bolivar County, Mississippi (Cleveland, Rosedale, Mound Bayou, Shaw, Shelby and the country by Merigold), batch ms_lqvt,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record
# pages and survey photographs), its National Register forms for the Downtown Cleveland, Rosedale and Mound Bayou historic
# districts, the Mound Bayou Bank, the Taborian Hospital, the Sillers house and the Cleveland post office, Wikipedia, the
# Historical Marker Database, Visit Mississippi, the Mississippi Heritage Trust, KFF Health News, Cinema Treasures,
# Preservation in Mississippi and a Change.org petition. Every pin was looked at on a 2025 aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def NR(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
CLE=L('National Register form, Downtown Cleveland Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/17.pdf')
ROS=L('National Register form, Rosedale Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/161.pdf')
MB=L('National Register form, Mound Bayou Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/235.pdf')

BATCH={'key':'ms_lqvt','label':'Mississippi: Bolivar County','added':'2026-12-27 03:18'}

PLACES=[
N('bolivar-county-courthouse-cleveland','Bolivar County Courthouse, Cleveland','Cleveland','ms','gov','standing',33.74475,-90.72430,'exact','view','walk','','1924',
'One of Bolivar County\'s two courthouses. The first one here, of 1901, was taken down in 1923, and this one went up in 1924 at a '
'cost of $150,000 to a design by N. W. Overstreet of Jackson. Wings were added in 1938, one of them for the jail. It is a '
'Mississippi Landmark.',
look='Three pale stories under a red tile roof, with four tall Ionic columns, heavy stone-like window surrounds with keystones and '
'carved garlands over the side doors (the district form names brick, concrete and ceramic tile). Interior not checked.',
accn='200 Court Street South, on its own lawn. Look from the grounds and sidewalks; office hours were not checked.',
links=[MD(3145,'State inventory record and photographs'),CLE],
arch='N. W. Overstreet',archw='State inventory and the district form',
th=(33.74384,-90.72260),thn='Mapped parking lot off South Court Street, about 200 yards southeast; who may use it was not checked.',
brick='no',bcol='maybe',stars='3'),

N('cleveland-ms-old-post-office','Old Cleveland Post Office','Cleveland','ms','post','standing',33.74256,-90.72177,'exact','view','walk','','1934',
'The town\'s post office of 1934, designed in the office of the Treasury\'s supervising architect. The state inventory says it was '
'begun under James A. Wetmore and finished under Louis A. Simon, and that it is a twin of the post office in Exeter, New '
'Hampshire. The city now owns it and it has served as the police station.',
look='A one-story Georgian Revival front of red brick on a raised basement: three arched openings with fanlights and limestone '
'keystones, stone quoins at the corners, a stone frieze and two large lanterns by the door. Interior not checked.',
accn='301 South Sharpe Avenue. A police building: look from the sidewalk.',
links=[MD(3194,'State inventory record and photographs'),NR(3194,'U.S. Post Office, Cleveland')],
arch='James A. Wetmore; Louis A. Simon',archw='State inventory record: designed and begun under Wetmore, completed under Simon, acting supervising architects of the Treasury',
brick='yes',bcol='red',stars='2'),

N('grover-hotel-cleveland-ms','Grover Hotel','Cleveland','ms','hotel','standing',33.74450,-90.72141,'exact','view','walk','','1926',
'Cleveland\'s first tall building, put up in 1926 for $125,000 as the finest hotel in the Delta, with 100 rooms. It stood empty for '
'years, and around 2012 it was being made over into shops below and apartments above, as reported by the Preservation in '
'Mississippi blog.',
look='Five stories over the low downtown roofs, with a curved parapet, a shield above the top windows and awnings along the street '
'floor. The district form describes scored stucco over brick. The same form calls it Art Deco; the blog calls it a plain Mission style.',
accn='109 South Sharpe Avenue. Now private homes and businesses: look from the street.',
links=[MD(3148,'State inventory record and photographs'),CLE,L('Preservation in Mississippi: the Grover Hotel goes condo','https://misspreservation.com/2012/04/05/clevelands-grover-hotel-goes-condo/')],
th=(33.74378,-90.72148),thn='Mapped parking lot off Collins Street, about 90 yards south; who may use it was not checked.',
brick='no',bcol='maybe',stars='3'),

N('ellis-theatre-cleveland-ms','Ellis Theatre','Cleveland','ms','theatre','standing',33.74442,-90.72289,'exact','view','walk','','1938',
'W. T. Ellis, who began by showing movies in a tent, built this theater in the 1930s for $50,000; the district form dates it to '
'1938. Cinema Treasures says the Delta Arts Alliance owns it and restored it in 2010 as offices, meeting rooms and art class space. '
'It is a Mississippi Landmark.',
look='A two-story buff brick Art Deco front with a stepped top, four small stone ornaments and a red and white marquee that spells '
'ELLIS. State photographs of 2017 showed the big hall behind still bare, with its steel roof trusses and stepped floor exposed.',
accn='104 South Court Street. Look from the sidewalk; what is open inside, and when, was not checked.',
links=[MD(3137,'State inventory record and photographs'),CLE,L('Cinema Treasures: Ellis Theatre','https://cinematreasures.org/theaters/23520')],
brick='no',bcol='buff',stars='3'),

N('cleveland-ms-depot','Cleveland Depot','Cleveland','ms','rail','standing',33.74364,-90.72229,'exact','view','walk','','1915, renovated 2003',
'Cleveland has had four depots. The first was two rail cars tied together on a side track, and it was lost when a prankster hooked '
'it to a train going out. A wooden depot of 1896 burned in 1914 and was replaced the next year. The state marker says the present '
'building, renovated in 2003, takes in part of that 1915 depot.',
look='A long, low building with a wide hipped roof and the town\'s name over the middle, a tall street clock beside it in '
'photographs of 2007. The city\'s Martin and Sue King Railroad Heritage Museum and its 1941 caboose are next door.',
accn='101 South Bayou Road. See it from the public walks. The railroad museum at 115 South Bayou Road is free and lists its hours '
'as Monday to Friday 9 to 4 and Saturday 1 to 4.',
links=[MD(3195,'State inventory record and photographs'),HM(89937,'The Cleveland Depot'),L('City of Cleveland: Railroad Heritage Museum','https://cityofclevelandms.com/167')],
th=(33.74285,-90.72159),thn='Mapped parking lot off South Street, about 120 yards southeast; who may use it was not checked.',
brick='?',stars='2'),

N('first-methodist-church-cleveland-ms','First United Methodist Church, Cleveland','Cleveland','ms','worship','standing',33.74434,-90.72588,'exact','view','walk','','1917',
'The Methodists\' church on Court Street, which the state inventory dates to 1917 and calls Neoclassical. A state survey of stained '
'glass made between 1981 and 1983 photographed its windows.',
look='A temple front of red brick: a wide flight of steps, four very tall white Corinthian columns, a pediment with a carved panel, '
'round windows under it and arched stained glass between the columns. Interior not checked.',
accn='318 South Court Street. An active church: look from the street. Service times were not checked.',
links=[MD(3200,'State inventory record and photographs')],
brick='yes',bcol='red',stars='3'),

N('broom-hall-delta-state','Broom Hall, Delta State University','Cleveland','ms','school','standing',33.74561,-90.73480,'exact','view','walk','','1928–1929',
'A hall of the college that is now Delta State University, built in 1928 and 1929 to designs by Claude H. Lindsley. The state '
'inventory calls it a mix of Mediterranean styles. It is a Mississippi Landmark.',
look='Buff brick with a three-story carved centerpiece round the door, in a showy Baroque manner, a curved gable on top and the name '
'BROOM HALL over the entrance. Interior not checked.',
accn='On the university campus in Cleveland. Look from the campus walks; parking rules on campus were not checked.',
links=[MD(3204,'State inventory record and photographs')],
arch='Claude H. Lindsley',archw='State inventory record',
th=(33.74599,-90.73517),thn='Mapped campus parking on East Bolivar Circle, about 60 yards northwest; campus parking rules were not checked.',
brick='no',bcol='buff',stars='3'),

N('old-library-delta-state','Old Library (Fielding L. Wright Art Center)','Cleveland','ms','library','standing',33.74633,-90.73485,'exact','view','walk','','1939',
'The college library of 1939, later the Fielding L. Wright Art Center. The state inventory calls it a dignified blend of Italian '
'Renaissance Revival and Mediterranean styles. It is a Mississippi Landmark.',
look='A one-story front of yellow and orange brick under a red roof, with a porch of three arches on slim columns, painted rosy '
'pink inside, arched niches to each side and two iron lamps. Interior not checked.',
accn='On the Delta State University campus. Look from the walks; whether the galleries are open was not checked.',
links=[MD(3207,'State inventory record and photographs')],
brick='no',bcol='buff',stars='3'),

N('amzie-moore-house','Amzie Moore House','Cleveland','ms','house','standing',33.73951,-90.71935,'exact','open','walk','','1941',
'Amzie Moore built this house in 1941, and the state inventory says it was the first brick house owned by a Black resident of '
'Cleveland. Moore became one of the Delta\'s leading civil rights organizers; Fannie Lou Hamer, Medgar Evers, Bob Moses, Thurgood '
'Marshall and Martin Luther King Jr. were among those who came here. It is now a museum.',
look='A small one-story house of mixed red and tan textured brick with a hipped roof, a little entry porch and a state marker in the '
'yard. State photographs of 2013 showed it boarded up and gutted, before the work of making it a museum.',
accn='614 South Chrisman Avenue. Visit Mississippi says the house is open by appointment only.',
hours='By appointment only',
links=[MD(101848,'State inventory record and photographs'),HM(90074,'Amzie Moore Home'),L('Visit Mississippi: Amzie Moore House','https://visitmississippi.org/things-to-do/civil-rights/amzie-moore-house/')],
brick='some',bcol='mixed',stars='3'),

N('bolivar-county-courthouse-rosedale','Bolivar County Courthouse, Rosedale','Rosedale','ms','gov','standing',33.85371,-91.02724,'exact','view','walk','','1922–1924',
'The county\'s other courthouse, for its western half, designed by Kramer and Lindsley of Jackson and built from 1922 to 1924 in '
'place of an earlier Romanesque one. It is a Mississippi Landmark.',
look='One long story of blond brick with a recessed limestone entry behind two Doric columns, and a stepped parapet with a large '
'clock. State photographs of 2007 showed bad cracks and timber braces against the walls; the present condition was not checked.',
accn='701 Main Street. Look from the courthouse square; office hours were not checked.',
links=[MD(27305,'State inventory record and photographs'),ROS],
arch='Kramer & Lindsley',archw='State inventory record',
th=(33.85373,-91.02753),thn='Mapped parking on Main Street in front, about 30 yards west; rules there were not checked.',
brick='no',bcol='buff',stars='3'),

N('rosedale-consolidated-school','Rosedale Consolidated School','Rosedale','ms','school','standing',33.85679,-91.02697,'exact','view','walk','','1921',
'The Mission style school of 1921 behind a case that went to the United States Supreme Court. In Gong Lum v. Rice, decided in 1927, '
'the court let school districts in Mississippi class Chinese children as "colored" and bar them from white public schools, a '
'ruling that weighed heavily on the Delta\'s Chinese families. The building is a Mississippi Landmark, and the inventory also calls '
'it West Bolivar High School.',
look='A long one-story stuccoed front with curving Mission gables, bands of tall windows, a round arch over the double doors and a '
'cupola above them. No photograph of it was opened for this entry.',
accn='405 North Main Street. School property: look from the street. Present use was not checked.',
links=[MD(27280),ROS],
brick='no',bcol='maybe',stars='3'),

N('walter-sillers-sr-house','Walter Sillers Sr. House','Rosedale','ms','house','standing',33.85975,-91.03097,'exact','view','walk','','1889, remodeled c.1910',
'Built in 1889 in the shadow of the Mississippi River levee and reworked about 1910. Walter Sillers Sr. was a leader in building the '
'Delta\'s levees; Walter Sillers Jr., who grew up here, was Speaker of the Mississippi House from 1944 until 1966. The National '
'Register form says it stands on what is reported to be the highest ground in town.',
look='A two-story frame house with a three-story square tower capped by a mansard roof, two-story angled bays and a porch with '
'turned posts, sawn brackets and a geometric railing.',
accn='307 Levee Street. A private house: look from the street only.',
links=[MD(27264),NR(27264,'Walter Sillers Sr. House')],
brick='?',stars='3'),

N('first-methodist-church-rosedale-ms','First Methodist Church, Rosedale','Rosedale','ms','worship','standing',33.85547,-91.02900,'exact','view','walk','','1889',
'A white frame church of 1889 in the Carpenter Gothic manner, one of two such wooden churches in Rosedale.',
look='A corner tower with a tall shingled steeple, one large pointed stained glass window with tracery in the gable front, decorative '
'shingle work and a small porch on paired columns with a sunburst in its gable. Interior not checked.',
accn='600 Front Street. Look from the street. Whether services are still held was not checked.',
links=[MD(27253,'State inventory record and photograph'),ROS],
brick='no',bcol='none',stars='3'),

N('first-presbyterian-church-rosedale-ms','First Presbyterian Church, Rosedale','Rosedale','ms','worship','standing',33.85589,-91.02800,'exact','view','walk','','1927',
'A brick church of 1927 that the district form calls a handsome building in the Romanesque style.',
look='A gabled brick front with a two-story corner tower, arched openings and a steeple roof with flared eaves, and large stained '
'glass windows with tracery. No photograph of it was opened for this entry.',
accn='410 North Main Street. Look from the street. Whether services are still held was not checked.',
links=[MD(27304),ROS],
brick='?',stars='2'),

N('bank-of-mound-bayou','Mound Bayou Bank','Mound Bayou','ms','bank','standing',33.87829,-90.72894,'area','view','walk','','1904',
'The bank of the all-Black town that Isaiah T. Montgomery and others founded in 1887. It opened in 1904 under Charles Banks, with '
'John Francis according to the Mississippi Heritage Trust, with Eugene P. Booze according to Wikipedia, and ran until 1914. The '
'building later served as post office, credit union, cafe and home. The National Register form calls it the only commercial '
'building left from the town\'s early settlement.',
look='A two-story brick building with a cut-off corner holding the door, arched heads over the upper windows, a corbelled cornice '
'and iron pilasters on the street front. The Heritage Trust and the city have been raising money to restore it as a visitor center; '
'how far that has got was not checked.',
accn='West Main Street at Green Street. Look from the street.',
links=[MD(3228),NR(3228,'Mound Bayou Bank'),W('Bank of Mound Bayou'),L('Mississippi Heritage Trust: Mound Bayou Bank restoration','https://mississippiheritage.networkforgood.com/projects/166187-support-the-mound-bayou-bank-restoration')],
brick='?',stars='3'),

N('taborian-hospital','Taborian Hospital','Mound Bayou','ms','inst','standing',33.88009,-90.72679,'exact','view','walk','','1941–1942',
'A hospital run by and for Black Mississippians, built by the Knights and Daughters of Tabor, a fraternal order, and opened in '
'February 1942. Dr. T. R. M. Howard was its first chief surgeon. It closed in 1982 by the state inventory, 1983 by other accounts. '
'A federal grant paid for an urgent care center here that did not last, and in 2024 KFF Health News found the doors locked and the '
'building deteriorating.',
look='A long one-story Art Deco building of red brick with two wings, pale concrete bands above and below the windows, a rounded '
'entry under a stepped cornice and a tall brick smokestack.',
accn='At Fisher Avenue and Martin Luther King Drive, by Highway 61. Owned by a civic group: look from the street and do not go in.',
links=[MD(3233,'State inventory record and photographs'),NR(3233,'Taborian Hospital'),W('Taborian Hospital'),
L('KFF Health News: Black hospitals across the South','https://kffhealthnews.org/news/article/black-hospitals-south-closure-impact-taborian-mound-bayou-mississippi/')],
arch='McKissack & McKissack',archw='National Register form, Mound Bayou Historic District',
brick='yes',bcol='red',stars='3'),

N('shaw-presbyterian-church-ms','Old Shaw Presbyterian Church','Shaw','ms','worship','standing',33.60177,-90.77269,'exact','view','walk','','1919',
'A brick church of 1919, built for Shaw\'s Presbyterians and later used by the Word of Life Church.',
look='Red brick with a square tower, a pointed doorway in a pale carved surround, a great Gothic window in the gable and, at one '
'end, a half-timbered wing with a battlemented wall (state photograph of 2015). Interior not checked.',
accn='Southwest corner of Chiz Street and Gilbert Street. Look from the street. Present use was not checked.',
links=[MD(3263,'State inventory record and photographs')],
brick='yes',bcol='red',stars='3'),

N('shaw-consolidated-school','Shaw Consolidated School','Shaw','ms','school','standing',33.59906,-90.77101,'exact','view','walk','','1923',
'Shaw\'s school of 1923, designed by N. W. Overstreet of Jackson. A gymnasium built by the WPA followed in 1940. The group is a '
'Mississippi Landmark and on the National Register.',
look='A long two-story tan brick front with a taller middle, pale stone trim and rows of tall windows (state photograph of 2015), '
'in what the inventory calls Prairie and Craftsman styles.',
accn='School property in Shaw: look from the street. Present use was not checked.',
links=[MD(3256,'State inventory record and photographs'),MD(3255,'State inventory record for the whole school group')],
arch='N. W. Overstreet',archw='State inventory record',
brick='no',bcol='buff',stars='2'),

N('shelby-depot-ms','Shelby Depot','Shelby','ms','rail','standing',33.95070,-90.76829,'exact','view','walk','','1901',
'The depot of the Yazoo and Mississippi Valley Railroad, which the state inventory calls a rare wooden depot left in the Delta. It '
'closed to trains in 1968, the city took it over in 1976 and it became the public library. A 2023 petition said the city meant to '
'move the library out to make room for the police.',
look='A long low wooden depot with a broad hipped roof, along the old line through the middle of town. No ground photograph of it '
'was opened for this entry.',
accn='On the old railroad strip in downtown Shelby. Look from the street. Present use was not checked.',
links=[MD(3252),L('Petition about the Shelby library in the depot','https://www.change.org/p/urge-the-city-of-shelby-to-reconsider-eviction-of-the-bolivar-county-library-reopen')],
brick='no',bcol='none',stars='2'),

N('po-monkeys-juke-joint',"Po' Monkey's juke joint",'Merigold','ms','house','standing',33.83174,-90.75830,'exact','view','drive','','c.1920s',
'One of the last rural juke joints of the Delta: a sharecropper\'s shack that Willie "Po\' Monkey" Seaberry lived in and ran as a '
'club from the early 1960s. It drew local people and later blues travellers from around the world. It closed when Seaberry died in '
'2016, and what was inside was sold at auction.',
look='A low patched shack of tin and plywood beside the fields, with a Mississippi Blues Trail marker. The roof still showed on an '
'aerial picture of June 2025; the walls, signs and marker were not checked since.',
accn='On Po Monkey Road, west of Merigold. Private farm land: look from the road and do not go up to the building.',
links=[W("Po' Monkey's"),HM(174021,"Po' Monkey's"),MD(2145900408)],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
 'bolivar-county-courthouse-cleveland':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'cleveland-ms-old-post-office':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'grover-hotel-cleveland-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'ellis-theatre-cleveland-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'cleveland-ms-depot':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'first-methodist-church-cleveland-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'broom-hall-delta-state':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'old-library-delta-state':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'amzie-moore-house':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'bolivar-county-courthouse-rosedale':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'rosedale-consolidated-school':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'walter-sillers-sr-house':'State inventory point moved about 25 m northwest onto the house as it shows on a USDA aerial picture of 2025.',
 'first-methodist-church-rosedale-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'first-presbyterian-church-rosedale-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'bank-of-mound-bayou':'State inventory point on a small roof at West Main and Green Streets; trees hide part of it on a 2025 aerial picture.',
 'taborian-hospital':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'shaw-presbyterian-church-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'shaw-consolidated-school':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'shelby-depot-ms':'State inventory point; a building shows there on a USDA aerial picture of 2025.',
 'po-monkeys-juke-joint':'State inventory point, on the shack as it shows on a USDA aerial picture of June 2025.',
}
