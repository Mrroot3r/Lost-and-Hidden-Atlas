# Iron furnaces of the charcoal and early hot-blast era in New Jersey, Maryland and West Virginia: furnace stacks and sites,
# ironworks villages and the ironmasters' houses that went with them. Read from the National Register records and forms, the
# Maryland Historical Trust's Register pages, Wikipedia, the county and park operators' own pages (Warren County, Atlantic
# County, Allaire Village Inc., the North Jersey Highlands Historical Society, the National Park Service), the Vernon
# Historical Society's furnace page, Historic Hampshire County and the City of Newark's watershed permit page.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
def MHT(nrid, label): return ['Maryland Historical Trust Register page (%s)' % label, 'https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=' + nrid]

BATCH={'key':'furn_midatl_futw','label':'Iron furnaces, New Jersey, Maryland and West Virginia','added':'2026-12-11 12:37'}

PLACES=[
N('oxford-furnace-nj','Oxford Furnace','Oxford','njn','industry','ruins',40.80389,-74.99778,'site','view','drive','','1741–1884',
  'Jonathan Robeson and Joseph Shippen Jr. of Philadelphia built Oxford Furnace about 1741, and it made its first pig iron on March 9, 1743; it was the third charcoal furnace in colonial New Jersey and the first built where iron ore was mined. Early products included firebacks cast with the royal arms of George II. In 1834 the furnace manager William Henry made the first practical use of hot blast in the United States here, and the Scranton brothers, who later founded the city of Scranton, Pennsylvania, ran it from 1840. It was blown out in 1884, the longest-running of the colonial furnaces, after the inner wall cracked above a tuyere arch.',
  'The older furnace still stands in part on Washington Avenue near Belvidere Avenue; it was restored between 1997 and 2001. A second furnace of 1871 was razed in the 1980s or 1990s. Shippen Manor, the ironmaster\'s house, stands on the hill just north. Whether the stack can be entered was not checked.',
  'The first hot-blast iron in America, 1834, at a furnace begun in 1741.',
  'Owned by the County of Warren together with Shippen Manor (Wikipedia, from the county\'s own record). Seen from Washington Avenue; no visiting hours for the furnace itself were found. Parking at Shippen Manor, 8 Belvidere Avenue, is limited (county tour page).',
  [NR('77000919','Oxford Furnace'), W('Oxford Furnace')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('shippen-manor-oxford-nj','Shippen Manor','Oxford','njn','landmark','standing',40.80528,-74.9975,'site','open','drive','','c.1754',
  'The Shippen brothers, who owned Oxford Furnace and managed it from this house, built Shippen Manor about 1754 on a 4,000-acre estate; Wikipedia gives 1755 in its infobox. It is a Georgian house of local gneiss rubble and coursed rubble stone. The Oxford Iron Company bought the furnace and the manor together in 1863. Warren County bought the house in 1984 for $64,500 and restored it with county and state money; it is now a county museum and the office of the county\'s cultural and heritage division.',
  'A two-storey stone house on the hill above the furnace, with a basement fully above ground on the east side. The county gives guided tours of the main floor only; the upper floor was not described.',
  'The ironmaster\'s stone house above the first hot-blast furnace.',
  'Owned and run by Warren County (Cultural and Heritage Commission), 8 Belvidere Avenue. Free admission; limited accessible parking on site. Hours from the county\'s Explore Warren tour listing for 2026: guided tours on the first and second Sundays, May to December, except holidays; the last tour begins at 3:30 p.m.',
  [NR('84000517','Shippen Manor'), W('Shippen Manor'), ['Shippen Manor Museum Tours 2026 (Explore Warren, Warren County)','https://explorewarren.org/node/12874']],
  conf='mixed', th=None, thn=None, brick='no', hours='1st and 2nd Sundays, May to December (not holidays), 1 to 4 p.m.; last tour 3:30; free',
  builder='', apart='oxford-furnace-nj: the ironmaster\'s house and the furnace are separate structures on the same hillside'),

N('allaire-village-howell-works-nj','Allaire Village (Howell Works)','Wall Township','njc','town','standing',40.15861,-74.12889,'site','open','drive','','1822–1848',
  'A bog iron furnace known as Williamsburg Forge or Monmouth Furnace stood here before Benjamin B. Howell renamed it the Howell Works; James P. Allaire bought it in 1822 and built a self-contained village of about 500 people around it, sending its pig and cast iron to his New York foundry, which made steamship engines and boilers. The furnace also cast pots, kettles, stoves, pipe and sash weights. Wikipedia says the wood-burning furnace failed in 1846 and the village closed; the village\'s own history says the fires went out in 1848. Boy Scouts later restored buildings for a summer camp, and the state took the property into Allaire State Park.',
  'Thirteen of the original buildings stand (village history page), among them the general store, bakery, church and craft shops where interpreters work blacksmith, tinsmith and carpentry trades. What is left of the furnace itself was not described in the sources read. Interiors of the shops and houses open on weekends.',
  'A whole iron town of the 1820s whose iron built steamship engines in New York.',
  'In Allaire State Park, run by the non-profit Allaire Village Inc., 4263 Atlantic Avenue, Farmingdale. General admission $5 (ages 4 and up) on weekends April to November; special events priced separately. Hours from the village\'s own hours page. The state park\'s own pages were not read. Parking not described on the pages read.',
  [W('Allaire Village'), ['History (Allaire Village Inc.)','https://allairevillage.org/history/'], ['Village hours and general admission (Allaire Village Inc.)','https://allairevillage.org/hours/']],
  conf='mixed', th=[40.15846,-74.13023], thn='State park lot on Allaire Road by the village', brick='?', hours='Shops and houses Saturday and Sunday 11 a.m. to 4 p.m., April to December; bakery and store Friday to Sunday 11 to 4'),

N('ringwood-manor-nj','Ringwood Manor','Ringwood','njn','landmark','standing',41.13898,-74.25536,'site','open','drive','','1807',
  'Ringwood was an ironworks and the home of ironmasters from the 1740s to the late 1800s. Robert Erskine, hired in 1771 to run the works, kept them going in the Revolution, making links for the Hudson River Chain and hardware for the army, and served as Washington\'s Geographer and Surveyor General. Martin J. Ryerson began the present manor house in 1807 and ran five forge-furnace complexes from here, making shot for the War of 1812; Peter Cooper bought the manor in 1854, and his son-in-law, the ironmaster and politician Abram S. Hewitt, was one of its last owners.',
  'The manor house stands in Ringwood Manor State Park, part of Ringwood State Park; the whole 479-acre park is the National Historic Landmark area. An outbuilding holds a working coal-fired, bellows-fed forge, and a Civil War mortar stands on the grounds (Wikipedia). Interior shown by guided tour, about 1 hour 15 minutes, 20 people at most.',
  'The house where the Hudson River Chain\'s iron came from.',
  'State park (New Jersey Division of Parks and Forestry); interior tours on the page of the North Jersey Highlands Historical Society, which keeps the manor\'s website: adults $10, seniors $8, children 6 to 12 $5, paid in person. The park charges a car fee from Memorial Day to Labor Day ($5 New Jersey, $7 other plates, cash). Call the park office to confirm the day\'s tours. The state park\'s own page could not be read.',
  [W('Ringwood Manor'), ['General admission tour (Ringwood Manor, North Jersey Highlands Historical Society)','https://ringwoodmanor.org/general-admission-tour.html']],
  conf=None, th=[41.13943,-74.25361], thn='Parking Lot A on Manor Road', brick='?', hours='Tours Wednesday to Sunday 10 a.m. to 3 p.m. in season (2026: August 8 to November 1); Christmas tours late Nov–Dec; resume spring 2027'),

N('clinton-furnace-nj','Clinton Furnace','West Milford','njn','industry','ruins',41.07222,-74.45,'site','permit','walk','','1826–1837',
  'William Jackson, son of Stephen Jackson of Rockaway, began the furnace in 1826 on Clinton Brook; it went into blast in 1833 on ore from the mines at Ringwood, Hibernia, Mount Pleasant, Ogdensburg and Hamburg, and stopped in 1837. It is the last structure left of the iron community of Clinton. The City of Newark owns the land as part of its watershed, and Clinton Reservoir above it was built in 1892.',
  'The stone furnace stands at the foot of Clinton Reservoir beside Clinton Road, 29 feet wide at the base and 40 feet high (Wikipedia). The Register photographs of the 1970s also show the site of a dam and sawmill foundation and a stone bridge below Clinton Falls.',
  'A furnace that ran only four years, left standing in Newark\'s watershed woods.',
  'City of Newark watershed land. Newark\'s watershed page says every hiker on its property needs a paid permit ($19 for non-residents, $13 for Newark residents in 2026), carried while hiking, with hiking on marked trails only, sunrise to sunset; the Trail Conference says parking areas P1 to P9 need a permit. Whether the furnace can be seen from Clinton Road without entering watershed land was not checked.',
  [NR('76001179','Clinton Furnace'), W('Clinton Furnace'), ['Hiking permits (City of Newark)','https://www.newarknj.gov/card/hiking'], ['Pequannock Watershed (New York-New Jersey Trail Conference)','https://www.nynjtc.org/node/613']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('wawayanda-furnace-nj','Wawayanda Furnace','Vernon Township','njn','industry','ruins',41.18565,-74.42179,'exact','public','hike','','1846–1869',
  'William L. Ames of the Ames Shovel Company built this charcoal blast furnace in 1846 at the heart of an industrial village that had grown up here from about 1812 (Vernon Historical Society). It ran on water power from Wawayanda Lake, smelting local magnetite with charcoal and limestone, and the pig iron went by wagon down Wawayanda Road to the Erie Railroad at Chester. It stopped in 1869, having burned more than 6,000 acres of forest for charcoal.',
  'The stone furnace stands in Wawayanda State Park beside the lake, with the foundation ruins of a gristmill and sawmill; a geology guide says the date 1846 and the proprietor William Ames\'s initials are displayed on it. Reached on foot by the old mine road that runs south along the shore from the parking area by the boat rental building.',
  'A shovel maker\'s furnace that ate 6,000 acres of forest.',
  'Wawayanda State Park (New Jersey Division of Parks and Forestry). Hours and fees not checked: the state park\'s own page could not be read.',
  [['Wawayanda Furnace, Vernon (Sussex County, Vernon Historical Society)','https://sussex.nj.us/cn/webpage.cfm?TPID=17368'], ['Wawayanda State Park (Geology of National Parks, MiraCosta College)','https://gotbooks.miracosta.edu/gonp/nyc/parks/loc18.htm'], W('Wawayanda State Park')],
  conf=None, th=[41.19035,-74.42862], thn='Park lot on the Wawayanda Lake loop; the old mine road runs south along the shore', brick='?', hours='',
  builder='William L. Ames', archw='Vernon Historical Society page (Sussex County): William L. Ames of the Ames Shovel Co. built this iron furnace in 1846'),

N('weymouth-furnace-nj','Weymouth Furnace and paper mill ruins','Hamilton Township','njs','industry','ruins',39.51812,-74.77905,'site','public','walk','','1802–1897',
  'Five partners led by George Ashbridge and Charles Shoemaker bought the tract in 1800, dammed the Great Egg Harbor River under a state act of 1801, and began making iron in 1802. The works smelted local bog iron with charcoal for about 60 years, mainly as cast-iron water pipe, and supplied shot and bombs in the War of 1812; at its peak in the early 1850s the place had a furnace, forge, mills, a church, a mansion, a store and about 20 workers\' houses. It could not compete with anthracite furnaces and is reported to have burned in 1862; two paper mills then ran on the site until 1897, and the dam broke in 1916.',
  'Stone foundations of the paper mills stand in the county park, which is also a put-in for canoes on the Great Egg Harbor River. The county asks visitors to look and photograph but not remove any part of the ruins. What is left of the furnace itself was not described on the county page.',
  'Bog-iron water pipe for the cities, then paper made from old rope.',
  'Atlantic County park on Route 559 just north of the Black Horse Pike (Route 322). The county\'s page gives no hours or parking details.',
  [['Weymouth Furnace (Atlantic County Parks)','https://www.atlanticcountynj.gov/government/county-departments/department-of-public-works/division-of-parks-and-recreation/historic-sites-in-atlantic-county/weymouth-furnace']],
  conf=None, th=[39.51777,-74.77919], thn='County park lot on Weymouth Road', brick='?', hours=''),

N('antietam-iron-furnace-village-md','Antietam Iron Furnace site and Antietam Village','Sharpsburg','md','town','traces',39.41694,-77.7425,'area','view','drive','','1765–1891',
  'A company was formed in 1765 to make iron where Antietam Creek meets the Potomac; its furnace and forge were probably working by 1775, and just before the Revolution Samuel and Daniel Hughes cast cannon here for the Continental and Baltimore committees. The furnace mostly made pig iron for the forges of western Maryland. P. A. Ahl and Brothers ran it until 1880; it stood idle through most of the 1880s and was dismantled in 1891.',
  'Remains of the ironworks include a dam and race, a possible wheel pit or building foundation, a stone stack that is either a furnace or a lime kiln, other stone walls, and a four-arch stone bridge built by John Weaver in 1832. About a dozen brick, stone and frame houses make up the village, among them the Mentzer house, a two-storey whitewashed fieldstone house.',
  'Cannon for the Revolution, cast where Antietam Creek meets the Potomac.',
  'On Harpers Ferry Road, Washington County. The village houses are private homes: look from the road. No source read describes public access to the ironworks remains.',
  [NR('75000149','Antietam Iron Furnace Site and Antietam Village'), MHT('313','Antietam Iron Furnace Site and Antietam Village'), W('Antietam Iron Furnace Site and Antietam Village')],
  conf=None, th=None, thn=None, brick='?', hours='', builder='', archw=''),

N('elkridge-furnace-complex-md','Elkridge Furnace Complex (Elkridge Furnace Inn)','Elkridge','md','industry','standing',39.21306,-76.70333,'site','open','drive','','1751–1860s',
  'Caleb Dorsey founded Elkridge Furnace on the Patapsco River in 1751. By 1820 John and Andrew Ellicott ran it; they rebuilt the furnace much larger and the Register form credits it with 16,000 tons of pig iron in 1826. The Ellicotts bought the complex in 1836 and ran it until 1854, when Henry William Ellicott sold it to Robert Howard; it worked into the 1860s. Six buildings of the iron works survive, most of them probably built under the Ellicotts.',
  'The furnace owner\'s house of about 1835 is a large two-and-a-half-storey brick house in Flemish bond with gauged brick arches, joined by a brick company store and workers\' hotel; nearby are a frame manager\'s house, two plank outbuildings that may have been slave quarters, and a brick workers\' duplex on Race Road. A Greek Revival mantel in the house frames an iron fireback insert marked Ellicott\'s Elkridge Furnace (Register form). The main house is now the Elkridge Furnace Inn, a restaurant and banquet hall.',
  'Dine in the ironmaster\'s house, by a fireplace insert cast at his own furnace.',
  'Privately run as the Elkridge Furnace Inn, 5745 Furnace Avenue. The inn\'s own page was not read, so its hours are not given; the other buildings are private.',
  [NR('90000635','Elkridge Furnace Complex'), W('Elkridge Furnace Complex')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  builder='', archw=''),

N('hampton-mansion-northampton-ironworks-md','Hampton National Historic Site (Northampton Ironworks fortune)','Towson','md','landmark','standing',39.4164,-76.58758,'exact','open','drive','','1790',
  'Colonel Charles Ridgely bought the Northampton tract in 1745, and by 1762 it was an ironworks selling pig iron and iron goods. In the Revolution his son, Captain Charles Ridgely, and Darby Lux ran the Northampton works, casting cannon, round shot and camp kettles for the Continental Army with convicts, indentured servants and enslaved people working side by side. Iron money paid for Hampton Mansion, the largest private house in America when it was finished in 1790. The ironworks later closed; the family kept the house until 1948, when it became the first National Historic Site chosen for its architecture.',
  'The Georgian mansion with its furnishings, the restored formal gardens, the original stone slave quarters, the overseer\'s house, two stone stables, the farm buildings and the family cemetery. The furnace site itself is not part of the park. The mansion is seen by tour only.',
  'The largest house in America in 1790, paid for with cannon iron.',
  'Hampton National Historic Site (National Park Service). Grounds open daily to cars 8:30 a.m. to 5 p.m. and to people on foot sunrise to sunset; the visitor centre, mansion and lower farm buildings Thursday to Sunday 9 a.m. to 4 p.m., mansion by tour only (park hours page). Fees not read.',
  [W('Hampton National Historic Site'), ['Ironmaking (Hampton NHS, National Park Service)','https://www.nps.gov/hamp/learn/historyculture/ironmaking.htm'], ['Operating hours (Hampton NHS)','https://www.nps.gov/hamp/planyourvisit/hours.htm']],
  conf=None, th=[39.41634,-76.58866], thn='Park lot beside the mansion drive', brick='?', hours='Mansion and farm buildings Thursday to Sunday 9 a.m. to 4 p.m. (tour only); grounds daily, cars 8:30 to 5, on foot sunrise to sunset'),

N('virginia-furnace-albright-wv','Virginia Furnace (Muddy Creek Furnace)','Albright','wv','industry','ruins',39.52729,-79.63334,'site','public','drive','','1854–1890s',
  'Built in 1854 at the Falls of Muddy Creek, about a mile and a half above the Cheat River, this water-powered charcoal furnace was also called Muddy Creek and Josephine Furnace. It ran until the 1890s and was the last charcoal iron furnace to stop in northern West Virginia. The Kingwood chapter of the Daughters of the American Revolution bought it in 1933 and made a roadside park; in 1998 the Preston County Historical Society owned it.',
  'A truncated pyramid of cut sandstone about 34 feet square and 30 feet high, its corners and arches dressed with a tooled margin, which the Register form calls unusual on a stone blast furnace, and crowned with cut capstones; the bosh inside was lined with firebrick. Beside it are a cut-stone wheel pit about 50 feet long, said locally to have held a 52-foot waterwheel, the foundations of the blast machinery, and a salamander, the mass of iron left from the furnace hearth. Picnic pavilions of the 1930s park stand around it.',
  'A salamander of solid iron still lies in front of the casting arch.',
  'Roadside park on West Virginia Route 26 along Muddy Creek, owned by the Preston County Historical Society at the time of the 1998 Register form. Hours not stated in the sources read.',
  [NR('99000790','Virginia Furnace'), W('Virginia Furnace')],
  conf=None, th=None, thn=None, brick='no', hours='', fireb='National Register form (1998): the bosh was lined with firebrick'),

N('bloomery-iron-furnace-wv','Bloomery Iron Furnace','Bloomery','wv','industry','ruins',39.40781,-78.40178,'site','view','drive','','1770–1880s',
  'Robert Rutherford of Berkeley County built the first furnace here in 1770; Isaac Zane owned it from 1779. William Naylor had it pulled down, and Thomas Pastley built a more advanced furnace for him in 1833. Samuel A. Pancoast and the firm of Pancoast and McGee ran it from 1847 and abandoned it some time after 1880; the family sold the property in 1914 to the Maryland Mining and Fruit Company.',
  'The furnace stack stands on Enoch\'s Mill Run near the Bloomery Pike (West Virginia Route 127); a local historian\'s study of the works speaks of only ruins left of the iron works, but thanks the owner for the good upkeep and completeness of the furnace. Its material and size were not given in the source read.',
  'One furnace site, ten owners, from a Revolutionary colonel to a fruit company.',
  'Privately owned (the furnace owner is named in the local history study). Look from the road; no visiting arrangement was found.',
  [['Bloomery: Village and Furnace (Historic Hampshire County)','https://historichampshire.org/histories/wolford/Bloomery-Wolford1.htm'], W('Bloomery, Hampshire County, West Virginia')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Robert Rutherford; Thomas Pastley', archw='Historic Hampshire County study: Robert Rutherford built the furnace in 1770; Thomas Pastley built its replacement for William Naylor in 1833'),
]

PIN_NOTES={
 'oxford-furnace-nj':'Wikipedia and Register list coordinate; the New Jersey leaf-off aerial shows trees by the Washington Avenue junction and the bare-ground LiDAR shows a raised masonry mass about 10 m east of the pin, taken to be the furnace.',
 'shippen-manor-oxford-nj':'Wikipedia coordinate, on the wooded hillside above the Belvidere and Washington Avenue junction; the New Jersey aerial shows two large houses 50 to 60 m to the south-west and south, and which is the manor was not settled, so the pin was left where it was.',
 'allaire-village-howell-works-nj':'Wikipedia coordinate, in trees between the state park lot and a field, with village buildings at the north-west edge of the 300 m square on the New Jersey aerial; the village is spread out, so the pin stands for the whole.',
 'ringwood-manor-nj':'The Wikipedia coordinate fell in unbroken woods about 500 m north of the manor on the New Jersey aerial; moved onto the large rambling grey-roofed house west of Parking Lot A and the formal gardens.',
 'clinton-furnace-nj':'Wikipedia and Register list coordinate; the New Jersey leaf-off aerial and LiDAR show the brook below the Clinton Reservoir dam with a stone mass beside Clinton Road at the pin.',
 'wawayanda-furnace-nj':'OpenStreetMap ruin "Wawayanda Iron Furnace" on the Double Pond Trail; the New Jersey leaf-off aerial shows the square furnace mass right on the pin, beside a trail loop.',
 'weymouth-furnace-nj':'OpenStreetMap ruin "Weymouth Furnace"; the New Jersey leaf-off aerial and LiDAR show stone ruins by the river beside the county park lot.',
 'antietam-iron-furnace-village-md':'Register list coordinate for the district, which falls on Antietam Creek beside the road bridge on Esri satellite imagery (Maryland has no state aerial here); the district spreads along the creek and road, so the pin is an area pin.',
 'elkridge-furnace-complex-md':'Register list coordinate, beside the OpenStreetMap point for the inn at 5745 Furnace Avenue; Esri satellite imagery (no Maryland state aerial) shows buildings along Furnace Avenue at the pin.',
 'hampton-mansion-northampton-ironworks-md':'Wikipedia coordinate; Esri satellite imagery (no Maryland state aerial) put it in the circular drive just south of the mansion; moved 33 m north onto the mansion roof, north of the formal gardens.',
 'virginia-furnace-albright-wv':'Converted from the UTM reference on the 1998 Register form (17 617460 4376185); Esri satellite (no West Virginia state aerial) shows the pin beside Route 26 in woods along Muddy Creek, and the LiDAR shows a raised mass there; the stack itself was not seen through the trees.',
 'bloomery-iron-furnace-wv':'OpenStreetMap building "Bloomery Iron Furnace" on the Bloomery Pike; Esri satellite (no West Virginia state aerial) shows trees just off the road, and the stack itself was not seen through them.',
}
