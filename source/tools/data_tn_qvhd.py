#!/usr/bin/env python3
# Cumberland County, Tennessee (Crossville, Cumberland Homesteads, Pleasant Hill, Grassy Cove), batch tn_qvhd, December 27, 2026,
# with five waiting leads from Manchester, Lynchburg, Jackson, Nashville and Charlotte. Sources: National Register forms and
# records, the Historical Marker Database, the state natural areas pages, the Tennessee Encyclopedia, SAH Archipedia, the
# Cumberland Trail and museum pages, the City of Crossville, Courthouses.co, the Living New Deal and local newspapers.
# Every pin was looked at on Esri satellite pictures; downtown Crossville also on the USGS copy of the USDA aerial.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def FORM(u): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/%s'%u)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
HOMEFORM='157e56d0-0c05-4d61-a125-5fe7855743cd'

BATCH={'key':'tn_qvhd','label':'Tennessee: Cumberland County','added':'2026-12-27 07:23'}

PLACES=[
N('cumberland-homesteads-tower','Homesteads Tower','Crossville','tn','civic','standing',35.90440,-84.98490,'exact','open','walk','','1937–1938',
'The landmark of Cumberland Homesteads, a New Deal farm colony started in 1934 for out-of-work miners and other poor families. '
'The architect William Macy Stanton gave it a tower to hold the water tank, with the colony\'s offices round its foot. '
'The offices stayed until 1947. It is now a museum of the colony.',
look='An eight-sided tower eight stories tall in tan and buff Crab Orchard sandstone, rising from a one-story base in the shape of a '
'cross. A winding stair climbs to a lookout platform. The colony\'s stone schoolrooms stand behind it.',
accn='96 Highway 68, where it meets US 127 about four miles south of Crossville. Admission was $4 for adults and $1 for ages 6 to 12.',
hours='Mon–Sat 10–5, Sun 1–5',
links=[W('Cumberland Homesteads'),FORM(HOMEFORM),HM(150305,'Homesteads marker'),L('SAH Archipedia','https://sah-archipedia.org/node/20199'),L('Homesteads Tower Museum','https://cumberlandhomesteads.org')],
arch='William Macy Stanton',archw='The National Register form names William Macy Stanton as designer of the community plan and its houses, and SAH Archipedia credits him with the tower.',
brick='no',bcol='none',stars='4'),

N('cumberland-homesteads','Cumberland Homesteads','Crossville','tn','town','standing',35.90620,-84.98620,'area','public','drive','','1934–1941',
'A whole farming community laid out in timberland by the federal government, with 251 small farms. Families lived in their barns '
'while the houses went up, and earned part of their pay in credit toward the house. A cannery, a sorghum plant, a coal mine and a hosiery mill were tried and failed. '
'Eleanor Roosevelt came to see it in July 1934.',
look='Low stone houses with steep roofs, big chimneys and board-and-batten doors, set back along winding roads among fields. William '
'Macy Stanton drew about fifteen plans, and most were built in warm Crab Orchard sandstone. Look for the frame barns behind them, some '
'still with house windows and doors from the months when people lived in them. Small stone arch bridges of 1934 carry Old Mail Road and Deep Draw Road.',
accn='Drive the public roads: Grassy Cove, Valley, Deep Draw, Pigeon Ridge, Old Mail and Open Range. The houses are private homes, so look from the road.',
links=[W('Cumberland Homesteads'),REC('88001593'),FORM(HOMEFORM),L('SAH Archipedia','https://sah-archipedia.org/node/20199')],
arch='William Macy Stanton',archw='The National Register form: both the community plan and the houses were designed by William Macy Stanton.',
brick='no',bcol='none',stars='3'),

N('cumberland-homesteads-house-museum','Homestead House Museum','Crossville','tn','house','standing',35.90841,-85.01165,'exact','open','walk','','1930s',
'One of the original farmhouses of the Cumberland Homesteads colony, put back to the way a family would have had it in the 1930s and opened by the same '
'association that keeps the Homesteads Tower.',
look='A small Crab Orchard stone farmhouse alone among open fields, with a gravel lot beside it.',
accn='2611 Pigeon Ridge Road. Admission was $2, or $5 for the house and the tower together.',
hours='Mon–Sat 1–5, April to October, and by appointment',
links=[L('Homesteads Tower Museum','https://cumberlandhomesteads.org'),FORM(HOMEFORM)],
arch='William Macy Stanton',archw='The National Register form credits the houses of the colony to William Macy Stanton.',
brick='no',bcol='none',stars='3'),

N('cumberland-homesteads-schools','Homestead Schools','Crossville','tn','school','standing',35.90366,-84.98294,'exact','view','drive','','1930s',
'The grade school and high school of Cumberland Homesteads, built by the homesteaders themselves. Each classroom is its own little '
'stone building, joined to the others by covered walks, an unusual plan that the National Register form calls a pod. The government gave '
'the schools to the county in 1947.',
look='Clusters of gabled sandstone cottages round open courts, tied together by covered walkways, with the old home economics and craft '
'buildings at the side. A gymnasium of 1950 and later flat-roofed wings stand among them.',
accn='Just behind the Homesteads Tower on Highway 68. The Register form of 1988 describes a working grade school, so look from the road and the tower grounds.',
links=[FORM(HOMEFORM),L('SAH Archipedia','https://sah-archipedia.org/node/20199')],
brick='no',bcol='none',stars='3'),

N('byrd-creek-dam-cumberland-mountain','Byrd Creek Dam and Bridge','Crossville','tn','bridge','standing',35.90067,-84.99882,'exact','public','walk','','1935–1938',
'A dam that is also a road bridge, built of stone by Civilian Conservation Corps Company 3464 to make a lake for the '
'Homesteads families. State and encyclopedia accounts call it the largest masonry structure the Corps ever built. Sergeant Alvin C. York, '
'the First World War hero, was the park\'s superintendent until 1940. Sources differ on when work ended: the Register form says 1938, the park\'s marker 1940.',
look='A long row of stone arches in Crab Orchard sandstone, with the lake spilling through seven of them 28 feet above the stream. The marker '
'gives a span of 319 feet and 8,000 tons of concrete behind the stone; the Tennessee Encyclopedia gives 347 feet. The best view is from below.',
accn='In Cumberland Mountain State Park, on the park road (Highway 419) that crosses the dam. Free to enter. Park at the lots by the lake and restaurant.',
links=[W('Cumberland Mountain State Park'),HM(157786,'Park bridge marker'),FORM(HOMEFORM),L('Tennessee Encyclopedia','https://tennesseeencyclopedia.net/?p=656')],
builder='Civilian Conservation Corps Company 3464',archw='The Tennessee Encyclopedia and the park marker name CCC Company 3464 as the builders.',
th=(35.89938,-85.00028),thn='Park lot on Cabin Drive, by the restaurant',
brick='no',bcol='none',stars='4'),

N('mill-house-cumberland-mountain','Mill House','Crossville','tn','mill','standing',35.90093,-84.99879,'exact','view','walk','','1937',
'A grist mill that never ground any grain. It was planned to make flour for the Homesteads families, but local mill owners protested at the '
'government competing with them. Young Quakers built it instead, from Pennsylvania according to the National Register form and from the '
'neighborhood according to Wikipedia. The wheel and machinery were never put in. It became a group lodge.',
look='A stone and timber mill in the hollow just below the great dam, in the same Crab Orchard sandstone, with the spillway roaring beside it.',
accn='In Cumberland Mountain State Park, below the dam. It is rented out as a lodge, so look from the dam and the paths unless you have booked it.',
links=[W('Cumberland Mountain State Park'),FORM(HOMEFORM)],
th=(35.89938,-85.00028),thn='Park lot on Cabin Drive, by the restaurant',
brick='no',bcol='none',stars='3'),

N('palace-theater-crossville','Palace Theater','Crossville','tn','theatre','standing',35.94692,-85.02594,'exact','open','walk','','1936–1938',
'A stone movie palace that opened on November 21, 1938 with "If I Were King". Roy Acuff and other Grand Ole Opry acts played its stage. It closed in 1978 '
'and part of the roof fell in. The city council voted in January 2000 to pull it down, changed its mind within weeks, and had it restored in 2001.',
look='An Art Deco front in Crab Orchard sandstone, laid in upright strips and geometric patterns, under a black marquee, with Carrara glass and '
'bull\'s-eye wall lights among the details. The sides and back are brick with stone corners.',
accn='72 South Main Street, on the corner of First. It shows films and live acts.',
hours='Tue–Fri 11–7, and for shows',
links=[W('Palace Theater (Crossville, Tennessee)'),REC('93001477'),HM(150289,'Palace Theater marker'),L('City of Crossville','https://crossvilletn.gov/department/palace-theatre/')],
arch='Eston Smith',builder='William Garrison',archw='The National Register form names Eston Smith as architect and William Garrison as owner and builder.',
brick='some',bcol='mixed',stars='4'),

N('highway-patrol-building-crossville','Tennessee Highway Patrol Building','Crossville','tn','gov','standing',35.94762,-85.02586,'exact','open','walk','','1936',
'A tiny police station put up in the spring of 1936 as an advertisement for stone. John Oman Jr. of the Crab Orchard Stone Company built it to show what '
'the local sandstone could do, down to the roof. The highway patrol worked here until 1954. It is now a visitor center and native stone museum.',
look='A single room about 18 by 22 feet, with walls and a pyramid roof all of Crab Orchard stone in blended tans, grays, pinks and mauves. A stone in the wall '
'names the company that gave the material.',
accn='On the corner of the courthouse square at Main Street and First, run by Downtown Crossville Inc.',
hours='?',
links=[REC('03000281'),FORM('6787f7d0-73c1-4bd5-9ae1-9499e3f7ca26')],
builder='John Oman Jr.; Crab Orchard Stone Company',archw='The National Register form: built in 1936 by John Oman Jr. of the Crab Orchard Stone Company. Local tradition gives the design to William Macy Stanton, which the form could not prove.',
stone='Stone in the building contributed by Crab Orchard Stone Co., Inc. John Oman, Jr., Pres.',stonew='The inscribed stone as the National Register form quotes it.',
brick='no',bcol='none',stars='4'),

N('old-post-office-crossville','Old Crossville Post Office','Crossville','tn','post','standing',35.94792,-85.02662,'exact','view','walk','','1937',
'The town\'s New Deal post office, facing the courthouse. Since 1991 it has been the Milo Lemert Memorial Building, '
'with county offices. Marion Greenwood\'s mural of 1940, "The Partnership of Man and Nature", was painted for it and has gone to the present post office on Old Jamestown Highway. '
'Accounts give 1937 for the building, though one local history has the old jail coming down for it in 1938.',
look='A plain Colonial Revival front in Crab Orchard sandstone.',
accn='2 South Main Street. County offices: look from the sidewalk.',
links=[HM(150212,'Milo Lemert Memorial Building marker'),L('A history of Crab Orchard stone in Crossville','https://activerain.com/blogsview/360058/the-history-of-crab-orchard-stone-in-crossville-tennessee')],
brick='no',bcol='none',stars='2'),

N('steam-engine-courthouse-crossville','Cline Steam Engine','Crossville','tn','curio','standing',35.94787,-85.02598,'exact','public','walk','','c.1872',
'An early steam engine on the courthouse lawn. The marker beside it says Samuel Cline brought it to the county to drive a saw and grist mill at Northville. It was '
'given to the public in 1956.',
look='A small old engine under a shelter on the lawn, a few steps from the all-stone highway patrol building.',
accn='On the lawn of the Cumberland County Courthouse, county ground open to anyone, beside Main Street.',
links=[HM(69300,'First Steam Engine marker')],
brick='no',bcol='none',stars='2'),

N('crossville-depot','Crossville Depot','Crossville','tn','rail','standing',35.94970,-85.02784,'exact','open','walk','','1926',
'The Tennessee Central station. The first train came in September 1900, and the first depot burned on February 14, 1925. This one opened in May 1926, closed in the '
'early 1980s and fell to ruin before the Rotary clubs began restoring it in 1996.',
look='A long low station on a slant to Main Street, with a red caboose museum behind it.',
accn='On North Main Street at North Street. It is a visitor stop and gift shop with railroad displays.',
hours='Tue–Fri 10–3, Sat 10–2',
links=[L('City of Crossville','https://crossvilletn.gov/?p=305'),L('Tennessee Vacation','https://www.tnvacation.com/local/crossville-crossville-depot')],
brick='?',stars='3'),

N('cumberland-county-high-school-old','Old Cumberland County High School','Crossville','tn','school','standing',35.94203,-85.02334,'site','view','walk','','1929–1930',
'The county high school, designed by R. H. Hunt and built for $75,000. The architects who repaired it say it had stood empty for years, damaged by leaking '
'roofs and vandals. In 2009 and 2010 it was joined to a new wing as the county justice center.',
look='A long flat-roofed school in local sandstone, facing South Main Street in front of the much larger modern courts and jail.',
accn='90 Justice Center Drive at South Main Street. A working courthouse: look from the street, or go in on court business.',
links=[L('Courthouses.co','https://courthouses.co/us-states/o-u/tennessee/cumberland-county/'),L('Sparkman and Associates Architects','https://sparkmanarchitect.com/?p=1763')],
arch='R. H. Hunt',builder='Edward Clingan',archw='Courthouses.co names R. H. Hunt as architect and Edward Clingan as superintendent of construction.',
brick='no',bcol='none',stars='2'),

N('cumberland-mountain-school','Cumberland Mountain School','Crossville','tn','school','standing',35.98027,-85.03523,'exact','view','drive','','1921–1929',
'A Methodist boarding school for mountain children, opened on October 26, 1921. Students helped put up the buildings. Four of them remain among the trees, and the '
'place later became a church camp. Its first building, Dorton Hall by the Nashville architect Henry C. Hibbs, is gone.',
look='Susie Gray Hall of 1924 and 1925 is a three-story brick dormitory with a two-story portico and its name in eight-inch letters over the door. Near it are a '
'little sandstone library with raised, rounded mortar joints and a barrel-vaulted porch, the principal\'s house, and a stone storehouse insulated with sawdust.',
accn='Old Jamestown Highway at Methodist Campground Drive, north of town. Church property: see it from the road, where a marker stands.',
links=[REC('93000779'),FORM('fa037682-7bf4-4f35-a2a7-b91894c2c34f'),HM(150211,'Cumberland Mountain School marker')],
stone='Susie Gray Hall',stonew='The National Register form: eight-inch letters in a concrete panel over the door.',
brick='?',stars='3'),

N('camp-crossville-pow','Camp Crossville','Crossville','tn','fort','traces',35.91900,-85.11550,'area','ask','drive','','1942–1945',
'A prisoner of war camp for captured officers, on the site of a Civilian Conservation Corps camp. More than 1,500 Germans and Italians were held here '
'from November 1942 to December 1945. One man got away, and was caught in Texas. Tunnels were found under the stoves when it closed. It is now a 4-H center.',
look='The camp\'s own history names what is left: the tall lone chimney of the cafeteria, which campers call the Bell Witch Tower, a long white building known as the '
'Hospital near the entrance, and trees the prisoners planted.',
accn='Clyde M. York 4-H Center, 62 4-H Center Drive, west of Crossville. A working children\'s camp owned by the University of Tennessee: read the roadside marker, and call 931-788-2288 before going in.',
links=[L('Clyde M. York 4-H Center, camp history','https://clydeyork4hcenter.tennessee.edu/camp-history/'),HM(150187,'Camp Crossville marker'),L('Volopedia','https://volopedia.lib.utk.edu/?p=933')],
brick='?',stars='3'),

N('pioneer-hall-pleasant-hill','Pioneer Hall','Pleasant Hill','tn','school','standing',35.97625,-85.19426,'exact','open','walk','','1887–1889',
'The oldest building of Pleasant Hill Academy, a mission school on the Cumberland Plateau. The Rev. Benjamin Dodge designed it, paid for much of it and ran the work, and the '
'museum says he sold his cow for $20 to lay the foundation. Girls slept on the third floor and boys on the second.',
look='A three-story frame building under a steep mansard roof full of dormers. Dodge made the fancy trim with a hand drill and a keyhole saw, '
'so the window tops and eaves are patterned with rows of drilled holes. The museum has a broken bell cast by Revere and Sons in 1817.',
accn='East Main Street, Pleasant Hill. At other times the museum opens by appointment.',
hours='Sat 10–4, May to October',
links=[REC('78002576'),FORM('ad39399e-69a7-4e98-ab84-cde48bf8d62a'),L('Pioneer Hall Museum','https://pioneerhallmuseum.net/about-us.html')],
arch='Benjamin Dodge',archw='The National Register form names the Rev. Benjamin Dodge as builder and architect.',
brick='no',bcol='none',stars='3'),

N('van-dyck-sanatorium-pleasant-hill','Van Dyck House Sanatorium','Pleasant Hill','tn','inst','standing',35.97659,-85.20303,'site','view','walk','','1921, 1937',
'A tuberculosis hospital opened on May 17, 1937 as part of Uplands, the mission hospital of Dr. May Cravath Wharton. Across the drive are the last pieces of '
'Sanex, the two-bed hospital that she and Elizabeth Fletcher opened on August 7, 1921. A visitor in 2020 found the sanatorium empty and in disrepair.',
look='A long low building among trees, facing the broken stone walls of Sanex and its marker. Behind the red brick doctor\'s office beside it, steps go down through a stone '
'archway on the Adshead Wilderness Trail, laid out in 1934, to a mossy stone amphitheater.',
accn='Van Dyck Drive, on the west side of Pleasant Hill, in the Uplands retirement community. The buildings are private: look from the drive and stay out of them.',
links=[L('Tennessee State Library and Archives, Uplands records','https://tslablog.blogspot.com/2018/06/uplands-cumberland-county-tenn-records.html'),L('A visit in August 2020','https://cumberlandgal.blogspot.com/2020/08/pleasant-hill-touring-and-pioneer-hall.html')],
brick='?',stars='3'),

N('camp-nakanawa-wigwam','Camp Nakanawa Wigwam','Mayland','tn','amuse','standing',36.06333,-85.19605,'exact','ask','drive','','1920',
'The great log hall of a girls\' camp founded by Col. L. L. Rice, which by 1946 was the largest private camp for girls in the country. Perry O\'Neil, an engineer, worked out the '
'roof. It is still the center of the camp.',
look='A twelve-sided room about fifty feet across, built of logs with the bark still on. Every rafter runs to one center post through a metal hub cast in Chattanooga, and a '
'square stone fireplace stands inside.',
accn='1084 Camp Nakanawa Road, Mayland. A private children\'s camp and not open to visitors: ask the camp first, and do not drive in.',
links=[REC('99001345'),FORM('d2a1510e-4161-48c7-9077-bfd5548bcbca')],
arch='Perry O\'Neil',archw='The National Register form names Perry O\'Neil as the engineer of the Wigwam.',
brick='no',bcol='none',stars='3'),

N('black-mountain-gill-ruins','Gill Summer Home Ruins','Crab Orchard','tn','house','ruins',35.86845,-84.88750,'area','public','walk','','1890; 1924–1925',
'Dr. A. C. Gill, who taught mineralogy at Cornell University, bought the top of Black Mountain in 1890 for summers. A cottage, a barn and a caretaker\'s house went up in 1924 and 1925. '
'His widow left the land to Cumberland Mountain School after he died in 1932. The trail\'s own page calls the owner a botanist.',
look='A stone spring house by the trailhead board, once used to keep food cold, and deeper in the woods the chimneys and broken walls of two houses. The same path goes out to '
'overlooks above Grassy Cove, a wide farm valley that is really a sinkhole.',
accn='Black Mountain is a state natural area on the Cumberland Trail. Drive up Owl Roost Road to the paved lot at the top. The cave farther along the trail is closed.',
links=[L('Cumberland Trail, Black Mountain section','https://cumberlandtrail.org/trail-section/black-mountain/'),L('The Tennessee Conservationist on the Gills','https://cleanairtn.org/environment/tn_consv/archive/blackmountain.htm'),L('A visit in 2017, with the two chimneys','https://cumberlandgal.blogspot.com/2017/05/black-mountain-loop-hike-exploring.html')],
th=(35.86810,-84.88745),thn='Paved lot at the top of Owl Roost Road',
brick='no',bcol='none',stars='3'),

N('grassy-cove-methodist-church','Grassy Cove Methodist Church and Cemetery','Grassy Cove','tn','burial','standing',35.84068,-84.92238,'exact','public','walk','','1803 (congregation)',
'One of the oldest congregations in the county, begun in 1803 by John Ford, a soldier of the Revolution who was among the first settlers of the cove. The present chapel is a later building, and '
'no source read gives its date.',
look='A small church and its graveyard alone in open farmland, ringed by mountains. Crumbling quartzite headstones stand on both sides of the building and across the road, and '
'about half of them carry the name Kemmer.',
accn='Kemmer Road, a short way west of Highway 68. Church property: the graveyard is unfenced beside the road, and the chapel is an active church.',
links=[L('Old People and Old Churches','https://www.bryantriangle.com/old-people-and-old-churches/'),L('Cumberland County TNGenWeb','https://tngenweb.org/cumberland/?p=72'),W('Grassy Cove')],
brick='?',stars='3'),

N('kemmer-store-grassy-cove','Kemmer General Store','Grassy Cove','tn','shop','standing',35.84020,-84.91797,'site','open','drive','','c.1886',
'A country store that a visitor\'s account dates to about 1886, kept by one of the first families of Grassy Cove. In 2026 a local paper still told people to stop there. The '
'valley round it is a giant sinkhole: the water that sinks here comes out miles away at the head of the Sequatchie River.',
look='A dark, square store close to the road, with a red porch roof along the front.',
accn='Highway 68 at Kemmer Road. The farms around it are private.',
hours='?',
links=[L('A Place Called Grassy Cove','https://southernlagniappe.blogspot.com/2014/'),W('Grassy Cove')],
brick='?',stars='3'),

N('see-rock-city-barn-grassy-cove','See Rock City Barn','Grassy Cove','tn','barn','standing',35.86294,-84.92229,'site','view','drive','','barn undated; roof painted 1950s',
'One of more than 900 barns that Clark Byers painted for Rock City Gardens near Chattanooga. The family who own it say the roof was done in 1959, while the state '
'historical commission says it has carried the advertisement since 1953. It was shown at the 1982 World\'s Fair in Knoxville, made the cover of a book on the barns, and joined '
'the National Register in December 2024. Nobody knows how old the barn itself is.',
look='A long roof painted with the slogan, facing you as Highway 68 comes down the hill and bends into the cove.',
accn='About 9 miles southeast of Crossville on Highway 68. A private working barn: look from the road, and pull well off it.',
links=[L('Tennessee Historical Commission','https://www.tn.gov/historicalcommission/federal-programs/national-register/recent-listings.html'),L('Upper Cumberland news story','https://theucnow.com/2025/06/30/crossville-see-rock-city-barn-added-to-historic-register/'),L('Roadside America','https://www.roadsideamerica.com/tip/50428')],
brick='no',bcol='none',stars='3'),

N('ozone-falls','Ozone Falls','Ozone','tn','rock','standing',35.88046,-84.80990,'site','public','hike','','mills 1800s–1900',
'A 110-foot waterfall that used to run mills. Grist and saw mills stood above the drop through the 1800s, until a spring flood in 1900 carried the last of them over the edge. The old '
'Walton Road from Knoxville to Nashville climbed past here.',
look='Fall Creek drops off a sandstone ledge into a deep pool full of rocks, runs away underground, and comes up again a few yards downstream. A rock shelter by the trail is called the Gamblers Den. A railroad '
'runs beside the highway here.',
accn='State natural area on US 70, about 4 miles east of the Crab Orchard exit, open sunrise to sunset. The path into the gorge starts along the bluff and is rugged. Parking is beside the highway.',
links=[L('Tennessee State Natural Areas','https://www.tn.gov/environment/natural-areas/what-we-do/sna/cu/ozone-falls.html'),W('Ozone Falls'),L('Tennessee Encyclopedia','https://tennesseeencyclopedia.net/?p=1400')],
th=(35.88153,-84.81010),thn='Natural area pull-off on US 70',
brick='no',bcol='none',stars='3'),

# Waiting leads from elsewhere in Tennessee
N('coffee-county-central-high-school-old','Old Coffee County Central High School','Manchester','tn','school','standing',35.47822,-86.08405,'exact','view','walk','','1909–1910',
'The county high school of 1910 by the Nashville firm of Marr and Holman. Between 1980 and 1982 it was turned into the county justice center, and the jail moved here from the old jail downtown.',
look='Three stories of red brick with a flat roof, close to Hillsboro Boulevard, with a wide low addition of 1982 behind.',
accn='300 Hillsboro Boulevard. A working justice center: look from the street, or go in on court business.',
links=[L('Courthouses.co','https://courthouses.co/?p=12706'),HM(268738,'Old Coffee County jail marker')],
arch='Marr & Holman',archw='Courthouses.co names Marr & Holman of Nashville as the original architects.',
brick='yes',bcol='red',stars='2'),

N('barton-hall-jackson-tn','Barton Hall','Jackson','tn','school','standing',35.61610,-88.81070,'exact','view','walk','','1912–1913',
'A college hall put up after a fire in 1912 destroyed the building before it. It later belonged to Union University, and the county took it over in 1982. It is now the Walter Baker '
'Harris Juvenile Court Building.',
look='A two-story Classical Revival hall in red brick and concrete on a green lawn, with three short wings on the west side.',
accn='110 Irby Street at Lexington Avenue. A working court: look from the street.',
links=[L('Courthouses.co','https://courthouses.co/?p=12863')],
brick='yes',bcol='red',stars='2'),

N('nashville-city-market-1937','Nashville City Market','Nashville','tn','shop','standing',36.16812,-86.77828,'exact','view','walk','','1936–1937',
'A New Deal market house on Nashville\'s public square, built by the Public Works Administration together with the courthouse next door. It had stalls, restaurants and public restrooms behind walls of glazed tile. '
'It is now city offices, named in the 1980s for a former mayor, Ben West.',
look='A temple front with an eight-sided cupola and a copper roof, over long wings that follow the bend of the street. The words City Market can still be read over the entrance.',
accn='100 James Robertson Parkway, beside the Davidson County Courthouse. City offices: look from the sidewalk.',
links=[L('Living New Deal','https://livingnewdeal.org/projects/city-market-former-nashville-tn/'),L('Nashville Sites','https://nashvillesites.org/records/city-market-building')],
arch='Henry C. Hibbs',builder='Foster & Creighton',archw='The Living New Deal names Henry C. Hibbs as architect and Foster & Creighton as contractor.',
stone='City Market',stonew='The Living New Deal: the words are stamped in concrete over the entrance.',
brick='?',stars='3'),

N('moore-county-old-jail-lynchburg','Moore County Old Jail','Lynchburg','tn','jail','standing',35.28204,-86.37384,'exact','open','walk','','1876 or 1893',
'A jail and sheriff\'s house in one, a step off the square in the town of the Jack Daniel distillery. It was used until 1990 and is now the county historical society\'s museum. The dates disagree: the National Register '
'form has it finished by Bobo and Stegall in January 1876 for $2,550 (another line of it says June 1875), while the museum\'s own story begins in 1893. The form says the first two cells were built of heavy oak timbers.',
look='Two stories of brick on a cut limestone base, with six chimneys, a round-arched door under a Victorian porch, and an ornamental brick cornice. The sheriff\'s family lived in the same building as the '
'prisoners, who slept four to a cell.',
accn='231 Main Street. A donation of $1 was asked. Closed on holidays.',
hours='Tue–Sat 11–3, March to mid December',
links=[W('Moore County Courthouse and Jail (Tennessee)'),FORM('c1ecd545-7712-4fc0-8c5b-22fba03b8686'),L('Moore County TNGenWeb','https://www.tngenweb.org/moore/?p=16'),L('The Lynchburg Times','https://thelynchburgtimes.com/moore-county-jail-museum-experience-tennessee/')],
builder='Bobo and Stegall',archw='The National Register form names Bobo and Stegall as the builders.',
brick='?',stars='3'),

N('dickson-county-old-jail-charlotte','Old Dickson County Jail','Charlotte','tn','jail','standing',36.17853,-87.33892,'site','view','walk','','after 1830',
'A tornado on May 30, 1830 flattened the courthouse and the frame jail of this small county seat. The new jail was made with bricks saved from the ruined courthouse, and jailers and their families lived in it until 1977. '
'A newspaper story puts its start soon after 1803; the National Register form has only the bricks that old.',
look='A two-story brick house, painted white, with a concrete block wing of the 1940s, on the public square round the old courthouse.',
accn='On the public square in Charlotte. The county planned to open it as a museum by July 2026, and no page read says whether it has: look from the square.',
links=[REC('77001266'),FORM('512eb74d-66c7-4ea3-85b3-aacf71364152'),L('Dickson County, area attractions','https://dicksoncountytn.gov/attractions_more_info.html'),L('News story on the old jail','https://www.aol.com/articles/paranormal-investigators-ghosts-still-serving-030000708.html')],
brick='no',bcol='painted',stars='3'),
]

