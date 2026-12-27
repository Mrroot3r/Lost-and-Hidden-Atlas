#!/usr/bin/env python3
# Lincoln County, Idaho (Shoshone, Richfield, Dietrich and the farms between), batch id_zjnt, December 27, 2026, with Magic
# Dam just over the county line and five old courthouses and jails elsewhere in Idaho that waited as leads. Sources: the
# National Register forms of 1983 for the lava rock buildings of south central Idaho and of 1975 for the Shoshone Historic
# District (with its map and photographs), the Idaho Heritage Trust, Courthouses.co, Eye on Sun Valley, KIVI, Cinema
# Treasures, Visit Southern Idaho, SAH Archipedia, Wikipedia and the Historical Marker Database. Every pin was looked at on
# Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
DISTF=NR('4d9f38ff-632c-463d-bc05-d2ce5c8df7d0','National Register form, Shoshone Historic District (PDF)')
DISTP=NR('0cb1c03a-29a1-43a8-aa21-e2f0e0a56aa0','National Register photographs of 1975 (PDF)')
VSI=L('Visit Southern Idaho: Shoshone historic walking tour','https://visitsouthidaho.com/adventure/shoshone-historic-walking-tour/')

BATCH={'key':'id_zjnt','label':'Idaho: Lincoln County','added':'2026-12-27 07:23'}

