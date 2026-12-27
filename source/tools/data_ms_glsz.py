#!/usr/bin/env python3
# Hinds County, Mississippi (Jackson, Raymond, Clinton, Edwards, Utica and the country between), batch ms_glsz,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages
# and survey photographs), its National Register forms, the department's Manship House page, the Jackson Zoo's own pages,
# Wikipedia's article on the Mississippi River Basin Model and the Visit Jackson page about it, and an article on the
# Southern Christian Institute campus at Preservation in Mississippi. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)

BATCH={'key':'ms_glsz','label':'Mississippi: Hinds County','added':'2026-12-27 09:14'}

PLACES=[
N('mississippi-river-basin-model','Mississippi River Basin Model','Jackson','ms','curio','ruins',32.30641,-90.31613,'site','public','walk','','1943–1966',
'The Army Corps of Engineers built a working scale model of the whole Mississippi River system here, about 200 acres of shaped '
'concrete on which floods could be run. Work began in January 1943. Italian and German prisoners of war held at Camp Clinton did '
'the early groundwork, parts were running from 1949, and the model was not finished until 1966. It stayed in use until 1973. It now '
'lies derelict inside a city park, and was made a Mississippi Landmark in 1993 and a civil engineering landmark in 2018.',
look='Cracked concrete slabs with the river channels and hills moulded into them, running off into young pine woods, and an old '
'water tank on legs standing over the trees. Survey photographs of 2016 also show a pump house and overgrown platforms.',
accn='Inside Buddy Butts Park, a City of Jackson park off McRaven Road near Clinton. Wikipedia says the derelict model is open to the public there. '
'Park hours and the exact path in were not checked. Watch your footing on broken concrete.',
links=[W('Mississippi River Basin Model'),L('Visit Jackson: the model','https://www.visitjackson.com/blog/mississippi-river-basin-model/'),MD(13640,'State inventory record and photographs')],
brick='no',stars='4',hours='?'),

N('jackson-city-hall-ms','Jackson City Hall','Jackson','ms','gov','standing',32.29774,-90.18252,'exact','view','walk','','1846–1855',
'The city hall since 1847, and one of the few buildings left standing when Union troops wrecked Jackson in the Civil War. William '
'Gibbons designed it in 1846, and Jackson\'s Masons paid to add a floor for their own lodge rooms. The state inventory says it was '
'rebuilt in 1853 to 1855, apparently after the first building proved unsound. A domed cupola was taken off in 1874 and a second '
'portico added on the west side in 1928.',
look='A white stuccoed brick block with a tall portico of fluted Greek Doric columns on the east front and another on the west. A '
'survey photograph of 2018 shows a Masonic lodge room still set out inside. A garden lies on the west side.',
accn='203 South President Street. The outside can be seen at any time. It is a working government building; its hours and whether '
'the lodge room can be seen were not checked.',
links=[MD(11810,'State inventory record and photographs'),NR(11810)],
arch='William Gibbons',archw='National Register form: the original architect for the building was William Gibbons',
brick='no',bcol='maybe',stars='3'),

N('manship-house-jackson','Manship House','Jackson','ms','house','standing',32.31250,-90.18123,'exact','view','walk','','1857',
'A Gothic Revival cottage built in 1857 by Charles H. Manship, an ornamental painter who was mayor of Jackson in the Civil War and '
'surrendered the city to General Sherman on July 16, 1863. It served briefly as a Confederate general\'s headquarters. The front '
'follows a design in Andrew Jackson Downing\'s house pattern book of 1850. The state owns it.',
look='Steep gables with scrolled bargeboards and a finial, paired pointed windows, long porches with grapevine ironwork, painted in '
'the olive drab and cream found under later coats. The form also records an old cistern and the original kitchen behind.',
accn='412 East Fortification Street. The state\'s page says the museum is currently closed, and that its furnishings can be seen by '
'appointment. Look from the sidewalk.',
links=[L('Manship House Museum (state archives department)','https://www.mdah.ms.gov/explore-mississippi/manship-house-museum'),MD(12033,'State inventory record and photographs'),NR(12033)],
brick='no',stars='3'),

N('the-oaks-house-jackson','The Oaks (Boyd House)','Jackson','ms','house','standing',32.30823,-90.17629,'site','view','walk','','c.1856',
'A small galleried Greek Revival house built before the Civil War for James H. Boyd, who was mayor of Jackson and ran boats on the '
'Pearl River. The state inventory dates it to about 1856; the National Register form says the true date is unknown, though it was '
'once thought to be 1846. The Colonial Dames bought it in 1960 and ran it as a house museum.',
look='A one-story white clapboard cottage with a long gallery and green shutters, under big trees. Behind it the form describes a '
'round brick dairy that once had a water tank on top to cool it, and a domed cistern.',
accn='823 North Jefferson Street. Whether tours are still given was not confirmed, so see it from the street and ask before going in.',
links=[MD(12105,'State inventory record and photographs'),NR(12105)],
brick='no',stars='2'),

N('greenwood-cemetery-jackson','Greenwood Cemetery','Jackson','ms','burial','standing',32.30841,-90.18344,'site','public','walk','','1822',
'Jackson\'s first public burying ground, set aside in 1822 when the new state capital was laid out, and called the City Cemetery '
'until 1899. The National Register form calls it the city\'s oldest historic site. The oldest graves, from the 1820s to the 1870s, '
'are simply marked; a Confederate section has its own monument, and the later family plots are far more elaborate.',
look='Iron gates between old stone posts, a small open summer house of white woodwork, rows of iron crosses on the Confederate '
'graves, and carved family monuments, some of them weathered or damaged.',
accn='North West Street, a few blocks north of the Capitol. The National Register form names the City of Jackson as owner. Gate hours were not checked.',
links=[MD(11722,'State inventory record and photographs'),NR(11722)],
brick='?',stars='3',hours='?'),

N('old-central-fire-station-jackson','Old Central Fire Station','Jackson','ms','fire','standing',32.29819,-90.18223,'exact','view','walk','','1904',
'Built in 1904 and in use until 1974, it is the oldest fire station left in Jackson. The first animals of the city zoo, firemen\'s '
'pets, were kept here. It was renovated in 1979 as offices for the Chamber of Commerce.',
look='Three stories with wide arched-off engine doors at street level, the date on the parapet and a bell hanging in an open tower '
'on the corner, beside City Hall.',
accn='201 South President Street. Offices; look from the street.',
links=[MD(11812,'State inventory record and photographs'),NR(11812),L('Jackson Zoo: its history','https://www.thejacksonzoo.org/about')],
brick='no',bcol='maybe',stars='2'),

N('gmo-passenger-depot-jackson','New Orleans Great Northern Depot','Jackson','ms','rail','standing',32.29822,-90.17934,'exact','view','walk','','1927',
'The New Orleans Great Northern Railroad built this passenger depot in 1927. The state inventory says it and the depot at Monticello '
'are the last two left on that line in Mississippi. It was given some streamlined touches in 1939. The National Register form says '
'it became offices for the state\'s historic preservation staff.',
look='A two-story depot of rough dark red brick with wide red roofs, standing beside the tracks under the Pearl Street bridge, with '
'the Old Capitol\'s dome behind it.',
accn='618 East Pearl Street. Offices; look from outside. Stay off the tracks.',
links=[MD(11540,'State inventory record and photographs'),NR(11540)],
brick='yes',bcol='red',stars='2'),

N('james-observatory-millsaps','James Observatory','Jackson','ms','civic','standing',32.32505,-90.18166,'exact','view','walk','','1902',
'A small observatory built at Millsaps College in 1902, one of the oldest in Mississippi according to the state inventory. It was '
'made a Mississippi Landmark in 2009 at the college\'s request.',
look='A round brick tower under a metal telescope dome, with a railed walk round the top, at the edge of the college playing field.',
accn='Millsaps College campus, private property. See it from the public street or ask the college; visiting nights were not checked.',
links=[MD(12009,'State inventory record and photograph')],
brick='yes',bcol='red',stars='3'),

N('ayer-hall-jackson-state','Ayer Hall','Jackson','ms','school','standing',32.29674,-90.20796,'exact','view','walk','','1903',
'The first academic building of Jackson College, a school for Black students that became Jackson State University, and the oldest '
'building left on the campus. W. D. Hull designed it. A fire in 1938 took the top floor, which was rebuilt in 2003 and 2004.',
look='A long four-level block of red brick with rows of tall windows, a pedimented center, a raised porch and end chimneys.',
accn='Jackson State University campus, off J. R. Lynch Street. Look from the walks; hours and visitor parking were not checked.',
links=[MD(13620,'State inventory record and photographs'),NR(13620)],
arch='W. D. Hull',archw='National Register form: originally designed by Jackson architect W. D. Hull',
brick='yes',bcol='red',stars='2'),

N('smith-robertson-school-jackson','Smith Robertson School','Jackson','ms','school','standing',32.30545,-90.18692,'exact','open','walk','','1909–1929',
'Jackson\'s first public school for Black children, named for an early Black alderman. A school was built here in 1909; the present '
'front, designed by Hull and Malvaney, dates from 1929 and wraps around part of it. It stood empty and vandalised from 1970 and is '
'now the Smith Robertson Museum and Cultural Center.',
look='A two-story white building with a flat parapet and a pale center bay of fluted Art Deco pilasters with low carved ornament '
'over the door.',
accn='528 Bloom Street, near Farish Street. A city museum with an admission charge; check its days and hours before going.',
links=[L('Smith Robertson Museum (City of Jackson)','https://www.jacksonms.gov/smith-robertson-museum/'),MD(12432,'State inventory record and photographs'),NR(12432)],
arch='Hull and Malvaney',builder='C. H. Carroll',archw='National Register form: C. H. Carroll, contractor, 1909; Hull and Malvaney, architects, 1929',
brick='no',bcol='painted',stars='2',hours='?'),

N('jackson-zoo-livingston-park','Jackson Zoo and Monkey Island Castle','Jackson','ms','park','standing',32.31985,-90.22100,'area','open','walk','','1919–1939',
'The zoo began in 1919 and moved in 1921 into Livingston Park, a streetcar park opened in 1901. It still has features of the 1930s: '
'rustic buildings, stone walls, and a miniature castle built about 1939 on Monkey Island. The former elephant and rhinoceros houses '
'date from the same years. Park and zoo were made a Mississippi Landmark in 1993.',
look='The little castle of dark rough stone with round turrets and pointed pink roofs, as photographed in 2014, and the stonework of '
'the 1930s around the grounds. How close visitors can get to the castle today was not checked.',
accn='2918 West Capitol Street. Admission is charged. The zoo says it is open Tuesday to Sunday, weather permitting, with last '
'tickets at 2:45.',
links=[L('Jackson Zoo: plan your visit','https://www.thejacksonzoo.org/plan-your-visit'),L('Jackson Zoo: its history','https://www.thejacksonzoo.org/about'),MD(38615,'State inventory: Monkey Island Castle'),MD(13287,'State inventory: Jackson Zoological Park')],
brick='no',stars='3',hours='Tue–Sun 10–4, weather permitting'),

N('provine-chapel-mississippi-college','Provine Chapel','Clinton','ms','school','standing',32.33638,-90.32975,'exact','view','walk','','1859–1860',
'The chapel of Mississippi College, the old Clinton Baptist Church. The state inventory dates it to 1859 and the National Register '
'form to 1860. A tall belfry was taken down in about 1910. It was listed on the National Register in 2025.',
look='A red brick Greek temple front on a high basement, with six Corinthian columns reached by double stairs. Inside, survey '
'photographs show a gallery, slim columns and rows of old pews with doors.',
accn='Mississippi College campus, on the east side of the main quadrangle. Look from the walks; whether the inside is open was not '
'checked.',
links=[MD(11477,'State inventory record and photographs'),NR(11477)],
brick='yes',bcol='red',stars='3'),

N('st-marks-episcopal-raymond','St. Mark\'s Episcopal Church','Raymond','ms','worship','standing',32.26076,-90.42389,'exact','view','walk','','1854–1855',
'A wooden church begun in August 1854 and finished in May 1855, mixing Greek Revival and Gothic. It was used as a hospital after '
'the Battle of Raymond in 1863 and repaired after the war. In 1874 George E. Jackson, the first Black man made a deacon in the '
'Episcopal Church in Mississippi, was ordained here.',
look='A white clapboard front with a full pediment and toothed moulding, pointed Gothic windows along the sides and a fanlight over '
'the door. Inside, survey photographs of 2015 show dark pews, an altar rail and a hanging lamp chandelier.',
accn='205 West Main Street, near the courthouse. Look from the street; service times and visits were not checked.',
links=[MD(14175,'State inventory record and photographs'),NR(14175)],
brick='no',stars='3'),

N('raymond-water-tower','Raymond water tower','Raymond','ms','curio','standing',32.25965,-90.42270,'exact','view','walk','','1905',
'A water tower put up on the town square in 1905 and still standing there, a landmark of Raymond. It was made a Mississippi '
'Landmark in 2003.',
look='The old tank on its tall legs in the middle of the square, with the stores around it and the 1850s courthouse a short walk away.',
accn='Town Square, Raymond. Look from the public streets around it, and do not climb it.',
links=[MD(34965)],
brick='no',stars='2'),

N('raymond-illinois-central-depot','Raymond railroad depot','Raymond','ms','rail','standing',32.25870,-90.42187,'exact','view','walk','','c.1889',
'A wooden Illinois Central depot of about 1889, the only piece of the railroad left in Raymond. The survey calls its two-story plan '
'unusual among the state\'s remaining nineteenth-century depots.',
look='A two-story board-and-batten depot under a red roof with braced eaves, with a one-story gabled wing behind.',
accn='201 East Main Street. Privately used; look from the street.',
links=[MD(1550156321),NR(1550156321)],
brick='no',stars='2'),

N('terry-illinois-central-depot','Terry railroad depot','Terry','ms','rail','standing',32.09513,-90.29326,'exact','view','walk','','1927',
'A wooden depot rebuilt in 1927 after a tornado wrecked the one of about 1890, possibly reusing parts of it. In the 1960s it was cut '
'in two and moved to a park in Jackson; it came home to Terry in February 1996.',
look='A long one-story frame depot beside the tracks, with siding above and narrow upright boards below.',
accn='102 Railroad Avenue. Look from the street and stay off the active tracks. Opening times were not checked.',
links=[MD(14274),NR(14274)],
brick='no',stars='2'),

N('big-black-river-railroad-bridge','Big Black River Railroad Bridge','Edwards','ms','bridge','standing',32.34734,-90.70457,'site','view','drive','','1917',
'A concrete arch bridge of 1917, 465 feet long, carrying the railroad over the Big Black River on the line between Hinds and Warren '
'counties. The state\'s bridge survey calls it the larger of only two concrete open-spandrel arch bridges it knew of in Mississippi.',
look='Three open arches of 135 feet each with slim posts carrying the deck, and a shorter arch at each end.',
accn='An active railroad bridge: never walk on it or along the track. No public spot with a close view was confirmed.',
links=[W('Big Black River Railroad Bridge'),MD(11514),NR(11514)],
brick='no',stars='2'),

N('rh-henry-bridge-big-black','R. H. Henry Bridge','Edwards','ms','bridge','standing',32.34764,-90.69706,'exact','view','drive','','1929',
'The bridge of 1929 that carried U.S. Highway 80, the early coast-to-coast Dixie Overland route, across the Big Black River. The '
'National Register form (2005) calls it the only survivor of three such bridges built on the highway in this part of the state, and '
'one of the most intact in Mississippi.',
look='A single 170-foot steel through truss with an arched top, on concrete piers above the brown river.',
accn='On Old Highway 80 west of Edwards. The road map still shows a road over it, but whether it is open to vehicles was not checked. '
'Look before driving onto it.',
links=[MD(11515),NR(11515)],
brick='no',stars='2'),

N('southern-christian-institute-edwards','Southern Christian Institute campus','Edwards','ms','school','ruins',32.33528,-90.63405,'exact','ask','walk','','1882–1953',
'The Disciples of Christ chartered this school for Black students in 1875 and opened it in 1882 on a former plantation. It merged '
'into Tougaloo College in 1954. The campus was a training center in the civil rights years. In 2010 a preservation writer found the '
'old buildings empty with holes in their roofs. Satellite pictures of 2021 to 2025 show one large old building still standing, with '
'the bare footprints of others around it and a newer meeting hall behind.',
look='The two-story brick classroom building of 1926 with a gabled center bay. The National Register form of 2006 also lists a brick '
'bell tower of 1926; whether it and any other old building still stand was not confirmed.',
accn='18449 Old Highway 80 West. Private property. Ask the owners before going onto the campus, and do not enter the buildings.',
links=[NR(11530,'National Register form, Southern Christian Institute (PDF)'),MD(11530),L('Preservation in Mississippi on the campus (2010)','https://misspreservation.com/2010/12/01/abandoned-mississippi-southern-christian-institute/')],
brick='?',stars='3'),

N('aj-lewis-house-edwards','A. J. Lewis House','Edwards','ms','house','standing',32.33030,-90.60400,'site','view','walk','','c.1893–1894',
'A Queen Anne house put up about 1893 for Alonzo James Lewis, a merchant and landowner who rose to be for a time the richest man in '
'the county. It stands on the high point over the town square so that he could watch over his businesses.',
look='Two levels of deep verandas with arcades on the street sides, two-story bay windows, gables peering out in every direction and '
'tall chimneys. The form records stained glass lights in many of the upper sashes.',
accn='103 Magnolia Street, at Lewis Street. A private home; look from the street.',
links=[MD(11495),NR(11495)],
brick='no',stars='3'),

N('lebanon-presbyterian-church-learned','Lebanon Presbyterian Church','Learned','ms','worship','standing',32.14885,-90.52285,'exact','view','walk','','1854',
'A plain country church of 1854, built of heart pine by its own members, with a large cemetery behind it begun in 1836, where many '
'yellow fever dead lie. The National Register form (1999) says it had no electricity or water and no locks on its doors. It stands on '
'the old Utica to Raymond road, unused by traffic for more than sixty years when the form was written.',
look='A small front-gabled frame building with two matching doors side by side, the old road\'s wooded banks in front and great red '
'oaks around the church and graves.',
accn='Lebanon Presbyterian Church Road, off Highway 18 between Utica and Raymond. A church property; be respectful and ask before '
'going in.',
links=[MD(14156),NR(14156)],
brick='no',stars='3'),

N('bear-creek-methodist-church-utica','Bear Creek Methodist Church','Utica','ms','worship','standing',32.06060,-90.51815,'exact','view','drive','','1857',
'A Greek Revival country church of 1857 at Carmichael, with its burying ground.',
look='A white frame church with a red roof and a small steeple. Survey photographs of 2015 show boarded walls, painted box pews and a '
'ceiling with a painted diamond border.',
accn='At Carmichael on Highway 27 near Utica. Look from the road or grounds; service times and visits were not checked.',
links=[MD(14298,'State inventory record and photographs')],
brick='no',stars='3'),
]

