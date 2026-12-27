#!/usr/bin/env python3
# Prentiss County, Mississippi (Booneville, its part of Baldwyn, and the country round them), batch ms_jdbt, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), the National Register form for the Downtown Booneville Historic District, the Historical Marker Database
# and the Prentiss County pages of MSGenWeb.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
DIST=L('National Register form, Downtown Booneville Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/154.pdf')

BATCH={'key':'ms_jdbt','label':'Mississippi: Prentiss County','added':'2026-12-27 06:19'}

PLACES=[
N('old-post-office-booneville-ms','Old Booneville Post Office (Chancery Building)','Booneville','ms','post','standing',34.65639,-88.56352,'site','view','walk','','1939',
'The town post office of 1939 on the courthouse square, later used by the county as its Chancery Building. It is Colonial '
'Revival. A mural by the painter Stefan Hirsch was put up in the lobby in 1943.',
look='Red brick on a raised basement under a limestone frieze, a half-round porch on two fluted limestone piers at the top of '
'curved granite steps, and a small eight-sided cupola on the roof. The cornerstone of 1939 is still in place.',
accn='100 North Main Street, on the courthouse square. A county office: see the outside from the street, and ask during '
'office hours about the mural inside.',
links=[MD(25645),DIST],
brick='yes',bcol='red',stars='3',arch='Louis A. Simon',archw='The cornerstone names Louis A. Simon as supervising architect (state inventory photograph)',
stone='HENRY MORGENTHAU JR SECRETARY OF THE TREASURY JAMES A FARLEY POSTMASTER GENERAL LOUIS A SIMON SUPERVISING ARCHITECT NEAL A MELICK SUPERVISING ENGINEER 1939',
stonew='Read from a state inventory photograph of the cornerstone, 2016'),

N('mo-railroad-depot-booneville-ms','Booneville depot (Rails to Trails Museum)','Booneville','ms','rail','standing',34.65534,-88.56198,'site','open','walk','stations','c.1890',
'The Mobile & Ohio Railroad\'s wooden passenger and freight depot, shown on the fire insurance map of 1904. The state '
'inventory says it holds the Chamber of Commerce offices and the Rails to Trails Museum.',
look='Board-and-batten front, a hipped roof with wide eaves on heavy wooden brackets, and square brick posts holding up the '
'porch that wraps around it. A red caboose stood beside it in the state photographs of 2009.',
accn='100 West Church Street, beside the railroad: stay off the tracks. Museum hours were not found, so call ahead.',
links=[MD(25624),DIST],
brick='some',bcol='red',stars='3',hours='?'),

N('cunningham-house-booneville-ms','Cunningham House','Booneville','ms','house','standing',34.65570,-88.56153,'exact','view','walk','','c.1865',
'A small one-story wooden house of about 1865, older than any of the brick stores round it. It once stood at the corner of '
'First and State streets and was moved to the railroad side near the depot, where the state inventory lists it as a museum.',
look='White clapboards, a side-gabled roof, a tall red brick chimney on one end and a door with a three-pane window over it.',
accn='Just north-east of the depot at 100 West Church Street. See the outside; ask at the depot about going in.',
links=[MD(2145903257),MD(25682,'State inventory: the house at its old address')],
brick='some',bcol='red',stars='2'),

N('von-theatre-booneville-ms','Von Theatre','Booneville','ms','theatre','standing',34.65469,-88.56405,'site','view','walk','','c.1935',
'A wedge-shaped two-story brick theatre that first shows on the 1943 fire insurance map. The state inventory says Elvis '
'Presley, and Johnny Cash and the Tennessee Two, played here.',
look='The narrow end of the wedge, cut to fit the angle of the street, and the deep entrance set on a slant to the sidewalk. '
'The state photographs of 2016 show it gutted for renovation, so the front may look different now.',
accn='206 College Street. View from the sidewalk.',
links=[MD(2145903263),DIST],
brick='yes',bcol='red',stars='2'),

N('booneville-hardware-company','Booneville Hardware Company building','Booneville','ms','shop','standing',34.65567,-88.56422,'site','view','walk','','1902',
'A three-story brick hardware store, rebuilt in 1902 after a fire (the district form dates the fire to 1899, the state '
'inventory to 1900). The second floor was first used to build wagons, which went down to the ground floor on freight '
'elevators.',
look='Brick pillars with slim cast-iron ones beside them, round-topped windows on the second floor, a recessed pair of doors '
'with oval glass, and the company name painted across the top.',
accn='112 South Main Street, at the corner of Market Street. View from the sidewalk.',
links=[MD(25657),DIST],
brick='yes',bcol='red',stars='3'),

N('sutherland-building-booneville-ms','Sutherland Building','Booneville','ms','shop','standing',34.65524,-88.56330,'site','view','walk','','c.1924',
'A four-story brick building put up by Dr. W. H. Sutherland, founder of the first hospital in Booneville. The National Register '
'form says it was the tallest building in town, with rooms upstairs for doctors and dentists.',
look='Narrow and tall, three windows across on the second floor and four on each floor above, over a shop front with panels '
'of colored glass or tile.',
accn='114 College Street. View from the sidewalk.',
links=[MD(25641),DIST],
brick='yes',bcol='red',stars='2'),

N('prentiss-county-progress-building','Prentiss County Progress building','Booneville','ms','shop','standing',34.65585,-88.56399,'site','view','walk','','c.1890',
'A two-story brick store with offices upstairs. Insurance maps of 1904 and 1910 put a jeweler here, and when the state '
'photographed it in 2016 it was the office of the Prentiss County Progress newspaper.',
look='Painted yellow brick with shaped hoods over three tall upstairs windows, a brick cornice, iron pilasters round the shop '
'front and a green door. The cast-iron doorstep is stamped with the name T. H. Morton.',
accn='106 South Main Street. View from the sidewalk.',
links=[MD(25653),DIST],
brick='no',bcol='painted',stars='2'),

N('college-street-arched-stores-booneville','Arched-window store row, College Street','Booneville','ms','shop','standing',34.65518,-88.56337,'site','view','walk','','c.1890',
'A two-story brick row of three stores near the railroad, from about 1890.',
look='Six tall upstairs windows under rounded brick arches, a small vent over each, and seven stepped courses of brick along '
'the top. Next door on the corner of Market Street is the Cox & Blythe drug store, one of the first big buildings there, '
'with a newer brick front and its old arched windows still on the side.',
accn='116 to 120 College Street. View from the sidewalk.',
links=[MD(25642),MD(25643,'State inventory: the Cox & Blythe building'),DIST],
brick='no',bcol='painted',stars='2',apart='sutherland-building-booneville-ms: neighbouring buildings, 114 and 116 to 120 College Street'),

N('101-south-main-booneville-ms','Two-story porch building, South Main Street','Booneville','ms','shop','standing',34.65591,-88.56349,'site','view','walk','','c.1924',
'A two-store brick building from about 1924. Insurance maps show the corner was to be rebuilt after a fire by 1910, and was '
'built again by 1924.',
look='A wooden porch and balcony two stories high across the whole front, rounded-top windows upstairs, and cast-iron '
'pilasters below decorated with rings and crossbars.',
accn='101 South Main Street, facing the courthouse square end of Main. View from the sidewalk.',
links=[MD(25650),DIST],
brick='no',bcol='painted',stars='3'),

N('109-south-main-booneville-ms','Cast-iron storefronts, 109 and 111 South Main','Booneville','ms','shop','standing',34.65574,-88.56368,'site','view','walk','','c.1924',
'A two-story brick row of two stores. The state inventory says the walls were partly standing after a fire in 1910, and the '
'row was built again after another in 1924.',
look='Highly worked cast-iron pilasters beside the left doorway, a saw-tooth brick cornice over four blank brick sign panels, '
'and a later iron balcony across the front.',
accn='109 and 111 South Main Street. View from the sidewalk.',
links=[MD(25655),DIST],
brick='no',bcol='painted',stars='2'),

N('market-street-arched-stores-booneville','Brick store front, Market Street','Booneville','ms','shop','standing',34.65546,-88.56388,'site','view','walk','','c.1890',
'A two-story brick commercial building of the 1890s on Market Street, one of the older fronts left in downtown Booneville.',
look='Red brick with tall arched windows upstairs, some of the recesses between them bricked, and corbelled brickwork above. '
'The shop windows were partly boarded when the state photographed it in 2016.',
accn='210 and 212 Market Street. View from the sidewalk.',
links=[MD(25667),DIST],
brick='yes',bcol='red',stars='2'),

N('old-first-baptist-church-booneville-ms','Old sanctuary, First Baptist Church','Booneville','ms','worship','standing',34.65589,-88.56490,'site','view','walk','','1912–1917',
'The Baptist church\'s Neoclassical sanctuary, built from 1912 to 1917. The congregation\'s newer buildings stand beside it.',
look='Four tall white columns under a triangular gable edged with small blocks, two arched doorways and tan brick walls with '
'arched windows.',
accn='First Street, west of the old business blocks. View from the street.',
links=[MD(25671)],
brick='no',bcol='buff',stars='3'),

N('first-methodist-church-booneville-ms','First United Methodist Church','Booneville','ms','worship','standing',34.65687,-88.56542,'site','view','walk','','1928',
'A Gothic and Tudor style brick church of 1928. An earlier Methodist church stood where the old post office is now.',
look='A great pointed window filled with stone tracery over an arched doorway, stone trim against tan brick, and buttresses '
'down the long side.',
accn='400 West Church Street. View from the street.',
links=[MD(25672),MD(25645,'State inventory: the old church site under the post office')],
brick='no',bcol='buff',stars='3'),

N('burton-school-booneville-ms','Old Burton Schoolhouse','Booneville','ms','school','standing',34.63484,-88.34028,'exact','view','drive','','1922–1923',
'A one-story brick school built in 1922–23 on land given by the local doctor, Bolivar Smith. It closed in 1958, served as a '
'church from 1966 to 1982 and then a community center, and neighbours began restoring it in 1995. It is a Mississippi '
'Landmark.',
look='Red brick under a hipped roof, with a double row of bricks arched over the doors and windows. The walls are three '
'bricks, 13 inches, thick.',
accn='At Burton on Highway 30, about 12 miles east of Booneville. A community building: look from outside unless it is open '
'for an event.',
links=[L('MSGenWeb: Burton School, by Ruth McCoy','https://msgw.org/prentiss/burtons-hist.htm'),MD(25706)],
brick='yes',bcol='red',stars='3'),

N('little-blackland-church-booneville-ms','Little Blackland Church (Blackland Methodist)','Booneville','ms','worship','standing',34.64129,-88.66639,'exact','view','drive','','1933',
'The Blackland Methodist church was founded in 1857 by the Rev. Joseph M. Wells, later a Confederate colonel. The church was '
'taken down and rebuilt on this spot, about 100 yards south, in 1933. It was restored from 2015 as an events hall and '
'community center.',
look='A long white wooden church with a gable front and a small gabled porch, with the state marker beside it. Wells is buried '
'in the Blackland cemetery just to the north.',
accn='At Blackland, west of Booneville. A private events hall: look from the road or the lot, and ask before going further.',
links=[HM(219966,'Blackland Methodist Church'),HM(155399,'Blackland Church and Cemetery')],
brick='no',bcol='none',stars='2'),

N('private-john-allen-house-baldwyn','Private John Allen House (Carrollville)','Baldwyn','ms','house','standing',34.52694,-88.64885,'exact','view','drive','','1907',
'A big white wooden house of 1907 that the state inventory calls the Private John Allen House, or Carrollville. "Private" '
'John Allen, a soldier and famous wit, kept Congress laughing from 1885 to 1901, as his roadside marker puts it.',
look='Four square columns two stories tall across the front, a balcony between them upstairs, green shutters and two chimneys.',
accn='1328 Carrollville Road, Baldwyn. A private home among big trees: look from the road.',
links=[MD(25621),HM(154988,'Private John Allen')],
brick='no',bcol='none',stars='3'),

N('142-industrial-road-house-baldwyn','Old house, 142 Industrial Road','Baldwyn','ms','house','standing',34.52412,-88.63147,'exact','view','drive','','c.1890',
'A wooden house of about 1890 on the north side of Baldwyn, in the Prentiss County part of town.',
look='Steep gables, pale blue boards and a porch that wraps around the corner on slim posts, in the state photographs of 2009.',
accn='142 Industrial Road, Baldwyn. A private home: look from the road.',
links=[MD(2145885516)],
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
'old-post-office-booneville-ms':'The state inventory point, on the building on the aerial.',
'mo-railroad-depot-booneville-ms':'The state inventory point, on the depot roof on the aerial.',
'cunningham-house-booneville-ms':'The state inventory point, on the small roof by the tracks on the aerial.',
'von-theatre-booneville-ms':'The state inventory point, on the wedge-shaped roof on the aerial.',
'booneville-hardware-company':'The state inventory point, on the corner building on the aerial.',
'sutherland-building-booneville-ms':'The state inventory point, on the building on the aerial.',
'prentiss-county-progress-building':'The state inventory point, on the row of roofs on the aerial.',
'college-street-arched-stores-booneville':'The state inventory point, on the row of roofs on the aerial.',
'101-south-main-booneville-ms':'The state inventory point, on the building on the aerial.',
'109-south-main-booneville-ms':'The state inventory point, on the row of roofs on the aerial.',
'market-street-arched-stores-booneville':'The state inventory point, on the block on the aerial.',
'old-first-baptist-church-booneville-ms':'The state inventory point, on the church roof on the aerial.',
'first-methodist-church-booneville-ms':'The state inventory point, on the church roof on the aerial.',
'burton-school-booneville-ms':'On the school roof on the aerial, a few metres north of the state inventory point.',
'little-blackland-church-booneville-ms':'On the long church roof on the aerial, matched to the marker photographs.',
'private-john-allen-house-baldwyn':'The state inventory point, on the house seen among the trees on the aerial.',
'142-industrial-road-house-baldwyn':'The state inventory point, on the house on the aerial.',
}
