# December 27, 2026: Rankin County, Mississippi (batch ms_wncw), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, National Register
# nomination forms (MDAH copies), historical marker pages (HMdb), Wikipedia, the City of Byram and St. Luke's Church web pages,
# the Preservation in Mississippi blog, and aerial pictures for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def ND(n): return L('National Register district nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def WP(t,u): return L('Wikipedia: '+t,'https://en.wikipedia.org/wiki/'+u)
BATCH={'key':'ms_wncw','label':'Rankin County, Mississippi','added':'2026-12-27 06:56'}

PLACES=[
N('downtown-brandon-ms','Downtown Brandon Town Square','Brandon','ms','town','standing',32.27310,-89.98700,'site','public','walk','','1870–1959',
'The old centre of Brandon, the county seat of Rankin County: a public square on Government Street with the courthouse at one corner and store blocks around it. '
'The town was laid out on land bought in 1828 and grew where two early roads crossed. A fire in 1924 destroyed much of the centre, the courthouse and '
'St. Luke\'s Church included. The National Register district, listed in 2010, takes in about ten acres.',
look='The 1924 courthouse (its own place on this map) and, in the middle of the square, a 37 foot Confederate monument put up in 1907 by the United Daughters of the Confederacy. '
'The nomination dates the two-story Ohleyer Building at 158 West Government Street to about 1870 and says it came through the 1924 fire. It also names the store at 200 '
'Town Square (about 1870), the Shields Building next to it (about 1883) and the large brick Rouse Building at 135 to 151 West Government Street (about 1938).',
accn='Public streets, open at any time. The buildings are businesses and private property: look from the sidewalk.',
links=[NR('10000926'),ND('214')],
brick='some',stars=3),

N('st-lukes-episcopal-brandon','St. Luke\'s Episcopal Church','Brandon','ms','worship','standing',32.27388,-89.98893,'exact','open','walk','','about 1925',
'A small white Gothic Revival church with stained glass, a block west of the town square. The congregation was organised in 1848. Its building burned in the 1924 '
'fire that swept the middle of Brandon, and this one was put up right afterwards. An addition with its own entrance was built on in 1956.',
look='Clapboard walls, an L-shaped plan, a small round stained glass window in the gable and pointed Gothic windows and doors. Photographs from 2010 show dark wooden pews, '
'a board ceiling, hanging lanterns and a tall three-part stained glass window at the end of the room.',
accn='104 North College Street, Brandon. The church lists a Sunday morning service at 10:30. Whether the building is open at other times was not checked.',
links=[HRI('25783'),ND('214'),L('St. Luke\'s Episcopal Church','https://stlukes.dioms.org/')],
brick='no',hours='Sunday service 10:30 a.m.',stars=3),

N('brandon-presbyterian-church-1870','Brandon Presbyterian Church','Brandon','ms','worship','standing',32.27150,-89.98905,'site','view','walk','','1870',
'A wooden church on South College Street with a square tower over the middle of its front and an eight-sided steeple. The Presbyterians of Brandon were formally organised '
'in 1851. The state inventory dates the building to 1870 and the district nomination to 1871.',
look='One story, with round-arched doorway and windows, keystones and louvered shutters, and a fanlight above the double doors. The walls are now covered in vinyl siding, '
'and an annex was added on the east side about 1975. Interior not checked.',
accn='209 South College Street, Brandon. Look from the sidewalk. Who uses the building today was not checked.',
links=[HRI('25784'),ND('1290')],
brick='no',stars=2),

N('stevens-buchanan-house-brandon','The Magnolias (Stevens-Buchanan House)','Brandon','ms','mansion','standing',32.26850,-89.98880,'exact','view','walk','','about 1868–1869',
'A tall white house built just after the Civil War in the old Greek Revival manner, with Italianate trim. It was the birthplace and lifelong home of Susan Blue Buchanan, '
'the first woman admitted to practise before the Mississippi Supreme Court. The state inventory dates it to about 1868; the National Register form gives 1869.',
look='Two stories under a hip roof, with a two-level porch in the middle of the front, flat-roofed galleries either side, square panelled columns, brackets and a railing of '
'vase-shaped balusters. In 1978 it still stood on eight acres with its old outbuildings, and the form says the plasterwork and woodwork inside had hardly been changed.',
accn='505 College Street South, Brandon. A private home: look from the street only.',
links=[NR('78001628'),HRI('25777'),NF('25777')],
brick='some',bcol='red',stars=3),

N('wilkinson-bible-cottage-brandon','Wilkinson-Bible Cottage','Brandon','ms','house','standing',32.26840,-89.98960,'site','view','walk','','1832, or 1925 by the state inventory',
'A low house on South College Street that the district nomination calls the oldest building left in Brandon. It traces the house to 1832 and says it was once a stagecoach stop, '
'known later as the Old Bible Homestead. The state inventory gives a date of 1925 instead. Both are reported here; which is right was not settled.',
look='Wooden walls under a metal roof, a recessed porch on square posts, windows of nine panes over nine and a double wooden door. The house is screened by trees. '
'Interior not checked.',
accn='512 South College Street, Brandon. A private home: look from the street only.',
links=[ND('1290'),HRI('25785')],
brick='?',stars=2),

N('bibbs-buchanan-house-brandon','Bibbs-Buchanan House','Brandon','ms','house','standing',32.26570,-89.98890,'exact','view','walk','','about 1850',
'A Greek Revival cottage at the south end of the old part of College Street. The state inventory dates it to about 1850 and the district nomination to 1852. A small servants\' '
'house of about 1890 to 1900 stands on the same property.',
look='A story and a half of weatherboard over a post and timber frame, three dormers in the roof, chimneys at both ends, a porch across the front on panelled posts and an '
'eight-panel double door with windows above and beside it. Interior not checked.',
accn='625 College Street South, Brandon. A private home: look from the street only.',
links=[HRI('25778'),ND('1290')],
brick='?',stars=2),

N('cocke-martin-jackson-house-brandon','Cocke-Martin-Jackson House','Brandon','ms','house','standing',32.27252,-89.97688,'exact','view','walk','','about 1840–1858',
'One of the few houses in Brandon from before the Civil War, built as the home of a farm. The National Register form dates it to about 1840 to 1845; the state inventory also '
'gives about 1858, the year of a letter that mentions a quilting party here. A new front porch came about 1910, and a tornado damaged the back of the house in 1993.',
look='A two-story white house one room deep, with a two-story porch front on giant Doric columns and a long porch across the ground floor. The rear wing was rebuilt after the '
'tornado. Interior not checked.',
accn='107 Pleasant Street, Brandon. A private home: look from the street only. Trees hide much of it in summer.',
links=[NR('97000799'),HRI('25773'),NF('25773')],
brick='?',builder='Thomas Baytop Cocke',archw='National Register form, 1997',stars=2),

N('old-brandon-cemetery','Old Brandon Cemetery','Brandon','ms','burial','standing',32.27570,-89.99220,'site','public','walk','cemeteries','1831',
'The town cemetery, laid out in 1831 along with Brandon itself, on a hill of almost nine acres. It has more than 1,000 marked graves, among them those of Governors Robert Lowry '
'and Anselm McLaurin. More than 200 soldiers from the Battle of Shiloh, Union and Confederate, lie in the middle part. Victims of yellow fever and many Black residents '
'of the town lie in unmarked ground.',
look='The oldest graves, from 1834, are on the east side. Family plots are fenced with wrought iron, pipe, brick curbs and stone walls. Look for stones carved as tree stumps '
'for members of the Woodmen of the World, a small gabled family vault and a loop of gravel drive around an open meadow.',
accn='Old Depot Road, Brandon. The nomination describes three entrances and local public ownership. No posted hours were found: go in daylight and stay off the walls and stones.',
links=[NR('10000925'),HRI('101001'),NF('101001'),HM('50906','Old Brandon Cemetery')],
brick='?',stars=3),

N('atkins-mcrae-store-brandon','Atkins-McRae Store','Brandon','ms','shop','standing',32.28160,-90.01655,'area','open','walk','','about 1910',
'An old country store that was moved behind the Brandon library and kept as part of the county museum of the Rankin County Historical Society.',
look='A wooden store building among the museum\'s other old buildings on the small hill behind the library. Interior not checked.',
accn='1475 West Government Street, behind the Brandon Public Library. No page giving museum hours was found: ask at the library or the historical society before counting on getting inside.',
links=[HRI('2145891055'),L('Rankin County museum (MSGenWeb, 2008)','https://www.msgw.org/rankin/rankinmuseum.html')],
brick='?',hours='?',stars=2),

N('hebron-academy-brandon','Hebron Academy (Rock Hill School)','south of Brandon','ms','school','standing',32.22942,-89.94215,'exact','view','drive','','1860–1861',
'A one-room schoolhouse of rough-cut stone on a wooded hill four miles south of Brandon, in a part of Mississippi with very little building stone. It was built for a private '
'academy just before the Civil War, from sandstone quarried just south of the site and limestone from west of Brandon, and stayed a school into the 1900s. In 1934 the Works '
'Progress Administration turned it into a place for recreation and gave it a new floor, ceiling and tin roof. An association was formed in 1973 to stop it being sold.',
look='Coursed rubble stone with larger blocks at the corners, five bays, chimneys at both ends, stone steps and narrow slits in the high foundation that air the floor timbers. '
'A date stone over the front door names the builder, John Yost. The roof shows on a recent aerial picture; the condition of the walls and inside today was not checked.',
accn='Hebron Hill Drive, off Highway 18 south of Brandon. The road passes close by. The 1978 National Register form says the county had taken over ownership; who owns it today '
'was not checked, so look from the road unless you have permission to walk up.',
links=[NR('78001627'),HRI('25801'),NF('25801'),WP('Hebron Academy','Hebron_Academy_(Brandon,_Mississippi)')],
brick='no',bcol='none',builder='John Yost',archw='National Register form: the date stone names him as the builder',stars=4),

N('florence-masonic-hall','Florence Masonic Hall (Evening Star Lodge)','Florence','ms','lodge','standing',32.15380,-90.13096,'exact','view','walk','','1913',
'A plain two-story brick lodge hall on Main Street. Evening Star Lodge No. 70 was chartered in 1846 at Steen\'s Creek and moved to Florence in 1902, when the town was young.',
look='A small two-story brick building standing by itself on Main Street. Its present use and inside were not checked.',
accn='100 East Main Street, Florence. Look from the sidewalk.',
links=[HRI('25824')],
brick='?',stars=2),

N('marvin-methodist-church-florence','Marvin Methodist Church','Florence','ms','worship','standing',32.15520,-90.13270,'site','view','walk','','1904',
'A Methodist church built in 1904 for a congregation formed in 1877. The state inventory notes that it looks very like a design in a 1906 book of church plans by Benjamin D. '
'Price and Max Charles Price.',
look='The old sanctuary keeps its shape, with later additions at the back and vinyl siding over the walls. Interior not checked.',
accn='211 North Church Street, Florence. Look from the street. Service times were not checked.',
links=[HRI('25842')],
brick='no',stars=2),

N('pearl-consolidated-school','Old Pearl Consolidated School (Pearl City Hall)','Pearl','ms','school','standing',32.27530,-90.13140,'exact','open','walk','','1932',
'A red brick school with white Art Deco doorways, now Pearl\'s city hall. A plaque inside says it was erected in 1932, with C. H. Lindsley as architect and J. R. Flint as '
'general contractor. A preservation blog, quoting the state inventory as it read in 2017, gave 1930 and the architect N. W. Overstreet; newspapers it quotes have the '
'consolidated school itself opening in 1929.',
look='Two matching entrances, each with a tall stepped white surround and curving white blocks beside the steps, and a row of tall windows between them. Photographs from 2018 show '
'the old bronze plaque inside and a council room.',
accn='2420 Old Brandon Road, Pearl. A working city hall: the public rooms are open during office hours, which no page read gave.',
links=[HRI('34450'),L('Preservation in Mississippi: Pearl Consolidated School','https://misspreservation.com/2017/05/31/pearl-consolidated-school/')],
brick='yes',bcol='red',hours='?',arch='C. H. Lindsley',builder='J. R. Flint',archw='The building\'s plaque, shown in a state inventory photograph',
stone='ERECTED A.D. 1932',stonew='A state inventory photograph of the bronze plaque inside the building',stars=3),

N('drakes-methodist-church-flowood','Drake\'s Methodist Church','Flowood','ms','worship','standing',32.32900,-90.09300,'site','view','drive','','1891',
'A church founded on April 20, 1858, on land given by Dr. and Mrs. Oscar Hamilton. The first log building burned after the Civil War. The historical marker says the '
'building put up in 1891 remains as the centre of the present one.',
look='A small church on a busy road, now with office buildings around it. How much of the 1891 work shows from outside was not checked.',
accn='Flowood Road (Highway 468), Flowood. Look from the road or the church grounds when it is open. Service times were not checked.',
links=[HM('152753','Drakes United Methodist Church'),HRI('38359')],
brick='?',stars=2),

N('pelahatchie-old-city-hall','Pelahatchie City Hall and Masonic Hall','Pelahatchie','ms','gov','standing',32.31340,-89.79856,'exact','view','walk','','1929',
'A two-story brick town hall with stone trim, built in 1929 to hold the city hall, the police station and the fire station downstairs, with the Masonic lodge upstairs. '
'It is the oldest surviving seat of town government in Rankin County and a Mississippi Landmark.',
look='Round-arched windows, a stone Art Deco doorway in the middle and the Masonic emblem in the arch over the central upper window. The arch of the fire engine door can still be '
'made out. Photographs from 2008 show the lodge room upstairs with its wooden chairs and platform.',
accn='705 Second Street, Pelahatchie. Look from the sidewalk. Its present use and hours were not checked.',
links=[HRI('25868')],
brick='yes',bcol='red',arch='Hull & Malvaney',archw='State historic resources inventory',stars=3),

N('shiloh-methodist-campground','Shiloh Methodist Campground','south of Pelahatchie','ms','worship','standing',32.23609,-89.83254,'exact','view','drive','','1832; tabernacle 1925',
'A camp meeting ground where Methodists have gathered every summer since 1832. It was started by settlers who came from the Orangeburg District of South Carolina. An open '
'tabernacle stands in the middle with rows of small cabins, called tents, around it. The present tabernacle, the third, was built in 1925.',
look='The square-roofed tabernacle ringed by low cabins with red and grey metal roofs, and the church buildings next to them. The age of the individual cabins was not checked.',
accn='About seven miles south of Pelahatchie. The grounds belong to the camp meeting and church: look from the road unless you are invited or there for a public service. '
'The camp meeting is held yearly in August.',
links=[HRI('25877'),HM('178821','Shiloh Methodist Campground'),L('Preservation in Mississippi: Time to Go to Meeting','https://misspreservation.com/2011/08/12/time-to-go-to-meeting/')],
brick='?',stars=3),

N('piney-woods-school-campus','Piney Woods School: the log cabins and old campus','Piney Woods','ms','school','standing',32.06184,-89.99457,'area','ask','walk','','about 1850–1948',
'A boarding school for Black students founded in 1909 by Laurence C. Jones, still running, with a campus listed on the National Register in 2020. Its oldest building is a log '
'dogtrot cabin of about 1850 that was being used as a sheep shed when Jones was given the land. The Grace Jones Memorial Cabin, a much larger log building, went up in 1939.',
look='The dogtrot cabin, two log rooms with a passage between them, round saddle-notched logs and clay-daubed wooden chimneys, now sheltered under a building around it. '
'The 1939 cabin has two gabled wings and a porch. The campus also has rock walls, brick walks and school buildings of the 1920s to 1940s.',
accn='5096 Highway 49 South, Piney Woods. A private boarding school with children on campus: contact the school and check in before visiting. No visitor hours were found.',
links=[HRI('25945'),HRI('2145888976'),HRI('2145888969'),WP('Piney Woods Country Life School','Piney_Woods_Country_Life_School'),HM('50904','The Piney Woods School')],
brick='?',stars=3),

N('byram-swinging-bridge','Byram Swinging Bridge','Byram','ms','bridge','standing',32.17666,-90.24337,'exact','view','walk','','1905',
'A wire suspension bridge over the Pearl River between Byram in Hinds County and Rankin County, built in 1905 by Byram merchants and Rankin County together. It was closed '
'to traffic in 1987 and later used as a footbridge. In August 2025 news headlines reported it closed after a woman fell through a board.',
look='Two steel towers, hanging cables and a narrow plank deck about 360 feet long, high over the river. It is one of the last of the swinging road bridges once common in Mississippi.',
accn='The city\'s directions: from I-55 take Exit 85, go to South Siwell Road, cross the railroad tracks and turn right on Garner Street. Whether the deck has reopened was not '
'checked: look from the end, and do not walk on it unless it is signed open.',
links=[NR('79003427'),L('City of Byram: history and directions','https://www.byram-ms.us/1199/Our-City'),WP('Byram Bridge','Byram_Bridge'),
L('News headline: bridge closed after a fall (WAPT, 2025)','https://www.wapt.com/article/woman-falls-through-board-of-byram-swinging-bridge/65629046')],
brick='no',bcol='none',stars=3),
]