PLACES=[
# ---- Shoshone ----
N('shoshone-historic-district-id','Shoshone historic district','Shoshone','id','town','standing',42.93592,-114.40822,'site','public','walk','','1882 to 1920s',
'A railroad town begun in 1882 on the Oregon Short Line, with two rows of storefronts facing each other across the tracks. It was the '
'junction for the Wood River mines and later the station for Sun Valley. The builders used what lay on the ground: '
'most of the old business blocks are black lava rock behind a brick front, some with stamped metal cornices ordered from Mesker '
'Brothers of St. Louis. The National Register listed twelve blocks in 1975.',
look='North Rail Street and South Rail Street, with working main line tracks between them. Walk round to the sides and alleys: the fronts are brick, the '
'walls behind are rough lava. Older houses, a lava church and the courthouse are a few blocks south.',
hook='Two main streets with a railroad down the middle, built of black lava.',
accn='Public sidewalks and street parking. The buildings belong to their owners and most are private; look from the street. Trains run often, so cross only at the crossings. Visit Southern Idaho says walking tour '
'booklets are kept at the visitor center in the old J. C. Penney store.',
links=[DISTF,DISTP,VSI,L('Historical Marker Database: Shoshone','https://www.hmdb.org/m.asp?m=109628'),W('Shoshone, Idaho')],
brick='some',bcol='mixed',stars=3),

N('lincoln-county-courthouse-shoshone','Lincoln County Courthouse','Shoshone','id','gov','standing',42.93353,-114.40881,'exact','view','walk','','1903–1904',
'The county began this courthouse in 1903 and dedicated it on July 4, 1904, with a band and a chorus. It cost $17,000. During a $3.5 million '
'repair finished in 2024 a mason opened a basement wall and found a canvas bag of tools about 120 years old, left by one of '
'the builders. The basement, once jail cells, is now a courtroom.',
look='A square red brick block on a lava rock base, two stories and an attic. A gabled middle bay breaks through the roof line, with '
'a pair of round-arched windows and a round one above them. Loose old bricks found inside were used to mend the outside.',
hook='A mason\'s tool bag sat in the basement wall for 120 years.',
accn='111 West B Street, on its own shaded block. A working county building: look from the street, or go in on county business. '
'Office hours were not checked.',
links=[L('Eye on Sun Valley: the tool bag in the wall','https://eyeonsunvalley.com/Mobile/Mobile_Story_Reader/11635/Unveiling-a-Time-Capsule-at-Lincoln-County%E2%80%99s-Historic-Courthouse'),
L('KIVI: renovations complete (December 2024)','https://kivitv.com/twin-falls/with-renovations-complete-the-historic-lincoln-county-courthouse-has-a-new-lease-on-life'),
L('Courthouses.co: Lincoln County, Idaho','https://courthouses.co/?p=10314'),
L('Idaho Heritage Trust','https://www.idahoheritagetrust.org/projects-grants/lincoln-county-courthouse/'),DISTF],
arch='H. J. Hefty',builder='O. J. Brennan',archw='Courthouses.co names H. J. Hefty of Portland, Oregon, as architect and O. J. Brennan as contractor.',
brick='yes',bcol='red',stars=3),

N('shoshone-masonic-hall-museum','Old Masonic Hall (Lincoln County Historical Museum)','Shoshone','id','lodge','standing',42.93419,-114.40841,'exact','open','walk','','1902',
'The Masons put up this two-story hall of black basalt in 1902 and later gave it a red brick face. The county historical '
'society has its museum here now, with displays on farming, water, the railroad and the Basque families.',
look='A long lava rock building with a stone arch over each side window. The brick front is partly stuccoed, so its ten windows sit '
'in deep holes. Masonic signs hung over the arched door in 1975.',
accn='112 West B Street, across from the courthouse. The University of Idaho\'s county page says the museum opens May to October; Visit Idaho '
'says to call ahead.',
links=[DISTF,DISTP,L('Visit Idaho: Lincoln County Historical Museum','https://visitidaho.org/things-to-do/museums-exhibits/lincoln-county-historical-museum/'),
L('Waymarking: former Masonic lodge','https://www.waymarking.com/waymarks/WMC36V_Former_Masonic_Lodge_Shoshone_Idaho'),
L('University of Idaho Extension, Lincoln County','https://www.uidaho.edu/extension/county/lincoln/community')],
hours='?',brick='some',bcol='red',stars=2),

N('hotel-shoshone-columbia','Hotel Shoshone (Columbia Hotel)','Shoshone','id','hotel','standing',42.93661,-114.40766,'site','view','walk','','1901',
'Built as the Columbia Hotel, on the depot side of the tracks. The Register form reads the building in layers: two '
'stories of lava rock, then a third story of brick added on top, and one front of cast stone to pull it together.',
look='Look at the sides, where rough black stone changes to brick above the second floor. The front has bands of terra cotta at each window '
'line, a cornice with dentils, and at the top a terra cotta gable with the date 1901.',
accn='North Rail Street West, between Birch and Apple Streets. Look from the sidewalk. Present use not checked.',
links=[DISTF,DISTP],conf='mixed',
brick='?',stars=3),

N('mcfall-hotel-shoshone','McFall Hotel','Shoshone','id','hotel','standing',42.93694,-114.40832,'exact','view','walk','','c.1896–1912',
'The McFall family came down from the mining town of Bellevue in 1893 and ran the best-known hotel at the junction. Eye on Sun Valley '
'says it was built in 1900, that Butch Cassidy and others of the Wild Bunch stayed here that September between robberies, and that '
'Ernest Hemingway later drank at the bar. The National Register form dates it from about 1896 to 1912 and calls the inside a labyrinth of additions.',
look='A big wooden hotel covered in shingles, with two gabled wings facing the tracks. One gable has an oval ox-eye window and the '
'other a three-part Palladian window.',
hook='Butch Cassidy\'s stop between a train robbery and a bank robbery, as the story goes.',
accn='North Rail Street West at Birch Street, across from the depot. Look from the sidewalk. Whether it takes guests was not checked.',
links=[L('Eye on Sun Valley: Butch Cassidy and the McFall Hotel','https://eyeonsunvalley.com/Story_Reader/13989/Butch-Cassidy-and-the-Sundance-Kid-Bedeviled-Union-Pacific%E2%80%99s-Harriman/'),DISTF,DISTP],
conf='mixed',brick='?',stars=3),

N('shoshone-union-pacific-depot','Union Pacific depot, Shoshone','Shoshone','id','rail','standing',42.93674,-114.40914,'exact','view','walk','','1928 or 1929',
'A small Mission style station where travelers for Sun Valley changed from the main line. The Idaho Heritage Trust '
'says it was built in 1928; the National Register form says 1929. The railroad still owns it, and trains still run through the middle of town.',
look='White stucco over brick corners and a brick base. The waiting room door at the west end has a curved baroque top with urns and the Union '
'Pacific shield in terra cotta. The first tile roof has been replaced.',
accn='304 North Rail Street West. Railroad property: look from the street and stay off the tracks.',
links=[DISTF,DISTP,L('Idaho Heritage Trust: Shoshone Depot','https://www.idahoheritagetrust.org/projects-grants/shoshone-depot/'),
L('Visit Southern Idaho: Shoshone weekend','https://visitsouthidaho.com/head-shoshone-weekend-adventure/')],
conf='mixed',brick='?',stars=2),

N('shoshone-methodist-church','Methodist Church, Shoshone','Shoshone','id','worship','standing',42.93321,-114.41013,'exact','view','walk','','1905',
'A small country church built of the local lava in 1905. The form for the historic district calls its belfry the commanding attraction.',
look='Rough black stone walls under a steep shingled gable. The bell hangs in an open belfry with wooden gingerbread arches on three sides, '
'and a tall eight-sided steeple stands on top. A small round window has a flower pattern.',
accn='Corner of West C and South Birch Streets. Look from the sidewalk. Service times were not found.',
links=[DISTF,DISTP],brick='no',bcol='none',stars=3),

N('baugh-building-shoshone-showhouse','Baugh Building (Shoshone Showhouse)','Shoshone','id','theatre','standing',42.93546,-114.40780,'exact','view','walk','','1911',
'A town doctor, W. H. Baugh, built this in 1911 as an opera house with a hotel upstairs, for vaudeville acts that came through by rail. It turned to silent films, '
'then talkies, and ran on projectors of 1933 until 2015, when the studios stopped sending film. It has been dark since. '
'A grant of $100,000 in 2023 was to repair the roof trusses and walls.',
look='Three stories of patterned brick with a stepped top, the tallest front on the block. The doctor put his own name, his M.D. and the date across it '
'in letters you can read from the tracks. A curved movie marquee hung over the door in 1975.',
hook='A doctor\'s opera house, with his name and M.D. across the front.',
accn='125 South Rail Street West. Privately owned and closed when last reported; look from the sidewalk. The owner hoped to open again for live shows, and '
'whether that has happened was not found.',
links=[L('Idaho Heritage Trust: Shoshone Showhouse','https://www.idahoheritagetrust.org/projects-grants/shoshone-showhouse/'),
L('KIVI: the historic Shoshone theater (December 2023)','https://www.kivitv.com/news/magic-valley/the-future-is-bright-for-this-historic-shoshone-theater'),
L('Cinema Treasures: Shoshone Showhouse','https://www.cinematreasures.org/theaters/4169'),DISTP,DISTF],
stone='W.H.BAUGH.M.D.1911.',stonew='Read on the National Register photograph of 1975, across the top of the front.',
brick='?',stars=3),

N('shoshone-american-legion-hall','American Legion Hall, Shoshone','Shoshone','id','lodge','standing',42.93446,-114.40783,'exact','view','walk','','1927–1928',
'When the Union Pacific gave up its roundhouse here, the Legion post salvaged the stone and built a clubhouse out of it. Their commander, Steve '
'Rhodes, drew the plans and the mason Jack Oughton laid the walls. It looks like a large bungalow, a house style popular in the newer '
'towns nearby.',
look='Dark basalt with corners of pale sandstone, both from the roundhouse. Deep porch, heavy tapered stone posts, wide eaves, '
'and mortar joints finished with a raised white line.',
hook='A clubhouse made from a railroad roundhouse.',
accn='107 West A Street, at Greenwood Street. Legion property: look from the sidewalk.',
links=[NR('94597396-a565-4a34-80de-c1195b654349'),W('American Legion Hall (Shoshone, Idaho)'),
L('Idaho Heritage Trust','https://www.idahoheritagetrust.org/projects-grants/american-legion-hall-3/')],
arch='Steve Rhodes',builder='Jack Oughton',archw='The National Register form: designed by Steve Rhodes, then commander of the post; Jack Oughton was the mason.',
brick='no',stars=3),

N('arambarri-boarding-house-shoshone','Galo Arambarri Boarding House','Shoshone','id','hotel','standing',42.93773,-114.40561,'exact','view','walk','','1913–1914',
'Basque herders spent months alone with their sheep in the desert. On their time off they came here, to a house where they could get their own '
'food, language and company. Galo Arambarri ran it for many years, and another Basque, the mason Ignacio Berriochoa, built it of lava rock.',
look='A long stone building with its narrow end to the street like a shop: neat squared blocks and wide raised white joints in front, plain rubble '
'behind. Five windows on the north side have curved stone arches.',
accn='109 North Greenwood Street, the highway through town. Private: look from the sidewalk. Present use not checked.',
links=[NR('98b16c07-4e08-4c9b-9891-6894be1abf7f'),W('Galo Arambarri Boarding House'),W('Ignacio Berriochoa')],
builder='Ignacio Berriochoa',archw='The National Register form names Ignacio Berriochoa as mason, from an interview with Carlos Berriochoa.',
brick='no',stars=3),

N('jc-penney-building-shoshone','J. C. Penney Company Building','Shoshone','id','shop','standing',42.93511,-114.40672,'exact','open','walk','','1918',
'Dr. W. H. Baugh had this store built as an investment in 1918 and rented it to J. C. Penney the same year. The mason was Ignacio Berriochoa. '
'It stayed a clothing store for decades, and is now an antique mall that also holds the county visitor center.',
look='A lava rock box behind a white-painted brick front. In 1981 the inside still had the balcony, the fittings and the pressed tin ceiling of an '
'early Penney store. The west wall carried a painted sign of 1957 for the Shoshone Ice Caves; whether it can still be read was not checked.',
accn='102 to 104 South Rail Street East, at the highway crossing. The walking tour booklet of the town is kept here (Visit Southern Idaho). Call 208-886-7787 for hours.',
links=[NR('f391c862-c975-4255-953a-85b08f45e051'),VSI,W('J. C. Penney Company Building (Shoshone, Idaho)')],
hours='?',builder='Ignacio Berriochoa',archw='The National Register form names Ignacio Berriochoa as mason, from an interview with Carlos Berriochoa.',
brick='no',bcol='painted',stars=2),

N('purdum-livery-stable-shoshone','Purdum Livery Stable','Shoshone','id','barn','ruins',42.93574,-114.40506,'exact','view','drive','','1907',
'In 1907 the Shoshone paper called this new barn one of the largest and most comfortable in southern Idaho, with 240 feet of stalls. Freight wagons '
'left Shoshone for the canal camps and the new town of Twin Falls. By 1920 the horses were gone and it sold cars. The Register form found it empty in the early 1980s.',
look='Lava rock walls right beside the highway, below the town\'s old water tower. Seen from the air, much of the inside now lies open to the '
'sky. The wooden false front had posts of fitted stone, metal siding and about 80 small panes of purple glass; how much of it is left was not checked.',
accn='113 North Rail Street East. Private: look from the sidewalk and keep out of the walls.',
links=[NR('a0b85c35-cef2-4846-911f-7ea00c820f05'),NR('85b11010-5a5d-47d9-8f0b-23878e1883dc','National Register photograph of 1979 (PDF)')],
conf='mixed',brick='no',stars=3),

# ---- The country round Shoshone ----
N('custer-slaughter-house-shoshone','Custer Slaughter House','Shoshone','id','industry','standing',42.94491,-114.42479,'exact','view','drive','','late 1890s',
'A butcher named Custer is said to have built this to feed railroad crews and the tourists who got off at Shoshone to see the '
'falls. It has the shape of a neat stone cottage, except that its doors are set as high as a wagon bed, so animals could be walked in and meat carried out.',
look='A small lava rock building with a hipped roof and a square wooden tower rising through it. The tower once held a water tank filled by a windmill '
'from the river. In 1981 the tower and shutters were bright yellow, with a metal ball at each roof peak.',
hook='Stone cottage below, water tower above, and doors at the height of a wagon.',
accn='On a private farm about a mile west of town, between the railroad and the Little Wood River. Look across the tracks from the highway shoulder; do not cross the railroad.',
links=[NR('f048358e-7594-402a-a586-73e87c021e1f'),W('Custer Slaughter House')],
brick='no',bcol='none',stars=3),

N('myers-school-shoshone','Myers School','Shoshone','id','school','ruins',42.95775,-114.48984,'exact','view','drive','','c.1915–1930',
'Homestead families along the Little Wood River built this one-room school about 1915. When it was listed in 1983 it was the only lava rock '
'schoolhouse of its kind left in the two counties studied. Classes ended about 1930 and cattle moved in; by 1981 the floor, doors and windows were gone '
'and a corner had slipped out.',
look='A nearly square stone shell with a hipped roof beside one tree, alone in a field. The door and front windows have large slabs of dark lava '
'laid across them. Recent pictures from the air show holes in the roof.',
accn='On private farm land about four miles west of Shoshone, some 100 yards off Arkoosh Road. Look from the road only.',
links=[NR('5ebaab89-71f9-4906-8c97-0c8d54856130'),W('Myers School')],
brick='some',bcol='red',stars=2),

N('ben-darrah-water-tank','Ben Darrah Water Tank and Well House','Shoshone','id','water','standing',43.02599,-114.41688,'exact','view','drive','','c.1916',
'Winter lambing takes a great deal of water, just when the rivers and canals here freeze. Bill Darrah solved it for his brother\'s sheep '
'ranch with this round tank of lava rock on a hilltop, filled by a windmill and high enough to feed the lambing sheds. He went on to build others like it across the county.',
look='A stone drum about 14 feet across and 12 feet high. In front of it is a low well house sunk four feet into the ground. In 1981 it had grass growing on its '
'roof and a windmill tower standing over it. The tank\'s top looks open now.',
accn='Private farm land beside a farm lane, about 30 yards from a public road six miles north of Shoshone. Look from the road.',
links=[NR('b3a243aa-9bff-46cd-ab45-42cbccc4b3a9'),W('Ben Darrah Water Tank and Well House'),W('Bill Darrah')],
builder='Bill Darrah',archw='The National Register form names Bill Darrah as the mason, from an interview of 1978.',
brick='no',bcol='none',stars=3),

N('thomas-gooding-water-tank-house','Thomas Gooding Water Tank House','Shoshone','id','water','standing',43.02577,-114.51490,'exact','view','drive','','1919',
'A round stone tower that held a farm\'s water upstairs and a cool store room below, built for one of the Gooding brothers, '
'sheepmen whose family gave Idaho a governor. The mason signed it: his name and the day are scratched in the mortar beside the door, with two other names near it.',
look='About 20 feet tall and 12 across, slimmer than the mason\'s other tanks, with walls three feet thick and a plain wooden door. The top looks open from the air.',
hook='Signed and dated by its mason in the wet mortar.',
accn='In a private farmyard six miles north and six miles west of Shoshone, about 25 yards from the road. Look from the road; the scratched names cannot be read from there.',
links=[NR('bebba710-a814-43c3-9130-1d2fa24ef1c8'),W('Thomas Gooding Water Tank House'),W('Bill Darrah')],
builder='Bill Darrah',archw='His name is scratched in the mortar, as the National Register form quotes it.',
stone='Bill Darrah, Oct. 19, 1919.',stonew='Scratched in a mortar joint left of the door; the National Register form quotes it.',
brick='no',bcol='none',stars=3),

N('magic-dam-idaho','Magic Dam','Shoshone','id','water','standing',43.25490,-114.35750,'exact','view','drive','','1909–1910',
'This earth dam on the Big Wood River made the farms of Shoshone and Richfield possible. The state\'s highway marker says it was finished in 1910 for $3,000,000 '
'and waters 89,000 acres. Many of the county\'s lava rock houses, barns and water tanks were built in the ten years that followed.',
look='A long bank of earth and rock 129 feet high across a rocky canyon, with the reservoir on one side and a power house and a jet of water on the other. '
'A concrete spillway is to the west. The marker is at a pull-out on Highway 75, about five miles south.',
accn='In Blaine County, just over the line, at the end of a desert road that leaves Highway 75 north of the marker. Fishing and boating on the '
'reservoir are open to the public. Whether you may walk on the dam itself was not checked, so go by the signs.',
links=[L('Historical Marker Database: Magic Dam','https://www.hmdb.org/m.asp?m=109633'),W('Magic Dam'),W('Magic Reservoir')],
brick='no',stars=2),

N('notch-butte-lookout-shoshone','Notch Butte Lookout','Shoshone','id','tower','standing',42.88490,-114.41834,'site','public','drive','','1941',
'A one-room fire lookout of 1941 on top of a small shield volcano, one of the vents in the lava desert south of town. The Bureau of Land Management kept watch over the '
'desert from it for decades, and still used it in emergencies into the 2000s. Then the windows were closed in and it was made a hut for radio gear.',
look='A cab 14 feet square set straight on the ground, not on a tower, now closed in and hung with antennas. Newer radio masts and sheds stand round it. The butte is 4,337 feet '
'high and stands alone, so the view is wide open.',
accn='Three miles south of Shoshone. The Idaho climbing guide says an unsigned dirt road leaves US 93 and climbs to the top, and that you can park low down and walk. '
'Federal land maps show the butte as Bureau of Land Management ground. One map marks the last yards at the radio site as private access, so stop short of it and leave the buildings alone.',
links=[L('Forest Fire Lookouts: Notch Butte','https://firelookout.com/id/notchbutte.html'),L('Idaho: A Climbing Guide: Notch Butte','https://www.idahoaclimbingguide.com/bookupdates/notch-butte/'),
L('Keeping Watch: Notch Butte Lookout','https://cdil.lib.uidaho.edu/keeping-watch/items/notch-butte.html')],
brick='no',stars=2),

# ---- Richfield ----
N('quet-johnson-farm-richfield','Quet Johnson House and Barn','Richfield','id','farm','standing',43.09850,-114.16992,'exact','view','drive','','1910–1911',
'One of the first settlers on the new irrigated land put up what the Register form calls the most elaborate house of all the lava rock buildings in the region. '
'The local paper only remarked that it was made of stone. The barn followed in 1911. The designer is not known.',
look='Two tall stories of black lava trimmed in pale yellow brick, on a ridge over the farms. Nearly every window is a different size and shape, many under brick arches with lava '
'keystones. The back has the best of it: an arched door with curved side panes and a huge shallow-arched window of fifteen panes above. The barn '
'behind has a false front like a livery stable.',
hook='A black and yellow mansion among the farm fields, with hardly two windows alike.',
accn='A private farm three miles north of Richfield, close to the road. Look from the road only.',
links=[NR('4698354f-2e47-44e2-a13f-0a29b79eafac')],
brick='no',bcol='buff',stars=4,starsw='The showpiece of the lava rock buildings, and it stands right by the road'),

N('richfield-pump-house','Richfield Pump House','Richfield','id','water','standing',43.04180,-114.15105,'exact','view','walk','','1909',
'This little building lifted river water up the hill to the new town of Richfield. The irrigation company needed settlers, so it had its draftsman, W. O. Pearce, '
'design a pump house that could pass for a neat small house, and printed its picture in the booklet it used to attract homesteaders. The town paper called it one of the most '
'beautiful buildings in southern Idaho.',
look='A hip-roofed square of very dark lava with buff brick at every corner and window, alone on a bend of the Little Wood River. The '
'oil engine and pump are long gone, and by 1981 so were the floor and most of the glass, though the walls had not a crack.',
hook='A pump house dressed up to sell farms.',
accn='About a mile south of Richfield. Federal land maps show this bend as Bureau of Land Management ground, reached by a dirt track. '
'Rules for the building were not found, so look from outside.',
links=[NR('f5de73b6-e23c-4d42-bb6b-9359e0e38f47')],
arch='W. O. Pearce',builder='Mr. Hayden',archw='The National Register form names W. O. Pearce of the Idaho Irrigation Company as designer and a Mr. Hayden as stonemason, from the Richfield Recorder of 1909.',
brick='no',bcol='buff',stars=3),

N('lemmon-hardware-store-richfield','Lemmon Hardware Store','Richfield','id','shop','standing',43.04945,-114.15358,'exact','view','walk','','1911',
'The Richfield paper followed this store week by week in 1911: digging in August, three masons on the walls in early October, stonework done on October 27, '
'open by December 28. The Lemmon brothers had planned a wooden store and changed their minds, and the paper was pleased, because lava rock '
'"will show up well in that part of town."',
look='A one-story corner shop of lava rock trimmed with yellow brick, with side walls that step down toward the back. In 1981 it still '
'had its counters, fittings and a stamped tin ceiling.',
accn='Main Street at Nez Perce Avenue. Look from the sidewalk. Present use not checked.',
links=[NR('085c08c3-6667-47cf-bd88-79bb8d8e2cd5')],
brick='some',bcol='mixed',stars=2),

N('louis-johnson-barn-richfield','Louis Johnson Barn','Richfield','id','barn','standing',43.02666,-114.22990,'exact','view','drive','','1916',
'A hundred feet of barn on lava rock walls, and once the dance hall of the neighborhood: people climbed an outside stair to dance in the hay loft. It is '
'what is left of Marley, a stop where the wagon road from Kelton, Utah, to the Wood River mines crossed the Little Wood River. The Johnsons kept its store and post office.',
look='Stone to ten feet, wood above, under a long curved-out gambrel roof with a pointed hay hood. Nine small windows run along each side.',
accn='A private farm on Marley Road, southwest of Richfield. The barn is close to the road: look from there.',
links=[NR('efed8ffb-a5af-44a9-9583-d63112e056f4')],
brick='no',bcol='none',stars=3),

N('louis-johnson-water-tank-house','Louis Johnson Water Tank House','Richfield','id','water','standing',43.02498,-114.24510,'exact','view','drive','','1910s',
'The biggest of the county\'s lava rock water towers, built to supply at least four houses as a farmer named Louis Johnson set up his married children on farms '
'around him. Old mining rails set in the concrete ceiling carry the weight of the tank.',
look='A dark stone tower 27 feet tall and 18 feet across with a cone for a roof, like a small castle turret, among farm buildings and trailers.',
accn='In a private farmyard about five miles west of Richfield, some 140 yards from the public road. Look from the road; do not go up the lane.',
links=[NR('031a6734-e9da-4c47-ac50-a3996cd33fd4'),W('Louis Johnson Water Tank House'),W('Bill Darrah')],
brick='no',bcol='none',stars=2),

# ---- Dietrich ----
N('denton-paul-water-tank','Denton J. Paul Water Tank','Dietrich','id','water','standing',42.90875,-114.24184,'exact','view','drive','','c.1918',
'A farm water tank with a ball of black lava on top. The Register form links it to two Basque masons, Ignacio Berriochoa and '
'his helper Julian Pagoaga, whose grandson said he carved lava balls for lifting contests, a Basque sport. Of all the lava rock structures '
'in the 1983 study, this was the only one with a carved ornament.',
look='A stone drum 12 feet high and 12 across. In the middle of the flat top a star-shaped concrete stand held the ball, about eight inches across. Whether it is still in place was not checked.',
hook='A Basque weight lifter\'s stone ball on a farm water tank.',
accn='On a private farm a mile east of Dietrich, about 40 yards from the road. Look from the road.',
links=[NR('00929900-5aeb-421a-9e54-502ee4f32c63'),W('Denton J. Paul Water Tank'),W('Ignacio Berriochoa')],
conf='mixed',brick='no',bcol='none',stars=3),

N('daniel-hunt-house-dietrich','Daniel A. Hunt House','Dietrich','id','house','standing',42.86830,-114.29556,'site','view','drive','','c.1910',
'Nobody knows who laid the stone here, only that the mason seems to have been showing off. The outside has six kinds of arches, and the Register form calls the living room '
'fireplace a tour de force in lava rock. A neighbor remembered passing by wagon as a child in the 1920s and seeing green plants and a canary in the window.',
look='A one-story house with a deep porch on thick tapered stone posts, and dark, close-grained stones picked out for the corners, windows and '
'chimney. Trees have grown up all round it and hide much of it.',
accn='A private house four miles southwest of Dietrich, about 40 yards from the road. Look from the road only; the fireplace cannot be seen.',
links=[NR('0d529878-d2d7-4b03-beea-7cec1db03c27')],
brick='no',bcol='none',stars=2),

# ---- Leads from elsewhere in Idaho ----
N('old-kootenai-county-jail-rathdrum','Old Kootenai County Jail','Rathdrum','id','jail','standing',47.81116,-116.89441,'exact','open','drive','','1892',
'The county first bought steel cells from Montana and had only a shack to keep them in. In 1892 it put this brick jail round them for $5,500. In 1908 the voters '
'moved the county seat to Coeur d\'Alene and the jail became a library, a city hall and a city garage. The historical society saved it from demolition '
'in 2006 and opened it as a museum in 2012.',
look='A square brick building with a pyramid roof, a tall round-arched entry and barred windows high in the walls. A lower wing behind held the cage. '
'The bell tower over the door was gone before the 1960s.',
accn='At 7940 West 2nd Street (802 Second Street in older sources). Run by the Rathdrum-Westwood Historical Society. A county brochure with no date on it gives Saturdays and Sundays, noon to 4, '
'Memorial Day to Labor Day, and tours by appointment at 208-625-0014.',
links=[NR('c439e770-558a-4cbb-9584-f5e7e1926a3d'),L('Rathdrum-Westwood Historical Society: the old jail','https://www.rathdrumhistory.com/the-old-kootenai-county-jail/'),
L('Idaho Heritage Trust','https://www.idahoheritagetrust.org/?p=3316'),L('Kootenai County history brochure','https://www.kcgov.us/DocumentCenter/View/30453/Kootenai-County-History-Brochure')],
hours='?',arch='Galbraith and Fuller',builder='O\'Sullivan Brothers',archw='The National Register form: designed by Galbraith and Fuller of Missoula, Montana; O\'Sullivan Brothers of Coeur d\'Alene held the contract.',
brick='?',stars=3),

N('twin-falls-county-courthouse-id','Twin Falls County Courthouse','Twin Falls','id','gov','standing',42.55865,-114.46748,'exact','view','walk','','1911',
'When it was finished in 1911 this was the tallest building in Twin Falls and the first with an elevator. The county jail was '
'hidden on the third floor until the late 1980s, round a skylit hall and out of sight from the street.',
look='Yellow brick with a base, columns, pediment and cornice of pale Bedford limestone. Two-story Ionic columns frame an arched window on the side toward the city '
'park. Inside, SAH Archipedia says, the columns change with each floor: Doric, then Corinthian, then Ionic.',
hook='The jail was upstairs, and you could not tell from outside.',
accn='425 Shoshone Street North, facing City Park. A working county building: look from the park, or go in during office hours, which were not checked.',
links=[L('SAH Archipedia: Twin Falls County Courthouse','https://sah-archipedia.org/node/12828'),L('Courthouses.co: Twin Falls County','https://courthouses.co/?p=10340')],
arch='C. Harvey Smith',builder='George Curley',archw='SAH Archipedia names C. Harvey Smith of Spokane as architect; Courthouses.co names George Curley of Salt Lake City as contractor.',
brick='no',bcol='buff',stars=3),

N('shoshone-county-courthouse-wallace','Shoshone County Courthouse','Wallace','id','gov','standing',47.47137,-115.92194,'exact','view','walk','','1905–1907',
'The courthouse of the silver mines is built out of them: its concrete blocks were cast locally with mine tailings. The blocks proved soft, so the walls were later '
'covered in stucco. Clarence Darrow came here to defend Steve Adams in the case that followed the murder of former governor '
'Frank Steunenberg. The building came through the great fire of 1910.',
look='A white three-story block on a high base, with tall arched windows round the middle door, flat fluted columns, a balcony and a line of dentils under the cornice.',
hook='A courthouse cast from mine waste.',
accn='700 Bank Street. A working county building: look from the street. Office hours were not checked.',
links=[L('Courthouses.co: Shoshone County, Idaho','https://courthouses.co/?p=10334'),L('Idaho Heritage Trust','https://www.idahoheritagetrust.org/projects-grants/1907-shoshone-county-courthouse/'),
L('Waymarking: Shoshone County Courthouse','https://www.waymarking.com/waymarks/WM2B8K_Shoshone_County_Courthouse_Wallace_Idaho')],
arch='Stritesky and Sweatt',builder='August Ilse',archw='Courthouses.co names Lewis R. Stritesky and Robert C. Sweatt of Spokane as architects and August Ilse as contractor.',
conf='mixed',brick='no',bcol='none',stars=3),

N('camas-county-courthouse-fairfield','Camas County Courthouse','Fairfield','id','gov','standing',43.34572,-114.79236,'exact','view','walk','','1915–1916',
'This was a bank before it was a courthouse. George Horrell, who managed the bank, supervised the building work. The bank later failed, and Courthouses.co says he '
'went to prison over it. The county, which had been renting rooms since 1917, moved in about 1935.',
look='A plain two-story block of buff brick with a flat roof on the main corner of a town of about 440 people. The courtroom is upstairs.',
hook='The bank failed, the banker went to jail, and the building became the courthouse.',
accn='501 Soldier Road, at Willow Avenue. A working county building: look from the street. Office hours were not checked.',
links=[L('Courthouses.co: Camas County','https://courthouses.co/?p=10263'),L('US County Courthouses: Camas County','https://uscountycourthouses.org/?p=10847'),
L('Camas County','https://camascounty.id.gov/camas-county-courthouse')],
brick='no',bcol='buff',stars=2),

N('mcnutt-building-salmon','McNutt Building','Salmon','id','shop','standing',45.17621,-113.89623,'exact','view','walk','','1900–1901',
'McNutt came to the gold camp of Leesburg in 1866 with goods for the miners, sold them with free delivery by burro, and years later put the money into this '
'corner block. You loaded the burro yourself, led it home and turned it loose, and it walked back. The county had its offices and courtroom upstairs from 1901 to 1909.',
look='A two-story store of local brick, with slanted corbel courses along the top and brows of raised brick over the windows. The sills are local stone.',
hook='Built on gold claims and burros that found their own way back.',
accn='301 Main Street, at South Terrace Street. A store for more than a century, long known as McPherson\'s. Look from the sidewalk; whether it is open now was not checked.',
links=[L('Historical Marker Database: the McNutt Building','https://www.hmdb.org/m.asp?m=306374'),L('Courthouses.co: Lemhi County','https://courthouses.co/?p=10308')],
brick='yes',bcol='red',stars=2),
]

