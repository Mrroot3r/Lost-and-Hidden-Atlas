# December 1, 2026: West Virginia, a second scatter (the state had 95 places). Ground claimed with tools/choose.py --thinnest (wv).
# Places in Berkeley, Monongalia, Jackson, Greenbrier and Braxton counties, taken from the National Register lists the Atlas
# did not yet have in those counties.
# Sources read in this session: the National Register records and nomination forms (tools/form.py); Wikipedia articles
# (tools/wiki_raw.py); with tools/page.py the pages of the Old Stone House gift shop and Cedar Lakes. Interiors were not
# visited by any source opened unless an entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'wv_rkta','label':'West Virginia: a second scatter, Berkeley to Braxton','added':'2026-12-01 04:31'}

def NR(n): return ['National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('snodgrass-tavern-hedgesville','Snodgrass Tavern','Hedgesville','wv','hotel','standing',39.55694,-78.01667,'site','view','drive','','1742–1847',
  'A log and stone house built in stages from about 1742, one of the oldest buildings still standing in West Virginia. Accounts say it served as a tavern by the early 1750s and was one until 1847, when the property was sold as a private house. George Washington stopped here, noted in his diary on September 5, 1784, and Henry Clay visited in July 1827. Who built the first sections is uncertain: one source says Lord Fairfax granted the land to William Snodgrass in 1732, others say John Ford began it and sold to the Rawlings family, who sold to Robert Snodgrass in 1779.',
  'An old log house with later stone and additions on a farm of about 205 acres, which also holds outbuildings and a slave cemetery (Wikipedia, from the 2006 Register boundary increase). Interior not checked.',
  'A tavern from before the French and Indian War, still standing.',
  'Private property on WV 9 west of Hedgesville and no longer a tavern; look from the public road only. A web search of the Washington Heritage Trail listing said the same; no visiting hours were found.',
  [W('Snodgrass Tavern'),NR('73001896')],
  brick='?',arch='William Snodgrass',archw='National Register record (architect field)'),

N('adam-stephen-house-martinsburg','General Adam Stephen House','Martinsburg','wv','landmark','standing',39.45444,-77.96083,'site','open','drive','','1772–1789',
  'The stone house of Adam Stephen (about 1718 to 1791), the Virginia officer who founded Martinsburg, built between 1772 and 1789. It fell into near-ruin and was restored in the 1960s by the General Adam Stephen Memorial Association, which opens it as a house museum. The railroad now runs close by, and a brick two-storey "Triple Brick House" of about 1875 stands on the same lot.',
  'A 2 1/2-storey house of shaped limestone on a stone ledge, with a stone and a log outbuilding (Wikipedia). It was built over a natural cave: a local cavers\' group has been digging it out since 2002 and shows the dig on open-house days (Wikipedia). Interior contents not checked.',
  'A general\'s stone house built over a cave.',
  'Run by the General Adam Stephen Memorial Association at 309 East John Street. Search listings disagree on hours and no page of the association could be opened, so hours are not checked: call 304-267-4434 (a museum directory\'s number) before going.',
  [W('Adam Stephen House'),NR('70000650')],
  brick='?',hours='?'),

N('van-metre-ford-stone-bridge-martinsburg','Van Metre Ford Stone Bridge','Martinsburg','wv','landmark','standing',39.445,-77.92778,'site','view','walk','','1832',
  'A three-arch limestone bridge over Opequon Creek, built in 1832 by Pennsylvania builder Silas Harry on the Warm Springs Road between Alexandria and Bath. It is 132 feet long with a centre span of 32 feet. A marker says the county court set up a commission and that it cost about $3,700. A modern two-lane bridge replaced it in 2016, and the old one now carries only walkers.',
  'Ashlar limestone arches, seen best from the path that runs down to the creek (Wikipedia photo captions). Parking is on a closed-off stretch of old road (Wikipedia captions).',
  'A stone bridge from 1832 that traffic has left to walkers.',
  'The old bridge is a footbridge beside County Route 36. Who owns the ground was not checked; the parking spot is a defunct road section named in Wikipedia\'s captions.',
  [W('Van Metre Ford Stone Bridge'),NR('77001373')],
  brick='no',bcol='none',arch='Silas Harry',archw='National Register record (architect field)'),

