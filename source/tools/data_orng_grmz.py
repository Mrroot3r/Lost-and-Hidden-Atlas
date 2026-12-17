# Orange County, New York: places the Atlas did not yet have, in and round Middletown (the Webb Horton mansion, the Erie's
# 1896 station, now the Thrall Library), Port Jervis (the Gillinder glass works), Montgomery and Walden (the 1895 water
# works, Bodine's turnpike tavern, the old Methodist church that is now a mosque), Florida (Culver Randel's piano mill),
# Cornwall and the Highlands (the Friends meeting house of 1790, the Storm King Highway, Holy Innocents, the Withers church
# and the West Shore depot at Highland Falls) and Newburgh (A. J. Davis's Dutch Reformed Church, the Old Town Cemetery and
# the Gomez Mill House).
# Read from Wikipedia, the National Register records (and the forms for Bodine's Tavern and the Dutch Reformed Church),
# the Pike County Courier, Gillinder Glass's own history page, the Gomez Mill House and Thrall Library pages, the
# Governor's office, News 12 and the Episcopal Asset Map.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def L(t, u): return [t, u]

BATCH={'key':'orng_grmz','label':'Orange County, New York','added':'2026-12-17 17:23'}

PLACES=[
N('webb-horton-house-middletown','Webb Horton House (Morrison Hall, SUNY Orange)','Middletown','midh','landmark','standing',41.43864,-74.42601,'exact','view','walk','','1902–1906',
  'A 40-room mansion of 13,650 square feet that Webb Horton, a Delaware County man who made a fortune in tanning at Narrowsburg and then in oil at Sheffield, Pennsylvania, had built on South Street from 1902 to 1906, reportedly for a million dollars. The local carpenter turned architect Frank J. Lindsey designed it. Horton died in 1908, reportedly without ever spending a night in it, and by 1918 his wife and both children were dead too; the last private owner, his cousin John Morrison, kept it as it was until 1946. Middletown raised $480,000 to buy the estate for the new Orange County Community College (SUNY Orange), which held its first classes in the stable in 1950; the mansion, now Morrison Hall, holds the college\'s main offices.',
  look='Two stories over a high basement, every window behind cast- and wrought-iron grilles, under steep hipped roofs of green ceramic tile with ornate dormers, three-story towers front and rear, carved stone cornices and friezes of foliage and flowers, a marble porte cochère and stone balustrades. A 6½-foot stone and iron fence with "WH" on the main gate runs along South Street. Wikipedia says the inside keeps its central-hall plan and a tower room with a Moorish Revival ceiling; the old stable (Horton Hall), behind cobblestone walls, and a working greenhouse are nearby. Interior not checked for visitors.',
  hook='A millionaire\'s mansion nobody slept in, now a college office.',
  accn='Owned by SUNY Orange (Orange County Community College), 115 South Street, Middletown, in the middle of the working campus. Look from South Street or the campus walks; the college\'s visitor parking rules apply.',
  links=[W('Webb Horton House'), NR('90000690','Horton, Webb, House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Frank J. Lindsey', archw='National Register record (architect Lindsey, Frank) and Wikipedia (designed by Frank J. Lindsey)'),

N('erie-station-thrall-library-middletown','Erie Railroad station, Middletown (Thrall Library)','Middletown','midh','rail','standing',41.44708,-74.42055,'exact','open','walk','stations','1896',
  'The Erie came to Middletown in 1843, and in 1896 the railroad opened this Romanesque Revival station on Depot Street, designed by its chief architect George E. Archer, in place of the first one. Trains from Chicago to the Erie\'s Jersey City terminal stopped here, and later Erie Lackawanna trains to Hoboken; the last long-distance trains on the line ran in 1965. Commuter service lasted until 1983, when Metro-North moved the trains to the Graham Line, and in 1995 the restored depot reopened as the Middletown Thrall Library.',
  look='The old depot on Depot Street, now the public library. The building can be seen inside during library hours; which of the station\'s fittings survive inside was not checked.',
  hook='Read a book where the Chicago trains used to stop.',
  accn='Middletown Thrall Library, 11 Depot Street. Hours from the library\'s own hours page (fall and winter hours; summer hours may differ).',
  links=[W('Middletown station (Erie Railroad)'), L('Thrall Library: hours','https://www.thrall.org/hours')],
  conf=None, th=None, thn=None, brick='?', hours='Fall and winter: Monday to Thursday 9 a.m. to 8 p.m., Friday 9 to 6, Saturday 10 to 5, Sunday noon to 4',
  arch='George E. Archer', archw='Wikipedia: designed by George E. Archer, chief architect of the New York, Lake Erie and Western Railroad'),

N('gillinder-glass-port-jervis','Gillinder Glass factory','Port Jervis','midh','industry','standing',41.38394,-74.70511,'site','view','drive','burned','1873–',
  'William T. Gillinder founded the company in Philadelphia in 1861. In 1912 three of his grandsons bought the Orange County Flint Glass Works on Erie Street in Port Jervis, a factory Brox and Buckley had started in 1873, and opened it as Gillinder Brothers in January 1913. The company\'s history page says the plant was entirely destroyed by fire in 1919, with only the iron molds left, and was rebuilt while work went on in a factory at White Mills, Pennsylvania. It still makes industrial and specialty glass: in 2012 the Pike County Courier said about half the airport runway lights in the country were made here.',
  look='A working glass factory in the West End. The newspapers have reported weekday factory tours, Saturday glass-blowing demonstrations and a gift shop (2012 and 2015); whether these still run was not checked. Which buildings date from the 1920s rebuilding was not checked.',
  hook='A working glass works where the runway lights come from.',
  accn='A private, working factory at 39 Erie Street, Port Jervis (Gillinder Glass, 845-856-5375). Look from the street; ask the company about tours, since no page read gives a current schedule.',
  links=[L('Gillinder Glass: History, the first century','https://www.gillinderglass.com/the-first-century'), L('Pike County Courier: Gillinder\'s Glass has a history (2012)','https://www.pikecountycourier.com/news/local-news/gillinders-glass-has-a-history-DWPC20120208120209951'), L('Pike County Courier: Glass factory offers tours (2015)','https://www.pikecountycourier.com/news/local-news/glass-factory-offers-tours-YDPC20151028151029953')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('montgomery-water-works','Montgomery Water Works','Montgomery','midh','water','standing',41.52549,-74.22643,'site','view','drive','','1895',
  'The village of Montgomery built its water works in 1895, two small brick buildings on Ward Street on land sold to the village by Arthur Patchett, a co-founder of the Montgomery Worsted Mills, whose own house still stands across the road. The National Register names Chauncey Brooks as the architect and 1895 and 1937 as its years. It was listed in 2005; Wikipedia says builders of the senior housing put up beside it had to take care not to damage it.',
  look='Two small Late Victorian brick buildings beside NY 17K (Ward Street) at the edge of the village. Interior not checked.',
  accn='Village of Montgomery property at 239 Ward Street (NY 17K). Look from the road.',
  links=[W('Montgomery Water Works'), NR('05000019','Montgomery Water Works Building')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Chauncey Brooks', archw='National Register record (architect Brooks, Chauncey)'),

N('bodines-tavern-montgomery','Bodine\'s Tavern','Town of Montgomery','midh','hotel','standing',41.50157,-74.26514,'site','view','drive','hotels','c. 1809',
  'The Minisink and Montgomery Turnpike was chartered in 1809 to run from the New Jersey line to the Newburgh and Cochecton Turnpike at Ward\'s Bridge (Montgomery), crossing the Wallkill here. About then James Bodine bought the land just south of the crossing and built a small frame house and tavern for the turnpike trade, with a kitchen in the stone lower story and a dining room above. It was enlarged about 1835 into a saltbox, and the Bodine family kept it until 1885, after which it was simply a house. It was listed on the National Register in 2016.',
  look='A one-and-a-half-story frame, side-gabled house over a raised stone basement, with a shed-roofed rear addition that gives it a saltbox shape, an engaged porch over the basement and brick chimneys. The Register form describes Federal mantels, wide fireplaces with angled fireboxes and original floorboards inside, part of it made into an apartment. Private; not open.',
  accn='A private home on Bodine Tavern Road, on the west side of NY 211 just south of the Wallkill bridge, Town of Montgomery. Look from the road; do not enter the property.',
  links=[NR('16000307','Bodine\'s Tavern'), L('National Register nomination: Bodine\'s Tavern','https://npgallery.nps.gov/GetAsset/11736827-684c-4518-9793-b922ace91700')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('walden-methodist-church-mosque','Former Walden United Methodist Church (Walden Jam-e-Masjid)','Walden','midh','worship','standing',41.56054,-74.19207,'exact','view','walk','','1840; 1893',
  'A Methodist congregation dating to 1817 worshipped here in a late Victorian Gothic brick church of the 1890s that took in part of an earlier church of 1840 on the site, with an Akron-plan interior. Rising upkeep led the congregation to build anew elsewhere; the old church was desanctified in 2013 and sold in 2014, and in 2022 a Muslim congregation bought it and made it a mosque, the Walden Jam-e-Masjid. It was listed on the National Register in 2008 and Wikipedia says it has survived mostly intact.',
  look='Painted dark red brick with bluestone courses, sills and keystones, tall Gothic-arched windows, a corner tower with a pyramid roof and a three-stage bell tower whose octagonal spire rises to about 100 feet, a landmark of the village skyline from the west. Wikipedia describes an ornate interior; interior not checked for visitors.',
  hook='A Victorian Methodist steeple that now tops a mosque.',
  accn='A working mosque at 125 West Main Street, at Pine Street, Walden; St. Andrew\'s Episcopal Church is at the other corner of the block. Look from the street.',
  links=[W('Walden Jam-e-Masjid'), NR('08000103','Walden United Methodist Church')],
  conf=None, th=None, thn=None, brick='no', bcol='painted', hours='',
  builder='Edwin McWilliams', archw='National Register record (Architects: McWilliams, Edwin (contractor))'),

N('cornwall-friends-meeting-house','Cornwall Friends Meeting House','Cornwall','midh','worship','standing',41.43384,-74.04250,'exact','open','drive','','1790',
  'Built in 1790 with the backing of David Sands-Ring, a local convert, it is the oldest religious building in the town of Cornwall and the first one built. It follows the doubled plan of Buckingham Meeting in Pennsylvania: two equal rooms divided by a removable partition. First a branch of the Nine Partners meeting in Dutchess County, it became a meeting of its own, and its members also keep the Smith Clove Meetinghouse at Highland Mills. Wikipedia calls it well preserved and minimally altered.',
  look='A two-and-a-half-story white clapboard meeting house among tall oaks, with a full front porch and an entrance at each end, on a stone foundation, plus an open-fronted five-bay carriage shed of pegged hewn timber where horses gnawed the posts and children carved initials ("GTC: 1877"). Inside, plain white benches face the middle, the elders\' benches slightly raised, and two original stairs lead to the old gallery. The cemetery, with graves from 1799 and sandstone, marble and granite stones, holds 771 burials.',
  hook='Gnawed posts and penknife graffiti from 1877 in a Quaker horse shed.',
  accn='Cornwall Monthly Meeting of the Religious Society of Friends, at Quaker Avenue and US 9W, Cornwall. A working meeting house; no page read gives meeting times. The cemetery is still in use: be respectful.',
  links=[W('Cornwall Friends Meeting House'), NR('88002751','Cornwall Friends Meeting House')],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('storm-king-highway-cornwall','Storm King Highway (NY 218)','Town of Cornwall','midh','landmark','standing',41.41750,-73.97333,'area','public','drive','','1916–1922',
  'The state began this road along the face of Storm King Mountain in 1916, after surveyors had sometimes roped down the cliffs to mark it; a tunnel was dropped in favour of a shelf cut into the mountainside. The first contractor went bankrupt, the John L. Hayes company found its workers taken by the First World War, and debris kept falling onto the West Shore railroad below. It opened in 1922, cutting 22 miles off the drive between Cornwall and Newburgh and West Point, and was listed on the National Register in 1982; a 1934 landslide killed three people on it. A flash flood in July 2023 washed out a section; the Governor\'s office announced its reopening on September 13, 2024.',
  look='Three miles of two-lane road up to 420 feet above the Hudson, never steeper than 7 percent, with a rubblestone wall on the river side, small pull-offs with views to Breakneck Ridge and Bull Hill, and trailheads for Storm King State Park; there are no buildings along it. The 2024 rebuild gave the new culvert a stone facing to match.',
  hook='A 1920s road cut into a cliff 400 feet over the Hudson.',
  accn='A public state road (NY 218) between Cornwall-on-Hudson and the Town of Highlands, kept by the state transportation department and the Palisades Interstate Park Commission. Gates at both ends are closed in heavy rain, snow and ice because of rockfall and avalanches. Park only in the pull-offs and watch for traffic and falling rock.',
  links=[W('Storm King Highway'), NR('82001229','Storm King Highway'), L('Governor of New York: Route 218 reopens (September 13, 2024)','https://www.governor.ny.gov/news/governor-hochul-announces-reopening-scenic-state-route-218-orange-county')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='T. Fenner', builder='John L. Hayes Construction Co.', archw='National Register record (Architects: Fenner, T.; John L. Hayes Construction Co.) and Wikipedia (Hayes replaced the first contractor)'),

N('holy-innocents-highland-falls','Church of the Holy Innocents','Highland Falls','midh','worship','standing',41.37341,-73.96480,'exact','open','walk','','1841–1847',
  'An Episcopal parish founded in 1841 by Robert Walter Weir, the Hudson River School painter who taught drawing at West Point, who designed the stone church and named it for his children who had died young; it was completed five years later and consecrated in 1847. Summer people from the city made it their church, J. Pierpont Morgan among them: he paid for the Tudor rectory, and after his death his family gave a Louis Comfort Tiffany window of the Creation. Church and rectory were listed on the National Register in 1982.',
  look='A one-story stone church with a steep roof and flared eaves, a crenellated stone tower on the north corner, lancet windows and a three-part stained-glass window on the north side, set on a 17-acre lot of big old trees. The rectory is half-timbered and stuccoed on a stone foundation with a shingled round bay. Interior not checked.',
  hook='A painter\'s church for his lost children, with a Tiffany window from the Morgans.',
  accn='Episcopal parish at 401 Main Street, Highland Falls, across from the West Point Museum; a parking lot opens off Main Street south of the church. The Episcopal Asset Map lists a Sunday Holy Eucharist at 10 a.m.; the parish\'s own page was not read.',
  links=[W('Church of the Holy Innocents (Highland Falls, New York)'), NR('82001213','Church of the Holy Innocents and Rectory'), L('Episcopal Asset Map: Church of the Holy Innocents','https://www.episcopalassetmap.org/node/371')],
  conf=None, th=None, thn=None, brick='no', hours='?',
  arch='Robert Walter Weir', archw='National Register record (architect Weir, Robert Walter) and Wikipedia'),

N('highlands-methodist-church-highland-falls','United Methodist Church of the Highlands (First Presbyterian Church)','Highland Falls','midh','worship','standing',41.37139,-73.96500,'area','view','walk','','1868',
  'The first church in Highland Falls, founded by five residents who met in a building on Mill Street in 1830. By 1867 it could build its own church; a design by Wycliff and Baldwin went unused, and money from the lecture tours of its pastor Edward Payson Roe, later a popular novelist, paid for one by the Gothic Revival architect Frederick Clarke Withers instead. John Bigelow, the former minister to France, came to the dedication. Built as the First Presbyterian Church, it is now the United Methodist Church of the Highlands, and was listed on the National Register in 1982.',
  look='A three-bay church of blue granite with a steep slate roof, a corbelled cornice, a bell tower engaged at the south end of the narthex, a big round window in the gable and six pairs of lancets along each side between buttresses. The double wooden doors sit between columns with foliated capitals, under a pediment with a carved datestone (its words not read). Interior not checked.',
  accn='A working church on the west side of Main Street, north of Tobin Lane, Highland Falls, across from the Thayer Hotel; no page read gives service times. Look from Main Street.',
  links=[W('United Methodist Church of the Highlands'), NR('82001216','First Presbyterian Church of Highland Falls')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Frederick Clarke Withers', archw='National Register record (architect Withers, Frederick Clarke) and Wikipedia'),

N('highland-falls-depot','Highland Falls railroad depot','Highland Falls','midh','rail','standing',41.37417,-73.96083,'site','view','drive','stations','1882–1958',
  'The West Shore Railroad was built through Highland Falls in 1882, and this Shingle Style station at the foot of Station Hill Road served local trains between Weehawken and Newburgh and some to Albany, later under the New York Central. Passenger trains ended in 1958 and the station became a house, keeping most of its original features. Wikipedia calls it one of the few original West Shore stations left, with the one at Milton; CSX freight trains still run past it.',
  look='A two-story frame depot with shingles of two kinds above and clapboard below, a pyramid roof with crockets, three gabled dormers and a brick chimney, and a shed roof over the old platform on the track side. A marina is run from the property.',
  accn='A private home and marina at the foot of Station Hill Road (Dock Road) by the CSX tracks. Wikipedia says the owners would not sell to the village in 2006. Look from the road; do not go onto the tracks.',
  links=[W('Highland Falls station'), NR('82001218','Highland Falls Railroad Depot')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('gomez-mill-house-newburgh','Gomez Mill House','Town of Newburgh','midh','landmark','standing',41.58670,-73.98143,'exact','open','drive','','1714',
  'Luis Moses Gomez, a Sephardic Jewish merchant of New York, bought 1,000 acres here on the west shore in 1714, and on Jews Creek his family built a one-story fieldstone trading post with walls three feet thick, from which his son Daniel ran their lumber and lime business for over thirty years. It is the earliest known surviving Jewish dwelling in North America. Wolfert Acker, who bought it at a sheriff\'s sale in 1772, added a second story of brick made from local clay; the Armstrong family later added the kitchen wing and garden walls, and the papermaker Dard Hunter built a small paper mill here like a thatched Devonshire cottage in 1912. The Gomez Foundation has run it as a museum since 1984.',
  look='The stone first story of 1714 under Acker\'s brick upper story, the Armstrongs\' kitchen wing and garden walls, and Dard Hunter\'s mill. Visitors enter the house and mill only on a guided tour.',
  hook='The oldest Jewish home in North America, a stone trading post on Jews Creek.',
  accn='Gomez Foundation for Mill House, 11 Mill House Road off US 9W, just south of the Ulster County line (Marlboro mailing address). Its visitors page says the site is closed for renovations until further notice; its normal schedule is guided tours on weekends, with paid admission. Park in the lot on Mill House Road across from the orchard.',
  links=[W('Gomez Mill House'), NR('73001245','Mill House'), L('Gomez Mill House: visitor information','https://gomez.org/visitors.html')],
  conf=None, th=None, thn=None, brick='?', hours='Closed for renovations until further notice; normally guided tours Saturday and Sunday at 10:30, 1:30 and 3:00',
  builder='Wolfert Acker', archw='National Register record (Architects: Acker, Wolfert) and Wikipedia (Acker added the second story and attic in brick)'),

N('old-town-cemetery-newburgh','Old Town Cemetery and the Robinson pyramid tomb','Newburgh','midh','burial','standing',41.50750,-74.01000,'site','public','walk','cemeteries','1713',
  'The Palatine Germans who settled Newburgh, refugees from the Rhineland sent over from England in 1710, opened this burial ground in 1713 on the Glebe, the 500 acres Queen Anne granted for their minister and schoolmaster; their church stood at the west edge, on what is now Liberty Street. About 1,700 people are buried here, perhaps once 2,500, among them the congressmen Jonathan Fisk and Thomas McKissock. The cemetery was overgrown until a restoration in 1999, and a city commission still oversees it.',
  look='About 1,300 headstones, the earliest legible death 1759, and the mausoleum of the ship captain Henry Robinson and his family, built in 1853, which Wikipedia says is believed to be the only Egyptian Revival tomb with both a mastaba and a pyramid. The Palatine church is gone.',
  hook='A pyramid on a mastaba in a Palatine graveyard.',
  accn='A city burial ground: Wikipedia says the City of Newburgh created the Old Town Cemetery Commission (the mayor, the schools superintendent, the pastor of Calvary Presbyterian and two council appointees) that oversees it. It lies behind Calvary Presbyterian Church on South Street, between Grand and Liberty Streets. No hours were read; visit by day and respect the graves.',
  links=[W('Old Town Cemetery (Newburgh, New York)'), NR('00000746','Old Town Cemetery and Palatine Church Site')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('dutch-reformed-church-newburgh','Dutch Reformed Church, Newburgh','Newburgh','midh','worship','standing',41.50438,-74.00875,'exact','view','walk','renewal','1835–1837',
  'Alexander Jackson Davis designed this temple of a church in 1835 to stand on the bluff above the Hudson as the town\'s landmark for river traffic; the cornerstone was laid that October and it was dedicated on December 7, 1837, after Davis\'s partner Russell Warren quarrelled off the job and Newburgh builders finished it. It is Davis\'s only surviving Greek Revival church, and its small dome was taken down by 1845. The congregation left in 1967, the city took it for urban renewal and it was nearly razed; its Register listing in 1970 saved it, it became a National Historic Landmark in 2001, much of the ceiling collapsed in 2012, and in 2023 the Newburgh Preservation Association said water damage could still bring it down.',
  look='A stuccoed rubble temple on a granite foundation, 50 feet wide and 100 feet long, with four Ionic columns 37 feet high whose capitals have been taken down for safety; the north end with its brick transepts was added after the Civil War, and an iron fence of 1909 surrounds it. Vacant and closed.',
  hook='A. J. Davis\'s temple above the Hudson that urban renewal nearly took.',
  accn='City of Newburgh property at 132 Grand Street, beside the Newburgh Free Library. The building is vacant and unsafe; look from Grand Street.',
  links=[W('Dutch Reformed Church (Newburgh, New York)'), NR('70000425','Dutch Reformed Church'), L('National Historic Landmark nomination: Dutch Reformed Church','https://npgallery.nps.gov/NRHP/GetAsset/NHLS/70000425_text'), L('News 12: Newburgh historians concerned for 187-year-old church (2023)','https://westchester.news12.com/shes-in-dire-straits-newburgh-historians-concerned-187-year-old-church-will-not-last-much-longer')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Alexander Jackson Davis', builder='Russell Warren; Farrington and Lander', archw='Wikipedia and the National Historic Landmark nomination: designed by Davis; Russell Warren superintended construction, then the Newburgh craftsmen Farrington and Lander with the stonecutter Thornton M. Niven'),

N('culver-randel-mill-florida','Culver Randel House and Mill','Florida','midh','industry','standing',41.34145,-74.35262,'site','view','drive','','c. 1830; 1850',
  'The Randel family milled on Browns Creek from at least 1790: wood, wool, flour and furniture millwork. Culver Randel built the present mill around 1830, according to Wikipedia, and after an apprenticeship with a piano maker in New York City he made pianos in it until he retired in 1870. About 1850 he built himself a Picturesque Italianate house across the creek, after the pattern books of Downing and Vaux. Both were restored in the 1990s and listed on the National Register in 1998.',
  look='A four-story frame mill in red clapboard on a stone foundation by NY 94, with the remains of a chimney on the creek side; Wikipedia says the plank floors and some machinery are still inside. Across the creek the two-story clapboard house has a wraparound porch, a bracketed cornice and a door with four Gothic-arched panels. Private; interiors not open.',
  hook='A Hudson Valley grist mill that turned out pianos.',
  accn='Private property at 65 Randall Street (NY 94), at the north edge of the village of Florida; the house is across the creek in the Town of Goshen. Look from the road.',
  links=[W('Culver Randel House and Mill'), NR('98000554','Randel, Culver House and Mill')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
'webb-horton-house-middletown':'OpenStreetMap\'s building for Morrison Hall, 115 South Street; the aerial shows the towered mansion in its circle of lawn on the campus.',
'erie-station-thrall-library-middletown':'OpenStreetMap\'s Thrall Library at 11 Depot Street; the pin sits on the red-roofed depot building on the aerial.',
'gillinder-glass-port-jervis':'OpenStreetMap\'s address point for 39 Erie Street; the aerial shows a large white-roofed factory there beside the railroad.',
'montgomery-water-works':'OpenStreetMap\'s address point for 239 Ward Street; the aerial shows a small building south of NY 17K beside the new housing.',
'bodines-tavern-montgomery':'The Register list\'s point; the aerial shows a house just west of NY 211 at the south end of the Wallkill bridge.',
'walden-methodist-church-mosque':'OpenStreetMap\'s address point for 125 West Main Street; the aerial shows the church on the southeast corner of West Main and Pine.',
'cornwall-friends-meeting-house':'OpenStreetMap\'s Cornwall Friends Meeting House; the aerial shows the meeting house among the trees of its burial ground by Quaker Avenue.',
'storm-king-highway-cornwall':'Wikipedia\'s point; the aerial shows the road on the mountainside above the river and the railroad.',
'holy-innocents-highland-falls':'OpenStreetMap\'s Holy Innocents Church, 401 Main Street; the aerial shows the church on its large treed lot.',
'highlands-methodist-church-highland-falls':'Wikipedia\'s point by Main Street and Tobins Lane; the aerial shows close-set roofs there and OpenStreetMap names no church, so the building could not be picked out.',
'highland-falls-depot':'Wikipedia\'s point; the aerial shows the depot beside the tracks at the river, next to the marina docks.',
'gomez-mill-house-newburgh':'OpenStreetMap\'s Gomez Mill House on Mill House Road; the aerial shows the house by the creek.',
'old-town-cemetery-newburgh':'The Register list\'s point, which falls among the gravestones behind Calvary Presbyterian Church on the aerial.',
'dutch-reformed-church-newburgh':'OpenStreetMap\'s Dutch Reformed Church on Grand Street; the aerial shows the long temple roof beside the library.',
'culver-randel-mill-florida':'OpenStreetMap\'s building for 65 Randall Street (dated 1840 there), north of Browns Creek, which is where the source puts the house; a smaller roof about 60 m east by the creek and the road may be the mill, not confirmed.',
}
