# The smaller towns of Ontario County (Victor, Naples, Phelps, Bloomfield, West Bloomfield, Cheshire) and of Seneca County
# outside Seneca Falls and Waterloo (Tyre, Fayette, Lodi, Interlaken), New York: National Register listings the Atlas did not
# yet have. Cobblestone work (a railroad pumphouse, a general store, an insurance office of lake-washed stones, two farmhouses),
# a would-be town hall built for a railroad that never came, Naples's Civil War memorial hall, a firehouse with a jail in its
# cellar, the last cabin of a women's summer camp on Seneca Lake, and four churches.
# Read from Wikipedia, the National Register records, the Cobblestone Museum's catalogue of cobblestone structures, the Park
# Service's copies of two nominations (Phelps Town Hall, Queen's Castle), the Naples Historical Society, the Historic Valentown
# Museum, the Forest Service's Caywood Point page, the Freethought Trail, Owl Light News and a transcribed 1862 newspaper item.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def CM(page, t): return ['Cobblestone Museum catalogue: ' + t, 'https://www.cobblestonemuseum.org/CobblestoneStructuresCatalog/' + page]

BATCH={'key':'ontsen_xwef','label':'Ontario and Seneca county towns, New York','added':'2026-12-17 15:32'}

PLACES=[
N('valentown-hall-victor','Valentown Hall (Historic Valentown Museum)','Victor','wny','civic','standing',43.02566,-77.43608,'exact','open','drive','','1879',
  'In 1879 Levi Valentine and his brother Alanson built this hall of shops and meeting rooms on their grandfather Ichabod Town\'s crossroads farm, to be the heart of a new town, "Valentown", beside the line of the Pittsburgh, Shawmut and Northern Railroad. The railroad ran out of money before its tracks arrived, the town never came, and the hall was used by the Victor Grange and the neighbourhood and then left empty in the early 1900s. In 1940, when its owners were thinking of selling it for salvage, the local historian J. Sheldon Fisher bought it and filled it with his collection; it opened as a museum in 1950, and the Victor Historical Society has owned it since 1998.',
  look='A tall wooden-looking commercial block (Wikipedia calls it four stories, the museum five) that has hardly been altered since it was built: inside are the Grange meeting room, a general store, a bakery, harness, cobbler\'s and milliner\'s shops, a music school, a railroad and telegraph office and a third-floor ballroom still waiting for restoration, all filled with the collection. Tours climb stairs to every floor; the museum says it is not accessible beyond the first floor. Brick or wood walls not checked.',
  hook='A shopping plaza for a railroad town that never happened, frozen since 1879.',
  accn='Owned and run by the Victor Historical Society at 267 High Street, Victor, beside the Eastview Mall area. Guided tours only; bags and backpacks stay in the car. Season and tour times from the museum\'s tour page; private tours can be booked.',
  links=[W('Valentown Hall'), NR('97000425','Valentown Hall'), ['Historic Valentown Museum: tour information','https://historicvalentownmuseum.org/page.php/TourInfo'], ['Historic Valentown Museum: Valentown in brief','https://historicvalentownmuseum.org/page.php/valentownbrief']],
  conf='mixed', th=None, thn=None, brick='?', hours='First Sunday in June to last Sunday in September: tours at 1, 2 and 3 p.m., closing 4 p.m.'),

N('cobblestone-railroad-pumphouse-fishers','Cobblestone Railroad Pumphouse','Fishers','wny','rail','standing',43.00875,-77.46715,'exact','view','drive','stations','1845',
  'The Auburn and Rochester Railroad put up this little cobblestone pumphouse in the spring of 1845 to supply water to its steam locomotives at Fishers. By 1938 it was due to be pulled down as a relic that had outlived its use, and the Rochester Historical Society helped save it. It is one of about 101 cobblestone buildings in Ontario County, and the Town of Victor owns it.',
  look='A small building of rough, fairly large field cobbles of many colours. The Cobblestone Museum noted in November 2024 that black round metal plates and rods had been added to hold the walls together. Look from the roadside; interior not checked.',
  hook='An 1845 railroad water stop built of fieldstones, older than most railroad stations in the state.',
  accn='Town of Victor property at 7841 County Road 42 (Main Street) in the hamlet of Fishers. Look from the road; no opening hours known.',
  links=[W('Cobblestone Railroad Pumphouse'), NR('92000551','Cobblestone Railroad Pumphouse'), CM('Vic-3%20Railroad%20Pumphouse.htm','Vic-3, Railroad Pumphouse')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('felt-cobblestone-general-store-east-victor','Felt Cobblestone General Store','East Victor','wny','civic','standing',42.97477,-77.38129,'exact','view','drive','','about 1835–1970s',
  'Charles S. Felt built this cobblestone store at East Victor as a general store; the Register gives about 1835, the Cobblestone Museum 1836. After Felt died it was sold in 1841 to settle his debts, and from 1905 Barney Goldfarb\'s family ran it as a general store until the mid-1970s. Wikipedia says it was one of only five stores in New York licensed to sell coca wine, and it is one of only about 20 commercial cobblestone buildings in the state.',
  look='A two-story, three-bay building in the late Federal and early Greek Revival style, of irregular multi-coloured field cobbles, with living quarters upstairs. The Cobblestone Museum says it was last an antiques shop and is now closed. Interior not checked.',
  hook='A cobblestone country store that once sold coca wine.',
  accn='Privately owned, at 6452 Victor-Manchester Road (Route 96) at McMahan Road in East Victor. Look from the road; not open.',
  links=[W('Felt Cobblestone General Store'), NR('92000553','Felt Cobblestone General Store'), CM('Vic-1%20Cobblestone%20Ceramics.htm','Vic-1, Cobblestone Ceramics')],
  conf='mixed', th=None, thn=None, brick='no', hours='', builder='Charles S. Felt', archw='Cobblestone Museum catalogue: built in 1836 by Charles S. Felt as a general store'),

N('morgan-hook-and-ladder-naples','Morgan Hook and Ladder Company building','Naples','wny','civic','standing',42.61528,-77.40317,'site','open','drive','','1830–1928',
  'Simeon Lyon, a Vermonter among Naples\'s first settlers, built this as a house on Mill Street in 1830; it later became a boarding house nicknamed "The Beehive" and held town offices and a jail in its cellar. After an 1890 fire destroyed their firehouse and bell, the Morgan Hook and Ladder Company (named for John C. Morgan, a druggist who gave $75 for equipment) moved in, and by 1892 had added a tower at the east end for a new bell and for drying hoses. The firemen left in 1928 (Wikipedia says 1926); after shops and storage it stood empty, and the Naples Historical Society bought it in 1992 for $13,000, lifted the whole building to rebuild its foundation, and made it its headquarters.',
  look='A tall, plain three-story wooden building with the hose-drying and bell tower at one end, a formal Federal doorway high on the north side that was the house\'s first front door, and a wide pair of doors on a ramp for the fire apparatus. The 1891 McShane bell was taken down in 1958 and is gone. Inside are the society\'s archives and a house museum; the jail cells were in the basement.',
  hook='A house that became a firehouse, with a jail in the cellar and a hose tower on top.',
  accn='Naples Historical Society headquarters and archives at 22 Mill Street, behind the Main Street block. Open Thursday afternoons or by appointment, from the society\'s page.',
  links=[W('Morgan Hook and Ladder Company'), NR('95000668','Morgan Hook and Ladder Company'), ['Naples Historical Society: The Morgan Hook and Ladder Company building','https://www.naplesnyhistoricalsociety.org/post/the-morgan-hook-ladder-company-building'], ['Naples Historical Society: Morgan Hose building','https://www.naplesnyhistoricalsociety.org/morgan-hose-building']],
  conf='mixed', th=None, thn=None, brick='no', hours='Thursday 1 to 3 p.m., or by appointment'),

N('naples-memorial-town-hall','Naples Memorial Town Hall','Naples','wny','civic','standing',42.61722,-77.40056,'site','view','drive','','1872',
  'Naples sent 225 men to the Civil War, and instead of a statue the town voted 250 to 30 to build a hall in their memory; the Naples Historical Society says it is one of only two buildings in New York built as a Civil War memorial. The cellar was dug in May 1872, the masons began laying brick made by Charles Dunton at his yard on the Middlesex Road in June, the bell rang in September, the Grape Festival held its show inside in October and the hall was dedicated on November 16, 1872. It was the village\'s dance hall, theatre and basketball court until the war years; it was sold in 1947 for a shoe factory and then held a cabinet maker and passed through Security Trust, Widmer\'s Wine Cellars and the school district before the town took it back in 1972.',
  look='A two-story Italianate brick hall with a slate roof brought by steamboat from Canandaigua, a bell, and an upstairs hall with a stage and a large dance floor. It is used for the Grape Festival, Memorial Day speeches and other town events. Interior not checked.',
  hook='A town hall built instead of a soldiers\' monument, of bricks made down the road.',
  accn='Owned by the Town of Naples, at North Main and Monier Streets on what was the Moniers\' "circus lot". Look from the street; opening times not found.',
  links=[W('Naples Memorial Town Hall'), NR('96000482','Naples Memorial Town Hall'), ['Naples Historical Society: A history of Naples Memorial Town Hall','https://www.naplesnyhistoricalsociety.org/post/a-history-of-naples-memorial-town-hall']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='A. J. Warner & Co.; Seymour H. Sutton', builder='E. W. Buck',
  archw='Wikipedia names A. J. Warner & Company of Rochester as the designers; the National Register record (Sutton, Seymour H.; Buck, E.W.) and the Naples Historical Society say the grocer Seymour H. Sutton designed it and E. W. Buck of Naples held the building contract'),

N('phelps-town-hall','Phelps Town Hall','Phelps','wny','civic','standing',42.95732,-77.05723,'exact','view','drive','','1849; rebuilt 1912–1913',
  'Built of cut sandstone in 1849 by John Bloomer and Sons, with two small shops on the ground floor and a hall above where Susan B. Anthony, Stephen A. Douglas and Horace Greeley spoke. A fire in 1911 gutted it and took its wooden bell tower, leaving only the stone shell; J. Foster Warner and Fred Shaw rebuilt it in 1912 and 1913 with town offices below, an auditorium and stage above and a new clock tower. It is still the town and village hall; the clock tower was taken down, restored for nearly $150,000 and lifted back onto the new roof in July 2023.',
  look='A two-story sandstone building, the front of dressed stone in level courses and the sides and back of random ashlar, with four tall fluted Ionic pilasters, an entrance porch with fluted Doric columns set between walls, large many-paned windows and the clock tower with paired fluted Corinthian columns. The stage is gone; the old town jail, with its iron window bars, is in the basement.',
  hook='A sandstone town hall that kept its walls through a fire and got a temple front.',
  accn='Town and village offices at 79 Main Street, Phelps. Look from Main Street; office hours not checked.',
  links=[W('Phelps Town Hall'), NR('96000485','Phelps Town Hall'), ['National Register nomination: Phelps Town Hall (National Archives copy)','https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/96000485.pdf'], ['Finger Lakes 1: Clock tower refurbished in Phelps (2023)','https://www.fingerlakes1.com/2023/07/07/clock-tower-refurbished-in-phelps/']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='J. Foster Warner', builder='John Bloomer & Son; Fred Shaw',
  archw='National Register nomination: built 1849 by John Bloomer and Sons; the 1912 rebuilding by J. Foster Warner and Fred Shaw; the record lists Bloomer, John, & Son and Warner, J Foster'),

N('st-johns-episcopal-church-phelps','St. John\'s Episcopal Church (Phelps Arts Center)','Phelps','wny','worship','standing',42.95661,-77.0577,'exact','view','drive','','1849–1967',
  'A Gothic Revival church of 1849, a country example of the "English parish church" movement that began with St. James the Less in Philadelphia; the National Register record names Maj. David B. Douglass as its designer. The chancel was lengthened in 1897 and the tower added in 1905. The congregation joined St. John\'s in Clifton Springs in 1967, and the building now houses the Phelps Arts Center.',
  look='The church with its 1905 tower and a meeting room and office wing of 1954. Wall material and interior not checked.',
  hook='',
  accn='Phelps Arts Center, 15 Church Street, Phelps. Look from the street; the arts center\'s own hours were not read.',
  links=[W("St. John's Episcopal Church (Phelps, New York)"), NR('78001892',"St. John's Episcopal Church")],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='David B. Douglass', archw='National Register record: architect Douglass, Maj. David B.'),

N('harmon-cobblestone-farmhouse-phelps','Harmon Cobblestone Farmhouse and Cobblestone Smokehouse','Phelps','wny','landmark','standing',42.99234,-77.12428,'exact','view','drive','','1842',
  'Charles Harmon built this Greek Revival farmhouse in 1842 of lake-washed red cobblestones, with a cobblestone smokehouse beside it. The Cobblestone Museum calls it well preserved.',
  look='A two-story house faced on the front and sides with smooth, rounded red cobbles, five rows to each corner block on the front and four on the sides, with square-cut, tooled stone quoins; the back is of rougher stones of mixed colours. The small cobblestone smokehouse stands on the property. A private home: look from Smith Road.',
  hook='A farmhouse of red lake cobbles, with a cobblestone smokehouse to match.',
  accn='Private home at 983 Smith Road, north of the village of Phelps. Look from the road only; do not go up the drive.',
  links=[NR('92000552','Harmon Cobblestone Farmhouse and Cobblestone Smokehouse'), CM('Phe-3%20Cargill.htm','Phe-3, Cargill')],
  conf=None, th=None, thn=None, brick='no', hours='', builder='Charles Harmon', archw='Cobblestone Museum catalogue: built by Charles Harmon of lake-washed red cobblestones in 1842'),

N('ontario-livingston-mutual-insurance-office-west-bloomfield','Ontario and Livingston Mutual Insurance Office','West Bloomfield','wny','civic','standing',42.90605,-77.53709,'exact','view','drive','','1841',
  'A small office built in 1841 for the Ontario and Livingston Mutual Insurance company, of rounded, washed stones brought from Lake Ontario. It is one of only about 20 commercial buildings known to have been built of cobblestones.',
  look='A cobblestone office with an oval in the gable naming the company and the year 1841. Look from Routes 5 and 20; interior not checked.',
  hook='An 1841 insurance office built of Lake Ontario cobbles, with its name in the gable.',
  accn='Privately owned, at 9018 Main Street (Routes 5 and 20) in West Bloomfield, just east of Route 65. Look from the road.',
  links=[W('Ontario and Livingston Mutual Insurance Office'), NR('08001078','Ontario and Livingston Mutual Insurance Office'), CM('Wbl-2%20Insurance%20Office.htm','Wbl-2, Insurance Office')],
  conf=None, th=None, thn=None, brick='no', hours='',
  stone='Ont. & Liv. Mutual Insurance Office, AD 1841', stonew='Cobblestone Museum catalogue, which quotes the oval in the gable'),

N('st-bridgets-church-bloomfield','St. Bridget\'s Roman Catholic Church Complex','Bloomfield','wny','worship','standing',42.90056,-77.4325,'site','view','drive','','1866–1942',
  'An Irish Catholic parish complex in Bloomfield: a brick church of 1874 and 1875 in a late Victorian mix of restrained Italianate and Romanesque Revival, a Colonial Revival rectory of 1897 and a carriage barn of 1904. Its six-acre cemetery holds burials from 1866 to 1942. The National Register record names Neenan Brothers as the builders.',
  look='The brick church with a square wooden bell tower; the two-and-a-half-story frame rectory with a verandah on Doric columns; the carriage barn behind it; and the cemetery. Interior not checked.',
  hook='',
  accn='Parish property at 15 Church Street, between Church and Michigan Streets in Bloomfield. The cemetery is church ground; look from the street. Mass times not checked.',
  links=[W("St. Bridget's Roman Catholic Church Complex (Bloomfield, New York)"), NR('92001052',"St. Bridget's Roman Catholic Church Complex")],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Neenan Bros.', archw='National Register record: architect Neenan Bros.'),

N('st-peters-episcopal-church-bloomfield','St. Peter\'s Episcopal Church','Bloomfield','wny','worship','standing',42.90029,-77.4242,'exact','view','drive','','1871',
  'A small Carpenter Gothic church built in 1871, of board and batten, 67 feet by 27. The National Register record names S. P. Hastings as its architect and gives 1890 as a second date.',
  look='A steep gable roof laid with coloured slates in a diamond pattern, and a square corner bell tower with a pyramid spire. Interior not checked.',
  hook='',
  accn='At 44 Main Street, Bloomfield. Look from the street; services not checked.',
  links=[W("St. Peter's Episcopal Church (Bloomfield, New York)"), NR('96001389',"St. Peter's Episcopal Church")],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='S. P. Hastings', archw='National Register record: architect Hastings, S.P.'),

N('knights-of-the-maccabees-hall-cheshire','Knights of the Maccabees Hall (Cheshire Meeting Hall)','Cheshire','wny','civic','standing',42.82194,-77.32762,'site','view','drive','','1898',
  'The Knights of the Maccabees, a fraternal insurance order whose Cheshire chapter began in 1895, built this hall on the hamlet\'s main street in 1898 and opened it with a dance. It held suppers, masquerade balls, plays by the Cheshire Dramatic Club and, in the 1920s, vaudeville; a Grand Army of the Republic post met here too, and the Cheshire Grange bought it in 1920. From 1970 it was an antiques shop for about 30 years, then stood empty with a failing roof until the Cheshire Community Action Team, formed in 2005, began restoring it as a theatre and meeting hall.',
  look='A frame hall a story and a half high, 36.6 by 65 feet, with a front gable and clapboard walls on a stone and concrete foundation. Owl Light News (2018) says a steel beam now runs its length, the old ticket counter is to be restored, and basement boards with 1920s graffiti were numbered so they can go back in place. Interior not checked.',
  hook='A crossroads theatre built by an insurance lodge, with 1920s graffiti saved board by board.',
  accn='At 4270 Route 21 in Cheshire, south of Canandaigua. Look from the road; events and opening times not checked.',
  links=[W('Knights of the Maccabees Hall'), NR('13000371','Knights of the Maccabees Hall'), ['Owl Light News: The magic of the old, the promise of the new (2018)','https://owllightnews.com/?p=2037']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('queens-castle-fossenvue-lodi','Queen\'s Castle (Camp Fossenvue)','Lodi','cny','inst','standing',42.55171,-76.88158,'exact','public','hike','','about 1881',
  'Camp Fossenvue, named from the letters of "seven of us", was a summer camp on Seneca Lake begun in 1875 by Anne Fitzhugh Miller, her mother the suffragist Elizabeth Smith Miller and friends from their Geneva estate, where liberal-minded young women camped, debated and did as they pleased; Susan B. Anthony, Elizabeth Cady Stanton and the bird painter Louis Agassiz Fuertes came. The Queen\'s Castle, the camp\'s largest building, was put up by the campers about 1881 to a design by Arthur Nash (the Register form); the Freethought Trail says Miller was given it as a birthday present in 1899. The camp closed in 1901 (the Forest Service says it occupied the point until 1908); Elmira\'s Boy Scouts ran Camp Seneca here from 1924 to 1989, and the land became part of the Finger Lakes National Forest in 1996.',
  look='A one-room cabin about 18 feet square under a steep hipped roof whose flared eaves make a porch held up on tree trunks, with diagonal plank walls and a big stone fireplace whose rustic chimney is set with Seneca Lake geodes. The Freethought Trail says a 2004 restoration found Miller\'s initials carved in the mantel. The Forest Service says it can be seen but not entered; the abandoned Scout camp buildings stood derelict in 1999.',
  hook='The last cabin of a nineteenth-century women\'s camp, its chimney studded with geodes.',
  accn='Finger Lakes National Forest, Caywood Point. From Route 414 between Lodi and Hector take the road signed for the trailhead (County Road 137, across from Shalestone Vineyards) down to the Fossenvue Trail parking; walk the gravel Fossenvue Trail downhill toward the lake (about a mile, the Freethought Trail says), with sharp switchbacks and 20 to 30 percent grades at the end. No fee, no motor vehicles, vault toilets, no drinking water; the Forest Service listed the dock and damaged trails as closed. A private road to lakeside cottages is nearby: keep to the trail.',
  links=[W("Queen's Castle"), NR('99000564',"Queen's Castle"), ['National Register nomination: Queen\'s Castle (National Archives copy)','https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/99000564.pdf'], ['US Forest Service: Caywood Point','https://fs.usda.gov/r09/gmfl/recreation/caywood-point'], ['Freethought Trail: Fossenvue','https://freethought-trail.org/trail-map/location:fossenvue/']],
  conf='mixed', th=[42.55414,-76.87621], thn='Fossenview Trailhead parking, Caywood Point Road', brick='no', hours='',
  arch='Arthur Nash', archw='National Register record and nomination (designed by the locally prominent Arthur Nash)'),

N('hiram-lay-cobblestone-farmhouse-tyre','Hiram Lay Cobblestone Farmhouse','Tyre','cny','landmark','standing',42.96942,-76.77508,'exact','view','drive','','about 1847–1848',
  'Hiram Lay built this Greek Revival farmhouse of cobblestones about 1847 or 1848. It is the only cobblestone building in the town of Tyre and one of 18 left in Seneca County. Its cobblestone carriage house across the road was pulled down when the Montezuma National Wildlife Refuge bought that land.',
  look='A story-and-a-half, five-bay cobblestone house with a side-gabled roof, a one-story kitchen wing at the back and a hipped cupola on the roof that came from the old wooden barn. A brick smokehouse stands on the slope behind; inside there is an original bake oven in a chimney wall. A private home: look from the road.',
  hook='',
  accn='Private home at 1145 Old School House Road (also given as Mays Point Road) in Tyre, near the Montezuma refuge. Look from the road only.',
  links=[W('Hiram Lay Cobblestone Farmhouse'), NR('09000724','Hiram Lay Cobblestone Farmhouse'), CM('Tyr-4%20Rogers%20Sen-13.htm','Tyr-4, Rogers')],
  conf=None, th=None, thn=None, brick='?', hours='', builder='Hiram Lay', archw='Cobblestone Museum catalogue: the house was built by Hiram Lay, circa 1847-48'),

N('christ-evangelical-reformed-church-fayette','Christ Evangelical and Reformed Church (United Church of Fayette)','Fayette','cny','worship','standing',42.81425,-76.80834,'site','view','drive','','1823; tower 1882',
  'A plain Federal meeting house of 1823, with a gable roof, given a four-stage bell tower with Queen Anne trim in 1882 that brought out its Romanesque side. The National Register record names Stephen Frantz as its builder. The churchyard beside it was used from 1810 to 1926 and is ringed by a cast-iron fence put up in 1877.',
  look='The 1823 church with its 1882 tower, the old burying ground and its iron fence. Wall material and interior not checked.',
  hook='',
  accn='On Main Street in the hamlet of Fayette. Look from the street and the churchyard edge; services not checked.',
  links=[W('Christ Evangelical and Reformed Church'), NR('89002092','Christ Evangelical and Reformed Church')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Stephen Frantz', archw='National Register record: architect Frantz, Stephen'),

N('first-baptist-church-interlaken','First Baptist Church of Interlaken','Interlaken','cny','worship','standing',42.61635,-76.72487,'site','view','drive','','1861–1862',
  'The Baptists of Farmer Village (now Interlaken) built their first meeting house in 1823 and this church in 1861, on plans by H. N. White of Syracuse, with John Smith of Farmerville as contractor; the cornerstone was laid on July 5, 1861 and it was dedicated on February 25, 1862, after a subscription of more than six thousand dollars. It is still the village\'s Baptist church.',
  look='A brick and stone church in a country Romanesque Revival style, with two corner towers of different heights that make the front lopsided. Interior not checked.',
  hook='',
  accn='At 8414 Main Street, Interlaken. Look from the street; service times not on the church\'s page that was read.',
  links=[W('First Baptist Church of Interlaken'), NR('02001655','First Baptist Church of Interlaken'), ['First Baptist Church of Interlaken: Who we are','https://fbcinterlaken.org/who-we-are'], ['Snippets from the past: the Baptist church at Farmer, February 25, 1862','https://snippetfromthepast.blogspot.com/2017/02/february-25-1862-baptist-church-at.html']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Horatio Nelson White', builder='John Smith', archw='National Register record (White, Horatio Nelson); an 1862 newspaper item transcribed by Snippets from the past: plan by H. N. White of Syracuse, John Smith of Farmerville the contractor'),
]

PIN_NOTES={
'valentown-hall-victor':'OpenStreetMap\'s point for the Valentown Museum at 267 High Street.',
'cobblestone-railroad-pumphouse-fishers':'Coordinate from the Cobblestone Museum catalogue (Google Earth checked there), the same as Wikipedia\'s.',
'felt-cobblestone-general-store-east-victor':'OpenStreetMap address point for 6452 Victor-Manchester Road, moved 18 m north off the road onto the small building at the corner on the aerial.',
'morgan-hook-and-ladder-naples':'OpenStreetMap address point for 22 Mill Street; on the aerial it sits at the edge of a parking area beside buildings, so the building is not picked out.',
'naples-memorial-town-hall':'Coordinate given in the Wikipedia article; on the aerial it falls in a yard beside a building east of North Main Street, so it is the right block rather than the building.',
'phelps-town-hall':'OpenStreetMap\'s point for Phelps Town Hall, 79 Main Street.',
'st-johns-episcopal-church-phelps':'OpenStreetMap\'s building for St. John\'s Episcopal Church, 15 Church Street.',
'harmon-cobblestone-farmhouse-phelps':'Coordinate from the Cobblestone Museum catalogue, matching OpenStreetMap\'s building for 983 Smith Road.',
'ontario-livingston-mutual-insurance-office-west-bloomfield':'Coordinate from the Cobblestone Museum catalogue (Google Earth checked there).',
'st-bridgets-church-bloomfield':'Coordinate given in the Wikipedia article.',
'st-peters-episcopal-church-bloomfield':'OpenStreetMap building for 44 Main Street, Bloomfield.',
'knights-of-the-maccabees-hall-cheshire':'Coordinate given in the Wikipedia article.',
'queens-castle-fossenvue-lodi':'OpenStreetMap\'s building named Queen\'s Castle, on the southeast side of Caywood Point; the Wikipedia coordinate fell 96 m south in the lake, and the aerial shows a small building here. The trailhead is the mapped Fossenview Trailhead lot.',
'hiram-lay-cobblestone-farmhouse-tyre':'Coordinate from the Cobblestone Museum catalogue.',
'christ-evangelical-reformed-church-fayette':'OpenStreetMap\'s Fayette Church Cemetery, the churchyard that is part of the listing, at Route 414 and Ridge Road; the Wikipedia coordinate fell in an empty field about 900 m east. The aerial shows gravestones here and a building at the west end of the yard that may be the church, not confirmed.',
'first-baptist-church-interlaken':'OpenStreetMap address point for 8414 Main Street; on the aerial it falls among trees on the west side of Main Street, beside a large white-roofed building that may be the church, not confirmed.',
}
