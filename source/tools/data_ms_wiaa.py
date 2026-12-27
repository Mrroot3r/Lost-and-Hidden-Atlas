#!/usr/bin/env python3
# Monroe County, Mississippi (Aberdeen, Amory, Smithville and the country between), batch ms_wiaa, December 27, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs),
# its National Register forms for Aberdeen's historic districts and for five buildings, the City of Aberdeen's visitor
# pages, the Historical Marker Database, South Carolina ETV's Knowitall pages, Preservation in Mississippi, WCBI, ArtDaily
# and the Picayune Item. Every pin was looked at on a USDA aerial of July 2025 or on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def CITY(s,t): return L(t,'https://aberdeenms.org/activities/%s/'%s)

BATCH={'key':'ms_wiaa','label':'Mississippi: Monroe County','added':'2026-12-27 00:04'}

PLACES=[
N('downtown-aberdeen','Downtown Aberdeen historic district','Aberdeen','ms','town','standing',33.82535,-88.54365,'site','public','walk','','c.1880–1947',
'The business streets of the Monroe County seat, which grew as a shipping point on the Tombigbee River and the early '
'railroads. The National Register form (1997) dates the district from 1880 to 1947 and calls the Italianate storefront the most '
'common commercial style in it.',
look='Brick fronts along Commerce, Meridian and Maple Streets: round-headed upper windows, corbelled and dentilled cornices and '
'rows of round iron-grilled vents under the parapets. The form singles out 114 East Commerce, 111 South Meridian, the old Parkway '
'Hotel at 206 West Commerce, City Hall, the Elkin Theatre and two old filling stations. Many ground floors have modern windows, '
'and the form noted several upper fronts hidden under metal siding.',
accn='See it from the public sidewalks, with street parking. The buildings are businesses and private or city property.',
links=[DIST(145,'Aberdeen Downtown')],
brick='some',bcol='mixed',stars='3'),

N('aberdeen-old-post-office-courthouse','Old Post Office and Court House','Aberdeen','ms','gov','standing',33.82514,-88.54523,'exact','view','walk','','1885–1887',
'The federal post office and courthouse, authorized in 1885 when Aberdeen was made the seat of a new division of the federal court. '
'Plans were drawn under Mifflin E. Bell, Supervising Architect of the Treasury, and the building was finished under his successor, '
'William A. Freret. A rear addition of 1931 and 1932 enlarged the postal room and the courtroom. It later became the Monroe County Chancery Court building. The '
'National Register form calls its style rare in Mississippi.',
look='Red pressed brick and gray stone, two and a half stories under three tall gables. A five-bay arcade on stone pillars and paired '
'columns fronts the street, with four terra cotta masks over the capitals, and the gable peaks are set with terra cotta tiles. The '
'courtrooms are upstairs.',
accn='201 West Commerce Street, at Hickory Street. A county office building: look from the street, or go in on county business.',
links=[MD(23508),PROP(23508)],
arch='Mifflin E. Bell; William A. Freret',builder='McCarthy & Corbett',
archw='The National Register form: designed under Supervising Architect Mifflin E. Bell and completed under William A. Freret; McCarthy & Corbett held the building contract.',
brick='yes',bcol='red',stars='3'),

N('aberdeen-city-hall','Aberdeen City Hall','Aberdeen','ms','gov','standing',33.82511,-88.54474,'exact','view','walk','','1912',
'The city hall of 1912, by the New Orleans architect William Drago. The National Register form ranks it among the finest early '
'twentieth century city halls in Mississippi.',
look='Buff brick on a dressed stone base, with a portico of four tall fluted Ionic columns and round-arched windows behind metal '
'balconies. The back and east walls are red brick. State survey photographs show an iron-newelled stair in the hall and an '
'eight-sided stained glass skylight.',
accn='125 West Commerce Street. A working city building: look from the street. Visiting hours inside were not checked.',
links=[MD(23506),PROP(23506)],
arch='William Drago',archw='The National Register form names William Drago of New Orleans as architect.',
brick='some',bcol='mixed',stars='3'),

N('elkin-theatre-aberdeen','Elkin Theatre','Aberdeen','ms','theatre','standing',33.82557,-88.54438,'exact','open','walk','','1937',
'A movie house opened in 1937, described by the city as one of the finest and best equipped theatres in the South at the time. A '
'group of local people bought it in 1985 and have run it since as a volunteer association.',
look='An Art Deco front, one story with a stepped parapet rising to six upright brick ribs, a marquee and sign. The city\'s page '
'calls the style Art Nouveau; the National Register form calls it Art Deco.',
accn='110 West Commerce Street. The city\'s page says a current film is shown every Friday and Saturday night, with other events '
'at times. Check before going.',
hours='A film Friday and Saturday nights',
links=[CITY('elkin-theatre','City of Aberdeen: Elkin Theatre'),DIST(145,'Aberdeen Downtown'),MD(23465)],
brick='?',stars='3'),

N('magnolias-aberdeen','The Magnolias (Sykes House)','Aberdeen','ms','mansion','standing',33.82605,-88.55536,'exact','open','drive','','1850',
'A Greek Revival house built in 1850 by Dr. William Alfred Sykes and his wife. The City of Aberdeen owns it now, shows it to '
'visitors and rents it for weddings and parties. It was recorded by the Historic American Buildings Survey in 1936.',
look='Two stories with a full-width porch on eight tall square columns, double front doors in colored glass and a balcony above '
'with a sheaf-of-wheat railing. The one-room brick kitchen and the brick well house of 1850 stand behind.',
accn='732 West Commerce Street. The city says tours run Monday to Friday or by appointment (662-369-7956).',
hours='Tours Mon to Fri, or by appointment',
links=[CITY('the-magnolias','City of Aberdeen: The Magnolias'),MD(23439),DIST(84,'West Commerce Street')],
brick='?',stars='3'),

N('sunset-hill-aberdeen','Sunset Hill (Reuben Davis House)','Aberdeen','ms','mansion','standing',33.82505,-88.55602,'exact','view','drive','','c.1847–1853',
'Built in 1847 for D. F. Alexander and much enlarged in 1853 by William Reid Cunningham. It was later the home of Reuben Davis, a '
'lawyer, politician and author. The design of its doorway and two mantels follows Asher Benjamin\'s builders\' handbooks.',
look='A frame house with a portico of eight massive fluted Doric columns across the front, side porches set back behind the two '
'end bays and a porte-cochere on the west.',
accn='803 West Commerce Street. A private house: look from the street and do not go onto the grounds.',
links=[MD(23443),PROP(23443)],
brick='?',stars='3'),

N('old-homestead-gothic-barn-aberdeen','The Old Homestead and its Gothic barn','Aberdeen','ms','mansion','standing',33.82504,-88.54898,'exact','view','walk','','c.1852',
'A house of about 1852 built for Dr. George Augustus Sykes, mixing Greek Revival columns with Gothic trim. Its barn was built as '
'stable, shed and carriage house in one. The National Register form calls the barn, as far as could be told, the only high style '
'outbuilding from before the Civil War left in the town.',
look='The barn is the thing to see: a red board barn with two small wings, scalloped bargeboards on every gable, lattice bands and '
'a pointed Gothic opening in the front. It stands south of the house. The house has two tall box columns and pierced arches '
'between them.',
accn='503 West Commerce Street, at Long Street. A private home: look from the public street and sidewalk only. The survey '
'photograph of the barn has no date.',
links=[MD(23545),MD(41689,'State inventory record for the barn, with photograph'),PROP(23545)],
builder='Dr. George Augustus Sykes',archw='The National Register form gives Dr. George Augustus Sykes as builder and architect.',
brick='?',stars='3'),

N('st-johns-episcopal-aberdeen','St. John\'s Episcopal Church','Aberdeen','ms','worship','standing',33.82562,-88.54797,'exact','view','walk','','1851–1853',
'A Gothic Revival church designed by the parish\'s own rector, Joseph Holt Ingraham, and built under his eye from 1851 to 1853 (the state '
'inventory says 1851 to 1854). The National Register form counts it as one of only twelve Gothic Revival churches from before the Civil War left in Mississippi.',
look='A brick church with a massive square tower serving as the entry, and pointed arches over the doors, windows and louvers. The '
'present steeper roof replaced a low one in the 1870s. State survey photographs show rich stained glass.',
accn='402 West Commerce Street. No page giving service times or visiting was read: look from the street.',
links=[MD(23249),DIST(118,'North Aberdeen')],
arch='Joseph Holt Ingraham',archw='The National Register form for the North Aberdeen district says the rector, Joseph Holt Ingraham, designed it and supervised the building.',
brick='?',stars='3'),

N('leftwich-house-aberdeen','Leftwich House','Aberdeen','ms','mansion','standing',33.82052,-88.55119,'exact','view','walk','','1883',
'A Second Empire house of 1883 on South Franklin Street, the stretch called Silk Stocking Row. The state inventory calls the style '
'rare in Mississippi.',
look='A yellow frame house with a three-story corner tower under its own tall red mansard cap, red mansard roofs over the whole house, round-headed windows, '
'bay windows and a long porch on many-sided posts, behind a white picket fence. The nearby Wicks House at 413 is another '
'Second Empire house with a tower.',
accn='503 South Franklin Street. A private home: look from the sidewalk.',
links=[MD(23294),DIST(119,'South Central Aberdeen')],
brick='some',bcol='red',stars='4'),

N('adams-french-house-aberdeen','Adams-French House (old Masonic Temple)','Aberdeen','ms','mansion','standing',33.82840,-88.54406,'exact','view','walk','','1856',
'A Greek Revival house begun in 1856. By local tradition Col. John Cox built it for his daughter Mary and her husband Robert '
'Adams; another account says Adams built it as his own home. The Freemasons bought it in 1933 and met in it as their temple from '
'about 1941 until 2002. A fire in June 2006 damaged the roof (a newspaper reported that day that the house was destroyed), and it '
'was restored over two years.',
look='A tall house on a raised basement at one of the highest points in town, with four pairs of fluted Ionic columns, little iron '
'balconies at the upper windows and four brick chimneys on the sides.',
accn='North Meridian Street at Marshall Street. Private property: look from the street.',
links=[MD(23607),PROP(23607),L('ArtDaily: the Adams French mansion, its fire and restoration','https://artdaily.com/news/140491/The-historic-Adams-French-mansion-in-Aberdeen--Mississippi-is-up-for-sale'),L('Picayune Item: blaze damages historic Aberdeen home (2006)','https://picayuneitem.com/?p=47689')],
builder='J. A. Pate and J. B. Taylor',archw='A Picayune Item report of the 2006 fire names J. A. Pate and J. B. Taylor as the builders.',
brick='some',bcol='red',stars='3'),

N('aberdeen-national-guard-armory','Old National Guard Armory','Aberdeen','ms','gov','standing',33.82494,-88.55210,'exact','view','drive','','1938',
'An armory of 1938 that housed Company G of the 155th Infantry until the company was called up in November 1940. It has since been '
'used by the city parks and recreation department.',
look='A white Art Moderne front with flat bands, a stepped center block over the door and a curved drill-hall roof behind.',
accn='611 West Commerce Street. City property: look from the street.',
links=[MD(23552)],
brick='no',bcol='maybe',stars='2'),

N('evans-memorial-library-aberdeen','Evans Memorial Library','Aberdeen','ms','library','standing',33.82630,-88.54880,'exact','open','walk','','1939',
'Aberdeen\'s public library, a Neoclassical building of 1939. The city says its genealogy and local history collections draw '
'visitors from every state.',
look='A one-story red brick front with the name cut across the top of a slightly raised center, a white doorway with a broken '
'pediment and panels of glass block beside the door.',
accn='105 North Long Street (662-369-4601). No page giving the library\'s own opening hours was read.',
hours='?',
links=[CITY('evans-memorial-library','City of Aberdeen: Evans Memorial Library'),MD(23585)],
brick='yes',bcol='red',stars='2'),

N('newberger-park-library-aberdeen','Old library in Newberger Park (the Black public library)','Aberdeen','ms','library','standing',33.82993,-88.54833,'exact','view','drive','','1939',
'The library for Aberdeen\'s Black residents in the years of segregation, built in 1939 in Newberger Park, the town\'s first park for '
'Black people, with money raised by Dr. R. E. Woodruff and Dr. W. A. Evans. After desegregation it was used by American Legion '
'Post 231. The state inventory records an update in 1953, perhaps when the back wing was added.',
look='A small one-story side-gabled building on brick piers, covered in asbestos shingles, with its old six-over-six windows, a '
'little gabled porch and high small windows in the side walls. It is plain; the story is the reason to come.',
accn='Near North Long Street, listed by the state at 105. See it from the street; its present use was not checked.',
links=[MD(2145915243)],
brick='?',stars='2'),

N('old-aberdeen-cemetery','Old Aberdeen Cemetery','Aberdeen','ms','burial','standing',33.81318,-88.53988,'site','public','walk','cemeteries','1838',
'The town\'s old burying ground, in use since 1838. The city\'s page says some of its most intricate monuments were carved by the '
'brothers Richard and Cornelius Miller, and that many early settlers and Civil War soldiers lie here.',
look='Old carved headstones and tall monuments under scattered trees, and family plots with their own fences and curbs.',
accn='Off Whitfield Street. The city\'s page says it is open every day from dawn to dusk for self-guided tours (662-369-9440).',
hours='Daily, dawn to dusk',
links=[CITY('old-aberdeen-cemetery','City of Aberdeen: Old Aberdeen Cemetery'),MD(23641)],
brick='?',stars='3'),

N('amory-regional-museum','Amory Regional Museum (Gilmore Sanitarium)','Amory','ms','inst','standing',33.97825,-88.48184,'exact','open','drive','','1916',
'A 22-bed hospital built in 1916 by Ellie Davidson Gilmore and his wife Virginia. It served as Amory\'s main hospital until 1961, '
'then as a nursing home, and opened as a museum in 1976.',
look='Two stories of porches behind a tall entry with columns and a pediment, seen in the state\'s older photographs of the '
'sanitarium.',
accn='715 South Third Street. The museum\'s own hours could not be read: ask before going.',
hours='?',
links=[L('Historical marker: Gilmore Sanitarium','https://www.hmdb.org/m.asp?m=102610'),MD(23774)],
brick='?',stars='2'),

N('park-hotel-amory','Park Hotel','Amory','ms','hotel','standing',33.98517,-88.48873,'exact','view','walk','','1926',
'A four-story brick hotel put up in 1926, a landmark of Amory\'s Main Street.',
look='Red brick, with round-headed top windows under moulded white hoods, small iron '
'balconies, a heavy white cornice and a parapet lettered with the name and year. The photographs read are from 2017, with shops '
'and striped awnings at street level.',
accn='105–107 Main Street. Private building: see it from the sidewalk. What it is used for now was not checked.',
links=[MD(37783,'Mississippi historic resources inventory record, with photographs')],
brick='yes',bcol='red',stars='3'),

N('windows-of-amory-first-christian-church','The Windows of Amory (old First Christian Church)','Amory','ms','worship','standing',33.98802,-88.48938,'exact','view','walk','','1926',
'The First Christian congregation, organized in 1888, built this church in 1926. It is believed to be the oldest church building in '
'the city. A later congregation left it empty, and a local group bought it in 2010 to make it a center for the arts and events.',
look='A tall front of dark red brick with a battlemented top, two big round-headed windows and a white fanlit door at each side '
'up its own flight of steps. It was recorded in 2013 as keeping its stained glass and a 14-foot tin ceiling.',
accn='212 Third Avenue, at Third Street. See it from the street; whether it is open for events now was not checked.',
links=[MD(23777),L('Preservation in Mississippi: The Windows of Amory (2013)','https://misspreservation.com/2013/01/22/former-first-christian-church-the-windows-of-amory/'),L('WCBI: oldest church building in Amory to get makeover','https://wcbi.com/?p=154103')],
brick='yes',bcol='red',stars='3'),

N('amory-post-office-mural','Amory Post Office and its mural','Amory','ms','post','standing',33.98588,-88.48850,'exact','view','walk','','1937',
'A post office built in 1937 under Louis A. Simon, Supervising Architect of the Treasury. In 1939 John McCrady painted a mural for '
'the lobby under the Treasury\'s art program, "Amory, Mississippi, 1889", showing the town\'s main street in that year.',
look='A red brick Colonial Revival building with a gabled slate roof, a square white cupola and a carved eagle over the door. The '
'mural hangs in the lobby above the postmaster\'s office door.',
accn='Third Street at First Avenue. A working post office; the lobby is where the mural is. Lobby hours were not checked.',
links=[MD(23772),PROP(23772)],
arch='Louis A. Simon',archw='The state inventory: designed and built under the direction of Louis A. Simon, Supervising Architect of the Treasury.',
brick='yes',bcol='red',stars='2'),

N('suggs-pottery-kiln-smithville','Suggs Pottery kiln','Smithville','ms','industry','ruins',34.08250,-88.33966,'exact','view','drive','','',
'A round brick pottery kiln, left from the stoneware works of the Suggs family at Smithville. William D. Suggs (1878–1945) ran the '
'pottery, and his daughter Verna worked in it with him before she and her husband opened their own in Amory in 1949. When the kiln '
'was built is not on any page read.',
look='A low round kiln of brick bound with bands, with arched fire mouths all round its foot, a doorway, and bushes growing on '
'top. State photographs of 2011 show the inside glazed by years of firing, its floor strewn with fallen brick.',
accn='It stands in a mown yard beside a country road, on private land: look from the road and do not go in without the owner\'s '
'permission. The aerial pictures show it from above only with the leaves off.',
links=[MD(23857,'Mississippi historic resources inventory record, with photographs'),L('Knowitall (South Carolina ETV): Verna Suggs Duncan','https://knowitall.org/series/verna-suggs-duncan')],
brick='some',bcol='mixed',stars='4'),

N('cedarwyke-plantation-house','Cedarwyke and its brick outbuildings','Aberdeen vicinity','ms','farm','standing',33.70702,-88.45309,'exact','view','drive','','1852–1854',
'A Greek Revival plantation house of 1852 to 1854 off US 45 near Hamilton, south of Aberdeen. The state survey calls it very '
'intact and records two brick dependencies beside it: a two-story kitchen with what it calls servants\' quarters above, and a '
'brick smokehouse with a potato house (a separate record dates the kitchen to about 1835). A log cabin of about 1845 associated with George and Elizabeth Ross has been moved here.',
look='A tall white clapboard house, two rooms deep, with a tall portico on square columns and four outside brick chimneys. The red brick kitchen has '
'two floors of shuttered windows; the smokehouse carries a little cupola.',
accn='Private property: look only from the public road, and how much shows from there was not checked. Do not go up the drive '
'without an invitation.',
links=[MD(23728,'Mississippi historic resources inventory record, with photographs'),MD(2145901448,'State inventory record for the brick kitchen')],
brick='some',bcol='red',stars='3'),
]

