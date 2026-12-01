# December 1, 2026: a fourth scatter of places across North Dakota (after nd_wrkp, nd_pmvk and earlier), claimed with
# tools/choose.py --thinnest (nd had 93 places). Sources opened: the National Register records and nomination forms
# (Park Service), Wikipedia (tools/wiki_raw.py) for the listings, and search results quoting the North Dakota tourism
# listing for the Regent museum. Hours and church services could not be read for any place here.
from data_b import N
from data_ma import W
BATCH={'key':'nd_vtqk','label':'North Dakota: a drugstore museum, churches, farms and a bridge','added':'2026-12-01 00:33'}

def NR(ref,label):
    return ['National Register: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

PLACES=[
N('westgaard-bridge-voltaire','Westgaard Bridge','Voltaire','nd','landmark','standing',48.11417,-100.80917,'site','view','drive','','1902',
  'An iron-and-steel Pratt pony truss bridge of 1902, about 97 feet long with an 18-foot roadway, built by the Fargo Bridge and Iron Company. The Register form says it is the oldest documented bridge in McHenry County built by that firm, which was the county\'s long-time bridge builder, and that at least fifty of its bridges survive in the state. It carries a gravel section-line road about six miles north and one mile east of Voltaire.',
  'A single five-panel truss, pin-connected, with a steel-stringer approach on the south. The form says its main parts keep their as-built look. It crosses the river on a quiet gravel road. The form names the stream the Sheyenne River, while Wikipedia calls it the Souris River; both are given because they disagree.',
  'The county\'s oldest documented bridge by its long-time builder, still on a gravel road.',
  'A county road bridge, so the public road is open; owner is the county (not checked in a source). Pull off the gravel road onto a wide spot; the bridge is on a section-line road with little traffic. Do not climb on the trusses.',
  [NR('97000180','Westgaard Bridge'),W('Westgaard Bridge')],brick='no',bcol='none',arch='Fargo Bridge and Iron Company',archw='National Register record (builder of the bridge)',conf='mixed',hours=''),
N('neuburg-congregational-church-mott','Neuburg Congregational Church','Mott','nd','worship','standing',46.58778,-102.15667,'site','view','drive','','1925',
  'A wooden church voted for by a group of German-Russian immigrants in 1925 and built that year, at the junction of two gravel roads in Hettinger County. The form says its 30-by-46-foot body is front-gabled, with a steeple over the vestibule and a five-sided chancel, and that electricity was put in when it was built. It came at the start of the Depression and the drought years on the prairie. The congregation had grown too big for an earlier church moved to the site, and nearby churches had closed.',
  'The windows are pointed, wood-framed and single-hung, five panes over four, with a half-round transom over the doors. A metal bell tower in the cemetery holds the original bell, which young people in the Christian Endeavor group raised the money to buy. The form lists the church as vacant. The inside was not checked.',
  'A German-Russian prairie church with its bell in the graveyard, vacant when listed.',
  'Church and cemetery sit on 6.4 acres at 83rd Avenue SW and 57th Street SW, about 12 miles from Mott. The Register form lists the church as not in use; no opening hours could be read. Park on the gravel roadside and look from outside; the cemetery is still a burial ground.',
  [NR('07000822','Neuburg Congregational Church'),W('Neuburg Congregational Church')],brick='no',bcol='none',conf='mixed',hours=''),
N('hill-drug-store-regent','Dr. S. W. Hill Drug Store (Hettinger County Historical Society Museum)','Regent','nd','civic','standing',46.42225,-102.55537,'site','open','walk','','1910',
  'A two-story false-front frame building of 1910 that was a drugstore, pharmacy and doctor\'s office in one. Dr. Hill began practice in Regent in 1911 and kept at it for about fifty years. The Register form says the building stayed unchanged for the last half-century before listing and is among the earliest wood-frame commercial buildings in the town. It now houses the Hettinger County Historical Society Museum.',
  'The shop keeps its marble-encased soda fountain with original nickel-plated brass fixtures, built-in drawers and glass-doored shelves, and two wrought-iron ice-cream tables and chairs. The doctor\'s rooms hold 1910-vintage medical equipment (a portable delivery table, washstand, sterilizer, examination chair and instruments). The living quarters are display space. This describes the building as the form saw it; what is on show now was not checked.',
  'A 1910 drugstore with its soda fountain and doctor\'s office, now a county museum.',
  'Run by the Hettinger County Historical Society as a museum; admission is listed as free on the state tourism page, which gives (701) 563-7213 and says to call ahead for hours. No days or times could be read, so call first. Park on Main Street.',
  [NR('80002916','Dr. S. W. Hill Drug Store'),['North Dakota Tourism: Hettinger County Historical Society Museum','https://www.ndtourism.com/regent/educational-attractions/hettinger-county-historical-society-museum']],brick='no',bcol='none',arch='Art Simon',archw='National Register record (architect field)',conf='mixed',hours='?'),
N('drayton-united-methodist-church','Drayton United Methodist Church','Drayton','nd','worship','standing',48.56333,-97.17694,'area','view','walk','','1905–1906',
  'A Romanesque Revival church built in 1905–06 in Drayton brick, designed by A. W. McCrea Jr., a New York City architect who came from Drayton. Wikipedia says it follows the Akron plan used by Protestant revival congregations, and that Scots-Irish Methodists from eastern Canada founded the church.',
  'The 1979 Register photographs show a gabled front with a steeple, a vestibule, an auditorium with stained-glass windows in the south wall and large retractable pine doors on the north wall. Whether it still holds services, and what is left inside, was not checked.',
  'A brick Akron-plan church by a hometown architect who made it in New York.',
  'On ND 44 in Drayton, Pembina County; no service times or opening hours could be read. Look from the street; park on the roadside.',
  [NR('79001773','Drayton United Methodist Church'),W('Drayton United Methodist Church')],brick='?',arch='A. W. McCrea Jr.',archw='National Register record and Wikipedia',conf='mixed',hours=''),
N('lucken-farm-portland','Lucken Farm','Portland','nd','landmark','standing',47.52583,-97.36917,'area','view','drive','','1880–1924',
  'A Red River Valley farmstead two miles north of Portland, built up by Halleck E. Lucken, son of Norwegian immigrants, who claimed land near the Goose River in 1878. The Register form says he was mainly a grain farmer who also tried pigs and chickens and who condemned the big "bonanza" farms as immoral; Wikipedia nevertheless files the farm under bonanza farms, so the two disagree. He died in 1924, his wife in 1935, and their daughter and son-in-law then lived there.',
  'The form describes a two-story clapboard house of 1888 on a stone foundation, with a mix of roof styles, enclosed porches (in the 1930s) and chimneys that once had corbelled brick caps. The oldest building is a granary of about 1880 that still holds its original International Harvester engine on a concrete platform; a chicken coop, storage sheds and a pig barn complete the group. Condition today was not checked.',
  'A farm built by a man who preached against bonanza farms, with its engine in the granary.',
  'Believed private farmland on a county road north of Portland (Register form: "N of Portland"; ownership not checked). Look from the public road only; no visits are offered on any page read.',
  [NR('86001049','Lucken Farm'),W('Lucken Farm')],brick='no',bcol='none',conf='mixed',hours=''),
N('gunlogson-farmstead-cavalier','Gunlogson Farmstead','Cavalier','nd','landmark','standing',48.77433,-97.73878,'area','public','walk','','1880–1887',
  'An Icelandic immigrant farm inside Icelandic State Park, homesteaded in 1880 by Eggert and Rannveig Gunnlaugson. The Register form lists a house, a barn, four related outbuildings and landscape features. The builders named are Eggert Gunnlaugson, Loa Gunnlogson and an itinerant builder who is not named. The family gave much of the land to the State of North Dakota in 1964 as a nature preserve, arboretum and pioneer heritage centre.',
  'The form describes shiplap-sided buildings and a barn on a cast-concrete-block foundation. It says the setting has been changed somewhat by the park\'s interpretive use. Which buildings can be entered, and when, was not checked.',
  'An Icelandic pioneer farm preserved inside a state park.',
  'Inside Icelandic State Park, run by North Dakota Parks and Recreation (park office 701-265-4561 and 13571 Highway 5, Cavalier, per the Register form). Park entry fees and hours were not read from the park\'s own page; check them before you go. Park in the state park\'s lots.',
  [NR('08000232','Gunlogson Farmstead Historic Site'),W('Gunlogson Farmstead Historic Site')],brick='no',bcol='none',conf='mixed',hours=''),
]
PIN_NOTES={
 'gunlogson-farmstead-cavalier':'The Register point, moved about 45 m to the small buildings seen on the aerial; the pin marks the area.',
 'westgaard-bridge-voltaire':'The Register point for the bridge on the section-line road.',
 'neuburg-congregational-church-mott':'The Register point at the church and cemetery.',
 'hill-drug-store-regent':'The Register point, on Main Street.',
 'drayton-united-methodist-church':'The Register point on ND 44; the pin marks the area, since the church could not be picked out on the aerial.',
 'lucken-farm-portland':'The Register point for the farmstead; the pin marks the area.',
}
