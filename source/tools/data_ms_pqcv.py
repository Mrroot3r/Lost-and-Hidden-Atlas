#!/usr/bin/env python3
# Chickasaw County, Mississippi (Okolona, Houston, Houlka and the country between), batch ms_pqcv, December 27, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs),
# its National Register forms for the Houston, Okolona and Okolona College historic districts, the Mississippi Heritage
# Trust's 10 Most Endangered list of 2007 and the Historical Marker Database. Every pin was looked at on Esri satellite
# pictures, and the doubtful ones on USDA aerials of 2023 and 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def OKO(): return DIST(165,'Okolona')
def HOU(): return DIST(232,'Houston')

BATCH={'key':'ms_pqcv','label':'Mississippi: Chickasaw County','added':'2026-12-27 06:04'}

PLACES=[
N('okolona-college-ruins','Okolona College (abandoned campus)','Okolona','ms','school','ruins',34.01867,-88.75691,'exact','view','walk','','1929–1965',
'A school for Black students founded in 1902 by Dr. Wallace A. Battle as the Okolona Normal and Industrial School, later a high school '
'and junior college tied to the Episcopal church. It closed in 1965. The oldest building, Abbott Hall of 1929, which the students '
'built themselves, is now listed by the state as gone. McDougall Hall of about 1931 is an empty shell, and it and the Bratton Hall '
'dormitory of about 1950 were still up on 2025 aerial pictures.',
look='McDougall Hall: a two-story brick shell with worn pale paint, quoined corners, open window holes, an arched entrance porch '
'with an iron-railed balcony over it and vines at one end, as in the photograph on this page. The 2002 form describes patterned '
'brickwork and terra cotta panels, and steel windows with diamond panes. Bratton Hall is a long one-story building with several '
'wings, with brush grown up against it. The form also lists brick entrance piers, an old neon sign and a gazebo; whether those '
'survive was not checked.',
accn='West of Highway 245 (North Church Street), about a mile north of the middle of town. Private: the 2002 form names the National '
'Council of Negro Women as owner, and whether that is still so was not checked. Stay on public road and do not enter the buildings, '
'which look unsafe. Whether the old buildings can be seen well from a public street was not checked.',
links=[DIST(173,'Okolona College'),MD(3495),MD(23210,'State record, McDougall Hall'),
       L('Historical marker, Okolona College (Historical Marker Database)','https://www.hmdb.org/m.asp?m=102740')],
conf='mixed',brick='some',bcol='mixed',stars='4'),

N('chandler-house-okolona','Chandler House','Okolona','ms','mansion','standing',34.00243,-88.75374,'site','view','walk','','c.1860',
'A two-story frame house with a tall colonnade, built about 1860 around an older one-room log cabin; another account says the cabin '
'dates to the 1850s and the big remodeling to the 1870s. The family gave it to the Okolona Development Foundation in 2005. In 2007, '
'after more than 25 years empty, it was on the Mississippi Heritage Trust\'s list of most endangered places. It was named a '
'Mississippi Landmark in 2006.',
look='Tall eight-sided columns across the front, paired brackets under the eaves, arched windows with shutters and a small iron '
'balcony over the arched front doors. State photographs from the 2007 campaign show peeling paint and rotting porch boards. What '
'has been repaired since was not checked; a roof showed on a 2025 aerial picture.',
accn='111 Prairie Street, set well back behind a deep front lawn. A No Trespassing sign shows in the state photographs: look from '
'the street.',
links=[MD(3472),OKO(),L('Mississippi Heritage Trust, 10 Most Endangered 2007','https://www.10mostms.com/listings-entry/2007')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('elliott-donaldson-house-okolona','Elliott-Donaldson House (Beauwood)','Okolona','ms','house','standing',34.00689,-88.75586,'exact','view','walk','','c.1850',
'A Greek Revival house of about 1850, one of the few buildings in Okolona left from before the Civil War. It was remodeled after '
'Edgar S. Elliott bought it in 1876. It is said that Confederate General Nathan Bedford Forrest was brought here to recover from a '
'wound in January 1865.',
look='A two-story white wooden house with green shutters, brick chimneys, a small balcony over the door and tall columns holding '
'a pediment, as in the photograph on this page. The 2001 district form says only two eight-sided columns were left of the original '
'four and that the front door was boarded up, while the photograph shows more, so they may have been replaced since. Its condition '
'now was not checked.',
accn='109 North Church Street (Highway 245). A private house: look from the sidewalk or street.',
links=[MD(3474),PROP(3474),OKO()],
conf='mixed',brick='some',bcol='red',stars='3'),

N('chickasaw-county-courthouse-okolona','Chickasaw County Courthouse, Okolona (Masonic Building)','Okolona','ms','gov','standing',34.00462,-88.74873,'exact','view','walk','','1924',
'Chickasaw County has two county seats. The Okolona courthouse of 1874 burned in 1924 and was replaced that year by this building, '
'shared between the courts and the Masons of Prairie Lodge No. 87, whose rooms are on the third floor. It was named a Mississippi '
'Landmark in 2023.',
look='Three stories of brick. Six very tall fluted Ionic half-columns run up the upper front under a stone cornice, and the ground '
'floor is set back behind two square stone columns and two arches.',
accn='234 to 238 West Main Street. A working county building: look from the sidewalk, or go in on county business.',
links=[MD(3469),OKO(),HOU()],
brick='?',stars='3'),

N('bank-of-okolona','Bank of Okolona building','Okolona','ms','bank','standing',34.00412,-88.74834,'exact','view','walk','','c.1910–1924',
'A two-story brick bank on a corner of Main Street. The state record and the building list in the district form date it to 1924, '
'but the form\'s history pages say it was built about 1910.',
look='Two tall fluted stone Ionic columns beside the entrance, "Bank of Okolona" in metal letters above them, and a clock of copper '
'and stained glass fixed to the corner, as the 2001 form describes them.',
accn='227 West Main Street. Look from the sidewalk; its present use was not checked.',
links=[MD(3491),OKO()],
conf='mixed',brick='?',stars='2'),

N('first-united-methodist-church-okolona','First United Methodist Church','Okolona','ms','worship','standing',34.00429,-88.75011,'exact','view','walk','','1907–1908',
'A brick Romanesque Revival church built in 1907 and 1908, when the congregation left its wooden church on Olive Street.',
look='Two square towers, each with a spire and a round-arched doorway with stained glass over the doors, one tower taller than the '
'other, and a large shaped stained glass window in the gable between them.',
accn='317 West Main Street, at Olive Street. A church: see it from the sidewalk. Service times and visiting were not checked.',
links=[MD(34281),OKO()],
brick='?',stars='3'),

N('grace-episcopal-church-okolona','Grace Episcopal Church','Okolona','ms','worship','standing',34.00513,-88.75251,'exact','view','walk','','1908',
'A one-story brick church of 1908. The state record says its design, like that of the Episcopal church in Starkville, was based on '
'St. Columb\'s Chapel in Jackson, which no longer stands.',
look='Brick buttresses, a porch between two square towers with a railing strung between them, a metal cross on top, and pointed '
'stained glass windows in groups of three and two.',
accn='West Main Street at School Street. A church: see it from the sidewalk. Service times were not checked.',
links=[MD(34328),OKO()],
brick='?',stars='2'),

N('first-baptist-church-okolona','First Baptist Church','Okolona','ms','worship','standing',34.00395,-88.74682,'exact','view','walk','','1924',
'A large brick church of 1924 in the Neoclassical style, later given a matching wing.',
look='Brick steps climb to a porch one floor up, where four tall Ionic columns hold a pediment; stone sills under the paired windows.',
accn='201 West Main Street. A church: see it from the sidewalk. Service times were not checked.',
links=[MD(3471),OKO()],
brick='?',stars='2'),

N('okolona-presbyterian-church','Okolona Presbyterian Church','Okolona','ms','worship','standing',34.00499,-88.75126,'exact','view','walk','','1919',
'A brick church of 1919 with a columned front.',
look='Four fluted Ionic columns under a stucco pediment, rectangular stained glass windows beside the doors, and a side addition '
'with a row of six smaller columns.',
accn='326 West Main Street. A church: see it from the sidewalk. Service times were not checked.',
links=[MD(3478),OKO()],
brick='?',stars='2'),

N('okolona-christian-church','Okolona Christian Church (the old Methodist church)','Okolona','ms','worship','standing',34.00352,-88.74985,'exact','view','walk','','c.1878–1889',
'A wooden church built for the Okolona Methodists, who moved to a new building in 1908. The Christian Church took it over in 1923. '
'The state record dates the building to about 1889 in one line and says in another that it was built about 1878.',
look='A front-gabled church with a projecting gabled entry, pointed stained glass windows on either side of the double doors and '
'louvres in the gable. It has modern vinyl siding and wood shingles.',
accn='106 South Olive Street. See it from the street. Whether services are still held was not checked.',
links=[MD(34354),OKO()],
conf='mixed',brick='?',stars='2'),

N('okolona-post-office-1937','Okolona Post Office','Okolona','ms','post','standing',34.00436,-88.75057,'exact','open','walk','','1937',
'A post office built in 1937 from a standard Treasury Department design under Supervising Architect Louis A. Simon. The same plan was '
'used in other towns, among them McRae, Georgia, and Helper, Utah.',
look='A one-story red brick building with modest Georgian Revival details: steps with iron railings up to a doorway framed by stone '
'pilasters and a moulded cap, with tall windows on each side.',
accn='103 West Main Street. A post office: counter hours were not checked.',
links=[MD(3476),OKO()],
hours='?',arch='Louis A. Simon',archw='The state record: designed and built under the direction of Louis A. Simon, Supervising Architect of the Treasury.',
brick='yes',bcol='red',stars='2'),

N('okolona-high-school-1924','Old Okolona High School','Okolona','ms','school','standing',34.00460,-88.75469,'exact','view','walk','','1924',
'The town\'s three-story brick high school of 1924, built in a T shape. It was named a Mississippi Landmark in 2015.',
look='A long front in five parts, with rows of tall many-paned windows beside the central entrance, patterned brickwork in the '
'projecting wings and concrete bands circling the whole building.',
accn='411 West Main Street. On school grounds: look from the street. Its present use was not checked.',
links=[MD(34329),OKO()],
brick='?',stars='2'),

N('downtown-okolona','Downtown Okolona historic district','Okolona','ms','town','standing',34.00445,-88.74850,'site','public','walk','','c.1889–1937',
'Main Street of one of Chickasaw County\'s two county seats, a cotton shipping town on the railroad. The earlier business buildings '
'were burned in the Civil War, and the street was largely built up by 1900. The 2001 district form found many fronts altered, '
'especially toward the east end.',
look='Brick commercial rows along West Main Street. Look for Rubel\'s store at 230, with four cast iron pilasters, and the former '
'Knights of Pythias hall at 308, where the form describes three arched windows under brick garlands and heavy brick corbelling. '
'The stone Merchants and Farmers Bank of 1903 that the form describes is now listed by the state as gone.',
accn='Main Street is a town street: see it from the public sidewalks, with street parking. The buildings are private.',
links=[OKO(),MD(34254,'State record, Rubel\'s store'),MD(34276,'State record, Knights of Pythias hall')],
brick='some',stars='2'),

N('houston-ms-post-office','Houston Post Office and its mural','Houston','ms','post','standing',33.89793,-89.00044,'exact','open','walk','','1939–1940',
'Built in 1939 and 1940 under Treasury architect Louis A. Simon, with Neal A. Melick as supervising engineer. Byron Burford, Jr. '
'completed a mural for it in 1941.',
look='Red brick with bands of cast stone, a metal roof with a white cupola, a small columned doorway and tall many-paned steel '
'windows. The mural was inside when the state recorded it; whether it is still on view was not checked.',
accn='217 North Jackson Street. A post office: counter hours were not checked.',
links=[MD(3448),HOU()],
hours='?',arch='Louis A. Simon',archw='The state record: designed under Louis A. Simon, Supervising Architect; Neal A. Melick supervising engineer.',
brick='yes',bcol='red',stars='2'),

N('judge-bates-house-houston-ms','Judge Bates House','Houston','ms','house','standing',33.89417,-88.99787,'exact','view','walk','','c.1845–1850',
'A two-story Greek Revival house built, it is said, between 1845 and 1850 for J. C. and Mrs. Keeney. William Stout Bates bought it '
'in 1864, and his family held it until the late 1970s. The state calls it the only Greek Revival building in Houston.',
look='A white house with a narrow two-story porch of four slender columns under a pediment, a bay window on the ground floor on each '
'side of it and an old wire gate at the front walk. When it was listed in 1982 the old interior woodwork was largely intact.',
accn='330 South Monroe Street. A private house among large trees: look from the street.',
links=[MD(3441),PROP(3441)],
brick='?',stars='2'),

N('houston-ms-railroad-depot','Old Houston railroad depot','Houston','ms','rail','standing',33.89932,-89.00305,'exact','view','walk','stations','c.1904–1920',
'The depot of the Mobile and Ohio line through Houston, which was given up about 1939. The state record gives about 1904 as its date, '
'while the district form says its construction suggests about 1920. It was being used by a farm equipment dealer when photographed '
'in 1999.',
look='A long low red brick depot with a clipped-gable metal roof on angled brackets, a many-sided bay window on the side that faced '
'the tracks, and sheds added on. State photographs of 2012 show it in use for storage.',
accn='105 Pittsboro Street. Private business property: look from the street.',
links=[MD(3453),HOU()],
conf='mixed',brick='yes',bcol='red',stars='2'),

N('harmon-hall-houston-ms','Harmon Hall','Houston','ms','house','standing',33.89954,-89.00054,'exact','view','walk','','c.1885',
'A large frame house of about 1885 that appears on the town\'s fire insurance maps of 1925 and 1945. It was remodeled about 1990.',
look='Two stories with a steep hipped roof, cross gables, a gabled dormer and a wing on one side. The porch has been glassed in and '
'the walls have synthetic siding.',
accn='435 North Jackson Street. Private: look from the street.',
links=[MD(3445),HOU()],
brick='some',bcol='red',stars='2'),

N('houston-ms-presbyterian-church','Houston Presbyterian Church','Houston','ms','worship','standing',33.89790,-89.00210,'exact','view','walk','','c.1885–1920',
'A red brick church. Its date is not settled: the district form says in one place that it was built about 1885 and enlarged and '
'faced with brick in 1948, and in another that it was built about 1920 and enlarged about 1950.',
look='A round-arched front doorway with stone blocks at the corners, stained glass in the doors and windows, and low brick '
'buttresses along the sides.',
accn='224 West Washington Street. A church: see it from the sidewalk. Service times were not checked.',
links=[MD(3443),HOU()],
conf='mixed',brick='yes',bcol='red',stars='2'),

N('houston-state-bank-ms','Houston State Bank building','Houston','ms','bank','standing',33.89748,-89.00052,'exact','view','walk','','c.1925',
'A Neoclassical bank building of about 1925 on the courthouse square. A bank was still using it when the state photographed it '
'in 2012.',
look='Buff brick corner pilasters and two full-height columns holding a cast frieze and cornice that wraps the corner.',
accn='117 North Jackson Street. Look from the sidewalk; banking hours were not checked.',
links=[MD(2145889898),HOU()],
brick='no',bcol='buff',stars='2'),

N('baird-machine-shop-houston-ms','Baird Machine Shop','Houston','ms','industry','standing',33.89804,-88.99930,'exact','view','walk','','c.1910',
'A two-story brick machine shop of about 1910, shown as a machine shop on the fire insurance maps of 1925 and 1945. A block tin '
'shop was added about 1945 and a metal wing later.',
look='A stepped brick front over sliding cargo doors, wooden upstairs windows and a long tin canopy on wooden posts.',
accn='221 North Jefferson Street. Private business property: look from the street.',
links=[MD(2145889910),HOU()],
brick='yes',bcol='red',stars='2'),

N('houlka-old-school','Old Houlka School','Houlka','ms','school','standing',34.03735,-89.01638,'exact','view','walk','','c.1907',
'The public school of Houlka, built about 1907. A Masonic lodge met in its attic story until 1911. The attic was taken off in a '
'1934 remodeling, and the old roof shape was put back in a restoration of 2003 and 2004. It is a Mississippi Landmark.',
look='A square two-story brown-red brick building with rows of arched windows and a broad hipped roof. An old state slide shows '
'its ground floor windows boarded before the restoration.',
accn='At the old school site in Houlka. View it from the street; present use and visiting times were not checked.',
links=[MD(3432)],
brick='yes',bcol='red',stars='2'),

N('friendship-presbyterian-church-houlka','Friendship Presbyterian Church','Houlka','ms','worship','standing',34.00369,-88.92778,'exact','view','drive','cemeteries','c.1856',
'A country church east of Houlka with its burying ground around it. The state inventory dates it to about 1856 and gives nothing '
'more.',
look='A single gabled building with a white metal roof, seen from the air, with rows of graves around three sides. The walls, '
'windows and interior were not seen or described.',
accn='Rural Chickasaw County. Private church ground: see it from the road or drive, and ask before walking the grounds.',
links=[MD(3436)],
brick='?',stars='2'),
]

PIN_NOTES={
'okolona-college-ruins':'The state inventory point for McDougall Hall, on the roof on aerial pictures.',
'chandler-house-okolona':'The street address point for 111 Prairie Street, at the front of a roof set back under trees; the state inventory point is about 30 meters east of the roof.',
'elliott-donaldson-house-okolona':'The state inventory point, on the roof.',
'chickasaw-county-courthouse-okolona':'The state inventory point, on the roof.',
'bank-of-okolona':'The state inventory point, on the roof.',
'first-united-methodist-church-okolona':'The state inventory point, on the roof.',
'grace-episcopal-church-okolona':'The state inventory point, on the roof.',
'first-baptist-church-okolona':'The state inventory point, on the roof.',
'okolona-presbyterian-church':'The state inventory point, on the roof.',
'okolona-christian-church':'Moved from the state inventory point onto the roof just north of it, seen on the aerial.',
'okolona-post-office-1937':'The state inventory point, on the roof.',
'okolona-high-school-1924':'The state inventory point, on the roof.',
'downtown-okolona':'The pin marks Main Street in the middle of the business blocks.',
'houston-ms-post-office':'The state inventory point, on the roof.',
'judge-bates-house-houston-ms':'The state inventory point, on the roof.',
'houston-ms-railroad-depot':'The state inventory point, on the roof.',
'harmon-hall-houston-ms':'The state inventory point, on the roof.',
'houston-ms-presbyterian-church':'The state inventory point, on the roof.',
'houston-state-bank-ms':'The state inventory point, at the front of the building.',
'baird-machine-shop-houston-ms':'The state inventory point, on the roof.',
'houlka-old-school':'The state inventory point, on the roof.',
'friendship-presbyterian-church-houlka':'The state inventory point, on the roof.',
}
