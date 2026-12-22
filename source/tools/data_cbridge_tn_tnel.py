from data_b import N
from data_ma import W
BATCH={'key':'cbridge_tn_tnel','label':'Covered bridges, Tennessee','added':'2026-12-22 21:23'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%27'+n+'%27+AND+STATE_CODE_001%3D%2747%27&outFields=*&returnGeometry=false&f=html']
S=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
T=['Historic bridges survey, chapter 6 (Tennessee Department of Transportation, PDF)','https://tn.gov/content/dam/tn/tdot/structures/historic-bridges/chapter6a.pdf']
PLACES=[
N('bible-covered-bridge-warrensburg','Bible Covered Bridge','Warrensburg','tn','bridge','standing',36.124188,-83.053194,'exact','public','walk','','1923; restored 2004',
 "The name has nothing to do with scripture: the Bibles are a farming family, settled here since 1783. A. A. McLean built the bridge for E. A. Bible in 1923 so the farm could reach the main road, and in 1940 the county bought it for 750 dollars. It had no windows then. The three on each side, with their little peaked tops, came with later repairs, and the last big restoration was finished in 2004.",
 look='A bright red bridge about 57 feet long over Little Chucky Creek, with three windows a side and a shingle roof. The wooden and steel frame, the concrete supports and the floor are said to be original.',
 hook='A Bible you can walk through.',
 accn='On the north side of Warrensburg Road, east of Warrensburg, next to the newer road bridge. Closed to cars and open to people on foot. No parking lot was found: pull well off the road.',
 links=[['Bible Covered Bridge, Covered Bridges (2022)','https://wccoveredbridges.blogspot.com/2022/02/bible-covered-bridge-warrensburg.html'],['Greene County, Bible, D. W. Mossner (visited July 2023)','https://dwmossner.blogspot.com/2023/08/tennessee-covered-bridges-greene-county.html'],T,S],builder='A. A. McLean',archw='Covered Bridges page of 2022 and D. W. Mossner, who both name A. A. McLean',brick='?'),
N('harrisburg-covered-bridge-sevierville','Harrisburg Covered Bridge','Sevierville','tn','bridge','standing',35.860941,-83.482562,'exact','public','drive','','1875; repaired 1952, 1983 and 2004',
 "The village it was built for has gone, and the bridge is still taking cars. After a flood swept the McNutts Bridge away in 1875, the county put 25 dollars toward a new one, private givers found 50, and the people of Harrisburg gave the wood and the work. Elbert Stephenson Early led the job. A road built around the village about 1915 emptied it. Chapters of the Daughters of the American Revolution raised the money that saved the bridge in the 1970s.",
 look='About 83 feet long over the East Fork of the Little Pigeon River, with a concrete pier added under the middle in 1952. Some of the wall covering is sheet metal.',
 hook='It outlived its own village.',
 accn='On Harrisburg Road, off US 411 a few miles east of Sevierville. County owned and open to light vehicles when inspected in June 2023, with a posted weight limit and only about 8 feet of headroom. No parking lot was found: do not block the bridge.',
 links=[W('Harrisburg Covered Bridge'),R('75001777'),T,F('780A3240001')],builder='Elbert Stephenson Early',archw='Tennessee Department of Transportation survey: the county hired Elbert Stephenson Early to build it',brick='?'),
N('parks-covered-bridge-trimble','Parks Covered Bridge','Trimble','tn','bridge','standing',36.20472,-89.19178,'exact','public','walk','','about 1904; moved 1997',
 "A farmer wanted to get from one of his fields to the next. Emerson E. Parks built this over a drainage ditch on his land northwest of Trimble, and neighbors used it as a road until 1928. A tornado took its peaked roof in 1914, and he put a flat one on instead. When the ditch began to eat its bank in 1997, the town saved what timber it could and built the bridge again downtown. The years given for it run from 1902 to 1912.",
 look='A small, low bridge of about 33 feet (one visitor makes it 59) standing on dry ground in a town park. It is a favorite spot for weddings.',
 hook='Built to join two fields, and now it joins nothing.',
 accn='In Parks Plaza in the middle of Trimble. A public park: free, and open at any time, according to the Great River Road guide. There is parking along the street next to it.',
 links=[['Emerson Parks Covered Bridge, Great River Road','https://greatriverroad.com/ud-attractions/emerson-parks-covered-bridge'],['Parks Covered Bridge, SeeMidTN','https://blog.seemidtn.com/2015/01/parks-covered-bridge-trimble-tn.html'],['Emerson E. Parks Covered Bridge, Tennessee Vacation','https://tnvacation.com/point-of-interest/emerson-e-parks-covered-bridge'],S],th=[36.20450,-89.19172],thn='Street parking at Parks Plaza',conf='mixed',builder='Emerson E. Parks',archw='SeeMidTN page and the covered bridge society map, which has it from his grandson',brick='?'),
N('port-royal-covered-bridge-remains','Port Royal Covered Bridge (remains)','Port Royal','tn','bridge','ruins',36.554700,-87.142700,'exact','public','walk','','1903–1904; fell 1972; copy fell 1998',
 "Covered bridges have not lasted at this crossing of the Red River. One came down in December 1903, and the sources differ on whether it was being mended or was still going up; one says a worker was killed. The one that followed in 1904 carried the road until 1955 and fell in 1972. The state then built a smaller copy, and in 1998 the river took most of that as well; a flood in 2010 finished it. The park has decided not to try again.",
 look='Stone piers on one side of the river, and a heap of rubble where the middle pier stood, as a visitor photographed them in April 2019.',
 hook='Three covered bridges here, and none left standing.',
 accn='In Port Royal State Park, 3300 Old Clarksville Highway, near Adams. Park land, open during park hours, which were not checked. The small lot is often full. An iron bridge of 1890 in the same park can be walked across.',
 links=[W('Port Royal State Park'),['Port Royal State Historic Park, Gribblenation (visited April 2019)','https://gribblenation.org/2020/03/port-royal-state-historic-park-tennessee.html'],['Former covered bridges, Tennessee Department of Transportation','https://www.tn.gov/content/tn/tdot/structures-/historic-bridges/former-covered-bridges.html'],['Park management plan (Tennessee State Parks, PDF)','https://www.tennessee.gov/content/dam/tn/environment/state-parks/ppp/strategic-mgmt-plans/tdec_port-royal-state-historic-park_strategic-mgmt-plan.pdf']],th=[36.55387,-87.14292],thn='Port Royal State Park lot',conf='mixed',brick='no'),
N('holder-covered-bridge-morristown','Holder Covered Bridge','Morristown','tn','bridge','standing',36.24485,-83.35749,'exact','view','drive','','1919',
 "At 27 feet this is one of the smallest old covered bridges in Tennessee, and hardly anybody writes about it. It dates from 1919 and serves a private drive over Moyer Branch.",
 look='A short roofed bridge just off the south side of the road. It rests on plain beams, with no truss.',
 accn='Private. Look from Cherokee Drive, about 4 miles west of its junction with Route 343 and just east of Macedonia Road. No lot was found.',
 links=[['Holder bridge, Dale J. Travis covered bridge list','https://www.dalejtravis.com/bridge/tennesse/htm/42032a.htm'],W('List of covered bridges in Tennessee')],conf='mixed',brick='?'),
]
PIN_NOTES={
 'bible-covered-bridge-warrensburg':'The middle of the bridge as mapped on OpenStreetMap; the roof shows beside the newer bridge on the satellite picture.',
 'harrisburg-covered-bridge-sevierville':'The middle of the bridge as mapped on OpenStreetMap; the roof shows in line with the road on the satellite picture.',
 'parks-covered-bridge-trimble':'The published position falls on a warehouse. The pin is on the narrow gray roof at the northwest corner of the plaza on the federal aerial, about 40 feet long with a path running into it, which fits the tourism guide\'s "northwest corner"; no sign or photograph confirms it. The parking point is the paved street edge beside it.',
 'port-royal-covered-bridge-remains':'On the heap of stone from the middle pier, which shows in the river on the satellite picture.',
 'holder-covered-bridge-morristown':'The published position; the federal aerial shows a small brown roof over the creek here, with a drive running through it from Cherokee Drive.',
}
