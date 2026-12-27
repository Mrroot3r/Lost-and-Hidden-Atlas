#!/usr/bin/env python3
# Barren County, Kentucky (Glasgow, Cave City, Park City and the roads between), batch ky_gzvn, December 27, 2026. Sources:
# National Register records and forms from the Park Service, the Historical Marker Database, ExploreKYHistory, the Kentucky
# archaeology pages, the towns' and owners' own pages, the Bowling Green Daily News, Kentucky Living, Livability, Roadside
# America and Cinema Treasures. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
CBD=FORM('68256bc2-890b-4d0a-9283-1e5195a49436','National Register form, Glasgow Central Business District (PDF)')
CBD2=FORM('3d16e9d6-8a8d-42a3-a1a9-f043ad3adc3b','National Register form, district enlargement (PDF)')
NRACE=FORM('374b95d8-2074-48b8-8e6f-1fab8de414b8','National Register form, North Race Street district (PDF)')
SWG=FORM('6e6bdbe8-2175-4c2a-be25-9b732ae95046','National Register form, Southwest Glasgow district (PDF)')

BATCH={'key':'ky_gzvn','label':'Kentucky: Barren County','added':'2026-12-27 08:48'}

PLACES=[
N('wigwam-village-no-2-cave-city','Wigwam Village No. 2','Cave City','ky','hotel','standing',37.14498,-85.94525,'exact','open','drive','','1937',
'A motel of concrete tepees, built in 1937 by Frank Redford, who came from nearby Horse Cave. Redford got the idea from a '
'lunch stand shaped like a tepee in Long Beach, California, built the first village at Horse Cave and then this one, and seven '
'villages followed in the end. Roadside America calls this the oldest of the three that survive. New owners reopened it in '
'March 2021 and had the big neon sign relit that May.',
look='Fifteen sleeping rooms, each its own white tepee with a red zigzag and four metal poles at the top, stand in an arc round a lawn. '
'In front is the big one, 52 feet tall and about 35 feet across, which held the office and gift shop, with two small ones that '
'were the restrooms. They are steel frames covered in a stucco like concrete.',
hook='Eighteen concrete tepees from 1937, and you can still sleep in one.',
accn='On US 31W (601 North Dixie Highway) at the north end of town. It is a working motel: rooms by booking, and Roadside America says it '
'is free to look. The rooms themselves are for guests.',
hours='Motel rooms by booking; the motel’s own site says its concession stand is open nightly from 6 to 9 p.m.',
links=[REC('88000180'),FORM('6307d689-f75a-4e4e-a2b3-a5ba38dfa65d'),L('Historic Wigwam Village No. 2','https://historicwigwamvillage.com'),
L('Bowling Green Daily News, 2021','https://bgdailynews.com/?p=540652'),L('Roadside America','https://www.roadsideamerica.com/attract/KYCAVwigwam.html')],
arch='Frank Redford',archw='The National Register form names Frank Redford as architect and builder',brick='no',stars='4'),

N('bells-tavern-ruins-park-city','Bell’s Tavern ruins','Park City','ky','tavern','ruins',37.09184,-86.04989,'exact','public','walk','','1820s–1861',
'The stone shell of an inn that was never finished. William Bell’s first tavern here, built in the 1820s by people held in slavery, was a stagecoach '
'stop between Louisville and Nashville and the gateway to Mammoth Cave. Henry Clay, Jenny Lind and the Prince of Wales are among the guests it claimed. It burned in '
'1858. Bell’s widow, Maria, and George Proctor began a far larger stone inn in 1860, and the Civil War stopped it. The National Register '
'form differs: it has a grandson begin the stone inn, and the depression of the 1890s stop it.',
look='Roofless walls of coursed limestone, laid dry, on a high basement, with golden dressed stone at the corners, in the arches and along the water '
'table. The rows of windows have low arched tops, and blocks tooled for the job still lay about unused when it was surveyed.',
hook='A grand stone hotel for Mammoth Cave that never opened its doors.',
accn='In Bell’s Tavern Park, a city park on Old Dixie Highway (KY 255) by the railroad. The town’s own page says the ruins can be '
'explored. The park is also the town end of the Mammoth Cave Railroad Bike and Hike Trail, and the Bell-Proctor Cemetery is close by. '
'The walls are old and open to the weather, so keep off them.',
th=[37.09136,-86.05060],thn='park parking lot southwest of the ruins',conf='mixed',
links=[REC('87000169'),FORM('934c8ae2-fe2d-41fc-b100-fe641a6a49dd'),HM(96715,'Bell’s Tavern marker'),
L('Park City: things to do','https://visitparkcityky.com/play'),L('Kentucky Archaeological Survey: History Set in Stone (PDF)','https://www.kentuckyarchaeologicalsurvey.org/wp-content/uploads/2020/06/History-Set-in-Stone-Bells-Tavern-Barren-County.pdf'),
L('ExploreKYHistory: Bell’s Tavern','https://explorekyhistory.ky.gov/items/show/915')],
name2='Belle’s Tavern',brick='no',stars='4'),

N('renfro-hotel-park-city','Renfro Hotel (Grand Victorian Inn)','Park City','ky','hotel','standing',37.09210,-86.04823,'exact','view','drive','','1903',
'A brick hotel for people on their way to Mammoth Cave. The National Register form says Schyler Renfro built it in 1903, '
'took a Mr. Mentz as partner, and that it became the Fishback Hotel in 1928. The Bowling Green Daily News dates the first building to '
'1885. It was later a boys’ school and a nursing home, and after a long restoration it opened as an inn in August 2015.',
look='Two stories with a one-story porch on columns that wraps the front, a triple-arched window in the gable of the projecting center, '
'a dentiled wooden cornice and finials on the roof.',
accn='At 5 Old Dixie Highway, seen from the road, a short walk east of the Bell’s Tavern ruins. Whether the inn takes guests now was '
'not confirmed.',conf='mixed',
links=[REC('83002543'),FORM('2693fcb8-111c-44a9-bd55-b4d848e2c2b5'),L('Bowling Green Daily News, 2015','https://bgdailynews.com/?p=403091')],
builder='Schyler Renfro',archw='The National Register form names Schyler Renfro as builder and first owner',brick='?',stars='3'),

N('rock-cabin-camp-cave-city','Rock Cabin Camp','Cave City','ky','hotel','standing',37.13508,-86.03817,'exact','view','drive','','1928',
'A tourist camp from the first years of driving to Mammoth Cave: nine limestone cabins, each with its own parking spot, put up in 1928. '
'Francis Marion Self is remembered as the first owner. The house in front was a café and souvenir shop, and there was a '
'filling station. Trade fell away after Interstate 65 opened in 1965.',
look='Small cabins in a half circle, their limestone laid to look like fieldstone, with bright yellow eaves and trim. The first has an arched porch and a cross '
'worked in brick in the gable. The stone gateposts still mark the way in, though the arch over them is gone.',
accn='At 5091 Mammoth Cave Road, five miles west of downtown Cave City. It is private and has been run as a campground with '
'cabins: look from the road, or book a stay.',
links=[REC('100001418'),FORM('e1644f37-19cc-4b63-8d20-09d2f2b64b03')],brick='?',stars='3'),

N('diamond-caverns-park-city','Diamond Caverns','Park City','ky','rock','standing',37.11633,-86.06187,'exact','open','walk','','1859',
'A show cave open since 1859. On July 14 of that year an enslaved man was lowered into a pit on Jesse Coats’s farm and took the '
'glittering calcite for diamonds. A wedding party made the first public tour five weeks later. The state marker calls it the '
'second-oldest show cave in Kentucky and the fourth-oldest in the country that has been visited without a break.',
look='Tall columns, thin drapery and flowstone in a passage with 350 steps, some of them concrete from 1924. The '
'lodge burned in December 1936, and a tornado in March 1976 took off the north end of the one built after it.',
accn='At 1900 Mammoth Cave Parkway (KY 255), a mile and a half north of Interstate 65. The cave is seen only by a paid tour of about an hour, half a mile round trip. '
'The old railroad grade to Mammoth Cave, now a trail, passes nearby.',
hours='Daily: 9–5 March 20–August 31, 9–4 September and October, 10–4 November 1–March 19. Closed Thanksgiving, December 24 and 25.',
th=[37.11611,-86.06233],thn='parking lot in front of the lodge',
links=[HM(96712,'Diamond Caverns marker'),L('Diamond Caverns: hours','https://www.diamondcaverns.com/?p=357'),L('Diamond Caverns: history','https://www.diamondcaverns.com/?p=19')],
brick='no',stars='3'),

N('cave-city-rail-district','Cave City commercial district','Cave City','ky','town','standing',37.13833,-85.95861,'site','public','walk','','1853–early 1900s',
'Two blocks of brick stores on Broadway beside the railroad. Cave City was laid out in 1853 after four Louisville speculators bought the land. They '
'expected both the Louisville and Nashville Railroad and the crowds for Mammoth Cave. The town now calls these blocks the Rail District.',
look='The Peoples Bank corner at 101 Broadway, first the H. Y. Davis Bank, has bricks stepped out in rows under the cornice. A covering that '
'hid its upper floor has come off, though its metal corner bay is gone. The Old Dixie Garage is another of the 17 buildings on the National Register.',
accn='See it from the sidewalks of Broadway between First and Second Streets. The shops keep their own hours.',
links=[REC('83002529'),FORM('66a30186-bbbf-4701-bd72-cecd33e64912'),L('Cave City: Rail District','https://cavecity.com/raildistrict')],brick='?',stars='2'),

N('fort-williams-glasgow-ky','Fort Williams','Glasgow','ky','fort','ruins',36.99779,-85.92585,'exact','public','walk','','1863',
'Union earthworks dug in 1863 to guard the railroad depot and the town against raiders. On October 6 of that year '
'Colonel John M. Hughs and the 25th Tennessee surprised the garrison, burned part of the fort and took more than 200 horses. The '
'state marker counts 142 prisoners. The marker at the fort says 226, with nine Union soldiers killed.',
look='A bank and ditch about 1,200 feet around, with the gun positions, trenches and entrances still plain on top of the hill, and graves on '
'every side.',
accn='At the back of the Glasgow Municipal Cemetery, reached by Fort Williams Way off Cross Street. The city owns it. The cemetery drive '
'circles the banks. Walk round the earthworks and not over them.',conf='mixed',
links=[REC('75000732'),HM(88142,'Fort Williams marker at the fort'),HM(39405,'Fort Williams state marker')],
builder='M. D. McAlester',archw='The National Register form says it was built under Captain M. D. McAlester',brick='no',stars='3'),

N('glasgow-municipal-cemetery-ky','Glasgow Municipal Cemetery','Glasgow','ky','burial','standing',36.99678,-85.92015,'site','public','walk','','after 1865',
'Glasgow’s third burying ground, started by the Odd Fellows in the building boom after the Civil War and taken over by the city in the early '
'1900s. The old part is a Victorian park, laid out for carriage rides and strolls. General Joseph H. Lewis, who led the Confederate '
'Orphan Brigade, is buried here.',
look='Stone entrance gates, curving drives and family plots edged in stone. The limestone columns of the veterans memorial came off the front '
'of the New Farmers National Bank on the courthouse square.',
accn='The entrance is on the east side, by Leslie Avenue. Fort Williams, a Civil War earthwork, is at the back. No page giving gate hours was read, so go in '
'daylight.',
links=[HM(71563,'Glasgow Municipal Cemetery marker'),HM(39405,'Fort Williams state marker')],brick='?',stars='2'),

N('glasgow-ky-courthouse-square','Glasgow courthouse square','Glasgow','ky','town','standing',36.99560,-85.91225,'site','public','walk','','1799–1942',
'The center of a town planned in 1799 beside the Big Spring. The oldest store fronts are from about 1869, and a fire in 1900 cleared a whole '
'block that was rebuilt in brick. The courthouse in the middle dates from 1960.',
look='On West Main Street, the old grocery at 133 became the Trigg movie theater in 1923 and wears a front of black and white glass. The Morris '
'Building, two old banks and the Spanish-style Plaza Theatre are all within a block. The Harlow Hatchery of 1936 has a stone in the '
'parapet cut with its name and date.',
accn='See it from the public sidewalks round Main, Green, Washington and Race Streets, with street parking and small lots.',
links=[REC('93000051'),CBD,CBD2],brick='some',bcol='mixed',stars='3'),

N('confederate-monument-glasgow-ky','Confederate Monument','Glasgow','ky','curio','standing',36.99556,-85.91250,'site','public','walk','','1905',
'A bronze soldier at parade rest on a limestone pedestal, put up on the courthouse lawn in 1905 by the Kentucky Women’s Monumental '
'Association and a Confederate veteran, John A. Murray. The city’s page says Barren County had seven men on the Confederate roll of '
'honor, more than any other county in Kentucky.',
look='Below the soldier the stone reads “C.S.A. Our Confederate Dead 1861-1865.”',
accn='On the lawn of the Barren County Courthouse, open from the sidewalk.',
links=[REC('97000717'),FORM('30a746f0-6325-4ce1-aa49-b86d194ca82f'),L('City of Glasgow: Confederate Monument','https://cityofglasgow.org/?p=14957')],brick='no',stars='1'),

N('plaza-theatre-glasgow-ky','Plaza Theatre','Glasgow','ky','theatre','standing',36.99607,-85.91099,'exact','open','walk','','1934',
'A Spanish Revival movie palace in a county seat, opened in 1934 by Bruce Aspley. Cinema Treasures says building began in 1930, that the '
'doors opened on August 23, 1934, with The Cat’s-Paw, and that it held 1,500. The city bought the closed theater in 2001 and '
'reopened it in 2005 for live shows, with 1,020 seats.',
look='A tan brick front with a curving gable and set-in tiles, the first marquee and “Plaza Theatre” sign, and a ticket booth that stands by '
'itself, eight-sided, in wood and glass. The auditorium was made to look like an open courtyard at night.',
accn='At 115 East Main Street, a block east of the square. The front can be seen at any time, and the inside at a show.',hours='?',
links=[CBD,L('Plaza Theatre: about','https://glasgowplazatheatre.squarespace.com/about'),L('Cinema Treasures','https://cinematreasures.org/theaters/9658')],
arch='Dixon Rapp',archw='Cinema Treasures names Dixon Rapp, a local architect',brick='no',bcol='buff',stars='3'),

N('morris-building-glasgow-ky','Morris Building','Glasgow','ky','shop','standing',36.99492,-85.91258,'exact','view','walk','','1890s',
'The dry goods store of Emmanuel Morris, grandfather of the New York Times columnist Arthur Krock, on the corner where the square meets South Green Street. The '
'district form says it stands on the site of the town’s slave auctions.',
look='The busiest front on the square, all in patterned brick: a stepped parapet, piers that end in little turrets, a scalloped cornice and a fan of brick over the '
'middle window. The iron and prism-glass store front came from the Mesker works in Evansville. Some windows are filled in.',
accn='At 100 South Public Square. It is a private building: look from the sidewalk.',
links=[REC('83002538'),FORM('583da644-564f-4733-b8bb-fac31a9e0286'),CBD2,HM(87980,'Home of Arthur Krock marker')],
brick='no',bcol='buff',stars='3'),

N('third-national-bank-glasgow-ky','Third National Bank','Glasgow','ky','bank','standing',36.99596,-85.91169,'exact','view','walk','','1903',
'A corner bank with a turret, at East Main and North Green. The district form dates it to 1903. An earlier survey put it in '
'the 1800s. The bank failed in the Depression, and the building has been stores since.',
look='Over the corner door is a round turret covered in pressed tin stamped to look like stone. The brick walls have stone lintels and sills, with '
'rows of stepped-out brick and a metal cornice above.',
accn='At 101 to 103 East Main Street, facing the square. Look from the sidewalk.',conf='mixed',
links=[REC('83002548'),FORM('04897059-b235-4adf-a08b-d763903b520a'),CBD],brick='?',stars='3'),

N('first-national-bank-glasgow-ky','First National Bank','Glasgow','ky','bank','standing',36.99639,-85.91266,'exact','view','walk','','c.1869',
'The oldest building in the first historic district on the square, put up about 1869 for the Deposit Bank, which became the First '
'National Bank in 1892.',
look='Red brick, two stories, each upper window set in its own recessed panel under a metal hood, with a bracketed metal cornice.',
accn='At 143 West Main Street on the north side of the square. Look from the sidewalk.',
links=[REC('83002531'),FORM('3ede9d94-eb70-4f46-9ea0-668dc34095e4'),CBD],brick='yes',bcol='red',stars='2'),

N('old-post-office-glasgow-ky','Old Glasgow Post Office','Glasgow','ky','post','standing',36.99539,-85.91379,'exact','view','walk','','1918',
'A federal post office of 1918, later the offices of the Barren County Board of Education. The National Register form calls it the best '
'Colonial Revival building in the city.',
look='A square brick block with a balustrade along the roof. The tall windows sit in round-arched recesses, and the door has a pediment with dentils and '
'flat columns at its sides.',
accn='At 202 West Washington Street, a block west of the square. Look from the sidewalk.',
links=[REC('83002549'),FORM('62bff881-3a2b-4016-9a41-7bc728a133ab')],brick='?',stars='2'),

N('first-presbyterian-church-glasgow-ky','First Presbyterian Church','Glasgow','ky','worship','standing',36.99428,-85.91123,'exact','view','walk','','c.1853',
'The oldest church building in Glasgow, a small brick Gothic church of about 1853. The congregation formed around 1802 and built its first '
'church, of logs, on the same lot. The town’s first graveyard was behind it until the late 1920s, when the graves were moved.',
look='Windows and doors under wide, flattened Tudor arches, brick pilasters along the sides and a wooden bell tower.',
accn='At East Washington Street and Broadway, with a state marker on the lawn. Interior not checked.',
links=[REC('83002532'),FORM('f54b751c-7956-4bc9-bbac-7c6f4b4499f8'),HM(88133,'First Presbyterian Church marker'),HM(71563,'Glasgow Municipal Cemetery marker')],
brick='?',stars='3'),

N('museum-of-the-barrens-glasgow-ky','Museum of the Barrens (Kentucky Pants factory)','Glasgow','ky','industry','standing',36.99694,-85.91266,'exact','open','walk','','c.1925–1928',
'A pants factory of the 1920s, closed in the 1980s and opened in 2001 as the South Central Kentucky Cultural Center. The museum fills '
'three floors with a country store, a schoolroom, a rebuilt cabin and a doctor’s office. The Water Street underpass beside it was '
'built of stone in 1914.',
look='A long red brick block with parapets at the narrow ends and rows of large square windows, those on the ground floor in glass block.',
accn='At 200 West Water Street, a block north of the square, with its own parking lot. A 2006 article gave the hours as weekdays and Saturday, '
'free. Check before you go.',hours='?',
links=[CBD,CBD2,L('Kentucky Living, 2006','https://www.kentuckyliving.com/news/museum-of-the-barrens-preserves-south-central-kentucky-history')],
brick='yes',bcol='red',stars='2'),

N('spotswood-house-glasgow-ky','Spotswood House','Glasgow','ky','house','standing',36.99882,-85.91219,'exact','view','walk','','c.1800–1815',
'A brick house from Glasgow’s first years, which the National Register form calls probably the most architecturally important house in '
'town. The form gives it to William T. Bush, between 1810 and 1815. A later account calls it the Spotswood House, built by Alexander '
'Spotswood around 1800. It was restored between 2007 and 2009.',
look='A Federal house in Flemish bond brick, with walls 14 to 18 inches thick. A Greek Revival side was added later, when a second front door took '
'the place of an end chimney.',
accn='At 309 North Race Street, on the corner of Front Street, set back in trees. It is a private home: look from the street only.',conf='mixed',
links=[REC('83002539'),NRACE,L('Livability: Spotswood House','https://livability.com/?p=14551')],name2='William T. Bush House',brick='?',stars='3'),

N('christopher-tompkins-house-glasgow-ky','Christopher Tompkins House','Glasgow','ky','house','standing',37.00068,-85.91098,'exact','view','walk','','1816',
'Judge Christopher Tompkins built the ground floor in 1816 and taught law to students here. One of them, Stephen Logan, went on to be '
'Abraham Lincoln’s law partner.',
look='The two ages show in the brick: Flemish bond below, plainer common bond in the second story, added some years later. The front door has a '
'fanlight and sidelights.',
accn='At 501 North Race Street. It is a private home behind trees: look from the street only.',
links=[REC('83002539'),NRACE],builder='Christopher Tompkins',archw='The National Register form names Christopher Tompkins as builder',brick='?',stars='2'),

N('hall-place-glasgow-ky','Hall Place','Glasgow','ky','house','standing',36.99377,-85.91358,'exact','view','walk','','1852',
'Judge Christopher Tompkins had this house built in 1852 for a daughter, Theodosia, and her husband, Dr. James Hall. The house’s own history '
'says enslaved people made the brick on the lot. It has been the Rainbow Inn, an antique shop and a bed and breakfast. '
'The same history tells of a cave under the library, the Underground Railroad and a visit by Lincoln, which no other source read bears out.',
look='A plain Greek Revival brick house with the hall at one side and a dentiled, pedimented front door.',
accn='At 313 South Green Street, two blocks south of the square. Private: look from the sidewalk, or ask about rooms.',
links=[REC('83002547'),SWG,L('City of Glasgow: 1852 Hall Place (PDF)','https://cityofglasgow.gov/wp-content/uploads/2023/02/1852-Hall-Place.pdf')],
brick='?',stars='2'),

N('seven-gables-glasgow-ky','Seven Gables','Glasgow','ky','house','standing',36.99141,-85.91606,'site','view','walk','','c.1860',
'A Gothic cottage built about 1860 by Wilburn Bybee. The National Register form calls it the only true Gothic house in Barren County.',
look='Board-and-batten walls, diamond-paned windows, and gables edged with fancy cut boards, each ending in a spike. The one-story porch has '
'the same lacework.',
accn='At 605 South Green Street, set back from the road behind trees. It is a private home: look from the street only.',
links=[REC('83002547'),SWG],builder='Wilburn Bybee',archw='The National Register form says it was constructed about 1860 by Wilburn Bybee',brick='no',stars='3'),

N('ralph-bunche-historic-district-glasgow-ky','Ralph Bunche Historic District','Glasgow','ky','town','standing',36.99125,-85.91153,'site','public','walk','','1900–1964',
'The historic Black neighborhood of Glasgow, which grew from a few homes on Saw Dust Trail, now Sam Terry Avenue, around 1900. It takes its '
'name from the all-grades Black school of 1950, which closed in 1964 when the town’s schools were joined.',
look='Small wood houses, most of the 1920s to the 1950s. Johnson Chapel on East Brown Street, begun in 1924, is a wood church with a corner '
'tower and pointed windows. The old planing mill at 400 East College Street is one of the few large buildings.',
accn='Public streets south of downtown, east of South Lewis Street. The houses are private homes.',
links=[REC('04000247'),FORM('4a2f5f67-65c3-4c5c-9184-f831a8b02cb8')],brick='?',stars='2'),
]

