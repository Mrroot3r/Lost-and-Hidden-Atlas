from data_b import N
from data_ma import W
BATCH={'key':'cbridge_ky_kyfo','label':'Covered bridges, Kentucky','added':'2026-12-22 21:24'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%27'+n+'%27+AND+STATE_CODE_001%3D%2721%27&outFields=*&returnGeometry=false&f=html']
S=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
NL=['Covered bridge society newsletter, summer 2025 (PDF)','https://www.coveredbridgesociety.org/newsletters/nspcb-newsletter-summer2025.pdf']
def H(t,u): return [t+', Hultgren covered bridge pages','https://hultgren.org/bridges/'+u]
NOLOT=' No parking lot was found: pull well off the road and do not block the bridge.'
PLACES=[
N('cabin-creek-covered-bridge-tollesboro','Cabin Creek Covered Bridge','Tollesboro','ky','bridge','standing',38.609397,-83.621277,'exact','public','walk','','about 1867 to 1873; arches added about 1914; restored 2014',
 "The boards stop short of the eaves here, so a strip of daylight runs the whole length of the bridge. Nobody agrees who put it up: a family named Henderson claimed it, others said Jacob Bower, and old court records speak of a Mr. Bryant of Ohio. The year is just as loose, with 1867, 1871 and 1873 all in print. Storm damage shut it in 1983, and it stayed shut until a rebuilding that cost a little over a million dollars was celebrated in May 2014.",
 look='A single span of 114 feet on limestone abutments, with wooden arches bolted to the older frame about 1914 by Louis Bower. The creek under it is thought to be named for a pioneer cabin.',
 hook='A slot of light under the eaves from end to end.',
 accn='Beside KY 984 where Cabin Creek Road meets it, about a quarter mile east of the Mason County line. State owned. Closed to vehicles; it was reopened for people on foot in 2014.'+NOLOT,
 links=[W('Cabin Creek Covered Bridge'),R('76000912'),['Cabin Creek bridge reopening, WMKY radio (2014)','https://www.wmky.org/transportation/2014-05-05/cabin-creek-bridge-reopening'],H('Cabin Creek','cabin-creek'),['Cabin Creek, coveredbridges.net','https://coveredbridges.net/kentucky-bridges/cabin-creek'],S],conf='mixed',brick='no'),
N('goddard-covered-bridge-flemingsburg','Goddard Covered Bridge','Goddard','ky','bridge','standing',38.362334,-83.615491,'exact','public','drive','','about 1864; moved about 1932; restored 1968 and 2006',
 "Look through this bridge and a country church stands framed at the far end. That view of Goddard Methodist Church has made it what one guide calls the most photographed covered bridge in Kentucky. It is also the last in the state with a Town lattice, walls of crossed planks pinned together with wooden pegs. It did not start here: when the highway was rebuilt about 1932 it was taken apart and put up again on this spot, one to two miles from the first.",
 look='A short, plain bridge over Sand Lick Creek. Its length is given as 60, 63 and even 90 feet. The roof, siding and floor beams were renewed between 2004 and 2006.',
 hook='A church framed in the doorway of a covered bridge.',
 accn='On KY 3110 just off KY 32, at Goddard. State owned and open to cars when inspected in 2024, with a weight limit posted and just under 12 feet of headroom. Read the sign before driving on.'+NOLOT,
 links=[W('Goddard Bridge'),R('75000756'),['White Bridge, SAH Archipedia','https://sah-archipedia.org/buildings/KY-01-069-0020'],H('Goddard','goddard'),F('035B00073N'),S],conf='mixed',brick='?'),
N('hillsboro-covered-bridge-grange-city','Hillsboro Covered Bridge','Grange City','ky','bridge','standing',38.254836,-83.653199,'exact','public','walk','','about 1865 to 1870; repaired 2025',
 "Both of its red stone abutments were giving way and the whole bridge sagged before a crew set it straight in 2025. It has stood idle since 1968, when the highway was moved to a new bridge about 50 yards upstream. The work gave it a new roof and new siding, and the county planned to dedicate it on October 3, 2025, along with its near twin at Ringos Mill, which may be by the same unknown builder.",
 look='A yellow pine frame of upright posts and paired slanting braces over Fox Creek. Sources give the length as anything from 80 to 94 feet.',
 accn='Beside KY 111 on its west side, about 2.8 miles south of Hillsboro. County owned. Closed to cars since 1968.'+NOLOT,
 links=[W('Hillsboro Covered Bridge'),R('76000881'),NL,S],brick='no'),
N('ringos-mill-covered-bridge-hillsboro','Ringos Mill Covered Bridge','Ringos Mills','ky','bridge','standing',38.268601,-83.610366,'exact','public','walk','','1867; repaired 2025',
 "A grist mill once ground grain fifty yards downstream, and the bridge took its name. The creek's own name has a sadder source: Fox Creek is said to be named for Arthur Fox, who drowned in it. Repairs announced as finished in March 2025 replaced the four corner pieces that carry the frame, spliced the rotted posts and kept the old floor.",
 look='A yellow pine frame boarded on both sides with yellow poplar, with openings under the eaves, on red stone abutments now faced with concrete. It is between 81 and 90 feet long, depending on who measured.',
 accn='Beside KY 158 at Ringos Mills, over Fox Creek. County owned. Closed to cars.'+NOLOT,
 links=[W('Ringos Mill Covered Bridge'),R('76000880'),NL,S],brick='no'),
N('johnson-creek-covered-bridge-mount-olivet','Johnson Creek Covered Bridge','Mount Olivet','ky','bridge','standing',38.481875,-83.978237,'exact','public','walk','','1874 or 1882; arches added about 1912',
 "Jacob Bower built covered bridges around northern Kentucky, and this is the only one of his known to be left. He used a Smith truss, a pattern of slanting timbers found on no other bridge in the state. The year is usually given as 1874, but a Maysville newspaper of December 1882 reported him building it then. His son Louis added the arches about 1912.",
 look='A tunnel 16 feet wide and a little over 110 feet long, with a big wooden arch along each side.',
 accn='Beside KY 1029 just south of Swart Road, about 4 miles north of Blue Licks Battlefield State Park. County owned. Closed to cars.',
 links=[W('Johnson Creek Covered Bridge'),R('76000941'),S],conf='mixed',brick='?',th=[38.48217,-83.97807],thn='Small parking area at the bridge',builder='Jacob N. Bower',archw='Named in the National Register record'),
N('dover-covered-bridge','Dover Covered Bridge','Dover','ky','bridge','standing',38.750301,-83.878741,'exact','view','drive','','1835 or about 1845; closed since the flood of 2017',
 "Travelers once paid a toll to cross here, on what is thought to be the oldest covered bridge in Kentucky. A tornado damaged it and it was mended in 1966 for $16,000. In July 2017 a flood swept away two of its steel beams and shoved it off its base. It was braced for $75,000 and has been closed ever since; in 2022 a full repair was priced at a million dollars or more and had not begun.",
 look='A small bridge of 61 to 63 feet over Lee\'s Creek, with a metal roof and concrete abutments. Iron beams were put under it in past repairs. It stands right beside the road bridge that replaced it in 2006.',
 accn='About a tenth of a mile south of KY 8, at Dover. The bridge inventory gives the state as its owner, though one list says the county. Closed to everyone when inspected in October 2024: look at it from the new road bridge. No parking lot was found: pull well off the road.',
 links=[W("Lee's Creek Covered Bridge"),R('76000923'),['Dover covered bridge, oldest of its kind (2022 article)','https://www.aol.com/dover-covered-bridge-oldest-kind-133040758.html'],H('Dover','dover'),F('081B00048N'),S],conf='mixed',brick='no'),
N('walcott-covered-bridge-brooksville','Walcott Covered Bridge','Brooksville','ky','bridge','standing',38.733104,-84.098173,'exact','public','walk','','about 1880; moved and rebuilt about 2001',
 "Confederate riders under Basil Duke crossed Locust Creek here on September 27, 1862, on their way back from the raid on Augusta. They used an older bridge of 1824. The one you see replaced it about 1880, and a hewn beam from the first was built into it. Floods in 1997 and 1998 did so much harm that it was moved about 400 feet and put up again around 2001.",
 look='A white bridge of about 75 feet with poplar siding, on stone abutments. The frame mixes two patterns, kingpost and queenpost.',
 accn='Beside KY 1159 just north of KY 9, the AA Highway. Closed to cars. One list calls it private, while a longer history says the county historical society passed it to the state parks department in 1993.',
 links=[W('Walcott Covered Bridge'),R('75000738'),H('Walcott','walcott'),S],conf='mixed',brick='no',th=[38.73289,-84.09876],thn='Parking area by the bridge'),
N('mount-zion-covered-bridge-mooresville','Mount Zion Covered Bridge ruins','Mooresville','ky','bridge','ruins',37.828022,-85.256407,'exact','view','drive','','1865 or 1871; burned March 9, 2021',
 "Kentucky's longest covered bridge had been restored only four years when it burned on March 9, 2021, and arson was suspected. What is left is the stone: an abutment on each bank and the pier in the middle of Beech Fork. The Register record says the Barnes brothers, H. L. and William, built it in 1871; other lists say 1865.",
 look='Bare masonry standing in and beside the river, close to the modern road bridge. The two wooden spans came to somewhere between 211 and 280 feet, depending on the source.',
 hook='Restored in 2017, burned in 2021.',
 accn='On KY 458 at Mooresville, over Beech Fork. The stonework is right beside the road bridge and can be seen from it. No parking lot was found: pull well off the road, and do not stop on the bridge.',
 links=[W('Mount Zion Covered Bridge'),R('76000958'),S],conf='mixed',brick='?'),
]
PIN_NOTES={
'cabin-creek-covered-bridge-tollesboro':'Pin on the roof as seen on the federal aerial picture.',
'goddard-covered-bridge-flemingsburg':'Pin is the mapped bridge line; the federal aerial picture shows its roof there.',
'hillsboro-covered-bridge-grange-city':'Pin on the roof as seen on the federal aerial picture, just west of the newer road bridge.',
'ringos-mill-covered-bridge-hillsboro':'Pin is the mapped line of the covered bridge beside KY 158; the aerial pictures show its roof there.',
'johnson-creek-covered-bridge-mount-olivet':'Pin is the mapped line of the covered bridge beside KY 1029; the aerial pictures show its roof there.',
'dover-covered-bridge':'Pin on the roof as seen on the federal aerial picture, beside the newer road bridge.',
'walcott-covered-bridge-brooksville':'Pin is the mapped line of the covered bridge beside KY 1159; the aerial pictures show its roof there.',
'mount-zion-covered-bridge-mooresville':'Pin on the stone pier in the river; the federal aerial picture shows the pier and both abutments with no bridge on them. The satellite picture is older and still shows the bridge.',
}
