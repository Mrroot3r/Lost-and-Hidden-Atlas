#!/usr/bin/env python3
# Wilkinson County, Mississippi (Woodville, Fort Adams, Pond, Centreville), batch ms_wkvr, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), the
# National Register forms for the Woodville district, the Branch Banking House, the West Feliciana Railroad office and Holly
# Grove, the Historical Marker Database (marker texts), the MSGenWeb pages for Wilkinson County, the Camp Van Dorn Museum's
# site, Wikipedia and Mississippi Catholic. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
DIST=L('National Register form, Woodville Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/106.pdf')
def NR(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
MSG=L('Woodville historic district (MSGenWeb)','http://msgw.org/wilkinson/wville.htm')

BATCH={'key':'ms_wkvr','label':'Mississippi: Wilkinson County','added':'2026-12-27 10:44'}

PLACES=[
N('wilkinson-county-courthouse-woodville','Wilkinson County Courthouse','Woodville','ms','gov','standing',31.1036,-91.2990,'exact','view','walk','','1903',
'A domed courthouse on a shaded green, built in 1902 and 1903 to a design by James Riely Gordon, an architect known for his '
'courthouses in Texas. It replaced a two-story courthouse of 1829 and an earlier building before that. The plan is a Greek cross '
'with the doors at the corners, and the dome sits on an eight-sided drum with an open colonnade on top.',
look='Buff brick with stone trim, pedimented fronts and the dome. Inside, the National Register form describes a rotunda with two '
'balconies and the county seal set in the tile floor. A war memorial stands in front, and the old commercial rows close the square on '
'its sides.',
accn='525 Main Street, Woodville. A working county courthouse: see the outside from the square at any time. Its office hours were not '
'checked.',
links=[MD(30348),DIST,HM(130439,'Wilkinson County Courthouse')],
brick='no',bcol='buff',arch='James Riely Gordon',archw='The state inventory record and the National Register district form name J. R. Gordon.',
stars='3'),

N('branch-banking-house-woodville','Branch Banking House (African American Museum)','Woodville','ms','bank','standing',31.1030,-91.2996,'exact','open','walk','','1819',
'Finished in 1819 as a branch of the Bank of the State of Mississippi, and called the oldest bank building in the state. Brick for it '
'was laid under contract by a Natchez firm, its vault was made by a Natchez blacksmith, and the outer vault doors and locks were ordered '
'from New York. It later served the Planters\' Bank and then went into private hands. It now houses the Wilkinson County African '
'American Museum, opened in 2004.',
look='A tall, plain two-story Federal house of stuccoed brick with green shutters and iron anchor plates in the gable. The state says the '
'inside keeps unusually fine woodwork and the original vault, which is under the stairs and floored with brick.',
accn='119 Royal Oak Street, at Bank Street, Woodville. A museum; its open days and hours were not found on any page read.',
links=[MD(30370),NR(30370,'Branch Banking House'),HM(130488,'Branch Banking House')],
brick='no',bcol='maybe',stars='3',hours='?'),

N('west-feliciana-railroad-office-woodville','West Feliciana Railroad Office (Wilkinson County Museum)','Woodville','ms','rail','standing',31.1030,-91.2984,'exact','open','walk','stations','1834',
'The office and banking house of the West Feliciana Railroad, put up in 1834 for one of the first railroads in the South, a line that '
'Mississippi and Louisiana planters built between 1836 and 1842 to get cotton to the Mississippi River. The state inventory calls it '
'the third oldest railroad building still standing in the United States. It was a county welfare office before the Woodville Civic '
'Club bought it in 1973 and made it the county museum, open since 1991.',
look='A two-story stuccoed brick building with tall columned porches front and back, paved in brick. Inside are the original vault with '
'an iron door cast in Greek patterns, an elliptical stair and the old hardware.',
accn='South corner of Depot and Bank Streets, Woodville. A museum run by the Woodville Civic Club; its open days and hours were not '
'found on any page read.',
links=[MD(30297),NR(30297,'West Feliciana Railroad office'),HM(143739,'Wilkinson County Museum'),L('The Wilkinson County Museum (MSGenWeb)','https://msgw.org/wilkinson/museum.htm')],
brick='some',bcol='red',stars='3',hours='?'),

N('st-pauls-episcopal-church-woodville','St. Paul\'s Episcopal Church','Woodville','ms','worship','standing',31.1024,-91.2968,'exact','view','walk','','1824–1825',
'A small white frame church called the oldest Episcopal church building west of the Allegheny Mountains. The congregation was organized '
'in 1823, the frame went up in September 1824 and the first service was held on April 10, 1825. The church gave its bell to be melted '
'into cannon in the Civil War. Jefferson Davis\'s mother was confirmed here in 1843.',
look='A low central tower with an eight-sided belfry and a curved cap, and a small Gothic porch added later. It keeps a very old organ '
'that one account says was given in 1827 and another calls an 1837 instrument by Erben.',
accn='259 Church Street, Woodville. See it from the street; service times were not checked.',
links=[MD(30270),DIST,L('St. Paul\'s Episcopal Church (MSGenWeb)','https://msgw.org/wilkinson/st-paul.htm'),MSG],
brick='no',stars='3'),

N('woodville-methodist-church','Woodville Methodist Church','Woodville','ms','worship','standing',31.1038,-91.3033,'exact','view','walk','','1824',
'A wooden church built about 1824, called the oldest Methodist church building in Mississippi. It began in the Federal style and was '
'given Gothic windows later.',
look='A frame temple front with a tower and an eight-sided belfry, a one-bay porch, and pointed windows with late 1800s stained glass, '
'recorded in a state stained-glass survey.',
accn='Southwest corner of Main and Sligo Streets, Woodville. See it from the street; service times were not checked.',
links=[MD(30324),DIST,MSG],
brick='no',stars='2'),

N('st-josephs-catholic-church-woodville','St. Joseph\'s Catholic Church','Woodville','ms','worship','standing',31.1020,-91.2973,'exact','view','walk','','1873',
'A wooden Carpenter Gothic church opened and dedicated in 1873; before that Catholics met in private homes. The parish marked its 150th '
'year in 2023. The National Register form dates the building to about 1875.',
look='A steep gable front with a small porch with stick-work ornament and pointed windows. The form describes cast-iron gallery columns '
'and a beamed ceiling inside.',
accn='338 Church Street, Woodville. An active parish; see it from the street. Mass times were not checked.',
links=[MD(30268),DIST,HM(199455,'St. Joseph\'s Church'),L('St. Joseph Woodville celebrates 150 years (Mississippi Catholic)','https://mississippicatholic.com/2023/09/14/st-joseph-woodville-celebrates-150-years')],
brick='no',stars='2'),

N('woodville-presbyterian-church','Woodville First Presbyterian Church','Woodville','ms','worship','standing',31.1047,-91.2992,'exact','view','walk','','1909',
'A white frame Late Gothic Revival church of about 1909. A historical marker says the congregation\'s brick church of 1840 collapsed '
'after a severe storm in 1891 and that this one stands on the same site.',
look='A side tower with a louvered belfry and small cupola, pointed windows, Gothic door panels and sawn bargeboards under the gable.',
accn='600 Main Street, Woodville. See it from the street; service times were not checked.',
links=[MD(30347),DIST,HM(130489,'Woodville Presbyterian Church')],
brick='no',stars='2'),

N('woodville-graded-school-ruins','Old Woodville Graded School (ruins)','Woodville','ms','school','ruins',31.1017,-91.3024,'exact','view','walk','','1924',
'A brick grade school of 1924, remodeled in 1937 and made a Mississippi Landmark in 1995. State survey photographs taken on July 28, '
'2026 show it derelict: the roof has fallen in over much of the middle, vines are climbing the walls and the windows are open or '
'boarded. Whether anything has changed since then was not checked.',
look='Red brick walls around an entry court, with a round-arched brick doorway and fanlight in the middle. The two end wings still '
'had their hipped roofs in the photographs.',
accn='273 Sligo Street (also given as 967 First South Street), Woodville. Unsafe and roofless in part: look from the street and do not '
'go inside.',
links=[MD(30429)],
brick='yes',bcol='red',stars='3'),

N('woodville-town-hall','Woodville Town Hall','Woodville','ms','gov','standing',31.1043,-91.2990,'exact','view','walk','','1903',
'A two-story brick building of 1903, the same year the courthouse was finished, made a Mississippi Landmark in 1984. A county history '
'page says it was first a bank.',
look='Painted brick with a second-floor balcony, leaded glass over the windows, iron lintels and a band of egg-and-dart molding. A '
'water tower of about the same age stands to the east.',
accn='510 Main Street, Woodville. A working town hall: see it from the street. Office hours were not checked.',
links=[MD(30349),DIST,MSG],
brick='no',bcol='painted',stars='2'),

N('bramlette-house-woodville','Bramlette House','Woodville','ms','house','standing',31.1054,-91.2959,'exact','view','walk','','1860–1889',
'A Gothic Revival cottage that the National Register form calls the best example of the town\'s own version of the style. The state '
'inventory dates it to about 1860. A historical marker says it was built about 1889 by the lawyer David Clay Bramlette for his wife, '
'and that their descendants still own it.',
look='A steep central gable with dormers on each side, sawn bargeboards and crockets, and a porch across the front with tall windows.',
accn='384 block of Water Street, at the northwest corner of Water Street and Prentiss Drive, Woodville. A private home: view from the '
'street only.',
links=[MD(30378),DIST,HM(243346,'Bramlette House')],
conf='mixed',brick='no',stars='3'),

N('lewis-house-oaklawn-woodville','Lewis House (Oaklawn)','Woodville','ms','house','standing',31.1004,-91.2974,'exact','view','walk','burned','1832',
'A brick house of about 1832 built by Dr. Thomas Lynne and owned for many years by the Lewis family, who have published the Woodville '
'newspaper since 1879. A fire on July 19, 1998 damaged it badly, and it was restored.',
look='Five bays with a portico of Tuscan columns and a steep pediment with mutules (the peg blocks under the eaves), a half-round window '
'in the gable and an entrance with an elliptical fanlight.',
accn='458 Church Street, Woodville. A private home: view from the street only.',
links=[MD(30264),DIST,HM(199299,'Oaklawn')],
lego='yes',legow='The National Register district form describes a "steeply-raked cornice enriched with mutules".',brick='?',stars='2'),

N('wax-house-parsonage-woodville','Wax House (The Parsonage)','Woodville','ms','house','standing',31.1000,-91.2951,'exact','view','walk','','1898',
'A house finished in 1898 and called at the time the most beautiful residence in the county. The National Register form names J. T. '
'Smith as its architect. It was later the Methodist parsonage. The state inventory calls it Second Empire and its marker calls it '
'Eastlake.',
look='A story and a half with a flared mansard-like roof, dormers, and a gallery with turned posts and a great deal of sawn and turned '
'woodwork.',
accn='348 College Street, Woodville. A private home: view from the street only.',
links=[MD(30282),DIST,HM(243359,'Wax House')],
arch='J. T. Smith',archw='The National Register district form names J. T. Smith, architect.',brick='?',stars='2'),

N('commercial-row-woodville','Commercial Row, 543–557','Woodville','ms','shop','standing',31.1028,-91.2993,'exact','view','walk','','1830',
'A long one-story wooden row of shops of about 1830 on the courthouse square, one of the frame commercial buildings that survive from '
'before the Civil War. Its businesses have included a clockmaker, a beauty shop, a pool hall and a law office, and Buckner\'s Tavern '
'stood nearby. Part of the west end was cut off when the street was widened.',
look='Eleven bays under a single gabled roof, with old sash windows and several kinds of paneled doors.',
accn='543 to 557 Commercial Row, Woodville. Private commercial buildings: see them from the sidewalk.',
links=[MD(30285),DIST,HM(143323,'543-557 Commercial Row')],
brick='no',stars='2'),

N('beth-israel-cemetery-woodville','Beth Israel Cemetery','Woodville','ms','burial','standing',31.09446,-91.30336,'site','view','walk','cemeteries','1848',
'The Jewish cemetery of Woodville, set up about 1848 when two Jewish peddlers bought a small plot to bury a fellow traveler who had '
'died there. The town\'s Jewish community was large for its size from the 1820s to about 1920. Its synagogue burned in the 1930s, and '
'the cemetery is what is left of it. The Woodville Civic Club formed a friends group in 2022 to look after it.',
look='Upright stones, obelisks and flat ledger slabs under old trees, many inscribed in Hebrew.',
accn='On Sligo Street on the edge of town, behind the state marker. Look from the road; whether the gate is open was not checked.',
links=[HM(50908,'Beth Israel Cemetery'),L('Woodville Jewish cemetery (International Jewish Cemetery Project)','https://cdp.jewishgen.org/usa/mississippi-ms/woodville-wilkinson-county'),
L('Memory can be adopted: Woodville\'s Jewish history (Mississippi Free Press)','https://www.mississippifreepress.org/opinion-memory-can-be-adopted-strangers-remember-woodvilles-jewish-history/')],
brick='no',conf='mixed',stars='3'),

N('hampton-hall-woodville','Hampton Hall','Woodville','ms','mansion','standing',31.0944,-91.2916,'exact','view','drive','','1825–1832',
'A plantation house of two and a half stories built by Hugh Connell between about 1825 and 1832, with a mix of Federal and Greek '
'Revival detail. The children\'s author Blanche McManus later owned it with her sisters and painted the murals in the parlor.',
look='A tall house among trees east of Highway 61. It is known for its elliptical stair inside.',
accn='Highway 61 at Depot Street, on the south edge of Woodville. A private home: view from the public road only. It may be hidden by trees.',
links=[MD(30468),NR(30468,'Hampton Hall'),W('Hampton Hall (Woodville, Mississippi)'),MSG],
brick='no',stars='2'),

N('pond-store','Pond Store','Pond','ms','shop','standing',31.0704,-91.5090,'exact','view','drive','','1881',
'A one-story wooden country store built in 1881 at the crossroads community of Pond, between Woodville and Fort Adams. It is one of the '
'buildings of Wilkinson County that the state inventory notes as included in the guide Buildings of Mississippi.',
look='A long frame store with its end to the road, with sheds and outbuildings around it.',
accn='On the Woodville to Fort Adams road at Pond. Private property: see it from the road. Whether the store is still open for business '
'was not checked.',
links=[MD(30242)],
brick='no',stars='2'),

N('fort-adams-river-port','Fort Adams, the old river port','Fort Adams','ms','town','standing',31.0874,-91.5477,'site','view','drive','','1799–1900',
'Once the port of entry of the United States on the Mississippi, before New Orleans was bought in 1803. A fort named for President John '
'Adams stood on the bluff here, and the Choctaw signed the Treaty of Fort Adams at it in 1801. Steamboats landed here into the 1800s. It '
'is now a very small river settlement where many of the buildings stand empty, and it has been flooded.',
look='A weathered wooden store of about 1900 with a porch across the front, raised off the ground on piers, and the boarded Catholic '
'chapel nearby (its own entry). Photographs of the store date from 2021; what stands now was not checked.',
accn='Off Highway 24 about 18 miles from Woodville. Public road; the buildings are private and some are unsafe: look from the road.',
links=[MD(30240,'State inventory record: the old store'),W('Fort Adams, Mississippi')],
brick='no',stars='3'),

N('st-patrick-chapel-fort-adams','St. Patrick Catholic Chapel, Fort Adams','Fort Adams','ms','worship','standing',31.0868,-91.5487,'exact','view','drive','','1900',
'A small white wooden chapel of about 1900. The state inventory calls it St. Patrick\'s; Wikipedia calls it St. Paul\'s and says it '
'has not been looked after for many years and that photographs show flood damage up to the window sills.',
look='Steep roof, pointed windows and a small gabled porch, raised off the ground on piers behind a picket fence. In the state\'s '
'2012 photographs the windows are boarded and the roof is sheet metal.',
accn='Fort Adams, off Highway 24. A chapel out of use: see it from the road and do not go in. Its present state was not checked.',
links=[MD(30229),W('Fort Adams, Mississippi')],
brick='no',conf='mixed',stars='3'),

N('holly-grove-centreville','Holly Grove','Centreville','ms','mansion','standing',31.0449,-91.1030,'exact','view','drive','','1812–1820',
'A plantation house on land that Duncan Stewart took up in 1812. It was first a two-story, three-bay house and was enlarged about 1820 '
'into its present form. The state calls it one of the few large, finely finished Federal plantation houses in Mississippi.',
look='A two-story frame house on brick piers with a double porch on tall stuccoed brick columns. The family burying ground with its iron '
'fence lies beside the drive between the house and the highway. No old outbuildings are left.',
accn='West side of Mississippi Highway 33, about two miles north of the Louisiana line. Private: view from the road only; the house may '
'be hard to see.',
links=[MD(30222),NR(30222,'Holly Grove'),W('Holly Grove (Centreville, Mississippi)')],
brick='no',stars='2'),

N('camp-van-dorn-museum-centreville','Old bank, now the Camp Van Dorn Museum','Centreville','ms','bank','standing',31.0882,-91.0661,'exact','open','walk','','1915',
'A one-story bank building of about 1915 in the Centreville Historic District, restored in 2003. It now holds a museum of Camp Van Dorn, '
'the World War II army camp that was near the town.',
look='A one-story brick corner bank with a cut-off corner entrance under an arched porch on a single cast-iron Corinthian column, '
'round-arched windows and patterned brickwork along the parapet, as the National Register district form describes it.',
accn='138 East Main Street, Centreville. Free; donations accepted. Hours are from the museum\'s own site, which may be out of date: '
'check before a long drive.',
links=[MD(30160),L('National Register form, Centreville Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/125.pdf'),L('Camp Van Dorn Museum','https://www.vandornmuseum.org/')],
brick='?',stars='2',hours='Mon–Fri, 1st and 3rd Sat 10–4'),
]

PIN_NOTES={
'wilkinson-county-courthouse-woodville':'The state inventory point, on the courthouse on the square.',
'branch-banking-house-woodville':'The state inventory point, on the building.',
'west-feliciana-railroad-office-woodville':'The state inventory point, on the building.',
'st-pauls-episcopal-church-woodville':'The state inventory point, on the church.',
'woodville-methodist-church':'The state inventory point, on the church.',
'st-josephs-catholic-church-woodville':'The state inventory point, on the church.',
'woodville-presbyterian-church':'The state inventory point, on the church.',
'woodville-graded-school-ruins':'The state inventory point, on the school.',
'woodville-town-hall':'The state inventory point, on the building.',
'bramlette-house-woodville':'The state inventory point, on the house.',
'lewis-house-oaklawn-woodville':'The state inventory point, on the house.',
'wax-house-parsonage-woodville':'The state inventory point, on the house.',
'commercial-row-woodville':'The state inventory point, on the row.',
'beth-israel-cemetery-woodville':'A fenced plot with headstones seen on a winter aerial picture just behind the state marker off Sligo Street.',
'hampton-hall-woodville':'The state inventory point, on the house roof seen from the air.',
'pond-store':'The state inventory point, on the building seen from the air.',
'fort-adams-river-port':'The state inventory point for the old store.',
'st-patrick-chapel-fort-adams':'The state inventory point, on the chapel.',
'holly-grove-centreville':'The state inventory point, on the house roof seen from the air.',
'camp-van-dorn-museum-centreville':'The state inventory point, on the building.',
}
