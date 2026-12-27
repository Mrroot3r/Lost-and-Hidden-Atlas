#!/usr/bin/env python3
# Madison County, Mississippi (Canton, Madison, Flora, Tougaloo and the country around), batch ms_wjik, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), National Register forms (the Canton Courthouse Square district, Mt. Zion Baptist Church, the Charles F. Smith
# House, the Kirkpatrick Dental Office, Canton Cemetery, Canton High School, the Boddie House, the Montgomery House, the
# Madison-Ridgeland school, the aircraft hangars, Sedgewood), National Park Service and Historical Marker Database pages, the
# City of Madison's venue pages and Tougaloo College's page. Pins were looked at on aerial pictures, two on bare-ground LiDAR.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
CCS=L('National Register form, Canton Courthouse Square Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/105.pdf')

BATCH={'key':'ms_wjik','label':'Mississippi: Madison County','added':'2026-12-27 09:59'}

PLACES=[
N('canton-courthouse-square','Canton Courthouse Square','Canton','ms','town','standing',32.61245,-90.03545,'site','public','walk','','c.1850–1930',
'Canton was chosen as the county seat in 1834 and laid out its square soon after. The courthouse of about 1857 stands in the middle '
'inside an iron fence of 1858 made in Cincinnati, and business blocks face it on all four sides. The National Register form calls '
'the square one of the finest groups of its kind in Mississippi.',
look='Brick and stuccoed blocks with pressed-metal cornices and window hoods. The form picks out the old Canton Bank at 127 West '
'Peace, a stone front with two columns; the three-story Gowdy building at 101 North Union, built in the 1850s with a lodge room on '
'top; the long Conwell or Trolio Hotel of about 1869 across the north part of Union Street, which lost its third floor to a fire in '
'1930; and the old Canton Theater of about 1940 at 146 West Center, with a rounded Art Moderne awning.',
accn='City streets and public sidewalks. The buildings are private or county property.',
links=[CCS,MD(19980,'State inventory: the Gowdy building'),MD(19985,'State inventory: the Trolio Hotel'),MD(19945,'State inventory: the old Canton Theater')],
brick='some',bcol='mixed',stars='3'),

N('old-canton-high-school','Old Canton High School','Canton','ms','school','standing',32.61629,-90.03437,'exact','view','walk','','1923, 1937',
'N. W. Overstreet of Jackson designed the school in 1923, mixing the low lines of the Prairie style with Tudor and Jacobean details. '
'Overstreet\'s firm added a matching wing with Art Moderne touches in 1937 (the National Register form says 1938). Classes left in '
'1969; the building was then a furniture store and a church, stood empty when listed in 1998, and has since been made into apartments.',
look='A front almost 400 feet long in dark red brick with cast stone trim, diamond patterns in the brickwork along the parapet and '
'carved open books over the doors.',
accn='3380 North Liberty Street. Apartments: look from the street.',
links=[MD(20635,'State inventory record and photographs'),NR(20635,'Canton High School')],
arch='N. W. Overstreet; A. Hays Town',archw='State inventory and National Register form: designed by N. W. Overstreet in 1923, with the later addition by Overstreet and Town',
brick='yes',bcol='red',stars='2'),

N('canton-illinois-central-depot','Canton Illinois Central Depot','Canton','ms','rail','standing',32.61199,-90.04057,'exact','view','walk','','1892, 1926',
'The state inventory says the depot was built in 1892 and enlarged in 1926; its construction date field reads about 1929. It was '
'made a Mississippi Landmark in 1988 and added to the courthouse square historic district in 1989.',
look='A long one-story station in dark red brick beside the tracks, with deep eaves, a central hipped roof with a gable and wings '
'joined to it by short links.',
accn='479 West Peace Street. Look from the street and the paved area beside it; keep off the tracks. Its present use was not checked.',
links=[MD(20073,'State inventory record and photographs'),CCS],
brick='yes',bcol='red',stars='2'),

N('old-canton-post-office','Old Canton Post Office','Canton','ms','post','standing',32.61369,-90.03662,'exact','view','walk','','1915–1916',
'A post office in the Spanish Colonial style, unusual for a government building in Mississippi, designed under Oscar Wenderoth, '
'Supervising Architect of the Treasury, and finished under James A. Wetmore. Mail left in 1988 and it passed to the county in 1989. '
'The state inventory says old post offices in Raton, New Mexico and Arkadelphia, Arkansas share its basic design.',
look='A two-story white stucco block with a flat parapet and a carved stone frame round an arched doorway.',
accn='175 North Union Street, at the corner of the square. Listed by the state as the county chancery court building; look from the '
'sidewalk.',
links=[MD(19987,'State inventory record and photographs'),CCS],
arch='Oscar Wenderoth; James A. Wetmore',archw='State inventory: designed under Oscar Wenderoth and completed under James A. Wetmore of the Treasury\'s architect\'s office',
brick='no',stars='3'),

N('grace-episcopal-church-canton','Grace Episcopal Church','Canton','ms','worship','standing',32.61281,-90.03374,'exact','view','walk','','1853',
'Canton\'s oldest church building. Bishop Leonidas Polk held the earliest Episcopal services here in 1840 and the parish was '
'organized in 1848. Jacob Larmour of Canton built the church in 1853, reportedly from a design by Frank Wills of New '
'York.',
look='White board-and-batten Carpenter Gothic: a tall front tower bristling with pinnacles, a red pointed door, a round cross above '
'it, buttresses and diamond-paned windows.',
accn='161 East Peace Street. An Episcopal parish church; service times were not checked. Look from the sidewalk.',
links=[MD(20084,'State inventory record and photographs'),HM(105600,'Grace Church')],
arch='Frank Wills',builder='Jacob Larmour',archw='State inventory: built by Jacob Larmour, reportedly from a design by Frank Wills',
brick='no',stars='3'),

N('kirkpatrick-dental-office-canton','Kirkpatrick Dental Office','Canton','ms','civic','standing',32.61418,-90.03120,'exact','view','walk','','c.1840',
'A one-room office built like a tiny Greek temple. It is believed to have started at Sharon and been moved to Canton in the 1850s. '
'It served as J. G. Kirkpatrick\'s dental office near the square, and in 1985, when the lot was sold for parking, it was moved in one '
'piece about a block and a half. The National Register form calls it the best small office of its style in Mississippi.',
look='A white wooden gable front with two fluted Ionic columns between two square piers, a denticulated cornice and a panelled '
'doorway. Trees hide much of it in summer.',
accn='229 East Center Street. Private; look from the sidewalk.',
links=[MD(20114,'State inventory record and photographs'),NR(20114,'Kirkpatrick Dental Office')],
brick='no',stars='3'),

N('canton-cemetery','Canton Cemetery','Canton','ms','burial','standing',32.60813,-90.02788,'site','public','walk','','1853',
'The town opened this ground in 1853 when the first cemetery on Fulton Street filled up. The listed older half holds more than 3,600 '
'marked graves, among them a Jewish section of about 200 in the southeast corner and about 350 Confederate soldiers on the south '
'side.',
look='Rows of obelisks, columns, carved angels, tree-trunk stones and bed-shaped graves, many family plots fenced in wrought iron, '
'and Confederate memorials on the central drive.',
accn='South Adams Street, behind the houses on East Academy Street. The town cemetery, opened by the city; visiting hours were not found. Go in daylight '
'and do not lean on the old stones.',
links=[MD(2145891225,'State inventory record and photographs'),NR(2145891225,'Canton Cemetery')],
brick='?',stars='3'),

N('mt-zion-baptist-church-canton','Mt. Zion Baptist Church','Canton','ms','worship','standing',32.61534,-90.04154,'exact','view','walk','','1929',
'The congregation was organized in 1865 by people who had been enslaved members of Canton\'s First Baptist Church. They raised this '
'building in 1929 and moved in in February 1930. In the 1960s it was the centre of the civil rights movement in Canton: marches set '
'out from its front steps, and it was called the "Church of Refuge".',
look='A large two-story Neoclassical church of red brick, with a pedimented central bay on six flat Doric columns, three tall arched '
'stained-glass windows and a porched entrance on each side.',
accn='514 West North Street. An active congregation; look from the street.',
links=[MD(20739),NR(20739,'Mt. Zion Baptist Church')],
arch='Raymond H. Spencer',archw='National Register form: Raymond H. Spencer was the architect (the state inventory writes Raymond B. Spencer)',
brick='yes',bcol='red',stars='3'),

N('charles-f-smith-house-canton','Charles F. Smith House','Canton','ms','house','standing',32.60740,-90.03328,'exact','view','walk','','c.1899',
'A spindlework Queen Anne house of about 1899 (the state inventory\'s date field says about 1895). When it was listed in 1994 it had '
'fire damage, mostly in the rear additions, but kept much of its original detail.',
look='Two and a half stories of wood with gables carrying sunbursts, a porch that wraps the corner and a second porch above it, both '
'on turned posts with spindle friezes. A brick walk leads up through old trees.',
accn='140 East Semmes Street. A private home set well back; look from the street.',
links=[MD(20748,'State inventory record and photographs'),NR(20748,'Charles F. Smith House')],
brick='no',stars='3'),

N('sacred-heart-church-canton','Sacred Heart Catholic Church','Canton','ms','worship','standing',32.61359,-90.03109,'exact','view','walk','','1928',
'The third Sacred Heart church in Canton, built in 1928 in the Romanesque style.',
look='A brick front with a large round rose window, a square bell tower to one side, rows of little arches under the gable and a '
'red tile roof.',
accn='238 East Center Street. A Catholic parish church; Mass times were not checked. Look from the sidewalk.',
links=[MD(20115,'State inventory record and photographs')],
brick='no',bcol='dark',stars='3'),

N('tougaloo-mansion','Tougaloo Mansion (Robert O. Wilder Building)','Tougaloo','ms','mansion','standing',32.40414,-90.16078,'exact','view','walk','','1850s',
'The planter John W. Boddie had this Italianate house built in the 1850s by Jacob Larmour of Canton, with woodwork from a Cincinnati '
'maker. In 1869 the American Missionary Association bought it with 500 acres for $10,500 and made it the first building of a school '
'for freed people, now Tougaloo College.',
look='A two-story wooden house under low roofs with deep bracketed eaves, a square cupola on top, floor-length windows and a great '
'doorway with a fanlight.',
accn='On the campus of Tougaloo College, a private college on County Line Road. The college\'s page said the building was under '
'construction and access might be limited; check at the entrance before walking the campus.',
links=[MD(21409,'State inventory record and photographs'),NR(21409,'John W. Boddie House'),L('Tougaloo College: The Mansion','https://www.tougaloo.edu/mansion'),L('National Park Service: Robert O. Wilder Building','https://www.nps.gov/places/robert-o-wilder-building.htm')],
arch='Jacob Larmour',archw='National Register form: the work of architect and builder J. Lamour (Larmour) of Canton',
brick='no',stars='4'),

N('woodworth-chapel-tougaloo','Woodworth Chapel','Tougaloo','ms','worship','standing',32.40406,-90.15965,'exact','view','walk','','1901',
'Built in 1901 as the chapel and auditorium of Tougaloo College, and part of the college\'s historic district.',
look='A tan brick chapel with steep crossing gables, a band of porches and a slender white bell tower with a pointed cap.',
accn='On the campus of Tougaloo College, a private college on County Line Road. Check at the entrance before walking the campus.',
links=[MD(21410,'State inventory record and photographs')],
brick='no',bcol='buff',stars='3'),

N('old-madison-ridgeland-school','Old Madison-Ridgeland Public School','Madison','ms','school','standing',32.46050,-90.11445,'exact','view','walk','','c.1910, 1922, 1936',
'The first part was a square brick school of about 1909 to 1910. In 1922 N. W. Overstreet enlarged it with a new front in the '
'Jacobethan style, and in 1936 the Public Works Administration added an Art Deco annex, the gymnasium, now the city\'s Madison '
'Square Center for the Arts.',
look='A long two-story red brick front with a hipped roof, capped brick strips between tall windows and diamond patterns over '
'the door. The annex has griffin figures and the school\'s name in raised letters.',
accn='Montgomery Street at Main Street. Look from the street. Present use of the main building was not '
'checked.',
links=[MD(21100,'State inventory record and photographs'),NR(21100,'Madison-Ridgeland Public School'),L('City of Madison: Madison Square Center for the Arts','https://madisonthecity.com/event-venue/madison-square-center-for-the-arts/')],
arch='N. W. Overstreet',archw='State inventory: enlarged and remodelled in 1922 under architect N. W. Overstreet',
brick='yes',bcol='red',stars='2'),

N('montgomery-house-madison','Montgomery House','Madison','ms','house','standing',32.46193,-90.11866,'exact','view','walk','','c.1852',
'It began about 1852 as a pioneer "dogtrot" house, with a hall through the middle that has since been closed in, and T. N. Jones '
'later doubled it with a Gothic Revival front. The city says it has had no major structural change since 1898. Jones was the first president of the Bank of Madison; the '
'Montgomery family inherited the house in 1920.',
look='A long white one-story house with two steep gables with carved bargeboards, brick chimneys and a wide front gallery with '
'quatrefoil railings and vine scrollwork.',
accn='Main Street, across from Madison Methodist Church. The City of Madison lists it as the Montgomery House and Botanic Garden, a '
'venue; opening hours were not found.',
links=[MD(21097,'State inventory record and photographs'),NR(21097,'Montgomery House'),L('City of Madison: Montgomery House and Botanic Garden','https://madisonthecity.com/event-venue/montgomery-house-botanical-gardens/')],
brick='some',stars='3'),

N('madison-wwii-hangars','Bruce Campbell Field hangars','Madison','ms','landmark','standing',32.44284,-90.10549,'exact','view','drive','','1940',
'Three hangars built in 1940 for the Mississippi Institute of Aeronautics, a private flying school that trained military pilots '
'under contract. More than 3,000 pilots had their first flying lessons here between September 1940 and July 1944. The National '
'Register form calls them the best surviving buildings of their kind in Mississippi.',
look='Three matching corrugated metal hangars in a row, each 100 by 170 feet, with rows of small-paned steel windows and big '
'sliding doors facing the apron.',
accn='Madison\'s airfield, on the east side of Old Canton Road. A working airport: look from the road and do not go onto the apron.',
links=[MD(21125),NR(21125,'Mississippi Institute of Aeronautics Aircraft Hangars')],
builder='W. J. McGee and Son; W. G. Wetmore',archw='National Register form: built in 1940 by W. J. McGee and Son and W. G. Wetmore of Jackson',
brick='no',stars='2'),

N('first-baptist-church-flora','First Baptist Church','Flora','ms','worship','standing',32.54393,-90.31121,'exact','view','walk','','1910',
'A Gothic Revival church of 1910 on Jackson Street, in the middle of the small town of Flora.',
look='Red brick with steep gables, a big pointed window, a white porch and a corner tower with an open arched belfry under a tall '
'pointed roof.',
accn='102 Jackson Street. A church; service times were not checked. Look from the street.',
links=[MD(21084,'State inventory record and photographs')],
brick='yes',bcol='red',stars='3'),

N('concord-presbyterian-church-ms','Concord Presbyterian Church','Canton','ms','worship','standing',32.78466,-89.96848,'exact','view','drive','','1853',
'A country Presbyterian church of 1853 north of Canton. A board across the front gave its name and that year when the state '
'photographed it in 1998.',
look='A plain white clapboard church with two front doors side by side, standing alone in a clearing among tall trees.',
accn='821 Loring Road. Look from the road; whether it is still used was not checked.',
links=[MD(21020,'State inventory record and photographs')],
brick='no',stars='3'),

N('sharon-methodist-church-ms','Sharon Methodist Church','Sharon','ms','worship','standing',32.65787,-89.93398,'exact','view','drive','','late 1800s',
'A wooden country church at Sharon, on Highway 43 east of Canton. The state inventory calls it a well preserved example of the rural '
'churches built across Mississippi in the later nineteenth century.',
look='A one-story frame church under old trees beside the Sharon cemetery.',
accn='Highway 43 at Sharon. Look from the road; whether it is still used was not checked.',
links=[MD(20920)],
brick='no',stars='2'),

N('sedgewood-plantation-flora','Sedgewood','Flora','ms','mansion','standing',32.61883,-90.27292,'exact','view','drive','','1842',
'The big house of a 1,200-acre cotton plantation, built in 1842. It was shifted about 50 feet in 1942 to save it from being torn '
'down, moved back and restored in 1993 and 1994, and now sits on a working farm with about 700 of the old acres.',
look='A one-story white Greek Revival cottage with a hipped roof, five bays and a Doric portico over the middle one.',
accn='2607 Virlilia Road. A private home and farm: see what you can from the road and do not go up the drive.',
links=[MD(21091,'State inventory record and photographs'),NR(21091,'Sedgewood')],
brick='no',stars='2'),

N('old-trace-milepost-104-ms','Old Trace at milepost 104.5','Ridgeland','ms','landmark','traces',32.42441,-90.08844,'exact','public','walk','','1700s–1800s',
'Two stretches of the Natchez Trace, which grew from Indian trails into a national road between the Old Southwest and the '
'northeast. Brashears Stand, an inn on the road kept by the trader Turner Brashears, was advertised in 1806.',
look='A deeply sunken track through the woods, worn far below the ground on either side, with a short loop walk down into it.',
accn='Natchez Trace Parkway, milepost 104.5, a federal park road open to all. There is a parking pull-off at the end of the turnoff.',
links=[L('National Park Service: Brashears Stand and Old Trace','https://www.nps.gov/places/brashears-stand-and-old-trace.htm'),HM(87363,'Old Trace'),
L('National Park Service: trails on the Natchez Trace Parkway (PDF)','https://www.nps.gov/natr/planyourvisit/upload/Trails-on-the-Natchez-Trace-Parkway-508-12-27-2021.pdf')],
th=[32.42465,-90.08904],thn='Old Trace pull-off (milepost 104.5)',brick='no',stars='3'),

N('boyd-mounds-natchez-trace','Boyd Mounds','Madison','ms','landmark','traces',32.45260,-90.06839,'exact','public','walk','','c.800–1100',
'An American Indian mound site that the National Park Service calls historic and sacred, to the Choctaw and other nations. Two '
'mounds were built separately, and later a third was raised over them; farming and erosion since the 1830s have worn it down. The '
'Park Service dates the trail\'s site to about 800 to 1100; its marker says pottery in the mounds was made before 700.',
look='A low, long mound in a clearing a short walk from the parking, with exhibit panels. Stay off the mound.',
accn='Natchez Trace Parkway, milepost 106.9, with parking at the end of the turnoff. A federal park road open to all. It is a sacred '
'place: walk round it and take nothing.',
links=[L('National Park Service: Boyd Site, milepost 106.9','https://www.nps.gov/places/boyd-site.htm'),HM(87364,'Boyd Site'),
L('National Park Service: trails on the Natchez Trace Parkway (PDF)','https://www.nps.gov/natr/planyourvisit/upload/Trails-on-the-Natchez-Trace-Parkway-508-12-27-2021.pdf')],
th=[32.45308,-90.06808],thn='Boyd Site parking (milepost 106.9)',brick='no',stars='2'),
]

