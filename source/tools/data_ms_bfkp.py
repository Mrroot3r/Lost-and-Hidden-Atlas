#!/usr/bin/env python3
# Sharkey and Issaquena Counties, Mississippi (Rolling Fork, Anguilla, Cary, Nitta Yuma, Onward, Mayersville, Grace,
# Valley Park), batch ms_bfkp, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs) and its National Register forms, historical markers as printed by the Historical Marker Database, the
# Mississippi Mound Trail, the Onward Store's own site, accounts of Nitta Yuma and Mont Helena, the Historic Natchez
# Foundation's story of Georgianna and Wikipedia. Every pin was looked at on a USDA aerial picture of June 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NOM(n,t): return L('National Register form, %s (PDF)'%t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
HUFF=L('Alan Huffman, a writer\'s visit to Nitta Yuma and Mont Helena (2011)','https://alanhuffman.blogspot.com/2011/03/nitta-yuma.html')
SURVEYED=' The pin is the state inventory point, checked on a June 2025 aerial picture.'

BATCH={'key':'ms_bfkp','label':'Mississippi: Sharkey and Issaquena Counties','added':'2026-12-27 19:44'}

PLACES=[
# ---- Rolling Fork ----
N('mont-helena-rolling-fork','Mont Helena','Rolling Fork','ms','mansion','standing',32.94434,-90.87019,'exact','ask','drive','','c. 1896–1907',
'A tall white Colonial Revival house on top of an Indian mound, alone in the cotton fields north of Rolling Fork. Helen '
'Johnstone Harris and the Reverend George C. Harris had it built. A first house on the mound burned just before it was '
'finished, in the 1890s. The state inventory dates this one to 1907 and a Delta tourism page to 1896; the plan appears to '
'be one published by the architect George F. Barber. It was later cut into apartments, then abandoned, and a restoration '
'began in 1993. The mound is older by far: it was built some time between AD 1200 and 1600.',
look='The mound is 26 feet high. On it: a many-gabled white house with columned porches, two tall red brick chimneys and a '
'railed platform at the peak of the roof.',
accn='Private property. Tours by appointment have been advertised by the Mississippi Mound Trail and a Delta tourism page; '
'no current schedule was found. Ask before coming up the drive. The house on its mound shows from the road.',
links=[MD(26022),HM(170694,'Mont Helena'),L('Mississippi Mound Trail: Mont Helena Mounds','https://trails.mdah.ms.gov/monthelena'),
L('Mississippi Delta Top 40: Mont Helena','https://msdeltatop40.com/mont-helena'),HUFF],
brick='some',bcol='red',stars='4',arch='George F. Barber',archw='The state inventory: the house appears to have been built from his published plan number 203'),

N('sharkey-county-courthouse','Sharkey County Courthouse','Rolling Fork','ms','gov','standing',32.90785,-90.87720,'exact','view','walk','','1902',
'The county courthouse of 1902, designed by William S. Hull and built by the firm of F. B. and W. S. Hull. It mixes the '
'round arches of the older Romanesque style with the columns of the newer Beaux Arts. North and south wings were added '
'in 1965. It is a Mississippi Landmark. The tornado that wrecked Rolling Fork on March 24, 2023 damaged its roof: Agriculture '
'Department photographs of April 2023 show roof covering stripped and a lift at work beside it. The June 2025 aerial picture '
'shows it roofed, with its cupola.',
look='Buff brick with three round arches at the entrance, a balcony above them, tall columns under a pediment with a round '
'window, and red tile on parts of the roof. The yard\'s big old trees in the 2016 survey photographs are mostly gone.',
accn='A working county courthouse on Locust Street. See it from the street; hours are not checked.',
links=[MD(26018),HM(157535,'Sharkey County Courthouse')],
brick='no',bcol='buff',stars='3',arch='William S. Hull',builder='F. B. and W. S. Hull',archw='The state inventory record'),

N('clements-house-rolling-fork','The Clements House','Rolling Fork','ms','house','standing',32.90601,-90.88299,'exact','view','walk','','c. 1891',
'A two-story farmhouse of about 1891 in the middle of town, built for Dr. Early Colman Clements and Ann Foote Clements, '
'early settlers of Rolling Fork. It was altered in 1899 and again about 1930. It is one of the few old buildings in the '
'town that survived the EF4 tornado of March 24, 2023, which took the trees that stood around it.',
look='At 228 Race Street: a narrow two-story house with five windows across the upper floor, a porch on four square '
'columns, a chimney at each end and Craftsman braces under the wide eaves. The siding is asbestos over the old clapboards.',
accn='A private house. See it from the sidewalk.',
links=[NOM(2145913119,'Clements House'),MD(2145913119)],
brick='no',stars='2'),

# ---- Onward and Cary ----
N('onward-store-ms','Onward Store','Onward','ms','shop','standing',32.72490,-90.94007,'exact','open','drive','','1913',
'A country store opened in 1913 where Highway 61 meets Highway 1. Over the years it has been a general store, service '
'station, post office and cafe, and it has closed and reopened more than once; it was restored in 2012. A few miles away '
'in 1902 President Theodore Roosevelt refused to shoot a tied bear, the hunt that gave the Teddy bear its name.',
look='A long low store building with a metal roof and a porch facing the highway.',
accn='A working store and cafe at 6693 US 61. Hours are from the store\'s own site and may change.',
links=[L('Onward Store: the store\'s own site','https://www.onwardstorehwy61.com/'),L('Onward Store: our story','https://www.onwardstorehwy61.com/our-story'),
MD(25998),W('Onward, Mississippi'),HM(80119,'Teddy Roosevelt\'s Bear Hunt (the marker is reported missing)')],
brick='?',hours='Tue–Sat 6–9am and 11am–2:30pm; Fri, Sat also 4–9pm; Sun 11am–5pm; closed Mon',stars='3'),

N('georgianna-plantation-house','Georgianna','Cary','ms','house','standing',32.79178,-90.95244,'exact','view','drive','','1850s',
'A raised planter\'s house of the 1850s on Deer Creek, one of very few left in the Delta from before the Civil War. The '
'ground floor is brick, the floor above is heavy cypress timber. It was built for people who came only part of the year, '
'and it was worked by enslaved people. It stood empty for decades and was near collapse in 2017. A new owner took it on, '
'and a restoration finished in May 2020 rebuilt the ground floor walls and chimneys and put back whitewash, paint colors '
'and a wood shake roof.',
look='Two and a half stories, with a long open porch on the upper floors along the south front and a chimney in the roof. '
'Newer small buildings stand to the west.',
accn='Private property. A writer in 2017 said a traveler on the Cary-Blanton Road could pass it without noticing. Stay on '
'the road.',
links=[NOM(25995,'Georgianna'),MD(25995),L('Historic Natchez Foundation: Saving Georgianna','https://natchez.org/news/saving-georgianna'),
L('Alan Huffman: Saving Georgiana (2017)','https://alanhuffman.com/?p=1092')],
brick='no',bcol='painted',stars='3'),

N('tucker-house-cary','Tucker House','Cary','ms','house','standing',32.81074,-90.92496,'exact','view','drive','','1915–1916',
'A two-story Craftsman house facing Highway 61 and Deer Creek, begun in 1915, finished in 1916 and enlarged in the 1930s. '
'Its National Register form calls it the oldest house still standing in Cary.',
look='At 12862 Highway 61: a wide hipped roof with a big dormer, a porch on four plain columns and a two-story sunroom on '
'the south end. The wood siding is under aluminum.',
accn='A private house. See it from the road.',
links=[NOM(36029,'Tucker House'),MD(36029)],
brick='some',bcol='red',stars='2'),

N('goodman-memorial-methodist-cary','Goodman Memorial Methodist Church','Cary','ms','worship','standing',32.80888,-90.92543,'site','view','walk','','1935',
'A Methodist church in Cary, listed by the state inventory as built in 1935 in the Gothic Revival style.',
look='No ground photograph of it was seen when this was written; the June 2025 aerial picture shows a building with a dark '
'roof at the spot.',
accn='See it from the street. Service times were not found.',
links=[MD(25991)],
brick='?',stars='2'),

# ---- Anguilla ----
N('anguilla-united-methodist','Anguilla United Methodist Church','Anguilla','ms','worship','standing',32.97328,-90.83396,'exact','view','walk','','1919',
'A white Gothic church of 1919 beside Deer Creek, with a square corner tower. A tornado heavily damaged Anguilla on '
'December 13, 2022; the June 2025 aerial picture shows the church roofed.',
look='At 631 Front Street: painted white walls, pointed windows and a short tower with a pointed roof over the door.',
accn='See it from the street. Service times were not found.',
links=[MD(33391),W('Anguilla, Mississippi')],
brick='no',bcol='painted',stars='3'),

N('mckinney-house-anguilla','McKinney House','Anguilla','ms','house','standing',32.97444,-90.83178,'exact','view','walk','','1896',
'A Queen Anne house of 1896 on a rise at Front and Holland Streets, with the old McKinney store beside it.',
look='A steep many-sided roof, a porch of turned posts and fretwork that wraps round to a pointed corner pavilion, and an '
'arched gateway at the head of the front steps.',
accn='A private house. See it from the street.',
links=[MD(33388)],
brick='no',stars='3'),

N('mckinney-store-anguilla','McKinney Store','Anguilla','ms','shop','standing',32.97458,-90.83112,'exact','view','walk','','',
'An old red brick store at Holland and Front Streets, next to the McKinney House. No source read gives its date.',
look='A brick front with a molded cornice, big shop windows and a wooden canopy on posts over the sidewalk, as '
'photographed in 2008. The walls stood on the June 2025 aerial picture; the roof looks patchy there.',
accn='Private. See it from the street.',
links=[MD(33389)],
brick='yes',bcol='red',stars='3'),

N('front-street-frame-store-anguilla','The old board store on Front Street','Anguilla','ms','shop','standing',32.97497,-90.83174,'exact','view','walk','','',
'A small unpainted plank store with a tin roof beside Deer Creek. The state inventory lists it only as a store, with no '
'date.',
look='Weathered vertical boards, a rusty red metal roof, shuttered openings in the front and the floor raised off the '
'ground on piers, as photographed in 2008. The red roof still shows on the June 2025 aerial picture.',
accn='Private. See it from the street and do not go in: it was in poor repair in 2008.',
links=[MD(33394)],
brick='no',bcol='none',stars='3'),

# ---- Nitta Yuma ----
N('nitta-yuma-ms','Nitta Yuma','Nitta Yuma','ms','town','standing',33.02440,-90.84880,'area','ask','drive','','1850s–1940s',
'A plantation village on Deer Creek that one family has kept together, on both sides of Highway 61. Once several hundred '
'people lived here; the 2020 census found eight. The state inventory lists the Phelps House (1907), a log house (about '
'1825, described by a 2011 visitor as a slave cabin), the plantation office and commissary (about 1855), two stores of '
'about 1900, a service station (about 1925) and a post office (about 1940). The John Cameron House, a Greek Revival house '
'of about 1855, was moved here from Cameta Plantation in 1977. One store has held a family collection of thousands of dolls.',
look='Low porch-fronted stores and sheds along the village road, the long white service station by the highway, big pecan '
'and shade trees and barns behind. The chapel is newer (1988).',
accn='Private family property. See it from the road, and ask before walking among the buildings. No current visiting '
'hours were found.',
links=[W('Nitta Yuma, Mississippi'),HUFF,
L('Mt. Zion Memorial Fund: The Living History of Nitta Yuma (2017)','https://mtzionmemorialfund.blogspot.com/2017/07/the-living-history-of-nitta-yuma-april.html'),
L('Our Southern Souls: an interview at Nitta Yuma (2023)','https://oursouthernsouls.com/?p=14882'),
MD(26000,'Inventory record: John Cameron House'),MD(26001,'Inventory record: log house'),MD(2145886659,'Inventory record: plantation office and commissary')],
brick='?',stars='4'),

# ---- Issaquena County ----
N('section-foremans-house-valley-park','Railroad Section Foreman\'s House','Valley Park','ms','house','standing',32.63609,-90.86500,'site','view','walk','','c. 1882–1884',
'A small raised cottage the Yazoo and Mississippi Valley Railroad put up about 1882 to 1884 for the boss of the track '
'crew. The line has been taken up across Issaquena County except for about a mile of rail left in front of this house.',
look='A one-story board and batten house standing four or five feet off the ground on brick piers and posts, with a '
'screened porch facing the old track. A boxcar and a caboose stand on the rails nearby.',
accn='A private home. See it from the road.',
links=[NOM(34308,'Railroad Section Foreman\'s House'),MD(34308)],
brick='no',stars='3'),

N('unita-blackwell-freedom-house','Unita Blackwell\'s Freedom House','Mayersville','ms','house','standing',32.90057,-91.05209,'exact','view','walk','','c. 1910',
'A two-room shotgun house of about 1910 where civil rights meetings were held from 1964 to 1970. Unita Blackwell joined '
'the Student Nonviolent Coordinating Committee in 1964 and later served as mayor of Mayersville from 1976 to 1993, the '
'first Black woman elected a mayor in Mississippi.',
look='At Rosebud Street and Twin Oaks Drive: a narrow gable-fronted house in board and batten on low piers, one room '
'behind the other. The porch roof had failed when the house was listed in 2022.',
accn='Private property. See it from the street.',
links=[NOM(2117043084,'Unita Blackwell Property'),MD(2117043084),HM(235171,'Unita Blackwell')],
brick='no',stars='2'),

N('grace-methodist-church-ms','Grace Methodist Church','Grace','ms','worship','standing',32.99335,-90.96369,'site','view','drive','','c. 1919',
'A small country church near Grace, built about 1919 by the state inventory\'s reckoning, in a clump of trees in the '
'fields.',
look='No ground photograph of it was seen when this was written; the June 2025 aerial picture shows a small building with '
'a pale metal roof among the trees.',
accn='See it from the road. Whether it is still used was not found.',
links=[MD(2915)],
brick='?',stars='2'),

N('steele-bayou-lookout-tower','Steele Bayou lookout tower','Mayersville','ms','tower','standing',32.91072,-90.95529,'exact','view','drive','','c. 1940',
'A tall steel lookout tower of about 1940 on the west bank of East Steele Bayou, beside Highway 14. The state inventory '
'records it with two Quonset huts and a tractor shed of about 1950. Who it was built for is not said.',
look='A narrow four-legged steel tower behind a gravel work yard. It still cast a long shadow on the June 2025 aerial '
'picture.',
accn='The tower stands in a work yard. Look from Highway 14; do not climb it.',
links=[MD(2145891918)],
brick='no',bcol='none',stars='2'),

N('graft-dairy-silos-rolling-fork','The Graft Dairy silos','Rolling Fork','ms','farm','ruins',32.89480,-90.87903,'exact','view','drive','','c. 1930',
'Two tall silos standing alone in a field beside Highway 61 just south of Rolling Fork. The state inventory dates them '
'to about 1930, part of the Graft Dairy on Mound Plantation, where it also lists a house, a red barn and other farm '
'buildings.',
look='Twin round silos side by side, open at the top. No barns show around them on the June 2025 aerial picture.',
accn='Private farm ground. See them from the highway shoulder or a side road, not from the field.',
links=[MD(2145881402),MD(2145881407,'Inventory record: the Mound Plantation dairy')],
brick='?',stars='2'),
]

