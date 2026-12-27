#!/usr/bin/env python3
# Tishomingo County, Mississippi (Iuka, Tishomingo, Burnsville and the country round them), batch ms_lrln, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), its National Register forms for single houses and the church, the Park Service's form for the Central Iuka
# Historic District, National Park Service pages for the two places on the Natchez Trace, the
# Historical Marker Database and Our Mississippi Home.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
DOWN=L('National Register form, Central Iuka Historic District (PDF)','https://npgallery.nps.gov/GetAsset/4c57a5b3-8656-466b-a522-07f024bb523d')

BATCH={'key':'ms_lrln','label':'Mississippi: Tishomingo County','added':'2026-12-27 03:03'}

PLACES=[
N('downtown-iuka','Downtown Iuka (Central Iuka Historic District)','Iuka','ms','town','standing',34.81140,-88.18952,'site','public','walk','','c.1896–1940',
'The old business blocks of Iuka, two rows of small brick store buildings that face the open ground where the railroad depot '
'stood. The National Register form (1991) counts 29 buildings from 1896 to 1940. The brick depot of 1907 was demolished about '
'1985.',
look='At the south end of Fulton Street, the J. C. Jourdan store (about 1896) with arched upstairs windows and brickwork arches '
'above them, and next to it the W. W. Harris store (about 1900) with carved-looking brick hoods over its windows. At 100 West '
'Front Street, four cast-iron piers from about 1896. At 105 East Front Street, the only pressed-metal cornice left in the district '
'the form found.',
accn='Front and Fulton Streets, south of Eastport Street. Public streets and sidewalks; the buildings are private businesses.',
links=[DOWN,HM(51743,'Iuka')],
brick='yes',bcol='red',stars='3'),

N('dunrobin-brinkley-house-iuka','Dunrobin (R. C. Brinkley House)','Iuka','ms','mansion','standing',34.81078,-88.18394,'exact','view','walk','','c.1857',
'The summer home of R. C. Brinkley of the Memphis and Charleston Railway, on a rise beside the old stage road. The National '
'Register form dates it to 1857; the state inventory says 1847. Union generals Ulysses Grant and William Rosecrans are among '
'those who used it as headquarters. Ornate doors and trim from Brinkley\'s Memphis mansion were added about 1911.',
look='A two-story house with a two-story front gallery on tall white Ionic columns, a fanlight in the gable, three-part windows, '
'and a heavy carved entrance topped by a broken pediment with a vase of fruit. The form calls it the only "big house" from before '
'the Civil War left in Iuka.',
accn='605 East Eastport Street. A private home among big trees: look from the street.',
links=[MD(19325),NR(19325)],conf='mixed',
brick='?',stars='3'),

N('church-of-our-saviour-iuka','Church of Our Saviour','Iuka','ms','worship','standing',34.81208,-88.18958,'exact','view','walk','','1873',
'A small board-and-batten Carpenter Gothic church, consecrated in 1873 from a design by the Memphis architect James B. Cook. '
'When the Episcopal diocese meant to move it away, local people bought it and kept it in Iuka, and restored it in 1990–91 as a '
'chapel and community hall.',
look='The steep roof, the little belfry, the pointed porch doorway and a row of tall pointed windows. The National Register form '
'calls it one of only four board-and-batten Gothic churches left in Mississippi. The inside has its original pews (form, 1991).',
accn='Eastport Street, between Main and Fulton Streets. Seen from the sidewalk; inside is by arrangement, not checked.',
links=[MD(19331),NR(19331),HM(51747,'Church of Our Saviour')],
arch='James B. Cook',archw='The National Register form quotes the parish register: Mr. Cook, an architect of Memphis, gave the plan.',
brick='no',bcol='none',stars='3'),

N('methodist-church-iuka','Iuka Methodist Church','Iuka','ms','worship','standing',34.81219,-88.19024,'exact','view','walk','','1859',
'A brick church put up in 1859 by a congregation whose first members came from Eastport. It was a hospital during and after the '
'Battle of Iuka in 1862, when it was damaged and its records were lost. Bishop Hoss dedicated the building in 1898.',
look='Red brick walls, pointed windows and a pointed doorway, and a tall white spire over the front.',
accn='106 East Eastport Street. It is an active church: see it from the street.',
links=[MD(19332),HM(51746,'Iuka Methodist Church')],
brick='yes',bcol='red',stars='2'),

N('old-presbyterian-church-iuka','Old Iuka Presbyterian Church','Iuka','ms','worship','standing',34.81264,-88.19292,'exact','view','walk','','1925',
'The former Presbyterian church, a small white frame building on a stone base, rebuilt in 1925 according to its cornerstone for a '
'congregation organized in 1872.',
look='A square tower at one corner, a big pointed stained-glass window in the gable, and the cornerstone set in the stonework.',
accn='310 West Eastport Street. Look from the street. Survey photographs of 2009 showed it shut and a little overgrown.',
links=[MD(19341)],
stone='PRESBYTERIAN CHURCH ORGANIZED 1872 REBUILT 1925',stonew='A 2009 photograph of the cornerstone in the state inventory; leaves cover part of the third line.',
brick='no',bcol='none',stars='3'),

N('reid-house-iuka','Reid House','Iuka','ms','house','standing',34.81327,-88.19585,'exact','view','walk','','c.1860',
'A one-story frame cottage built about 1860. The National Register form calls it the most ornate and intact of the three Iuka '
'cottages from before the Civil War that have fancy porches in place of plain Greek Revival ones.',
look='A front porch the width of the house on six sets of thin posts, hung with sawn-wood lace: tulips along the top and vines '
'twining between the posts.',
accn='702 West Eastport Street. A private home: look from the street.',
links=[MD(19353),NR(19353)],
brick='?',stars='3'),

N('twin-magnolias-coman-house-iuka','Twin Magnolias (J. M. Coman House)','Iuka','ms','house','standing',34.80859,-88.18991,'exact','view','walk','','c.1860',
'A cottage said to have been moved from the river town of Eastport and put back together here about 1860. In September 1862 it '
'was the headquarters of Confederate General Henry Little, who was killed in the Battle of Iuka and buried that night at the '
'house; his body was later moved to Baltimore. It was also the family home of the wife of Governor John M. Stone.',
look='A low white cottage with a porch on paired square posts and three-part windows on each side of the door, across from the '
'old courthouse. A state marker tells the story.',
accn='202 East Quitman Street, at Fulton Street. A private home: read the marker and look from the sidewalk.',
links=[MD(19509),NR(19509),HM(51744,'Twin Magnolias')],
brick='?',stars='2'),

N('james-davis-house-iuka','James Davis House','Iuka','ms','house','standing',34.80810,-88.19135,'exact','view','walk','','c.1840',
'A small Greek Revival cottage that Dr. James Davis is said to have hauled by ox cart from Eastport to Iuka about 1860; family '
'and local memory dates it to 1837–40. Davis was a doctor and newspaper publisher, and his daughter ran a private school in the '
'house.',
look='A little pedimented porch on paired square columns between two three-part windows, and chimneys at both ends. The walls '
'had been covered in siding by 1991. Boards in the attic show it once had a different plan.',
accn='102 East Meigg Street, at South Main Street. A private house: look from the street.',
links=[MD(19426),NR(19426)],conf='mixed',
brick='?',stars='2'),

N('merrill-newhardt-house-iuka','Merrill-Newhardt House','Iuka','ms','house','standing',34.81025,-88.19492,'exact','view','walk','','c.1857',
'A Greek Revival house built about 1857. Local accounts say a cannonball went through the rafters and lodged in the ceiling '
'during the Battle of Iuka in 1862. Dick Merrill, born here in 1894, became a well-known pioneer airline pilot.',
look='A low house with a railing round a flat roof deck and a long front porch on square columns. A tiny matching one-room '
'building beside it is said to have been used as a schoolroom.',
accn='508 West Quitman Street. A private home: look from the street.',
links=[MD(19525),NR(19525)],
brick='?',stars='2'),

N('jourdan-house-iuka','J. C. Jourdan House','Iuka','ms','house','standing',34.81223,-88.19259,'exact','view','walk','','c.1890',
'A two-story frame house built about 1890 for J. C. Jourdan, an Iuka merchant who also had a drugstore, a sawmill and a '
'lumberyard. It is from the years when Iuka was a resort town reached by train.',
look='Two porches, one over the other: the upper one under a small gable with turned posts, cut-out brackets and spindle work.',
accn='305 West Eastport Street. Private; it was in use as an office in 1991. Look from the sidewalk.',
links=[MD(19337),NR(19337)],
brick='some',bcol='red',stars='2'),

N('stone-reid-house-iuka','Stone-Reid House','Iuka','ms','house','standing',34.81253,-88.19461,'exact','view','walk','','c.1858',
'A one-story cottage built about 1858. It is the only small Iuka cottage from before the Civil War that kept its separate '
'kitchen, now joined to the house as a wing.',
look='A porch on pairs and threes of thin square posts joined by shallow wooden arches, and several chimneys.',
accn='503 West Eastport Street. A private home: look from the street.',
links=[MD(19348),NR(19348)],
apart='reid-house-iuka: two different cottages, at 503 and 702 West Eastport Street',
brick='some',bcol='red',stars='2'),

N('mineral-springs-park-iuka','Mineral Springs Park','Iuka','ms','park','standing',34.80770,-88.18881,'area','public','walk','','c.1850',
'The mineral springs that made Iuka a resort: visitors came by train to drink the water, a large hotel was built, and the water '
'took a first prize at the St. Louis World\'s Fair in 1904. The hotel burned and the park ran down until the Lions Club helped '
'restore it in the 1970s.',
look='A town park where, by a 2023 account, three of the six springs still flow. The old pavilions over the springs and the hotel '
'are seen only in old pictures.',
accn='A town park on Quitman Street, south of downtown. Do not count on the water being safe to drink.',
links=[MD(19507),L('Our Mississippi Home: Iuka\'s history of healing waters','https://ourmshome.com/iukas-history-of-healing-waters/'),HM(51743,'Iuka')],
brick='?',stars='2'),

N('midway-school-iuka','Midway School','Iuka','ms','school','standing',34.73166,-88.22687,'exact','view','drive','','1926',
'A country schoolhouse of 1926 south of Iuka. It is a Mississippi Landmark (2000) and has preservation easements on it.',
look='A long one-story brick school with a metal roof, a raised band of windows on top and a recessed front porch, restored by '
'2009.',
accn='South of Iuka. See it from the road; ask before going onto the grounds.',
links=[MD(19757)],
brick='yes',bcol='red',stars='2'),

N('burnsville-school-vocational-building','Burnsville School Vocational Building','Burnsville','ms','school','standing',34.83673,-88.31522,'exact','view','drive','','1940',
'The vocational, agriculture and home economics building of the Burnsville school, built in 1940. The old high school beside it '
'is gone.',
look='A low building faced in rough, many-coloured stone, with hooded doorways and long rows of windows. In 2009 it looked worn, '
'with some windows broken or boarded.',
accn='On the school grounds off Highway 72. See it from the road, and keep off the grounds in school hours.',
links=[MD(26683)],
brick='no',bcol='none',stars='2'),

N('tishomingo-school-stone-buildings','Tishomingo School stone buildings','Tishomingo','ms','school','standing',34.63384,-88.22574,'site','view','drive','','1920–1941',
'The stone buildings of the old Tishomingo County Agricultural High School, still part of the Tishomingo school campus: the '
'superintendent\'s home (1920), the home science building (1939) and the vocational building (1941).',
look='Warm, rough local stone on all three, and a porch with stone pillars on the superintendent\'s bungalow. A stone gateway with '
'the school\'s name (1958) stands at the drive.',
accn='Tishomingo, on the school campus. See them from the road, and keep off the grounds in school hours.',
links=[MD(19768),MD(19769,'State inventory: Home Science Building'),MD(19770,'State inventory: Vocational Building')],
brick='no',bcol='none',stars='3'),

N('bear-creek-mound-natchez-trace','Bear Creek Mound','Tishomingo','ms','landmark','traces',34.64509,-88.13218,'site','public','drive','','c.1100s',
'A flat-topped platform mound by Bear Creek. About 900 years ago a village here began building it, with a ceremonial building on '
'top; people had used the spot for thousands of years before. The older roadside marker puts the people who shaped the mound earlier, before 1000 A.D. The National Park Service looks after it.',
look='A low square platform in the mown field north of the pull-off. The Alabama state line is in view from the lot.',
accn='Natchez Trace Parkway, milepost 308.8. Park in the pull-off. A sacred American Indian site: do not dig or collect.',
links=[L('National Park Service: Bear Creek Mound','https://www.nps.gov/places/bear-creek-mound.htm'),HM(36061,'Bear Creek Mound')],
th=[34.64436,-88.13277],thn='Bear Creek Mound pull-off, milepost 308.8',
brick='no',bcol='none',stars='2'),

N('cave-spring-natchez-trace','Cave Spring','Tishomingo','ms','rock','standing',34.64305,-88.14060,'area','public','walk','','',
'A collapsed limestone cavern with a spring in it, a water source for people here for thousands of years and still held sacred '
'by American Indians.',
look='A short paved path goes down steps to the mouth of the cave; there is a viewpoint for those who cannot take the steps.',
accn='Natchez Trace Parkway, milepost 308.4. Do not enter the cave or drink the water.',
links=[L('National Park Service: Cave Spring','https://www.nps.gov/places/cave-spring-milepost-308-4.htm'),HM(84728,'Cave Spring')],
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
'downtown-iuka':'The corner of Front and Fulton Streets, in the middle of the old blocks seen on the aerial.',
'dunrobin-brinkley-house-iuka':'The state inventory point, on the house seen among the trees on the aerial.',
'church-of-our-saviour-iuka':'The state inventory point, on the red roof on the aerial.',
'methodist-church-iuka':'The state inventory point, on the church on the aerial.',
'old-presbyterian-church-iuka':'The state inventory point, on the building on the aerial.',
'reid-house-iuka':'The state inventory point, on the house on the aerial.',
'twin-magnolias-coman-house-iuka':'The state inventory point, on the house on the aerial.',
'james-davis-house-iuka':'A few metres south of the state inventory point, onto the house on the aerial.',
'merrill-newhardt-house-iuka':'The state inventory point, on the house on the aerial.',
'jourdan-house-iuka':'The state inventory point, on the house on the aerial.',
'stone-reid-house-iuka':'The state inventory point, on the house on the aerial.',
'mineral-springs-park-iuka':'The state inventory point for the park; the springs themselves were not picked out on the aerial.',
'midway-school-iuka':'The state inventory point, on the long roof on the aerial.',
'burnsville-school-vocational-building':'The state inventory point, on the building on the aerial.',
'tishomingo-school-stone-buildings':'The state inventory point on the school campus.',
'bear-creek-mound-natchez-trace':'The square outline of the mound, seen on the aerial north of its pull-off.',
'cave-spring-natchez-trace':'The position of the Park Service marker at the pull-off; the cave is a short walk down the path into the trees.',
}
