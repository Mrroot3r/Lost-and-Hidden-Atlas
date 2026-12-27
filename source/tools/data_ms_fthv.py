#!/usr/bin/env python3
# Pontotoc County, Mississippi (Pontotoc, Ecru, Randolph and the country round them), batch ms_fthv, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), its National Register forms for the Pontotoc Historic District and for Lochinvar, Preservation in
# Mississippi, the Pontotoc County pages of MSGenWeb, Wikipedia and the Historical Marker Database.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def MP(n,t): return L('Preservation in Mississippi: '+t,'https://misspreservation.com/'+n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
DF=L('National Register form, Pontotoc Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/131.pdf')

BATCH={'key':'ms_fthv','label':'Mississippi: Pontotoc County','added':'2026-12-27 06:52'}

PLACES=[
N('pontotoc-town-square-main-street','Pontotoc Town Square and Main Street','Pontotoc','ms','town','standing',34.24785,-88.99855,'site','public','walk','','1836–1943',
'Pontotoc was laid out in 1836 as the county seat, on a ridge road that is now Main Street. A historic district along Main and '
'Liberty Streets went on the National Register with 52 historic buildings. The square held the courthouse from 1840 until the '
'present one was finished, and is now a park.',
look='Brick shops of one to three storeys, mostly from the 1890s to the 1930s, round and north of the square. On South Main, Nos. 24 '
'and 26 have a curved Mission style parapet and green tile set in diamonds. There is a three-storey brick block at Marion and Main, '
'an old filling station with Art Deco pilasters at 92 South Main, and a Confederate monument of the 1930s in the square. This is as '
'described in 1993; what has changed since was not checked.',
accn='The square is a public park, says the National Register form, and the streets round it are public. The shops and houses are private.',
links=[DF,W('Pontotoc, Mississippi')],
brick='some',bcol='mixed',stars='3'),

N('pontotoc-county-courthouse-ms','Pontotoc County Courthouse','Pontotoc','ms','gov','standing',34.24722,-88.99808,'exact','view','walk','','1915–1916',
'A Neoclassical courthouse built facing the old square and restored in the early 2000s. The state inventory dates it to 1915 and '
'the National Register form says it was finished late in 1916. The form names N. W. Overstreet as its architect; Preservation in '
'Mississippi calls it a joint work of Mahan & Broadwell of Memphis and the young Overstreet.',
look='A tall brick middle block between lower wings, red tile roofs, four columns and two piers of glazed terra cotta over a broad '
'flight of steps, a bust of Blind Justice over each door and two clock faces high up.',
accn='11 East Washington Street, just south of the square. A working county courthouse.',
links=[MD(25471),DF,MP('2012/10/23/suzassippis-mississippi-pontotoc-county-courthouse/','Pontotoc County Courthouse')],
arch='Mahan & Broadwell; N. W. Overstreet',archw='The National Register form names N. W. Overstreet; Preservation in Mississippi, citing the state inventory, names Mahan & Broadwell of Memphis with Overstreet.',
brick='no',bcol='buff',conf='mixed',stars='3'),

N('town-square-post-office-pontotoc','Town Square Post Office and Museum','Pontotoc','ms','post','standing',34.24701,-88.99874,'exact','open','walk','','1936–1937',
'The downtown post office, a one-storey Colonial Revival brick building put up in 1936 (other sources say 1937). It is still a post '
'office and also houses the Town Square Museum. In 1939 Joseph Pollet painted its mural, "The Wedding of Ortez and SaOwana, '
'Christmas 1540", about a feast said to have been held near here by Hernando de Soto’s men; the story seems to be local legend.',
look='A stone door surround, flat-arched windows, brick quoins at the corners and granite steps. The mural is inside.',
accn='59 South Main Street, at Washington Street, across from the courthouse. A working post office; its hours and the museum’s '
'were not checked.',
links=[DF,W('Pontotoc, Mississippi'),MP('2012/10/30/suzassippis-mississippi-old-pontotoc-post-office/','Old Pontotoc Post Office'),HM(259126,'United States Post Office')],
arch='Louis A. Simon',archw='Preservation in Mississippi names Louis A. Simon, Supervising Architect of the Treasury.',
brick='?',hours='?',conf='mixed',stars='3'),

N('first-baptist-church-pontotoc','First Baptist Church','Pontotoc','ms','worship','standing',34.24668,-88.99955,'exact','view','walk','','1914',
'A Neoclassical brick church with a dome, built in 1914. The architect was James E. Greene and the builder the Chastang '
'Construction Company.',
look='An eight-sided dome and hipped roofs in red barrel tile, a spire, two porches of four Ionic columns (on the north and east '
'sides), stained glass casement windows and broad steps up over a raised basement. A wing of about 1975 stands behind.',
accn='31 Washington Street, at Lafayette Street. An active church: see it from the street.',
links=[DF,MP('2012/11/06/suzassippis-mississippi-what-does-the-first-baptist-church-in-pontotoc-have-in-common-with-the-first-methodist-church-in-batesville/','First Baptist Church in Pontotoc')],
arch='James E. Greene',builder='Chastang Construction Company',archw='Preservation in Mississippi, citing the state inventory; the National Register form names J. E. Greene.',
brick='?',stars='3'),

N('first-presbyterian-church-pontotoc','First Presbyterian Church','Pontotoc','ms','worship','standing',34.24458,-88.99718,'exact','view','walk','','1915',
'A two-storey Neoclassical Revival brick church of 1915 on an unusual plan, like a lopsided Greek cross laid over an octagon. The '
'National Register form calls it very distinctive.',
look='Gable ends with parapets, stained glass in all the windows, and brickwork with a touch of the Prairie style.',
accn='124 South Main Street. An active church: see it from the sidewalk.',
links=[DF,MD(25455)],
brick='?',stars='3'),

N('first-methodist-church-pontotoc','First United Methodist Church','Pontotoc','ms','worship','standing',34.24678,-88.99815,'exact','view','walk','','1905–1910',
'A Romanesque Revival brick church built between 1905 and 1910, with a tower about 60 feet tall at its southwest corner. A brick '
'education wing was added in 1972.',
look='Paired round-arched windows inside a larger arch, stained glass, tall thin windows above the tower door and a small window on '
'each slope of the tower roof. The half-round window over the tower door carries the words "First M.E. Church South".',
accn='Northeast corner of South Main and Green Streets. An active church: see it from the sidewalk.',
links=[DF,MD(25436)],
brick='?',stone='FIRST M.E. CHURCH SOUTH',stonew='The National Register form says the window over the tower entrance includes these words.',stars='2'),

N('thomason-house-pontotoc','Thomason House','Pontotoc','ms','house','standing',34.24502,-88.99806,'exact','view','walk','','c.1850',
'A frame Greek Revival house of about 1850: a two-storey middle under a pediment between one-storey wings. The National Register '
'form calls it one of the finest Greek Revival houses in north Mississippi.',
look='Four fluted Ionic columns, a balcony on brackets over the front door, and dentil trim on the pediment and wings. Large trees '
'screen much of it.',
accn='107 South Main Street. Private house: look from the sidewalk.',
links=[DF,MD(25450)],
brick='?',stars='3'),

N('fontaine-winston-house-pontotoc','Fontaine-Winston House','Pontotoc','ms','house','standing',34.24170,-88.99682,'exact','view','walk','','1851',
'A two-storey frame Greek Revival house built in 1851, one of three houses in the historic district that date from before the '
'Civil War.',
look='A two-storey front porch on four square panelled columns, a balcony with a crossed diamond railing, double doors with side '
'and top lights on both floors, and a scalloped wooden trim round the eaves.',
accn='197 South Main Street. Private house: look from the sidewalk.',
links=[DF,MD(25466)],
brick='?',stars='2'),

N('oldest-house-pontotoc','J. P. Jones House (the "Oldest House")','Pontotoc','ms','house','standing',34.24667,-88.99766,'exact','view','walk','','c.1836–1840',
'A small brick house of one and a half storeys, said to be the oldest in Pontotoc and most likely built between 1836 and 1840. The '
'porch has been altered; the National Register form says much of the rest is original.',
look='A side-gabled brick front five openings wide, a short porch on four square tapered columns, and a chimney at each end. Trees '
'shade it.',
accn='Green Street, at the southeast corner with Liberty Street. Private house: look from the street.',
links=[DF,MD(25394)],
brick='?',stars='2'),

N('pontotoc-community-house','Pontotoc Community House','Pontotoc','ms','civic','standing',34.25240,-88.99960,'exact','view','walk','','1935',
'A community house built in 1935 with federal relief money, and a Mississippi Landmark since 1999. It is much like the community '
'houses built at Grenada and Winona.',
look='Stone-faced walls and gables with false half-timbering, in the Tudor manner.',
accn='144 North Main Street. See it from the street or the parking lot; whether the public may go in was not checked.',
links=[MD(25492)],
brick='?',stars='2'),

N('pontotoc-city-cemetery','Pontotoc Cemetery','Pontotoc','ms','burial','standing',34.25500,-89.00130,'site','view','walk','cemeteries','1836',
'The town’s old burying ground, on land given by the Chickasaws and the United States government, with its earliest known burial in '
'1836. A state marker says 123 Confederate dead lie here. It is a Mississippi Landmark. The missionary Thomas C. Stuart is also '
'buried here, a history of White Zion church says.',
look='Rows of old and newer stones; which graves are most worth finding was not checked.',
accn='North Main Street (Highway 9), south of Warren Street. Who looks after it and whether it has closing hours were not checked.',
links=[MD(25500),HM(171664,'Pontotoc Cemetery'),L('MSGenWeb: History of White Zion Church','https://msgw.org/pontotoc/churches/whitezionhistory.htm')],
brick='?',stars='2'),

N('lochinvar-pontotoc','Lochinvar','Pontotoc','ms','mansion','standing',34.21566,-89.00630,'exact','view','drive','','1836',
'A Greek Revival plantation house begun in 1836 by Robert Gordon, a Scottish-born trader who founded the town of Aberdeen. It is a '
'frame house of two and a half storeys with a two-storey entry portico and clipped-gable roof, and once carried an eight-sided '
'cupola. A tornado badly damaged it in 2001 and it has since been restored. It is on the National Register.',
look='The tall columned portico with its balcony, and the unusual clipped gables. An old bois d’arc (Osage orange) tree beside the '
'house also came through the tornado. The picture here is from 1891.',
accn='Private house off Lochinvar Loop (County Road 141), by Highway 15 south of town; do not enter the drive. A state marker on the '
'highway points to it. How much can be seen from a public road was not checked.',
links=[W('Lochinvar (Pontotoc, Mississippi)'),L('National Register form, Lochinvar (PDF)','https://www.apps.mdah.ms.gov/nom/prop/25539.pdf'),MD(25539),HM(102729,'Lochinvar')],
brick='?',stars='3'),

N('white-zion-presbyterian-church','White Zion Presbyterian Church','Pontotoc','ms','worship','standing',34.23600,-88.83432,'exact','view','drive','','1845–1848',
'A Presbyterian congregation organized in 1841 moved here from Spring Hill and finished a new church of yellow poplar in the spring '
'of 1848, with main timbers 56 feet long in one piece; painted white, it was called White Zion. The state inventory dates the '
'building to 1845. Its record holds a 1930s photograph of a tall two-storey frame church with two front doors.',
look='A white church with a steeple in a large old cemetery. Whether today’s building is the one of the 1840s, altered, has not '
'been checked.',
accn='Highway 6 east of Pontotoc. An active church and its cemetery: see them from the road or ask at the church.',
links=[MD(25566),L('MSGenWeb: History of White Zion Church','https://msgw.org/pontotoc/churches/whitezionhistory.htm'),
L('MSGenWeb: 150 years of White Zion','https://www.msgw.org/pontotoc/churches/whitezion150.htm')],
brick='?',conf='mixed',stars='2'),

N('randolph-school-building','Randolph School building','Randolph','ms','school','standing',34.18231,-89.17045,'exact','view','drive','','1930s–1940s',
'Randolph’s school began about 1850 and moved here in the 1920s; the campus grew in the 1930s and 1940s, and the high school closed '
'in 1972. A long stone building of those years still stands and was signed as the Randolph Community Center. The state inventory '
'position that falls on it is that of the vocational building of 1939, but which of the school’s buildings it is has not been '
'confirmed.',
look='Walls of many-coloured fieldstone, a rusting tin hip roof with brick chimneys, small hoods over the doors and one wide double '
'door. A state marker stands in front by the road.',
accn='Old Highway 9 and Randolph Loop Road. See it from the road; who holds it now was not checked.',
links=[HM(171667,'Randolph School'),MD(37742,'Mississippi inventory record: vocational building')],
brick='some',bcol='red',conf='mixed',stars='2'),

N('ecru-ffa-building','Ecru High School FFA Building','Ecru','ms','school','standing',34.35292,-89.02407,'exact','view','drive','','1938',
'A small school building put up in 1938 by the National Youth Administration, a New Deal program that trained and paid young '
'people, for the Future Farmers and Future Homemakers of Ecru High School. It is faced in local stone and has been a Mississippi '
'Landmark since 2006. The state record says it was in use as a Head Start center, with the inside changed.',
look='The stone walls, the little sloped awnings over the doors and the tall nine-over-nine windows.',
accn='Central Avenue, on the old school grounds. A working building with children in it: look from the street only.',
links=[MD(37802)],
brick='?',stars='2'),
]

