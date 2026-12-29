# December 27, 2026: Jefferson Davis County, Mississippi (batch ms_onxu), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH map layer and record pages, with their photographs),
# the National Register forms of the Wilkes House, the Holloway House, the 1907 House and the Prentiss Institute district,
# the Jefferson Davis County pages of MSGenWeb (with their photographs), Mississippi Rails, a MageeNews article on Hopewell
# church, and aerial pictures (USDA 2012 to 2025; Esri) for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def HRI(n): return L('State historic resources inventory record (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def MG(t,p): return L(t,'https://msgw.org/jeffersondavis/'+p)
BATCH={'key':'ms_onxu','label':'Jefferson Davis County, Mississippi','added':'2026-12-27 17:51'}

PLACES=[
N('faler-house-bassfield-ms','John Adam Faler House','Bassfield','ms','mansion','standing',31.49621,-89.73662,'site','view','walk','','1910–1911',
'A big, rambling house of concrete blocks with Queen Anne trim, built in 1910 and 1911. The state inventory recorded it in 1989 as abandoned and in very poor condition, and in even worse shape in 1997. '
'It was still standing on aerial pictures of September 2025.',
look='In state photographs of July 2014: two and a half stories of pale concrete block, gables filled with scalloped shingles, two tall chimneys, a red roof and a porch wrapping the front on turned posts with spindle rails. '
'Windows were boarded or open, parts of the porch roof were falling in, and household things stood on the porch. What is left inside was not checked.',
accn='Private property on Foote Street: look from the street only. Do not walk up to the house: it is falling in places, and somebody may be using the porch. The owner was not checked.',
links=[HRI('15379'),L('Bassfield businesses, among them Faler Bros. (Mississippi Rails)','https://msrailroads.com/Towns/Bassfield.htm')],
brick='no',stars=4,starsw='A large abandoned block house with a red roof and gingerbread porch'),

N('carraway-store-bassfield-ms','A. F. Carraway Store','Bassfield','ms','shop','standing',31.49672,-89.74179,'site','view','walk','','c.1910',
'A wooden general store of the railroad town\'s early years, dated about 1910 in the state inventory, which spells the name Caraway. A list of Bassfield businesses has A. F. Carraway running a general store here from 1926 to 1929.',
look='In photographs on the county history pages: white board walls, a tall shaped false front with A.F. CARRAWAY STORE painted across it, a tin porch roof on thin posts, a rusty metal roof and a row of small square windows along the side. '
'Aerial pictures of September 2025 show the roof still there. Whether it is still trading, and what is inside, were not checked.',
accn='At Foote and Hawkins streets in the middle of Bassfield: look from the street or sidewalk. Hours were not found.',
links=[HRI('15377'),MG('Jefferson Davis County history pages (MSGenWeb)',''),L('Bassfield businesses (Mississippi Rails)','https://msrailroads.com/Towns/Bassfield.htm')],
brick='no',hours='?',stars=3),

N('wilkes-house-bassfield-ms','Stephen H. Wilkes House','Bassfield','ms','house','standing',31.43511,-89.74899,'site','ask','drive','','c.1820–1842',
'A log house from about 1820 that Stephen H. Wilkes bought and doubled in size in 1842. He ran a sawmill, a grist mill, a cotton gin and a store on Holiday Creek, and the post office called Wilkesburg opened in his store in 1850. '
'His descendants lived in the house until 1960 and later gave it to the town of Bassfield. The house and the family cemetery are all that is left of the settlement.',
look='A story and a half under a metal roof: square-notched logs covered with weatherboards, a porch across the older part and wooden shutters. The National Register form (2006) says it has changed very little since 1842 and seems to keep some of its original paint, '
'with beaded board walls, six-panel doors and two old mantels inside, and holes where telegraph wires once came in. It also records that the house needed repairs. Aerial pictures of September 2025 show the rusty roof still in place among trees.',
accn='About five miles south of Bassfield at 1522 South Williamsburg Road. The 2006 form gives the town of Bassfield as owner: ask at the town hall before going onto the ground. The house can be looked for from the road. Do not go inside.',
links=[L('National Register nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/15383.pdf'),HRI('15383')],
brick='?',stars=3),

N('holloway-polk-house-mount-carmel','Holloway-Polk House','Mount Carmel','ms','house','standing',31.64513,-89.78807,'site','view','drive','','c.1873',
'Built about 1873 by Neil Mathison for John Fielding Holloway, a merchant, this is the only building of the 1800s left in Mount Carmel, a town laid out in 1819 that emptied after the railroads passed it by. '
'Robert Decatur "Cap" Polk, a Black planter and businessman who came to own over 600 acres, bought the house in 1911, and it was still in his family when it was listed on the National Register in 1994.',
look='A low, wide planter\'s cottage in a simple Greek Revival manner: a long front porch under the main roof with square columns, a double front door with glass above and beside it, louvered shutters and a shouldered brick chimney on the east end. '
'The form says it probably began as a dogtrot with an open hall through the middle.',
accn='A private home on the south side of U.S. Highway 84 near Highway 541: look from the road, which is busy. Do not enter the yard.',
links=[L('National Register nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/15411.pdf'),HRI('15411')],
brick='?',stars=2,builder='Neil Mathison',archw='The National Register form: built about 1873 by Neil Mathison for John Fielding Holloway'),

N('hopewell-presbyterian-church-jaynesville-ms','Hopewell Presbyterian Church','Jaynesville','ms','worship','standing',31.76790,-89.77729,'site','view','drive','','c.1850',
'A small country church of heart pine at the north end of the county. A church history quoted in a local news article says the congregation was founded in 1830, largely by Scots immigrants. '
'The state inventory dates the building to about 1850, and a National Register form nearby gives 1840 to 1850.',
look='According to the same article, the lumber was virgin pine sawed on a water-powered saw and tongued and grooved by hand, and balconies on each side of the room were built to seat enslaved members apart from white ones. '
'Aerial pictures of August 2025 show the church standing beside the road. No ground photograph was opened, so how it looks today was not checked.',
accn='1296 Mount Olive Road (a Mount Olive mailing address). The church was on a Christmas house tour in 2019. Look from outside and ask before going in; service times were not found.',
links=[HRI('15410'),L('MageeNews: Hopewell church on a Christmas tour (2019)','https://mageenews.com/1historical-hopewell-presbyterian-church-decorated-for-christmas/'),L('Named in the Holloway House form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/15411.pdf')],
brick='no',stars=3),

N('1907-house-prentiss-institute','1907 House (Magee plantation house)','Prentiss','ms','house','standing',31.59296,-89.85922,'site','ask','walk','','c.1820',
'A small plantation cottage said to date from about 1820, built for Tobias and Nancy Magee of long-leaf pine sawed by enslaved people. In 1907 Jonas and Bertha Johnson bought it and opened the Prentiss Normal and Industrial Institute in it, '
'a school for Black students that grew into a junior college and closed in 1989. It was moved about 100 feet in the 1920s.',
look='A one-story frame house under a metal roof with a deep front porch, plank doors and a small brick chimney. A 2016 National Register form says it is used as a museum, with flush board walls and ceilings and wood floors. '
'Jonas and Bertha Johnson are buried in the front yard, and the small Magee family cemetery, with a historical marker, is nearby.',
accn='On the old Prentiss Institute campus at J. E. Johnson Road and St. Stephens Road. The campus belongs to the Prentiss Institute board of trustees; ask them about going in. Museum days and hours were not found.',
links=[L('National Register nomination of the house, 1978 (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/15402.pdf'),L('National Register nomination of the campus, 2016 (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/263.pdf'),HRI('15402'),L('Wikipedia: Prentiss Institute','https://en.wikipedia.org/wiki/Prentiss_Institute')],
brick='some',bcol='red',hours='?',stars=3),

N('rosenwald-building-prentiss-institute','Rosenwald Building, Prentiss Institute','Prentiss','ms','school','standing',31.59198,-89.85811,'site','view','walk','','1926',
'The main building of the Prentiss Institute, put up in 1926 with help from the Julius Rosenwald Fund, which paid for rural schools for Black children. It held an auditorium and six classrooms. '
'Unusually for a Rosenwald school it is built of concrete block, and the National Register form calls it the only one left in Mississippi of at least thirty buildings on the same standard plan. It was restored in 2013.',
look='A long one-story H-shaped building of tan rock-faced concrete block over a tall basement, with big banks of many-paned windows, a porch between the two classroom wings and brick chimneys. '
'The form says it is used as a museum, auditorium and community center, with a small stage and a beaded board ceiling in the assembly room.',
accn='On the old campus at St. Stephens Road and J. E. Johnson Road: look from the road. Ask the Prentiss Institute board of trustees about going in; hours were not found.',
links=[L('National Register nomination of the campus (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/263.pdf'),HRI('15403'),L('Wikipedia: Prentiss Institute','https://en.wikipedia.org/wiki/Prentiss_Institute')],
brick='some',bcol='red',hours='?',stars=3),

N('pentecostal-church-of-god-in-christ-prentiss','Pentecostal Church of God in Christ','Prentiss','ms','worship','standing',31.57877,-89.77386,'site','view','drive','','c.1924',
'A small country church of concrete block east of Prentiss, dated about 1924 in the state inventory.',
look='In state photographs of April 2017: a low gabled building of rock-faced block, plastered and painted white along the sides, under a metal roof with a porch over the door. Inside were wooden pews, open ceiling joists and stacked lumber, '
'as if it was out of use or being worked on. Aerial pictures show it standing.',
accn='1223 St. Stephens Road East: look from the road. Owner, services and the inside today were not checked.',
links=[HRI('2145902780')],
brick='no',stars=2),

N('prentiss-baptist-church-ms','Prentiss Baptist Church','Prentiss','ms','worship','standing',31.60198,-89.86706,'site','view','walk','','1938',
'The Baptist church of the county seat, built in 1938 in the Gothic Revival style.',
look='A tall red brick front with pale stone trim, three pointed arches at the entrance, stepped buttresses and a thin spire.',
accn='Leaf Avenue at 3rd Street: look from the street. Service times and the inside were not checked.',
links=[HRI('15394'),MG('Photograph and address (MSGenWeb)','churches/Prentiss_BC/Prentiss_BC.html')],
brick='yes',bcol='red',stars=3),

N('prentiss-presbyterian-church-ms','Prentiss Presbyterian Church','Prentiss','ms','worship','standing',31.60308,-89.86757,'site','view','walk','','',
'The small Presbyterian church of Prentiss. No source read gives the year it was built.',
look='White plastered walls with an unusual outline: stepped and pointed gables along the side, buttresses between the windows and a tall pointed panel in the front, with a cross on the peak.',
accn='3rd Street (Highway 42) at Mississippi Avenue: look from the street. Service times and the inside were not checked.',
links=[MG('Photograph and address (MSGenWeb)','churches/Prentiss_Presbyterian/Prentiss_Presbyterian.html')],
brick='no',bcol='maybe',stars=3),

N('leaf-avenue-church-prentiss','Leaf Avenue Church (former Prentiss Methodist Church)','Prentiss','ms','worship','standing',31.60086,-89.86824,'site','view','walk','','1949',
'Built in 1949 in the Gothic Revival style for the Methodists of Prentiss, after their church of 1908 to 1909 was pulled down. It is now the Leaf Avenue Church.',
look='A buff brick front with one very large pointed window filled with carved stone tracery, over a double doorway.',
accn='2205 Leaf Avenue, at 1st Street: look from the street. Service times and the inside were not checked.',
links=[HRI('15393'),HRI('15391'),MG('Photograph and history of the name (MSGenWeb)','churches/Prentiss_UMC/Prentiss_UMC.html')],
brick='no',bcol='buff',stars=2),

N('roberts-memorial-methodist-church-bassfield','L. L. Roberts Memorial Methodist Church','Bassfield','ms','worship','standing',31.49618,-89.73976,'site','view','walk','','',
'A white wooden Methodist church in Bassfield, named as a memorial to L. L. Roberts. No source read gives the year it was built.',
look='White board walls, a steep front gable over a small porch at the top of a flight of steps, and a bell mounted on a brick stand with the church\'s name. Aerial pictures from 2018 to 2025 show the same building.',
accn='Foote Street at Caraway Avenue: look from the street. Service times and the inside were not checked.',
links=[MG('Photograph and address (MSGenWeb)','churches/Roberts/Roberts.html')],
brick='no',stars=2),

N('st-peters-catholic-church-bassfield','St. Peter\'s Catholic Church','Bassfield','ms','worship','standing',31.49490,-89.74450,'site','view','walk','','',
'The Catholic church of Bassfield. No source read gives the year it was built.',
look='A small white church with a tower over the door, a tall pointed spire with a cross, and round-headed windows of blue glass. Aerial pictures from 2012 to 2025 show the same building.',
accn='On Highway 42 at Bass-Burkett Road, behind a white fence: look from the road. Mass times and the inside were not checked.',
links=[MG('Photograph and address (MSGenWeb)','churches/St_Peter/St_Peter.html')],
brick='no',stars=2),
]