PIN_NOTES={
'downtown-aberdeen':'The pin is on Commerce Street in the middle of the business blocks.',
'aberdeen-old-post-office-courthouse':'The state inventory point; on the aerial of July 2025 it lies on the building\'s roof.',
'aberdeen-city-hall':'The state inventory point; on the aerial of July 2025 it lies on the building\'s roof.',
'elkin-theatre-aberdeen':'The state inventory point, on the north side of Commerce Street; the aerial of July 2025 shows the roof there.',
'magnolias-aberdeen':'The state inventory point lay in the lawn; the pin is moved to the house seen on the aerial, with its two small outbuildings behind.',
'sunset-hill-aberdeen':'The state inventory point lay in the trees north of the house; the pin is moved to the roof seen on the aerial of July 2025.',
'old-homestead-gothic-barn-aberdeen':'The state inventory point, on the house roof. The barn is to the south, about 55 m behind it.',
'st-johns-episcopal-aberdeen':'The state inventory point at the church on Commerce Street, checked on the aerial of July 2025.',
'leftwich-house-aberdeen':'The state inventory point; on the aerial of July 2025 it lies on the house.',
'adams-french-house-aberdeen':'The state inventory point; on Esri satellite pictures it lies on the roof of the house.',
'aberdeen-national-guard-armory':'The state inventory point; on the aerial of July 2025 it lies on the drill hall roof.',
'evans-memorial-library-aberdeen':'The state inventory point; on the aerial of July 2025 it lies on the building.',
'newberger-park-library-aberdeen':'The state inventory point; Esri satellite pictures show a small building there.',
'old-aberdeen-cemetery':'The state inventory point, among the graves seen on Esri satellite pictures.',
'amory-regional-museum':'The state inventory point; on the aerial of July 2025 it lies on the museum building.',
'park-hotel-amory':'The state inventory point; USDA aerials of 2021, 2023 and 2025 show the tall building there.',
'windows-of-amory-first-christian-church':'The state inventory point; on the aerial of July 2025 it lies on the church roof.',
'amory-post-office-mural':'The state inventory point; USDA aerials of 2021, 2023 and 2025 show the building there.',
'suggs-pottery-kiln-smithville':'Placed on the round kiln seen on Esri satellite pictures with the leaves off, a few yards from the state inventory point.',
'cedarwyke-plantation-house':'On the main house roof seen on the aerial of July 2025, with the two red-roofed outbuildings beside it.',
}