PIN_NOTES={
'cumberland-homesteads-tower':'On the cross-shaped roof at the mapped address; the building is plain on satellite pictures.',
'cumberland-homesteads':'Beside US 127 just north of its junction with Highway 68 and the Homesteads Tower, the center of a district of about 10,250 acres.',
'cumberland-homesteads-house-museum':'On the lone house at the mapped address, with its lot beside it on satellite pictures.',
'cumberland-homesteads-schools':'In the middle of the classroom cottages and covered walks seen on satellite pictures behind the tower.',
'byrd-creek-dam-cumberland-mountain':'On the middle of the dam and its roadway, seen on satellite pictures.',
'mill-house-cumberland-mountain':'On the building just below the dam, seen on satellite pictures.',
'palace-theater-crossville':'On the long corner building at Main and First on a USDA aerial; the marker and the address fall on the same spot.',
'highway-patrol-building-crossville':'On the small light roof at the southeast corner of the courthouse lawn on a USDA aerial, close to the position in the National Register form.',
'old-post-office-crossville':'On the flat-roofed building across Main Street from the courthouse on a USDA aerial, at the mapped address.',
'steam-engine-courthouse-crossville':'On the small shelter on the courthouse lawn, at the position of its marker, seen on a USDA aerial.',
'crossville-depot':'On the station roof on satellite pictures, with the red caboose beside it.',
'cumberland-county-high-school-old':'On the long flat-roofed block facing South Main Street at the justice center; the aerial shows several joined buildings, and which is the school was judged from its shape.',
'cumberland-mountain-school':'On the largest building of the group at Methodist Campground Drive, taken to be Susie Gray Hall.',
'camp-crossville-pow':'Among the camp buildings of the 4-H center on satellite pictures. The chimney and the old hospital could not be told apart there.',
'pioneer-hall-pleasant-hill':'On the square roof at the mapped position of the museum, seen on satellite pictures.',
'van-dyck-sanatorium-pleasant-hill':'On the long roof among trees on Van Dyck Drive that fits a visitor\'s directions; the building carries no label on the maps read.',
'camp-nakanawa-wigwam':'On a round roof by the lake at the position in the National Register form, seen on satellite pictures.',
'black-mountain-gill-ruins':'At the trailhead, where the spring house is. The chimneys are in woods along the summit path and could not be seen on satellite pictures.',
'grassy-cove-methodist-church':'On the church between its two graveyards, seen on satellite pictures.',
'kemmer-store-grassy-cove':'On the building with a red porch beside Highway 68 at Kemmer Road, which fits the descriptions; its sign could not be read from above.',
'see-rock-city-barn-grassy-cove':'On the dark-roofed barn beside Highway 68 at the foot of the hill, about 250 m south of the mapped address. The lettering could not be read from above.',
'ozone-falls':'At the mapped position of the falls in a wooded gorge; the water itself is hidden by trees on satellite pictures.',
'coffee-county-central-high-school-old':'On the dark-roofed block at the mapped address, seen on satellite pictures with the wide 1982 addition behind it.',
'barton-hall-jackson-tn':'On the long white-roofed building at the mapped address, seen on satellite pictures.',
'nashville-city-market-1937':'On the dome of the building, seen on satellite pictures.',
'moore-county-old-jail-lynchburg':'On the narrow gabled building at the mapped address, seen on satellite pictures.',
'dickson-county-old-jail-charlotte':'On a building with a gray-roofed wing on the east side of the square, which fits the description; which house is the jail was not proved.',
}
