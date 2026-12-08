# Virginia iron furnaces of the charcoal era and the ironworks tied to them: stone stacks in the George Washington and
# Jefferson National Forests, a stack in a highway right-of-way, an iron company village, a furnace office in Luray,
# a forge plantation and the 1620s ironworks at Falling Creek. Read from the Virginia Department of Historic Resources'
# register pages and the nomination forms it keeps (most of the forest furnaces were written up together in 1996-1999
# for the "Iron Industry of Virginia, 1620-1920" multiple property document), Wikipedia, the Forest Service's
# Raven Cliff page, the Town of Luray's history page, Experience Chesterfield and the HMdb copy of the Falling Creek
# park sign. Pins checked on the aerial and on LiDAR.
from data_b import N
from data_ma import W

def DHR(vid, label): return ['%s (Virginia Department of Historic Resources)' % label, 'https://www.dhr.virginia.gov/historic-registers/%s/' % vid]
def NOM(url, label): return ['%s nomination form (DHR)' % label, url]
MPD = DHR('011-5116', 'The Iron Industry of Virginia multiple property document')
GWJ = ('The land is George Washington and Jefferson National Forests (the nomination form names the Forest Service as owner). '
       'No Forest Service page for this furnace was found, so hours and any closure were not checked; national forest land '
       'is generally open, and hunting seasons apply in the woods round it.')

BATCH={'key':'vafurn_otzm','label':'Virginia iron furnaces','added':'2026-12-08 17:46'}