PIN_NOTES={
'downtown-brandon-ms':'In the middle of the town square, by the monument.',
'st-lukes-episcopal-brandon':'On the church, seen from the air.',
'brandon-presbyterian-church-1870':'On the church grounds on the east side of South College Street.',
'stevens-buchanan-house-brandon':'On the house, seen from the air.',
'wilkinson-bible-cottage-brandon':'On the house under the trees at 512 South College Street.',
'bibbs-buchanan-house-brandon':'On the house, seen from the air.',
'cocke-martin-jackson-house-brandon':'On the house, moved onto the roof seen from the air.',
'old-brandon-cemetery':'The middle of the cemetery.',
'atkins-mcrae-store-brandon':'Among the museum buildings behind the library. Which roof is the store was not settled.',
'hebron-academy-brandon':'On the schoolhouse roof, seen from the air west of the road.',
'florence-masonic-hall':'On the hall, seen from the air.',
'marvin-methodist-church-florence':'On the church, seen from the air.',
'pearl-consolidated-school':'On the old school building.',
'drakes-methodist-church-flowood':'On the church, seen from the air.',
'pelahatchie-old-city-hall':'On the building on Second Street.',
'shiloh-methodist-campground':'On the tabernacle in the middle of the ring of cabins.',
'piney-woods-school-campus':'On the Grace Jones Memorial Cabin, partly hidden by pines from the air.',
'byram-swinging-bridge':'On the deck, over the river.',
}
