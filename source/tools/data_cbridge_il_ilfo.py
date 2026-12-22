from data_b import N
from data_ma import W
BATCH={'key':'cbridge_il_ilfo','label':'Covered bridges, Illinois','added':'2026-12-22 22:07'}
M=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%27'+n+'%27+AND+STATE_CODE_001%3D%2717%27&outFields=*&returnGeometry=false&f=html']
IM=['Illinois Periodicals Online, article on the covered bridges, 1995','https://www.lib.niu.edu/1995/im950711.html']
S=['Shaw Local, the remaining covered bridges of Illinois, 2023','https://shawlocal.com/bureau-county-republican/2023/07/22/six-remaining-illinois-covered-bridges-are-cherished-in-their-communities']
PLACES=[
N('jackson-covered-bridge-greenup','Jackson (Cumberland County) Covered Bridge','Greenup','il','bridge','standing',39.238803,-88.18737,'exact','public','drive','','2000',
 'Do not let the look of it fool you: this is a bridge of the year 2000, and fully loaded trucks use it. It copies the covered bridge that carried the National Road over the Embarras River here from 1832 until floods took it in 1865. Later bridges on the spot failed too, the last in the high water of 1996. One travel article credits the 1832 bridge to Thomas Lincoln, his son Abraham and Dennis Hanks; treat that as a local legend.',
 look='A long pale roof over one lane, in a single span of about 192 feet. It is 200 feet from end to end, which makes it the longest covered bridge in the state. A board at the site tells of the bridges that stood here before.',
 hook='A covered bridge that a loaded truck can use.',
 accn='On Cumberland Road, the old National Road, just west of Greenup and in sight of US 40. Open to cars with no posted weight limit at its inspection of April 2023. The county owns it. A small lot is at the southwest end.',
 links=[['CoveredBridges.net, page on the bridge','https://coveredbridges.net/illinois-bridges/cumberland-county-1'],F('018318300000000'),['Village of Greenup, history','https://villageofgreenup.com/history'],['OnlyInYourState, the Cumberland County bridge','https://www.onlyinyourstate.com/experiences/illinois/cumberland-county-covered-bridge-il'],M],th=[39.23846,-88.18818],thn='Lot at the southwest end',brick='?'),
N('marys-river-covered-bridge-chester',"Mary's River Covered Bridge",'Chester','il','bridge','standing',37.948531,-89.765907,'exact','public','walk','','1854; restored 1954 and 2005',
 'You had to pay to cross here once. This was a toll bridge on a road of wooden planks from Bremen to Chester, where farm goods went onto the Mississippi boats. It is the oldest covered bridge left in Illinois by most accounts, and it carried traffic from 1854 until 1930; the state took it over in 1936.',
 look='A Burr arch bridge of hand-hewn white oak, on its first stone abutments. The floor, siding and roof are newer; most of the rest is old. Lengths of 86, 88 and 98 feet are given for it, and it is nearly 18 feet wide.',
 hook='A toll bridge on a road made of planks.',
 accn='In a small roadside park on Illinois Route 150, about four miles northeast of Chester. State owned, free, and for walkers only. One guide says it can be visited at any time.',
 links=[W("Mary's River Covered Bridge"),R('74000771'),IM,['Great River Road guide, the bridge','https://greatriverroad.com/fcc-attraction-pages/marys-river-bridge'],S,M],conf='mixed',brick='no'),
N('oquawka-wagon-bridge-oquawka','Oquawka Wagon Bridge (Allaman, Eames)','Oquawka','il','bridge','standing',40.894116,-90.94922,'exact','public','walk','','1866; rebuilt after the 1982 flood',
 'In 1982 a flood lifted this whole bridge and carried it off down Henderson Creek until another bridge stopped it. Neighbors and the state gathered most of the old timber and put it back three feet higher than before. Jacob Allaman, who had built bridges in Pennsylvania before he came here to farm, put it up in 1866 for $2,125, not counting the stonework.',
 look='About 105 feet long, a Burr arch bridge framed in hand-hewn black walnut, a wood more often kept for furniture. It stands on stone abutments among trees beside the creek.',
 hook='A bridge of black walnut that once floated away.',
 accn='In a roadside park off Illinois Route 164, about two and a half miles south of Oquawka. State owned; walkers only. The park\'s gate was shut to cars when one visitor came in April 2019, so the season may be short: do not block the gate.',
 links=[W('Oquawka Wagon Bridge'),R('75000660'),IM,['Visitor\'s account with the story of the flood, 2019','https://dwmossner.blogspot.com/2019/05/illinois-covered-bridges-oquawka.html'],S,M],builder='Jacob Allaman; Frisby Sloan',archw='National Register record, which lists both under architects; other sources name Allaman as the builder',brick='no'),
N('red-covered-bridge-princeton-il','Red Covered Bridge','Princeton','il','bridge','standing',41.416436,-89.478428,'exact','view','drive','','1863; damaged 2023',
 'A truck driver tried to squeeze through in November 2023, tore open the roof and wrecked the north front. It has been shut since. Until then this was the only old covered bridge in Illinois still open to cars, about 275 a day. It was finished in 1863, or 1864 by the account of the state highway department, for a little over $3,148, on the road from Peoria to Galena, with lumber shipped from Chicago.',
 look='A red bridge with a Howe truss, wooden braces with iron rods between them; the covered span is 93 feet, and with its approaches it is 149. Signs at the ends warned of a five-dollar fine for "driving more than 12 horses or mule or cattle at one time", or for leading a beast faster than a walk.',
 hook='Five-dollar fine for more than twelve horses.',
 accn='On County Road 1950 East, just west of Illinois 26 and a mile north of Princeton. State owned. In October 2026 the state said repairs would start that month, let local traffic back in when the first part is done, and finish by June 2027 after another short closing. Until you see it open, look from outside the barriers.',
 links=[W('Red Covered Bridge (Illinois)'),R('75000640'),['Illinois DOT, repairs planned, October 2026','https://idot.illinois.gov/about-idot/stay-connected/idot-blog/construction-planned-for-the-red-covered-bridge-in-october.html'],['Illinois DOT, history and the crash','https://idot.illinois.gov/news/red-covered-bridge--fixing-an-antique.html'],IM,F('006013400000000'),M],conf='mixed',brick='?'),
N('young-covered-bridge-caledonia','Young (Rockford Bolt) Covered Bridge','Caledonia','il','bridge','standing',42.4115,-88.93962,'area','ask','walk','','1890; moved about 1971',
 'Few people in Illinois know this one, because it stands out of sight on private land. It dates from 1890 and first crossed another creek; somebody bought it and had it moved here in about 1971.',
 look='A 75-foot bridge over South Kinnikinnick Creek. Lists disagree on its frame: one says Howe truss, another a Smith truss.',
 accn='Private, in woods, and not visible from any public road. Visitors have seen it with the owners\' leave. Do not go up the drive without asking first.',
 links=[W('List of covered bridges in Illinois'),['Visitor\'s account, 2019','https://dwmossner.blogspot.com/2019/05/illinois-covered-bridges-young.html'],['Dale J. Travis covered bridge pages, list for Illinois','https://dalejtravis.com/cblist/cbil.htm'],S],conf='mixed',brick='?'),
N('sugar-creek-covered-bridge-glenarm','Sugar Creek (Glenarm) Covered Bridge','Glenarm','il','bridge','standing',39.64043,-89.662413,'exact','public','walk','','about 1880; restored 1965',
 'Is it from 1827 or 1880? Local lore says that Thomas Black, who kept a mill and a tavern close by, built it in 1827, which would make it the oldest covered bridge in Illinois. A librarian who looked into it called that "very dubious", and a survey in 1972 settled on about 1880. An earlier bridge was here: the county paid $48 to mend one in 1845.',
 look='A short bridge in a park laid out for picnics. It is about 60 feet long, with a pale roof, braced posts and an arch along each side.',
 hook='Off by half a century, depending on whom you ask.',
 accn='In a park off Covered Bridge Road, west of Interstate 55 near Glenarm. Walkers only; it closed to cars in 1984. There are alarms, sprinklers and cameras to guard against fire. A lot is a short walk to the east.',
 links=[W('Sugar Creek Covered Bridge'),R('78001185'),['Sangamon County Historical Society, the bridge','https://sangamoncountyhistory.org/?p=1144'],IM,S,M],conf='mixed',th=[39.64025,-89.66112],thn='Lot off Covered Bridge Road',brick='?'),
N('thompson-mill-covered-bridge-cowden','Thompson Mill (Dry Point) Covered Bridge','Cowden','il','bridge','standing',39.258655,-88.818152,'exact','public','walk','','1868–',
 'This bridge came as a kit. It was made in Michigan, shipped to Shelbyville and hauled to the Kaskaskia River on horse-drawn wagons. It went up in 1868 by most accounts, though 1867 and 1887 are printed too, for $2,500 with the roof and siding. The Thompson Mill beside it ground corn and sawed lumber until 1914.',
 look='The narrowest covered bridge in Illinois, 10 feet 7 inches wide. The covered part, a Howe truss of wood and iron rods, is about 105 feet long, and with the approaches it is 160. The siding stops short of the roof and lets in a strip of light.',
 hook='A mail-order bridge, delivered by wagon.',
 accn='About two miles northeast of Cowden, beside the newer road bridge over the Kaskaskia. State owned. Closed to cars; two guides say walkers may cross, though a newspaper says it was closed to them as well in 1987, so go by the signs. The old road ends in a turning place at the north end.',
 links=[W('Thompson Mill Covered Bridge'),R('75000675'),['CoveredBridges.net, page on the bridge','https://coveredbridges.net/illinois-bridges/thompson-mill'],IM,S,M],conf='mixed',brick='?'),
N('wolf-covered-bridge-gilson','Wolf Covered Bridge','Gilson','il','bridge','standing',40.856555,-90.10991,'exact','public','drive','','1840s or 1865; burned 1994; rebuilt 1999',
 'One night in August 1994 somebody set the old bridge alight, and by morning only the approaches were left. Three teenagers were later found guilty of lesser charges. The county missed it enough that the state built a copy for about $900,000. It opened on September 25, 1999. The old bridge is dated to the 1840s with a roof added in 1874 by one history, and to 1865 by the covered bridge society.',
 look='A wooden bridge of one lane over the Spoon River, 234 feet long, with a roof over the middle 102 feet. It has a Howe truss, as the old one had.',
 hook='Burned one night in August, copied five years later.',
 accn='On County Highway 17, east of Gilson. State owned, and open to cars with no posted weight limit at its inspection of October 2024. No parking lot was found: pull well off the road and do not block the bridge.',
 links=[['History of the bridge, Knoxville, Illinois','https://kville.org/kchistory/Wolf.html'],F('048336200000000'),['Covered bridges of Illinois, list','https://dalejtravis.com/cblist/cbil.htm'],M],conf='mixed',brick='?'),
]
_O='The covered bridge as mapped; '
PIN_NOTES={
'jackson-covered-bridge-greenup':_O+'the aerial shows the long roof under the pin.',
'marys-river-covered-bridge-chester':_O+'the aerial shows the roof under the pin.',
'oquawka-wagon-bridge-oquawka':_O+'the aerial shows the roof under the pin.',
'red-covered-bridge-princeton-il':_O+'the aerial shows the bridge between trees under the pin.',
'young-covered-bridge-caledonia':'The coordinate one bridge list gives, moved to the creek; the bridge could not be told among the trees on the aerial.',
'sugar-creek-covered-bridge-glenarm':'Set on the pale roof seen on the federal aerial, about 10 yards west of the mapped middle of the bridge and its approach.',
'thompson-mill-covered-bridge-cowden':'Set on the middle of the roof seen on the federal aerial, west of the newer road bridge.',
'wolf-covered-bridge-gilson':_O+'the aerial shows the roof under the pin, over the river.',
}
