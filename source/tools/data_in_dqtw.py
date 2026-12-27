#!/usr/bin/env python3
# Crawford County, Indiana (Marengo, Leavenworth, Milltown, English, Alton), and five rock, cave and theatre leads from Ohio,
# Michigan and Martin County, Indiana. Batch in_dqtw, December 27, 2026. Sources: the National Register form for the Proctor
# House, Indiana Landmarks, the Historical Marker Database, the Indiana Geological Survey, the Indiana Memory collections, the
# Forest Service, Ohio History Connection, BridgeLookup, HistoricBridges.org, the Living New Deal, Ted Shideler's courthouse
# pages, Wikipedia and local visitor pages. Every pin was looked at on Esri satellite pictures, some beside old USGS maps.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'in_dqtw','label':'Indiana: Crawford County','added':'2026-12-27 04:03'}

PLACES=[
N('william-proctor-house-marengo','William Proctor House','Marengo','in','house','standing',38.36675,-86.32786,'exact','view','drive','','1832',
'A two-story brick farmhouse of 1832 that was also a stagecoach stop. It stands at an angle to today\'s highway because it was '
'built to face the old stage road between Leavenworth and Indianapolis. From 1835 the post office of Proctorville was here, with '
'a Proctor as postmaster, until it moved to Marengo in 1852. The house was falling down by 2004, when the town gave it to the '
'county historical and genealogical society; it was listed on the National Register in 2013 and its repair was celebrated in 2019.',
look='A Federal house one room deep with later Italianate details. The front is laid in Flemish bond and was painted light gray when it was listed, with bare brick at the back; that wall shows red from the air. The '
'cornice is the odd part: a curved cove built up in brick. The brick was probably made on the farm, and the limestone '
'foundation came off the property. An old railroad depot has been moved onto the grounds, and the family cemetery, with a stone '
'of 1835, is across Whiskey Run.',
accn='7037 East State Road 64, reached from Industrial Park Road. It belongs to the county historical society and is used for school '
'groups and events. No regular hours were found, so look from outside.',
links=[L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/99079fa2-63b9-4e4c-8fe2-47296b7e6161'),
L('Indiana Landmarks: preserving the William Proctor House','https://www.indianalandmarks.org/2019/11/preserving-crawford-countys-william-proctor-house/'),
L('Historical marker','https://www.hmdb.org/m.asp?m=193696'),L('Indiana Bicentennial Commission','https://www.in.gov/ibc/2460.htm')],
brick='some',bcol='mixed',stars='3'),

N('fredonia-courthouse-ruins','Fredonia courthouse ruins','Fredonia','in','gov','ruins',38.17698,-86.38406,'site','view','walk','','1821',
'What is left of the courthouse of 1821, called the first brick building in Crawford County. Fredonia was the county seat until '
'about 1840 (sources say 1840 or 1843), when Leavenworth took it. The empty courthouse became a Methodist church, and it burned in 1972. A history '
'of 1889 already said of Fredonia that its old houses were "fast tumbling down and going to decay".',
look='The west wall, a stack of brick at the northeast corner, and a half-round apse that may have been added by the church. They stand '
'in a clump of trees near the corner of two gravel lanes, with a weathered sign.',
accn='About 300 feet west of the main road through Fredonia, along the gravel lane marked Old Courthouse Road, four miles south of '
'Leavenworth. No source read says who owns the ruin, and there are homes beside it: look from the lane. The walls are loose.',
links=[L('Ted Shideler: Crawford County\'s courthouse ruins','https://tedshideler.com/2024/03/02/crawford-countys-courthouse-ruins/'),
W('Fredonia, Indiana')],conf='mixed',
builder='Thom Brothers',archw='Ted Shideler\'s page on the ruins names the Thom Brothers as the builders.',
brick='?',stars='4'),

N('lock-and-dam-44-valve-house-leavenworth','Lock and Dam 44 valve house','Leavenworth','in','canal','standing',38.18468,-86.33277,'exact','view','walk','','1919–1972',
'The control house of an Ohio River dam that is gone. Lock and Dam 44 was one of the river\'s 51 wooden wicket dams, whose gates '
'were raised in low water and laid flat in high. Work began in 1919 and took about seven years; one writer dates this house to 1925. The dam closed in 1972 '
'when Cannelton replaced it, and its walls were dynamited.',
look='A tall square brick building on the riverbank. A visitor in 2013 found it abandoned but largely intact: a steam boiler '
'below, an engine and pulleys above, yellow brick inside, a bay window over the water, and a flood gauge painted beside the door, '
'with every window broken. It still has its roof in recent satellite pictures.',
accn='On the river bottom southeast of Old Leavenworth. A state-road marker says the lock site is now a historical park with a '
'public boat ramp. The house was fenced and unsafe in 2013: look from outside. Who looks after it was not found.',
links=[L('Historical marker: Lock and Dam No. 44','https://www.hmdb.org/m.asp?m=207101'),
L('Eerie Indiana: abandoned lock and dam valve house (2013)','https://eerie-indiana.blogspot.com/2013/06/abandoned-lock-and-dam-valve-house.html')],conf='mixed',
brick='?',stars='3'),

N('old-leavenworth-riverfront','Old Leavenworth','Leavenworth','in','town','standing',38.19550,-86.34400,'area','public','walk','','1818–1937',
'The river town that moved uphill. Leavenworth was laid out in the 1810s (one marker says 1814, another 1818), was the county seat from 1843 '
'until English took the courthouse in the 1890s, and built flatboats and skiffs. River mussels were cut into pearl buttons in a factory '
'that took over the old courthouse. The Ohio flood of 1937 wrecked the town, and a new one was built on the bluff.',
look='The old street grid on the flat by the river, thinly built now. An account of 2023 says a few brick buildings '
'survived the flood, among them the former Leavenworth State Bank and the former Odd Fellows hall.',
accn='Public streets below State Road 62. The buildings are private: look from the street. The overlook on State Road 62 east of '
'town has marker boards on the skiffs, buttons and dam.',
links=[L('State historical marker: Leavenworth','https://www.hmdb.org/m.asp?m=207137'),
L('Marker: button factory','https://www.hmdb.org/m.asp?m=207100'),L('Marker: Leavenworth skiffs','https://www.hmdb.org/m.asp?m=207098'),
L('Living New Deal: Town of Leavenworth','https://livingnewdeal.org/sites/town-of-leavenworth-leavenworth-in')],conf='mixed',
brick='some',stars='3'),

N('stephensons-general-store-leavenworth',"Stephenson's General Store",'Leavenworth','in','shop','standing',38.20058,-86.34439,'exact','open','drive','','1939',
'A general store rebuilt from its own flooded wreck. John Ed Stephenson bought an 1870s hardware store on the riverfront in 1917. '
'The 1937 flood put 17 feet of water in it, and he put up this one on the bluff with framing, posts and windows saved from the old '
'building. It opened here in 1939, in the new town that the Works Progress Administration and the Red Cross built. The family '
'closed it in 2008 and new owners reopened it.',
look='Cabinets and counters from the late 1800s, a machine that cut buttons out of mussel shells, and photographs of the flood.',
accn='618 West State Road 62.',hours='Monday to Saturday 7:30 am to 6 pm in an article of 2017; no newer hours were found, so check first.',
links=[L('Visit Indiana: 100 years of Stephenson\'s','https://visitindiana.in.gov/blog/post/stephensons-general-store-100-years-of-history/'),
L('My Indiana Home: Leavenworth','https://my-indiana-home.com/?p=15163'),
L('MuseumsUSA','https://museumsusa.org/museums/info/15064'),
L('Living New Deal: Town of Leavenworth','https://livingnewdeal.org/sites/town-of-leavenworth-leavenworth-in')],
brick='?',stars='2'),

N('archibald-falls-bridge','Archibald Falls Bridge','Alton','in','bridge','standing',38.14202,-86.40289,'exact','public','drive','','1892',
'A steel truss bridge of 1892 over the Little Blue River whose two spans do not match: each came from a different builder. It is '
'169 feet long and one lane wide, and is rated eligible for the National Register.',
look='Two through trusses end to end, so you drive between the sides and under the overhead bracing. Compare the two spans as you '
'cross.',
accn='On a county road northeast of Alton. It has been rebuilt at least once (2005 in one record, '
'2022 in another) and its condition was rated poor.',
links=[L('BridgeLookup record','https://bridgelookup.com/bridge/148948'),
L('HistoricBridges.org','https://historicbridges.org/bridges/browser/?bridgebrowser=indiana/archibaldfallsbridge/')],
brick='no',stars='3'),

N('alton-fredonia-road-bridge','Alton-Fredonia Road bridge','Alton','in','bridge','standing',38.12115,-86.41302,'exact','public','drive','','1900',
'A steel through truss of 1900 over the Little Blue River, close to where it meets the Ohio. It was rebuilt in 2009 and is rated '
'eligible for the National Register.',
look='An old-style truss bridge you drive through, a short way downstream from the bridge at Archibald Falls.',
accn='On the public road between Alton and Fredonia.',
links=[L('BridgeLookup record','https://bridgelookup.com/bridge/alton-fredonia-rd-over-little-blue-river-148949')],
brick='no',stars='2'),

N('totten-ford-bridge-milltown','Totten Ford Bridge','Milltown','in','bridge','standing',38.37728,-86.25947,'exact','public','drive','','1910',
'A one-span steel through truss of 1910 that carries a county road over the Blue River north of Milltown, on the line between '
'Crawford and Harrison Counties. It was rebuilt in 1995 and is rated eligible for the National Register.',
look='A single truss over a wooded river, one of three old truss bridges still carrying county roads around here.',
accn='On County Road 590 North, a public road.',
links=[L('BridgeLookup record','https://bridgelookup.com/bridge/148925')],
brick='no',stars='2'),

N('milltown-lime-kiln','Milltown lime kiln','Milltown','in','industry','ruins',38.34630,-86.27720,'area','view','drive','','1887',
'A stone kiln that burned Milltown limestone into lime for the J. B. Speed company from 1887. The works had two stone kilns and '
'two of steel, and turned out 375 bushels a day. In 1903 it was the only plant in Indiana making hydrated lime, and Milltown was '
'the last place in the state to make lime for sale, in 1953.',
look='A weathered stone kiln that has lost its wooden supports. The state geological survey wrote in 1974 that the stone kilns here were "among the best preserved '
'in the state". A visitor in 2009 found part of the back fallen in.',
accn='On private ground near an old quarry on the northwest side of town. In 2009 the owner, who ran a small flea market beside it, let '
'people walk up for photographs, and it could be seen from the road. Whether that still holds, or the kiln still stands, was not '
'confirmed: ask first, and do not go in or climb it.',
links=[L('The Lime Industry of Indiana, Indiana Geological Survey, 1974 (PDF)','https://scholarworks.iu.edu/dspace/bitstream/2022/27496/1/B42J_A1b.pdf'),
L('Geocaching.com: Milltown lime kiln (2009)','https://www.geocaching.com/geocache/GC1YDHJ')],conf='lead',
brick='no',stars='3'),

N('milltown-mill-site-and-dam','Milltown mill site and dam','Milltown','in','mill','traces',38.34039,-86.27411,'exact','public','walk','','c.1820; dam about 1930',
'The dam and mill that named the town. Seth Leavenworth dammed the Blue River here about 1820 for a grist mill and a sawmill. A four-story mill '
'replaced them in 1868, and the present dam is from about 1930. Milling stopped in 1942 and the building was torn down '
'in 1957.',
look='The dam, which holds the river back for more than a mile, and the pool behind it. Nothing of the mill was seen from the air.',
accn='The dam is listed as a public access to the river. Stay off it: the water at low dams is dangerous.',
links=[L('Indiana Memory: the mill at Milltown','https://digital.library.in.gov/Record/HCPL_p17251coll20-14'),W('Blue River (Indiana)')],
builder='Hotstetter brothers',archw='The Indiana Memory record names the Hotstetter brothers as builders of the four-story mill of 1868.',
brick='?',stars='2'),

N('marengo-academy-site','Marengo Academy site','Marengo','in','school','marker',38.37797,-86.34791,'site','public','drive','','1869–1902',
'A marker for a private school that taught Marengo from 1869 to 1902. Its building of 1874 was gone by 1910.',
look='The marker. Nothing of the school is left.',
accn='Roadside marker.',
links=[L('Historical marker','https://www.hmdb.org/m.asp?m=264883')],
brick='?',stars='1'),

N('marengo-quarry-and-warehouse','Marengo quarry and underground warehouse','Marengo','in','mine','standing',38.36766,-86.34043,'site','view','drive','','1887',
'A limestone quarry of 1887 that went underground in the 1930s and ended up as a warehouse. The Garrow brothers opened it; from 1936 the stone was '
'mined from rooms held up by pillars of rock. The rooms cover nearly four million square feet, about 160 feet down. '
'The federal government leased space in 1986, and it has held some ten million army ration packs and 400,000 tires.',
look='The cut rock face of the old open quarry on the south side of Marengo.',
accn='Private and working: no tours were found. Look from the public road only.',
links=[W('Marengo warehouse')],brick='no',stars='2'),

N('milltown-shoe-tree','Milltown Shoe Tree','Milltown','in','curio','standing',38.27880,-86.30727,'area','view','drive','','date not known',
'A tree at a country crossroads hung with old shoes. How it began was not settled by anything read; one writer guesses the '
'1970s. Lightning burned the first tree, and the shoes have spread to its neighbors at the four-way stop.',
look='Old shoes tied by the laces, high in the branches.',
accn='About three miles south of Milltown on Devils Hollow Road, a gravel road through woods, just past Pilot Knob Road, on the right.',
links=[L('Roadside America','https://www.roadsideamerica.com/tip/2679'),
L('Eerie Indiana: the famous Shoe Tree','https://eerie-indiana.blogspot.com/2013/11/the-famous-shoe-tree-milltown-indiana.html?m=1')],
brick='no',stars='2'),

N('hemlock-cliffs','Hemlock Cliffs','English','in','rock','standing',38.27784,-86.53748,'site','public','hike','','people here some 10,000 years ago',
'A box canyon of sandstone cliffs, seasonal waterfalls and rock shelters in the Hoosier National Forest. The Forest Service says digs here '
'point to Native people as early as 10,000 years ago.',
look='A large half-circle rock shelter at the head of the canyon, waterfalls that can freeze in winter, and hemlock trees in the cool bottom. Parts of the path are steep and slippery when wet.',
accn='Hoosier National Forest, open all year. Stay on the trail. The Forest Service asks visitors not to go into the rock shelters, '
'which are sacred, and closes caves for part of the year.',
links=[L('Hoosier National Forest: Hemlock Cliffs','https://www.fs.usda.gov/r09/hoosier/recreation/trails/hemlock-cliffs-special-place-and-trail')],
th=[38.27744,-86.53898],thn='The Forest Service trailhead lot.',
brick='no',stars='3'),

N('old-english-town-site','Old English town site','English','in','town','traces',38.33500,-86.46450,'site','public','drive','','1839–1990s',
'A county seat that was picked up and moved. English was laid out in 1839 as Hartford and won the courthouse from Leavenworth in the '
'1890s. Floods came in 1959, 1964, 1979 and 1990; the one in 1979 ran 13 feet deep down Main Street. '
'The town then moved to a hill about a mile northeast and 265 feet higher, for about 20 million dollars, most of it done by 1999.',
look='An empty grid of streets on the creek bottom, beside a golf course laid out over part of the old town. Some houses still stand on the east side.',
accn='Old public streets off State Road 64. The golf course is private business ground, and the houses are lived in.',
links=[L('Ted Shideler: the courthouse of 1958','https://tedshideler.com/2024/05/22/the-crawford-county-courthouse-in-indiana-1958-2004/'),
L('Ted Shideler: the courthouse in new English','https://tedshideler.com/2024/05/30/the-crawford-county-indiana-courthouse-in-new-english-2003/'),
W('English, Indiana')],conf='mixed',
brick='?',stars='2'),

N('jug-rock-shoals','Jug Rock','Shoals','in','rock','standing',38.68337,-86.79995,'site','public','walk','','described 1871',
'A sandstone pillar shaped like a jug, with a flat layer on top called the stopper. The state geology report of 1871 put it at 42 feet high '
'and described it on the road to Indian Sulphur Springs. It is a mascot of the Shoals schools.',
look='A free-standing rock in the woods beside the highway. Wikipedia calls it the largest rock of its kind, free-standing and flat-topped, east of the Mississippi.',
accn='A state nature preserve. The way in is a small gravel turnoff, room for about one car, at Albright Lane on US 50, then a short '
'steep path. Do not block the private driveway beside it.',
links=[W('Jug Rock'),L('Roadside America','https://www.roadsideamerica.com/tip/23617')],
brick='no',stars='3'),

N('inscription-rock-kelleys-island','Inscription Rock','Kelleys Island','oh','rock','standing',41.59278,-82.70694,'exact','public','walk','','carved about 1200–1600',
'A flat slab of limestone on the Lake Erie shore, about 32 by 21 feet, with more than 100 images carved by Native people between about 1200 and 1600. It was found again '
'in 1833, partly buried in the shoreline, and Colonel Eastman of the Army made detailed drawings in 1851. A second carved rock, on the north '
'shore, was dynamited by quarry workers.',
look='The top of the rock from a viewing platform, under a roof. The limestone is soft and the lake wears at it.',
accn='Run by the Ohio History Connection. Free, open in daylight every day. The ferry from Marblehead runs from early April until the Sunday '
'before Thanksgiving. Keep off the rock.',
links=[L('Ohio History Connection','https://www.ohiohistory.org/?p=740'),W('Inscription Rock (Kelleys Island, Ohio)')],
brick='no',stars='3'),

N('perrys-cave-put-in-bay',"Perry's Cave",'Put-in-Bay','oh','rock','standing',41.64725,-82.82934,'site','open','walk','','found 1813, by the story',
'A limestone cave under South Bass Island, 40 or 52 feet down depending on the account, open to visitors since the 1870s. The local story is that the men of '
'Commodore Perry\'s fleet found it in 1813 and drew water from it before the Battle of Lake Erie.',
look='Steps down into the rock, stalactites, and an underground stream that stays about 50 degrees all year.',
accn='979 Catawba Avenue, at the Perry\'s Cave Family Fun Center. The island is reached by ferry.',
hours='10 am to 5 pm daily, weather permitting; the page gives no months, so check outside summer.',
links=[L('Put-in-Bay visitor page','https://putinbay.com/?p=762'),L('Visit Put-in-Bay: Perry\'s Cave','https://visitputinbay.com/business/perrys-cave/')],
brick='no',stars='3'),

N('darnells-leap-clifton-gorge',"Darnell's Leap, Clifton Gorge",'Clifton','oh','rock','standing',39.79515,-83.83010,'area','public','walk','','1778',
'The narrows where Cornelius Darnell, a 16-year-old taken prisoner with Daniel Boone\'s salt-making party in 1778, is said to have jumped the gorge to get '
'away from the Shawnee. He fell short and hauled himself up by overhanging branches. Some tell the story of Boone himself. In the 1800s the same narrow water ran a row of mills, one of them four stories high and built across the gorge.',
look='A slot in the rock with the Little Miami River far below, seen from a boardwalk and lookouts. A sign marks about where he jumped.',
accn='Clifton Gorge State Nature Preserve. Walk the Narrows Trail from the lot at Jackson Street in Clifton. Stay on the trail: the '
'edges are sheer.',
links=[L('Jeff Louderback: Darnell\'s historic leap','https://www.jefflouderback.com/?p=1172'),
L('Trekohio: Clifton Gorge','https://trekohio.com/2012/06/08/clifton-gorge-state-nature-preserve'),
L('Historical marker: Clifton Gorge','https://www.hmdb.org/m.asp?m=214656')],
th=[39.79497,-83.82846],thn='The Clifton Gorge lot at the Jackson Street end of the Narrows Trail.',
brick='no',stars='3'),

N('ledges-playhouse-grand-ledge','Ledges Playhouse','Grand Ledge','mi','theatre','standing',42.75994,-84.76019,'exact','view','drive','','1894',
'A large pavilion that the Grand Ledge Spiritualist Camp Association put up in 1894 for summer meetings of séances and '
'lectures, held until about 1900. The city bought the grounds in 1919. After that the hall was used for dances, roller '
'skating and basketball, as a factory in the Second World War, and from 1955 as a summer theater.',
look='A hall that looks like a barn from a distance, among the trees of Fitzgerald Park near the Grand River.',
accn='In Fitzgerald Park, on Fitzgerald Park Drive. Look at the outside; what is staged there now was not checked.',
links=[L('State historical marker','https://www.hmdb.org/m.asp?m=122708'),
L('99.1 WFMK: the Spiritualist Camp','https://99wfmk.com/the-grand-ledge-spiritualist-camp/')],
th=[42.76078,-84.76245],thn='A park lot on Fitzgerald Park Drive.',
brick='no',stars='3'),
]