PIN_NOTES={
'canton-courthouse-square':'On the Peace Street side of the square, seen on the aerial.',
'old-canton-high-school':'State inventory point, on the building in the aerial.',
'canton-illinois-central-depot':'State inventory point, on the station beside the tracks in the aerial.',
'old-canton-post-office':'State inventory point, on the building in the aerial.',
'grace-episcopal-church-canton':'State inventory point, on the church in the aerial.',
'kirkpatrick-dental-office-canton':'Address point, on the small roof seen in summer and winter aerial pictures.',
'canton-cemetery':'State inventory point inside the older half of the cemetery.',
'mt-zion-baptist-church-canton':'State inventory point, on the church roof in the aerial.',
'charles-f-smith-house-canton':'State inventory point, on the roof seen among the trees.',
'sacred-heart-church-canton':'The red tile roof seen on the 2025 aerial picture, west of the parish hall.',
'tougaloo-mansion':'State inventory point, on the house in the aerial.',
'woodworth-chapel-tougaloo':'State inventory point, on the chapel in the aerial.',
'old-madison-ridgeland-school':'State inventory point, on the school in the aerial.',
'montgomery-house-madison':'State inventory point, on the house in the aerial.',
'madison-wwii-hangars':'State inventory point, on the middle of the three hangars.',
'first-baptist-church-flora':'The church found on the aerial north of Jackson Street; the inventory point falls on an empty lot.',
'concord-presbyterian-church-ms':'State inventory point, on the building in its clearing.',
'sharon-methodist-church-ms':'The roof seen under the trees beside Sharon cemetery, on the aerial.',
'sedgewood-plantation-flora':'State inventory point, on the house in the aerial.',
'old-trace-milepost-104-ms':'The sunken road, read from bare-ground LiDAR shading south of the pull-off.',
'boyd-mounds-natchez-trace':'The raised oval seen on bare-ground LiDAR southwest of the parking.',
}
