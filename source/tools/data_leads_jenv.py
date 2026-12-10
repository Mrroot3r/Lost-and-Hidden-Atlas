# December 10, 2026: places finished from the leads queue (tools/leadq.py, sixteen leads handed out to a scheduled session).
# Every fact below comes from a page opened in this session: Wikipedia read as raw text, National Register records and forms
# (npgallery), state and city pages, and the local histories and news reports named in each entry's links.
# Leads that came from videos were tips only: the narrator's words are not used.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
ST='On a city street: look from the pavement. Street parking only; no lot was looked for.'

BATCH={'key':'leads_jenv','label':'Leads finished: Memphis, Bulltown, Spring City, Milwaukee, Bridgeport, Philadelphia','added':'2026-12-10 03:52'}

PLACES=[
N('hunt-phelan-house-memphis','Hunt-Phelan House','Memphis','tn','landmark','standing',35.13778,-90.04393,'exact','view','drive','','c.1830–1855',
  'A two-storey Federal house built about 1830 for George H. Wyatt (the Register form spells him Whyett) at 533 Beale Street, enlarged in 1855 with a rear kitchen wing and a large front portico. In the Civil War it served as headquarters for generals of both sides; Memphis Heritage repeats the claim that Grant planned the Vicksburg campaign in its library, and says it was a hospital in 1864. The Hunt and Phelan families held it for six generations, until Bill Day, who inherited it in 1993, restored it and opened it as a museum with Elvis Presley Enterprises in 1995. That did not pay; the contents were auctioned in 2000, and the house became a bed and breakfast, then an events venue, and was for sale in 2019.',
  'A square two-storey house of reddish-pink brick with stone lintels, and a big front portico of four fluted columns with cast-iron caps and bases, from the 1855 enlargement (Register form, 1971). Cast-iron oval vents are set in the cornice and the foundations. What the house is used for now, and whether it ever opens, was not checked: interior not checked.',
  '',
  'Privately owned; Memphis Heritage said it was for sale in 2019, and Downtown Memphis lists a 2005 inn and events project on the property. Look from Beale Street. '+ST,
  [W('Hunt-Phelan House'),L('Memphis Heritage: Hunt-Phelan House','https://www.memphisheritage.org/hunt-phelan-house/'),
   NR('71000834','Hunt-Phelan Home'),L('Downtown Memphis Commission: Hunt-Phelan Inn','https://downtownmemphis.com/projects/hunt-phelan-inn')],
  brick='yes',bcol='red'),

N('bulltown-historic-area','Bulltown Historic Area (battle site and Cunningham farm)','Burnsville Lake, near Napier','wv','fort','traces',38.79278,-80.56111,'site','public','walk','','1830s–1863',
  'At Bulltown the Weston and Gauley Bridge Turnpike crossed the Little Kanawha River by a covered bridge. On October 13, 1863 Confederate troops under William L. "Mudwall" Jackson attacked the Union post on the knoll above it and failed. The Army Corps of Engineers bought the ground when it built Burnsville Lake, and runs it as the Bulltown Historic Area, with the Union trenches, the graves of seven unknown Confederate soldiers, sections of the old turnpike and the Cunningham farm, a log house of the 1830s sided with clapboards, with its food cellar and granary. Excavations in the 1970s turned up remains of structures at the fort site.',
  'The Union trenches on the knoll, the Confederate graves, stretches of the turnpike, and the two-storey Cunningham house with its outbuildings, which the American Battlefield Trust calls the centre of the historic village. The Corps lists a museum (the interpretive centre) and guided tours of the battlefield; its lake brochure says special programmes and tours run in the summer and groups can arrange tours.',
  '',
  'Army Corps of Engineers land at Burnsville Lake, reached from Interstate 79 exit 67 (the Corps\' lake page); next to Bulltown Campground. Interpretive centre telephone (304) 452-8170, from the Corps\' page; its days and hours were not found on any page read. Mapped parking on the Gauley Turnpike road below the knoll.',
  [W('Union Civil War Fortification'),W('Cunningham House and Outbuildings'),
   L('American Battlefield Trust: Bulltown Historic Area','https://www.battlefields.org/visit/heritage-sites/bulltown-historic-area'),
   L('Corps of Engineers: Burnsville Lake','https://corpslakes.erdc.dren.mil/visitors/projects.cfm?Id=H102270'),
   L('Burnsville Lake brochure (Corps of Engineers)','https://diyoutdoors.wvu.edu/files/d/8f7fa352-b26f-4df7-b307-4bfc4700e94d/burnsvillelakebrochure.pdf')],
  th=[38.78737,-80.56811],thn='Parking on the Gauley Turnpike road, Bulltown',hours='?',brick='?'),

N('crawforth-farmstead-spring-city','Charles Crawforth Farmstead','Spring City','ut','landmark','standing',39.45451,-111.51260,'site','view','drive','','1884',
  'Charles Crawforth, a Mormon convert from Yorkshire, built a two-storey stone house here in 1884, about two miles south of Spring City, with a stone carriage house, a granary and root cellar, and a log barn. Its Register form calls it architecturally important and unusual: Sanpete Valley settlers nearly always lived inside the farm villages, and an isolated farmstead like this one breaks that pattern. The form of 1978 found it privately owned, unoccupied and deteriorated; its condition today was not checked.',
  'The house is of evenly coursed oolite limestone with raised joints, a rear T wing of a softer limestone, small brick chimneys at the gable ends, a transom over the front door and pedimented window heads (Register form). The four windows above three on the front are the oddity the form points out. Interior not checked.',
  '',
  'Private. Wikipedia places the house on the south side of Crawford Road about 300 yards west of Pigeon Hollow Road; look from Crawford Road and do not go up the lane. Whether the buildings still stand as the form describes was not checked: the aerial shows buildings among trees at the spot.',
  [W('Charles Crawforth Farmstead'),NR('80003956','Crawforth, Charles, Farmstead'),
   L('JacobBarlow.com: Charles Crawforth Farmstead (text of the Register form)','https://jacobbarlow.com/?p=129075')],
  conf='mixed',brick='?'),

N('johnston-hall-marquette','Johnston Hall, Marquette University','Milwaukee','wi','civic','standing',43.03829,-87.92676,'exact','view','walk','','1906–1907',
  'Marquette College began in 1881 in one building at Tenth and State Streets, since razed. Crowding there led it to build this hall beside Gesu Church on Wisconsin Avenue, to plans by the Milwaukee architect Charles D. Crane, and the college moved in in 1907, the year it became Marquette University. The baker Robert A. Johnston paid for it and made up the shortfall, and it bears his name: the Register form gives his first gift as $20,000 and the whole cost as $110,000, while Wikipedia gives the gift as $100,000. The form says it was the first building in Milwaukee to use reinforced concrete so widely, for the structure and as the finish inside. It now houses the College of Communication.',
  'A four-storey building of mottled grey brick with Bedford stone trim, Gothic arches and finials over the two doors and a crocketed gable on top (Register form). Inside, the form says, the concrete walls were left bare, with marble wainscoting in the vestibule and on some stairs. Interior not checked.',
  '',
  'A working university building at 1121 West Wisconsin Avenue, next to Gesu Church: look from the street. '+ST,
  [W('Johnston Hall (Milwaukee, Wisconsin)'),NR('86000118','Johnston Hall'),
   L('Marquette University campus map: Johnston Hall','https://www.marquette.edu/campus-map/location.php?id=Johnston+Hall')],
  brick='no',arch='Charles D. Crane',builder='Jas. Quinn',
  archw='Register form 86000118: architect Charles D. Crane; builder Jas. Quinn (1906); mason Ernest & Winter'),

N('columbia-graphophone-factory-bridgeport','Columbia (American Graphophone) factory, now Cherry Street Lofts','Bridgeport','ctsw','industry','standing',41.16763,-73.20908,'site','view','drive','','late 1800s–',
  'For generations the factory buildings on the block of Howard Avenue, Cherry Street and Hancock Avenue, beside Interstate 95, were home to the American Graphophone Company and its successor Columbia Records, which made records and record players there (Connecticut Post, 2015). Arcadia\'s Bridgeport postcard history places the first Columbia Phonograph factory at the northeast corner of Hancock Avenue and Cherry Street and says it still stands, without its tower and some dormers, and that the company moved to Barnum and Ridgefield Avenues in 1919. From 2016 the complex was turned into the Cherry Street Lofts: the first phase gave 157 apartments and a home for Great Oaks Charter School; later phases were to convert the oldest buildings on Hancock Avenue and raze two, one badly damaged by fires (state economic development department).',
  'The six-storey building on Howard Avenue and Cherry Street, now apartments, and the charter school across the courtyard. Which of the Hancock Avenue buildings still stand after the later phases was not confirmed, and the old tower is gone. Interior not checked.',
  '',
  'Private apartments and a school at 375 Howard Avenue: look from the street, and keep cameras off the school in school hours. '+ST,
  [L('Connecticut Post: Bridgeport factory conversion awaits final approvals','https://www.ctpost.com/news/article/Bridgeport-factory-conversion-awaits-final-6249481.php'),
   L('Connecticut DECD: Cherry Street Lofts, Bridgeport','https://portal.ct.gov/decd/content/community-development/05_sucess_stories/cherry-street-lofts---bridgeport'),
   L('Arcadia (Field Trip): Old Columbia Phonograph Company Factory Building','http://www.fieldtripper.com/c/qxnE4yzRYsE/'),
   L('CT Mirror: former factory goes from blighted property to model of revitalization (2019)','https://ctmirror.org/2019/06/11/former-factory-in-bridgeport-goes-from-blighted-property-to-model-of-revitalization/')],
  conf='mixed',brick='?'),

N('simpson-house-philadelphia','Simpson House (Methodist Episcopal Home for the Aged), Olde Main','Philadelphia (West Fairmount Park)','pae','inst','standing',39.99641,-75.21636,'site','ask','drive','','1899–',
  'Women of the Ladies United Aid Society of the Methodist Episcopal Church in Philadelphia founded the Methodist Episcopal Home for the Aged in 1865, urged on by Bishop Matthew Simpson and his wife; it began in a rented house and later moved to the edge of the city. Its Olde Main building, English Gothic and built of granite from Port Deposit, Maryland, was dedicated in 1899. The home took the name Simpson House in 1972 and the Methodists count it a Heritage Landmark. Its nonprofit owner agreed in 2026 to sell it to an affiliate of Tryko Partners, after years of losses (Philadelphia Inquirer).',
  'The granite Gothic main building at Belmont Avenue, Monument Road and Edgely Drive, and on the grounds a statue of Bishop Matthew Simpson by Clark Mills (the Methodist archives\' landmark page). Interior not checked.',
  '',
  'A working retirement and nursing home, 2101 Belmont Avenue. The Methodist archives\' page says to arrange a visit through Simpson House\'s contact form or by telephone (215-878-3600); otherwise look from the street. It was being sold in 2026, so visits may have changed. Street parking was not checked.',
  [L('General Commission on Archives and History: Simpson House "Olde Main Building"','https://gcah.org/landmarks/simpson-house-olde-main-building/'),
   L('Philadelphia Inquirer: Simpson House is being sold to Tryko Partners (2026)','https://www.inquirer.com/health/simpson-house-philadelphia-sale-tryko-nursing-home-20260424.html')],
  brick='no'),
]

PIN_NOTES={
 'hunt-phelan-house-memphis':'Address lookup for 533 Beale Street; Wikipedia\'s point is 30 m away.',
 'bulltown-historic-area':'Wikipedia\'s point for the Cunningham house and the fortification (one point for both), on the wooded knoll by the park road; OpenStreetMap maps the Bulltown Historic Area park 70 m away. The parking point is a mapped lot on a paved loop off the Gauley Turnpike road.',
 'crawforth-farmstead-spring-city':'Read off the aerial: the buildings among trees on the south side of Crawford Road, west of Pigeon Hollow Road, where Wikipedia places the house; Wikipedia\'s own point is 60 m east.',
 'johnston-hall-marquette':'Address lookup for 1121 West Wisconsin Avenue; Wikipedia\'s point is 10 m away.',
 'columbia-graphophone-factory-bridgeport':'Address lookup for 375 Howard Avenue (the Cherry Street Lofts) fell in the street; moved 50 m west onto the long factory building on the aerial.',
 'simpson-house-philadelphia':'Address lookup for 2101 Belmont Avenue; it falls on the home\'s buildings at the Belmont Avenue and Monument Road corner, and which wing is Olde Main was not settled on the aerial.',
}
