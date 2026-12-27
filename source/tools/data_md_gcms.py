#!/usr/bin/env python3
# Washington County, Maryland (Hagerstown, Sharpsburg, Keedysville, Williamsport, Hancock, Cascade), batch md_gcms, December 27, 2026.
# Sources: National Register forms, the National Park Service's pages for Antietam and the C&O Canal, the county's stone bridge
# brochure, the Historical Marker Database, the C&O Canal Trust, the Maryland Department of Natural Resources, Washington County's
# park pages, and the pages of the museums and the theatre. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def HM(n,t='Marker text, Historical Marker Database'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def REG(ref): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def NPS(p,t): return L(t,'https://www.nps.gov/'+p)
BRO=L('County brochure on the stone bridges (PDF)','https://www.visithagerstown.com/files/Bridges-Wash-Co-Brochuref.pdf')

BATCH={'key':'md_gcms','label':'Maryland: Washington County','added':'2026-12-27 03:14'}

PLACES=[
# ---- stone bridges
N('burnside-bridge-antietam',"Burnside's Bridge",'Sharpsburg','md','bridge','standing',39.45051,-77.73197,'exact','public','walk','','1836',
'A farm bridge over Antietam Creek, also called the Rohrbach or Lower Bridge, that became the most famous crossing of the Civil War. On '
'September 17, 1862 about 500 Georgians on the bluff held it for more than three hours against three Union assaults. The National Park '
'Service dates it to 1836 and gives the cost as $3,200; the county\'s brochure says 1834 and $2,300. It carried ordinary traffic until 1966.',
look='Three low arches of local limestone, about 125 feet long and 12 feet wide between the walls. A long section of wall fell in January '
'2014, and from 2015 it was rebuilt stone by stone, each stone scanned so that it could go back in its own place. The big sycamore beside the '
'bridge was already growing during the battle.',
hook='Five hundred men held this little farm bridge for three hours.',
accn='Antietam National Battlefield, tour stop with a parking lot above the creek. The grounds are open in daylight. No swimming, fishing or boat landing within 500 feet of the bridge.',
links=[W("Burnside's Bridge"),NPS('places/antietam-battlefield-burnside-bridge.htm','National Park Service: Burnside Bridge'),BRO],conf='mixed',
th=[39.44964,-77.73251],thn='Battlefield parking lot above the bridge',
builder='John Weaver',archw="The county's stone bridge brochure names John Weaver as the builder.",brick='no',bcol='none',stars='4'),

N('wilsons-bridge-conococheague',"Wilson's Bridge",'Hagerstown','md','bridge','standing',39.65787,-77.84796,'exact','public','walk','','1819',
'The oldest and longest stone bridge left in Washington County, built to carry the National Road over Conococheague Creek. It cost '
'$12,000, and the county went on to build about thirty more like it. US 40 passed it by in the 1930s, and the flood of Hurricane Agnes closed it to cars '
'in June 1972. A local mason, LeRoy Myers, later rebuilt it.',
look='Five arches of coursed limestone, 210 feet long, the largest in the middle, with pointed piers. A date tablet in the north wall names the '
'builder, Silas Harry. The first coping was wood, and the 1817 contract had it painted Spanish brown.',
hook='The bridge the county copied some thirty times.',
accn='Walk across it from Wilson Bridge Park on Stone Bridge Drive, off US 40 west of Hagerstown. The county has picnic tables, parking and a boat ramp there. No cars on the bridge.',
links=[REG('82002822'),HM(697),HM(698,'Second marker, with the story of the repair'),BRO],
builder='Silas Harry',archw='The National Register form: a date tablet in the north wall records the builder as Silas Harry.',brick='no',bcol='none',stars='3'),

N('hitt-bridge-keedysville','Hitt Bridge (the Upper Bridge)','Keedysville','md','bridge','standing',39.48787,-77.71377,'exact','public','drive','','1830',
"A high-backed stone bridge over Antietam Creek at the ford that Braddock's army used in 1755. Silas Harry built it for John Weaver at a cost of "
"$1,413.66, with money raised partly by the miller Samuel Hitt, whose mill stands down the road.",
look='Three arches, the middle one unusually tall, so that the road climbs to a hump and drops again.',
accn='A public road crosses it, Keedysville Road west of town. The marker is at the east end. Watch for cars if you walk onto it.',
links=[HM(3201),BRO],
builder='Silas Harry; John Weaver',archw='The marker: built by Silas Harry, as agent for John Weaver.',brick='no',bcol='none',stars='3'),

N('booths-mill-bridge-devils-backbone',"Booth's Mill Bridge and the Devil's Backbone dam",'Boonsboro','md','bridge','standing',39.53733,-77.7102,'exact','public','walk','','1833',
"A stone bridge, a milldam and a creek bent round a narrow ridge called the Devil's Backbone. Charles Wilson built the bridge in 1833 for $2,700 in place of a "
"wooden one. The dam above it is early nineteenth century masonry; it ran a mill until the 1890s, and an electric company bought the site in 1916. "
"The Reverend Bartholomew Booth kept a boys' school close by as early as 1776, and a marker says that sons of Benedict Arnold and Robert Morris were pupils.",
look='Three arches of local limestone about 100 feet long, still carrying MD 68. The dam is a short walk upstream in the county park, and a footbridge leads to an island and a trail up the ridge.',
accn="Devil's Backbone County Park, 18934 Lappans Road. Open from 9 a.m. to sunset, with a small lot; the season for cars runs May to October, and walking in is allowed all year. The bridge itself is a busy road.",
links=[L("Washington County: Devil's Backbone Park",'https://washco-md.net/?p=16054'),HM(145989),L('Marker and measurements, Waymarking','https://www.waymarking.com/waymarks/wm16F9C_Booths_Mill_Bridge_Boonsboro_MD'),BRO],
th=[39.53839,-77.71026],thn="Devil's Backbone Park lot",
builder='Charles Wilson',archw='The marker and the state highway history name Charles Wilson.',brick='no',bcol='none',stars='3'),

N('claggetts-mill-bridge-poffenberger',"Claggett's Mill Bridge and the millrace bridge",'Hagerstown','md','bridge','standing',39.59506,-77.71000,'exact','public','drive','','1840',
"Two stone bridges end to end on one country road. John Weaver built the long one over Antietam Creek in 1840 for $2,800. The small one beside it was put up in 1841 "
"to cross the race of Claggett's Mill, and nobody is sure who built it.",
look='The creek bridge is 173 feet long, with three arches of 34, 38 and 34 feet. The race bridge has one arch and is 53 feet long. The road kinks where the two meet.',
accn='Poffenberger Road, a narrow public road that crosses both. No parking lot was found, and the fields on either side are not public ground.',
links=[HM(5031),HM(5669,'Marker for the millrace bridge'),BRO],
builder='John Weaver',archw='The marker names John Weaver for the creek bridge and says that the builder of the race bridge is uncertain.',brick='no',bcol='none',stars='2'),

N('old-forge-bridge-antietam-creek','Old Forge Bridge','Hagerstown','md','bridge','standing',39.66616,-77.65066,'exact','public','drive','','1863',
"A stone bridge over the Antietam put up in the middle of the Civil War, by W. H. Eirely, for $2,800. The county's brochure says that Lee ordered it "
"destroyed on the retreat from Gettysburg and that his engineers talked him out of it. The Hughes brothers had a forge here, and two of its stone buildings stand on the cliff to the south.",
look='Three stone arches; the eastern one spans a path for cattle instead of water.',
accn='Old Forge Road crosses it northeast of Hagerstown. Narrow and in use, so watch for cars. The nearby buildings are private.',
links=[HM(6521),BRO],
builder='W. H. Eirely',archw='The marker names W. H. Eirely.',brick='no',bcol='none',stars='2'),

# ---- mills, canal, industry
N('hitts-mill-pry-mill-keedysville',"Hitt's Mill (Pry's Mill)",'Keedysville','md','mill','standing',39.48476,-77.71382,'exact','view','drive','','c.1820; rebuilt c.1850',
"A five-story grist mill on Little Antietam Creek. Samuel Hitt built the first one about 1820 and had the public road moved so that traffic would pass his door. Samuel Pry bought it with his brother in 1847 and "
"rebuilt it as it stands. It was one of the Union hospitals after the Battle of Antietam, was still among the county's top five mills in 1880, and stopped in 1926.",
look="Limestone from the older mill below and brick above, with big wooden lintels over the windows. Across the road stands the Hitt house, where General Mansfield ate supper the night before he was killed. "
"The Hitt Bridge is a few hundred yards west, and the smaller Pry's Mill Bridge of 1858, with cutwaters like the prow of a ship, is just east.",
accn='Private property. Look from Keedysville Road, where there are markers for the mill and the house.',
links=[HM(3202),HM(6777,'Marker for the Hitt-Cost house'),REG('79001147'),HM(2004,"Marker for Pry's Mill Bridge")],
brick='?',stars='2'),

N('trovinger-mill-hagerstown',"Trovinger Mill (Rohrer's Mill)",'Hagerstown','md','mill','standing',39.65252,-77.66503,'exact','view','drive','','1771',
"A fieldstone flour mill on Antietam Creek, built for Jacob Rohrer before the Revolution. At least ten mills worked along the creek in 1794, and few are left. The National Register form found much of the 1771 woodwork and "
"milling machinery still inside. A mill survey in 2005 called it stabilized but slowly deteriorating.",
look='Rough stone, five bays long, with the millrace running through an arch beneath it. High in the gable that faces the road is a date stone with 1771 and the initials J. R.',
hook='A mill older than the country, with its date in the gable.',
accn='Private. Look from Trovinger Mill Road, which bends sharply beside it; do not stop in the bend.',
links=[REG('75000925'),L('Mill record, Mill Pictures','https://millpictures.com/mills.php?millid=968')],
stone='1771 J. R.',stonew='The National Register form: a date stone in the peak of the east gable marked 1771 with the initials J. R.',brick='no',bcol='none',stars='3'),

N('conococheague-aqueduct-williamsport','Conococheague Aqueduct','Williamsport','md','canal','standing',39.60137,-77.82799,'exact','public','walk','','1833–1835; restored 2019',
"A stone bridge that carried canal boats over a creek, the fifth of eleven on the Chesapeake and Ohio Canal. Confederates damaged it in 1863. In April 1920 a boat broke through the upstream wall and dropped into the creek, and the "
"floods of 1924 ended the canal. After two years of work the Park Service filled it with water again in 2019, and it is the only aqueduct on the canal that boats can use.",
look='Three arches of 60 feet, 196 feet between the ends, with the towpath along one side and the water in the trough beside it. The upstream wall is new, where the boat went through.',
hook='In 1920 a canal boat burst through its wall and fell in the creek.',
accn='A short walk along the towpath from the Cushwa Basin lot in Williamsport. Part of the C&O Canal National Historical Park and open all year.',
links=[NPS('places/conococheague-aqueduct.htm','National Park Service: Conococheague Aqueduct')],
th=[39.60089,-77.82659],thn='Cushwa Basin parking lot',brick='no',bcol='none',stars='4'),

N('williamsport-railroad-lift-bridge','Railroad Lift Bridge and Bollman Bridge','Williamsport','md','rail','standing',39.59959,-77.82667,'exact','public','walk','','1923; 1879',
"A bridge that worked like an elevator. The Western Maryland Railway built it in 1923 to take coal to the power plant, and it hoisted the tracks so that canal boats could pass. The canal closed the next year, so it had hardly any boats to lift for. "
"The Park Service raised it again in 2016 for its tour boats. A few steps south, Salisbury Street crosses on an iron truss of 1879 by Wendell Bollman, the only one of his left on the canal.",
look='A short railroad span held up in the air over the canal, with a wooden stair down to the towpath. Along the basin are the Cushwa warehouse, an 1896 trolley power station and, south along the towpath, Lock 44 with its lockhouse.',
hook='Built to lift a railroad out of the way of canal boats, one year before the last boat.',
accn='On the towpath in the C&O Canal National Historical Park, a short walk from the Cushwa Basin lot. The aqueduct is the other way.',
links=[NPS('choh/learn/historyculture/williamsport-canal-walking-tour.htm','National Park Service: Williamsport walking tour')],
th=[39.60089,-77.82659],thn='Cushwa Basin parking lot',
builder='Western Maryland Railway',archw='The National Park Service walking tour: built by the Western Maryland Railway.',
brick='?',stars='3'),

N('springfield-barn-williamsport','Springfield Barn','Williamsport','md','barn','standing',39.59845,-77.81469,'exact','open','walk','','1700s; enlarged in the 1800s',
"One of the largest barns in Maryland. It belonged to the farm of Otho Holland Williams, the Revolutionary general who founded Williamsport. The first four bays are more than 200 years old. The town dates them to about 1755, but the farm's Register form says that "
"Williams was born in 1749 and patented the land by 1788, so the early date is unsettled. George Washington dined at the farm on October 20, 1790, while looking at Williamsport as a site for the capital.",
look='Eight bays of heavy timber frame, 56 feet by almost 166, with two brick granaries, nine ventilators on the ridge and trim of the 1880s.',
hook='A barn more than half a football field long.',
accn='12 Springfield Lane, owned by the town since 1987. It houses the Williamsport town museum.',
links=[L('Town of Williamsport: Springfield Farm','https://williamsportmd.gov/visitors/springfield-farm/'),HM(131805),HM(3909,'Marker for the farm'),REG('74000977')],conf='mixed',
brick='?',hours='Sun 1 to 4; Tue and Thu 9 to 3',stars='3'),

N('round-top-cement-mill-hancock','Round Top Cement Mill','Hancock','md','industry','ruins',39.67731,-78.2267,'site','public','walk','','1838–1909',
"Canal diggers found natural cement rock here in 1837, and George Shafer had a mill going the next year. At its peak it had about 100 workers and turned out more than 2,000 barrels a week. Its cement went into the "
"Washington Monument, the Capitol and the Cabin John Bridge. It burned three times. One marker says that the fire of 1903 finished it; another marker and the canal's trust say 1909.",
look='A chimney over the ruins of the mill, with the remains of its kilns and the old limestone mines beside them. There were eight kilns, burning coal, and a 16-foot waterwheel.',
hook='Cement for the Washington Monument came out of this hillside.',
accn='Between the C&O Canal towpath (mile 127.4) and the paved Western Maryland Rail Trail, west of Hancock. Walk or ride in from Hancock, about three miles. Stay out of the mines and off the walls.',
links=[L('C&O Canal Trust: Round Top Cement Mill','https://www.canaltrust.org/pyv/round-top-cement-mill/'),HM(96123),HM(96160,'Marker with the 1909 closing')],conf='mixed',
brick='?',stars='3'),

N('four-locks-big-pool','Four Locks','Big Pool','md','canal','standing',39.6153,-77.9483,'exact','public','walk','','1836–1838',
"Four stone canal locks one after another, cut straight across the neck of a four-mile bend in the Potomac. They lifted boats 33 feet, and a village grew up round them, with two stores, two warehouses, a dry dock, a post office and a school. "
"The canal closed in 1924 and the village almost disappeared.",
look='Locks 47 to 50 in half a mile, a lockhouse, a one-room school of 1877, a rebuilt barn where the mules spent the winter and, at Lock 50, the last watch house on the whole canal.',
accn='C&O Canal National Historical Park, mile 108.6, with a lot and boat ramp on Starliper Road. Lockhouse 49 can be rented for the night through the Canal Trust.',
links=[NPS('choh/planyourvisit/four-locks.htm','National Park Service: Four Locks'),HM(36716),HM(15278,'Marker on the mule barn')],
th=[39.61482,-77.94682],thn='Four Locks lot and boat ramp',brick='?',stars='3'),

N('licking-creek-aqueduct','Licking Creek Aqueduct','Big Pool','md','canal','standing',39.65128,-78.04864,'exact','public','walk','','1836–1838',
'The first aqueduct on the Chesapeake and Ohio Canal made with a single arch. It leaps Licking Creek in 90 feet, and the canal company called it one of the longest in the country.',
look='One broad stone arch with the towpath over it. The water is long gone from the trough.',
accn='On the towpath at mile 116.1, with a campsite and restroom close by. The nearest parking is a Western Maryland Rail Trail lot about two and a half miles off. Open all year.',
links=[L('C&O Canal Trust: Licking Creek Aqueduct','https://www.canaltrust.org/pyv/licking-creek-aqueduct/')],
brick='no',bcol='none',stars='2'),

N('antietam-aqueduct-co-canal','Antietam Aqueduct','Sharpsburg','md','canal','standing',39.41755,-77.7459,'exact','public','walk','','1834',
"Three arches of local limestone that took the canal over the mouth of Antietam Creek. Jubal Early's troops damaged it in 1864.",
look='Three elliptical arches, about 140 feet from end to end, with the towpath on top.',
accn='C&O Canal National Historical Park. The Park Service lists parking for it, and it is a short walk on the towpath from Canal Road; the ruins of the Antietam Iron Works are just up the creek.',
links=[NPS('places/antietam-aqueduct.htm','National Park Service: Antietam Aqueduct')],
brick='no',bcol='none',stars='2'),

# ---- Hancock and the west
N('national-pike-toll-house-hancock','National Pike Toll House','Hancock','md','landmark','standing',39.69862,-78.20212,'exact','view','drive','','c.1820',
"One of the few toll houses left on the old National Road. A deed of March 29, 1820 already speaks of a brick toll house lately erected here. This stretch was known as the Bank Road. The keeper lived in the house and raised a gate for those who paid.",
look='A small house standing right at the edge of the road, on open ground west of town.',
accn='5143 Western Pike (MD 144), half a mile west of Hancock. It belongs to the town. The historical society opens it a few times a year and by appointment, but the last notice read said that it was closed for renovation. The outside can be seen from the road.',
links=[HM(5799),L('C&O Canal Trust: Hancock Tollhouse','https://www.canaltrust.org/pyv/hancock-tollhouse')],brick='?',stars='2'),

N('woodmont-lodge-hancock','Woodmont Lodge','Hancock','md','lodge','standing',39.63043,-78.30066,'exact','open','drive','','1930',
"The clubhouse of the Woodmont Rod and Gun Club, begun in 1870 by a circle of Washington sportsmen. Its first house burned in 1903 with all the records. Henry Bridges bought the land in 1908 and in 1930 built this one. Six presidents were guests here, and so were Babe Ruth and the boxer Gene Tunney. "
"The state and the Izaak Walton League bought it in 1995.",
look='Three stories of fieldstone, 18,745 square feet, high over the Potomac, with more than 600 game trophies inside. Some of the fireplace stones came from the walls of Fort Frederick, and one is said to be a surveyor\'s stone that George Washington used.',
hook='A hunting palace with 600 trophies, open a few days a year.',
accn='11761 Woodmont Road. The lodge is not open day to day: go on a tour (register with Fort Frederick State Park) or to the September open house. About 2,000 acres of the surrounding land are open all year for walking.',
links=[L('Maryland DNR: Woodmont','https://dnr.maryland.gov/publiclands/pages/western/woodmont.aspx'),L('Maryland DNR: history of the club','https://dnr.maryland.gov/publiclands/pages/western/woodmont/history-woodmont.aspx'),L('State park calendar for 2026 (PDF)','https://dnr.maryland.gov/publiclands/Documents/Fort-Frederick-State-Park/FF-2026-Calendar.pdf')],
brick='?',hours='By event only. In 2026: tours June 20, July 11 and Aug 8, 11 to 1; open house Sept 13, 11 to 3',stars='3'),

# ---- Pen Mar and Cascade
N('pen-mar-park-cascade','Pen Mar Park','Cascade','md','amuse','traces',39.71723,-77.50905,'site','public','walk','','1877–1943',
"The ghost of a great mountain resort. Colonel J. M. Hood of the Western Maryland Railroad picked the spot in 1871 and opened it in August 1877. Around 1900 it drew up to nearly 20,000 people in a day, with more than 100 boarding houses round about. The rides were taken down in 1943, "
"and the county opened a quiet park on the ground in 1977.",
look='An overlook pavilion rebuilt on its old site, with the view over the Cumberland Valley that the trains came for. The roller coaster, carousel, miniature railroad and 450-seat dining hall are gone. People still dance on Sundays in summer, in a pavilion of 1980 where the first dance hall stood.',
hook='Twenty thousand people in a day once came up this mountain by train.',
accn='14600 Pen Mar Road, a county park beside the Mason-Dixon Line. Open from 9 a.m. to sunset, by car from May to October and on foot all year. The Appalachian Trail runs through it.',
links=[W('Pen Mar Park'),L('Washington County: Pen Mar Park','https://washco-md.net/parks-facilities/county-park/parks-pen-mar'),HM(31048,'Marker in the park')],brick='?',stars='3'),

N('high-rock-pen-mar','High Rock and the lost observatory','Cascade','md','rock','traces',39.69503,-77.52362,'exact','public','drive','','c.1880–1938',
"A quartzite ledge about 1,800 feet up on Quirauk Mountain. The Pen Mar resort sent its visitors here, and a viewing tower stood on the rock until it was taken down in 1938. In the 1970s it became one of the best known hang gliding cliffs in the region, and gliders still leave now and then.",
look='A bare rock platform with a drop in front and the whole Cumberland Valley beyond. The base of the old observatory can still be found. The rock is covered in spray paint, and it has been washed off and painted again several times.',
hook='A resort lookout, then a hang glider ramp, now a wall of paint.',
accn='A paved road, Pen Mar High Rock Road, goes to the rock, and the Appalachian Trail passes close by. The rock ends in an open drop: keep children and dogs well back. Leave the paint to others.',
links=[W('Pen Mar Park'),L('Local News 1: the story of High Rock','https://localnews1.org/?p=85912'),L('High Rock and its observatory, by a trail historian','https://willhiteweb.com/appalachian_trail/high_rock/maryland_132.htm')],
brick='no',stars='3'),

N('fort-ritchie-castle-cascade','Fort Ritchie and the Castle','Cascade','md','fort','standing',39.70667,-77.4938,'exact','public','walk','','1926–1998',
"A mountain camp of the Maryland National Guard, opened in 1926 on the grounds of an ice company, that became a school for Army intelligence in 1942. It trained about 19,600 people, among them the Ritchie Boys, of whom some 2,200 were Jewish refugees from Germany and Austria. A basement theatre held mock Nazi rallies so that they would know what one looked like. The base closed "
"in 1998.",
look='The Castle, the post headquarters of 1927, is a small fortress of green granite with towers, facing the old parade ground; the engineers\' badge is a castle. Beside it run long rows of narrow buildings called the fingers, made by local masons in 1927 and by the WPA in 1932 and 1933. They were kitchens, though most people take them for barracks. Lakeside Hall, the officers\' club, stands by Lake Royer.',
hook='A pocket-sized castle where the Army staged fake Nazi rallies.',
accn='The old post is now a community with shops and homes, and its main gate stays open. Walk the streets and look from outside. The Ritchie History Museum is at 14319 Barrick Avenue, a few steps from the Castle: one part of its page says Thursday 12 to 4, Friday and Saturday 10 to 4 and Sunday 12 to 4, another part Wednesday to Saturday 10 to 4. Call first.',
links=[W('Fort Ritchie'),L('Ritchie History Museum: self-guided tour','https://www.ritchiemuseum.org/selfguided'),HM(103022),HM(289664,'Marker at Lakeside Hall')],brick='?',stars='3'),

# ---- Hagerstown
N('maryland-theatre-hagerstown','The Maryland Theatre','Hagerstown','md','theatre','standing',39.64155,-77.72135,'site','open','walk','','1915',
"A vaudeville house that opened on May 10, 1915 with seats at ten cents. Fire took the apartment block in front of it in 1974 and left the auditorium almost untouched. Two years later a local undertaker bought it about six weeks before it was to be sold for its bricks, and it reopened in 1978.",
look='The front on Potomac Street is a new arts building of 2019. The surprise is behind it: a neoclassical hall in full plaster, with garlands and flower medallions on the arches and tiers of curved boxes decorated with cherubs.',
hook='An undertaker saved it from being sold for bricks.',
accn='21 South Potomac Street. Go to a show, or book a free tour at least two working days ahead.',
links=[W('Maryland Theatre (Hagerstown)'),L("The theatre's own history",'https://mdtheatre.org/history'),L('Tours','https://mdtheatre.org/tours'),REG('76001015')],
arch='Harry E. Yessler; Thomas W. Lamb',builder='George Wolfe',archw='The National Register form: architects Harry E. Yessler of Hagerstown and Thomas W. Lamb of New York, George Wolfe general contractor.',
brick='?',hours='Free tours by appointment, 48 working hours ahead; otherwise at shows',stars='3'),

N('old-washington-county-library-hagerstown','Old Washington County Library','Hagerstown','md','library','standing',39.6427,-77.72329,'exact','view','walk','','1900–1901',
"The home of the first county library chartered in the United States, designed by Bruce Price, whose father built the brick house round the corner that is now the Miller House museum. In 1905 its librarian, Mary Titcomb, sent out a horse-drawn book wagon to the farms, remembered as the first bookmobile. "
"The library moved out in 1965, and a charitable foundation uses the building.",
look='A small stone temple: two Ionic columns in a deep porch, with a huge half-round pediment over them, set up on a high base behind an iron gate with a lantern. A.D. 1900 is cut in the front.',
hook='The first bookmobile set out from here, behind a horse.',
accn='21 Summit Avenue. Not open to visitors that any page read mentions: look from the sidewalk.',
links=[W('Old Washington County Library'),REG('78001481'),HM(131909,'Marker for Mary Titcomb'),L('Local News 1: the building today','https://localnews1.org/?p=119307')],
arch='Bruce Price',archw='The National Register form names Bruce Price.',stone='A.D. 1900',stonew='The National Register form gives these words in the entablature.',brick='no',stars='3'),

N('miller-house-hagerstown','Miller House','Hagerstown','md','house','standing',39.64343,-77.7236,'site','open','walk','','1825',
"A Federal townhouse built for the lawyer William Price, father of the architect Bruce Price and grandfather of Emily Post, who wrote the book on manners. A doctor bought it in 1911 and saw patients in it, and it has been the county historical society's museum since 1966.",
look='The front hall is the thing to see: a curved cantilevered staircase that climbs to the top floor with no support to be seen. The society keeps some 200 clocks, a great many dolls and local Bell pottery here.',
accn='135 West Washington Street. The doors and the second floor cannot be reached by wheelchair.',
links=[L('Washington County Historical Society: visit','https://washcohistory.org/?p=244'),REG('76001018')],
brick='?',hours='Guided tours Fri 1, 2 and 3 pm; Mon to Fri by appointment',stars='2'),

N('hagerstown-armory-potomac-street','Hagerstown Armory','Hagerstown','md','gov','standing',39.64638,-77.71629,'exact','view','walk','','1926',
'A National Guard armory in the shape of a small medieval fort, one of a group of them across Maryland. Company D had it until the first day of 1978.',
look='Two three-story octagonal brick towers squeeze the door between them, with notched battlements along every roofline, stone caps and bands of scalloped stone. Maryland National Guard is cut over the arch.',
accn='328 North Potomac Street. Look from the sidewalk; who uses it now was not checked.',
links=[REG('85002673')],stone='Maryland National Guard',stonew='The National Register form: a stone panel over the arch is inscribed with these words.',
brick='?',stars='2'),

N('western-maryland-engine-202-city-park','Western Maryland Engine 202','Hagerstown','md','rail','standing',39.63505,-77.73512,'exact','open','walk','','1912',
"The only road steam engine of the Western Maryland Railway that survives. Baldwin built it in 1912, and it was retired in 1953.",
look='A Pacific-type engine in City Park, with a string of six cabooses, a hand pump car of 1885 and a three-wheeled track velocipede of 1875.',
accn="City Park Train Hub, 770 City Park Drive. Admission $5 when last read. The rest of the park, with the 1840s Mansion House and the Museum of Fine Arts, is free to walk; the stone Hager House is on its edge.",
links=[L('City of Hagerstown: Train Hub','https://hagerstownmd.org/310'),REG('84001884')],
builder='Baldwin Locomotive Works',archw="The city's page: built by Baldwin in 1912.",brick='no',hours='2026 season: March 27 to Oct 4, Fri and Sat 10 to 4, Sun 12 to 4',stars='2'),

N('washington-confederate-cemetery-hagerstown','Washington Confederate Cemetery','Hagerstown','md','burial','standing',39.62924,-77.72474,'site','public','walk','','1870s',
"The lawn where Maryland gathered the Confederate dead of Antietam, Gettysburg and Monocacy. The Union men had gone to the new national cemetery at Sharpsburg, and nothing had been done for the others, hastily buried where they fell. The state chartered this ground in 1870. About 2,468 men lie here, and "
"only 346 have names. It was dedicated in June 1877 (markers give the 12th and the 15th), and former President Eisenhower spoke when it was rededicated in 1961.",
look='No rows of stones: a plain sweep of grass with a single monument at the head of it, inside Rose Hill Cemetery and its old family plots.',
accn='Rose Hill Cemetery, 600 South Potomac Street. Enter at the gate and keep to the drives. Gate hours were not found.',
links=[HM(12203),HM(153412,'Marker with the numbers and the 1961 ceremony'),HM(153191,'Another marker')],conf='mixed',brick='no',stars='2'),

N('zion-reformed-church-hagerstown','Zion Reformed Church','Hagerstown','md','worship','standing',39.64487,-77.71833,'site','view','walk','','1774',
"The church that killed the town's founder. The cornerstone was laid on August 10, 1774. The next year Jonathan Hager was helping to raise the building when a timber fell on him, and he lies in the churchyard. In July 1863 Custer used the bell tower as a signal post after Gettysburg.",
look='Stone walls of the 1770s inside a church that was remodeled from the 1860s on. The marker says that the bells were cast in Holland in 1785 with silver in the metal.',
hook='The founder of Hagerstown was killed building it.',
accn='201 North Potomac Street, at Church Street. An active church: the yard and its markers can be seen from the street. Service times were not checked.',
links=[HM(20770),HM(8138,"Marker at Hager's grave")],
builder='Wilhelm Heyser',archw='The marker: Captain Wilhelm Heyser, builder of the church.',brick='?',stars='2'),

# ---- Sharpsburg, Antietam, South Mountain, Maryland Heights
N('antietam-national-cemetery-old-simon','Antietam National Cemetery and Old Simon','Sharpsburg','md','burial','standing',39.45917,-77.7411,'exact','public','walk','','1865–1880',
"Nearly 4,800 Union dead lie in half-circles round a granite infantryman known in town as Old Simon. He was carved in Rhode Island and stood at the 1876 Centennial in Philadelphia. On the way here his top half fell into the river at Washington, had to be fished out, went on by canal, and was dragged through Sharpsburg on wooden rollers. He was unveiled on September 17, 1880.",
look='The statue and its base stand 44 feet 7 inches high and weigh 250 tons, in 27 pieces of granite. At the gate is a stone lodge of 1879 by Paul Pelz, who designed the Library of Congress.',
hook='Half of this giant soldier once sank in the Potomac.',
accn='On MD 34 at the east edge of Sharpsburg, part of the national battlefield. Open in daylight; no pets and no recreation.',
links=[W('Antietam National Battlefield'),NPS('places/private-soldier-monument-antietam-national-cemetery.htm','National Park Service: the Private Soldier Monument'),NPS('places/lodge-building-antietam-national-cemetery.htm','National Park Service: the lodge')],
arch='James G. Batterson; Paul J. Pelz',builder='James Pollette',archw='National Park Service: James G. Batterson designed the monument and James Pollette carved it; Paul Pelz designed the lodge.',
stone='Not for themselves, but for their country.',stonew='National Park Service: the inscription on the monument.',brick='no',stars='3'),

N('bloody-lane-observation-tower-antietam','Bloody Lane Observation Tower','Sharpsburg','md','landmark','standing',39.46943,-77.736,'exact','open','walk','','1896–1897',
"A stone lookout tower that the War Department built over Bloody Lane, the sunken farm road that took its name from the fighting of September 17, 1862. Architectural historians date it 1896, the Park Service 1897.",
look='Sixty feet of local limestone, with a tile roof added in 1909. Round the top are bronze plates that point out the landmarks, cast from melted cannon; there were eight, and three were taken out to make room for the roof. The view takes in the whole field.',
accn='Antietam National Battlefield, with a small lot at the foot. No pets inside.',
links=[L('SAH Archipedia: the observation tower','https://sah-archipedia.org/buildings/MD-01-043-0008'),NPS('places/antietam-battlefield-observation-tower.htm','National Park Service: Observation Tower'),NPS('anti/learn/management/park-compendium.htm','Park rules and hours')],conf='mixed',
th=[39.46955,-77.73651],thn='Tower parking on the tour road',
builder='Jacob Snyder',archw='SAH Archipedia: built by the local contractor Jacob Snyder.',brick='no',hours='Daily 9 to 5; closed Thanksgiving, Dec 25 and Jan 1',stars='3'),

N('maryland-heights-stone-fort','Maryland Heights Stone Fort','Sandy Hook','md','fort','ruins',39.34132,-77.71623,'site','public','hike','','1862–1865',
"The unfinished fort on the mountain across the Potomac from Harpers Ferry. Stonewall Jackson's men seized this height on September 13, 1862, and the town surrendered two days later. The Union Army came back a week later and fortified the crest. Lieutenant Charles Suter planned a stone blockhouse here; it never got its upper part, and by 1864 it held rations for five thousand men under a roof of boards. The Army left in 1865.",
look='A stone foundation 100 feet by 40 with two bastions, in the woods near the summit, and long dry-stone breastworks close by. On the way up is a battery whose gun tube weighed nearly ten tons.',
hook='A fort that was never finished, and ended up as a pantry.',
accn='Harpers Ferry National Historical Park, daylight only. Take the blue-blazed Stone Fort Trail off the Maryland Heights Trail: 6.2 miles there and back from Lower Town with the overlook, and 1,522 feet of climbing. In December 2026 the footbridge stair from Harpers Ferry was closed, with a shuttle to Lock 34 instead: check the park page before you go. No water on the trail.',
links=[NPS('places/000/stone-fort.htm','National Park Service: the Stone Fort'),NPS('hafe/planyourvisit/maryland-heights-trail.htm','National Park Service: Maryland Heights Trail'),HM(5010,'Marker at the Stone Fort')],
brick='no',bcol='none',stars='3'),

N('south-mountain-house-turners-gap',"South Mountain House (Old South Mountain Inn)",'Boonsboro','md','tavern','standing',39.48463,-77.62053,'exact','view','drive','','c.1819',
"A tavern at the top of Turner's Gap, where the old road west crosses South Mountain. It served travelers on the National Road, was a field hospital and headquarters in the battle fought round it in September 1862, and was later Mrs. Dahlgren's country home, a retreat for Catholic sisters and a well known restaurant. "
"Older histories put it in the 1700s; tree rings in its beams say about 1819.",
look='A rambling building close to the road that grew in six stages. The Appalachian Trail crosses the gap beside it, and the Dahlgren Chapel is at the gap too.',
accn='6132 Old National Pike (US 40 Alternate). The state bought it in 2023 and is working out its future, perhaps as a visitor center. No page read says that it is open, so look from the road. It sits on the county line.',
links=[L('Preservation Maryland: South Mountain House','https://www.preservationmaryland.org/southmountainhouse/'),W("Turner's Gap")],conf='mixed',brick='?',stars='2'),
]

