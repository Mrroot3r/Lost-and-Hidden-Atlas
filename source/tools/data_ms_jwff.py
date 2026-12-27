#!/usr/bin/env python3
# Jefferson County, Mississippi (Fayette, Church Hill, Lorman, Rodney, Union Church), batch ms_jwff, December 27, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), its
# National Register forms, Wikipedia, the MSGenWeb page on the Masonic lodge, Bridgemeister, Mississippi Free Press and Taking
# the Kids. Every pin was looked at on a 2025 aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
RODNEY=L('National Register form, Rodney Center Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/65.pdf')

BATCH={'key':'ms_jwff','label':'Mississippi: Jefferson County','added':'2026-12-27 15:03'}

PLACES=[
N('thomas-hinds-masonic-hall-fayette','Thomas Hinds Masonic Lodge Hall','Fayette','ms','lodge','standing',31.71141,-91.06044,'exact','view','walk','','c. 1854–1860',
'A tall brick hall that a county history page calls the oldest brick building still standing in Fayette. The lodge bought the lot in 1846 '
'and by 1854 was planning a two-story building. Presbyterians agreed to build the lower floor as their church, and the '
'Masons met upstairs. The church was first held there in February 1860. A quarrel over the lease went to the Mississippi Supreme Court, the '
'lodge won, and the Presbyterians left in June 1909. The lodge sold the building in 2004. The state inventory dates it to 1844, earlier '
'than the lodge history allows.',
look='A gable-front red brick building with bracketed eaves and tall windows, and pointed-arch windows on the lower floor along the side. '
'A state photograph shows a painted octagon design on a ceiling inside.',
accn='On Medgar Evers Boulevard near Main Street, Fayette. See it from the sidewalk; who owns it now and whether it can be entered were not '
'checked.',
links=[MD(15299),L('The lodge and the church (MSGenWeb)','https://msgw.org/jefferson/history/masonic.html')],
brick='yes',bcol='red',conf='mixed',stars='3'),

N('governor-charles-clark-house-fayette','Governor Charles Clark House','Fayette','ms','house','standing',31.71128,-91.05972,'exact','view','walk','','c. 1840',
'A Greek Revival house on a raised corner lot, called the most imposing residence in downtown Fayette. It became the home of Charles '
'Clark in 1842; he was governor of Mississippi from 1863 to 1865. It first had a two-story porch with Doric columns, which was replaced '
'with taller columns in a remodeling of about 1916.',
look='A white two-story frame house with a pediment over four tall fluted columns, a balcony across the second floor and brick chimneys. '
'The column capitals are missing in the Register form\'s account.',
accn='221 Medgar Evers Boulevard (formerly Poindexter Street), at Gilchrist Street, Fayette. A private house: look from the street.',
links=[MD(15303),NR(15303,'Hughes-Clark House')],
brick='some',bcol='red',stars='3'),

N('truly-colenberg-house-fayette','Truly-Colenberg House','Fayette','ms','house','standing',31.70977,-91.06063,'exact','view','walk','','c. 1902',
'A big Queen Anne house built for the family of Justice Jeff Truly. The exact year is not known; family memory puts it around 1902. It was '
'listed on the National Register in 2021, when the form called it vacant.',
look='A two-story frame house with an eight-sided corner tower under a pointed cap, a wraparound porch and a triple window in the front gable. '
'State photographs from August 2020 show it weathered, with a bare lawn and the old front steps.',
accn='93 Gilchrist Street, at Harrison Street, Fayette. Private property: look from the street and do not go onto the porch.',
links=[MD(2145909746),NR(2145909746,'Truly House')],
brick='some',bcol='red',stars='3'),

N('old-fayette-high-school-ruin','Old Fayette High School (ruin)','Fayette','ms','school','ruins',31.71112,-91.05690,'exact','view','walk','','1928',
'A two-story brick school built in 1928 as Fayette High School, later Jefferson County High School, and made a Mississippi Landmark in 2001. '
'Dated satellite pictures show its roof whole in December 2010, partly gone by January 2017, and only walls with vines on them by 2025. '
'What happened was not found in any source read.',
look='Roofless brick walls overgrown with vines, with a long low building beside them.',
accn='Off Academy Street, Fayette, among ball fields. Who owns the ground was not checked. Look from the street; do not go into the walls, '
'which may fall.',
links=[MD(15308),L('USDA aerial pictures (NAIP)','https://planetarycomputer.microsoft.com/dataset/naip')],
brick='?',stars='3'),

N('poplar-hill-school-museum','Poplar Hill School (museum)','Fayette','ms','school','standing',31.76398,-91.09380,'exact','open','drive','','c. 1923',
'A two-room wooden school for Black children, built about 1923 beside the Poplar Hill AME church, where classes had been held before. Two '
'teachers taught grades 1 through 8 and a wood stove heated it. It closed in 1957 when its pupils moved to a new school in Fayette, and '
'served as a meeting place afterwards. It was listed on the National Register in 2010 and has been restored as the Poplar Hill Museum of '
'African American Culture.',
look='A one-story frame building with a side-gable metal roof. State photographs from 2007 show old wooden benches and blackboards inside.',
accn='On Poplar Hill Road, off Highway 28 north of Fayette. A small museum; the Mississippi Free Press says to get in touch with its '
'organizers to see the inside. No opening hours were found.',
links=[MD(102168),NR(102168,'Poplar Hill School'),L('Mississippi Free Press: Poplar Hill School','https://www.mississippifreepress.org/a-century-of-rural-black-education-poplar-hill-school-preserves-legacy-for-future-generations/')],
brick='no',hours='?',stars='2'),

N('old-country-store-lorman','Old Country Store (Cohn Brothers Store)','Lorman','ms','shop','standing',31.82015,-91.05112,'exact','open','drive','','1875',
'A country store of 1875 that traded as Cohn Brothers and was later known as the Lorman Store. The general store has given way to a '
'restaurant with a Southern buffet known for its fried chicken, still in the old building.',
look='A long, weathered wooden building with a tall false front, a deep porch and a rusty metal roof, as state photographs from 1988 and '
'1992 show it. The state archives keep the Cohn Brothers business records.',
accn='18801 Highway 61, Lorman, near the Natchez Trace Parkway. A private restaurant: opening days and prices were not found on a page '
'from the business, so check before driving out.',
links=[MD(15321),L('Taking the Kids: the Old Country Store','https://takingthekids.com/built-in-1875-this-lorman-mississippi-country-store-serves-a-fried-chicken-buffet-and-the-owner-sings-while-you-eat/'),
L('Cohn Brothers mercantile records (state archives)','https://finding.mdah.ms.gov/manuscripts/z2170000')],
brick='no',hours='?',stars='3'),

N('rosswood-lorman','Rosswood','Lorman','ms','mansion','standing',31.81872,-91.01202,'exact','view','drive','','1857',
'A square Greek Revival plantation house built in 1857 for Dr. Walter Wade by David Shroder, the architect and builder of Windsor in the '
'next county, whose columns are now a famous ruin. Rosswood is the only surviving house documented as Shroder\'s work. He signed it above '
'the front door inside, and Wade\'s journal follows the construction. It was listed on the National Register in 1978.',
look='A two-story white frame house with a two-story portico of four tall columns, a bracketed cornice, a low hipped roof and four brick '
'chimneys. The cellar rooms with cooking fireplaces were probably the winter kitchen.',
accn='Off Highway 552 between Lorman and Red Lick. A private house, not known to be open: look from the road; it may not show well '
'through the trees.',
links=[MD(15324),NR(15324,'Rosswood'),W('Rosswood')],
brick='some',bcol='red',arch='David Shroder',archw='The National Register form: designed and built by David Shroder.',
stone="D. Shroder Builder '57",stonew='The state inventory record quotes the signature above the front door.',stars='3'),

N('hays-house-lorman','Hays House (Killingworth-Dunn House)','Lorman','ms','house','standing',31.81745,-91.05011,'exact','view','drive','','1858',
'A planter\'s cottage of 1858, a house form common on Mississippi farms and plantations before the Civil War. It was listed on the National '
'Register in 2009, with a pigeon house that the listing calls extraordinary.',
look='A story-and-a-half white frame house with a full front porch on square columns, one large gabled dormer in the middle of the roof and '
'a brick chimney with a corbelled cap at each end.',
accn='18800 Highway 61 South, Lorman. A private home set back among trees: look from the road only.',
links=[MD(15330),NR(15330,'Hays House')],
brick='some',bcol='red',stars='2'),

N('prospect-hill-plantation-lorman','Prospect Hill','Lorman','ms','mansion','standing',31.83826,-90.94961,'exact','ask','drive','','1854',
'Isaac Ross, who died in 1836, willed that the people he enslaved be freed if they would move to Liberia. His grandson fought the will for '
'years; in 1845 the house burned, a girl died, and about a dozen enslaved people suspected of setting the fire were lynched. The will was '
'upheld and about 300 people had sailed to Liberia by 1848. The grandson bought the land back and built this house in 1854. It stood empty '
'from 1968, lost roofing to Hurricane Katrina in 2005, and was bought by the Archaeological Conservancy in 2011.',
look='A raised two-story house with six fluted Doric columns across the front and boarding painted to look like stone. State photographs '
'from 2010 and 2011 show loose clapboards and broken panes. A 2025 aerial picture shows a light roof on it.',
accn='Near Red Lick, east of Lorman. Owned by the Archaeological Conservancy as a preserve, not a public park: ask the '
'Conservancy before visiting.',
links=[MD(15334),W('Prospect Hill Plantation'),L('The Archaeological Conservancy: Prospect Hill Preserve','https://www.archaeologicalconservancy.org/krumcke-presents-masters-thesis-on-prospect-hill-preserve/')],
brick='?',stars='3'),

N('wagners-store-church-hill','Wagner\'s Store','Church Hill','ms','shop','standing',31.71595,-91.23855,'exact','view','drive','','c. 1870–1875',
'A small frame country store at the Church Hill crossroads, across from Christ Church. The state calls it typical of the rural stores that '
'are becoming rare; one line of its record dates it to about 1870 and another to about 1875. It is a Mississippi Landmark (2002) and part '
'of the Church Hill historic district.',
look='A white clapboard store with green shutters, a porch and a stepped false front, under rusty metal roofing. State photographs from '
'February 2025 show old shelves still on the walls inside and loose boards on the floor.',
accn='On Highway 553 at the Church Hill crossroads. It stands closed by the road: look from the shoulder and do not go onto the porch.',
links=[MD(15278)],
brick='no',stars='3',apart='christ-church-church-hill: the church across the road'),

N('jefferson-chapel-ame-church-hill','Jefferson Chapel A.M.E. Church','Church Hill','ms','worship','standing',31.67930,-91.23434,'exact','view','drive','','1912',
'The church of a congregation formed in 1880 by people freed from slavery in the Church Hill plantation country. The present wooden building '
'went up between 1908 and 1912, and the first of its two cornerstones was laid on September 15, 1912. In 1975 the congregation faced it in '
'tan brick instead of tearing it down. It was listed on the National Register in 2019, with its cemetery.',
look='A Gothic church on a rise: a pointed-arch doorway with tracery, colored glass in pointed windows, and a white tower with a '
'pyramid roof. Inside, the form describes a vaulted bead-board ceiling and the old pews. The cemetery lies beside it.',
accn='291 Chapel Hill Road, off Highway 553. An active church property: look from Chapel Hill Road unless you are invited; service times '
'were not checked.',
links=[MD(2145903840),NR(2145903840,'Jefferson Chapel')],
brick='no',bcol='buff',stars='2'),

N('dobyns-bridge-school','Dobyns Bridge School','Church Hill','ms','school','standing',31.77935,-91.17016,'exact','view','drive','','',
'A one-room wooden schoolhouse on the Rodney Road. No source read gives its date or history. State photographs from April 2011 show it '
'empty, the door open and vines climbing the walls.',
look='A small clapboard building on concrete piers under a gable metal roof, with a door between two six-over-six windows. A 2025 aerial '
'picture still shows the roof.',
accn='South of Rodney Road. Who owns it was not checked: look from the road.',
links=[MD(2145889493)],
brick='no',bcol='none',stars='2'),

N('old-hill-place-suspension-bridge','Old Hill Place Suspension Bridge','Fayette','ms','bridge','ruins',31.66942,-91.18118,'site','view','walk','','c. 1920',
'A swinging suspension bridge built about 1920 by a local bridge builder for a one-lane county road over the South Fork of Coles Creek. It '
'was 350 feet long with a 250-foot middle span and a wooden deck 16 feet wide, one of a number Jefferson County paid for with bonds. It was '
'listed on the National Register in 1979. A bridge register recorded it as derelict in 2026.',
look='Cables hung from two concrete towers sheathed in iron, over a sandy creek in woods. Satellite pictures from 2010 to 2025 show the '
'towers and cables still across the water.',
accn='Hill Road, southeast of Church Hill. Whether the old road to it is public or open was not checked. Never walk '
'out on the bridge.',
links=[NR(15295,'Old Hill Place Bridge'),MD(15295),W('Old Hill Place Bridge'),L('Bridgemeister: Old Hill Place','https://www.bridgemeister.com/bridge.php?bid=137')],
brick='no',bcol='none',arch='Schuster and Jacob',archw='The National Register form names Schuster and Jacob as engineers (their patented cable anchoring); the builder was one of three local firms.',
stars='4',starsw='A derelict century-old swinging bridge in the woods'),

N('richland-church-hill','Richland','Church Hill','ms','house','standing',31.75196,-91.19877,'exact','view','drive','','c. 1850',
'A brick Greek Revival plantation house of about 1850, listed on the National Register in 1984 as one of the finest in rural Jefferson County. '
'It is called the only house in southwest Mississippi found with its porch cornice crested with acroteria, small carved leaf ornaments.',
look='A story-and-a-half house with three dormers, end chimneys in raised parapet gables, a porch on paneled square columns and a '
'front plastered and scored to look like stone. An old brick kitchen stands behind.',
accn='About 1.3 miles northwest of the Natchez Trace Parkway on Highway 553, down a private gravel drive. A private home: it may not show '
'from the highway.',
links=[MD(15280),NR(15280,'Richland')],
brick='some',bcol='red',stars='3'),

N('cedar-grove-church-hill','Cedar Grove','Church Hill','ms','house','standing',31.70954,-91.23863,'exact','view','drive','','c. 1830, c. 1855',
'A house that grew: a small one-story farmhouse of about 1830 is now the back of a two-and-a-half-story Greek Revival front added about 1855 '
'(the state record says 1835, remodeled about 1840). The children\'s writer Josephine Balfour Payne lived here from 1938 to 1972. It was '
'listed on the National Register in 1979.',
look='A two-story porch on fluted Doric columns under a paneled parapet, Palladian windows in the end gables and long porch windows.',
accn='West side of Highway 553 at Church Hill. A private home: look from the road; trees and a long drive may hide it.',
links=[MD(15276),NR(15276,'Cedar Grove Place')],
brick='?',stars='2'),

N('oak-grove-church-hill','Oak Grove','Church Hill','ms','house','standing',31.71294,-91.23842,'exact','view','drive','','c. 1830, c. 1855',
'A Federal house of about 1828 to 1830 that was enlarged in Greek Revival style about 1850 to 1855, for Jane Wood and her husband James '
'Payne on land the Wood family bought in 1812. Its kitchen, guest house, tenant house, school and barn are still recorded. It was listed on '
'the National Register in 1979.',
look='A two-tier porch on slender columns, a carved front door frame and two chimneys joined at the north end.',
accn='West side of Highway 553, next to Christ Church. A private home: look from the road only.',
links=[MD(15277),NR(15277,'Oak Grove')],
brick='some',bcol='red',stars='2'),

N('wyolah-church-hill','Wyolah','Church Hill','ms','house','standing',31.70209,-91.24719,'exact','view','drive','','c. 1860',
'A Greek Revival plantation house of about 1860 with a two-story porch, listed on the National Register in 1985. The state inventory also '
'records its outbuildings: a commissary, doctor\'s office, kitchen, carriage house, barn and two buildings that housed enslaved people.',
look='The front is stuccoed and scored to imitate stone, once tinted in shades of sandstone, with a double porch on box columns. A state '
'photograph of 1993 shows one of the old quarters, a weathered board cabin with a rusty roof.',
accn='About a mile southwest of Church Hill on a private gravel road. A private home: it may not show from any public road.',
links=[MD(15284),NR(15284,'Wyolah')],
brick='?',stars='2'),

N('mount-zion-baptist-church-rodney','Mount Zion Baptist Church No. 1, Rodney','Lorman','ms','worship','standing',31.86119,-91.20119,'exact','view','drive','','1851',
'A frame church mixing Greek Revival and Gothic. It was built in 1851 by one account, about 1850 by the district\'s National Register form and '
'about 1870 by the state record. Its congregation was at first white and became mostly Black as white residents left the river town. It was '
'made a Mississippi Landmark in 2002. It stands abandoned, with water lines and rotted floors from floods.',
look='A small white gable-front church with a heavy toothed cornice, pointed-arch doorway and windows, and a domed eight-sided belfry. A '
'2025 aerial picture shows its roof among the trees.',
accn='Down a dirt track off Commerce Street, Rodney. Private and unsafe: look from the road and do not go in. The town floods; go only when '
'the river is down.',
links=[MD(15354),RODNEY,W('Rodney, Mississippi')],
brick='no',conf='mixed',stars='3',apart='rodney-ms: the ghost town as a whole; this is one of its churches'),

N('alston-grocery-store-rodney','Alston\'s Grocery, Rodney','Lorman','ms','shop','standing',31.86141,-91.19966,'exact','view','drive','','c. 1840',
'A wooden store of about 1840 at the old corner of Commerce Street and Rodney Road, one of the last two pieces of the river town\'s main street when it was surveyed in 1980. '
'Rodney had dozens of stores before the river moved away.',
look='A one-story gable-front building with a shed porch, its boards bare and gray in state photographs from August 2020. A 2025 aerial '
'picture shows it standing.',
accn='At Commerce Street, Rodney. Private and empty: look from the road. The town floods; go only when the river is down.',
links=[MD(15348),RODNEY,W('Rodney, Mississippi')],
brick='no',stars='2',apart='rodney-ms: the ghost town as a whole; this is one of its stores'),

N('galatia-methodist-church-union-church','Galatia Methodist Church','Union Church','ms','worship','standing',31.68137,-90.78299,'exact','view','drive','','1859',
'A white wooden Methodist church of 1859 near the village of Union Church. The village\'s Methodists had first worshipped with the '
'Presbyterians, whose church of 1852 is nearby.',
look='A plain gable-front frame church with two front doors, round-headed windows down the side and brick piers under it, in state '
'photographs from 1997. A 2025 aerial picture shows it standing.',
accn='On Highway 550 at Union Church. Look from the road; whether it still holds services was not checked.',
links=[MD(15366),L('National Register form, Union Church Presbyterian Church (PDF)','https://www.apps.mdah.ms.gov/nom/prop/15365.pdf')],
brick='some',bcol='red',stars='2'),
]

