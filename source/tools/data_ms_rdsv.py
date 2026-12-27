#!/usr/bin/env python3
# Lee County, Mississippi (Tupelo and the country round it), batch ms_rdsv, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs), its National
# Register forms for single places and for the Downtown Tupelo, Tupelo Mill Village and Baldwyn
# districts, the Gumtree Museum's and the Oren Dunn City Museum's own pages, Visit Tupelo, WCBI, Affordable Housing
# Finance and the Historical Marker Database.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)

BATCH={'key':'ms_rdsv','label':'Mississippi: Lee County','added':'2026-12-27 00:20'}

PLACES=[
N('church-street-school-tupelo','Church Street Elementary School','Tupelo','ms','school','standing',34.26338,-88.70914,'exact','view','drive','','1936–1938',
'An Art Moderne school of concrete, designed by the architects N. W. Overstreet and A. H. Town and built in 1936–38 as the North '
'Church Street Primary School, after the tornado of 1936 destroyed the school it replaced. It is on the National Register (1992) '
'and is a Mississippi Landmark.',
look='A long white front with rounded and cut-back corners, a curved bay of windows, a round window, a tall entrance block with '
'reeded sides and a clock, and carved animal and human figures on the buttresses (possibly the work of Joe Barris of Jackson Stone '
'Precast, the form says).',
accn='445 North Church Street. It is a school: see the front from the street and do not walk the grounds in school hours.',
links=[MD(18176),NR(18176)],
arch='Overstreet & Town',archw='The state inventory and the National Register form name the architects N. W. Overstreet and A. H. Town.',
brick='no',bcol='none',stars='4'),

N('stewart-anderson-house-tupelo','Stewart-Anderson House','Tupelo','ms','house','standing',34.26286,-88.70918,'exact','view','walk','','c.1867, remodelled c.1900',
'A two-story frame house built about 1867 for Dr. and Mrs. Robert Stewart. Mrs. Stewart ran the Tupelo Female Academy in it from '
'1870 until she died in 1884. The W. D. Anderson family bought it in 1887 and remodelled it around 1900. It was listed on the '
'National Register in 1994.',
look='A tall front porch on four big columns, with a balcony over the door, weatherboard walls and late Greek Revival details mixed '
'with Colonial Revival ones. Big trees hide much of it.',
accn='433 North Church Street, just south of Church Street Elementary. Private: look from the sidewalk.',
links=[MD(18175),NR(18175)],
brick='?',stars='3'),

N('lyric-theatre-tupelo','Lyric Theatre','Tupelo','ms','theatre','standing',34.25843,-88.70568,'exact','open','walk','','1912',
'Opened in 1912 as the Comus, later a movie house, and given its Art Moderne front about 1935. It was used as a morgue after the '
'tornado of 1936. It is now home to the Tupelo Community Theatre, which in May 2025 announced a campaign to renovate the roof and '
'ceiling.',
look='The irregular marquee with neon tubes and concrete letters outlined in neon, the box office that juts out over the sidewalk, '
'two octagonal windows, and the tiled foyer with glass wall panels. The front was covered with a synthetic stucco about 1985.',
accn='201 North Broadway, at Court Street. The front can be seen from the sidewalk any time; inside is for shows.',
links=[MD(18135),DIST(243,'Downtown Tupelo'),L('WCBI: Historic Lyric Theatre to get a major makeover','https://www.wcbi.com/tupelos-historic-lyric-theatre-to-get-a-major-makeover/')],
brick='no',bcol='maybe',hours='?',stars='3'),

N('gumtree-museum-peoples-bank-tupelo','Gumtree Museum of Art (old Peoples Bank)','Tupelo','ms','bank','standing',34.25720,-88.70498,'exact','open','walk','','1905',
'The Peoples Bank and Trust building of 1905, a small Beaux Arts bank with a smooth limestone front. A fire next door in 1918 '
'damaged the roof and upper floor, and the inside was redone in 1919. It has been on the National Register since 1978 and is now '
'an art museum.',
look='The stone front and the leaded stained glass window shaped like a Christmas wreath. The bank opened in December 1905.',
accn='211 West Main Street, downtown. The museum says it is open Tuesday to Friday 10 to 4 and Saturday 11 to 3.',
links=[MD(18291),NR(18291),L('Gumtree Museum of Art: about','https://gumtree-museum.squarespace.com/about')],
arch='A. T. Heussler',archw='The National Register form says the St. Louis architect A. T. Heussler designed the 1919 renovation of the inside.',
brick='no',bcol='none',hours='Tuesday to Friday 10 a.m. to 4 p.m., Saturday 11 a.m. to 3 p.m.',stars='3'),

N('first-methodist-church-tupelo','First United Methodist Church','Tupelo','ms','worship','standing',34.25771,-88.70764,'exact','view','walk','','1899–1903',
'The congregation’s second sanctuary, shown as being built on a map of September 1899, dedicated in October 1903 and remodelled '
'between 1909 and 1914. It is a Gothic Revival brick church on a cross-shaped plan, enlarged toward the front in 1997–98. It was '
'listed on the National Register in 1990.',
look='A rose window over four round-headed stained glass windows, pointed arches in blond and red brick, and brick buttresses with '
'limestone and metal spires.',
accn='412 West Main Street. See it from the sidewalk; it is an active church.',
links=[MD(18295),NR(18295)],
brick='yes',bcol='red',stars='3'),

N('spring-hill-church-tupelo','Spring Hill Missionary Baptist Church','Tupelo','ms','worship','standing',34.26814,-88.70774,'exact','view','drive','','c.1920–1921',
'The brick church of a Black congregation that dates from about the 1850s; a marker says this sanctuary was finished in 1921. It was '
'one of only three churches in Tupelo to survive the tornado of 1936 and was a meeting place in the civil rights years. It is the '
'oldest African American religious building left in the city and was listed on the National Register in 2023.',
look='A cross-shaped red brick church with Craftsman and Gothic details: two front doors up flights of steps, a round window and a '
'half-round one in the gable. It stands beside a much newer long building to the north.',
accn='589 North Green Street. See it from the street; it is an active church.',
links=[MD(18231),L('Historical marker: Spring Hill Missionary Baptist Church','https://www.hmdb.org/m.asp?m=102827')],
brick='yes',bcol='red',stars='3'),

N('carnation-milk-plant-tupelo','Carnation Milk Plant','Tupelo','ms','industry','standing',34.25382,-88.70960,'exact','view','drive','','1927',
'A milk condensing plant of poured concrete with large windows, built in 1927, when it was a new way of putting up a factory in '
'Tupelo. It stood empty for nearly fifty years and reopened in 2025 as Carnation Village, apartments for people 55 and over. It was '
'listed on the National Register in 2009.',
look='The long white concrete plant and its big windows. A 110-foot smokestack belongs to the site.',
accn='514 Carnation Street. People live here now: look from the street only.',
links=[MD(18158),L('Affordable Housing Finance: the milk plant becomes senior housing','https://www.housingfinance.com/developments/after-50-years-of-vacancy-mississippi-milk-factory-sees-new-life-as-senior-housing')],
brick='no',bcol='none',stars='3'),

N('tupelo-cotton-mill-no-1','Tupelo Cotton Mill No. 1','Tupelo','ms','mill','standing',34.25320,-88.70502,'site','view','drive','','1901–1919',
'The first mill of the Tupelo Cotton Mills, a two-story brick building of 1901 with an addition of 1919. The mills closed in 1937; '
'when the National Register form for the mill village was written the building was a wholesaler’s office and warehouse.',
look='A square four-story water tower with brick corbelling and groups of round-arched windows, and rows of windows under '
'segmental brick arches.',
accn='By the railroad and Bluebell Alley. It is private business property: look from the street.',
links=[MD(18453),DIST(53,'Tupelo Mill Village')],
brick='yes',bcol='red',stars='3'),

N('tupelo-garment-plant','Tupelo Garment Company shirt factory','Tupelo','ms','industry','standing',34.25379,-88.70628,'exact','view','drive','','1921 or 1929–1936',
'A long brick shirt factory squeezed between the railroad and Bluebell Alley, two stories with a shorter three-story end. The '
'state inventory dates it to 1921; the National Register form says it was built between 1929 and 1936.',
look='Brick piers between tall window openings, many boarded, stepped parapets and a small tower on the roof at the three-story end.',
accn='On Bluebell Alley by the tracks. Private property: look from the street and stay off the railroad.',
links=[MD(18378),DIST(53,'Tupelo Mill Village')],
brick='yes',bcol='red',stars='2'),

N('spain-house-tupelo','Spain House','Tupelo','ms','house','standing',34.25388,-88.70874,'exact','view','drive','','c.1914',
'A large Colonial Revival frame house built about 1914 on Main Street, one of the last of the big houses that once lined it. It was '
'owned by the Pounds, a family of druggists and bankers, then from 1946 by W. D. Spain, who ran a funeral home in it. It was moved '
'to South Church Street in December 2012 and is a Mississippi Landmark under preservation easements.',
look='Two and a half stories, four bays wide, with a wide wraparound porch and tall columns at the front.',
accn='510 South Church Street. Private: look from the street.',
links=[MD(18299),NR(18299)],
brick='no',stars='3'),

N('tupelo-hardware','Tupelo Hardware Company','Tupelo','ms','shop','standing',34.25769,-88.70357,'exact','open','walk','','1941',
'A three-story hardware store put up in 1941, the home since 1942 of a business George Booth founded in 1926. It is best known for '
'selling a young Elvis Presley his first guitar: the state inventory says he was ten, and a plaque at the store dates it to 1946.',
look='A tall red brick front with a stepped parapet and the company name across it, a little Art Moderne styling and projecting shop '
'windows between two doorways. Pictures from 2011 show wooden floors, tall shelving and an upstairs railing inside.',
accn='114 West Main Street. A working shop; go in during business hours.',
links=[MD(18281),DIST(243,'Downtown Tupelo')],
brick='yes',bcol='red',hours='?',stars='3'),

N('tupelo-old-city-hall','Old Tupelo City Hall','Tupelo','ms','gov','standing',34.25810,-88.70560,'exact','view','walk','','c.1910',
'A brick Classical Revival city hall of about 1910, designed by R. J. Goodlett and built by Leake and Goodlett. The city left it in '
'2002 and sold it.',
look='A one-bay porch with wooden Doric columns and a full pediment, and brick piers with Corinthian capitals dividing the front.',
accn='117 North Broadway. Privately owned now: look from the sidewalk.',
links=[MD(18134),DIST(243,'Downtown Tupelo')],
arch='R. J. Goodlett',builder='Leake & Goodlett',archw='The state inventory and the Downtown Tupelo district form name the designer and the builders.',
brick='yes',bcol='red',stars='2'),

N('goodlett-house-tupelo','R. F. Goodlett House','Tupelo','ms','house','standing',34.25881,-88.70588,'exact','view','walk','','1907, remodelled 1919',
'A brick Tudor Revival house of 1907, remodelled in 1919 to designs by Mahan and Broadwell of Memphis. It was listed on the '
'National Register in 1992.',
look='Half-timbered stucco gables, limestone belt courses, a band of many-coloured brick between the two floors and a porte-cochere '
'at the back.',
accn='219 North Broadway, at Jefferson Street. Private: look from the sidewalk.',
links=[MD(18139),NR(18139),DIST(243,'Downtown Tupelo')],
arch='Mahan & Broadwell',archw='The Downtown Tupelo district form says Mahan and Broadwell of Memphis designed the remodelling.',
brick='yes',bcol='red',stars='2'),

N('spight-house-tupelo','F. L. Spight House','Tupelo','ms','house','standing',34.26139,-88.70580,'exact','view','walk','','c.1937',
'A well-kept English cottage in brick from about 1937, later turned into law offices. It was listed on the National Register in 1992.',
look='Steep gables with half-timbered stucco, stone-faced porch arches, casement windows and a porte-cochere.',
accn='363 North Broadway. Private offices: look from the sidewalk.',
links=[MD(18152),NR(18152)],
brick='yes',bcol='red',stars='2'),

N('lawhon-school-east-tupelo','East Tupelo School (Lawhon)','Tupelo','ms','school','standing',34.25421,-88.68156,'exact','view','drive','','1936',
'The old East Tupelo school, now part of Lawhon Elementary. Its brick classroom building dates from 1936, and state survey pictures '
'of 2016 show an old auditorium with wooden seats and a stage.',
look='A one-story brick school building of the 1930s among later ones.',
accn='140 Lake Street. A school in use: see it from the street and do not walk in.',
links=[MD(33615)],
brick='yes',bcol='red',stars='2'),

N('oren-dunn-museum-tupelo','Oren Dunn City Museum (old dairy barn)','Tupelo','ms','barn','standing',34.24756,-88.76476,'exact','open','walk','','c.1929',
'The city’s history museum at Ballard Park, in a dairy barn of about 1929. A log house of about 1870, the Davis house, was moved to '
'the grounds.',
look='The old dairy barn, a log house with a long porch, and old silos and a railroad caboose on the grounds.',
accn='689 Rutherford Road, at Ballard Park. The museum says it is open Monday to Friday 8 to 5 and closed at weekends.',
links=[L('Oren Dunn City Museum','https://www.orendunncitymuseum.com/'),MD(18365,'State inventory record: the dairy barn'),MD(18366,'State inventory record: the log house'),L('Visit Tupelo: Oren Dunn City Museum','https://www.tupelo.net/directory/oren-dunn-city-museum/')],
brick='?',hours='Monday to Friday 8 a.m. to 5 p.m.; closed Saturday and Sunday',stars='3'),

N('benson-farm-house-shannon','Benson Farm House (Brewer Cabin)','Shannon','ms','farm','standing',34.15499,-88.66892,'exact','view','drive','','c.1835',
'A log dogtrot house of hewn logs with half-dovetail corners. Tree-ring tests point to the early 1800s, and family stories say '
'Chickasaw people built the first logs, which is not documented. A frame addition about 1925 made it a dogtrot. The National Register '
'form (2023) found it empty but mowed, with the barn and corn crib falling in.',
look='Long porches, a tin roof, the log walls and the open passage through the middle; an old barn and corn crib stand behind.',
accn='486 County Road 520. Private property: look from the road only.',
links=[MD(2145910734),NR(2145910734)],
brick='?',stars='3'),

N('raymond-house-verona','Raymond House (Verona Heritage House)','Verona','ms','house','standing',34.19482,-88.72044,'exact','view','drive','','c.1860',
'A small Gothic Revival frame house finished about 1860 by Alfred and Louisa Raymond, the oldest house left in Verona. The city '
'bought it in 2021 to make it a museum and public building. It was listed on the National Register in 2025.',
look='A steep roof with three front dormers and carved bargeboards on the gables; Gothic houses of this age are uncommon in '
'Mississippi.',
accn='5015 Raymond Avenue. City owned; no visiting hours were found, so see it from the street.',
links=[MD(2145912294),NR(2145912294)],
brick='some',bcol='red',stars='3'),

N('downtown-baldwyn','Downtown Baldwyn historic district','Baldwyn','ms','town','standing',34.50930,-88.63390,'site','public','walk','','c.1878–1925',
'A railroad town on the Mobile and Ohio line, chartered in April 1861 and named for one of the railroad’s founders. The old business '
'blocks along Main Street and Second Avenue mostly date from the late 1800s and early 1900s. The county line between Lee and '
'Prentiss runs through the town.',
look='One and two story brick shopfronts with corbelled parapets and arched upper windows. The drugstore building at 104 West Main '
'Street had a Woodmen of the World hall upstairs and the bank building next to it at 103 had the Masonic hall. The First Methodist '
'Church at 312 West Main has a 1925 datestone, and the Richardson-Gower House at 114 West Lee Street, of about 1878, is the oldest '
'building in the district.',
accn='See it from the sidewalks of the town’s public streets; the buildings themselves are private businesses and homes.',
links=[DIST(216,'Baldwyn')],
brick='some',bcol='mixed',stars='2'),

N('nettleton-pumping-station','Nettleton water pumping station','Nettleton','ms','civic','standing',34.08921,-88.62117,'exact','view','drive','','1936',
'A small brick pumping station built in 1936 for the town’s water system as a federal Public Works Administration project.',
look='A small square brick building beside the water tower, with banded brickwork at the corners and a plaque by the door. The '
'state’s survey picture shows its window and door openings boarded over.',
accn='By the water tower. Utility property: look from the street.',
links=[MD(100980)],
brick='yes',bcol='red',stars='2'),
]

