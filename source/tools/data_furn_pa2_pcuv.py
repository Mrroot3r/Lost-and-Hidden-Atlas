# Iron furnaces of Pennsylvania, a second batch: stone stacks and ironworks of the charcoal and early anthracite and coke
# era in the Bald Eagle Valley (Curtin), the Cumberland Valley (Boiling Springs), the Lehigh Valley (Lock Ridge), the
# Laurel Highlands and Fayette County (Wharton, Alliance, Mount Vernon), the lower Susquehanna (Codorus), Path Valley
# (Carrick), Clarion County (Helen), the Swatara (Swatara Furnace), the Delaware (Durham), the Conestoga (Poole Forge),
# the Allegheny (Brady's Bend) and the Tulpehocken valley (Robesonia). Read from the National Register records, Wikipedia,
# the owners' and county tourism pages, the Lehigh County park page, the Curtin Village season leaflet, county newspapers
# and local history writers.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]

BATCH={'key':'furn_pa2_pcuv','label':'Iron furnaces, Pennsylvania (second batch)','added':'2026-12-11 13:04'}

PLACES=[
N('curtin-village-eagle-ironworks-pa','Curtin Village (Eagle Ironworks)','Boggs Township','pac','industry','standing',40.97385,-77.74127,'site','open','drive','','1810–1921',
  'Roland Curtin, father of the Civil War governor Andrew Gregg Curtin, and Miles Boggs founded the ironworks and its village on Bald Eagle Creek; the Register record and Wikipedia give 1810, and a travel writer gives a forge in 1808 with a furnace a few years later. The Eagle Furnace stack standing now dates from 1847 (Wikipedia). The Curtin family ran the iron plantation until 1921, when the works closed. The Pennsylvania Historical and Museum Commission owns it, and the Roland Curtin Foundation, a volunteer group, runs it.',
  'The Register district counts 18 buildings and three structures: the ironmaster\'s mansion of about 1830, a late Victorian house, the 1847 Eagle Furnace stack, the remains of a grist mill, workers\' houses and an overgrown canal basin. A travel writer says the stone furnace is original and the sheds round it were rebuilt; a 2016 newspaper story names the blast house, casting house, charging house, bridge house and tuyere shed, and says tours take in two floors of the 15-room mansion. A log cabin and a gallery open in the season.',
  'The governor\'s family iron village, still standing round its stack.',
  'Curtin Village at Eagle Ironworks, 251 Curtin Village Road, Howard, off U.S. 220 between Milesburg and Howard. Owned by the Pennsylvania Historical and Museum Commission and run by the Roland Curtin Foundation. The foundation\'s 2026 season leaflet gives guided tours on Sundays beginning at 2 p.m. and self-guided tours all year; a travel writer gives the tour Sundays as the second and fourth of each month, June to September, admission free with donations. Parking was not checked.',
  [W('Curtin Village'), NR('71000687','Curtin Village'), ['Curtin Village 2026 season leaflet (Roland Curtin Foundation)','https://www.curtinvillage.com/uploads/1/3/3/0/133013298/curtin_season_2026__final_review.pdf'], ['Curtin Village at Eagle Ironworks (Uncovering PA)','https://uncoveringpa.com/curtin-village-at-eagle-ironworks'], ['Eagle Ironworks at Curtin Village is a historical gem (StateCollege.com, 2016)','https://www.statecollege.com/articles/community/eagle-ironworks-at-curtin-village-is-a-historical-gem/']],
  conf='mixed', brick='?', hours='Guided tours on Sundays at 2 p.m., June to September (second and fourth Sundays); grounds self-guided all year',
  builder='Roland Curtin; Miles Boggs', archw='Wikipedia: the village was founded by Roland Curtin, Sr. and Miles Boggs'),

N('carlisle-iron-works-furnace-boiling-springs-pa','Carlisle Iron Works furnace','Boiling Springs','pac','industry','ruins',40.14812,-77.12356,'exact','public','walk','','1760–',
  'John Rigbie and Company started the Carlisle Iron Works at Boiling Springs about 1760 to 1762, damming the springs into what is now Children\'s Lake to drive it. Michael Ege, a German-born ironmaster who came to run four iron works in the district, was running it by the early 1770s and built his mansion above the lake about 1780. The works cast firebacks, stove plates and other ironware, and during the Revolution munitions, cannon and shot. When the works closed was not found.',
  'The restored stone stack of the charcoal blast furnace stands in a small municipal park in the village, on the Appalachian Trail. Within a short walk are the Ege mansion on its terraced hill (a private house, with a portico of about 1930), the low limestone iron works stables of 1827 above the forge site (now apartments), the springs and Children\'s Lake. The village is a Register historic district.',
  'A furnace that made cannon for the Revolution, by a lake of boiling springs.',
  'In the village of Boiling Springs, Cumberland County; the area round the furnace is a municipal park (Cumberland Valley walking-tour leaflet). A mapped lot, Boiling Springs Recreation Parking, is beside the furnace park. The Ege mansion and the old stables are private homes: look from the road.',
  [W('Boiling Springs Historic District'), ['Carlisle Iron Works (U.S. Army Heritage and Education Center)','https://www.armyheritage.org/?p=18685'], ['Walk around Boiling Springs (Cumberland Valley walking-tour leaflet)','https://res-3.cloudinary.com/simpleview/image/upload/v1/clients/cumberland/walk_around_boiling_springs_c87c5395-a01f-03ab-7608181be7d58135.pdf']],
  conf=None, th=[40.14785,-77.12418], thn='Boiling Springs Recreation Parking, beside the furnace park', brick='?',
  builder='John Rigbie and Company', archw='U.S. Army Heritage and Education Center: the works were established around 1760 to 1762 by John Rigbie and Company'),

N('lock-ridge-furnace-alburtis-pa','Lock Ridge Furnace','Alburtis','pane','industry','ruins',40.50848,-75.59388,'site','public','walk','','1868–1921',
  'The Lock Ridge Iron Company built its first furnace here in 1868, beside the Catasauqua and Fogelsville Railroad; the Thomas Iron Company took it over the next year and added a second, numbering them 7 and 8. They burned anthracite with a hot blast, the method David Thomas had brought to America in 1839, and were said to be the last anthracite iron furnaces working in the country; the stacks were rebuilt in 1914 and 1915 to burn coke. Iron was last made in 1921. The scrap buyer took the buildings but left the masonry, and the Butz family later gave the land to Lehigh County, which opened it as a park in 1976.',
  'The stone furnace structures and their arches remain, with outdoor exhibits on how the iron was made and numbered signs for a self-guided walk (county park page). The park also has a picnic pavilion, a ball field and fishing in Swabia Creek. The museum part is run by the Lehigh County Historical Society; the inside of the buildings was not checked.',
  'The last anthracite iron furnaces in America, now a county park.',
  'Lock Ridge Park, 525 Franklin Street, Alburtis, owned by Lehigh County; the Lehigh County Historical Society gives the tours. County park page: outdoor tours 1 to 4 p.m. on Saturdays and Sundays from May to September, and the signed self-guided tour at any time; a permit is needed for weddings, photo sessions and events. The park\'s daily hours were not given on the page read; parking was not checked (the aerial shows a lot by the park road).',
  [W('Lock Ridge Park'), NR('81000547','Lock Ridge Furnace Complex'), ['Lock Ridge Park (Lehigh County)','https://lehighcounty.org/departments/parks-and-recreation/our-parks/lock-ridge-park'], ['Alburtis Lock Ridge Historical Society (Lehigh Valley history sites)','https://lvhistory.org/historic-sites/alburtis-lock-ridge-historical-society/']],
  conf=None, brick='?', hours='Outdoor tours Saturday and Sunday 1 to 4 p.m., May to September; signed self-guided walk at any time',
  builder='Lock Ridge Iron Company', archw='National Register record names the Lock Ridge Iron Co.; Wikipedia: the first furnace was built in 1868 by the Lock Ridge Iron Company'),

N('wharton-furnace-pa','Wharton Furnace','Wharton Township','paw','industry','standing',39.82567,-79.6381,'exact','public','drive','','1837–1873',
  'Congressman Andrew Stewart began this charcoal blast furnace in 1837 and put it in blast in 1839. Wikipedia and the Register give it as out of blast by 1850; two local writers say it was fired again in the Civil War to make cannonballs and ran until 1873. The stone stack measures 33 feet wide, 31 deep and 31 high. The state forestry bureau restored it in 1962.',
  'The restored stone stack stands at the meeting of Wharton Furnace Road and Shephard Road, in Forbes State Forest. Writers who visited call it one of the best restored furnaces of its kind.',
  'A congressman\'s furnace in the state forest, fired again for Civil War shot.',
  'Forbes State Forest (Pennsylvania Bureau of Forestry), on Wharton Furnace Road south of U.S. 40 east of Uniontown, at Shephard Road. State forest land is open to the public; no forest page could be read for rules, and parking was not checked.',
  [W('Wharton Furnace'), NR('91001143','Wharton Furnace'), ['Two restored Fayette County iron furnaces (Coal and Coke blog)','https://coalandcoke.blogspot.com/2017/09/two-restored-fayette-county-iron.html'], ['Wharton Furnace (Interesting Pennsylvania)','https://www.interestingpennsylvania.com/2018/10/wharton-furnace-nicely-restored-iron.html']],
  conf='mixed', brick='?',
  builder='Andrew Stewart', archw='Wikipedia and two local writers: built by Congressman Andrew Stewart'),

N('alliance-furnace-pa','Alliance Furnace','Perry Township','paw','industry','ruins',40.1125,-79.7175,'area','public','hike','','1789–1802',
  'Part of the first large ironworks west of the Appalachians, built in 1789 on Jacobs Creek; Wikipedia says it went into blast in 1792, a hiker\'s account says it was first fired in November 1789, and it closed in 1802. It made bar iron, weights, kettles and smoothing irons, and shot and shell for Fort Pitt during the Northwest Indian War. The stone furnace measures 25 feet square and stands 15 feet high, with a stone charcoal house on the same ground.',
  'Ruins in the woods along Jacobs Creek. A hiker in 2020 found the charcoal house the plainest thing left: two stone walls, the front one over 15 feet high and two to three feet thick, against a cliff, with a retaining wall across the path. The furnace itself is a low mound of squared stones, easy to walk past, with some of its glazed inner lining showing at the top.',
  'The first iron furnace west of the mountains, half hidden on game lands.',
  'State Game Lands 296 (Pennsylvania Game Commission), on Jacobs Creek near Perryopolis at the Fayette and Westmoreland line. The hiker parked at a game lands gate and walked about a mile and a half down a dirt road to the creek. Game lands are open to the public; hunting seasons apply (wear orange in season). A state historical marker of 1946 stands for it.',
  [W('Alliance Furnace'), NR('91001130','Alliance Furnace'), ['Walkin\' into the past (Bookman blog, 2020)','https://bookman56.blogspot.com/2020/08/walkin-into-past.html']],
  conf='mixed', brick='?'),

N('mount-vernon-furnace-pa','Mount Vernon Furnace','Bullskin Township','paw','industry','standing',40.096,-79.50967,'exact','view','drive','','1795–1825',
  'Isaac Meason built this charcoal furnace on Eutsey Road; Wikipedia gives it as built in 1795, rebuilt in 1801 and out of blast in 1825, and a 2004 newspaper story gives it as built between 1795 and 1800 and blown out in 1830, with a brick inside dated 1801. Its iron went by boat down the Youghiogheny from Connellsville. The Bullskin Township Historical Society was given the 1.6-acre lot and a stone cottage by the Eutsey heirs in 2003 and has been restoring it since.',
  'The stone stack, 24 feet square and 30 high in the Register record (a 33-foot landmark in the newspaper), has been restored by the society, with a casting shed, a water wheel and a picnic shelter (local writer, 2018). The society keeps a small museum there with limited hours.',
  'An 1801 date brick inside a restored Fayette County stack.',
  'Owned by the Bullskin Township Historical Society, on Eutsey Road off Route 982 north of U.S. 119 (turn onto Park Road). Hours of the museum were not found; look from the road or on a visit the society arranges. Parking was not checked.',
  [W('Mount Vernon Furnace'), NR('91001127','Mount Vernon Furnace'), ['Group focuses on restoring Mount Vernon iron ore furnace (Herald-Standard, 2004)','https://www.heraldstandard.com/news/2004/apr/27/group-focuses-on-restoring-mount-vernon-iron-ore-furnace/'], ['Mt. Vernon Furnace (Interesting Pennsylvania)','https://www.interestingpennsylvania.com/2018/09/mt-vernon-furnace.html'], ['Two restored Fayette County iron furnaces (Coal and Coke blog)','https://coalandcoke.blogspot.com/2017/09/two-restored-fayette-county-iron.html']],
  conf='mixed', brick='?',
  builder='Isaac Meason', archw='Wikipedia and the Herald-Standard (2004): built by Isaac Meason'),

N('codorus-furnace-pa','Codorus Furnace (Hellam Forge)','Hellam Township','pae','industry','ruins',40.05131,-76.65756,'site','public','walk','','1765–1850',
  'Iron was worked at the mouth of the Codorus Creek from 1765, when Hellam Forge was set up; the furnace was once owned by James Smith of York, a signer of the Declaration of Independence, and cast cannon balls in the Revolution and the War of 1812. The Register dates the furnace that stands to about 1836 and the forge to 1800, while the Susquehanna Riverlands page gives the furnace as erected in 1765. Work ended in 1850.',
  'The stone stack is 30 feet square at the base and about 30 feet high, with the remains of a brick hot blast stove on top. The district also holds a charcoal house, ruined workers\' houses, the stuccoed stone ironmaster\'s house and furnace office of about 1780 (nine bays long) and the forge site. Steps and railings built by an Eagle Scout in 2023 and 2024 lead up behind the furnace to the charcoal house and into Susquehanna Riverlands State Park.',
  'A Declaration signer\'s furnace that cast shot for two wars.',
  'Owned and kept by the Conservation Society of York County, 4045 Furnace Road, Mount Wolf (Hellam Township), at Furnace Road and River Farm Road. The trail behind joins Susquehanna Riverlands State Park. Hours and parking were not checked; the ironmaster\'s house was not checked as open.',
  [W('Codorus Forge and Furnace Historic District'), NR('91001132','Codorus Forge and Furnace Historic District'), ['Codorus Furnace (Susquehanna Riverlands)','https://susquehannariverlands.com/history-culture/heritage-sites-museums/codorus-furnace']],
  conf='mixed', brick='?'),

N('carrick-furnace-pa','Carrick Furnace','Metal Township','pac','industry','standing',40.01952,-77.87599,'exact','public','drive','','1828–1884',
  'General Samuel Dunn built this charcoal furnace in Path Valley in 1828. Work stopped in 1837 and the property was sold in 1843; Wikipedia says it was leased to Witherow and Walker in 1850 and converted to hot blast with a steam blowing engine in 1879, and the county tourism page puts the lease in 1879. It went out of blast in 1884, was given to the Franklin County Historical Society in 1935, and was deeded to the Path Valley Historical Society in February 2020.',
  'The limestone stack, 30 feet square at the base and 30 high, still has its 1879 Peter L. Weimer steam blowing engine and boilers, rare survivals, with the charging ramp and the foundations of the engine house and cast house. Volunteers have cleared the site and added a driveway and parking.',
  'A stack that kept its 1879 steam blowing engine.',
  'Owned by the Path Valley Historical Society, beside Route 75 (Path Valley Road) north of Metal. Volunteers added a drive and lot so visitors can see it (county tourism page); no hours were given for the furnace. The society\'s museum is at 19483 Spring Run Road, Spring Run, open Wednesdays 2 to 5 p.m.',
  [W('Carrick Furnace'), NR('91001133','Carrick Furnace'), ['Path Valley Historical Society and Carrick Furnace (Explore Franklin County)','https://www.explorefranklincountypa.com/tourism-partner-spotlight-path-valley-historical-society-carrick-furnace']],
  conf='mixed', th=[40.0194,-77.87575], thn='Carrick Furnace lot on Path Valley Road (Route 75)', brick='?',
  builder='Samuel Dunn', archw='Wikipedia and Explore Franklin County: built in 1828 by General Samuel Dunn'),

N('helen-furnace-pa','Helen Furnace','Highland Township','paw','industry','standing',41.28601,-79.3207,'exact','public','drive','','1845–1857',
  'Robert Barber built this cold blast charcoal furnace in Clarion County; the county tourism listing gives 1845, and SAH Archipedia says it worked until 1857. Its name is said to be a corruption of Hieland, or Highlander, after a Scottish first settler, and it is also called Highland or Hieland Furnace.',
  'A stone stack about 32 feet tall, shaped like a cut-off pyramid, with a good interior and rebuilt wooden scaffolding that shows how it was loaded from above. SAH Archipedia calls it the most accessible and best kept of Clarion County\'s surviving stone furnaces.',
  'The best kept of Clarion County\'s stacks, with its loading scaffold rebuilt.',
  'Helen Furnace Park, on White Oak Drive near Clarion (county tourism listing). A small mapped lot is on White Oak Drive beside the stack. Who manages the park and its hours were not checked.',
  [W('Helen Furnace, Pennsylvania'), ['Helen Furnace (SAH Archipedia)','https://sah-archipedia.org/buildings/PA-01-CL11'], ['Helen Furnace Park (Discover Clarion County)','https://discoverclarioncounty.com/listing/helen-furnace-park/']],
  conf=None, th=[41.28616,-79.32077], thn='Lot on White Oak Drive at Helen Furnace Park', brick='?',
  builder='Robert Barber', archw='SAH Archipedia: built by Robert Barber'),

N('swatara-furnace-pa','Swatara Furnace','Pine Grove Township','pane','industry','ruins',40.54306,-76.49083,'site','public','walk','','1830–1853',
  'The first charcoal furnace in Schuylkill County, built about 1830 on Mill Creek by Dr. George N. Eckert, a Whig congressman, and Simeon Guilford, a civil engineer. It used the hot blast and made about 1,200 tons a year from ore hauled 70 miles from Chestnut Hill near Columbia and 32 miles from Lebanon. Wikipedia gives 1853 for the end of furnace work, and the 1991 state report for the Register about 1860, and it became a forge and foundry where Swatara stoves were cast.',
  'The 200-acre Register district holds the furnace of 1830, a stone dam breast of about 1850, the ironmaster\'s mansion, a barn, a stone foreman\'s house and a stone workers\' double house. The mansion was sold in 2020 and is a private home. In 2016 the Lebanon City Authority, Swatara State Park, the Pine Grove Historical Society, the Game Commission and local sporting clubs began a joint effort to protect and restore the forge.',
  'Schuylkill County\'s first charcoal furnace, later a stove foundry.',
  'On Old Forge Road east of the Lebanon Reservoir; the public land map shows State Game Lands 211 at the furnace. The ironmaster\'s mansion and houses are private: look from the road. Parking and the condition of the stack were not checked on a page of its own.',
  [W('Swatara Furnace'), NR('91001140','Swatara Furnace')],
  conf='mixed', brick='?',
  builder='George N. Eckert; Simeon Guilford', archw='Wikipedia: established around 1830 by Dr. George N. Eckert and Simeon Guilford'),

N('durham-mill-furnace-pa','Durham Mill and Furnace','Durham Township','pae','industry','standing',40.57636,-75.22378,'exact','view','drive','','1727–1967',
  'Durham Furnace was built in 1727 and worked for about 70 years, owned by partners who included William Allen and James Logan; George Taylor, a signer of the Declaration of Independence, was one of its managers. In the Revolution it made cannon, shot and military gear, and the Durham boats built for the ironworks carried Washington\'s men across the Delaware in December 1776. The stone grist mill was built on the furnace foundations in 1820 and ground until 1967.',
  'The three-storey stone mill, with its overshot wheel inside, stands on the old furnace foundations, with a brick gambrel-roofed warehouse of 1912 that held the post office. A replica Durham boat sits in a pavilion on the green beside the Durham Post Office on Durham Road, open to view.',
  'Where the boats that crossed the Delaware with Washington were built.',
  'On Durham Road in Durham, Bucks County. Who owns the mill was not checked; look from the road. The Durham Historical Society (township building, 215 Old Furnace Road) offers interior visits by appointment and invites visitors to see the furnace remains.',
  [W('Durham Mill and Furnace'), NR('76001608','Durham Mill and Furnace'), ['Durham Furnace (National Iron and Steel Heritage Museum)','https://steelmuseum.org/pais300_exhibit_2017/durham_furnace.cfm'], ['Durham Historical Society (Lehigh Valley history sites)','https://lvhistory.org/?p=827']],
  conf=None, brick='?'),

N('poole-forge-narvon-pa','Poole Forge','Caernarvon Township','pae','industry','standing',40.13056,-75.97639,'exact','public','drive','','1779–',
  'An iron forge on the Conestoga, the second of three forges in Caernarvon Township and the fourth in Lancaster County. James Old and his wife Margaretta Davies, its first known owners, bought it in 1775. Caernarvon Township bought the 26-acre property in 2005 for a park, and Historic Poole Forge, a volunteer group, restores it with the township.',
  'The L-shaped ironmaster\'s mansion of brownstone and ironstone, its north part probably before 1779 and its south part 1779 to 1815, stands with the paymaster\'s building, a spring house, two tenant houses, the ruins of a lime kiln and the Pool Forge Covered Bridge of 1859. The park has a pavilion, a playground and picnic ground. The insides of the buildings were not checked.',
  'An ironmaster\'s house of brownstone and ironstone, now a township park.',
  'Historic Poole Forge park, Main Street (Route 23), Narvon, owned by Caernarvon Township; open dawn to dusk all year (Historic Preservation Trust of Lancaster County). Parking was not checked.',
  [W('Poole Forge'), NR('93000351','Poole Forge'), ['Hidden Treasures: Historic Poole Forge (Historic Preservation Trust of Lancaster County)','https://hptrust.org/?p=7419'], ['Historic Poole Forge Park (Visit PA)','https://www.visitpa.com/region/dutch-country-roads/historic-poole-forge-park']],
  conf=None, brick='?', hours='Park open dawn to dusk, all year'),

N('bradys-bend-iron-furnaces-pa','Brady\'s Bend Iron Company furnaces','Bradys Bend Township','paw','industry','ruins',40.99861,-79.62611,'site','public','walk','','1839–1873',
  'The Great Western Iron Works started here on the Allegheny in August 1839, put its first hot blast stone furnace in blast in 1840 and its rolling mill in January 1842, with a second furnace in 1845; it was the Brady\'s Bend Iron Company from 1844. It is credited with the first T-rails rolled west of the Alleghenies. Wikipedia gives the closing as 1873, a 2019 newspaper story as 1879, when fill was poured into the stacks.',
  'The ruins of two of the original four furnaces sit behind the township ball field, near the tennis court and township building: precision-cut stone blocks and fallen brick, long buried by the fill and by trees. Volunteers led by a township native began clearing brush round them in the 2010s.',
  'Where the first T-rails west of the Alleghenies were rolled.',
  'Behind the Brady\'s Bend ball field off Route 68, Bradys Bend Township, Armstrong County; the public land map shows the ball field as township ground. Who owns the furnace ruins was not found; keep off the stonework. Parking at the ball field was not checked.',
  [W('Bradys Bend Iron Company Furnaces'), NR('80003407','Bradys Bend Iron Company Furnaces'), ['Effort made to preserve furnaces (Butler Eagle, 2019)','https://www.butlereagle.com/?p=74546'], ['Brady\'s Bend Iron Works (Coal and Coke blog)','https://coalandcoke.blogspot.com/2016/04/bradys-bend-iron-works.html']],
  conf='mixed', brick='?',
  builder='Great Western Iron Works', archw='National Register record names the Great Western Iron Works; Wikipedia: established by the Great Western Iron Works in August 1839'),

N('robesonia-furnace-village-pa','Robesonia Furnace village','Robesonia','pae','town','standing',40.34278,-76.14056,'area','view','drive','','1794–1927',
  'George Ege established Robesonia (or Reading) Furnace in 1794, and a village of furnace workers grew round it. Bethlehem Steel bought it and pulled the furnace down in 1927. The Register district keeps 35 buildings and the furnace remains as an archaeological site.',
  'The furnace itself is gone; the village it made stands: workers\' houses of about 1825, stone, frame and slag-block duplexes of about 1845, 1890 and 1910, bungalows of 1913 to 1915, Ege\'s Georgian ironmaster\'s mansion of about 1807, the Second Empire George Taylor Mansion of about 1880, a log-and-stone furnace boarding house of about 1800, a miller\'s house, a creamery, an Italianate furnace office and a fire station of about 1910.',
  'An ironworks village that outlived its furnace, down to slag-block houses.',
  'Furnace Street, South Church and Freeman Streets and Mountain and East Meadow Avenues in Robesonia, Berks County. Private homes: look from the street.',
  [W('Robesonia Furnace Historic District'), NR('91001128','Robesonia Furnace Historic District')],
  conf=None, brick='?',
  builder='George Ege', archw='Wikipedia: the furnace was established in 1794 by George Ege'),
]

