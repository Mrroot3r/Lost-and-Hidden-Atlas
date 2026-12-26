#!/usr/bin/env python3
# Tate County, Mississippi (Senatobia and the country round it), batch ms_hyxe, December 26, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs), its National
# Register forms for the Senatobia historic districts and the McGehee Plantation, the Tate County pages of the MSGenWeb
# project, Preservation in Mississippi, a Tate County Magazine article reprinted on a local blog, the Presbyterian Church
# (U.S.A.) news service and the Historical Marker Database. Every pin was looked at on a USDA aerial of summer 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)

BATCH={'key':'ms_hyxe','label':'Mississippi: Tate County','added':'2026-12-26 22:35'}

PLACES=[
N('downtown-senatobia','Downtown Senatobia historic district','Senatobia','ms','town','standing',34.61866,-89.96532,'site','public','walk','','c.1880–1940',
'The old business streets of Senatobia, which grew up beside the Tennessee and Mississippi Railroad after it opened in 1856. The '
'town was occupied and partly burned by the Union army in the Civil War and became the county seat in 1873. The National Register '
'form (1994) calls downtown the largest group of nineteenth-century buildings in any historic area of the town.',
look='Mostly one-story brick shopfronts along North Front Street, facing the tracks, and West Main Street. Look for corbelled brick '
'cornices, cast iron pilasters from the Chickasaw Iron Works of Memphis (for one, at 130–132 North Front Street), the terra cotta '
'front at 122 North Front Street and the two-story Ebenezer Masonic Lodge building of about 1889 at 100 North Front Street. Many '
'storefronts have been altered.',
accn='See it from the public sidewalks of Main Street and the streets around it, with street parking. The buildings are businesses and private property.',
links=[DIST(133,'Downtown Senatobia'),L('Historical marker: Senatobia','https://www.hmdb.org/m.asp?m=102569')],
brick='some',bcol='mixed',stars='3'),

N('senatobia-high-school-auditorium','Senatobia High School Auditorium','Senatobia','ms','school','standing',34.62062,-89.96631,'exact','view','drive','','1938',
'An Art Moderne school auditorium built in 1938 with federal public works money, designed by Hull and Drummond of Jackson and built '
'by Wessell Construction. The National Register form calls it one of the finest Art Moderne designs left in the region. It is a '
'Mississippi Landmark, and a preservation easement covers it until 2041. Who carved its panels is not known.',
look='A tall front of pale stone piers over three pairs of doors, with blocks of glass brick, two large carved panels of figures and a '
'sundial between them. Lower brick wings stand to each side. A 2014 magazine article said the auditorium was in good shape but '
'the side wings were mostly empty and in need of repair; their condition now was not checked.',
accn='303 College Street, on school grounds. The front can be seen from College Street; do not wander the campus in school hours.',
links=[MD(32796),L('Preservation in Mississippi: Senatobia High School (2012)','https://misspreservation.com/2012/08/28/suzassippis-mississippi-senatobia-high-school/'),L('Time Flies for Senatobia High School Auditorium (2014)','https://nonniinbarr.blogspot.com/2014/01/time-flies-for-senatobia-high-school.html'),DIST(132,'College Street')],
arch='Hull & Drummond',builder='Wessell Construction',archw='The state inventory names Hull & Drummond as architects; Preservation in Mississippi, citing the same inventory, names Wessell Construction as builder.',
brick='?',stars='4'),

N('frenchs-hotel-senatobia','French\'s Hotel (old Chamber of Commerce building)','Senatobia','ms','hotel','standing',34.61827,-89.96610,'exact','view','walk','','c.1880–1886',
'Built about 1880 to 1886 by W. A. R. French as French\'s Hotel. It was once two blocks joined across an open passage, with a third '
'block to the west that is gone. The downtown National Register form calls it arguably the district\'s most important building, '
'and suggests from its style that J. H. Cocke, the courthouse contractor, had a hand in it.',
look='Two stories of solid brick, eight bays long, with a flat roof behind a corbelled and bracketed cornice, moulded hoods over the '
'upper windows and a row of round arches at street level. The arches hold newer windows and doors, some filled with glass block.',
accn='101–107 South Ward Street, at West Main Street, across from the courthouse square. Private building; look from the sidewalk.',
links=[MD(26560),DIST(133,'Downtown Senatobia')],
brick='?',stars='3'),

N('first-baptist-church-senatobia-old-sanctuary','First Baptist Church, old domed sanctuary','Senatobia','ms','worship','standing',34.61348,-89.96471,'exact','view','drive','','1928–1929',
'The sanctuary the First Baptist congregation built in 1928 and 1929 in place of a church of 1872. A newer sanctuary took over in '
'1958, and Sunday school rooms were added about 1950. It belongs to the South Ward Street historic district.',
look='A brick Neoclassical church with a pedimented porch on columns and a metal-covered dome raised on a round drum above the entrance, '
'with stained glass in the windows and doors.',
accn='400 South Ward Street, on the church campus. No page giving service times or visiting was read: look from the street.',
links=[MD(26579),DIST(137,'South Ward Street')],
brick='?',stars='3'),

N('senatobia-presbyterian-church','Senatobia Presbyterian Church','Senatobia','ms','worship','standing',34.61850,-89.96791,'exact','view','drive','','1927',
'The congregation was organized in 1848 by the Rev. Andrew Harper Caldwell as Bethesda Presbyterian Church, on the ground of the '
'present Bethesda Cemetery. It shared a church with the Methodists for some years from 1872. This sanctuary was dedicated in 1927.',
look='A brick Gothic Revival church under a very steep front gable, with pointed windows, stone-trimmed buttresses and an arched stone '
'doorway with panelled double doors. Its bell was hung in 1952.',
accn='431 West Main Street. An active church; no page giving service times was read, so look from the street.',
links=[MD(26453),DIST(132,'College Street'),L('Presbyterian Church (U.S.A.): Senatobia church celebrates 175 years (2023)','https://pcusa.org/news-storytelling/news/2023/9/6/senatobia-church-celebrates-175-years')],
brick='?',stars='3'),

N('shands-house-senatobia','Lt. Gov. G. D. Shands House','Senatobia','ms','house','standing',34.61603,-89.96511,'exact','view','drive','','c.1875–1880',
'A brick Italianate house of about 1875, known for Garvin Dugas Shands (1844–1917), a Confederate veteran born in South Carolina who '
'moved to Tate County in 1868, practised law in Senatobia and was lieutenant governor of Mississippi from 1882 to 1890.',
look='Two stories of brick in an L shape, with a metal roof on regularly spaced eave brackets, brick piers between the windows, arched '
'window heads and a small porch on chamfered posts.',
accn='224 South Ward Street. A private home: look from the street only.',
links=[MD(26567),DIST(137,'South Ward Street')],
brick='?',stars='3'),

N('wilborn-still-house-senatobia','Wilborn-Still House','Senatobia','ms','house','standing',34.61852,-89.96111,'exact','view','drive','','c.1875–1880',
'A Gothic Revival house of about 1875 with three gables across its front, given a two-story Queen Anne porch about 1890 to 1895, '
'probably by C. M. Wilborn or Wick E. Still, who owned it then. The National Register form calls it quite unusual for the region.',
look='A white weatherboard house with three steep gables and a two-level front porch full of scroll-sawn brackets and railings. The '
'porch piers were replaced with vinyl columns and a large garage wing was added about 2000.',
accn='208 East Tate Street. A private home: look from the street only.',
links=[MD(26533),DIST(138,'Southeast Senatobia')],
brick='?',stars='3'),

N('chambless-carlock-house-senatobia','Chambless-Carlock House','Senatobia','ms','house','standing',34.61798,-89.96896,'exact','view','drive','','c.1880–1885',
'A brick Italianate house built after Fannie Carlock and Laura M. Chambless bought the lot in 1880. It was set at an angle so that it '
'faces straight down West Main Street, at the end of the view west from the railroad. William Elliot Varner, mayor of Senatobia, '
'lived here from 1943 to 1961.',
look='Two stories of pale painted brick with a two-level front porch with iron railings, bracketed eaves, round windows in the gables '
'and hooded arched windows. A one-story frame servants\' house of the same period was recorded behind it in 1993.',
accn='101 South Panola Street (4461 Highway 51 South). A private home: look from the street only.',
links=[MD(26482),DIST(135,'North Panola Street')],
name2='Chambless-Carlock-Veazey-Varner House',brick='no',bcol='painted',stars='3'),

N('mcgehee-plantation-house-senatobia','McGehee Plantation House','Senatobia','ms','mansion','standing',34.55995,-89.95438,'exact','view','drive','','1856–1857',
'A Greek Revival plantation house built about 1856 for Abner McGehee beside the new Mississippi and Tennessee Railroad, where it '
'became a scheduled stop. The state\'s record says the writer Stark Young was raised on the plantation. It was listed on the '
'National Register in 2007.',
look='A two-story white frame house with a tall pedimented porch on four panelled square columns, facing the railway from a rise. The '
'foundation is brick, and a former cook\'s house stood behind it when the nomination was written.',
accn='At the end of a winding gravel drive on a private farm off Ed Nelson Drive, south of Senatobia. It may not be visible from '
'public land. Do not go up the drive or along the tracks without permission.',
links=[MD(37014),L('National Register form, McGehee Plantation (PDF)','https://www.apps.mdah.ms.gov/nom/prop/37014.pdf')],
brick='?',stars='3'),

N('barr-house-and-store-tate-county','Old store and house at Barr','Senatobia','ms','shop','standing',34.62604,-89.78102,'exact','view','drive','','c.1930',
'A country store with a house joined to it, on Highway 4 at Barr Road in the old Barr community east of Senatobia. The state '
'inventory dates it to about 1930. Nothing was found about who ran it.',
look='A low white store built of rock-faced concrete blocks under a metal roof, with a porch roof on posts, joined to a frame house '
'with a long front porch (survey photographs of 2016). The roofs still showed on an aerial of summer 2025.',
accn='Corner of Highway 4 and Barr Road. Private property: look from the road.',
links=[MD(26604),L('MSGenWeb: communities of Tate County','https://msgw.org/tate/city1.htm')],
brick='no',stars='2'),

N('brooks-chapel-tate-county','Brooks Chapel','Coldwater','ms','worship','standing',34.67061,-90.03932,'exact','view','drive','','c.1870',
'A one-room Methodist chapel in the country southwest of Coldwater. The congregation was organized in 1869 and named the church for '
'the Rev. J. H. Brooks, the presiding elder of the time. A county history says it seats about 150, is kept for special occasions '
'and holds a homecoming service each Memorial Day.',
look='A small white frame chapel beside its burying ground, where Brooks Chapel Road meets Veazey Road.',
accn='Brooks Chapel Road at Veazey Road. No current page from the church was read, so whether it is ever open was not checked: look '
'from the road.',
links=[MD(35864),L('MSGenWeb: churches of Tate County','https://msgw.org/tate/church1.htm')],
brick='no',stars='2'),

N('mccormick-building-senatobia','McCormick Building, Tate County Agricultural High School','Senatobia','ms','school','standing',34.62554,-89.96949,'exact','view','drive','','1915',
'The first main building of the Tate County Agricultural High School, built in 1915 for classrooms and offices. The school became '
'Northwest Mississippi Junior College in 1927, and federal public works money paid for additions in 1938. Mississippi had dozens '
'of agricultural high schools, and few of their buildings are left.',
look='A two-story Neoclassical school building with a flat roof, a parapet with a terra cotta coping and a columned portico under a '
'peaked front.',
accn='510 North Panola Street, on the Northwest Mississippi Community College campus. Look from outside; no visiting page was read.',
links=[MD(26598),DIST(139,'Tate County Agricultural High School')],
brick='?',stars='2'),

N('panola-street-service-station-senatobia','Art Moderne service station, Panola Street','Senatobia','ms','shop','standing',34.61560,-89.96833,'exact','view','drive','','c.1940',
'A small streamlined gas station of about 1940 on Highway 51, one of the contributing buildings of the South Panola Street historic '
'district. A service station stood on this spot by 1915.',
look='A low white building with rounded corners and thin raised bands under a flat overhanging roof. When the state photographed it in '
'2013 it was in use as church offices.',
accn='4294 Highway 51 South. Private property: look from the street.',
links=[MD(26488),DIST(136,'South Panola Street')],
brick='?',stars='2'),

N('oak-lawn-senatobia','Oak Lawn (Oglesby-Perkins House)','Senatobia','ms','house','standing',34.61294,-89.96589,'exact','view','drive','','1884',
'A Queen Anne house built in 1884 for Ira Oglesby, a lawyer. William Preston Perkins, a hardware merchant, moved in in 1894. The '
'National Register form calls it a fine and well preserved example of its style, inside and out.',
look='A two-story weatherboard house with a standing-seam metal roof, decorated gables, bands of bead board between the floors and an '
'L-shaped porch on bracketed posts with a scroll-sawn railing.',
accn='405 South Ward Street. A private home: look from the street only.',
links=[MD(26583),DIST(137,'South Ward Street')],
brick='?',stars='2'),

N('patten-house-senatobia','Patten House','Senatobia','ms','house','standing',34.61560,-89.96885,'exact','view','drive','','c.1890',
'A Queen Anne house of about 1890 on South Panola Street, a contributing building of the historic district there.',
look='A two-story frame house in an L shape with carved bargeboards in the gables, a small upstairs porch and a front porch with '
'scroll-sawn brackets. The walls are now covered in vinyl siding.',
accn='215 South Panola Street (4295 Highway 51 South). A private home: look from the street only.',
links=[MD(26491),DIST(136,'South Panola Street')],
brick='?',stars='2'),

]

