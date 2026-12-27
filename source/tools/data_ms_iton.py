#!/usr/bin/env python3
# Yazoo County, Mississippi (Yazoo City), batch ms_iton, December 27, 2026. Sources: the Mississippi Department of
# Archives and History's historic resources inventory (record pages and survey photographs), its National Register forms
# for the Yazoo City Town Center Historic District and the Oakes House, the Historical Marker Database, and Visit Yazoo
# County's pages. Every pin was looked at on a USDA aerial of July 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
DIST=L('National Register form, Yazoo City Town Center Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/92.pdf')
def HM(n,t='Historical marker (Historical Marker Database)'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def VY(s,t): return L(t,'https://visityazoo.org/%s/'%s)

BATCH={'key':'ms_iton','label':'Mississippi: Yazoo County','added':'2026-12-27 03:31'}

PLACES=[
N('downtown-yazoo-city','Downtown Yazoo City historic district','Yazoo City','ms','town','standing',32.84605,-90.41432,'site','public','walk','','1904–1905',
'A fire on May 25, 1904 destroyed 324 buildings, including nearly every business in town. Main Street was rebuilt within about '
'a year, from drawings by the local architects A. N. Robelot and R. L. Moroney, so most of the storefronts are the same age. '
'A local legend blames the fire on the Witch of Yazoo.',
look='Rows of two-story brick storefronts along Main Street with corbelled cornices, hood molds over the upper windows and '
'cast-iron columns at street level, in Italianate, Gothic and Renaissance styles. Look for the two marble-fronted bank '
'buildings and the bank corner at 302 South Main.',
accn='See it from the public sidewalks, with street parking. The buildings are businesses and private property.',
links=[DIST,VY('yazoo-county-10-cant-miss-spots','Visit Yazoo County: places to see')],
brick='some',bcol='mixed',stars='3'),

N('yazoo-county-courthouse','Yazoo County Courthouse','Yazoo City','ms','gov','standing',32.84700,-90.41218,'exact','view','walk','','1871–1872',
'The courthouse finished in 1872, replacing the 1850 courthouse that Union soldiers burned in 1864. A historical marker '
'names Charles Oates as its designer. The architect C. H. Lindsley renovated it in 1931.',
look='Three stories of white stuccoed brick with a columned center bay, round-arched windows and an octagonal clock cupola '
'under a red and white dome. A small stone beside the front door names the builder and the year 1872.',
accn='209 East Broadway. A working county building: look from the street, or go in on county business.',
links=[MD(31145),HM(314794),DIST],
arch='Charles Oates',archw='The historical marker: designed by Charles Oates; renovated in 1931 by C. H. Lindsley.',
brick='no',bcol='maybe',stars='4'),

N('yazoo-city-city-hall','Yazoo City City Hall','Yazoo City','ms','gov','standing',32.84576,-90.41344,'exact','view','walk','','1906',
'City hall and fire station, built in 1906 after the fire. The architect was R. H. Hunt, who designed many public '
'buildings, schools and churches in Mississippi.',
look='Two stories of brick with a pedimented center, tall multi-pane windows and a bell tower at one corner.',
accn='200 South Washington Street. A working city building: look from the street.',
links=[MD(31068),DIST],
arch='R. H. Hunt',archw='The state inventory record names R. H. Hunt.',
brick='?',stars='3'),

N('yazoo-city-main-street-school','Main Street School (Triangle Cultural Center)','Yazoo City','ms','school','standing',32.84972,-90.41189,'exact','open','walk','','1904–1905',
'The Yazoo City public school, built in 1904 and 1905 to a design by R. H. Hunt and used until the late 1970s. It is now '
'the Triangle Cultural Center, with the Sam Olden Historical Museum upstairs: the Civil War, the 1904 fire and the 1927 flood.',
look='A two-story brick school under a hip roof with a very large portico of Ionic columns on the Main Street side.',
accn='332 North Main Street. The museum is free. Visit Yazoo County gives weekday mornings and other times by appointment.',
links=[MD(31025),VY('triangle-cultural-center','Visit Yazoo County: Triangle Cultural Center'),VY('what-to-do/museums','Visit Yazoo County: museums')],
arch='R. H. Hunt',archw='The state inventory record: designed by architect R. H. Hunt.',
hours='Museum: weekdays 9 a.m. to noon, other times by appointment',brick='?',stars='3'),

N('first-methodist-church-yazoo-city','First United Methodist Church','Yazoo City','ms','worship','standing',32.84789,-90.41215,'exact','view','walk','','1905–1906',
'Built to replace the church burned in the 1904 fire, to a design by Badgley & Nicklas of Cleveland, Ohio. The state '
'inventory dates it 1905–06; the 1978 National Register form says 1919.',
look='A brick Gothic Revival church with many gables and two square towers with battlemented tops. The state inventory says it '
'is very like the old Methodist church in Winchester, Illinois, by the same firm.',
accn='On North Washington Street. A church in use: look from the street. Service times were not checked.',
links=[MD(31091),DIST],
arch='Badgley & Nicklas',archw='The state inventory record names Badgley & Nicklas of Cleveland.',
brick='?',stars='3'),

N('first-presbyterian-church-yazoo-city','First Presbyterian Church','Yazoo City','ms','worship','standing',32.84860,-90.41179,'exact','view','walk','','1905–1906',
'Built in 1905 and 1906 in place of the church burned in the 1904 fire, to a design by Diboll & Owen of New Orleans. A '
'tornado took the spire off the tower in 1933.',
look='A Gothic church with a square tower set diagonally at the corner. Inside, according to the state inventory, the seats '
'are theatre seats in curving rows on a diagonal, not pews.',
accn='On North Washington Street. A church in use: look from the street. Service times were not checked.',
links=[MD(31093),DIST],
arch='Diboll & Owen',archw='The state inventory record names Diboll & Owen of New Orleans.',
brick='?',stars='3'),

N('st-marys-catholic-church-yazoo-city','St. Mary’s Catholic Church','Yazoo City','ms','worship','standing',32.84788,-90.41300,'exact','view','walk','','1905–1907',
'The Catholic church rebuilt after the 1904 fire. The state inventory dates it 1905–07; the 1978 National Register form '
'gives 1940.',
look='A brick Romanesque church; the National Register form describes two towers.',
accn='200 North Main Street. A church in use: look from the street. Service times were not checked.',
links=[MD(31032),DIST],
brick='?',stars='3'),

N('bethel-ame-church-yazoo-city','Bethel A.M.E. Church','Yazoo City','ms','worship','standing',32.84514,-90.41251,'exact','view','walk','','1891',
'The home of the oldest African American congregation in Yazoo City, organized in 1868. The historical marker says the '
'church was designed by J. S. King and is one of the earliest brick churches built by African Americans in Mississippi. '
'The state inventory says it has been substantially altered but keeps its tower.',
look='A small red brick church with a central Romanesque tower, round-arched openings and a tall pointed spire.',
accn='214 South Monroe Street. A church in use: look from the street.',
links=[MD(31082),HM(77232),DIST],
arch='J. S. King',archw='The historical marker: designed by J.S. King.',
brick='yes',bcol='red',stars='3'),

N('trinity-episcopal-church-yazoo-city','Trinity Episcopal Church','Yazoo City','ms','worship','standing',32.84982,-90.41248,'exact','view','walk','','1941',
'A Gothic Revival church of 1941.',
look='A low brick sanctuary with a steep gabled roof, joined by an arcade to the memorial hall and parish house.',
accn='323 North Main Street. A church in use: look from the street. Service times were not checked.',
links=[MD(31026),DIST],
brick='?',stars='2'),

N('yazoo-city-elks-lodge','Elks Lodge','Yazoo City','ms','lodge','standing',32.84670,-90.41295,'exact','view','walk','','1905',
'The hall of Yazoo City Elks Lodge No. 473, built in 1905. The lodge was organized in 1899.',
look='Two stories of brick in the Neoclassical style: a rusticated ground floor, Ionic pilasters and pedimented windows above, '
'and a heavy cornice with small brackets.',
accn='118 East Broadway. Look from the street.',
links=[MD(31183),DIST],
brick='?',stars='3'),

N('hotel-lamar-yazoo-city','Hotel Lamar','Yazoo City','ms','hotel','standing',32.84679,-90.41370,'exact','view','walk','','1924–1925',
'A hotel designed by the Jackson architect C. H. Lindsley. It is the tallest building downtown.',
look='Four stories of brick laid in Flemish bond, in the Colonial Revival style, with a stone band and a brick parapet.',
accn='On South Main Street. Look from the sidewalk.',
links=[MD(31036),DIST],
arch='C. H. Lindsley',archw='The state inventory record: designed by architect C.H. Lindsley of Jackson.',
brick='?',stars='2'),

N('delta-bank-building-yazoo-city','Delta Bank & Trust Building','Yazoo City','ms','bank','standing',32.84607,-90.41414,'exact','view','walk','','1904',
'A bank front of 1904, put up as Main Street was rebuilt after the fire.',
look='A stone front in the shape of a triumphal arch: one giant round arch under a pediment with small blocks along its edges. '
'The doorway inside the arch has been reworked.',
accn='205 South Main Street. Look from the sidewalk.',
links=[MD(31040),DIST],
brick='no',bcol='none',stars='3'),

N('old-bank-of-yazoo-city','Old Bank of Yazoo City building','Yazoo City','ms','bank','standing',32.84509,-90.41524,'exact','view','walk','','1904',
'The former home of the Bank of Yazoo City, a bank formed in 1876.',
look='A one-story Beaux Arts bank with round-arched bays set with marble and a pedimented door on a cut-off corner.',
accn='302 South Main Street. Look from the sidewalk.',
links=[MD(31010),DIST,HM(77224,'Historical marker about the bank (Historical Marker Database)')],
brick='?',stars='2'),

N('oakes-house-yazoo-city','Oakes House','Yazoo City','ms','house','standing',32.84394,-90.41370,'exact','view','walk','','1866–1910',
'The house of the Oakes family. John and Mary Oakes, free Black people who had moved to Yazoo City by the 1850s, bought the '
'lot in 1866, and the house grew in stages to 1910. Their son A. J. Oakes was a school principal, founded Oakes Academy and '
'ran a lumber yard. The family home is now a cultural center.',
look='A tall white frame house with a two-story porch curving round the corner, an eight-sided tower with a steep roof and '
'a dormer over the front.',
accn='312 South Monroe Street. Visit Yazoo County says the inside is closed for renovation, so view it from the street; '
'the Yazoo County Fair & Civic League arranges visits.',
links=[MD(31230),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/31230.pdf'),HM(77230),
VY('oakes-african-american-cultural-center','Visit Yazoo County: Oakes African-American Cultural Center')],
brick='some',bcol='red',stars='3'),

N('pugh-blundell-house','Pugh-Blundell House','Yazoo City','ms','house','standing',32.84805,-90.40930,'exact','view','walk','','c.1830–1840',
'A raised Greek Revival cottage, one of the houses that survived the 1904 fire. The state inventory gives 1830 in one place '
'and about 1840 in another.',
look='A one-story house raised high, with steps up to a long porch, unusual square columns set in front of the porch floor '
'and two front doors.',
accn='333 East Powell Street. A private house: look from the street.',
links=[MD(31194),DIST],
brick='no',bcol='none',stars='3'),

N('wilson-gilruth-house','Wilson-Gilruth House','Yazoo City','ms','house','standing',32.84671,-90.41036,'exact','view','walk','','1844',
'A large Greek Revival house dated 1844 by the state inventory.',
look='Two-story porches across the front, brackets under the eaves, and what the state inventory calls curious Gothic-like '
'icicle trim hanging from the porches.',
accn='326 East Madison Street. A private house: look from the street.',
links=[MD(31139),DIST],
brick='?',stars='3'),

N('queen-anne-house-537-east-broadway','Queen Anne house at 537 East Broadway','Yazoo City','ms','house','standing',32.84530,-90.40823,'exact','view','walk','','1886',
'A brick Queen Anne house of 1886 in the old residential end of the town center.',
look='A story and a half of brick with a gable thrust forward, arched leaded-glass lights over the front windows and a '
'cast-iron cupola.',
accn='537 East Broadway. A private house: look from the street.',
links=[DIST],
brick='?',stars='2'),

N('glenwood-cemetery-witch-grave','Glenwood Cemetery and the Witch’s Grave','Yazoo City','ms','burial','standing',32.8509,-90.4015,'area','public','walk','','1856 or earlier',
'The town cemetery, in use by 1856, with a mass Confederate grave. A plot ringed with heavy chain is known as the Witch’s '
'Grave: the legend says she swore to come back and burn the town, and on the day after the 1904 fire the chains were found '
'broken. Willie Morris, who made the story famous in Good Old Boy (1971), is buried 13 steps south of it.',
look='The chain-ringed plot in the old part of the cemetery, with a later stone that tells the legend, and old monuments under '
'large trees. Visit Yazoo County says the grave’s first stone, lettered T. W., is long gone.',
accn='A public city cemetery. Visit Yazoo County has a brochure with a map to the grave, and tours. Opening hours were not '
'checked: go in daylight. The pin marks the cemetery, not the grave.',
links=[VY('witch-of-yazoo','Visit Yazoo County: the Witch of Yazoo'),L('Mississippi Delta Top 40: Glenwood Cemetery','https://msdeltatop40.com/glenwood-cemetery')],
brick='?',stars='3'),
]

PIN_NOTES={
'downtown-yazoo-city':'The pin is on South Main Street, in the middle of the rebuilt business blocks.',
'yazoo-county-courthouse':'State inventory position, checked on the building on a July 2025 aerial.',
'yazoo-city-city-hall':'State inventory position, checked on the building on a July 2025 aerial.',
'yazoo-city-main-street-school':'State inventory position, checked on the building on a July 2025 aerial.',
'first-methodist-church-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'first-presbyterian-church-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'st-marys-catholic-church-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'bethel-ame-church-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'trinity-episcopal-church-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'yazoo-city-elks-lodge':'State inventory position, moved a few metres onto the building seen on a July 2025 aerial.',
'hotel-lamar-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'delta-bank-building-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'old-bank-of-yazoo-city':'State inventory position, moved about 10 m onto the building seen on a July 2025 aerial.',
'oakes-house-yazoo-city':'State inventory position, checked on the building on a July 2025 aerial.',
'pugh-blundell-house':'State inventory position, moved a few metres onto the roof seen on a July 2025 aerial.',
'wilson-gilruth-house':'State inventory position, moved about 10 m onto the roof seen on a July 2025 aerial.',
'queen-anne-house-537-east-broadway':'State inventory position, on the house seen on a July 2025 aerial.',
'glenwood-cemetery-witch-grave':'The pin marks the cemetery, not the grave; signs in the cemetery point to the Witch’s Grave.',
}
