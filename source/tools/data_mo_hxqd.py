#!/usr/bin/env python3
# Carter County, Missouri (Van Buren, Grandin, Fremont and Big Spring), batch mo_hxqd, December 27, 2026. Sources: the
# National Register forms for Big Spring and for the Missouri Lumber and Mining Company at Grandin, the National Park
# Service's pages on Big Spring and its trails, the park's Historic Resource Study, the Southeast Missourian, KRCU Public
# Radio, the Salem News, the Missouri State Archives, University of Missouri Extension, the county's MOGenWeb cemetery
# pages, Waymarking, the Prairie Bluestem blog and Wikipedia. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
FORM=L('National Register form, Big Spring Historic District (PDF)','https://npgallery.nps.gov/GetAsset/46e0853c-4051-4018-bb77-a3d0921855b4')
MLM=L('National Register form, Missouri Lumber and Mining Company buildings (PDF)','https://npgallery.nps.gov/GetAsset/NRHP/64000398_text')
SPRING=L('National Park Service: Big Spring','https://www.nps.gov/ozar/planyourvisit/big-spring.htm')
CCC=L('National Park Service: Civilian Conservation Corps at Big Spring','https://www.nps.gov/ozar/learn/historyculture/ccc-2.htm')
HIKE=L('National Park Service: hiking trails, Ozark National Scenic Riverways','https://nps.gov/ozar/planyourvisit/hiking-in-the-ozarks.htm')
WORKS=L('National Park Service: Big Spring lodge and cabins restoration','https://home.nps.gov/ozar/planyourvisit/big-spring-lodge-and-cabins-restoration-page-2.htm')
KRCU=L('KRCU Public Radio: the fate of Midco','https://www.krcu.org/2024-01-10/the-fate-of-midco-an-ozark-boom-town')
SALEM=L('The Salem News: Midco','https://www.thesalemnewsonline.com/dent_county_life/article_52699550-8371-11ea-bc6d-cf5f28e4259c.html')

BATCH={'key':'mo_hxqd','label':'Missouri: Carter County','added':'2026-12-27 13:36'}

