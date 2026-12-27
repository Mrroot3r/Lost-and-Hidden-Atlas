#!/usr/bin/env python3
# Lafayette County, Mississippi (Oxford, the University of Mississippi, College Hill, Taylor, Orwood), batch ms_lpra,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record
# pages), National Register nomination forms for College Church, St. Peter's, Barnard Observatory, Sand Spring Church, the
# Isom Place and the Oxford Courthouse Square, North Lamar and South Lamar historic districts, the Historical Marker
# Database (marker texts), the Oxford Eagle, the Yoknapatawpha Arts Council, Taylor Grocery's own page, and state and city
# visitor pages. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
def NP(n,t): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
SQF=NP('80002257','National Register record, Oxford Courthouse Square Historic District')
NLF=NP('07001181','National Register record, North Lamar Historic District')
SLF=NP('09000112','National Register record, South Lamar Historic District')
CAMPUS='On the campus of the University of Mississippi, a public university, whose grounds are open to walk. Campus parking rules were not checked.'

BATCH={'key':'ms_lpra','label':'Mississippi: Lafayette County','added':'2026-12-27 09:15'}

PLACES=[
N('college-church-ruins-college-hill','College Hill Presbyterian Church, burned sanctuary','College Hill','ms','worship','ruins',34.42310,-89.56988,'exact','ask','drive','','1844–1846; burned 2022',
'Presbyterians built this brick church in the 1840s under a builder named Francis Timmons, with brick fired on the spot. '
'Union troops occupied College Hill and the church in 1862, and William Faulkner married Estelle Franklin here in 1929. A fire '
'on the night of August 13, 2022 destroyed the whole interior. The brick walls and the portico columns survived. The '
'congregation meets elsewhere on its grounds and has said the old site will become a project honoring its history. The '
'photograph here shows the church before the fire.',
look='A roofless brick shell behind a four-columned Greek Revival front, with the old cemetery wrapped round its side and back. '
'An aerial picture of July 2025 shows the walls still standing. The box pews, pulpit and plaster listed in 1979 were lost in the fire.',
accn='On church property at 10 County Road 130. The congregation still uses the grounds; ask at the church before walking up to '
'the walls, and stay out of the shell. Plans for the site may change what stands here.',
links=[MD(32539,'State inventory record and photographs'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/32539.pdf'),
       HM(219926,'College Church'),L('The church\'s rebuilding page','https://chpcoxford.org/?p=27141'),
       L('The Oxford Eagle on the new sanctuary plans (2025)','https://oxfordeagle.com/2025/12/18/plans-for-college-hill-pres-sanctuary-okd/')],
builder='Francis Timmons',archw='National Register form: Francis Timmons was contracted to build the church',
brick='yes',bcol='red',stars='4'),

N('barnard-observatory-university-of-mississippi','Barnard Observatory','Oxford','ms','school','standing',34.36709,-89.53351,'exact','public','walk','','1857–1859',
'Chancellor F. A. P. Barnard had this observatory built to hold what was meant to be the largest refracting telescope in the '
'world. The Civil War broke out and the telescope was never delivered. A marker says the building went up with the labor of '
'enslaved people. Its model was the Pulkovo Observatory in Russia. One wing was a home for the astronomy professor and then for '
'chancellors, and the building now houses the university\'s center for Southern studies.',
look='A two-story red brick Greek Revival building more than 160 feet long, with a central dome and a small tower in each wing. '
'It is one of three buildings left on campus from before the Civil War.',
accn=CAMPUS,
links=[MD(32429,'State inventory record and photographs'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/32429.pdf'),HM(219853,'Barnard Observatory')],
brick='yes',bcol='red',stars='3'),

N('ventress-hall-university-of-mississippi','Ventress Hall','Oxford','ms','school','standing',34.36546,-89.53372,'exact','public','walk','','1888–1889',
'Built as the University of Mississippi\'s first library, at a cost of $35,000 by its marker. It has since held the law school, '
'the state geological survey, classrooms and the art department, and since 1998 the offices of the College of Liberal Arts.',
look='A compact red brick building with a steep red roof and a round turret, unlike the classical buildings round it. '
'Interior not checked.',
accn=CAMPUS,
links=[MD(32425),HM(102677,'Ventress Hall')],
arch='C. G. Rosenplanter',builder='W. F. Worley',archw='State inventory, citing Must See Mississippi: architect C.G. Rosenplanter of Memphis, contractor W.F. Worley of Oxford',
brick='yes',bcol='red',stars='3'),

N('old-chapel-university-of-mississippi','Croft Institute (the Old Chapel)','Oxford','ms','school','standing',34.36584,-89.53437,'exact','public','walk','','1853',
'Built in 1853 as a dormitory and then altered to take in a large hall for assemblies, commencements and the literary societies. '
'Wounded soldiers were cared for in it after the Battle of Shiloh in 1862. For many years it was the YMCA\'s hall, and students '
'called it the Old Y. It now houses the Croft Institute for International Studies.',
look='A long brick building with a red hipped roof on the university\'s oval lawn, one of its oldest. Interior not checked.',
accn=CAMPUS,
links=[MD(32428),HM(102675,'The Old Chapel')],
brick='yes',bcol='red',stars='2'),

N('kennon-observatory-university-of-mississippi','Kennon Observatory','Oxford','ms','school','standing',34.36428,-89.53650,'exact','public','walk','','1939',
'The university\'s second observatory, paid for by a 1938 Public Works Administration grant. The grant required work to start by '
'January 1, 1939, and the university engineer dug footings with a pick and shovel and photographed them to prove it had. A small '
'tube in the south wall lets the sun shine straight through to the floor only at noon on the spring and autumn equinoxes.',
look='A two-story brick block and a smaller eight-sided tower, each under a metal dome, joined by a gabled passage. The domes '
'hold a fifteen-inch and a five-inch telescope. The observatory opens for public viewing from time to time; dates were not checked.',
accn=CAMPUS,
links=[MD(32470,'State inventory record and photographs')],
arch='R. W. Naef',archw='State inventory: designed by Jackson architect R.W. Naef',
brick='yes',bcol='red',stars='3'),

N('oxford-courthouse-square','Oxford Courthouse Square','Oxford','ms','town','standing',34.36606,-89.51806,'site','public','walk','','1870s–1920s',
'The store blocks round the Lafayette County Courthouse. Union troops burned almost all of the square in 1864, and most of what '
'stands was put up in the rebuilding of the 1870s and 1880s and after. Neilson\'s, a department store founded in 1839, had its '
'building at 119 South Lamar from 1897. The courthouse in the middle has its own entry.',
look='Two-story brick and stuccoed store fronts with arched windows, cast-iron columns and porch roofs over the sidewalk. Look for '
'Neilson\'s on the east side, the gabled old federal building (now City Hall) behind it, the three-story Thompson House of 1869 '
'at the north side, and the old law office with a tower at 1013 Jackson Avenue, about 1885.',
accn='Public sidewalks round Courthouse Square. Stores keep their own hours; parking rules were not checked.',
links=[SQF,MD(31427,'Neilson\'s: state inventory record'),HM(102878,'Oxford')],
brick='some',stars='3'),

N('oxford-city-hall','Oxford City Hall (old Post Office and Federal Building)','Oxford','ms','gov','standing',34.36646,-89.51794,'exact','view','walk','','1883–1887',
'Built as the federal building and post office under Mifflin E. Bell, then Supervising Architect of the Treasury, and enlarged '
'in 1936. A newer federal building took over in 1973, and this one became City Hall in 1974. The handsome 1938 city hall it '
'replaced was torn down.',
look='A brick building of two and a half stories with many gables and a mix of square, shallow-arched and round-arched windows, '
'in the Romanesque Revival style, just east of the courthouse.',
accn='107 South Lamar Boulevard, on the square. A working city building; look from the street. Office hours and interior were not checked.',
links=[MD(31423),SQF],
arch='Mifflin E. Bell',archw='State inventory: designed and built under the direction of Mifflin E. Bell, Supervising Architect of the Treasury',
brick='yes',bcol='red',stars='3'),

N('st-peters-episcopal-church-oxford','St. Peter\'s Episcopal Church','Oxford','ms','worship','standing',34.36694,-89.52122,'exact','view','walk','','1855–1860',
'The oldest church building in Oxford. The parish organized in 1851 and finished the church by 1860; the spire came later, by '
'the state inventory in 1893. F. A. P. Barnard, the university\'s chancellor, was its first full-time rector, and William '
'Faulkner was a communicant. The parish paid J. F. Dunlap and Company of Oxford to lay 370,120 bricks.',
look='Gothic Revival in brick, with a battlemented tower at one corner and an eight-sided spire sheathed in tin stamped like fish '
'scales. The pointed windows kept their original patterned glass, made in New York by Henry Sharp in 1859 and 1860, when the '
'building was listed in 1975. A later parish hall adjoins on the south.',
accn='113 South Ninth Street. Look from the street. Service times and visiting hours were not checked.',
links=[W('St. Peter\'s Episcopal Church (Oxford, Mississippi)'),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/31473.pdf'),MD(31473),HM(219920,'St. Peter\'s')],
builder='J. F. Dunlap & Co.',archw='National Register form: J. F. Dunlap & Co. of Oxford was paid for laying the brick; the Park Service record lists the firm as architect',
brick='yes',stars='3'),

N('first-presbyterian-church-oxford','First Presbyterian Church, Oxford','Oxford','ms','worship','standing',34.36550,-89.52074,'exact','view','walk','','1881',
'The congregation, organized in 1837, is the oldest in Oxford. Its first church, a frame building, was burned by Union troops in '
'1864. This brick one followed in 1881.',
look='Romanesque Revival in brick: a steep gable front, a bell tower with a bell-shaped roof, many-sided corner buttresses '
'topped with little bell-shaped caps, and round-arched windows with carved stops to their hoods. Interior not checked.',
accn='924 Van Buren Avenue. Look from the street. Service times were not checked.',
links=[SQF,MD(31449)],
brick='yes',stars='3'),

N('burns-belfry-museum-oxford','Burns-Belfry Church (museum)','Oxford','ms','worship','standing',34.36720,-89.52285,'exact','open','walk','','1910',
'Formerly enslaved people organized Oxford\'s first Black church here in 1869 and 1870, as Sewell Chapel, in the neighborhood '
'called Freedmen Town. It took the name Burns in 1900 and built the present brick church in 1910. The congregation moved in the '
'1970s, and the building is now a museum and cultural center of African American history.',
look='A small one-story brick church in the Gothic Revival style. Some of the early pews and the pulpit of 1910 are inside, by a '
'2015 newspaper account.',
accn='715 Jackson Avenue East. The state tourism page gives Wednesday to Friday 12 to 3 and Sunday 1 to 4; the museum\'s own '
'hours could not be read, so check before going.',
links=[MD(31504),HM(102880,'Burns "Belfry" Church'),
       L('Visit Mississippi: Burns-Belfry Museum','https://visitmississippi.org/things-to-do/history/burns-belfry-museum-and-multicultural-center/')],
brick='yes',stars='2',hours='?'),

N('oxford-depot','Oxford-University Depot','Oxford','ms','rail','standing',34.36773,-89.52795,'exact','view','walk','','1872',
'The Mississippi Central Railroad\'s station for the town and the university, replacing one destroyed in the Civil War. Passenger '
'trains stopped calling in 1941 and freight went on for another forty years. The university bought the building in 1983 and '
'reopened it in 2003 as a place for meetings and receptions.',
look='A long, low Italianate depot of one story. Interior not checked.',
accn='200 Depot Street. University property used for events; look from outside. Hours and parking rules were not checked.',
links=[MD(32318),HM(102679,'The Oxford-University Depot')],
brick='yes',bcol='red',stars='2'),

N('cedar-oaks-oxford','Cedar Oaks','Oxford','ms','mansion','standing',34.37806,-89.50145,'exact','ask','drive','','1857–1859; moved 1963',
'William Turner, a builder and self-taught architect, built this house for himself on North Lamar Boulevard. In 1864, when '
'Union troops set it alight, Molly Turner Orr gathered a fire brigade and saved it. Threatened by development in 1963, it was '
'cut in two and hauled on flatbed trucks about 2.2 miles to this spot, and people in Oxford call it the house that would not die.',
look='A two-story white Greek Revival frame house with a four-columned portico and bracketed eaves.',
accn='601 Murray Street. City property, rented for events and shown by arrangement; ask the city\'s historic properties office '
'about tours. Times were not checked.',
links=[MD(32373),HM(219924,'Cedar Oaks'),
       L('HottyToddy: a tour of Cedar Oaks','https://hottytoddy.com/2014/09/25/tour-cedar-oaks-through-hottytoddy-com-camera-lens'),
       L('The Oxford Eagle on Cedar Oaks','https://oxfordeagle.com/?p=38979')],
arch='William Turner',archw='Historical marker and the Oxford Eagle: built by architect and builder William Turner',
brick='no',stars='2'),

N('isom-place-oxford','Isom Place (Barksdale-Isom House)','Oxford','ms','house','standing',34.36914,-89.51982,'exact','view','walk','','c. 1843',
'One of the oldest houses in Oxford. The district form says it was built about 1843 for Samuel Carothers, an early settler, and '
'updated about 1847 by Dr. Thomas Isom, the first white settler of the town, who suggested the name Oxford in the hope of a '
'university. The house\'s own form puts the main block between 1840 and 1862 and credits it to Isom. Wings were added later.',
look='A two-story frame house one block north of the square, built up in stages: a plain central block, a rear wing of the '
'1870s and a side addition with a bay window from the 1890s.',
accn='1003 Jefferson Avenue. A private property; look from the street.',
links=[L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/31746.pdf'),NLF,MD(31746)],
brick='no',stars='2'),

N('walton-young-house-oxford','Walton-Young House (Stark Young House)','Oxford','ms','house','standing',34.36440,-89.52612,'exact','view','walk','','c. 1880',
'Lydia Walton, widow of the builder Horace Walton, married Dr. Alfred Young, and his son Stark Young grew up to be a novelist '
'and drama critic. The house was the First Presbyterian parsonage from 1925 until the university bought it in 1974.',
look='A two-story white frame house with an L-shaped front, a one-story porch and a many-sided bay running up both floors, in a '
'mix of Italianate and Queen Anne.',
accn='418 University Avenue. University property; look from the sidewalk. Whether anyone may go in was not checked.',
links=[MD(32378)],
brick='no',stars='2'),

N('theora-hamblett-house-oxford','Theora Hamblett House','Oxford','ms','house','standing',34.36697,-89.52364,'exact','view','walk','','c. 1872',
'The marker says G. M. Torgerson, a Swedish immigrant who designed many buildings in Oxford, designed and built it. Theora '
'Hamblett, a self-taught painter who won national notice, lived here from 1939 until 1977 and took up painting in the 1950s.',
look='A one-and-a-half-story weatherboard cottage with scroll-sawn brackets, a bay window in the front gable and etched ruby '
'glass over the double front doors.',
accn='619 Van Buren Avenue. A private house; look from the sidewalk.',
links=[HM(219922,'Theora Hamblett House'),MD(32122),SLF],
arch='G. M. Torgerson',archw='Historical marker: designed and built by G.M. Torgerson',
brick='no',stars='2'),

N('fiddlers-folly-oxford','Fiddler\'s Folly (Howry-Hull House)','Oxford','ms','house','standing',34.37062,-89.51749,'exact','view','walk','','c. 1876',
'Built for Charles Howry, a lawyer. Local lore says it was made of pre-cut parts shipped by boat and put together here. Later '
'owners with a fine violin collection gave it its name in 1962.',
look='A two-story Italianate town house with rusticated plank siding, bracketed eaves, segment-arched windows, a bay on each side '
'and two-story porches with scroll-sawn capitals.',
accn='520 North Lamar Boulevard. A private house; look from the sidewalk.',
links=[MD(31777),NLF],
brick='no',stars='2'),

N('sand-spring-presbyterian-church','Sand Spring Presbyterian Church','Orwood','ms','worship','standing',34.25680,-89.71555,'exact','view','drive','','1854',
'A one-room country church built in 1854 by William Turner of Oxford, with members of the congregation, Black and white, helping, '
'on land James Brown gave. Black members sat at the back until 1880, when they formed their own church, returning five years later.',
look='A white frame church with two front doors, a form once common and now rare. When it was listed in 1993 it still had its '
'hand-hewn frame on stone piers, most of its weatherboards, its windows and its pews, with a divider down the middle of the '
'center row. A belfry was taken off before 1936, and the bell now sits out front.',
accn='At the meeting of County Roads 314 and 399 in the Orwood community, on church property. Look from the road or attend a '
'service; service times were not checked.',
links=[L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/32551.pdf'),MD(32551)],
builder='William Turner',archw='National Register form: William Turner of Oxford was the contractor',
brick='no',stars='3'),

N('lafayette-agricultural-high-school-college-hill','Lafayette County Agricultural High School','College Hill','ms','school','standing',34.42155,-89.56714,'exact','view','drive','','1931',
'The county took over the College Hill church\'s academy early in the twentieth century and ran it as an agricultural high '
'school. This brick building went up in 1931. A wooden building burned in 1933 and the school closed, then reopened the next '
'year for the first seven grades. It ran until 1957, when the property went back to the community.',
look='A low brick school with a red roof, shaped like an H, among newer buildings. Its present use and interior were not checked.',
accn='College Hill Road, in the College Hill community. Look from the road; ask before walking onto the grounds.',
links=[HM(219951,'Lafayette Agricultural High School'),MD(32544),
       L('MSGenWeb: the agricultural high school','https://www.msgw.org/lafayette/lafayagrisch.html')],
brick='yes',stars='2'),

N('taylor-grocery','Taylor Grocery','Taylor','ms','shop','standing',34.27275,-89.58808,'exact','open','drive','','c. 1889',
'Duff Ragland built it about 1889 as a dry goods store in the railroad village of Taylor. It sold goods under several owners and '
'renters, and since June 1977 it has been known as a catfish restaurant.',
look='An old country storefront in a short row of them, weathered and little changed.',
accn='4A Depot Street, Taylor. A working restaurant; its opening times were not found on its page.',
links=[L('Taylor Grocery: its history','https://taylorgrocery.com/'),MD(32552)],
brick='?',stars='2',hours='?'),

N('powerhouse-oxford','The Powerhouse (old city power plant)','Oxford','ms','civic','standing',34.36446,-89.51735,'exact','open','walk','','1928',
'Built in 1928 as the last of the city\'s power plants. In 2008 it was reopened as the Powerhouse Community Arts Center, home of '
'the Yoknapatawpha Arts Council.',
look='A one-story power house in a stripped classical style, now holding gallery and event space.',
accn='413 South Fourteenth Street. Run by the arts council for exhibitions and events; opening times were not found, so check '
'before going.',
links=[L('Yoknapatawpha Arts Council: about','https://oxfordarts.com/about'),MD(31497),
       L('Visit Oxford: The Powerhouse','https://visitoxfordms.com/venue/powerhouse')],
brick='?',stars='2',hours='?'),
]

PIN_NOTES={
'college-church-ruins-college-hill':'On the roofless shell, seen on an aerial picture of July 2025.',
'barnard-observatory-university-of-mississippi':'On the central dome of the observatory, from the aerial.',
'ventress-hall-university-of-mississippi':'On the red roof seen from above.',
'old-chapel-university-of-mississippi':'On the long red roof seen from above.',
'kennon-observatory-university-of-mississippi':'On the dome seen from above.',
'oxford-courthouse-square':'At the southeast part of Courthouse Square, by 119 South Lamar.',
'oxford-city-hall':'On the building just east of the courthouse, from the aerial.',
'st-peters-episcopal-church-oxford':'On the church roof at Ninth Street, from the aerial.',
'first-presbyterian-church-oxford':'On the sanctuary behind the bell tower, from the aerial.',
'burns-belfry-museum-oxford':'On the church on Jackson Avenue, from the aerial.',
'oxford-depot':'On the depot roof, from the aerial.',
'cedar-oaks-oxford':'On the house where it stands now, not its first site.',
'isom-place-oxford':'On the house, from the aerial.',
'walton-young-house-oxford':'On the house, from the aerial.',
'theora-hamblett-house-oxford':'On the house, from the aerial.',
'fiddlers-folly-oxford':'On the large house north of the square at this address, from the aerial.',
'sand-spring-presbyterian-church':'On the larger of the two buildings, which matches the size in the nomination.',
'lafayette-agricultural-high-school-college-hill':'On the red-roofed brick building at the state inventory point.',
'taylor-grocery':'On the store row on Depot Street, from the aerial.',
'powerhouse-oxford':'On the flat-roofed building beside the water tower, from the aerial.',
}
