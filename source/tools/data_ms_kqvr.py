# December 27, 2026: Coahoma County, Mississippi (batch ms_kqvr), claimed by name with tools/choose.py --region ms.
# Sources opened: the MDAH Historic Resources Inventory records, the 2009 Clarksdale Historic District and 1998 Friars
# Point Historic District nominations, the Bobo High School and Myrtle Hall Library nominations, HMdb marker pages, and
# USDA aerial pictures of June and August 2025 to see what still stands.
from data_b import N
def L(t,u): return [t,u]
def M(k): return 'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%s&view=facts&y=900' % k
CLK=L('National Register form, Clarksdale Historic District','https://www.apps.mdah.ms.gov/nom/dist/204.pdf')
FP=L('National Register form, Friars Point Historic District','https://www.apps.mdah.ms.gov/nom/dist/27.pdf')
BATCH={'key':'ms_kqvr','label':'Mississippi: Coahoma County','added':'2026-12-27 02:15'}

PLACES=[
N('bobo-high-school-clarksdale-ms','Bobo High School (old Clarksdale High School)','Clarksdale','ms','school','standing',34.20017,-90.57864,'exact','view','drive','','1929–1930',
'A three-story Gothic Revival high school of red brick over a white limestone first floor, designed by P.J. Krouse of Meridian and finished in the summer of 1930. It closed in 1999. The land was the Bobo family\'s plantation, and their little burying ground is still on the school grounds just west of the arcade: three rows of headstones for thirteen people, with dates from 1801 to 1895.',
look='A U-shaped building with a two-story arcade of five round arches between the rear wings. Aerial pictures of 2025 show the walls standing, parts of the roof stripped and rusty, and growth in the courtyard.',
accn='Vacant. Look from the public street and do not go in. Ownership not checked.',
links=[L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/5299.pdf'),L('State inventory record',M(5299)),L('Keith Dotson: the school and its cemetery','https://keithdotson.com/blogs/news/about-the-big-abandoned-old-high-school-with-a-cemetery-in-clarksdale-mississippi')],
conf='mixed',brick='yes',bcol='red',arch='Penn Jeffries Krouse',builder='Howell Brothers Construction',
archw='The National Register form names Meridian architect P.J. Krouse and Howell Brothers Construction',stars=4),

N('temple-beth-israel-clarksdale-ms','Temple Beth Israel','Clarksdale','ms','synagogue','standing',34.20212,-90.58536,'exact','view','drive','','1929',
'The second temple of Clarksdale\'s Jewish congregation, first called Kehilath Jacob. Their first synagogue went up on Delta Avenue (the historical marker says 1910, the district form 1906) and the larger temple on Catalpa Street followed in 1929, the year both the state inventory and the marker give; the district form says 1932. The first rabbi of Beth Israel was Aaron Freyman.',
look='Yellow brick in the Moorish style, with two towers, horseshoe-arched windows and blue columns, in the state survey photographs of 2009.',
accn='401 Catalpa Street, in a residential street. Look from the sidewalk. Its present use was not checked.',
links=[L('State inventory record',M(5277)),L('HMdb: Temple Beth Israel marker','https://www.hmdb.org/m.asp?m=89923')],
conf='mixed',brick='no',bcol='buff',stars=4),

N('cutrer-house-belvoir-clarksdale-ms','J.W. Cutrer House (Belvoir)','Clarksdale','ms','mansion','standing',34.20708,-90.57511,'exact','view','drive','','1916',
'An Italian Renaissance villa built in 1916 for lawyer J.W. Cutrer and Blanche Clark Cutrer, daughter of the town\'s founder, John Clark. The Cutrers and this house gave names and settings to works by Tennessee Williams. In 1949 it became the classroom building and convent of St. Elizabeth Catholic School. The church announced plans to demolish it in 1996; in December 1999 plans were unveiled to use it as part of a college campus, and the 2009 district form found it under restoration.',
look='A white stucco house two stories high with projecting wings, rows of tall glazed doors under fan lights, and a red tile roof with dormers.',
accn='109 Clark Street. Its present use and hours were not checked: look from the street.',
links=[L('HMdb: J.W. Cutrer House marker','https://www.hmdb.org/m.asp?m=89922'),L('State inventory record',M(5291)),CLK],
conf='mixed',brick='no',bcol='maybe',arch='Bayard Cairns',
archw='The marker names Memphis architect Bayard Cairnes; the district form spells it Cairns',stars=3),

N('old-greyhound-station-clarksdale-ms','Old Greyhound Bus Station','Clarksdale','ms','civic','standing',34.20163,-90.57183,'exact','view','drive','','c. 1936',
'A small Art Deco bus terminal of about 1936 by the Greyhound company\'s own architect, Arrasmith. In December 1961 it became the first racially desegregated bus station in Mississippi. It was restored in 2000 and 2001.',
look='A one-story, L-shaped station with a rounded parapet over the corner entrance, a tall neon sign rising from the stepped top, and a ribbon of windows along the long walls.',
accn='300 Issaquena Avenue at Third Street. Look from the street. Its present use and hours were not checked.',
links=[L('State inventory record',M(5292)),CLK],
conf='mixed',brick='?',arch='William S. Arrasmith',
archw='The state inventory names the Greyhound company\'s corporate architect W.A. Arrasmith; the Greyhound architect of that name is William Strudwick Arrasmith',stars=3),

N('mcwilliams-building-clarksdale-ms','McWilliams Building','Clarksdale','ms','shop','standing',34.20173,-90.57312,'exact','view','drive','','1916–1917',
'Clarksdale\'s first skyscraper, seven stories over a basement, put up by R.N. McWilliams when cotton money was running high. Work began on 16 May 1916 on a contract of $175,000, and it opened on 1 January 1917. It held a department store and a theater, and had a garden on the roof, the Delta Roof Garden, where the National Guard was later allowed to drill. Designed by John Gaisford of Memphis.',
look='A tall brick block at the corner of Yazoo Avenue and Third Street, with piers running up the corners to plaster ornament, rows of paired windows, a fire escape, and the windows of the top floor filled in.',
accn='266 Yazoo Avenue, downtown. Look from the sidewalk. Present use not checked.',
links=[CLK,L('State inventory record',M(5285))],
conf='mixed',brick='no',bcol='buff',arch='John Gaisford',archw='National Register district form',stars=3),

N('new-alcazar-hotel-clarksdale-ms','New Alcazar Hotel','Clarksdale','ms','hotel','standing',34.20164,-90.57365,'exact','view','drive','','1914–1915',
'A four-story hotel designed by Charles O. Pfeil and built in 1914 and 1915, with storefronts along the street and rooms above. The radio station WROX, which the blues marker says started on Delta Avenue, later moved into the building. The state record gives 1914 to 1915; the district form lists it under 1911, remodeled in 1947.',
look='A big U-shaped brick block with a deep decorative cornice, a band of herringbone brick, and a slanted corner entrance at Yazoo Avenue and Third Street.',
accn='121 Third Street. Look from the sidewalk. Present use not checked.',
links=[L('State inventory record',M(5267)),CLK,L('HMdb: WROX Radio marker','https://www.hmdb.org/m.asp?m=90033')],
conf='mixed',brick='?',arch='Charles O. Pfeil',archw='State inventory and National Register district form',stars=3),

N('old-city-hall-clarksdale-ms','Old Clarksdale City Hall','Clarksdale','ms','gov','standing',34.20201,-90.56993,'exact','view','drive','','1916–1917',
'The city hall of 1916 and 1917, designed by Charles O. Pfeil and built by R.H. Byrd of Memphis. The first cost was $30,000, and work was slowed by the shortage of materials in the First World War. The fire department was in the east side until 1956, when the building was remodeled. It was made a Mississippi Landmark in 1987.',
look='A two-story Neoclassical brick front with eight arched windows on the ground floor beside the double door, eight square-headed ones above, and a deep cornice with dentils.',
accn='416 Third Street. Look from the sidewalk. Present use not checked.',
links=[L('State inventory record',M(5260)),CLK],
conf='mixed',brick='?',arch='Charles O. Pfeil',builder='R. H. Byrd',archw='National Register district form and state inventory',stars=2),

N('civic-auditorium-clarksdale-ms','Clarksdale Civic Auditorium','Clarksdale','ms','theatre','standing',34.20340,-90.56949,'exact','view','drive','','1939',
'A tall Art Moderne auditorium of poured concrete by E.L. Malvaney, a New Deal project of the Public Works Administration. The sources disagree on its date: the state record says 1939, the district form lists 1935 and also says it was completed in 1943. A National Guard armory was added at the back in 1944, and Elvis Presley gave three concerts here in 1955.',
look='A relief of a robed woman on the front above a row of metal windows, rounded front corners, fluted columns and bands of glass block over the doors.',
accn='506 Second Street East. Look from outside; events and opening times were not checked.',
links=[L('State inventory record',M(5293)),CLK],
conf='mixed',brick='no',bcol='none',arch='E. L. Malvaney',archw='State inventory and National Register district form',stars=3),

N('first-baptist-mb-church-clarksdale-ms','First Baptist M.B. Church','Clarksdale','ms','worship','standing',34.19827,-90.57308,'exact','view','drive','','c. 1918',
'A Gothic Revival church for a Black congregation founded in the late 1880s as Macedonia Missionary Baptist Church near the Sunflower River. It moved to this spot in 1918 and took the name First Baptist in 1927. The church hosted civil rights meetings in the summer of 1964.',
look='A red-painted brick front with a square, crenellated tower at each end, three round arches at the top of a wide flight of steps, and tall stained glass above.',
accn='115 Martin Luther King Boulevard (Fourth Street). A church: look from the sidewalk, and ask before going in. Service times not checked.',
links=[L('HMdb: First Baptist M.B. Church marker','https://www.hmdb.org/m.asp?m=90063'),L('State inventory record',M(35763)),CLK],
conf='mixed',brick='no',bcol='painted',stars=3),

N('first-methodist-church-clarksdale-ms','First United Methodist Church','Clarksdale','ms','worship','standing',34.20378,-90.57040,'exact','view','drive','','1916–1917',
'An Italian Romanesque church of red brick by the architect Charles O. Pfeil, built by James Alexander. The district form and the state record\'s note say 1916; the record\'s date field says 1917. It was remodeled in 1974.',
look='Gables facing all four ways around an eight-sided lantern topped with a wooden cross, corbelled brick cornices, arched upper windows and a cut-stone entrance.',
accn='405 Second Street East. A church: look from the sidewalk. Service times not checked.',
links=[L('State inventory record',M(5281)),CLK],
conf='mixed',brick='yes',bcol='red',arch='Charles O. Pfeil',builder='James Alexander',archw='National Register district form',stars=3),

N('st-georges-episcopal-church-clarksdale-ms','St. George\'s Episcopal Church','Clarksdale','ms','worship','standing',34.20463,-90.57142,'exact','view','drive','','c. 1902–1904',
'A small brick Gothic church in the shape of a cross. The state record dates it to 1904, the district form to about 1902. It is much like the Episcopal churches at Greenwood and Winona, though plainer in its tower.',
look='A tall front gable with a large pointed window of stained glass between two narrow ones, and a square tower with a six-sided pointed roof and a wooden cross.',
accn='106 Sharkey Avenue. A church: look from the sidewalk. Service times not checked.',
links=[L('State inventory record',M(5252)),CLK],
conf='mixed',brick='yes',bcol='red',stars=3),

N('myrtle-hall-branch-library-clarksdale-ms','Myrtle Hall Branch Library','Clarksdale','ms','library','ruins',34.19576,-90.56088,'exact','view','drive','','1930',
'A small brick library built for Black readers in the years of segregation, on the grounds of the Myrtle Hall School, and dedicated in May 1930. It is one of only a handful of library buildings put up for Black Mississippians in that era. A brick wing was added in 1967, the library closed in 1981, and the building was listed in the National Register in 2018.',
look='The 1930 wing is a one-story gabled brick building with a wide cornice; the 1967 wing has a porch on four brick piers. Aerial pictures from 2021 to 2025 show the old wing apparently open to the sky.',
accn='1109 State Street. Abandoned and in bad repair: look from the sidewalk and do not go in.',
links=[L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/5304.pdf'),L('State inventory record',M(5304))],
conf='mixed',brick='yes',bcol='red',stars=3),

N('riverside-hotel-clarksdale-ms','Riverside Hotel','Clarksdale','ms','hotel','standing',34.19488,-90.57243,'exact','view','drive','','c. 1925',
'First the G.T. Thomas Hospital, which served Black patients of the Delta. The blues singer Bessie Smith died here on 26 September 1937 after a car crash on Highway 61. Since 1944 it has been the Riverside Hotel, where traveling musicians stayed and some lived, among them Sonny Boy Williamson II, Ike Turner and Robert Nighthawk.',
look='A plain two-story house of brick and siding with a hipped porch roof on triangular braces over the front doors, on the bank of the Sunflower River.',
accn='615 Sunflower Avenue. Private hotel: look from the street. Whether it is taking guests was not checked.',
links=[L('HMdb: Riverside Hotel marker','https://www.hmdb.org/m.asp?m=90062'),L('State inventory record',M(37906)),CLK],
conf='mixed',brick='?',stars=3),

N('second-street-store-row-friars-point-ms','Second Street store row, Friars Point','Friars Point','ms','shop','standing',34.37095,-90.63901,'exact','view','drive','','c. 1900',
'The 600 block of Second Street: a row of one-story brick stores of about 1900, the last of them Hirsberg\'s Drugstore at number 649. In the blues years musicians played in front of stores such as Hirsberg\'s. Friars Point was the county seat from 1850 until Clarksdale took over.',
look='Painted brick fronts under flat metal awnings, each with three sign panels above, little metal vents, stepped brick corbels and saw-tooth brickwork along the top. Aerial pictures of August 2025 show the back parts roofless with trees growing inside.',
accn='A public street. Stay outside: the roofs and walls behind are failing.',
links=[FP,L('HMdb: Robert Nighthawk marker','https://www.hmdb.org/m.asp?m=160406'),L('State inventory record, 601 Second Street',M(5364))],
conf='mixed',brick='no',bcol='painted',stars=3),

N('minie-ball-house-friars-point-ms','Robinson-Slack House (the Minie Ball House)','Friars Point','ms','house','standing',34.37377,-90.63707,'exact','view','drive','','c. 1850 or c. 1880',
'A two-story weatherboard house said to carry the mark of shelling by the Union Navy. The historical marker says James Dardis Robinson and Robinson\'s wife built it about 1850, that it is the oldest structure in Friars Point, and that local historians say the Union general Napoleon Buford used it briefly as headquarters. The National Register form dates it to about 1880 instead. It once faced the river and was moved a block east when the levee was built.',
look='A white L-shaped house with lacy decorated boards under every gable and porch roof, and a porch on round posts in the angle.',
accn='324 Second Street. A private home: look from the street only.',
links=[L('HMdb: The Minie Ball House marker','https://www.hmdb.org/m.asp?m=170392'),FP],
conf='mixed',brick='no',bcol='none',stars=3),

N('friars-point-methodist-church-ms','Friars Point United Methodist Church','Friars Point','ms','worship','standing',34.37424,-90.63650,'exact','view','drive','','c. 1915',
'The third church of a congregation organized in 1836 under a brush arbor. Its log church was burned by Union troops and the second building was destroyed by a tornado. The present brick church dates to about 1915 (the marker says about 1916).',
look='A red brick church on a Greek cross plan with a gabled vestibule, buttresses, pointed stained-glass windows and a round window high in the front gable.',
accn='208 Second Street. A church: look from the street. Service times not checked.',
links=[L('HMdb: church marker','https://www.hmdb.org/m.asp?m=170394'),FP],
conf='mixed',brick='yes',bcol='red',stars=2),

N('st-cecilia-church-friars-point-ms','St. Cecilia Catholic Church','Friars Point','ms','worship','standing',34.37525,-90.63505,'exact','view','drive','','c. 1870–1875',
'A small wooden Gothic church, dated about 1870 by the National Register form and about 1875 by the state record. It was moved a block east to save it when the river levee was built where the town\'s main street had been.',
look='One story, several gables, shingle siding, a pointed transom over the double doors and a steeple topped with a wooden cross.',
accn='101 Second Street. Look from the street. Whether services are still held was not checked.',
links=[FP,L('State inventory record',M(5339))],
conf='mixed',brick='no',bcol='none',stars=2),

N('phillip-bayou-bridge-ms','Phillip Bayou Bridge','Lula','ms','bridge','standing',34.46132,-90.52266,'exact','view','walk','','1909',
'An old truss bridge of 1909 (the state inventory\'s date) still spanning Phillip Bayou near Danforth, with no road on it any more. The woods have closed in around both ends.',
look='A metal truss span across the water among the trees, as seen in aerial pictures from 2021 to 2025. No ground photograph of it was found.',
accn='No public road reaches it: the nearest way shown is a farm track along the north bank, over private fields. Ask the landowner before crossing, and do not walk onto the old deck.',
links=[L('State inventory record',M(5407))],
conf='mixed',brick='no',bcol='none',stars=3),

N('mattson-church-mausoleum-ms','Mattson Methodist Church and mausoleum','Mattson','ms','worship','standing',34.09890,-90.51153,'exact','view','drive','','',
'A little country church with a mausoleum standing at the end of a walk beside it. The state inventory calls the mausoleum "an elegant Sullivanesque monument", meaning it follows the manner of the Chicago architect Louis Sullivan. No source found gives a date for either.',
look='A small steepled church, and about twenty meters north of it the mausoleum at the end of a straight walk.',
accn='Church grounds in the country south of Clarksdale. Look respectfully from the road, and ask before walking to the mausoleum.',
links=[L('State inventory record: church',M(5326)),L('State inventory record: mausoleum',M(102774))],
conf='mixed',brick='?',stars=3),

N('hopson-commissary-clarksdale-ms','Hopson Plantation commissary','Clarksdale','ms','farm','standing',34.15989,-90.54731,'exact','open','drive','','',
'The company store of Hopson Plantation, founded in 1852. In 1944 Hopson grew the first cotton crop planted, harvested and baled entirely by machine, with the blues pianist Pinetop Perkins among its tractor drivers. The store is now a restaurant and music venue among the old farm buildings, next to the Shack Up Inn. No date for the building was found.',
look='A white tin-roofed frame store with dormers, a porch, and "Hopson" painted on the rounded false front; long tin-roofed farm buildings stand around it.',
accn='1 Commissary Circle Road, off Highway 49 south of Clarksdale. A business: its hours were not checked.',
links=[L('HMdb: Cotton Pickin\' Blues marker','https://www.hmdb.org/m.asp?m=89921'),L('Wikipedia: Hopson, Mississippi','https://en.wikipedia.org/wiki/Hopson,_Mississippi'),L('Shack Up Inn','https://www.shackupinn.com/')],
conf='mixed',brick='no',bcol='none',hours='?',stars=3),
]

PIN_NOTES={
'bobo-high-school-clarksdale-ms':'State inventory point, on the building in the June 2025 aerial picture.',
'temple-beth-israel-clarksdale-ms':'The state point fell on the front lawn; moved onto the building from the June 2025 aerial picture.',
'cutrer-house-belvoir-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'old-greyhound-station-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'mcwilliams-building-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'new-alcazar-hotel-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'old-city-hall-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'civic-auditorium-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'first-baptist-mb-church-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'first-methodist-church-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'st-georges-episcopal-church-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'myrtle-hall-branch-library-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'riverside-hotel-clarksdale-ms':'State inventory point, on the building in the 2025 USDA aerial picture.',
'second-street-store-row-friars-point-ms':'State inventory point for 605 Second Street, in the middle of the row in the August 2025 aerial picture.',
'minie-ball-house-friars-point-ms':'The state point fell on the lawn; moved onto the house from current Esri imagery.',
'friars-point-methodist-church-ms':'State inventory point, moved a few meters onto the cross-shaped roof in the August 2025 aerial picture.',
'st-cecilia-church-friars-point-ms':'The state point fell among trees; moved to the church roof about 20 meters northeast, from current Esri imagery.',
'phillip-bayou-bridge-ms':'State inventory point, on the span across the bayou in the June 2025 aerial picture.',
'mattson-church-mausoleum-ms':'State inventory point, on the church. The mausoleum is at the end of the walk to the north.',
'hopson-commissary-clarksdale-ms':'Pinned at the Commissary Circle Road address, on the store building.',
}