PIN_NOTES={
'downtown-senatobia':'The pin is on West Main Street between North Front and North Ward Streets, in the middle of the district; the aerial of August 2025 shows the blocks of shops round it.',
'senatobia-high-school-auditorium':'The state inventory point on College Street; on the aerial of August 2025 it lies on the roof of the auditorium block.',
'frenchs-hotel-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the two-story building at Ward and Main Streets.',
'first-baptist-church-senatobia-old-sanctuary':'The state inventory point lay in a yard across Ward Street; the pin is moved to the dome seen on the aerial of August 2025.',
'senatobia-presbyterian-church':'The state inventory point; on the aerial of August 2025 it lies on the church roof.',
'shands-house-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the house, partly under trees.',
'wilborn-still-house-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the house.',
'chambless-carlock-house-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the front porch.',
'mcgehee-plantation-house-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the roof of the house.',
'barr-house-and-store-tate-county':'The state inventory point; on the aerial of July 2025 it lies on the roofs at the corner.',
'brooks-chapel-tate-county':'The state inventory point; on the aerial of August 2025 it lies on the chapel roof, partly in shade.',
'mccormick-building-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the front portico.',
'panola-street-service-station-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the building at the corner.',
'oak-lawn-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the house.',
'patten-house-senatobia':'The state inventory point; on the aerial of August 2025 it lies on the house among trees.',
}
