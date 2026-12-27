#!/usr/bin/env python3
# Adair County, Oklahoma (Stilwell, Westville, Watts and the country between), batch ok_wzgn, December 27, 2026, with four
# buildings elsewhere in Oklahoma that waited as leads (Ardmore, Durant, Marietta, Woodward). Sources: National Register
# forms, the Oklahoma Landmarks Inventory's 1985 survey of WPA buildings (a scan, read page by page), the National Park
# Service's Trail of Tears pages, the Historical Marker Database, the Living New Deal, the Encyclopedia of Oklahoma History
# and Culture, the City of Stilwell, the Siloam Springs Museum, Courthouses.co and Waymarking. Every pin was looked at on
# Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(n): return L('National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
WPA=L('Oklahoma Landmarks Inventory, WPA buildings of Adair County, 1985 (PDF, scan)','https://www.okhistory.org/shpo/archive/wpa3adair.pdf')
CITY=L('City of Stilwell, history and historic properties','https://www.cityofstilwell.com/history-and-historic-properties')

BATCH={'key':'ok_wzgn','label':'Oklahoma: Adair County','added':'2026-12-27 08:07'}

PLACES=[
N('kcs-depot-stilwell-ok','Kansas City Southern depot','Stilwell','ok','rail','standing',35.81388,-94.62586,'exact','open','drive','','1915',
'The Kansas City Southern put up this brick depot in the autumn of 1915, after the town had complained for years about its worn '
'out wooden one and the state ordered the railroad to replace it. Goodlander Construction of Kansas City began in early October, '
'and by early December everything was done but the plaster and paint inside. Tons of Stilwell strawberries were shipped from here '
'in the 1930s. The last passenger train, the Southern Belle, stopped running on November 3, 1969, and the railroad sold the '
'building to the city in 1971.',
look='A long, low building of reddish brown brick beside the tracks, in the Mission Revival style, with parapets at the gable ends '
'and a deep overhang all round on heavy wooden brackets. The brick platform round the north half is the original. Oklahoma law '
'made railroads keep Black and white travelers apart, and the plan still shows it: the white waiting room fills the north end, and '
'the "colored" one, as the plans called it, was squeezed in on the track side. The wooden freight platform is a copy made in 2004.',
accn='A city building, home of the Adair County Historical and Genealogical Association\'s museum. The state tourism site gives '
'Tuesday to Friday, 10 am to 4 pm, free, but no page of the association was found that gives hours, so ring 918-696-2535 first. '
'The Trail of Tears exhibit stands outside and can be read at any time. The tracks are in use: stay off them.',
links=[REC('15000577'),FORM('5da8f703-e8cc-47cf-bd97-d9e30a1a57d5'),
L('National Park Service, the depot museum','https://www.nps.gov/places/adair-county-historical-museum-train-depot.htm'),
L('TravelOK listing','https://travelok.com/listings/view.profile/id.32330'),CITY],
brick='yes',bcol='red',builder='Goodlander Construction',archw='National Register form, citing the Stilwell newspaper of October 7, 1915',
hours='?',stars='3'),

N('buffington-hotel-westville-ok','Buffington Hotel','Westville','ok','hotel','standing',35.99367,-94.56831,'exact','view','walk','','1910',
'A two-story brick hotel built about 1910, a block from the depots of the two railroads that crossed at Westville. The trains '
'brought travelers, and the casts and crews of touring vaudeville shows. When the town\'s boom ended in the 1930s it became a '
'boarding house. In its National Register form (1983) it and the Opera Block were the two most impressive buildings on Main '
'Street; the Opera Block has since been reported torn down, which leaves this one.',
look='Red brick with a cut-off corner, where one brick pilaster runs up past the roof line. Rows of round arches cross the ground '
'floor, five on the south side and three on the east, and brick relieving arches run over the upper windows. A 2015 write-up says '
'the building has been much altered.',
accn='Look from the sidewalk only. It is private: a 2015 account says the ground floor became the owner\'s home and the 21 rooms '
'upstairs stood empty.',
links=[REC('84002929'),FORM('ecbebe8a-9032-4986-8f2b-87cae78980f5'),
L('Buffington Hotel, a 2015 write-up','https://collegekvot.blogspot.com/2015/04/buffington-hotel.html')],
brick='yes',bcol='red',stars='3'),

N('baptist-mission-bushyhead-grave-ok','Old Baptist Mission and Jesse Bushyhead\'s grave','Westville','ok','burial','standing',36.03577,-94.58298,'site','public','drive','','1839–1888',
'Jesse Bushyhead, a Cherokee minister, led about 950 people west on the Trail of Tears, and their journey ended near here in '
'February 1839. A Baptist mission followed in 1841. The Cherokee Messenger, printed here from August 1844, was the first '
'periodical in what is now Oklahoma. Bushyhead, by then chief justice of the Cherokee Nation, died that July and was buried across the road. '
'Confederates burned the mission in the Civil War because its missionaries taught against slavery. The church that kept meeting '
'put up the present building in 1888, with a $615 loan from New York Baptists.',
look='In the northeast corner of the cemetery stands a marble obelisk fifteen feet tall with an urn on top, which the National '
'Register form dates to 1844. Its west face begins "Sacred to the Memory of Rev. Jesse Bushyhead". About 250 people are buried here, many of them '
'Cherokee who walked the Trail, and one family plot has an old cast iron fence. Trail of Tears panels stand at the entrance, and '
'the 1888 church is across the road to the west.',
accn='The National Park Service lists it as a public Trail of Tears site with parking and exhibits, run by the cemetery. It is an '
'active burial ground: keep to the paths and touch nothing. The church is still used; its inside was not checked.',
links=[REC('04001334'),FORM('b1225003-85af-46b9-8e39-d88798e50329'),
L('National Park Service, Bushyhead\'s Depot','https://www.nps.gov/places/bushyheads-depot.htm'),
L('Baptist Mission marker','https://www.hmdb.org/m.asp?m=298971'),CITY],
brick='?',stars='3'),

N('baron-school-ok','Baron School','Baron','ok','school','standing',35.92140,-94.61735,'exact','view','drive','','1938',
'A two-room country school built by the Works Progress Administration in 1938, in native stone, from a pattern book of the state '
'education department. A survey of the county\'s WPA buildings in 1985 found it in excellent condition and thought it good enough '
'for the National Register. By then it was the Baron community center and church.',
look='Walls of stone laid as it came out of the ground, uncut and in no rows, with raised beads of mortar between. The entries are '
'set back behind cut stone arches with keystones, under a hipped roof with a gable in the middle. A stone wall 249 feet long runs '
'along the front.',
accn='Beside US 59 about five miles north of Stilwell. Look from the road: who owns it now and when it is open were not found.',
links=[WPA],brick='no',stars='3'),

N('cave-springs-gymnasium-bunch-ok','Cave Springs School gymnasium','Bunch','ok','school','standing',35.71738,-94.75193,'exact','view','drive','','1939',
'The WPA gave a small school in the hills north of Bunch a gymnasium in the shape of a Y, 112 by 135 feet. It took about 20,000 '
'hours of work. The 1985 survey of WPA buildings thought it fit for the National Register. The school it belongs to dates from 1926.',
look='Double walls of cut and rusticated native stone about 18 inches thick. Strips of concrete set into the stone draw false arches '
'across the front, and an arched roof covers the gym floor.',
accn='A working school. Look from the public road, and not while children are about.',
links=[WPA,L('Living New Deal, Cave Springs School gymnasium','https://livingnewdeal.org/projects/cave-springs-school-gymnasium-bunch-ok/')],
brick='no',stars='3'),

N('westville-high-school-ok','Westville High School','Westville','ok','school','standing',35.98832,-94.57324,'exact','view','walk','','1936',
'The Works Progress Administration built this school and gymnasium in 1936. The surveyor who looked at every WPA building in the '
'county in 1985 called it "exceptionally beautiful" and wrote that it "has no equal in the area in terms of size and quality of '
'workmanship".',
look='Two stories of rough-faced native stone laid in rows, with curved Mission parapets, small hoods of Spanish tile on brackets, '
'concrete friezes and a red brick arcaded porch with a balcony over it. Inside the porch are two stained glass windows, each with '
'a large W.',
accn='Still the high school. See the front from the public street, outside school hours.',
links=[WPA,L('Living New Deal, Westville School','https://livingnewdeal.org/sites/westville-school-westville-ok/')],
brick='some',bcol='red',stars='3'),

N('proctor-school-ruin-ok','Proctor School ruin','Proctor','ok','school','ruins',36.12080,-94.64308,'exact','view','drive','','1936',
'A small country school built by the WPA in 1936 with 12,250 hours of work. It was still whole but empty when it was surveyed '
'in 1985. The satellite picture now shows bare stone walls with no roof, alone in a field.',
look='Four standing walls of large, light-colored stones of all shapes, about 130 feet from a country road. In 1985 the doorway had '
'a stone arch with a keystone; whether that still stands could not be seen from above.',
accn='Private land in 1985 and probably still. Look from the road and do not cross the field: walls with no roof to hold them can '
'fall.',
links=[WPA],brick='no',stars='3'),

N('christie-school-ok','Christie School','Christie','ok','school','standing',35.95856,-94.69075,'site','view','drive','','1939',
'A country school of cut native stone that the WPA built in 1939 on what is now US 62, eight and a half miles west of Westville. '
'Concrete block wings were added later.',
look='Cut stone fitted together in blocks of mixed sizes, a set-back entry under an arch, and a hipped roof with a gable in the '
'middle. A stone wall 205 feet long stood along the front in 1985. The later wings hide part of the old building.',
accn='Look from the road. Whether it is still in use as a school was not confirmed; treat it as one.',
links=[WPA],brick='no',stars='2'),

N('stilwell-post-office-ok','Stilwell Post Office','Stilwell','ok','post','standing',35.81386,-94.62888,'exact','open','walk','','1940',
'A New Deal post office of 1940 that is still the town\'s post office. The Treasury\'s Section of Fine Arts gave it a painting on '
'canvas, "Cherokee Indian Farming and Animal Husbandry", by Olga Mohr, in 1942.',
look='A small federal post office with its cornerstone in place. Do not come only for the mural: in 2023 it had been taken '
'down because of a leak in the roof above it, to stay out of sight until that was mended.',
accn='A working post office at 16 South 2nd Street. The lobby is open to customers; hours were not checked.',
links=[L('Living New Deal, Stilwell post office','https://livingnewdeal.org/?p=32392'),
L('Living New Deal, the mural','https://livingnewdeal.org/sites/post-office-mural-stilwell-ok/')],
brick='?',hours='?',stars='2'),

N('lake-frances-dam-watts-ok','Lake Frances dam','Watts','ok','water','ruins',36.13004,-94.56450,'exact','view','walk','','1926–1990',
'The dam of a lake that is gone. Julius K. Livingston opened the Forest Park resort here in 1926, with a hotel and a ballroom '
'beside a 70-acre lake; a list of dams and a newspaper date the dam to 1931. The next owner renamed the water Lake Frances for a daughter. Siloam Springs, over the line in '
'Arkansas, bought it in 1954 for drinking water. After flood damage the lake emptied: the town\'s museum says it was drained in '
'1989, a newspaper says the dam partly failed in May 1990.',
look='A stepped wall across the Illinois River with a square block at its south end. The river now goes round it through '
'the channels of a whitewater park. An arched Lake Frances sign still stands beside US 59, and a few chimneys of the '
'resort\'s cabins are left in the woods.',
accn='WOKA Whitewater Park is on the north bank right beside the dam: 474986 Twin Falls Road, open daily 8 am to 7 pm, $10 to park, '
'cards only. Do not climb on the dam or swim near it. The old resort land is private, so see that part from the public '
'roads.',
links=[L('Siloam Springs Museum, Forest Park and the forgotten lake','https://www.siloamspringsmuseum.com/found-in-the-archives/forest-park-and-the-forgotten-lake'),
L('Arkansas Democrat-Gazette, November 4, 2019','https://www.arkansasonline.com/news/2019/nov/04/oklahoma-whitewater-park-on-horizon-201/'),
L('The Frontier, the dam in 2019','https://www.readfrontier.org/stories/grand-river-dam-authority-plans-to-build-own-and-operate-multimillion-dollar-water-park-on-illinois-river/2f3a9600/'),
L('WOKA Whitewater Park, TravelOK','https://travelok.com/listings/view.profile/id.33738')],
conf='mixed',brick='no',stars='3',th=[36.13212,-94.56408],thn='WOKA Whitewater Park parking lot (fee)'),

N('old-federal-courthouse-ardmore-ok','Old U.S. Courthouse of Indian Territory','Ardmore','ok','gov','standing',34.17288,-97.13072,'exact','view','walk','','1896–1898',
'Before Oklahoma was a state, the federal court for this part of the Chickasaw Nation sat upstairs here. Two '
'investors, Joe F. Robinson and A. V. Doak, paid for the building and leased it to the government. The National Register form says '
'it was built in 1896 to 1898 and was the first federal courthouse inside Indian Territory; a marker at the door says 1898, and '
'counts it as the fourth place the court had met in Ardmore. The court left in 1915.',
look='A red brick corner block of two stories with rough sandstone trim. Half-round brick hoods sit over the upper windows like '
'raised eyebrows, with toothed bands of brick above and below. The arched doorway in the middle led up to the courtroom. A jail '
'behind a high stone wall, with a stone dungeon under it, once stood to the west.',
accn='At 200 West Main Street. See it from the sidewalk. The ground floor is let to shops, and the upstairs was not checked.',
links=[REC('83002080'),L('Federal Courthouse (1898) marker','https://www.hmdb.org/m.asp?m=142411'),
L('Waymarking, Federal Courthouse (1898)','https://waymarking.com/waymarks/wm8JMD_Federal_Courthouse_1898_Ardmore_Historic_Commercial_District_Ardmore_Oklahoma')],
conf='mixed',brick='yes',bcol='red',arch='C. E. Troutman',archw='National Register form for the Ardmore Historic Commercial District',stars='3'),

N('wilson-building-opera-house-durant-ok','J. L. Wilson Building (Opera House)','Durant','ok','shop','standing',33.99257,-96.37722,'exact','view','walk','','1901',
'A store block of 1901 with a tin face, put up while Durant was still in the Choctaw Nation. Its upper floor was the town\'s first '
'federal courtroom, from 1902 to 1904. Then J. L. Wilson turned it into an opera house, which later served as a drill hall '
'for the National Guard, over an ice cream parlor.',
look='The lower walls are rough-cut stone. Above them the second story, the cut-off corner and the whole cornice are pressed tin, '
'bent into pilasters between the windows. A 2018 visitor found the words OPERA HOUSE painted across the front over a coffee '
'shop. In 1980 no other building in town had a front like it.',
accn='At 202 West Evergreen Street, on the corner of Second. Private; see it from the sidewalk. What is in it now was not checked.',
links=[REC('82003668'),FORM('9e2b36b2-26c9-464e-b33e-036fdbc81761'),
L('Waymarking, Opera House','https://www.waymarking.com/waymarks/WMYQEY_Opera_House_Durant_OK')],
brick='no',stars='3'),

N('love-county-jail-marietta-ok','Old Love County Jail','Marietta','ok','jail','standing',33.93683,-97.12142,'exact','open','walk','','1910',
'This jail was made to look like a house, and downstairs it was one: the sheriff lived on the ground floor and the prisoners '
'upstairs. It was built in 1910 and used until a new jail replaced it in 1981. In the 1990s local people made the ground '
'floor a museum of the county\'s soldiers.',
look='A two-story building in the shape of a cross, made of molded concrete block with keystone-shaped blocks over the windows. The '
'upstairs windows have iron bars and panes painted white. In 2007 the upper floor still had its steel cages of bunks, a women\'s '
'cell, a drunk tank and a cell for juveniles.',
accn='On the courthouse square at 408 1/2 West Chickasaw, owned by the county. The Love County Military Museum is inside. Hours of '
'Thursday to Saturday, 9 am to 2 pm, come from a visitor\'s page and not from the museum. Whether visitors are taken up to the cells was '
'not checked.',
links=[REC('07000916'),FORM('ce9ee898-1cc2-44b9-b12a-ef0f0b03d1db'),
L('Waymarking, 1910 Love County Jail','https://www.waymarking.com/waymarks/wmM0BN_1910_Love_County_Jail_Marietta_OK')],
brick='no',arch='Walter Taylor',builder='Falls Creek Construction Company',archw='National Register form',hours='?',stars='3'),

N('woodward-county-courthouse-ok','Woodward County Courthouse','Woodward','ok','gov','standing',36.43650,-99.39970,'exact','view','drive','','1936–1937',
'An Art Deco courthouse built with Public Works Administration money in 1936 and 1937. It was repaired after the tornado of 1947 '
'and is still in use. A jail was added on the north side in 2009 and 2010.',
look='A cream-colored front of two stories and nine bays, with fluted pilasters between the windows and cast stone friezes of '
'flowers. Look at the southeast corner for three black granite cornerstones, one of them laid by the Masons and dated February '
'14, 1937.',
accn='The county\'s working courthouse, at 1600 Main Street. The outside can be seen at any time; opening hours were not checked.',
links=[L('Living New Deal, Woodward County Courthouse','https://livingnewdeal.org/sites/woodward-county-courthouse-woodward-ok/'),
L('Courthouses.co, Woodward County','https://courthouses.co/?p=10056'),
L('Waymarking, Woodward County Court House','https://www.waymarking.com/waymarks/WMXD5B_Woodward_County_Court_House_Woodward_OK')],
brick='?',arch='Tonini and Bramblet',builder='D. C. Bass and Sons',archw='The cornerstone, as the Living New Deal quotes it (it spells the second name Bramlett), and Courthouses.co',
stone='Woodward County Court House A.D. 1936',stonew='quoted by the Living New Deal and by Waymarking',stars='2'),
]