N('mount-zion-baptist-church-martinsburg','Mount Zion Baptist Church','Martinsburg','wv','worship','standing',39.38861,-77.92361,'area','view','drive','','1836–1838',
  'A stone church on Opequon Lane built in 1836 to 1838, its stonework described in the Register nomination as unequalled in Berkeley County. In 1980, when it was listed, it was used only about once a year.',
  'A stone church with fine masonry (Wikipedia, quoting the nomination). Interior not checked.',
  'Stonework the Register calls unequalled in the county.',
  'Church property; look from Opequon Lane. Whether it is open or holds services now was not checked.',
  [W('Mount Zion Baptist Church (Martinsburg, West Virginia)'),NR('80004422')],
  brick='no',bcol='none'),

N('parks-gap-bridge-tomahawk','Park\'s Gap Bridge','Tomahawk','wv','landmark','standing',39.51294,-78.03627,'site','view','drive','','1892',
  'A 93-foot wooden Howe-truss pony bridge of 1892 over Back Creek at Tomahawk, built by the Vulcan Road Machine Company (Register record), on stone abutments with steel parts.',
  'A simple one-span truss on stone abutments, 12 feet wide (Wikipedia). Whether it still carries cars was not checked.',
  'An 1892 Howe truss over Back Creek.',
  'On a public road (Route 6 in the Register record) over Back Creek; look from the road. Not checked whether the bridge is open to traffic or whether there is a place to stop.',
  [W('Park\'s Gap Bridge'),NR('94001299')],
  brick='no',bcol='none',arch='Vulcan Road Machine Company',archw='National Register record (architect field)'),

N('dam-4-power-plant-potomac','Dam No. 4 and its rope-drive power plant','Shepherdstown','wv','industry','standing',39.495,-77.82611,'area','view','drive','','1832–1910',
  'A dam on the Potomac built for the Chesapeake and Ohio Canal (contract June 1832, finished June 1835), with a limestone power plant on the West Virginia bank. The canal boats entered the river above the dam and went on through about three miles of slack water, called the Big Slackwater. The plant, built by the Martinsburg Electric Company, is probably the last commercially operated rope-driven hydroelectric plant in the United States; the Register nomination describes horizontal turbines and rope drives, and a power company owner in the 1970s. FirstEnergy sold it in 2013.',
  'A limestone building built into a hillside, so the main floor is the top floor, five bays long with a gable roof. The Register form describes a forebay cut into 50-foot limestone cliffs and a sheave pit with a ten-foot sheave wheel (nomination form, whose scan is poorly legible).',
  'A rope-driven power plant still making electricity.',
  'A working power station owned by a power company, not open to visitors. The dam is within the C&O Canal National Historical Park according to Wikipedia; how to see it from the park was not checked.',
  [W('Power Plant and Dam No. 4'),NR('80004437')],
  brick='no',bcol='none'),

N('dents-run-covered-bridge-laurel-point','Dents Run Covered Bridge','Laurel Point','wv','landmark','standing',39.62389,-80.04,'site','view','drive','','1889',
  'A 40-foot king-post covered bridge of 1889 over Dents Run. By 1981 it was one of only 17 covered bridges left in West Virginia. The Register record names W. A. Loar and Joseph and William Mercer.',
  'A short covered wooden bridge, 12 feet 10 inches wide (Wikipedia). The 1981 nomination lists it as in service and owned by the state highways department; its present use was not checked.',
  'One of 17 covered bridges left in the state in 1981.',
  'A public road bridge on a county road at Dents Run, owned by the West Virginia Department of Highways in the nomination; look from the road. Parking not checked.',
  [W('Dents Run Covered Bridge'),NR('81000604')],
  brick='no',bcol='none',arch='W. A. Loar; Joseph Mercer; William Mercer',archw='National Register record (architects field)'),

