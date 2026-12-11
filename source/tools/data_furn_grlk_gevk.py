# Iron furnaces of the upper Great Lakes: charcoal iron furnace sites, a furnace hearth and charcoal kiln groups in Michigan
# (Upper Peninsula and the Grand Traverse shore) and the early furnace sites of Wisconsin. Read from the National Park Service
# (Pictured Rocks), the Straka and Gueller kiln survey in Upper Country (Northern Michigan University), the UP Heritage pages,
# the Munising Beacon, the Michigan historical marker texts, HMdb, Fishtown Preservation, leelanau.com, the Spring Valley iron
# history kept by spaco.org, the Wisconsin Historical Society and Wikipedia.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
KILNS = ['Vanishing Ghosts of Michigan\'s Upper Peninsula Charcoal Iron Industry (Straka and Gueller, Upper Country)', 'https://commons.nmu.edu/upper_country/vol9/iss1/2']
KILNS_PDF = ['Straka and Gueller kiln survey, full text (CORE copy)', 'https://core.ac.uk/download/524789615.pdf']
UPH_ALGER = ['UP Heritage: Alger County sites (Northern Michigan University)', 'https://upheritage.nmu.edu/alger.html']

BATCH={'key':'furn_grlk_gevk','label':'Iron furnaces, Michigan, Wisconsin and Minnesota','added':'2026-12-11 13:04'}