PIN_NOTES={
 'curtin-village-eagle-ironworks-pa':'OpenStreetMap point for the museum (the same as Wikipedia\'s); the leaf-off aerial shows the village road and buildings round it but the stack could not be picked out, so the pin stands for the village.',
 'carlisle-iron-works-furnace-boiling-springs-pa':'OpenStreetMap building mapped as the Carlisle Iron Works Furnace; the aerial shows a square stone block in the small park east of the lake at the ring.',
 'lock-ridge-furnace-alburtis-pa':'Wikipedia coordinate for Lock Ridge Park; the aerial shows the stone furnace ruins at the ring, south of the main furnace building.',
 'wharton-furnace-pa':'OpenStreetMap attraction point, matching Wikipedia\'s (the ArcGIS geocoder\'s point is 2.5 km off); the aerial shows the square stack and its shadow at the ring, beside the road junction.',
 'alliance-furnace-pa':'Wikipedia and Register list coordinate on State Game Lands 296; aerial and LiDAR show only wooded slope above Jacobs Creek, with a small clearing just south, so the pin is for the area.',
 'mount-vernon-furnace-pa':'OpenStreetMap building mapped as Mount Vernon Furnace, on Eutsey Road; the aerial shows a roofed square structure at the ring with houses to the south east.',
 'codorus-furnace-pa':'Geocoded address 4045 Furnace Road, beside the Wikipedia coordinate; the aerial shows a stone structure by the road bend at the ring.',
 'carrick-furnace-pa':'OpenStreetMap historic iron furnace point beside Route 75; the aerial shows the stack and its shadow at the ring, at the edge of the woods by the road.',
 'helen-furnace-pa':'OpenStreetMap ruins mapped as Helen Furnace on White Oak Drive; the aerial shows the square stack in a mown clearing (Helen Furnace Park) at the ring.',
 'swatara-furnace-pa':'Wikipedia and Register list coordinate; the aerial shows a small square structure in the trees at the ring beside a larger roofed building, on State Game Lands 211.',
 'durham-mill-furnace-pa':'Wikipedia coordinate, on the mill buildings beside Durham Road.',
 'poole-forge-narvon-pa':'Wikipedia coordinate, on the ironmaster\'s mansion; the covered bridge and creek show to the west.',
 'bradys-bend-iron-furnaces-pa':'Wikipedia and Register list coordinate, at the township ball field; the ruins lie in the trees behind it and were not picked out.',
 'robesonia-furnace-village-pa':'Wikipedia and Register list coordinate for the district, on a road through the village; the pin stands for the area.',
}