N('kerns-fort-morgantown','Kern\'s Fort (Michael Kern\'s Cabin)','Morgantown','wv','landmark','standing',39.62528,-79.94972,'site','view','walk','','1772',
  'A one-storey chestnut log house of 1772 that Michael Kern, perhaps the first permanent settler of what is now Morgantown, built. When Lord Dunmore\'s War began in 1774 he put a stockade round it. Clapboards cover the logs and a frame addition of the 19th century is attached at the rear.',
  'A small clapboarded log house on a rubble sandstone foundation (Register form and Wikipedia). It stands in the Greenmont Historic District. Interior not checked.',
  'Morgantown\'s first settler\'s cabin, once stockaded.',
  'A private house at 305 Dewey Street in a residential street; look from the public sidewalk only.',
  [W('Kern\'s Fort'),NR('93000225')],
  brick='no',bcol='none',arch='Michael Kern',archw='National Register record (architect field)'),

N('easton-roller-mill-morgantown','Easton Roller Mill','Morgantown','wv','industry','standing',39.65019,-79.91233,'site','open','drive','','1864–1910',
  'A grist and saw mill begun in 1864 and finished in 1867 by Henry Koontz, which passed through four owners before Isaac Morris bought it in 1894 and added roller mills for fine white flour, keeping the burr stones for cornmeal. William Ley ran it round the clock from 1910 to 1930. It was willed to the Monongalia Historical Society in 1978, which restores it.',
  'A timber-frame mill of three and a half storeys with an 1875 Lane and Bodley 40-horsepower steam engine, which is run on compressed air for demonstrations (Wikipedia). It has been recorded by the Historic American Engineering Record.',
  'A steam engine of 1875 still turns over for visitors.',
  'Owned by the Monongalia Historical Society and shown on open days. A web search found state announcements of tours on the last Sunday of summer months (2 to 5 p.m. in 2018), but the society\'s own page could not be opened, so current days are not checked. Telephone 304-594-2290 appeared in that announcement.',
  [W('Easton Roller Mill'),NR('78002806')],
  brick='?',hours='?',builder='Henry Koontz',archw='Wikipedia, from the nomination: original builder Henry Koontz'),

N('old-stone-house-morgantown','Old Stone House','Morgantown','wv','landmark','standing',39.63028,-79.95722,'site','open','walk','','about 1796',
  'A two-storey stone house of about 1796, the home of potter John W. Thompson, who made red ware and stoneware from clay found in its basement. It is one of the oldest surviving pioneer buildings in Monongalia County. Since 1935 it has housed the gift shop of the Service League of Morgantown.',
  'A small stone house, 26 feet 8 inches by 20 feet 8 inches, with an early-1900s timber-framed addition (Wikipedia). It stands in the Downtown Morgantown Historic District. The gift shop is in the house.',
  'A potter\'s stone house, now a gift shop.',
  'Downtown at 313 Chestnut Street; street parking not checked. Open as the Old Stone House Gift Shop (oldstonehousewv.org).',
  [W('Old Stone House (Morgantown, West Virginia)'),['Old Stone House Gift Shop','https://www.oldstonehousewv.org'],NR('72001290')],
  brick='no',bcol='none',hours='Tue to Sat 11 a.m. to 3 p.m., year round (shop\'s site)'),

N('staats-mill-covered-bridge-cedar-lakes','Staats Mill Covered Bridge','Ripley','wv','landmark','standing',38.79472,-81.68694,'site','ask','walk','','1887',
  'A covered bridge of 1887, nearly 100 feet long, built to the Long truss design (X-braced panels, 11 of them) next to Enoch Staats\' water mill and store; the Jackson County Court paid $1,788.35 for it. In 1983 it was moved about three miles to the FFA-FHA State Camp at Cedar Lakes and rebuilt across a pond, with help from West Virginia University\'s Emory Kemp.',
  'A long wooden covered bridge in excellent condition, open to walkers only (Wikipedia). It now stands on the grounds of Cedar Lakes, which says on its own site that the bridge is a place for photographs and weddings.',
  'A covered bridge moved three miles to a pond.',
  'On the grounds of Cedar Lakes, a conference and camp centre. Whether visitors may walk in without a booking was not checked: ask at Cedar Lakes first.',
  [W('Staats Mill Covered Bridge'),['Cedar Lakes','https://www.cedarlakes.com'],NR('79002582')],
  brick='no',bcol='none',arch='H. T. Hartley',archw='National Register record (architect field)'),