PLACES=[
N('schoolcraft-furnace-site-munising-mi','Schoolcraft Furnace site (Munising Furnace)','Munising','mi','industry','traces',46.42389,-86.6225,'site','public','walk','','1867–1877',
  'The Schoolcraft Iron Company, formed in 1866 with Peter White and Henry Mather as agents for Philadelphia investors, built a charcoal blast furnace on Munising Creek about 1,100 feet from Munising Bay, with a stack of sandstone quarried on Grand Island; the village that grew round it is now called Old Munising. The date of the first blast is given two ways by the Park Service: June 28, 1867 on its web page and June 28, 1868 on its site sign (Wikipedia also gives 1868). It made up to 20 tons of pig iron a day, went bankrupt in 1870, was run by Peter White\'s new company, was hurt by the Panic of 1873, and last ran under a lease to Henry Pickands until November 1877. In 1901 its machinery was bought by a Hancock firm and much of it was melted down and recast for the Keweenaw copper mines.',
  'Very little: the Park Service says the stack and furnace ruins are hard to make out. Look for a pile of rock rubble in the woods across the creek near the start of the trail to Munising Falls, a flat slag deposit running into the creek, logs in the creek that may be the old corduroy road, flakes of slag and black charcoal-rich soil along the North Country Trail near the creek crossing. The kilns stood on the high ground above the old road trace, which is now the trail.',
  'A furnace that made a town, now a rubble pile beside one of the Lakeshore\'s busiest waterfalls.',
  'Inside Pictured Rocks National Lakeshore (National Park Service), next to the Munising Falls Visitor Center east of Munising; Wikipedia says the site is reached from the visitor center. Park at the Munising Falls lot. Hours of the visitor center were not checked (Park Service number 906-387-3700).',
  [['Schoolcraft Blast Furnace (Pictured Rocks National Lakeshore)','https://www.nps.gov/piro/learn/historyculture/blast-furnace-of-munising-falls.htm'], ['Schoolcraft Blast Furnace, Park Service site sign text','https://corpora.tika.apache.org/base/docs/govdocs1/345/345501.pdf'], NR('77000151','Schoolcraft Furnace Site'), W('Schoolcraft Furnace site')],
  conf='mixed', th=[46.42347,-86.62499], thn='Munising Falls parking area', brick='no', bcol='none', hours='',
  builder='Schoolcraft Iron Company', archw='Park Service and Wikipedia: the Schoolcraft Iron Company built the furnace, with Peter White and Henry Mather as its agents'),

N('rock-river-charcoal-kilns-mi','Rock River charcoal kilns','Onota Township','mi','industry','ruins',46.459442,-86.941143,'exact','public','walk','','1879–1896',
  'A group of twelve beehive charcoal kilns on the Detroit, Mackinac and Marquette Railroad west of Munising, which burned the local hardwood into charcoal for the iron furnaces of the Marquette range. Sources differ on the start: Michigan State University Extension gives 1879 to 1896, the Straka and Gueller survey 1880 to 1896, and Northern Michigan University\'s UP Heritage page says they were built in 1882; all agree they closed in 1896, when the hardwood ran out. UP Heritage says that at their peak in 1890 they sent out twenty carloads a month, and that the French Canadian and Swedish settlements beside them were empty by 1898.',
  'Ruins of several kilns: mostly foundations and some partial walls, and not all twelve are easy to find (Straka and Gueller). The kilns are called sandstone by Michigan State University Extension, the survey and UP Heritage, and limestone by the Munising Beacon. Beside them is the open field where the cordwood was stacked, and three restored headstones of children who died of diphtheria in 1885 (Munising Beacon). The old rail bed is now a snowmobile and ATV trail.',
  'Twelve charcoal kilns in the forest that fed the furnaces of the Marquette range.',
  'Hiawatha National Forest (USDA Forest Service), an interpretive historic site. UP Heritage gives the way in: from M-28 turn onto County Road 457, then sharp right onto County Road 459 and go 0.9 mile; the site is on the left, a short walk in, open to view year round and best in summer. The survey says a dirt Forest Service road off Rock River Road reaches it. No mapped parking lot was found.',
  [UPH_ALGER, KILNS, KILNS_PDF, ['Stone kilns used to produce charcoal in the 1800s still visible in Michigan today (MSU Extension, 2015)','https://www.canr.msu.edu/news/stone_kilns_used_to_produce_charcoal_in_the_1800s_still_visible_in_michigan'], ['Forensic Forest Hike at Rock River Kilns (Munising Beacon)','https://www.munisingbeacon.com/?p=78558']],
  conf='mixed', brick='no', bcol='none', hours=''),

N('onota-charcoal-kilns-mi','Onota charcoal kilns','Onota Township','mi','industry','ruins',46.471713,-86.995709,'exact','view','walk','','1880s',
  'Charcoal kilns built along the Detroit, Mackinac and Marquette Railroad, whose construction began in 1879, by the Union Fuel Company and later owned by Charles Schaffer, to send charcoal to the furnaces round Marquette. Of the company\'s 35 kilns at three sites about 14 stood here; the 1978 inventory found conical stone kilns about 25 feet across and 25 feet high, with a stone building about 15 by 25 feet beside them (Straka and Gueller).',
  'In 2021 one partly whole stone kiln and at least six kiln foundations, with the stone building beside them (Straka and Gueller). Seen from the old railroad bed, now a state trail; interior and the ground beyond the trail not checked.',
  '',
  'Private land, south of M-28 between Marquette and Au Train on the Onota and Au Train road (Straka and Gueller). The survey says the site is on the old rail bed, now a Michigan DNR trail: look from the trail and do not go onto the private ground.',
  [KILNS, KILNS_PDF],
  conf=None, brick='no', bcol='none', hours=''),

N('kloman-charcoal-kilns-wilson-mi','Kloman charcoal kilns (Wilson kilns)','Wilson','mi','industry','ruins',45.706775,-87.409068,'exact','view','drive','','about 1872',
  'A row of charcoal kilns built about 1872, probably for the Escanaba Furnace (in blast 1873), and later leased to other furnaces including the Excelsior (formerly Peat) Furnace near Ishpeming. The 1978 inventory counted ten; the Juneau family told the surveyors that six were built, five of fieldstone and one of brick, beside one foundation that never became a kiln. Each held 45 cords of wood and took eight days to burn (Straka and Gueller).',
  'In 2021 six partial kilns and a foundation stood in a field north of the road, with trees growing out of their open tops, and they can be seen from the highway (Straka and Gueller). The colour of the one brick kiln was not checked.',
  'Six roofless charcoal kilns in a farm field beside old US 2.',
  'North of Old U.S. 2 and 41 east of Wilson, in a field; the owner was not found. Look from the road and do not cross the field.',
  [KILNS, KILNS_PDF],
  conf=None, brick='?', hours=''),

N('stephenson-charcoal-kilns-mi','Stephenson charcoal kilns','Stephenson','mi','industry','ruins',45.410594,-87.551763,'exact','view','drive','','1873–1884',
  'Kilns built in 1873 near the Chicago and North Western Railway to supply the Menominee Furnace (later the Champion), which was in blast from 1873 to 1884. The 1978 inventory found five conical stone kilns, each about 25 feet across and 20 feet high, and a foundation (Straka and Gueller).',
  'In 2021 five partial stone kilns and a foundation on an embankment in a farm field (Straka and Gueller). Nothing was found on whether they can be seen well from the road.',
  '',
  'About 3 miles east of Stephenson on Old 352 Road off County Road G-12, in an agricultural field reached across the field (Straka and Gueller); the owner was not found. Look from the road and ask before going onto the field.',
  [KILNS, KILNS_PDF],
  conf=None, brick='no', bcol='none', hours=''),

N('elk-rapids-furnace-hearth-mi','Elk Rapids Iron Company furnace hearth','Elk Rapids','mi','industry','ruins',44.90087,-85.40710,'site','view','walk','','1872–about 1915',
  'The logging firm Dexter and Noble began a charcoal blast furnace here in 1872 to turn the hardwood forests round Elk Rapids into fuel, with ore brought by freighter from the Upper Peninsula. It made its first iron on June 24, 1873, stood 47 feet high and 12 feet across, and in the 1870s was one of the country\'s leading makers of charcoal iron (state marker). It was the town\'s main employer until it closed during World War I, when the nearby forests were gone; the Rotary Club\'s marker says the iron and chemical business ended in 1915.',
  'The brick ruin of the furnace hearth beside the state marker on Ames Street, with an interpretive panel headed "Ruin of the Hearth of the Elk Rapids Furnace" (photographed in September 2024 for HMdb). The colour of the brick was not checked.',
  'All that is left of one of the country\'s leading charcoal iron furnaces is its brick hearth.',
  'On Ames Street west of U.S. 31, at the edge of the Riverwalk Grill parking lot near the Harbor Watch condominiums (HMdb). Who owns the ground under the ruin was not found; look from the street.',
  [['Elk Rapids Iron Company, state marker S0292 (Michigan History Center)','https://www2.dnr.state.mi.us/Publications/PDFS/ArcGISOnline/StoryMaps/mhc_historical_markers/pdfs/MHC051969003.pdf'], ['Elk Rapids Iron Company marker and hearth (HMdb)','https://www.hmdb.org/m.asp?m=257300'], ['Early Elk Rapids and the Elk River marker (HMdb)','https://www.hmdb.org/m.asp?m=98173'], W('Elk Rapids, Michigan')],
  conf='mixed', brick='?', hours='',
  builder='Dexter and Noble', archw='Michigan state marker S0292: the logging firm Dexter and Noble built the furnace'),

N('leland-iron-works-site-mi','Leland iron works site (Leland Blue)','Leland','mi','industry','traces',45.02378,-85.76208,'area','view','walk','','1870–1884',
  'The Leland Lake Superior Iron Company ran a charcoal iron smelter north of the mouth of the Leland River from 1870 to 1884, using Upper Peninsula ore and charcoal burned from local maple and beech in fourteen beehive kilns; it made up to 40 tons of iron a day (Wikipedia, leelanau.com). Fishtown Preservation says four companies ran it in turn from 1870 to 1885 and that the costs and the lack of a good harbor finished it; the plant was sold to the Leland Lumber Company in 1884.',
  'Nothing of the furnace stands. Its slag was dumped as landfill and into the harbor, and lumps of it wash up on Leland\'s beaches as "Leland Blue": glassy stones, mostly blue but also grey, green and purple, that people comb the beaches for and set in jewelry (Fishtown Preservation, leelanau.com). Which beaches give the most was not found.',
  'The slag of a failed iron furnace became the town\'s jewel, Leland Blue.',
  'The furnace stood north of the river mouth by the harbor; the pin is an area pin there, not the furnace itself. Public parking is along River Street. Whether collecting stones is allowed on each beach was not checked.',
  [['Leland Blue and the iron works history (Fishtown Preservation, 2024)','https://fishtownmi.org/2024/04/leland-blue-and-the-iron-works-history'], ['Leland Blue Stone (leelanau.com)','https://leelanau.com/leland-blue-stones'], W('Leland, Michigan')],
  conf='mixed', th=[45.02392,-85.76134], thn='River Street parking, Leland', brick='?', hours=''),

N('mayville-iron-smelter-site-wi','Wisconsin\'s first iron smelter site','Mayville','wi','industry','marker',43.506717,-88.541933,'site','view','drive','','1848–1928',
  'Iron ore was found about four miles south of Mayville and the Wisconsin Iron Company, promoted by Judge Alonzo Kinyon in 1847, began the state\'s first iron furnace in 1848, about 500 feet southwest of the present marker. It first ran in 1849, making about 12 tons a day with charcoal from the native hardwoods. Iron was made here for 79 years, reaching 800 tons a day, until the Mayville Iron Company closed the plant for good in 1928.',
  'The Wisconsin Historical Society marker (number 193, replaced in 2013 and dedicated in 2014) beside the Lower Mill Pond dam and bridge. No standing part of the furnace is described; the plant covered the marker ground and the land beside it.',
  'Where Wisconsin first made iron, in 1849.',
  'Roadside marker on North Main Street (Highways 28 and 67), about half a mile north of Horicon Street, at the Lower Mill Pond bridge (HMdb). The furnace ground to the southwest is not described as open land.',
  [['Wisconsin\'s First Iron Smelter marker (HMdb)','https://www.hmdb.org/m.asp?m=36919']],
  conf=None, brick='?', hours=''),

N('ironton-iron-works-wi','Ironton iron mine and works (Ironton marker)','Ironton','wi','industry','marker',43.54764,-90.14098,'site','view','drive','','1858–late 1870s',
  'Iron was first found in Sauk County about a mile and a half south of here in 1849, and Jonas Tower, who named the village for it, began making iron commercially in 1858. Mining and smelting went on until the late 1870s, when the richer Lake Superior ores put the works out of business (Sauk County marker). An 1870 map of Ironton shows a mill, foundry buildings, a limestone quarry, an iron mine and a pond, and the village square laid out between Mill, State, Furnace and Main streets.',
  'The Sauk County marker of 1968 in the corner of Veterans Memorial Park, with a bar of iron stamped "Sauk" at its foot (photographed 2012). The marker says large slag deposits are still at the smelter site; where that is was not found. The square is edged on Mill and State streets by a fieldstone wall about three feet high (Wisconsin Historical Society).',
  'A bar of Ironton iron stamped "Sauk" lies at the foot of the village marker.',
  'Veterans Memorial Park, the village square at Mill Street (Highway 58) and State Street, Ironton; who owns the park was not confirmed, so look from the street. Street parking. The slag site is not located here and may be private.',
  [['The Ironton Mine marker (HMdb)','https://www.hmdb.org/m.asp?m=59786'], ['Liberty Square, Ironton (Wisconsin Historical Society property record)','https://www.wisconsinhistory.org/Records/Property/HI91272'], ['Ironton, Wisconsin (Wisconsin Historical Society)','https://wisconsinhistory.org/Records/Article/CS9021']],
  conf=None, brick='?', hours='',
  builder='Jonas Tower', archw='Sauk County marker: Jonas Tower began commercial iron production at Ironton in 1858'),

N('spring-valley-iron-furnace-tower-wi','Spring Valley iron furnace elevator tower','Spring Valley','wi','industry','ruins',44.85250,-92.24018,'area','view','drive','','1892–1917',
  'A blast furnace on the north side of Spring Valley made pig iron from ore dug east of the village, with charcoal from kilns west of the railroad and later coke. The dates differ: Wikipedia gives the Eagle Iron Company and then the Spring Valley Iron and Ore Company smelting here from 1892 to 1917, Thomas Straka gives a first blast in 1894 and a change to coke in 1899, and the local history by Ted Vanasse gives about 1890 to about 1912. When the iron market fell the mines became too costly and the plant was taken down (Wikipedia).',
  'The furnace\'s elevator tower, the only part left, still stands at a corner of the football field (photographed in February 2021 for the Vanasse history). The aerial shows ball fields and a field with stands north of downtown, but the tower was not picked out.',
  'One tower is left of the furnace that made Spring Valley.',
  'Seen from the edge of the athletic fields on the north side of the village; who owns the ground was not found.',
  [['Iron making in Spring Valley, Wisconsin (Ted Vanasse history, spaco.org)','https://spaco.org/Blacksmithing/Iron-Making-In-Spring-Valley-Wisconsin/Iron-In-Spring-Valley-Wisconsin.htm'], ['Forests into Charcoal: Coal Kilns and Railroads (Straka, Forest History Association of Wisconsin, 2024)','https://foresthistoryassociationwi.com/wp-content/uploads/2024/04/FHAW-Manuscript-Charcoal-Kilns_web.pdf'], W('Spring Valley, Wisconsin')],
  conf='mixed', brick='?', hours=''),
]