PLACES=[
N('callie-furnace-glen-wilton','Callie Furnace','Glen Wilton','va','industry','ruins',37.77689,-79.82303,'site','public','walk','','1873–1884',
  'A furnace D. S. Cook of Wrightsville, Pennsylvania had built in 1873-1874 and named after his wife, Caroline (the state register page gives her as Caroline Wilton Cook). It began as a hot-blast charcoal furnace, was converted to burn coke by 1875-1876 and was raised five feet in 1883. Its pig iron went by rail to mills in Ohio and Pennsylvania. Cook and Harris Wilton sold out in 1881 to build the Princess Furnace at Clifton Forge, and Callie went out of blast in 1884 under Hileman, Waring and Company.',
  'The tapered stack of dry-laid local limestone, about 30 feet wide and 33 feet above the firebox, with three arches and its six-foot iron stack still on top. The stone pier of the charging bridge stands, with two stone retaining walls and terraces carrying the ramp up to it. The 1996 survey also found a ten-foot cistern up the slope, a slag pile spread over acres, a small experimental furnace to the northwest, about six building foundations on the slopes to the west and a breached earthen dam.',
  'A late Virginia charcoal furnace that went over to coke, with its iron chimney still on top.',
  'On national forest land about 1.5 miles north of Glen Wilton; the 1973 form calls the way in an unimproved woods road, and OpenStreetMap names it Callie Mines Road. No parking area is mapped: park off the road where it is wide and legal. '+GWJ+' Power lines cross the slag pile.',
  [W('Callie Furnace'), DHR('011-0065','Callie Furnace'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/011-0065_Callie_Furnace_1974_Final_Nomination.pdf','Callie Furnace'), MPD],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='?'),

N('catawba-furnace-botetourt','Catawba Furnace','Catawba','va','industry','ruins',37.47321,-80.00289,'site','public','drive','','1830–after 1865',
  'A cold-blast charcoal furnace built in 1830 on Catawba Creek on an unusual round plan (most Virginia stacks are square). It was rebuilt in 1861. Its pig iron was hauled more than twenty miles over rough roads to Buchanan and the James River and Kanawha Canal and sent by barge to Richmond, and it fetched as much as $60 a ton, some of it going as far as Boston and Maine. In 1863 the place had a corn mill, a sawmill, a blacksmith and wheelwright shop, a manager\'s house, a boarding house and six laborers\' cabins. It stopped making iron after the Civil War and was sold in 1880.',
  'A round limestone stack about 30 feet across, much of it fallen: a large part collapsed in the 1930s after vandals took two of the arch lintels. The tap arch is down, the tuyere arch stands, and the fallen south side shows the fire-brick lining. The stone wheel pit is still there with its tail race, and the 1999 survey found low stone walls round the casting floor, charcoal on the ground where the coal house stood, and a limestone quarry to the northwest.',
  'The round furnace, a rare shape in Virginia, broken open to show its brick lining.',
  'West of Route 600 on the north bank of Catawba Creek, on national forest land (the form says the property runs from Route 600 to the creek). No parking area is mapped: look at it from the road shoulder where it is safe. '+GWJ+' The stack is broken and unstable: keep off it.',
  [DHR('011-0040','Catawba Furnace'), NOM('https://www.dhr.virginia.gov/wp-content/uploads/2018/04/011-0040_Catawba_Furnace_1999_Draft_Nomination.pdf','Catawba Furnace'), MPD],
  conf=None, th=None, thn=None, brick='?', hours='?', fireb='The south side of the stack is collapsed, revealing the fire brick lining of the stack (1999 nomination form)'),

N('clifton-furnace-rainbow-gap','Clifton Furnace','Clifton Forge','va','industry','ruins',37.80944,-79.79722,'area','view','drive','','1846–1877',
  'A forge worked at Rainbow Gap on the Jackson River from as early as 1822. In 1846 its owner, William Lyle Alexander, put up this cold-blast charcoal furnace to make pig iron from the ore mined nearby, at two and a half to three tons a week. It went out of blast in 1854, though the forge carried on; it was made ready again in 1874 but never relit, and the works were abandoned in 1877. Alexander named it after his family farm in Rockbridge County, and the town of Clifton Forge took the name in 1882.',
  'A stack of large rough-hewn stones about 34 feet wide at the base, its sides and the jambs of its mouth tapering in a gentle curve, with the back wall corbelled out to the lintel. It is set into the steep bank between U.S. Route 220 above and the railway below, and the top of the stack is level with the highway. The 1977 form describes it as much overgrown, with a bronze plaque put up in 1956 by the Daughters of the American Revolution at a small wayside on the highway.',
  'The furnace that gave Clifton Forge its name, wedged between a highway and the railway.',
  'In the Virginia Department of Transportation\'s right-of-way on the slope between U.S. Route 220 and the railway, about half a mile southeast of Clifton Forge. The 1977 form describes a small wayside at the top from which visitors could walk toward the mouth of the stack; whether that pull-off is still open was not checked. Look from the highway side: the tracks below are an active railroad, so stay off them.',
  [W('Clifton Furnace'), DHR('003-0019','Clifton Furnace'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/003-0019_Clifton_Furnace_1977_Final_Nomination.pdf','Clifton Furnace')],
  conf=None, th=None, thn=None, brick='no', bcol='none', builder='William Lyle Alexander', archw='Virginia Department of Historic Resources: the furnace was erected in 1846 by William Lyle Alexander, the forge\'s owner'),

N('longdale-furnace-village','Longdale Furnace iron company village','Longdale Furnace','va','town','standing',37.80944,-79.684722,'area','view','drive','','1827–1914',
  'John Jordan, a Lexington builder, and his partner John Irvine built a charcoal iron furnace on Simpson Creek in 1827 and named it Lucy Selina after their wives; in 1830 thirty-eight enslaved people worked there. William Firmstone and Ario Pardee bought the works in 1869 and made it the Longdale Iron Company, which the state register calls Virginia\'s foremost hot-blast coke furnace. Iron making ended in 1911 and the company was dissolved in 1914; most of the works were later taken down, and Interstate 64 buried many of the foundations.',
  'Along Longdale Furnace Road (the old U.S. Route 60) the company village still stands: workers\' houses and duplexes, a boarding house, a company doctor\'s office, the iron company office and its log laboratory, and the big Firmstone-Johnson House of the 1870s or 1880s, its walls timber-framed with brick infill. From the works there are two 106-foot round brick chimneys, built in alternating header and stretcher courses with metal bands and corbelled caps, that carried off the fumes of the stoves heating the hot blast, and a brick machine shop beside them (all as the 1995 form describes them).',
  'Two 106-foot brick chimneys and a whole iron company village off Interstate 64.',
  'A historic district of private homes and land: look from Longdale Furnace Road (Route 269) and the public lanes, and do not go onto the lots or into the yards. Most of the mountain land around the old works is national forest. No public parking is mapped in the village.',
  [DHR('003-0338','Longdale Furnace Historic District'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/003-0338_Longdale_Furnace_Historic_District_1995_Final_Nomination.pdf','Longdale Furnace Historic District'), DHR('003-0098','Australia Furnace')],
  conf=None, th=None, thn=None, brick='?', builder='John Jordan; John Irvine', archw='Virginia Department of Historic Resources: John Jordan and his partner John Irvine built Lucy Selina Furnace in 1827', fireb='The interiors of the chimneys and openings near their bases are lined with firebrick (1995 nomination form)'),

N('mount-torry-furnace-sherando','Mount Torry Furnace','Sherando','va','industry','ruins',37.94518,-78.96434,'site','public','drive','','1804–1892',
  'A cold-blast charcoal furnace built in 1804 for Robert Long, also called Virginia Furnace. It shut down in the 1850s against Pennsylvania\'s anthracite iron, and was put back in blast at the request of Joseph Anderson of the Tredegar Iron Works, which bought it in 1863 to make Confederate arms. Union cavalry under General Alfred Duffie wrecked it in June 1864. The sources disagree on the end: the state register and the 1996 form say it worked until 1892, while the Forest Service sign and Wikipedia say it was rebuilt in January 1865 and ran until 1884.',
  'A square, tapering stack of local stone about 30 feet wide and 40 feet tall. The northeast corner has fallen and the inside of the stack has caved in; the state register page says it is covered with vines. The stone support of the charging bridge stands about 25 feet high, and a ramp leads up to it from the north. A Forest Service sign stands at the site, and a Wikipedia photograph shows a chain-link fence round the stack.',
  'The Tredegar furnace Union cavalry burned in 1864, by the road to Sherando Lake.',
  'Beside Route 664 on Back Creek, near Sherando, on national forest land. '+GWJ,
  [W('Mt. Torry Furnace'), DHR('007-0871','Mount Torry Furnace'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/007-0871_Mount_Torry_Furnace_1996_DRAFT_nomination.pdf','Mount Torry Furnace'), MPD],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours='?'),

N('glenwood-furnace-natural-bridge','Glenwood Furnace','Natural Bridge Station','va','industry','ruins',37.59635,-79.50496,'site','public','drive','','1849–1887',
  'A cold-blast charcoal furnace built in 1849 on Elk Creek for Judge Francis T. Anderson and David Shanks, a Botetourt County lawyer; it was also called Cassandra Furnace. About 5,000 acres were cut for its charcoal, and its iron went to Richmond by the James River and Kanawha Canal. Anderson\'s brother ran the Tredegar works, which paid a premium for Glenwood car-wheel iron and leased the furnace in 1863; its iron went into Confederate cannon. It was never burned in the war, was rebuilt in 1874 as a warm-blast furnace while leased to the New Jersey Iron Company, and was abandoned in 1887. Anderson\'s grandson later sold the land to the federal government.',
  'A square, tapering stack about 33 feet tall of sharp-edged stone blocks, in good condition, with a square tuyere arch and tap arch, each with iron lintels and a stepped ceiling. Inside, vitrified fire brick shows the shape of the bosh and hearth. The 1999 survey found the walls of the casting shed reaching almost to the road, a stone ramp to the charging deck, a race, and three ore pits to the southeast. The Forest Service put up a sign telling its history.',
  'The furnace whose iron went into Confederate cannon, by the road at the foot of the Blue Ridge.',
  'On the southeast side of Route 759 (Arnolds Valley Road) on Elk Creek, on national forest land. '+GWJ,
  [DHR('081-0104','Glenwood Furnace'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/081-0104_Glenwood_Furnace_1999_Draft_Nomination.pdf','Glenwood Furnace'), MPD],
  conf=None, th=None, thn=None, brick='?', hours='?', fireb='A large area of vitrified fire brick clearly delineates the shape of the bosh and hearth (1999 nomination form)'),

N('van-buren-furnace-shenandoah','Van Buren Furnace','Van Buren Furnace','va','industry','ruins',38.97621,-78.55683,'site','public','drive','','1837–1884',
  'A furnace built in 1837 on Cedar Creek and named for President Martin Van Buren. It ran poorly and shut in the mid-1850s, unable to compete with Pennsylvania\'s anthracite furnaces, and stood idle through the Civil War; Union troops came by but did not burn it. Rebuilt in 1873 and called King Furnace for a time, it used a closed top and a steam-driven hot blast, made car-wheel iron from hematite dug on the property, and ran until 1884. Lorenzo Sibert built a three-foot experimental furnace 600 feet away, Van Buren No. 2, which ran for only ten days.',
  'A square, tapering stack of rough-dressed limestone and sandstone over thirty feet tall, with its arches in good order, two of them shored up with brick and mortar and the tap entrance bricked up with iron braces. Part of the outer wall has fallen to show the inner brick stack. The stone bridge support stands almost to the top, with a stone-faced earth ramp behind it, and the outflow of the race is about 300 feet west.',
  'A Shenandoah County stack named for a president.',
  'Northeast of Route 713 (Van Buren Road) where a small stream meets Cedar Creek, on national forest land; there are private homes nearby, so keep to the road and the forest. The nearest mapped parking is on national forest land on Sulphur Springs Road and Cedar Creek Road, about 1 km west. '+GWJ,
  [DHR('085-0051','Van Buren Furnace'), NOM('https://www.dhr.virginia.gov/wp-content/uploads/2018/04/085-0051_Van_Buren_Furnace_1999_NRHP_Draft.pdf','Van Buren Furnace'), MPD],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('raven-cliff-furnace-wythe','Raven Cliff Furnace','Ivanhoe','va','industry','ruins',36.83573,-81.06183,'area','public','walk','','1810–1893',
  'A cold-blast charcoal furnace on Cripple Creek built in 1810 for Joseph Bell and Andrew Kincannon, 29 feet high, burning hematite from a bank four miles off. It closed in 1837, was briefly revived in 1856 as Wilkinson\'s Furnace, and was rebuilt in 1861 as the John W. Green Furnace and again in 1875; it took back the name Raven Cliff in 1879 and was in blast from 1880 to 1883. In its last years a Norfolk and Western branch ran a spur to it, but it was abandoned in 1893.',
  'A square, tapering stack of about twenty-two courses of limestone, thirty feet high, in good condition, with corbelled arches on iron lintels; the south side of the inner stack has fallen. Fire brick lines the inside, large bricks in the bosh and smaller ones above. A retaining wall runs along the ridge behind it, and a fallen wall toward the creek is probably from the casting shed.',
  'An 1810 furnace in a creekside picnic ground under a 200-foot cliff.',
  'In the Forest Service\'s Raven Cliff Recreation Area (Mount Rogers National Recreation Area), at 544 Raven Cliff Lane near Ivanhoe; the Forest Service page names the 1810 furnace. Day use is free. The page gives the season as mid-April to late November and, when read, showed the site as closed and a bridge being replaced, with new directions; check it before going.',
  [DHR('098-0214','Raven Cliff Furnace'), NOM('https://www.dhr.virginia.gov/wp-content/uploads/2018/04/098-0214_Raven_Cliff_Furnace_1996_DRAFT_Nomination.pdf','Raven Cliff Furnace'), ['Raven Cliff Recreation Area (Forest Service)','https://www.fs.usda.gov/r08/gwj/recreation/raven-cliff-recreation-area'], MPD],
  conf=None, th=[36.836523,-81.06326], thn='Raven Cliff Recreation Area, at the position the Forest Service gives for it', brick='?', hours='Mid-April to late November; day use free', fireb='Larger fire bricks (6" x 10") line the bosh area up to about fifteen feet; smaller fire bricks (3" x 6") line the stack (1996 nomination form)'),

N('isabella-furnace-office-luray','Isabella Furnace office and Yager Spring','Luray','va','industry','standing',38.6807,-78.45742,'site','view','drive','','1781–late 1800s',
  'The oldest iron furnace in Page County, worked by the great spring now called Yager Spring on Hawksbill Creek. The state register says Derrick Pennybacker is believed to have founded it, as Redwell Furnace, in 1787; the Town of Luray\'s history page gives 1781. Renamed Isabella Furnace, it ran until the 1840s, and a forge, a flour mill and a woolen factory used the spring after it. The stack is gone, but two stone buildings of about 1800 survive.',
  'The Isabella Furnace office, a two-story limestone building set into a bank with Georgian woodwork inside, and the Yager Spring House, a two-story stone dwelling with a big cooking fireplace and a 1965 addition. The mound that carried the charging bridge to the furnace survives, with a stone foundation and a graveyard with no stones left. The spring flows about eight million gallons a day and is said to be linked underground to Luray Caverns. Interior not checked.',
  'Luray\'s furnace office of about 1800, beside a spring that runs eight million gallons a day.',
  'Owned by the Town of Luray, which in 2005 was looking at ways to restore it; whether the grounds are now open to the public was not checked. Look from Yagers Road; the Luray Hawksbill Greenway has a mapped parking area about 700 m south.',
  [DHR('069-5252','Redwell-Isabella Furnace Historic District'), NOM('https://www.dhr.virginia.gov/wp-content/uploads/2018/04/069-5252_RedwellIsabellaFurnaceHD_2005_NR.pdf','Redwell-Isabella Furnace Historic District'), ['History (Town of Luray)','https://www.townofluray.com/about-2/history']],
  conf='mixed', th=None, thn=None, brick='?'),

N('falling-creek-ironworks','Falling Creek Ironworks','Bensley','va','industry','traces',37.43861,-77.43861,'area','public','walk','','1619–1622',
  'The first ironworks in English North America, begun by the Virginia Company of London, which sent 150 men in 1619. The state register says a sample of iron was made in 1620; the park sign says the works were built in 1621 after the first crew died. On March 22, 1622 the Powhatan attack killed twenty-seven people here and the works were destroyed and never restarted. Archibald Cary later ran a forge and a grist mill on the creek, and the mill was rebuilt in the 1850s and ran until at least 1906. A 1999 geophysical survey found what is taken to be the furnace hearth, and in 2006 floods washed timbers of the works out of the creek bank.',
  'Nothing of the 1620s works stands: the site is under the ground and in the creek bank. A trail with interpretive signs leads through the park, past the stone foundations of the Cary mill on the north side of the creek. Nearby in Falling Creek Wayside Park is the stone bridge of 1826-1828 on the old Manchester and Petersburg Turnpike, which the sign says may be built of stone from the old blast furnace.',
  'Where iron was first smelted in English America, three years before an attack ended it.',
  'Falling Creek Ironworks Park, a Chesterfield County park at 6407 Jefferson Davis Highway (U.S. Route 1). The county runs guided tours on some dates through its Parks and Recreation calendar. A parking lot off Marina Drive, east of Route 1, is mapped inside the county\'s Falling Creek Linear Park. The park\'s own hours were not checked.',
  [W('Falling Creek Ironworks'), DHR('020-0063','Falling Creek Ironworks Archaeological Site'), ['History Happened Here: Falling Creek Ironworks (Experience Chesterfield)','https://experiencechesterfield.com/blog/history-happened-here-falling-creek-ironworks/'], ['Falling Creek Ironworks Park sign (HMdb)','https://www.hmdb.org/m.asp?m=101036']],
  conf='mixed', th=[37.43768,-77.43784], thn='Parking off Marina Drive in Falling Creek Linear Park (OpenStreetMap)', brick='no', bcol='none', hours='?'),

N('buffalo-forge-glasgow','Buffalo Forge','Glasgow','va','industry','standing',37.68667,-79.43639,'site','view','drive','','c. 1819–1868',
  'A forge plantation on Buffalo Creek that hammered pig iron into bar iron. William Weaver owned it from the 1820s until he died in 1863, and his nephew-in-law Daniel C. E. Brady and the Brady heirs ran it after him. From the 1830s to the end of the Civil War forty to a hundred enslaved people worked the forge and the farm each year, as many as 64 of them hired, and the records of their work survive. Iron making ended in the fall of 1868.',
  'The stone mansion called Mount Pleasant, built about 1819 and enlarged about 1830, with a two-story porch, stands on a terrace above the creek, with a stone kitchen, a springhouse and dairy, two stuccoed brick slave quarters of about 1858, a stone cabin, barns and the stone walls of the grist mill. The forge, the sawmill and the other works are now archaeological sites.',
  'Where enslaved forgemen made bar iron for William Weaver.',
  'A private home and farm on Forge Road near Glasgow: look only from the public road, and do not go onto the land. How much can be seen from the road was not checked.',
  [W('Buffalo Forge'), DHR('081-0003','Buffalo Forge'), NOM('https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/081-0003_Buffalo_Forge_2004_Final_Nomination.pdf','Buffalo Forge')],
  conf=None, th=None, thn=None, brick='?'),
]

PIN_NOTES={
 'callie-furnace-glen-wilton':'OpenStreetMap ruin point, on a clearing in the woods with a mound on the LiDAR; the 1974 form\'s grid reference falls about 200 m north.',
 'catawba-furnace-botetourt':'The grid reference in the 1999 nomination form, converted.',
 'clifton-furnace-rainbow-gap':'The Register list coordinate, which falls on the railway at the foot of the wooded bank; the stack cannot be seen under the trees on the aerial, so the pin marks the area only.',
 'longdale-furnace-village':'The Register list coordinate for the district.',
 'mount-torry-furnace-sherando':'The grid reference in the 1996 nomination form, converted; it falls on the edge of Route 664, beside which the stack stands.',
 'glenwood-furnace-natural-bridge':'OpenStreetMap ruin point; the 1999 form\'s grid reference falls about 150 m west.',
 'van-buren-furnace-shenandoah':'OpenStreetMap ruin point, on a mound with a ramp behind it on the LiDAR; the 1999 form\'s grid reference falls within 160 m.',
 'raven-cliff-furnace-wythe':'The middle of the three boundary points in the 1996 nomination form, converted; the stack does not show under the trees on the aerial or the LiDAR, so the pin marks the area.',
 'isabella-furnace-office-luray':'The grid reference in the 2005 nomination form, converted.',
 'falling-creek-ironworks':'The Wikipedia coordinate, on Route 1 by the park\'s street address (6407 Jefferson Davis Highway); the buried works cannot be seen, so the pin marks the area.',
 'buffalo-forge-glasgow':'The Wikipedia coordinate.',
}