AER='Placed on the building on a 2025 USDA aerial picture, starting from the state inventory point.'
PIN_NOTES={
 'thomas-hinds-masonic-hall-fayette':'On the brick building at the state inventory point; the historical marker in front agrees. The part of the roof that is the hall was judged from the aerial.',
 'governor-charles-clark-house-fayette':AER,
 'truly-colenberg-house-fayette':AER+' The corner tower shows.',
 'old-fayette-high-school-ruin':'On the roofless walls, plain on the 2025 aerial.',
 'poplar-hill-school-museum':AER,
 'old-country-store-lorman':AER,
 'rosswood-lorman':'On the roof of the house on a 2025 aerial, about 20 m south of the state inventory point.',
 'hays-house-lorman':AER,
 'prospect-hill-plantation-lorman':AER,
 'wagners-store-church-hill':'On the store roof on a 2025 aerial, about 55 m east of the state inventory point.',
 'jefferson-chapel-ame-church-hill':AER,
 'dobyns-bridge-school':'On the roof on a 2025 aerial, about 30 m west of the state inventory point.',
 'old-hill-place-suspension-bridge':'On the middle of the creek crossing, where towers and cables show on a 2025 aerial. The way in was not checked.',
 'richland-church-hill':'On the house on a 2025 aerial, about 40 m west of the state inventory point.',
 'cedar-grove-church-hill':AER,
 'oak-grove-church-hill':AER,
 'wyolah-church-hill':AER,
 'mount-zion-baptist-church-rodney':AER,
 'alston-grocery-store-rodney':AER,
 'galatia-methodist-church-union-church':AER,
}