PIN_NOTES={
'kcs-depot-stilwell-ok':'On the long red roof between the highway and the tracks.',
'buffington-hotel-westville-ok':'On the building at the northwest corner of the crossing, with street on its south and east sides as the Register form describes.',
'baptist-mission-bushyhead-grave-ok':'The Register\'s point for the grave, in the northeast part of the cemetery; the obelisk itself cannot be told apart from above.',
'baron-school-ok':'On the green-roofed building beside US 59.',
'cave-springs-gymnasium-bunch-ok':'On the Y-shaped building with an arched roof, the southern one of the group.',
'westville-high-school-ok':'On the old building behind the small porch that faces the street.',
'proctor-school-ruin-ok':'On four roofless walls in a field, at the spot the 1985 survey gives.',
'christie-school-ok':'On the school buildings at Christie; which roof covers the 1939 part could not be told.',
'stilwell-post-office-ok':'On the building at the point the Living New Deal gives.',
'lake-frances-dam-watts-ok':'On the stepped dam across the river, just upstream of the whitewater channel.',
'old-federal-courthouse-ardmore-ok':'On the building at the southwest corner of West Main and B Street.',
'wilson-building-opera-house-durant-ok':'On the building at the northwest corner of Evergreen and Second.',
'love-county-jail-marietta-ok':'On the cross-shaped roof southwest of the courthouse.',
'woodward-county-courthouse-ok':'On the south, original, part of the courthouse; the white roof behind it is the jail.',
}