PIN_NOTES={
'mississippi-river-basin-model':'On a stretch of the model\'s cracked concrete seen among pine woods on the aerial; the model spreads far around it.',
'jackson-city-hall-ms':'On the City Hall roof seen on the aerial, at the state inventory point.',
'manship-house-jackson':'On the house seen on the aerial at Fortification Street, at the state inventory point.',
'the-oaks-house-jackson':'On the yard and house under trees at the state inventory point on North Jefferson Street.',
'greenwood-cemetery-jackson':'On the cemetery drive, seen on the aerial among the graves.',
'old-central-fire-station-jackson':'On the building beside City Hall seen on the aerial, at the state inventory point.',
'gmo-passenger-depot-jackson':'On the red depot roof beside the tracks, seen on the aerial.',
'james-observatory-millsaps':'On the domed tower seen on the aerial beside the playing field.',
'ayer-hall-jackson-state':'On the long roof seen on the aerial at the state inventory point.',
'smith-robertson-school-jackson':'On the building seen on the aerial at Bloom Street, at the state inventory point.',
'jackson-zoo-livingston-park':'Within the zoo grounds seen on the aerial. The castle itself could not be picked out from above.',
'provine-chapel-mississippi-college':'On the chapel roof on the east side of the college quadrangle, seen on the aerial.',
'st-marks-episcopal-raymond':'On the church seen on the aerial on West Main Street, at the state inventory point.',
'raymond-water-tower':'On the tower seen on the aerial in the middle of the town square.',
'raymond-illinois-central-depot':'On the red-roofed depot seen on the aerial on East Main Street.',
'terry-illinois-central-depot':'On the depot beside the tracks seen on the aerial.',
'big-black-river-railroad-bridge':'On the bridge over the river, seen on the aerial.',
'rh-henry-bridge-big-black':'On the steel truss seen on the aerial.',
'southern-christian-institute-edwards':'On the large old building seen on satellite pictures of 2021 to 2025.',
'aj-lewis-house-edwards':'On the large house with many roof slopes seen on the aerial north of Lewis Street.',
'lebanon-presbyterian-church-learned':'On the church roof seen on the aerial north of the tree line.',
'bear-creek-methodist-church-utica':'On the church roofs seen on the aerial beside the road.',
}