PIN_NOTES={
'mont-helena-rolling-fork':'The pin is on the house on its mound.'+SURVEYED,
'sharkey-county-courthouse':'The pin is on the courthouse.'+SURVEYED,
'clements-house-rolling-fork':'The pin is on the house.'+SURVEYED,
'onward-store-ms':'The pin is on the store building.'+SURVEYED,
'georgianna-plantation-house':'The pin was moved from the inventory point about 18 m onto the house, on a June 2025 aerial picture.',
'tucker-house-cary':'The pin is on the house.'+SURVEYED,
'goodman-memorial-methodist-cary':'The pin is the state inventory point; a building shows there on a June 2025 aerial picture.',
'anguilla-united-methodist':'The pin is the church as OpenStreetMap maps it, on Front Street; the inventory point falls in the creek.',
'mckinney-house-anguilla':'The pin is on the house.'+SURVEYED,
'mckinney-store-anguilla':'The pin is on the store.'+SURVEYED,
'front-street-frame-store-anguilla':'The pin is on the red roof that matches the survey photograph.'+SURVEYED,
'nitta-yuma-ms':'The pin is the middle of the village.',
'section-foremans-house-valley-park':'The pin is the gray-roofed house west of the old rail line that matches the 1999 photographs; the map reference in the National Register form falls about 180 m south of it, on empty ground.',
'unita-blackwell-freedom-house':'The pin is on the house.'+SURVEYED,
'grace-methodist-church-ms':'The pin is the state inventory point, on the church in its trees.',
'steele-bayou-lookout-tower':'The pin is on the tower.'+SURVEYED,
'graft-dairy-silos-rolling-fork':'The pin is between the two silos, as seen on a June 2025 aerial picture.',
}