PIN_NOTES={
'stewart-anderson-house-tupelo':'The state inventory point; the roof shows among the trees on an older Esri picture, and a 2018 photograph was taken beside it.',
'church-street-school-tupelo':'The state inventory point; the school stands on it on the aerial of September 2025.',
'lyric-theatre-tupelo':'The state inventory point, on the building at the northwest corner of Broadway and Court Street.',
'gumtree-museum-peoples-bank-tupelo':'The state inventory point, on the building on West Main Street.',
'first-methodist-church-tupelo':'The state inventory point, on the church.',
'spring-hill-church-tupelo':'The state inventory point, on the old cross-shaped brick church, not the long newer roof to the north.',
'carnation-milk-plant-tupelo':'The state inventory point; the restored plant stands on it on the aerial of September 2025.',
'tupelo-cotton-mill-no-1':'The state inventory point by the railroad.',
'tupelo-garment-plant':'The state inventory point, by the tracks on Bluebell Alley.',
'spain-house-tupelo':'Moved about 25 metres north of the state inventory point, onto the house seen on the aerial of September 2025.',
'tupelo-hardware':'The state inventory point, on the building at West Main Street.',
'tupelo-old-city-hall':'The state inventory point, on North Broadway.',
'goodlett-house-tupelo':'The state inventory point; the house is on it on the aerial.',
'spight-house-tupelo':'The state inventory point; the house is on it on the aerial.',
'lawhon-school-east-tupelo':'The state inventory point, on the classroom building.',
'oren-dunn-museum-tupelo':'The state inventory point for the dairy barn.',
'benson-farm-house-shannon':'The state inventory point; the house is on it on the aerial.',
'raymond-house-verona':'The state inventory point; the house is on it on the aerial.',
'downtown-baldwyn':'The middle of the old business blocks on Main Street.',
'nettleton-pumping-station':'The state inventory point, by the water tower.',
}