PIN_NOTES={
'faler-house-bassfield-ms':'On the red roof at the state inventory point, seen on a 2025 aerial picture.',
'carraway-store-bassfield-ms':'On the store roof at the corner the state inventory names, seen from the air.',
'wilkes-house-bassfield-ms':'On the rusty roof among the trees, seen on a 2025 aerial picture.',
'holloway-polk-house-mount-carmel':'On the house at the state inventory point, seen from the air.',
'hopewell-presbyterian-church-jaynesville-ms':'On the church beside the road, seen on a 2025 aerial picture.',
'1907-house-prentiss-institute':'On the house at the state inventory point, seen from the air.',
'rosenwald-building-prentiss-institute':'On the H-shaped building, seen from the air.',
'pentecostal-church-of-god-in-christ-prentiss':'On the church beside St. Stephens Road, seen from the air.',
'prentiss-baptist-church-ms':'On the church at Leaf Avenue and 3rd Street, placed from the county history pages and an aerial picture.',
'prentiss-presbyterian-church-ms':'On the church at 3rd Street and Mississippi Avenue, seen from the air.',
'leaf-avenue-church-prentiss':'On the church at Leaf Avenue and 1st Street, seen from the air.',
'roberts-memorial-methodist-church-bassfield':'On the church on the south side of the street, seen on a 2025 aerial picture.',
'st-peters-catholic-church-bassfield':'On the church beside Highway 42, seen on a 2025 aerial picture.',
}
