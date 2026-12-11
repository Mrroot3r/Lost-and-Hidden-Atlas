# Iron furnaces of the charcoal era in the South and the Ozarks: stone stacks, furnace sites and markers in Missouri,
# North Carolina, South Carolina, Georgia and Texas (Alabama, Tennessee, Kentucky and Virginia were done in an earlier
# pass; no furnace with anything to visit was found in Mississippi or Arkansas, and the Moselle stack in Missouri could not
# be placed). Read from the National Register records,
# Missouri's copies of the Register nominations, the Lincoln County (North Carolina) nomination for Madison-Derr, the North
# Carolina highway marker essays, the Missouri Department of Conservation, the Texas Historical Commission's marker atlas,
# HMdb, the Georgia Trust, a Georgia furnace researcher's pages, Waymarking, local papers and Wikipedia.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
MOSHPO = 'https://mostateparks.com/sites/mostateparks/files/'
THC = 'https://atlas.thc.texas.gov/Details/'

BATCH={'key':'furn_south_akue','label':'Iron furnaces, the South and the Ozarks','added':'2026-12-11 12:37'}

PLACES=[
# ---------------- Missouri ----------------
N('scotia-iron-furnace-stack-mo','Scotia Iron Furnace Stack','Leasburg','mo','industry','ruins',38.0375,-91.19639,'area','public','walk','','1870–1880',
  'John G. Scott built the Scotia furnace in 1870, with Thomas Howard, Robert Anderson and Anvil James as his partners in the Scotia Iron Company. It was a steam-blown charcoal furnace that made about 20 tons of pig iron a day, hauled six miles to the railroad at Leasburg and shipped to St. Louis. In 1880, with the ore running out and the owners at odds, the machinery was taken to Dent County to build the Nova Scotia furnace, and in 1888 it went on to Paducah, Kentucky.',
  'The limestone-block stack, about 35 feet across at the base, is all that stands. Wikipedia gives its height as about 40 feet; the 1969 Register form, a poor scan, can be read as 140 and is surely the same 40. It has a tuyere arch on the west side, where the blast went in, and a casting arch on the south, where the iron ran out. The form found the stones of the south and east walls crumbling, a slag heap east of the stack and the open ore pit of Scotia Mine No. 1 about 1,000 feet to the northwest.',
  'A Scottish-named Ozark stack whose machinery moved on twice, the last time to Kentucky.',
  'State land: the Register form gives the owner as the Missouri Department of Conservation, and the Department\'s Huzzah Conservation Area page says the remains of the Scotia furnace and iron works are on the area (6,225 acres, Crawford County; take Route H south about 5 miles from Leasburg). Open every day 4 a.m. to 10 p.m.; vehicles stay on the gravel and paved roads and parking areas; pets on a leash; target shooting only at the range (Huzzah Conservation Area page). The sources read did not say which lot is nearest the stack.',
  [NR('69000099','Scotia Iron Furnace Stack'),['Register nomination (Missouri State Historic Preservation Office copy)',MOSHPO+'Scotia%20Iron%20Furnace%20Stack.pdf'],['Huzzah Conservation Area (Missouri Department of Conservation)','https://mdc.mo.gov/discover-nature/places/huzzah-conservation-area'],W('Scotia Iron Furnace Stack')],
  conf='mixed', brick='no', bcol='none', hours='Every day 4 a.m. to 10 p.m. (conservation area)',
  builder='John G. Scott', archw='Register nomination (1969): the furnace was built in 1870 by John G. Scott, with Thomas Howard, Robert Anderson and Anvil James'),

N('ozark-iron-furnace-stack-mo','Ozark Iron Furnace Stack (Knotwell Furnace)','Newburg','mo','industry','ruins',37.91556,-91.93111,'area','view','drive','','1873–about 1882',
  'William James, son of Thomas James of the Maramec Iron Works, formed the Ozark Iron Company in 1872 and had J. W. Allison of Sullivan build this hot-blast charcoal furnace in 1873, at the foot of a bluff above the Little Piney River. It blew in on June 10, 1874, but ran only until that December; the panic of 1873 and falling prices broke James, who closed both Ozark and Maramec in 1877. A New York syndicate remodelled it in 1881 as the Knotwell Furnace, named for a Newburg hotel keeper, and ran it for about a year; the metal work was taken out in 1900.',
  'A pyramid of fine-grained sandstone blocks about 40 feet high, facing east, with three pointed (Gothic) arches: the casting arch on the east about 12 feet wide and 15 high, and a tuyere arch on the north and south. The 1970 Register form says the keystone over the casting arch is cut with the company\'s name, a date that seems to read 1873 and "J. Allison Builder", partly worn away; inside, the round shaft tapers to the top and parts of the original fire brick lining are left. A stone pier of about the same height stands 6 feet west, probably for the boilers and hot-blast stoves; the form also noted a two-storey frame boarding house to the northeast and the ruins of a brick store that burned on September 19, 1968.',
  'The builder signed the keystone.',
  'Private property. Wikipedia says the furnace is mostly on private land and may not be seen from a public road. The Register form gives the way as about 2 miles west of Newburg on County Highway P and half a mile north on a dirt road. Ask the owner; do not go in without leave.',
  [NR('70000345','Ozark Iron Furnace Stack'),['Register nomination (Missouri State Historic Preservation Office copy)',MOSHPO+'Ozark%20Iron%20Furnace%20Stack.pdf'],W('Ozark Iron Furnace Stack')],
  conf=None, brick='no', bcol='none', fireb='Register nomination (1970): portions of the original firebrick lining remain inside the stack',
  builder='J. W. Allison', archw='Park Service record lists the architect as Allison, J. W.; the Register nomination says William James contracted J. W. Allison of Sullivan to build the furnace, and the keystone reads "J. Allison Builder"'),

N('pilot-knob-iron-furnace-marker-mo','Iron Furnace marker, Battle of Pilot Knob','Pilot Knob','mo','industry','marker',37.62193,-90.63547,'site','public','drive','','1848–',
  'Iron was smelted at the foot of Pilot Knob mountain from 1848, when the first furnace was built. After the Battle of Pilot Knob in September 1864 the Confederate army destroyed it; it was rebuilt a year later and mining went on. Near this spot, shortly before the Confederate assaults on Fort Davidson, Major Wilson, Captain Dinger and five men were taken prisoner.',
  'Marker 11 of 16 on the Battle of Pilot Knob driving route. It calls the iron furnace the most visible remains of the iron industry of the Arcadia Valley, and a picture on HMdb shows the furnace\'s location and Pilot Knob mountain behind it; what stands of the furnace was not described in any source read.',
  '',
  'Roadside marker on the north side of State Highway 221 (Highway V) at Oak Street, at the east entrance to Pilot Knob. Waymarking says there is room to park on the west side of the railroad tracks and walk to it.',
  [['HMdb: Iron Furnace (Battle of Pilot Knob marker)','https://www.hmdb.org/m.asp?m=99208'],['Waymarking: Battle of Pilot Knob, Iron Furnace','https://waymarking.com/waymarks/wm7DB5_Battle_of_Pilot_Knob_Iron_Furnace_Ironton_Missouri']],
  conf='mixed', brick='?'),

# ---------------- North Carolina ----------------
N('moratock-iron-furnace-nc','Moratock Iron Furnace','Danbury','nc','industry','ruins',36.40887,-80.19689,'site','public','walk','','1843–1890s',
  'Nathaniel Moody bought 107 acres on the Dan River in 1840 and built this smelting furnace in 1843; its iron went by flatboat to the railroad at Danville. Reuben Golding bought it in 1854 and reopened it in 1862, and it supplied iron to the Confederacy until General George Stoneman\'s Union cavalry stopped it in the last days of the war in 1865. It worked on and off until the 1890s. Stokes County bought the property in 1973 for a park, and the furnace was listed on the National Register in 1974.',
  'The furnace stands about 28 feet tall, 28 feet square at the base and 26 at the top, of rough-cut granite laid without mortar on the outside, with vaulted arches on three sides. It is the centrepiece of Moratock Park beside the Dan River. The state highway marker essay calls it, with the Endor furnace in Lee County, one of the only two such structures left in North Carolina.',
  'Granite, dry-laid, and burned out by Stoneman\'s raiders.',
  'Moratock Park, owned by Stokes County, on Sheppard Mill Road beside the Dan River at Danbury. The state marker (J-98) stands in town and says the furnace is 3/10 of a mile northeast. Hours were not found in the pages read.',
  [['NC Highway Historical Marker J-98: Moratock Furnace (NC Department of Natural and Cultural Resources)','https://www.dncr.nc.gov/blog/2024/01/09/moratock-furnace-j-98'],['Moratock Park (Visit NC)','https://www.visitnc.com/listing/moratock-park'],W('Moratock Park')],
  conf=None, th=[36.40882,-80.19664], thn='Moratock Park lot on Sheppard Mill Road, beside the furnace', brick='no', bcol='none',
  builder='Nathaniel Moody', archw='NC highway marker J-98 and its essay: smelting furnace built by Nathaniel Moody in 1843'),

N('endor-iron-furnace-nc','Endor Iron Furnace','Cumnock','nc','industry','ruins',35.55327,-79.21857,'site','boat','boat','','1862–1890s',
  'The Endor Iron Company was chartered on April 25, 1862, and investors built a smelting furnace on Alexander McIver\'s Deep River plantation, near the coal and iron of the Deep River; in the Civil War it made pig iron for the Confederacy, very likely for the arsenal at Fayetteville. Sources differ on how long it ran: Wikipedia gives 1861 to 1864 and 1870 to 1871, Lee County says until 1874, and the state marker essay says work stopped by 1876 and went on in a small way for local makers until 1896. In 2001 the furnace and 426 acres round it passed to the state, with the help of the Triangle Land Conservancy.',
  'A stack of soft local reddish-grey stone about 32 feet square at the base and about 35 feet high, which Lee County calls one of the oldest and most important structures in the county. One account says a rock wall stands on the cliff behind it and that work to support it was under way; Atlas Obscura reported in 2020 that it was fenced off for protection, with iron ore and pig iron lying along the path.',
  'The Confederacy\'s furnace on the Deep River, now seen from a canoe.',
  'State land (North Carolina Department of Natural and Cultural Resources). Accounts differ: one says there is no public access by land and the ruin can only be seen from the Deep River, about 50 yards in from the right bank, by paddling down from Deep River Park under the Camelback Bridge; another describes a walk in past a fence and advises asking permission first. Lee County describes the land as planned for a nature preserve and park. Do not go past the fence.',
  [NR('74001358','Endor Iron Furnace'),['Lee County: Endor Iron Furnace','https://www.leecountync.gov/community/our_history/endor_iron_furnace.php'],['NC Department of Natural and Cultural Resources: Endor Ironworks','https://dncr.nc.gov/blog/2016/04/25/endor-ironworks-saved-forces-nature'],['Atlas Obscura: Endor Iron Furnace','https://atlasobscura.com/places/endor-iron-furnace'],['Only In Your State: the furnace from the river','https://www.onlyinyourstate.com/experiences/north-carolina/abandoned-and-reclaimed-by-nature-nc'],W('Endor Iron Furnace')],
  conf='mixed', brick='no', bcol='none'),

N('madison-derr-iron-furnace-nc','Madison-Derr Iron Furnace','Pumpkin Center','nc','industry','ruins',35.5085,-81.1545,'area','view','walk','','1809–about 1875',
  'Peter Forney, a Revolutionary War officer and congressman, set up the Madison Furnace about 1809, a cold-blast charcoal furnace on Leepers Creek that made pig and cast iron from local ore. James and Robert Johnston rebuilt it in 1855 and sold it in January 1859 to Jonas W. Derr for $10,500, which is why it is also called the Derr Furnace. The Civil War cut the trade, and the works declined in the early 1870s; the land sold in 1879 for $599.56. It was listed on the National Register in 2019.',
  'A stack of roughly dressed local schist laid with little or no mortar, 30 feet square at the base and about 29 feet high, with a round stone flue about 3 feet above the top. Two triangular arches open on the southwest and southeast faces, the larger (about 14 feet wide and high) thought to be the tapping arch. The nomination calls it mostly intact, with the top worst damaged and moss and ferns on two faces, and lists earthen flumes, a basin, stone walls, a quarry, logs of the old dam in the creek and slag. An interpretive panel with a model of the furnace stands to the southeast. An iron pig found here is stamped "J.W. Derr N.C. Cold Blast".',
  '',
  'Owned by the Lincoln County Historic Properties Commission, at the south end of Madison Furnace Trail (SR 1350), about 0.8 mile southwest of Otis Dellinger Road, on the north bank of Leepers Creek, some eight miles northeast of Lincolnton. The nomination says the road becomes a private gravel road just south of NC 150 and that the county hopes to make an interpretive site; no visiting arrangement was found. Ask the commission before going.',
  [['Register nomination (Lincoln County copy, 2018)','https://lincolncountync.gov/DocumentCenter/View/14619/Madison-Derr-Iron-Furnace-Nomination-962018'],W('Madison-Derr Iron Furnace')],
  conf=None, brick='no', bcol='none', fireb='Register nomination (2018): the stack interior is lined with refractory stone or firebrick, and eroded brick fragments were found',
  builder='Peter Forney', archw='Register nomination (2018) and Wikipedia: Peter Forney established the Madison Furnace about 1809'),

N('vesuvius-furnace-nc','Vesuvius Furnace (Joseph Graham house and furnace ruin)','Iron Station','nc','industry','standing',35.49194,-81.08333,'area','view','drive','','1790–',
  'General Joseph Graham, a leader of the Lincoln County iron trade in the late 1700s and early 1800s and father of Governor William A. Graham, built a furnace and a house here; the name is said to come from the way the furnace smoked. Sources differ on the furnace\'s date: Wikipedia gives 1790 and the present owners 1795. The house was built in two parts, about 1792 and about 1810 to 1820. The iron works, land and house were sold at auction in 1848. The house was restored from 2007 and opened in 2009 as Vesuvius Vineyards, a wedding and event venue.',
  'The two-storey frame house, five bays wide with a shed porch, keeps most of its original fabric, its owners say. The furnace is a square stone pyramid of large uneven blocks about 20 feet high, half fallen down and filled with dirt and plants (Wikipedia); the owners say its remains are on the property. Interior not checked.',
  'The furnace that smoked like Vesuvius.',
  'Private, run as a wedding and event venue (Vesuvius Vineyards); no public visiting hours were found. On SR 1382 (Vesuvius Furnace Road) north of NC 73, between Denver and Iron Station. Contact the venue; do not go onto the grounds without leave.',
  [NR('74001359','Vesuvius Furnace'),['Vesuvius Vineyards: our history','https://vesuviusvineyards.com/history-2/'],['Joseph Graham\'s Vesuvius Furnace (Medium)','https://medium.com/k%C3%BChner-kommentar/joseph-grahams-vesuvius-furnace-9d3f28f49f10'],W('Vesuvius Furnace (Catawba Springs, North Carolina)')],
  conf='mixed', brick='no', bcol='none',
  builder='Joseph Graham', archw='Wikipedia and the owners\' history page: Vesuvius Furnace was established by General Joseph Graham'),

# ---------------- South Carolina ----------------
N('hills-iron-works-marker-sc','Hill\'s Iron Works marker (birthplace of D. H. Hill)','York','sc','industry','marker',35.04795,-81.099,'site','public','drive','burned','1780; marker 1919',
  'Colonel William Hill\'s iron works on the edge of York County made some of the cannon used by the patriots of the Carolinas in the Revolutionary War, and British troops under Houck burned it in June 1780. Hill\'s home was nearby, and the place is also the birthplace of Daniel Harvey Hill, later a Confederate lieutenant general. The site itself was flooded in 1925; the marker says its original cornerstone was still in good condition when the water covered it.',
  'A four-sided stone marker put up in October 1919 by the Kings Mountain chapter of the Daughters of the American Revolution and the Winnie Davis chapter of the United Daughters of the Confederacy. One face says the iron works stood 737 feet away, S 68 44 W from the marker, now under water.',
  'Cannon for the Revolution, burned by the British in 1780, drowned in 1925.',
  'Roadside marker at the corner of Hands Mill Road and Old Clay Hill Road, on the right going north on Hands Mill Road (HMdb). The works site is under water.',
  [['HMdb: Birthplace of Daniel Harvey Hill (Hill\'s Iron Works)','https://www.hmdb.org/m.asp?m=221654']],
  conf=None, brick='?'),

# ---------------- Georgia ----------------
N('union-furnace-stamp-creek-ga','Union Furnace (Diamond Furnace) on Stamp Creek','Cartersville','ga','industry','ruins',34.27116,-84.67972,'area','view','hike','','1852–1880s',
  'Built in 1852 on Stamp Creek, one of about ten furnaces put up within ten miles of each other in what was then Cass County. It was also called Ford\'s Fire-Eater after Daniel S. Ford and his son, who ran it in the 1850s; an 1859 guide lists it as a cold-blast charcoal furnace about 30 feet high, which in 1856 made 536 tons in 33 and a half weeks. In 1862 the Fords sold it to the Novelty Iron Works Company, and John Withers ran it in the war; Willard P. Ward bought it in 1876 and, by one account, made the first ferromanganese here from local ore in 1874, and John Erskine bought it in 1880.',
  'Accounts differ on its state: a Waymarking page calls it fairly well preserved, while a Georgia furnace researcher who notes that the Stamp Creek furnaces are often confused with one another says the centre has fallen into rubble, leaving three corners and three stretches of wall, the up-slope wall the largest. It stands high above the creek; an 1857 report says its cold-air main ran 50 yards up the hill. The Etowah Valley Historical Society counts the remains of five furnaces along Stamp Creek and the Etowah River.',
  'Ford\'s Fire-Eater, deep in the Pine Log Mountain woods.',
  'Closed for now. The furnace is in the former Pine Log Wildlife Management Area, about 1.3 miles north of Stamp Creek Road and reached only on foot or by bike. The land is private: the owners did not renew the state\'s lease, and the Georgia Trust reported in 2026 that the Department of Natural Resources has agreed to buy 14,640 acres there for conservation and public recreation, expected to reopen in spring 2027. Do not go in until the state opens it.',
  [['Waymarking: Union Furnace, Cartersville','https://www.waymarking.com/waymarks/WM4A02_Union_Furnace_Cartersville_GA'],['Union Furnace, Diamond Furnace (be-roberts.com)','https://www.be-roberts.com/se/ruins/union/union.htm'],['Georgia Trust: Pine Log Mountain (Places in Peril)','https://www.georgiatrust.org/places-in-peril/pine-log-mountain/'],['Etowah Valley Historical Society: Hills of Iron','https://evhsonline.org/preservation/past-projects/hills-of-iron']],
  conf='mixed', brick='?'),

# ---------------- Texas ----------------
N('new-birmingham-furnaces-tx','New Birmingham iron furnace ruins (Tassie Belle and Star and Crescent)','Rusk','tx','industry','ruins',31.77777,-95.12048,'area','view','walk','','1888–1890s',
  'Anderson Blevins, a sewing machine salesman from Alabama, saw the iron ore round Rusk and in 1887 set out to build a second Birmingham; with his brother-in-law W. H. Hamman and Eastern money the Cherokee Land and Iron Company bought some 20,000 acres. Two 50-ton furnaces were built, the Tassie Belle, named for Blevins\'s wife, and the Star and Crescent, with a pipe works and a brick kiln, and New Birmingham was incorporated in 1889 with a hotel, banks, a depot and electric light. A financial panic in the 1890s broke the companies and the town emptied; the Historical Commission marker says the panic of 1883, the Wikipedia article puts the collapse in the 1890s.',
  'Wikipedia says the Tassie Belle Historical Park holds vestigial ruins of that furnace. A local paper in 2026 described pieces of the old furnaces and foundry and many old brick walls in the woods behind the marker, reached by an informal path, and a large cistern seen through a chain-link fence. The marker was put up in 1996.',
  'Texas\'s "Iron Queen of the Southwest", gone back to the pines.',
  'Texas Historical Commission marker on US 69 about 3 miles south of Rusk, on the right going south. Who owns the ruins behind it was not found; the path in is not an official trail, so keep to the marker unless you know the ground is open.',
  [[ 'Texas Historical Commission: Site of Tassie Belle and Star and Crescent Iron Ore Furnaces', THC+'5073006869'],['The East Texas Weekend: remnants of New Birmingham (2026)','https://www.theeasttexasweekend.com/2026/08/07/remnants-new-birmingham/'],W('New Birmingham, Texas')],
  conf='mixed', brick='?'),

N('nash-iron-works-marker-tx','Nash Iron Works marker (first iron furnace in Texas)','Jefferson','tx','industry','marker',32.82671,-94.61610,'area','public','drive','','1846–1860s',
  'Jefferson S. Nash came to this part of Marion County in 1846 and found iron ore, wood for charcoal and clay for moulds close together. The Historical Commission\'s marker calls his works the first iron furnace in Texas. It made farm tools, cooking pots and smoothing irons, and in the Civil War is said to have made cannonballs and perhaps guns; Nash struggled throughout for machinery, workers, money and transport.',
  'A state marker of 1965. It describes charcoal and ore being loaded into the furnace from a ridge behind it, but says nothing of any remains.',
  '',
  'Texas Historical Commission marker on FM 729, about 20 miles west of Jefferson. The pin is the Commission\'s recorded marker position.',
  [['Texas Historical Commission: Nash Iron Works', THC+'5315008075']],
  conf=None, brick='?', builder='Jefferson S. Nash', archw='Texas Historical Commission marker (1965): Jefferson S. Nash built the works after arriving in 1846'),

N('texas-civil-war-iron-works-marker-tx','Texas Civil War Iron Works marker','Jacksonville','tx','industry','marker',31.90728,-95.38605,'area','public','drive','','1863–1865',
  'The Chapel Hill Manufacturing Company set up an iron works here in 1863 to make the farm and kitchen tools the war had cut off, smelting native ore with Cherokee County limestone and charcoal from the hardwoods. Ore from the hilltop went into the stack and down to furnaces on lower ground. The crew included 100 enslaved people brought from Louisiana, and the works had sawmills, brickyards and a commissary that freighted goods from Mexico.',
  'A state marker of 1965. It does not say what is left at the site.',
  '',
  'Texas Historical Commission marker about 8 miles west of Jacksonville on the south side of US 79, west of County Road 3223 and Walnut Branch. The pin is the Commission\'s recorded marker position.',
  [['Texas Historical Commission: Texas Civil War Iron Works', THC+'5073006825']],
  conf=None, brick='?', builder='Chapel Hill Manufacturing Company', archw='Texas Historical Commission marker (1965): the Chapel Hill Manufacturing Co. set up the plant in 1863'),
]

