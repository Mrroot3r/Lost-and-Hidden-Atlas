#!/usr/bin/env python3
# Jackson County, Mississippi (Ocean Springs, Pascagoula, Moss Point, Gautier, Escatawpa, Hurley and Wade), batch
# ms_cxol, December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources
# inventory (record pages and survey photographs), its 2023 public notice about the Old Wade School, the Mississippi
# Gulf Coast National Heritage Area's pages, Wikipedia, the Historical Marker Database and St. John's parish site.
# Every pin was looked at on a USDA aerial picture of July 2025.
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HA(p,t): return L(t,'https://msgulfcoastheritage.ms.gov/'+p)

BATCH={'key':'ms_cxol','label':'Mississippi: Jackson County','added':'2026-12-27 10:04'}

PLACES=[
N('charnley-norwood-house','Charnley-Norwood House','Ocean Springs','ms','house','standing',30.39549,-88.80896,'exact','open','walk','','1890–1897',
'A long, low seaside cottage that the Chicago architect Louis Sullivan designed in 1890 for his friends James and Helen '
'Charnley. Frank Lloyd Wright was then a young draftsman in his office, and how much he had to do with it is disputed. It '
'burned in 1897 and the new owners, the Norwoods, rebuilt it at once to nearly the same design. Hurricane Katrina badly '
'damaged it in 2005; the state bought it and finished restoring it in 2013.',
look='A one-story shingled house under broad hipped roofs, with a deep porch across the front on shingled columns, bands '
'of windows, some with diamond leading, and bay corners. Inside is rare curly longleaf pine put in after the fire.',
accn='509 East Beach Drive (the state inventory calls it Shearwater Drive). Owned by the state. Admission and tours are '
'free; self-guided visits Monday to Friday, and a guided tour by appointment. Sullivan’s own cottage next door was '
'destroyed by Katrina.',
links=[HA('historic/historic-homes/charnley-norwood-house/','Mississippi Gulf Coast National Heritage Area: Charnley-Norwood House'),
L('Wikipedia: Charnley–Norwood House','https://en.wikipedia.org/wiki/Charnley%E2%80%93Norwood_House'),MD(14940)],
arch='Louis Sullivan',archw='The heritage area page and Wikipedia; Wright’s part in the design is disputed.',
hours='Mon–Fri 9 a.m.–3 p.m. self-guided; guided tour at 3 by appointment',brick='no',stars='4'),

N('salem-camp-meeting-ground-hurley','Salem Methodist Campground','Hurley','ms','worship','standing',30.73298,-88.60637,'exact','view','drive','','1842',
'A camp meeting begun in 1826 and moved to this ground in 1842. It has met every October since, except in 1863 and 1864, '
'and a state marker calls it the oldest regularly held Methodist camp meeting in Mississippi.',
look='An open-sided tabernacle, a long metal roof on timber posts, stands in a field between two long rows of plain '
'cabins built wall to wall, the campers’ “tents”. How old the present buildings are was not checked.',
accn='Salem Campground Road, north of Hurley. Church ground: see it from the road, and ask before walking among the '
'cabins. The meeting is each October.',
links=[L('Historical marker (Historical Marker Database)','https://www.hmdb.org/m.asp?m=25821'),MD(14666)],
brick='no',bcol='none',stars='4'),

N('finnish-lutheran-church-kreole','Kreole Finnish Lutheran Church','Moss Point','ms','worship','standing',30.39858,-88.49014,'exact','view','drive','cemeteries','1907',
'A colony of Finns came to this corner of the county in 1900 to work in lumber. Gideon Laine gave the land, Herman Ritari '
'designed the church and the congregation built it in 1907 with about $50 of materials. Finnish pastors came twice a year, '
'and English services did not begin until 1959. It closed in 1995.',
look='A small white clapboard chapel with a cross in the gable, a pair of panelled doors at the top of a few steps, and '
'board shutters on its windows. The community’s cemetery lies right beside it.',
accn='7200 Bayou Cumbest Road, in the Kreole neighborhood toward Escatawpa. See it from the road; the cemetery is next to '
'the church. Ownership was not checked.',
links=[MD(2145888392),L('Preservation in Mississippi: Cruising around Kreole (2014)','https://misspreservation.com/2014/02/13/cruising-aroud-kreole/')],
arch='Herman Ritari',archw='The state inventory record.',brick='no',bcol='none',stars='3'),

N('granly-danish-church','Granly Danish church and cemetery','Hurley','ms','worship','standing',30.69798,-88.51545,'exact','view','drive','cemeteries','1936',
'Danish immigrants settled here and in 1936 built this house as their church and community center. It was in regular use '
'until the congregation was dissolved in 1966. A historical foundation formed in 1984 bought the building, the cemetery '
'and five acres.',
look='A white clapboard meeting house with a hipped roof, exposed rafter ends and a row of six-over-six windows, under big '
'oaks. The Danish cemetery, with about 50 burials, is about 300 feet to the west.',
accn='5611 Mulberry Road, about two miles north of Hurley. Owned by the Granly Historical Foundation: see it from the road '
'unless there is an event.',
links=[MD(102199)],
brick='no',bcol='none',stars='2'),

N('old-wade-school','Old Wade School','Hurley','ms','school','standing',30.64312,-88.55794,'exact','view','drive','','1926',
'Built in 1926 to take in several one-room country schools, to a plan by the Gulfport architects Shaw and Woleben. It '
'is thought to have become a teacher’s home after 1959, was a community center from 1984 to 2001, and has stood empty since. In August 2023 '
'the state gave public notice that it was being considered for demolition. A USDA aerial picture of July 2025 shows it '
'still standing with its roof on.',
look='A long one-story frame school, H-shaped, with a gabled wing at each end and a porch on square paired columns on '
'block pedestals in the middle. Tall nine-over-nine windows.',
accn='3030 Highway 614, in the Wade community. A vacant building: look from the roadside and do not go in. Owner not '
'checked. It may be gone if you go.',
links=[MD(2145893043),L('State public notice of possible demolition (2023)','https://www.mdah.ms.gov/sites/default/files/2023-09/Old%20Wade%20School%20Public%20Notice.pdf')],
arch='Shaw & Woleben',builder='Lewis Dickens',archw='The state inventory record: built by contract from a plan by Shaw and Woleben.',
brick='no',bcol='none',stars='3'),

N('st-johns-episcopal-church-ocean-springs','St. John’s Episcopal Church','Ocean Springs','ms','worship','standing',30.41219,-88.83144,'exact','open','walk','','1892',
'A frame church of 1892. The Reverend Nelson Ayers drew the plans from a design by the New York architect Manly N. Cutter '
'for a church on Long Island, printed in a church magazine the year before.',
look='Steep Gothic roofs with side gables, flared buttresses covered in shingles, pointed stained glass windows all round '
'and a rose window, with a small spire over the roof. A parish house with an eight-sided turret is joined to it.',
accn='At the corner of Porter and Rayburn avenues. An active parish: the outside is in view from the street.',
links=[MD(14903),L('St. John’s Episcopal Church','https://stjohnsoceansprings.dioms.org/')],
arch='Manly N. Cutter; Nelson Ayers',archw='The state inventory record: Ayers prepared the plans from Cutter’s published design.',
hours='Sunday services 7:30, 9 and 11:15 a.m.',brick='no',stars='3'),

N('carter-callaway-steamboat-house','Steamboat House (Carter-Callaway House)','Ocean Springs','ms','house','standing',30.41478,-88.82405,'exact','view','walk','','1906–1907',
'Built in 1906 and 1907 for Wilson Louis Carter, a Black chef who is said to have worked for the Louisville and Nashville '
'Railroad and a Gulfport hotel. Delia Calloway bought it in 1948, and her family still had it in 2009.',
look='A two-story house shaped a little like a boat: a pointed “bow” at one end, a rounded “stern” at the other, and two '
'porches one above the other with turned posts and spindlework. Fish-scale shingles.',
accn='916 State Street. A private house: see it from the street.',
links=[MD(14943)],
brick='some',bcol='red',stars='3'),

N('bellevue-longfellow-house','Bellevue (the Longfellow House)','Pascagoula','ms','house','standing',30.34327,-88.52810,'exact','view','walk','','c. 1850',
'A raised cottage facing the Gulf, built about 1850 for Daniel Smith Graham of New Orleans, whom Wikipedia calls a slave '
'trader. It was later a girls’ school, a private house and, from the 1940s to the 1970s, a resort run for guests of '
'Ingalls Shipbuilding. A story that the poet Longfellow stayed here has little to back it. It was restored in the 1990s, '
'and damaged by Hurricane Katrina.',
look='A one-and-a-half-story Greek Revival house lifted high on masonry, with a porch across the whole front on eight '
'columns, three dormers, tall windows with working shutters and a chimney at each end.',
accn='3401 Beach Boulevard. A private house: see it from the road along the beach.',
links=[L('Wikipedia: Bellevue (Pascagoula, Mississippi)','https://en.wikipedia.org/wiki/Bellevue_(Pascagoula,_Mississippi)'),MD(15042),
L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/15042.pdf')],
brick='no',stars='3'),

N('odd-fellows-hall-pascagoula','Odd Fellows Hall','Pascagoula','ms','shop','standing',30.36813,-88.55739,'exact','view','walk','','1907',
'A two-story business block of 1907 with a lodge hall upstairs, which the Odd Fellows bought in 1930. The state survey '
'calls it an early use of hollow concrete block in Mississippi and one of only two business buildings downtown older than '
'1921.',
look='Concrete block cast to look like rough-cut stone, with blocks stacked as quoins at the corners, a cornice with a '
'round finial at each end, and an egg-and-dart band between the floors. The shop front below was redone in mid-century.',
accn='703 to 707 Krebs Avenue. See it from the sidewalk; interior not checked.',
links=[MD(15101),L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/15101.pdf')],
brick='no',bcol='buff',stars='2'),

N('old-pascagoula-high-school','Old Pascagoula High School','Pascagoula','ms','school','standing',30.36240,-88.55643,'exact','view','walk','','1937–1939',
'Begun in December 1937 and opened in January 1939, to a design by Smith and Olschner of Gulfport. It was a public school '
'until 1997 and was then turned into apartments.',
look='A long brick Art Moderne school with flat roofs and level lines, a rounded entrance under a flat metal canopy, '
'round porthole windows and windows that turn the corners.',
accn='2903 Pascagoula Street. Apartments now: see it from the street.',
links=[MD(35182)],
arch='Smith & Olschner',builder='Newton & Schmoll',archw='The state inventory record.',brick='yes',bcol='red',stars='2'),

N('a-f-dantzler-house','A. F. Dantzler House','Moss Point','ms','house','standing',30.41333,-88.55816,'exact','view','walk','','1906',
'The house of Alfred F. Dantzler, one of five sons in the family whose lumber company shaped Moss Point. Alterations in '
'1915 were by the New Orleans architect William Drago, who may also have designed the house.',
look='A rambling Queen Anne house with an eight-sided tower dormer under a pointed roof, a porch that starts in an '
'eight-sided pavilion, wraps round the side and ends in a carriage porch, spindle friezes and layered shingles.',
accn='5005 Griffin Street. A private house: see it from the street. Trees screen part of it.',
links=[MD(14673),L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/14673.pdf')],
brick='no',stars='3'),

N('l-n-dantzler-jr-house','L. N. Dantzler Jr. House','Moss Point','ms','house','standing',30.41358,-88.55706,'exact','view','walk','','1898–1900',
'A Queen Anne house built from a plan by George Barber, who sold designs by mail, for Lorenzo N. Dantzler Jr., a senior '
'man in the family lumber company. The state survey gives 1898 to 1899 for building it, and elsewhere says 1900.',
look='Two and a half stories with stacked porches that wrap the front and side on turned posts, a little corner tower '
'with a cone roof, gables full of shingles and hanging ornaments.',
accn='3206 Dantzler Street. A private house: see it from the street.',
links=[MD(14685)],
arch='George Franklin Barber',archw='The state inventory record: "a George Barber plan".',brick='some',bcol='red',stars='3'),

N('dantzler-memorial-methodist-church','Dantzler Memorial Methodist Church','Moss Point','ms','worship','standing',30.41285,-88.54905,'exact','view','walk','','1914',
'The L. N. Dantzler Lumber Company gave $15,000 and all the lumber for “a modern brick church” in memory of Sarah Eran '
'Dantzler, the mother of its main stockholders. William Drago of New Orleans designed it.',
look='A red brick temple front with tall white Ionic columns, a wreath in the gable, double doors under little '
'pediments and large arched windows at the sides. The state survey notes stained glass.',
accn='4912 Weems Street. See it from the street; service times and the present congregation were not checked.',
links=[MD(14681)],
arch='William Drago',archw='The state inventory record.',
stone='M E CHURCH SOUTH',stonew='A state survey photograph of 2009 shows the lettering over the columns.',
brick='yes',bcol='red',stars='3'),

N('old-place-gautier','The Old Place (Fernando Gautier House)','Gautier','ms','house','standing',30.38192,-88.61064,'exact','view','drive','','c. 1867',
'Fernando Gautier built it about 1867, soon after he moved here and set up a sawmill, of heart pine from that mill. The '
'state survey calls it the oldest building still standing in Gautier.',
look='A one-story white cottage facing the Pascagoula River, with a porch on square columns running round all four sides '
'under one hipped roof, French doors and louvered shutters.',
accn='2800 Oak Street. A private house among thick trees: whether it shows from the road was not checked.',
links=[MD(14646)],
brick='no',stars='2'),

N('gautier-colored-school','Old Gautier Colored School','Gautier','ms','school','standing',30.38860,-88.62421,'exact','view','walk','','c. 1924',
'A one-room school for Black children. The community raised $500 and built it with its own labor, and the county added '
'$200 and the land. Pupils went here until 1946; it was later a community center and polling place. It is the only school '
'for Black pupils from the segregation years still standing in Gautier.',
look='A low frame schoolhouse with a metal hipped roof, open rafter ends, pairs of nine-over-nine windows and a front '
'porch with benches built into its half walls.',
accn='902 De La Pointe Drive. See it from the street; Interior not checked.',
links=[MD(14662)],
brick='no',stars='2'),

N('l-d-herrick-house','L. D. Herrick House','Pascagoula','ms','house','standing',30.36042,-88.55557,'exact','view','walk','','1899',
'Built in 1899 for Captain L. D. Herrick, a merchant and postmaster who worked for the improvement of the port. His '
'business partner put up a house in much the same style next door.',
look='A tall Queen Anne house with a corner turret under a steep pointed roof and weather vane, a wraparound porch on '
'grouped Corinthian columns, round-topped and stained glass windows, fan ornaments and patterned shingles.',
accn='2503 Pascagoula Street. A private house: see it from the street.',
links=[MD(15160)],
brick='some',bcol='red',stars='3'),

N('e-k-gantt-house-moss-point','E. K. Gantt House (Cudabac-Gantt House)','Moss Point','ms','house','standing',30.41176,-88.53896,'exact','view','walk','','c. 1875–c. 1909',
'The dates are disputed. It is said to have been built in 1875 for Hiram Cudabac and given its present form by E. K. Gantt, '
'a lumber inspector, about 1907. The state survey says pictures and documents point to 1909.',
look='A big two-story white house with porches on both floors wrapping round it, Doric and Corinthian columns, a two-story '
'entry porch and a roof with many slopes.',
accn='4836 Main Street, on a busy corner. See it from the sidewalk.',
links=[MD(14680),L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/14680.pdf')],
brick='some',bcol='red',conf='mixed',stars='2'),

N('mcleod-masonic-lodge-ocean-springs','McLeod Masonic Lodge','Ocean Springs','ms','lodge','standing',30.41340,-88.82652,'exact','view','walk','','1928',
'The Masonic hall of Ocean Springs, built in 1928. The lodge is named for Dr. John McLeod of Moss Point, a doctor and '
'leading Mason.',
look='Two stories of red brick with a diamond pattern worked into the front, a toothed cornice, and the Masons’ compass '
'and trowel on the flat columns by the entrance. Several windows were blocked up when it was last surveyed.',
accn='1102 Government Street. See it from the sidewalk.',
links=[MD(14871)],
brick='yes',bcol='red',stars='2'),

N('old-city-hall-ocean-springs','Old Ocean Springs City Hall and Fire Station','Ocean Springs','ms','gov','standing',30.41108,-88.82756,'exact','view','walk','','1918',
'Built in 1918 as city hall and fire station, after the old firehouse burned in 1916. The fire company was the first in '
'Mississippi to be given a charter, in 1880. About 1938 the building served as a National Guard armory, and at the last '
'survey it was a senior citizens’ center.',
look='A one-story red brick Mission front with a curved parapet holding a round-headed blind window, paired double doors '
'and, at one side, the flat-roofed wing with the fire engine doors.',
accn='514 Washington Avenue. See it from the sidewalk; present use not checked.',
links=[MD(14720)],
brick='yes',bcol='red',stars='2'),

N('evergreen-cemetery-ocean-springs','Evergreen Cemetery','Ocean Springs','ms','burial','standing',30.42064,-88.82209,'site','public','walk','cemeteries','1854',
'The town’s first public burial ground, on a ridge between two marshes of Fort Bayou. Its oldest marker is dated 1854. A '
'Catholic cemetery was opened beside it in 1884, and the city joined the two in 1974.',
look='Graves set in clusters more than in straight rows, along a loop road among the trees.',
accn='Sunset Avenue. Owned by the City of Ocean Springs: the ground was given to the city in 1860 and the city bought the Catholic part in 1974. Visiting hours were not checked.',
links=[MD(14982),L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/14982.pdf')],
brick='?',stars='2'),
]

PIN_NOTES={
'charnley-norwood-house':'On the house, seen on a July 2025 aerial picture.',
'salem-camp-meeting-ground-hurley':'On the tabernacle, seen on a July 2025 aerial picture.',
'finnish-lutheran-church-kreole':'On the church beside its cemetery, seen on a July 2025 aerial picture.',
'granly-danish-church':'On the building, seen on a July 2025 aerial picture. The cemetery is to the west.',
'old-wade-school':'On the school, seen on a July 2025 aerial picture.',
'st-johns-episcopal-church-ocean-springs':'On the church, seen on a July 2025 aerial picture.',
'carter-callaway-steamboat-house':'On the house, seen on a July 2025 aerial picture.',
'bellevue-longfellow-house':'On the house, seen on a July 2025 aerial picture.',
'e-k-gantt-house-moss-point':'On the house, seen on a July 2025 aerial picture.',
'odd-fellows-hall-pascagoula':'On the building, seen on a July 2025 aerial picture.',
'old-pascagoula-high-school':'On the old school building, seen on a July 2025 aerial picture.',
'a-f-dantzler-house':'On the house, seen on a July 2025 aerial picture.',
'l-n-dantzler-jr-house':'On the house, seen on a July 2025 aerial picture.',
'dantzler-memorial-methodist-church':'On the church, seen on a July 2025 aerial picture.',
'old-place-gautier':'On a roof among the trees at the address, seen on a July 2025 aerial picture.',
'gautier-colored-school':'On the schoolhouse, seen on a July 2025 aerial picture.',
'l-d-herrick-house':'On the house, seen on a July 2025 aerial picture.',
'mcleod-masonic-lodge-ocean-springs':'On the building, seen on a July 2025 aerial picture.',
'old-city-hall-ocean-springs':'On the building, seen on a July 2025 aerial picture.',
'evergreen-cemetery-ocean-springs':'Among the graves, seen on a July 2025 aerial picture.',
}