PIN_NOTES={
 'schoolcraft-furnace-site-munising-mi':'National Register point from Wikipedia, about 200 m east of the Munising Falls lot; checked on Esri imagery and LiDAR shading, where only trees show, so the rubble was not picked out.',
 'rock-river-charcoal-kilns-mi':'Coordinate given by the Straka and Gueller survey; Esri imagery shows only forest with a clearing to the northwest, but the LiDAR shading shows a row of round kiln mounds running through the pin.',
 'onota-charcoal-kilns-mi':'Coordinate given by the Straka and Gueller survey; Esri imagery shows woods beside the old rail-bed trail; the LiDAR shading shows a row of round mounds along the rail bed at the pin.',
 'kloman-charcoal-kilns-wilson-mi':'Coordinate given by the Straka and Gueller survey; Esri imagery shows a clump of trees in a field about 150 m north of old US 2 and 41, which fits the overgrown kilns, and the LiDAR shading shows round mounds in that clump.',
 'stephenson-charcoal-kilns-mi':'Coordinate given by the Straka and Gueller survey; Esri imagery shows a clump of trees on a rise in a farm field; the LiDAR shading shows a row of round mounds along an embankment at the pin.',
 'elk-rapids-furnace-hearth-mi':'The HMdb position of the marker fell on the road; moved about 50 m to the Ames Street address point by the restaurant lot, read off Esri imagery; the hearth ruin itself was not picked out, so prec is site.',
 'leland-iron-works-site-mi':'Area pin by the harbor north of the Leland River mouth, where sources put the furnace; read off Esri imagery, no remains to see.',
 'mayville-iron-smelter-site-wi':'HMdb position of the marker at the Lower Mill Pond bridge; the furnace stood about 150 m southwest; checked on Esri imagery.',
 'ironton-iron-works-wi':'The HMdb position of the marker fell on the street curve; moved about 28 m into the corner of the tree-filled park block, read off Esri imagery.',
 'spring-valley-iron-furnace-tower-wi':'Area pin on the field with stands north of downtown Spring Valley, beside ball diamonds, read off Esri imagery; the tower itself was not picked out.',
}