PIN_NOTES={
'burnside-bridge-antietam':'Read off the aerial, on the middle of the bridge.',
'wilsons-bridge-conococheague':'Read off the aerial, on the middle of the old bridge just upstream of US 40.',
'hitt-bridge-keedysville':'Read off the aerial, on the middle of the bridge.',
'booths-mill-bridge-devils-backbone':'Read off the aerial, on MD 68 where it crosses the creek; the dam is upstream in the park.',
'claggetts-mill-bridge-poffenberger':'The mapped road bridges, two end to end; the aerial shows the pair and the kink between them.',
'old-forge-bridge-antietam-creek':'The mapped road bridge; the aerial shows its walls among the trees.',
'hitts-mill-pry-mill-keedysville':'Read off the aerial, on the large roof between the road and the creek, where the Register form and the marker put the mill.',
'trovinger-mill-hagerstown':'Read off the aerial, on the roof beside the bend in the road, east of the creek, where the Register form puts it.',
'conococheague-aqueduct-williamsport':'Read off the aerial, on the middle of the aqueduct over the creek.',
'williamsport-railroad-lift-bridge':'Read off the aerial, on the raised span over the canal just south of US 11.',
'springfield-barn-williamsport':'Read off the aerial, on the long roof of the barn.',
'round-top-cement-mill-hancock':'From the marker and the clearing on the aerial between the rail trail and the canal; the kilns are under trees.',
'four-locks-big-pool':'On the lock chambers that show on the aerial by the road crossing; the other locks lie to either side.',
'licking-creek-aqueduct':'Read off the aerial, on the middle of the aqueduct.',
'antietam-aqueduct-co-canal':'Read off the aerial, on the middle of the aqueduct at the mouth of the creek.',
'national-pike-toll-house-hancock':'Read off the aerial, on the lone house on the north side of the road, which agrees with the C&O Canal Trust.',
'woodmont-lodge-hancock':'Read off the aerial, on the large building in the clearing over the river.',
'pen-mar-park-cascade':'The mapped viewpoint at the overlook pavilion.',
'high-rock-pen-mar':'Read off the aerial, on the bare rock at the end of the road.',
'fort-ritchie-castle-cascade':'Read off the aerial, on the building with two round towers facing the parade ground.',
'maryland-theatre-hagerstown':'The street address; the hall is behind the new front.',
'old-washington-county-library-hagerstown':'The street address, which agrees with the Register position.',
'miller-house-hagerstown':'The street address, in a row of joined houses.',
'hagerstown-armory-potomac-street':'The street address, which agrees with the Register position.',
'western-maryland-engine-202-city-park':'Read off the aerial, on the long roof over the engine beside the mapped tracks.',
'washington-confederate-cemetery-hagerstown':'From the marker at the monument, checked on the aerial against the open half-circle of lawn.',
'zion-reformed-church-hagerstown':'Read off the aerial, on the church roof beside the street, from the markers and the address; the building is a row of joined roofs.',
'antietam-national-cemetery-old-simon':'On the monument, plain on the aerial in the middle of its circle.',
'bloody-lane-observation-tower-antietam':'The mapped tower.',
'maryland-heights-stone-fort':'The mapped viewpoint at the Stone Fort. The walls are under trees, but a bare-ground LiDAR picture shows works on the crest at the pin and long breastworks just northwest of it.',
'south-mountain-house-turners-gap':'Read off the aerial, on the main roof at the street address.',
}
