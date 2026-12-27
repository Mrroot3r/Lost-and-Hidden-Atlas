# December 27, 2026: George County, Mississippi (batch ms_wckn), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and photographs, the Mississippi Gulf
# Coast National Heritage Area page for Merrill Bridge, a George County news release on that bridge, the Preservation in
# Mississippi blog, a 2008 Picayune Item story, and dated aerial pictures (USDA, July and September 2025) for what still
# stands in the country. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
BATCH={'key':'ms_wckn','label':'George County, Mississippi','added':'2026-12-27 18:09'}

PLACES=[
N('george-county-courthouse-ms','George County Courthouse','Lucedale','ms','gov','standing',30.92349,-88.58993,'exact','open','walk','','1911',
'The courthouse of George County, a county made in 1910. It was built in 1911 to a design by McCrary & Slater of Mobile, on two acres given by W. I. Weaver, '
'and a company from Jackson did the building. It was made a Mississippi Landmark in 1989.',
look='Two stories of red brick with white trim, tall columns under a gable at the entrance, an arched doorway, and a white eight-sided cupola with a red dome. '
'The state inventory calls it a frame building; photographs from 1986 and 2007 show brick walls.',
accn='355 Cox Street. A working county building. Its office hours were not checked.',
links=[HRI('8154')],
brick='yes',bcol='red',arch='McCrary & Slater',archw='State historic resources inventory',hours='?',stars=3),

N('merrill-bridge-pascagoula','Merrill Bridge','Merrill','ms','bridge','standing',30.97828,-88.72672,'exact','view','walk','','1928',
'The first bridge over the Pascagoula River, opened in 1928 just below the place where the Leaf and Chickasawhay rivers join. It took over from a toll ferry and was '
'itself a toll bridge at first; the state highway department bought it in 1933. It was closed in 1979 after Hurricane Frederic and reopened in 1993, closed again in '
'2012, reopened to cars in 2019 and then closed once more in 2020.',
look='Two arched steel through trusses of the Parker kind on concrete piers, high over the brown river, with a steel grate deck and wooden bumpers. A new road bridge '
'was being built right alongside it on the July 2025 aerial.',
accn='At the Merrill end of the old Salem road, off Main Street. It is closed to cars. A state heritage area page says walkers are welcome and names a small boat '
'landing on the east bank, but building work on the new bridge may have changed that: obey any barrier or sign, and if the deck is closed, look from the bank.',
links=[HRI('8160'),L('Mississippi Gulf Coast National Heritage Area: Merrill Bridge','https://msgulfcoastheritage.ms.gov/?p=1142'),
L('George County news release: Historic Merrill Bridge officially reopens (2019)','http://www.georgecountyms.com/news_releases/Historic%20Merrill%20Bridge%20officially%20reopens.pdf'),
L('Picayune Item: Merrill bridge to be restored (2008)','https://picayuneitem.com/?p=56729'),
L('Preservation in Mississippi: Crossing the Pascagoula twenty years apart','https://misspreservation.com/2015/01/29/crossing-the-pascagoula-twenty-years-apart/')],
brick='no',stars=4),

N('dorsett-building-lucedale','Dorsett Building','Lucedale','ms','shop','standing',30.92502,-88.58701,'exact','view','walk','','about 1910',
'Built about 1910 for Dr. James A. Dorsett, who ran a pharmacy downstairs and saw patients upstairs. The state survey calls it the first brick building put up in '
'Lucedale, and perhaps the oldest business building still standing there.',
look='A two-story brick front with a cast-iron gallery across its whole width, scrollwork in the upstairs railing, glass block over the shop windows, brick hoods over '
'the upstairs windows and a shaped parapet with decorative brickwork.',
accn='5164 Main Street. Private property: look from the sidewalk.',
links=[HRI('2145906493')],
brick='?',stars=3),

N('kinch-gas-station-lucedale','Paul B. Kinch Service Station','Lucedale','ms','shop','standing',30.92468,-88.58645,'exact','view','walk','','1923',
'A small filling station built in 1923 for Paul B. Kinch, from the years before oil companies settled on a standard design. The state survey notes that stations of '
'that time were made to blend in with the buildings around them.',
look='A little one-story brick house with a clipped front gable and a deep porch on brick columns, where cars once pulled under to be filled. The bricks are laid in '
'Flemish bond, long and short faces taking turns, and brick arches show where doors and windows have been filled in.',
accn='5177 Main Street. Private property: look from the sidewalk.',
links=[HRI('2145906494')],
brick='?',stars=2),

N('lucedale-methodist-church-1909','First United Methodist Church','Lucedale','ms','worship','standing',30.92460,-88.59160,'exact','view','walk','','1909',
'A Gothic Revival church of 1909. It was first clad in wood, with a square bell tower at one corner and a big pointed window in the gable, and was much remodeled, '
'possibly in 1949. Stained glass took the place of plain glass in 1966 and 1967.',
look='A brick church behind a front of cast stone blocks, with a pointed stone arch over paired doors, a stone tablet with the church name, and pointed windows with '
'hood mouldings down the sides.',
accn='5101 Main Street, at the corner of Church and Mill streets. A working church: look from the street. Service times were not checked.',
links=[HRI('35937')],
brick='?',hours='?',stars=2),

N('lucedale-first-baptist-church','First Baptist Church','Lucedale','ms','worship','standing',30.92367,-88.59086,'exact','view','walk','','1945–1949',
'A Gothic Revival church put up between 1945 and 1949 in place of an earlier one on the same spot. Wings were added at the back in 1955 and after 1976.',
look='A front gable with a copper-topped shaped parapet, a pointed stained glass window over plank doors, stone trim, buttresses and corner stones set into the brick.',
accn='345 Summer Street. A working church: look from the street. Service times were not checked.',
links=[HRI('36196')],
brick='?',hours='?',stars=2),

N('lc-hatcher-school-lucedale','L. C. Hatcher Elementary School','Lucedale','ms','school','standing',30.91869,-88.59047,'exact','view','walk','','1939',
'A school built in 1939, while Lucedale was still growing through the Depression. It is named for L. C. Hatcher, who taught and ran schools in the George County '
'system for 37 years.',
look='A one-story Art Deco front with a middle block and two set-back wings, a brick arch over the entrance, pilasters with round medallions and columns of decorative '
'brickwork above the windows. The windows are newer.',
accn='689 Church Street. A school campus: look from the street, and keep off the grounds in school hours.',
links=[HRI('2145906485')],
brick='?',stars=2),

N('evanston-school-lucedale','Evanston School','Lucedale','ms','school','standing',30.92740,-88.58854,'exact','public','walk','','about 1880',
'The oldest one-room school left in George County, built about 1880 near the Tyra Evans farm, before the county existed. The railroad stop nearby took the name '
'Evanston, and so did the school. It was moved twice, closed in 1924, was brought to Lucedale City Park in 1969 and was restored between 2008 and 2012 to show what '
'the county\'s one-room schools were like.',
look='A small frame building with its gable end forward, a single door, wooden shutters, clapboard-like siding, a metal roof and brick piers.',
accn='In Lucedale City Park, on Park Street. See it from the outside; whether it is ever opened was not checked.',
links=[HRI('8155')],
brick='no',stars=3),

N('calico-house-lucedale','Calico House','Lucedale','ms','house','standing',30.92500,-88.59185,'exact','view','walk','','about 1905',
'A house of about 1905 that the state survey records as the Calico House.',
look='A story and a half in the Queen Anne manner: a hip roof with a dormer and exposed rafter ends, a porch set in under the roof on square columns, a front door '
'with sidelights and a transom, on brick piers.',
accn='4308 Main Street. Private property: look from the street. The description is from the state survey, and the house was seen only from the air since.',
links=[HRI('2145906492')],
brick='no',stars=2),

N('skinner-house-lucedale','Skinner House','Lucedale','ms','house','standing',30.92240,-88.58820,'exact','view','walk','','1924',
'Built in 1924 for James Stanford Skinner, who had run sawmills at Shipman and Lucedale before turning to selling cars in 1920.',
look='A side-gabled bungalow with a porch set into the front on columns over brick pedestals, carried on past the side of the house to shelter cars, French doors, '
'and a shed dormer.',
accn='845 Mill Street. Private property: look from the street. The description is from the state survey, and the house was seen only from the air since.',
links=[HRI('33032')],
brick='no',stars=2),

N('webster-wilder-house-lucedale','Webster-Wilder House','Lucedale','ms','house','standing',30.92409,-88.58764,'exact','view','walk','','about 1915',
'A Queen Anne house of about 1915 on Mill Street.',
look='A tall hip roof, a porch wrapping round on slender columns, a gabled bay to one side, carved bargeboards and fish-scale shingles in the gables, and a wide arched '
'light in the front door.',
accn='944 Mill Street. Private property: look from the street. The description is from the state survey, and the house was seen only from the air since.',
links=[HRI('36036')],
brick='no',stars=2),

N('dr-charles-ward-house-lucedale','Dr. Charles Ward House','Lucedale','ms','house','standing',30.91964,-88.58819,'exact','view','walk','','about 1915',
'Built about 1915 for Dr. Charles Ward, a dentist who settled in Lucedale in 1912 and also served as justice of the peace and mayor.',
look='A one-story Folk Victorian house with crossing gables, porches tucked into the angles, tall floor-length windows, fish-scale shingles in the gable ends and two '
'brick chimneys with stepped tops.',
accn='657 Mill Street, at the corner of Church Street. Private property: look from the street. The description is from the state survey, and the house was seen '
'only from the air since.',
links=[HRI('36035')],
brick='no',stars=2),

N('mt-pleasant-camp-meeting-ground-ms','Mt. Pleasant Camp Meeting Ground','Agricola','ms','worship','standing',30.79246,-88.62020,'site','view','drive','','since about 1860',
'A Black Methodist camp meeting ground, which the state survey calls the only historic one left in Mississippi. Camp meetings have been held here since about 1860, '
'and it was organized as a Methodist camp soon after the Civil War. The camp is held once a year, when people from across the country live on the grounds for up to '
'four weeks in cabins still called tents.',
look='A ring of long metal-roofed tents on a grassy clearing. The church beside them is brick, with a round window in a brick ring with four keystones; it was built in 1962.',
accn='On Mount Pleasant Road. A church\'s private ground: look from the road, and visit during the camp only as a guest. This year\'s dates were not found.',
links=[HRI('42008'),L('State inventory: the church at the camp ground','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=8159&view=facts&y=900')],
brick='?',hours='?',stars=3),

N('bexley-school-ms','Bexley School','Bexley','ms','school','standing',30.97544,-88.66615,'exact','view','drive','','about 1913',
'A wooden country school built about 1913 for Bexley, a sawmill town that lasted from 1901 to 1918. It had two classrooms and an auditorium and was closed as a school '
'in 1959. The state survey calls it a rare survivor from the first years of school consolidation. A cafeteria built in 1939 by the National Youth Administration, a '
'New Deal work program, was recorded beside it.',
look='A long white one-story building under a metal hip roof, with a middle bay standing forward, two recessed entrances with small hoods, and novelty siding on brick piers.',
accn='Beside U.S. 98 at Bexley. Treat it as private: look from the road.',
links=[HRI('8158'),L('State inventory: the school cafeteria','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=2145906520&view=facts&y=900')],
brick='no',stars=3),

N('basin-school-ms','Basin School','Basin','ms','school','standing',30.79960,-88.63995,'exact','view','drive','','about 1930–1933',
'A country school of the early 1930s that took the place of an earlier one. The state survey says it may be the work of the Mobile architect Clarence L. Hutchisson, Jr. '
'Its high school classes moved to Lucedale in 1964, and an education association later used the building for the county Head Start program.',
look='A long one-story brick school in the Colonial Revival manner, with a side-gabled roof, a double door set back under a round arch and a small cross gable, and a '
'band of upright bricks low on the wall. The windows are newer.',
accn='On Pleasant Hill Church Road. Look from the road.',
links=[HRI('2145906514')],
brick='?',stars=2),

N('howell-school-ms','Howell School','Howell','ms','school','standing',30.79348,-88.42924,'site','view','drive','','about 1905',
'A one-room country school of about 1905, one of 27 schools George County had in 1911. Howell Baptist Church was using it when the state survey recorded it.',
look='The survey describes a frame schoolhouse under a hip roof with small gables, a porch on square posts, nine-pane windows set in fours down the sides, and brick '
'piers. From the air two buildings stand side by side here; the pin is on the one with the red roof.',
accn='On Mississippi 612. A church\'s property: look from the road.',
links=[HRI('2145906509')],
brick='no',stars=3),

N('shipman-methodist-church-ms','Shipman United Methodist Church','Shipman','ms','worship','standing',30.87734,-88.47290,'exact','view','drive','','about 1915',
'The congregation was organized near Latonia in 1882 and moved to the mill town of Shipman in 1904. The church was built with lumber given by W. A. Shipman, the mill '
'owner the town was named for. The town had 400 people; lumbering stopped in 1909, the depot was taken away in 1932 and the post office closed in 1941. The state '
'survey believes this church is the last community building left of it.',
look='A plain white frame church with its gable end forward, a double door with many small panes, and pointed Gothic windows with hood mouldings, on brick piers under '
'a metal roof.',
accn='On Shipman Church Road. A church: look from the road. Whether it still holds services was not checked.',
links=[HRI('2145906518')],
brick='no',hours='?',stars=3),

N('beesley-road-double-crib-barn-ms','Double-Crib Barn on Beesley Road','Agricola','ms','barn','standing',30.74597,-88.55640,'exact','view','drive','','about 1925',
'A barn of about 1925, when lumber companies were selling their cut-over pine land for farms. The state survey thinks it a rare example in George County of the '
'double-crib barn, a kind more common in the southern Appalachians.',
look='Two pens under one side-gabled metal roof with an open passage between them and a porch on plain poles. One pen is covered in siding; the other is built of logs '
'without chinking.',
accn='On Beesley Road, near the houses of a private farm. Look from the road. The description is from the state survey; a July 2025 aerial shows a roof here.',
links=[HRI('2145906524')],
brick='no',stars=2),

N('bexley-road-board-and-batten-house-ms','Board-and-Batten House on Bexley Road South','Bexley','ms','house','standing',30.97294,-88.66734,'site','view','drive','','about 1895',
'A small farmhouse of about 1895. The state survey says building in George County is reported to have been all log until 1892, and calls this house one of a kind '
'there: an old farmhouse shape built of sawn lumber.',
look='A one-story house with a side-gabled metal roof, a porch cut into the front, walls of upright boards with narrow strips over the joints, and a brick chimney. '
'When the survey saw it, some window openings were empty.',
accn='Along Bexley Road South. Private property, and it may be lived in or fallen in since: look from the road only. A September 2025 aerial shows a roof standing.',
links=[HRI('2145906506')],
brick='no',stars=2),

N('lucedale-colored-school-ms','Lucedale Colored School','Lucedale','ms','school','standing',30.91613,-88.59586,'exact','view','walk','','1947',
'Built in 1947 to bring George County\'s Black pupils of grades 5 to 8 together in one school. The pupils did the building themselves under their principal, '
'T. C. Baskin. It was outgrown by the late 1950s, served as a school auto shop and then a recreation center, stood empty from the 1980s and was repaired as a '
'community center about 2010. It is a Mississippi Landmark.',
look='A long one-story building under a metal gable-on-hip roof, with rows of tall six-over-six windows topped by transoms, and two wings at the back.',
accn='119 Love Street. Known today as the Oak Grove Community Center. Look from the street; when it is open was not checked.',
links=[HRI('101716')],
brick='no',hours='?',stars=2),
]