PIN_NOTES={
'pontotoc-town-square-main-street':'The pin is in the town square, placed by the state inventory point and aerial pictures.',
'pontotoc-county-courthouse-ms':'The pin is on the courthouse, checked on aerial pictures.',
'town-square-post-office-pontotoc':'The state inventory point, checked on aerial pictures.',
'first-baptist-church-pontotoc':'The pin is on the domed church, checked on aerial pictures.',
'first-presbyterian-church-pontotoc':'The pin is on the cross-shaped roof, checked on aerial pictures.',
'first-methodist-church-pontotoc':'The state inventory point, checked on aerial pictures.',
'thomason-house-pontotoc':'The pin is on the roof seen on an aerial picture of September 2025, by the state inventory point.',
'fontaine-winston-house-pontotoc':'The state inventory point, on the house in an aerial picture of September 2025.',
'oldest-house-pontotoc':'The pin is on the roof seen on an aerial picture of September 2025, by the state inventory point.',
'pontotoc-community-house':'The state inventory point, on a large building in aerial pictures.',
'pontotoc-city-cemetery':'The pin is in the cemetery, checked on aerial pictures.',
'lochinvar-pontotoc':'The pin is on the house, found on aerial pictures; Wikipedia’s point is about 20 m east of it.',
'white-zion-presbyterian-church':'The pin is on the church, seen on an aerial picture of September 2025.',
'randolph-school-building':'The pin is on the building, seen on an aerial picture of September 2025; its identity was checked against a photograph taken from the road.',
'ecru-ffa-building':'The state inventory point, on the building in an aerial picture of September 2025.',
}