PIN_NOTES={
'wigwam-village-no-2-cave-city':'On the big central tepee, plain on the satellite picture with the arc of small ones behind it.',
'bells-tavern-ruins-park-city':'On the roofless stone walls, which show clearly on the satellite picture.',
'renfro-hotel-park-city':'On the large house at the street address, matched on the satellite picture.',
'rock-cabin-camp-cave-city':'On the arc of small cabins behind the green-roofed front house, seen on the satellite picture. The longitude printed in the National Register form is a slip.',
'diamond-caverns-park-city':'On the visitor lodge beside the parking lot, seen on the satellite picture.',
'cave-city-rail-district':'The National Register point, on Broadway in the middle of the two blocks.',
'fort-williams-glasgow-ky':'In the middle of the earthwork, whose outline is plain on the satellite picture.',
'glasgow-municipal-cemetery-ky':'At the entrance drive, seen on the satellite picture. The graves run a quarter of a mile west of it.',
'glasgow-ky-courthouse-square':'Between the courthouse and the east side of the square.',
'confederate-monument-glasgow-ky':'The National Register point on the courthouse lawn. The statue is too small to pick out on the satellite picture.',
'plaza-theatre-glasgow-ky':'On the theater at the street address, matched on the satellite picture.',
'morris-building-glasgow-ky':'On the corner building at the street address, matched on the satellite picture.',
'third-national-bank-glasgow-ky':'On the building at the corner of East Main and North Green Streets, whose corner turret shows on the satellite picture.',
'first-national-bank-glasgow-ky':'From the street address on the north side of the square, a few steps from the National Register point.',
'old-post-office-glasgow-ky':'On the square hipped-roof building at the street address, seen on the satellite picture.',
'first-presbyterian-church-glasgow-ky':'On the church at the corner of East Washington Street and Broadway, from the street address and the marker.',
'museum-of-the-barrens-glasgow-ky':'On the long factory building at Race and Water Streets, seen on the satellite picture.',
'spotswood-house-glasgow-ky':'On the house in the trees at the street address, seen on the satellite picture.',
'christopher-tompkins-house-glasgow-ky':'On the house at the street address, seen on the satellite picture.',
'hall-place-glasgow-ky':'On the house at the street address, seen on the satellite picture.',
'seven-gables-glasgow-ky':'On the house at the street address, set back in trees. Its roof has crossing ridges on the satellite picture.',
'ralph-bunche-historic-district-glasgow-ky':'The National Register point, near Johnson Chapel on East Brown Street.',
}