PIN_NOTES={
'william-proctor-house-marengo':'On the roof of the house, seen from the air at the address in the National Register form.',
'fredonia-courthouse-ruins':'In the clump of trees where the 1950 USGS map draws the church that used the old courthouse. The walls themselves are hidden by branches.',
'lock-and-dam-44-valve-house-leavenworth':'On the tall square building on the bank beside Lock No. 44 as the 1950 USGS map marks it; the only building left there from the air.',
'old-leavenworth-riverfront':'Middle of the old street grid. The bank and the lodge hall were not told apart from the air.',
'stephensons-general-store-leavenworth':'On the store roof at 618 West State Road 62.',
'archibald-falls-bridge':'On the bridge, seen from the air.',
'alton-fredonia-road-bridge':'On the bridge, seen from the air.',
'totten-ford-bridge-milltown':'On the truss, seen from the air.',
'milltown-lime-kiln':'The old quarry ground beside the road on the northwest side of town, inside the quarter section the geological survey names. The kiln itself was not picked out from the air.',
'milltown-mill-site-and-dam':'On the dam, plain from the air.',
'marengo-academy-site':'The position given for the marker.',
'marengo-quarry-and-warehouse':'On the quarry face, seen from the air.',
'milltown-shoe-tree':'An address point on Devils Hollow Road. The tree itself was not picked out from the air.',
'hemlock-cliffs':'On the cliffs as OpenStreetMap maps them, a short walk from the Forest Service trailhead.',
'old-english-town-site':'In the empty street grid, seen from the air.',
'jug-rock-shoals':'The position given in Wikipedia; trees hide the rock from the air.',
'inscription-rock-kelleys-island':'On the roofed shelter at the shore.',
'perrys-cave-put-in-bay':'The address of the cave park; the cave itself is underground.',
'darnells-leap-clifton-gorge':'The narrowest stretch of the gorge beside the Narrows Trail. The exact deck with the sign was not found.',
'ledges-playhouse-grand-ledge':'On the building as OpenStreetMap maps it.',
}
