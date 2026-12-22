from data_b import N
from data_ma import W
BATCH={'key':'cbridge_pa_pawe','label':'Covered bridges, Pennsylvania','added':'2026-12-22 22:07'}
M=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%270000000000'+n+'%27+AND+STATE_CODE_001%3D%2742%27&outFields=*&returnGeometry=false&f=html']
def C(p): return ['CoveredBridges.net, page on the bridge','https://coveredbridges.net/pennsylvania-bridges/'+p]
def LB(n): return ['Covered bridge society, record of the bridge','http://lostbridges.org/details.aspx?id=PA/'+n]
def U(n,w): return ['UncoveringPA, '+w,'https://uncoveringpa.com/'+n]
UB=U('?p=42602','covered bridges of Bedford County')
UP=U('?p=67571','covered bridges of Perry County')
PLACES=[
N('anderson-farm-covered-bridge-latimore',"Anderson Farm (Reeser's) Covered Bridge",'Latimore Township','pac','bridge','standing',39.976906,-77.025153,'exact','view','drive','','1883; moved 1962 and 1994',
 'A state truck loaded with crushed stone broke through this floor on September 7, 1961, and its back end dropped about 12 feet to the creek bed. The truck weighed about 25,000 pounds; the sign said 3 tons. The bridge was taken off Mud Run the next year and used for storage on a farm, then in 1994 it was taken apart again and rebuilt in the middle of this pond. John M. Pittenturf had built it for $780.',
 look='A barn-red bridge with white ends and a sheet metal roof, about 90 feet long, standing in a farm pond with a causeway to each end. The Burr arches are still inside, but they no longer rest on the abutments. Carriage lamps hang at the entrances.',
 hook='The truck weighed four times what the sign allowed.',
 accn='On private land, near a house. Look from Stoney Point Road, about 100 yards away at the nearest. Traffic there is fast; one guide found a little room to pull off near the bridge and urges great care. The covered bridge society says the owners have welcomed bridge visitors, but do not walk in without asking.',
 links=[LB('38-01-05'),M,U('covered-bridges-of-adams-county-pennsylvaina','covered bridges of Adams County'),['CoveredBridges.net, page on the bridge','https://new.coveredbridges.net/state/pennsylvania-r-z/reeser']],conf='mixed',builder='John M. Pittenturf',archw='Covered bridge society record: contracted on August 22, 1883, for $780',brick='no'),
N('claycomb-covered-bridge-bedford','Claycomb (Reynoldsdale) Covered Bridge','Bedford','pac','bridge','standing',40.04044,-78.507109,'exact','public','drive','','1880 or 1884; moved 1975',
 'To reach the museum village of Old Bedford, you drive in through this. It was built for the village of Reynoldsdale, some 15 minutes to the north, and was brought here in 1975 when Old Bedford Village was being set up. Steel was added so that it could carry tour buses.',
 look='An unpainted Burr arch bridge, 126 feet long and 14 wide, with fully closed sides, a roof of cedar shakes and poured concrete abutments. It crosses the Raystown Branch of the Juniata River. The state aerial of 2021 to 2023 shows a steel truss bridge right beside it.',
 hook='The way in to an old village is an old bridge.',
 accn='On Sawblade Road, north of Bedford and close to the Turnpike. Guides call it open to cars, with 12 feet 6 inches of headroom, but the steel bridge beside it may have taken over the traffic since: go by the signs. The county owns it, so you can see it without paying to enter the village. One guide found room for several cars to pull off just before the bridge.',
 links=[UB,C('claycomb'),M],conf='mixed',brick='no'),
N('colvin-covered-bridge-schellsburg','Colvin (Calvin) Covered Bridge','Schellsburg','pac','bridge','standing',40.038072,-78.654361,'exact','public','drive','','about 1880; rebuilt 1997–1998',
 'Nobody agrees when this one was built. The federal bridge list says 1866, the covered bridge society 1880, one bridge guide 1886 or 1894, and the county visitor site gives 1880 and 1894 on the same page. They cannot settle the frame either: most call it a multiple kingpost, a row of upright posts with a slanting brace between each pair, and the society says it does not quite fit.',
 look='A low bridge, 66 feet long and 12 and a half wide, on concrete abutments over Shawnee Creek, just above where the creek opens into the lake. Steel beams under the floor now carry the cars.',
 hook='Four sources, four dates.',
 accn='On Mill Road, just south of Route 30 at the west edge of Shawnee State Park. Open to cars with a posted weight limit at its inspection of January 2023; headroom 7 feet 6 inches. The county owns it. There is a lot by the bridge, where the short Colvin Trail to the lake begins.',
 links=[UB,C('colvin'),F('04522'),['Bedford County visitor site','https://discoverbedfordcounty.com/listing/colvin-covered-bridge/45/'],M],conf='mixed',th=[40.03831,-78.65415],thn='Lot at the Colvin Trail, beside the bridge',brick='no'),
N('harrity-covered-bridge-beltzville','Harrity (Buck\'s) Covered Bridge','Beltzville State Park','pane','bridge','standing',40.860859,-75.627964,'exact','public','walk','','1841; moved about 1970',
 'The lake was going to drown it. When the Army Corps of Engineers planned Beltzville Lake in the 1960s, people in the valley fought for their bridge, and the Corps agreed to save it; one account says it tried to float the bridge down the lake, without much luck. It had been over Pohopoco Creek since 1841, and is one of the older covered bridges in the state.',
 look='A 66-foot span, 87 feet from end to end and 13 wide, set over a dip in the lawn with no stream beneath. Books call the frame a Burr arch or a multiple kingpost, and the covered bridge society sees something of a third kind, the Long truss, in it.',
 hook='Saved from the lake, then left without a creek.',
 accn='In Beltzville State Park, east of Lehighton, between the picnic areas and the beach. Walkers only. Park in the lot nearest the beach: the bridge can be seen from there.',
 links=[['Pennsylvania state parks, sightseeing at Beltzville','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/beltzville-state-park/sightseeing'],C('harrity'),U('?p=30426','covered bridges of Carbon County'),M],conf='mixed',th=[40.86026,-75.62728],thn='Park lot near the beach',builder='Jacob Buck',archw='The state park\'s page: built in 1841 by local craftsman Jacob Buck. CoveredBridges.net names Paul Buck instead',brick='?'),
N('mchenrys-mill-covered-bridge-sugarloaf',"McHenry's Mill (Paperdale) Covered Bridge",'Sugarloaf Township','pane','bridge','standing',41.272349,-76.345394,'exact','ask','walk','','1881; moved 1958',
 'For thirty years this bridge was counted as gone. When a concrete bridge took its place on Paperdale Road in 1958, a contractor took it apart and put it up again in his own woods, about eight miles north, as a roof to picnic under. A bridge hunter named Richard T. Donovan came upon it on June 5, 1990.',
 look='With no side boards and no floor, it shows its whole wooden frame, 46 feet long. It stands on blocks over dry ground, with a sheet metal roof and rough, unpainted boards over the ends. Lists date it to 1881 and to the 1890s.',
 hook='Lost for thirty years, and found in the woods.',
 accn='On private wooded land off Laubach Road, and not to be seen from the road as far as any source says. Ask at the house before you go in; do not walk up without a yes.',
 links=[LB('38-19-46'),['Dale J. Travis covered bridge pages, Paperdale','https://www.dalejtravis.com/bridge/pennsylv/htm/3801946.htm'],M],conf='mixed',brick='no'),
N('kurtzs-mill-covered-bridge-lancaster',"Kurtz's Mill (Baer's Mill) Covered Bridge",'Lancaster County Central Park','pae','bridge','standing',40.015166,-76.282274,'exact','public','drive','','1876; moved 1974–1975',
 'Hurricane Agnes wrecked it in June 1972. David Esh and his Amish crew put it back together, not on the Conestoga River where W. W. Upp had built it, but here in the county park over the smaller Mill Creek. The job cost $75,000.',
 look='A Burr arch bridge about 94 feet long, painted red inside and out with white trim on the ends, with a deck of oak planks and stone abutments. The county lists it as Mill 2A.',
 accn='On Kiwanis Road in Lancaster County Central Park, which closes at sunset. Open to cars; the county posts a limit of 5 tons and 10 feet 6 inches. A park lot is just to the north.',
 links=[W("Kurtz's Mill Covered Bridge"),F('22132'),['Lancaster County, status of its bridges','https://co.lancaster.pa.us/3054/Bridge-Status'],['Lancaster County, Central Park','https://www.co.lancaster.pa.us/244/Central-Park'],M],th=[40.0159,-76.28243],thn='Park lot north of the bridge',builder='W. W. Upp; David Esh (rebuilding)',archw="Wikipedia's article on the bridge",brick='no'),
N('enslow-covered-bridge-blain','Enslow (Turkey Tail) Covered Bridge','Blain','pac','bridge','standing',40.329321,-77.491385,'exact','public','drive','','1904–',
 'Built late, in 1904, when steel was taking over, by someone whose name was not kept. Hurricane Fran damaged it in 1996 and it was mended the next year. In 2014 members of the Theodore Burr society, a club of covered bridge admirers, helped to paint it.',
 look='A Burr arch bridge 117 feet long, with upright board siding and a deck of planks laid crosswise, over Shermans Creek. The roof is red. When the water is low, big vehicles can ford the creek beside it.',
 hook='Too tall for the bridge? Drive through the creek.',
 accn='On Adams Grove Road, a mile southeast of Blain. Open to cars with a posted weight limit at its inspection of October 2023; headroom 11 feet. The county owns it. There is room to pull off the road at both ends.',
 links=[C('enslow'),F('29713'),UP,["SAH Archipedia, Smith's Mill and Enslow's bridge",'https://sah-archipedia.org/node/18459'],M],brick='?'),
N('clays-covered-bridge-newport',"Clay's (Wahneta) Covered Bridge",'Little Buffalo State Park','pac','bridge','standing',40.455554,-77.170046,'exact','public','walk','','1890; moved about 1970; rebuilt after 1994',
 'Its roof ended up in the creek in January 1994, when a winter storm brought one wall down on the floor and left the other leaning; the steel beams under the floor held it up. The park put it back together. George Harting had built it in 1890 on John Clay\'s farm, a mile to the west, and it was moved here when Holman Lake was made.',
 look='A Burr arch bridge, 81 feet long, in barn red with white ends and a roof of cedar shakes. Open space under the eaves lets the air through.',
 accn='In Little Buffalo State Park, near Newport, a short walk from Shoaff\'s Mill. Walkers only. The nearest parking, by one guide, is about 500 to 600 feet away near the entertainment pavilion.',
 links=[['Pennsylvania state parks, history of Little Buffalo','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/little-buffalo-state-park/history'],["SAH Archipedia, Clay's Covered Bridge",'https://sah-archipedia.org/node/18465'],C('clay'),UP,M],th=[40.45535,-77.17138],thn='Lot on Boat Launch Road',builder='George Harting',archw='SAH Archipedia: George Harting built it in 1890; the park\'s page spells the name Harling',brick='?'),
N('hubler-covered-bridge-lewisburg','Hubler (Penitentiary) Covered Bridge','Lewisburg','pac','bridge','standing',40.986039,-76.927813,'exact','ask','walk','','1850–',
 'Half of this bridge belongs to a farm and half to a federal prison. It was here about 80 years before the Lewisburg penitentiary was built around one end, and a fence or gate in the middle now keeps the two sides apart.',
 look='Only 33 feet long. The kingpost frame has extra timbers on each side in the shape of an upside-down V, which work a little like an arch. A local writer called it in extreme disrepair in 2020, and a visitor in 2025 found the floor taken out.',
 hook='A covered bridge that is half in prison.',
 accn='Closed. The prison side is federal ground: one visitor reported in 2019 that an armed guard sent them away. The farm side is private, with a gate and no-trespassing signs. Do not go to it without leave from the prison or the farm.',
 links=[M,U('visiting-the-covered-bridges-of-union-county-pennsylvania','covered bridges of Union County'),['Susquehanna Valley Chronicles, Hubler Covered Bridge','https://susquehannavalley.blogspot.com/2021/04/hubler-covered-bridge-penitentiary.html']],brick='?'),
]
_A='the state aerial of 2021 to 2023 '
PIN_NOTES={
'anderson-farm-covered-bridge-latimore':'The covered bridge as mapped on the farm; '+_A+'shows the roof.',
'claycomb-covered-bridge-bedford':'The covered bridge as mapped on Sawblade Road; '+_A+'shows the roof.',
'colvin-covered-bridge-schellsburg':'The covered bridge as mapped on Mill Road; '+_A+'shows the roof.',
'harrity-covered-bridge-beltzville':'The coordinate a bridge guide gives; '+_A+'shows the roof.',
'mchenrys-mill-covered-bridge-sugarloaf':'The covered bridge society gives an approximate coordinate; moved a few yards onto the pale roof seen among the trees on '+_A+'there.',
'kurtzs-mill-covered-bridge-lancaster':'The covered bridge as mapped on Kiwanis Road; '+_A+'shows the roof.',
'enslow-covered-bridge-blain':'Set on the roof seen on '+_A+'across Shermans Creek on Adams Grove Road.',
'clays-covered-bridge-newport':'The bridge as mapped in the park; '+_A+'shows it in deep shade, so the roof is hard to make out.',
'hubler-covered-bridge-lewisburg':'Set on the gray roof seen on '+_A+'at the edge of the prison grounds.',
}