PLACES=[
N('grandin-mo-lumber-town','Grandin lumber town','Grandin','mo','town','standing',36.82984,-90.82657,'site','public','walk','','1888–1909',
'Built and wholly owned by the Missouri Lumber and Mining Company, which chose the valley for its deep spring-fed pond. In 1905 '
'some 1,500 people worked here, and at its peak the town had about 475 company houses. The National Register form '
'calls the mill the largest in Missouri by 1900 and one of the largest in the United States. The last logs were cut in September '
'1909, the mill moved to West Eminence, and the houses were sold off.',
look='Company houses are scattered through town. Officials had two-story houses in painted weatherboard; workers had one-story '
'board and batten cabins, some of the first ones shipped in ready made on railroad flatcars. The best group is the Sixth Street Historic '
'District, listed in 1980 as six houses in a row on the south side of the street between Oak and Ash. Several listed houses have '
'since gone, among them the company hotel at Fifth and Pine. The company office still stands at Fifth and Elm.',
accn='See it from the public streets. The houses are private homes.',
links=[MLM,W('Missouri Lumber and Mining Company'),W('Grandin, Missouri')],
builder='Missouri Lumber and Mining Company',archw='The National Register form says the company built and owned the whole town.',
brick='no',stars='3'),

N('toliver-mill-pond-grandin-mo','Toliver Pond, the Grandin mill pond','Grandin','mo','mill','water',36.83148,-90.81292,'exact','ask','walk','','1888–1909',
'The reason Grandin is where it is. This flooded sinkhole, fed by springs, held the logs for one of the largest sawmills in the '
'country. The general manager thought it could store 500,000 feet of logs, five days of sawing. When the mill closed, nearly two '
'million feet of pine was salvaged from it in 1909.',
look='A nearly round pond of about three and a half acres in the woods just east of town. The National Register form gives its depth as '
'about 60 feet. The mill buildings that stood around it are gone.',
accn='East of the city limits at Third Street. The Register form lists it as private land and no public access is advertised, so ask '
'first.',
links=[MLM,W('Mill Pond (Grandin, Missouri)')],
brick='no',stars='2'),

N('whitehall-boarding-house-grandin-mo','Whitehall, the women\'s boarding house','Grandin','mo','house','standing',36.83198,-90.82090,'exact','view','walk','','1888–1909',
'The lumber company\'s boarding house for women. Single workers in Grandin lived in one of three boarding houses, called Green Tree, '
'Rock Island and Whitehall, and paid $18 a month for room and board. It is listed on the National Register as the Mrs. Louis Bedell House.',
look='A two-story weatherboard house with a one-story wing, facing south, with a half-enclosed porch around the front and west sides. '
'The 1978 Register form counted 12 rooms and said the outside kept its original appearance.',
accn='Third and Maple Streets. A private house: look from the street.',
links=[MLM,W('Missouri Lumber and Mining Company')],
builder='Missouri Lumber and Mining Company',archw='The National Register form lists it among the buildings the company put up at Grandin.',
brick='no',stars='2'),

N('big-spring-van-buren-mo','Big Spring','Van Buren','mo','rock','standing',36.95232,-90.99405,'exact','public','walk','','state park 1924–1969',
'One of the largest springs in the country, pushing out about 286 million gallons of water a day from the foot of a dolomite cliff. Missouri bought the '
'land for one of its first state parks in 1924, and a crowd of 8,000 came when it was dedicated in July 1926. The state gave it to the '
'National Park Service, which has run it as part of the Ozark National Scenic Riverways since 1970. Chemicals dumped at the '
'Midco ironworks near Fremont once came up here.',
look='Blue water boils out of the rock under a cliff about 100 feet high and runs off as a broad stream to the Current River. The '
'Register form estimates that the water carries away 175 tons of dissolved rock a day.',
accn='National Park Service land at the end of Highway 103, four miles south of Van Buren, with parking close to the spring. The Spring '
'Branch Trail is one mile round trip.',
links=[SPRING,FORM,W('Big Spring (Missouri)')],
brick='no',stars='4',th=[36.95234,-90.99253],thn='Parking loop by the spring'),

N('big-spring-dining-lodge-mo','Big Spring Dining Lodge','Van Buren','mo','park','standing',36.94797,-90.99072,'exact','view','walk','','1934–1938',
'The centerpiece of the park that Civilian Conservation Corps Company 1710 built at Big Spring in the 1930s. It closed in the fall of '
'2014 for a long restoration. The Park Service reported the main work complete in September 2025, but in July 2026 the lodge and '
'cabins were still closed and no opening date was given.',
look='A long low building of cut stone, 31 by 122 feet, on a terrace above the spring branch, with four limestone chimneys and four '
'crossing gables. Inside are exposed ceiling beams and a large fireplace.',
accn='National Park Service land. The Spring Branch and Chubb Hollow trails pass the outside. As of the latest '
'reports, the inside was closed; call the park at (573) 323-4236.',
links=[FORM,WORKS,CCC],
arch='John Warren Teasdale',builder='Civilian Conservation Corps',
archw='The National Park Service says Civilian Conservation Corps Company 1710 built it, with John Warren Teasdale supervising the park\'s landscape design and architecture.',
brick='no',stars='3',th=[36.94792,-90.99221],thn='Lot by the playfield, west of the lodge'),

N('big-spring-ccc-cabins-mo','Big Spring CCC cabins','Van Buren','mo','park','standing',36.94700,-90.99140,'site','view','walk','','1934–1938',
'Guest cabins strung along the top of a bluff above Big Spring, put up by the Civilian Conservation Corps, with the last frame ones finished by the '
'Works Progress Administration. The Register form says they were first class for the time, with screened porches and '
'plumbing, and spaced so that each felt alone in the woods.',
look='Small cabins under gable roofs, some of dark timber filled in with cut limestone and some of shingles, each with a stone chimney '
'and a screened porch.',
accn='National Park Service land. The cabins were closed for restoration as of July 2026. The Chubb Hollow '
'Trail from the lodge goes by them.',
links=[FORM,WORKS,HIKE],
arch='Donald A. Blake',builder='Civilian Conservation Corps; Works Progress Administration',
archw='The National Park Service names Donald A. Blake as the architect of the cabins and the entrance building.',
brick='no',stars='2',th=[36.94792,-90.99221],thn='Lot by the playfield, below the cabins'),

N('big-spring-entrance-station-mo','Big Spring Entrance Station','Van Buren','mo','park','standing',36.94772,-91.00138,'exact','open','drive','','1936',
'The gatehouse of the old Big Spring State Park, built by the Civilian Conservation Corps in 1936. It reopened in '
'June 2022 and has been the park\'s visitor center since May 2023.',
look='A one-room building of cut stone, 20 by 22 feet, with timber and stone in the gables, a front porch and an outside stone chimney.',
accn='On Highway 103 about three miles south of Van Buren, with a small lot beside it. National Park Service.',
hours='Memorial Day through Sept 30 daily 8:30 am to 5 pm; rest of the year Mon to Fri',
links=[FORM,L('National Park Service: entrance station reopens, 2022','https://www.nps.gov/ozar/learn/news/pavilions-and-entrance-station-open-at-big-spring.htm'),
L('National Park Service: ranger programs and hours','https://home.nps.gov/ozar/planyourvisit/ranger-programs.htm')],
arch='Donald A. Blake',builder='Civilian Conservation Corps',
archw='The National Park Service names Donald A. Blake as the architect of the cabins and the entrance building.',
brick='no',stars='2',th=[36.94785,-91.00170],thn='Lot at the entrance station'),

N('big-spring-ccc-museum-mo','CCC Museum, Big Spring','Van Buren','mo','park','standing',36.94768,-90.99271,'exact','open','walk','','1930s',
'A building the Civilian Conservation Corps put up when it made the park. The Park Service says the Corps used '
'it as a general store. It became the park\'s first museum and later a storeroom, and now holds a museum about the Corps.',
look='A small T-shaped building with crossing gables, stained timber outside and coursed limestone inside, with 23 casement windows.',
accn='National Park Service land, on the south side of the old playfield. We found no posted hours: call (573) 323-4236.',
hours='?',
links=[FORM,CCC,HIKE],
builder='Civilian Conservation Corps',archw='The National Park Service page on the Civilian Conservation Corps at Big Spring.',
brick='no',stars='2',th=[36.94792,-90.99221],thn='Lot by the playfield'),

N('big-spring-fire-tower-mo','Big Spring fire tower','Van Buren','mo','tower','standing',36.93398,-91.00297,'exact','public','hike','','1933–1937',
'A lookout built by the Civilian Conservation Corps, with its access road, between the winter of 1933 and March 1937. It was one of '
'eight towers in the area that found fires by crossing their sight lines. It had been falling apart since about 1970 '
'when Park Service carpenters rebuilt the woodwork, a job finished in 2006.',
look='A steel frame with rebuilt woodwork and a small closed cab on top, standing in the woods. The Southeast Missourian gives the climb '
'to the cab as 84 feet, and says old signatures cover the steps and the cab. One reads "CCC Co. 1710, Jan. 12, 1935, St. Louis, Mo."',
accn='National Park Service land, on foot by the Chubb Hollow Trail, a 3.8 mile loop from the dining lodge. In 2006 the climb was by '
'appointment only, so ask the park first: (573) 323-4236.',
links=[HIKE,L('Southeast Missourian, 2006: the Big Spring fire tower','https://semissourian.com/story/1177095.html'),CCC],
builder='Civilian Conservation Corps',archw='The Southeast Missourian and the National Park Service both say the Civilian Conservation Corps built it.',
brick='no',stars='3',th=[36.94792,-90.99221],thn='Lot by the dining lodge, where the Chubb Hollow Trail starts'),

N('stone-ridge-trail-ccc-steps-mo','CCC stone steps, Stone Ridge Trail','Van Buren','mo','park','standing',36.95409,-90.99730,'area','public','hike','','1930s',
'Stone steps laid by the Civilian Conservation Corps when Big Spring was a young state park. They '
'still carry the trail up the limestone bluff above the spring.',
look='Flights of steps along a wooded bluff trail. It joins the Slough Trail, which passes water impoundments the '
'Corps built.',
accn='National Park Service land. The Stone Ridge Trail is 1.2 miles, rated moderate to mildly strenuous. The Slough Trail is 1.2 miles '
'round trip and wheelchair accessible.',
links=[HIKE],
builder='Civilian Conservation Corps',archw='The National Park Service trail page says the steps were built by the "CCC boys".',
brick='no',stars='2',th=[36.95332,-90.99309],thn='Lot on the Slough Trail, just north of the spring'),

N('chilton-creek-trail-crib-walls-mo','Crib walls on the Chilton Creek Trail','Van Buren','mo','landmark','traces',36.91076,-90.98289,'area','public','hike','','date unknown',
'An old road trace in the woods south of Big Spring, held up in places by stone crib walls laid by hand. The Park Service page '
'that points them out does not say who built them or when.',
look='Hand-laid stone walls along the old trace, on a loop trail through forest.',
accn='National Park Service land. The Chilton Creek Trail is a 3.4 mile loop that meets Highway Z. We found no mapped parking lot, '
'so ask at the Big Spring entrance station where to leave a car.',
links=[HIKE],
brick='no',stars='2'),

N('midco-ironworks-fremont-mo','Midco ironworks and smokestack','Fremont','mo','furnace','ruins',36.98205,-91.15206,'exact','ask','walk','','1917–1921',
'An iron smelter and wood chemical plant built in the First World War, with the government paying 60 percent of the chemical plant. '
'It started up at the end of November 1918, just after the war it was built for had ended. The company town held 2,000 to 3,000 '
'people, and in October 1918 influenza infected at least 1,600 of them and killed an estimated 100 to 200. The company failed in '
'1921, and the town was deserted by 1930.',
look='A smokestack 165 feet tall still stands in the woods, with the great concrete walls and foundations of the furnace '
'and chemical plant around it, grown over with vines and moss. Little but foundations is left of the houses.',
accn='Private land, closed to the public because of open pits and other hazards. Do not go in without the owner\'s permission. It '
'is not known whether the stack can be seen from the public road.',
links=[KRCU,SALEM,L('Missouri State Archives: Mid-Continent Iron Company collection (PDF)','https://www.sos.mo.gov/CMSImages/Archives/manuscripts/RG998_MS263.pdf')],
builder='Mid-Continent Iron Company',archw='KRCU and the Missouri State Archives name the company that put up the works.',
brick='?',stars='3'),

N('midco-cemetery-fremont-mo','Midco Cemetery','Fremont','mo','burial','standing',36.98140,-91.14280,'site','ask','walk','','1918',
'The hilltop burying ground of the Midco company town. Many of those who died in the influenza of October 1918 were buried here. The Salem News thought '
'more than a hundred bodies may lie inside its bounds. Only 51 names are on the county\'s list.',
look='Mostly field stones, small boulders and patches of raised earth among the trees. The Salem News found one stone that could still be read. The '
'landowners have marked the boundary again and put up a new monument.',
accn='Private land on the hill about a quarter mile east of the closed ironworks. Ask the owner first.',
links=[L('Carter County cemeteries: Midco','https://shannon.mogenweb.org/CARTER/cemeteries/Midco.htm'),
L('Carter County MOGenWeb: Midco Cemetery','https://carter.mogenweb.org/cemeteries/Midco_Cemetery.html'),SALEM],
brick='no',stars='2'),

N('carter-county-log-cabin-van-buren-mo','Historical Society log cabin','Van Buren','mo','house','standing',36.99530,-91.01403,'exact','view','drive','','1851, moved 1959',
'A cabin built in the 1850s in Greenwood Valley by the family of Jonas Swezea. It was taken down and put '
'up again on the courthouse lawn for the county\'s centennial in 1959. The sign gives the date as 1851.',
look='A hand-hewn log cabin at the northeast corner of the courthouse square. The fireplace came from another old house in the county. '
'It is furnished with pieces from the 1850s.',
accn='Sycamore and Oliver Streets, on the courthouse lawn. Look from outside. We found no regular hours for the inside; the number '
'in a 2018 newspaper list is 573-323-4708.',
links=[L('Waymarking: Historic Log Cabin, Van Buren','https://www.waymarking.com/waymarks/WMME9Z_Historic_Log_Cabin_Van_Buren_MO'),
L('Daily American Republic, 2018: area museums','https://darnews.com/story/2508533.html')],
builder='Jonas Swezea family',archw='The sign and marker at the cabin, as copied on Waymarking.',
brick='no',stars='2'),

N('hidden-log-cabin-museum-van-buren-mo','Hidden Log Cabin Museum','Van Buren','mo','gov','standing',36.99455,-91.01544,'exact','open','drive','','c. 1867–1872',
'It looks like an ordinary house. When a neighbor bought it and pulled off the siding, a log room was hiding inside, and '
'she turned it into a museum. Her account is that it was the county courthouse put up after the Civil War, and that it '
'was dragged a few yards to this corner when a survey found it standing in the middle of the street. University of Missouri '
'Extension records a log courthouse of 1867, 18 by 24 feet, without saying whether this is it; a newspaper dates the cabin to 1872.',
look='Hewn native pine walls still carrying their whitewash, a large rebuilt fireplace, and frame rooms added around the log one, with '
'old wallpaper left in place. Furniture and handmade things from the county fill it.',
accn='305 West John Street, at Ash Street. Published accounts date from 2009 and 2018, so call before you go: 573-323-4563. One '
'says it closes in the coldest months.',
hours='?',conf='mixed',
links=[L('Prairie Bluestem, 2009: Hidden Log Cabin Museum','https://prairiebluestem.blogspot.com/2009/08/hidden-log-cabin-museum.html'),
L('Daily American Republic, 2018: area museums','https://darnews.com/story/2508533.html'),
L('University of Missouri Extension: Carter County courthouses','https://extension.missouri.edu/publications/ued6017')],
brick='no',stars='3'),
]