PIN_NOTES={
'george-county-courthouse-ms':'On the courthouse, seen from the air.',
'merrill-bridge-pascagoula':'On the old truss bridge, seen on a July 2025 aerial beside the new bridge then being built.',
'dorsett-building-lucedale':'On the building on Main Street, seen from the air.',
'kinch-gas-station-lucedale':'On the small building on Main Street, seen from the air.',
'lucedale-methodist-church-1909':'On the church, seen from the air.',
'lucedale-first-baptist-church':'On the church, seen from the air.',
'lc-hatcher-school-lucedale':'On the front of the school, seen from the air.',
'evanston-school-lucedale':'On the little school in the city park, seen on a July 2025 aerial.',
'calico-house-lucedale':'On the house, seen from the air.',
'skinner-house-lucedale':'On the house, seen from the air.',
'webster-wilder-house-lucedale':'On the house, seen from the air.',
'dr-charles-ward-house-lucedale':'On the house, seen from the air.',
'mt-pleasant-camp-meeting-ground-ms':'In the middle of the camp ground, among the tents, seen on a July 2025 aerial.',
'bexley-school-ms':'On the school, seen on a September 2025 aerial.',
'basin-school-ms':'On the school, seen from the air.',
'howell-school-ms':'On the red-roofed building of two that stand side by side; which of them is the schoolhouse was not checked on the ground.',
'shipman-methodist-church-ms':'On the church in its clearing, seen on a July 2025 aerial.',
'beesley-road-double-crib-barn-ms':'On a roof at the state survey\'s point, seen on a July 2025 aerial.',
'bexley-road-board-and-batten-house-ms':'On a roof at the state survey\'s point, seen on a September 2025 aerial.',
'lucedale-colored-school-ms':'On the building, seen from the air.',
}