N('tuckwiller-tavern-lewisburg','Tuckwiller Tavern','Lewisburg','wv','hotel','standing',37.8225,-80.47917,'site','view','drive','','1826–1828',
  'A large two-storey brick tavern built between 1826 and 1828 in an early, plain Greek Revival style, with a portico on four big white wooden columns and a brick smokehouse. Union General David Hunter used it as headquarters and barracks in 1864. It is thought to have been built by local brickmasons John W. Dunn and David K. Spotts.',
  'Brick over a fieldstone foundation, with a one-storey ell and the columned portico (Wikipedia). It was later the Valley View Stock Farm and the Wilson farm. Interior not checked.',
  'A Greek Revival tavern that housed a Union general.',
  'On U.S. 60 about two miles northwest of Lewisburg, a farm property; its owner and whether it can be visited were not checked, so look from the road.',
  [W('Tuckwiller Tavern'),NR('75001891')],
  brick='yes',builder='John W. Dunn; David K. Spotts',archw='National Register record (names Dunn and Spotts); Wikipedia: local brickmasons and contractors'),

N('sam-black-church-smoot','Sam Black Church','Smoot','wv','worship','standing',37.89861,-80.63056,'site','view','drive','','1902',
  'A small white Carpenter Gothic church built in 1902 and named for the Rev. Sam Black, a circuit-riding Southern Methodist preacher who died in 1899. It stands beside the Midland Trail (U.S. 60) at the Interstate 64 interchange, and the congregation is Sam Black United Methodist.',
  'A one-storey frame church with a gable roof and a square open bell tower with a hipped roof (Wikipedia). Interior not checked.',
  'A circuit rider\'s memorial church by the Midland Trail.',
  'An active church beside U.S. 60; look from the road. Service times and whether the building is open were not checked.',
  [W('Sam Black Church'),NR('99000288')],
  brick='no',bcol='none'),

N('gassaway-depot-gassaway','Gassaway Depot (Coal and Coke Railway)','Gassaway','wv','rail','standing',38.67111,-80.77667,'site','view','walk','','1914–1988',
  'A two-storey Romanesque Revival depot built in 1914 by the Coal and Coke Railway and later taken over by the Baltimore and Ohio. Passenger trains stopped in 1953; the building then served as a maintenance shop until 1988.',
  'Brick and sandstone walls on a cut blue sandstone foundation, 78 by 35 feet, with two projecting pavilions and a hipped roof of red ceramic "French" tile (Wikipedia; Register form). Present use and interior not checked.',
  'A Romanesque depot on a coal-country short line.',
  'In town between 4th and 5th Streets; look from the street. Whether it is open or used today was not checked.',
  [W('Gassaway station'),NR('94000215')],
  brick='yes',bcol='red'),
]

PIN_NOTES={
'snodgrass-tavern-hedgesville':'Register list coordinate (39.55694, -78.01667); aerial look recorded below.',
'adam-stephen-house-martinsburg':'Wikipedia and Register coordinate.',
'van-metre-ford-stone-bridge-martinsburg':'Wikipedia and Register coordinate.',
'mount-zion-baptist-church-martinsburg':'Wikipedia and Register coordinate; the church itself could not be told apart under the trees on the aerial, so it marks the area.',
'parks-gap-bridge-tomahawk':'Moved about 50 m north from the Wikipedia coordinate onto the bridge seen on the aerial.',
'dam-4-power-plant-potomac':'Wikipedia coordinate; on the aerial it falls on the dam and its pool, so it marks the general spot, not the power house.',
'dents-run-covered-bridge-laurel-point':'Wikipedia and Register coordinate.',
'kerns-fort-morgantown':'Register coordinate.',
'easton-roller-mill-morgantown':'Register coordinate.',
'old-stone-house-morgantown':'Wikipedia coordinate.',
'staats-mill-covered-bridge-cedar-lakes':'Wikipedia coordinate for the bridge in its rebuilt place at Cedar Lakes; the Register coordinate is the old site on Tug Fork.',
'tuckwiller-tavern-lewisburg':'Wikipedia and Register coordinate.',
'sam-black-church-smoot':'Wikipedia coordinate.',
'gassaway-depot-gassaway':'Wikipedia coordinate.',
}