PIN_NOTES={
 'scotia-iron-furnace-stack-mo':'Wikipedia infobox point (the Register list point is about 180 m south); the aerial shows only bare woods at the foot of a slope by a creek, and the bare-ground LiDAR a small mound beside the pin, so the stack was not seen and the pin is approximate.',
 'ozark-iron-furnace-stack-mo':'Wikipedia infobox point, on a gravel drive between houses, a pond and the railroad; the stack was not seen on the aerial, but the bare-ground LiDAR shows a small square mound about 86 m south-southeast (37.91485, -91.93070) that may be it, so the pin is approximate.',
 'pilot-knob-iron-furnace-marker-mo':'HMdb marker position (37 37.316 N, 90 38.128 W); the aerial shows it at the roadside where Highway 221 bends east of the railroad.',
 'moratock-iron-furnace-nc':'OpenStreetMap historic ruin point for Moratock Iron Furnace; the aerial shows trees between the park road and the Dan River, with the park lot 23 m east, and the stack itself is hidden by leaves.',
 'endor-iron-furnace-nc':'OpenStreetMap ruin point for Endor Iron Furnace; the aerial shows a small square structure with a pale top in a clearing in the woods above the Deep River, on the state nature preserve, which is taken to be the furnace.',
 'madison-derr-iron-furnace-nc':'Placed near corner A of the Register boundary given in the nomination, at the south end of Madison Furnace Trail on Leepers Creek; the aerial shows unbroken woods, so the stack was not seen and the pin is approximate.',
 'vesuvius-furnace-nc':'Wikipedia infobox point, which falls on the Graham house itself on the aerial; the furnace ruin was not seen and its spot on the property is not known.',
 'hills-iron-works-marker-sc':'HMdb marker position (35 2.877 N, 81 5.94 W); the aerial shows the east roadside of a four-lane road among trees; the marker itself was not seen.',
 'union-furnace-stamp-creek-ga':'Waymarking coordinates (34 16.270 N, 84 40.783 W), which agree with its UTM figures; the aerial shows pine and hardwood forest between old woods roads, and the furnace was not seen.',
 'new-birmingham-furnaces-tx':'Texas Historical Commission marker UTM (15, 299207 E, 3517761 N) converted to degrees; the aerial shows it on the divided US 69 beside the railroad, with woods on both sides where the ruins are; the ruins were not seen.',
 'nash-iron-works-marker-tx':'Texas Historical Commission marker UTM (15, 348715 E, 3633233 N) converted to degrees fell on a small white-roofed building; moved 13 m east to the edge of the paved road beside it, which is taken to be FM 729; the marker itself was not seen.',
 'texas-civil-war-iron-works-marker-tx':'Texas Historical Commission marker UTM (15, 274369 E, 3532643 N) converted to degrees; the aerial shows the south shoulder of US 79 with woods behind; the marker itself was not seen.',
}