PIN_NOTES={
'notch-butte-lookout-shoshone':'On the building at the very top, next to the point the lookout lists give. Several radio huts stand close together, so which one was the lookout is likely, not certain.',
'shoshone-historic-district-id':'Set on South Rail Street at the Birch Street crossing, between the two rows of old storefronts, from the map in the National Register form.',
'lincoln-county-courthouse-shoshone':'On the roof of the courthouse in the middle of its shaded block, which agrees with the map in the National Register form.',
'shoshone-masonic-hall-museum':'On the long red roof beside the Episcopal church, building 3 on the map in the National Register form.',
'hotel-shoshone-columbia':'Placed from the map in the National Register form, on the taller flat-roofed building in the middle of the block, which throws its shadow over the roof next door. The aerial cannot show the front.',
'mcfall-hotel-shoshone':'On the green and white roof at North Rail and Birch Streets, building 11 on the map in the National Register form.',
'shoshone-union-pacific-depot':'On the long station roof beside the tracks, building 12 on the map in the National Register form.',
'shoshone-methodist-church':'On the main roof of the church at West C and South Birch Streets, building 2 on the map in the National Register form; the steeple shows at the street end.',
'baugh-building-shoshone-showhouse':'On the tall roof that shades the low shops west of it, matched to the photograph and map of 1975.',
'shoshone-american-legion-hall':'On the hall\'s cross-gabled roof at West A and Greenwood Streets, a few yards from the form\'s point.',
'arambarri-boarding-house-shoshone':'On the long green roof with dormers on North Greenwood Street, about 28 yards from the form\'s point.',
'jc-penney-building-shoshone':'On the corner building at South Rail and Greenwood Streets, at the form\'s point.',
'purdum-livery-stable-shoshone':'On the walled building below the water tower, which stands behind the stable in the form\'s photograph of 1979. The form\'s own point falls about 33 yards west, on a newer building.',
'custer-slaughter-house-shoshone':'On the small hipped roof with the tower, seen by its shadow, about 200 yards south of the highway.',
'myers-school-shoshone':'On the damaged roof beside a single tree in the field, at the place the form describes.',
'ben-darrah-water-tank':'On the round tank; the sunken well house shows just south of it.',
'thomas-gooding-water-tank-house':'On the small round tower between the house and the farm buildings, as the form says.',
'magic-dam-idaho':'On the crest of the dam, above the power house.',
'quet-johnson-farm-richfield':'On the roof of the house beside the road. The barn is about 50 yards north.',
'richfield-pump-house':'On the small hipped roof on the river bend, at the form\'s point.',
'lemmon-hardware-store-richfield':'On the corner building at the form\'s point. Part of the roof toward the back looks patched or open.',
'louis-johnson-barn-richfield':'On the long barn roof beside the road, at the form\'s point.',
'louis-johnson-water-tank-house':'On the round cone-shaped roof in the farmyard.',
'denton-paul-water-tank':'On the round tank between the long shed and the farmyard.',
'daniel-hunt-house-dietrich':'On the roof that shows through the trees at the form\'s point. Trees hide the outline, so the exact middle of the house is not certain.',
'old-kootenai-county-jail-rathdrum':'On the hipped roof beside the lodge hall on 2nd Street, at the address point.',
'twin-falls-county-courthouse-id':'On the courthouse roof, from the OpenStreetMap point; the columned front faces the park.',
'shoshone-county-courthouse-wallace':'On the courthouse roof, at the OpenStreetMap point.',
'camas-county-courthouse-fairfield':'On the building at the corner of Soldier Road and Willow Avenue, from the OpenStreetMap point.',
'mcnutt-building-salmon':'On the large flat-roofed block at Main and South Terrace Streets, the corner the marker and the address give.',
}