PIN_NOTES={
'grandin-mo-lumber-town':'On Sixth Street in front of the listed row, from the National Register district point and the satellite picture.',
'toliver-mill-pond-grandin-mo':'Middle of the round pond on the satellite picture, at the Wikipedia coordinate.',
'whitehall-boarding-house-grandin-mo':'The two-story house with a long low wing on the north side of Third Street, at the Register coordinate for the Bedell House.',
'big-spring-van-buren-mo':'The head of the blue pool under the cliff on the satellite picture.',
'big-spring-dining-lodge-mo':'The long building above the spring branch on the satellite picture, matched to the Register form\'s description and size.',
'big-spring-ccc-cabins-mo':'The middle of the group of cabins on the bluff road; the cabins are spread over about 400 meters.',
'big-spring-entrance-station-mo':'The small building with stone walls beside Highway 103 at the park entrance on the satellite picture.',
'big-spring-ccc-museum-mo':'The T-shaped building on the south side of the playfield on the satellite picture, matched to the Register form\'s description.',
'big-spring-fire-tower-mo':'OpenStreetMap point for the lookout, with the tower cab visible there on the satellite picture.',
'stone-ridge-trail-ccc-steps-mo':'A point on the Stone Ridge Trail from OpenStreetMap. The steps themselves are not mapped.',
'chilton-creek-trail-crib-walls-mo':'A point on the Chilton Creek Trail from OpenStreetMap. The walls themselves are not mapped.',
'midco-ironworks-fremont-mo':'The foot of the smokestack, which shows with its long shadow on the satellite picture.',
'midco-cemetery-fremont-mo':'GPS reading on the county cemetery page. The woods hide the graves on the satellite picture.',
'carter-county-log-cabin-van-buren-mo':'The cabin roof at the northeast corner of the courthouse lawn, beside the Waymarking coordinate.',
'hidden-log-cabin-museum-van-buren-mo':'The house on the corner of John and Ash Streets, where the 2009 account puts it, on the satellite picture.',
}
