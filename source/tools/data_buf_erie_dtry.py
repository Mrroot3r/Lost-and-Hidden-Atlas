# Erie County towns outside Buffalo, New York: National Register listings the Atlas did not yet have.
# A sixteen-sided barn in North Collins, an octagon house in Akron, a house of the Ebenezer (True Inspiration)
# society in West Seneca, Millard Fillmore's house in East Aurora, the two Buffalo, Rochester and Pittsburgh
# stations at Orchard Park and Springville, the old Sardinia meeting house and the Olmsted camp, the War of 1812
# burying ground in Cheektowaga, the 1834 Mennonite meeting house and the St. Mary of the Angels motherhouse in
# Amherst, the Spaulding-Sidway boathouse on Grand Island, Lancaster's 1868 schoolhouse, Evans's Pioneer Cemetery
# and Baker Memorial church with its Tiffany windows.
# Read from Wikipedia, the National Register records (two forms: the Ebenezer house and the Fillmore house), the
# Historical Marker Database, and the pages of the Newstead, West Seneca and Lancaster historical societies,
# warof1812cemetery.com, olmstedcamp.com, Baker Memorial's own history page, Buffalo Magazine, Buffalo Rising,
# Buffalo Tales, Clio, the Village of Orchard Park, Preservation Ready and the St. Mary's Commons history page.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'buf_erie_dtry','label':'Erie County towns outside Buffalo, New York','added':'2026-12-17 14:07'}

PLACES=[
N('gamel-hexadecagon-barn-north-collins','Gamel Hexadecagon Barn (sixteen-sided barn)','North Collins','wny','landmark','standing',42.57743,-78.92731,'exact','open','drive','','1900 or 1901',
  'A round dairy barn with sixteen sides, about 80 feet across, two stories of timber frame under a conical roof with a hay hood. The Register gives 1900; Buffalo Magazine (2022), from the town historian\'s records, says the builder and contractor Charles A. Hager built it in 1901. It is named for Maynard and Barbara Gamel, later owners. Many-sided barns were a fashion of the late 1800s and early 1900s, thought cheaper to build and easier to work; Buffalo Magazine says New York once had 42 of them and perhaps a dozen are left.',
  look='The sixteen-sided barn and its conical roof, board-and-batten siding, partly whitewashed and mostly weathered brown. A state preservation grant of about $24,000 in 2002 straightened its lean and replaced some siding with hemlock; the owners said in 2022 that it still needed a new roof and new siding all round.',
  hook='A sixteen-sided dairy barn from the round-barn craze, now a Christmas shop.',
  accn='Private working farm on Shirley Road (W&J Awald Farms, owners since 1999). Buffalo Magazine (2022) says the owners run a seasonal shop on the barn\'s ground floor, pumpkins in September and Christmas trees and ornaments in November and December, when customers can walk inside; days and times were not read on the farm\'s own page. Out of season look from the road.',
  links=[W('Gamel Hexadecagon Barn'), NR('84002386','Gamel Hexadecagon Barn'), ['Buffalo Magazine: The barn that launched a nationwide movement (2022)','https://buffalo.com/community/the-barn-that-launched-a-nationwide-movement/article_f2421a9a-963c-11ec-bca3-5f8050dd9c1d.html']],
  conf='mixed', th=None, thn=None, brick='no', hours='?',
  builder='Charles A. Hager', archw='Buffalo Magazine, March 2, 2022, citing the North Collins town historian\'s records'),

N('rich-twinn-octagon-house-akron','Rich-Twinn Octagon House','Akron','wny','landmark','standing',43.01983,-78.49524,'exact','open','drive','','1849–1857',
  'An eight-sided house of three floors with a cupola on top, built for Charles B. Rich, a merchant, grain buyer and later assemblyman, on Main Street in Akron. Wikipedia and the Register give 1849; the Newstead Historical Society says Rich bought the land in 1850, the house first shows on a map in 1855 and a Batavia paper reported it finished in 1857. Clark and Lucille Twinn owned it from 1940; the society bought it from Lucille Twinn in 1981, found the ground floor ruined by burst pipes, and took the inside apart and put it back to its old plan.',
  look='An octagon of about 3,500 square feet on its first limestone foundation, Greek Revival with an Italianate cupola, painted white with dark green shutters as it first was. Inside it is furnished as in the 1870s, with wood and coal fireplaces and oil lamps and no indoor plumbing. One of three octagon houses known in Erie County. Not wheelchair accessible; the stairs are narrow.',
  hook='An 1850s octagon house restored down to the oil lamps.',
  accn='House museum of the Newstead Historical Society, 145 Main Street, Akron. Hours and prices from the society\'s own page: semi-guided tours $8 for adults; private tours of about 75 minutes by booking with the society.',
  links=[W('Rich-Twinn Octagon House'), NR('95000050','Rich-Twinn Octagon House'), ['Newstead Historical Society: history of the Octagon','https://newsteadhistoricalsociety.org/history-of-the-octagon'], ['Newstead Historical Society','https://newsteadhistoricalsociety.org/']],
  conf='mixed', th=None, thn=None, brick='?', hours='April to mid-October: 1st and 3rd Sundays 1 to 3 p.m.; some Sundays in the holiday season 1 to 3 p.m.; private tours by appointment'),

N('ebenezer-society-house-west-seneca','Community of True Inspiration Residence (Ebenezer Society house)','West Seneca','wny','landmark','standing',42.83324,-78.75035,'exact','open','drive','','c. 1850',
  'A plain one-and-a-half-story frame house built about 1850 by the Community of True Inspiration, the German communal society that settled Ebenezer in the 1840s. It held two families, the Zubers and the Burgys; Ebenezer houses had no kitchens, since meals were cooked in shared kitchen houses. The whole community left for Iowa from 1855 on and founded the Amana Colonies there; in 1864 the farmer Frederick Mayer bought the house and added a kitchen and dining room. In 1956 it was moved about 500 feet from Main Street to Mill Road and given to the West Seneca Historical Society.',
  look='The gabled house with its center hall plan, the 1870s rear wing and a 1956 museum room behind. The four-panel front door and its big metal lock are original; the porch columns are later. In the front yard stand a millstone and stone markers from other West Seneca sites. One of a handful of buildings left from the society in West Seneca.',
  hook='The Amana Colonies began here: a house left behind when the whole society moved to Iowa.',
  accn='Museum of the West Seneca Historical Society, 919 Mill Road, with a small paved parking strip in front. Hours from the society\'s own page.',
  links=[W('Community of True Inspiration Residence'), NR('13000447','Community of True Inspiration Residence'), ['West Seneca Historical Society: visit','https://sites.google.com/site/westsenecahistory/visit']],
  conf=None, th=None, thn=None, brick='?', hours='Tuesdays 10 a.m. to 4 p.m.; first Sunday of the month 2 to 4 p.m.',
  builder='Community of True Inspiration', archw='National Register record (architect: Community of True Inspiration) and nomination form'),

N('millard-fillmore-house-east-aurora','Millard Fillmore House','East Aurora','wny','landmark','standing',42.76889,-78.62222,'site','open','drive','','1826',
  'A small clapboard house that Millard Fillmore built on Main Street in 1826, newly married and starting a law practice across the road; his son was born here, and the family moved to Buffalo in 1830. In 1915 it was pushed back on its lot for a movie theater and left to decay. In 1930 Irving and Margaret Evans Price, two of the founders of Fisher-Price, moved its front part about a mile to Shearer Avenue and made it a home and Margaret\'s studio. The Aurora Historical Society bought it in 1975 and restored it to Fillmore\'s time; it is a National Historic Landmark.',
  look='A one-and-a-half-story frame house with a gabled roof and a porch across the front on round columns (the Prices\'s, in place of spindle posts). The Register form says the original floorboards, plain trim and windows survive; the fireplace, chimney and rear ells are later. Furnished with period pieces.',
  hook='The 13th president\'s first home, saved by the couple who started Fisher-Price.',
  accn='House museum of the Aurora Historical Society, 24 Shearer Avenue. Wikipedia says that as of 2022 it was open for tours by reservation only; the society\'s own site could not be opened here, so hours were not checked.',
  links=[W('Fillmore House'), NR('74001235','Millard Fillmore House'), W('Irving Price')],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('orchard-park-station','Orchard Park railroad depot (Buffalo, Rochester and Pittsburgh station)','Orchard Park','wny','rail','standing',42.75854,-78.74719,'site','open','drive','stations','1911',
  'Passenger depot and brick freight house built in 1911 by the Buffalo, Rochester and Pittsburgh Railway, on a plan largely taken from H. H. Richardson\'s 1884 station at Auburndale, Massachusetts. Under the Baltimore and Ohio it was a flag stop on the Buffalo to Pittsburgh trains until passenger service ended in 1955; freight ran until 1979. The Western New York Railway Historical Society has leased it since 1982 and owned it since 1995, and its volunteers restored it.',
  look='The depot and the freight house about 100 feet apart, with a garden island and a loop drive, tracks, a concrete bumper post, a semaphore signal, and old rail cars: an original wooden BR&P caboose and two early all-steel B&O boxcars. The depot inside is restored with displays.',
  hook='A Richardson plan on a branch-line depot, with its caboose still parked outside.',
  accn='Owned and run as a museum by the Western New York Railway Historical Society; rented for events. The Village of Orchard Park lists it at 4570 South Buffalo Street (the Register gives 395 South Lincoln Avenue). Buffalo Tales (November 2025) says it holds open houses on weekends before Christmas; no page read gave regular hours.',
  links=[W('Orchard Park station'), NR('07000871','Buffalo, Rochester and Pittsburgh Railway Station'), ['Buffalo Rising: preservation award, Orchard Park railroad depot (2013)','https://www.buffalorising.com/2013/04/preservation-award-winner-orchard-park-railroad-depot/'], ['Buffalo Tales: concerts at the Orchard Park depot (2025)','https://www.buffalotales.net/post/the-train-station-concerts-roll-into-the-orchard-park-railroad-depot']],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='H. H. Richardson', builder='Buffalo, Rochester and Pittsburgh Railway', archw='National Register record (architects: BR&P Railroad; Richardson, H.H.); Wikipedia says the plan was based largely on Richardson\'s 1884 Auburndale station'),

N('springville-station-ny','Springville station (Buffalo, Rochester and Pittsburgh)','Springville','wny','rail','standing',42.50927,-78.67543,'exact','view','drive','stations','1910',
  'The Buffalo, Rochester and Pittsburgh Railway built this station in 1910, when the village had outgrown the wooden depot of 1885. Under the Baltimore and Ohio it saw day and night trains between Buffalo and Pittsburgh and a local to DuBois, Pennsylvania; the last passenger trains stopped in 1955.',
  look='A one-and-a-half-story brick building with a hipped roof, a two-story tower in the middle and a wing to each side. What it is used for now was not confirmed (Clio says it is not clear).',
  accn='At West Main Street and Depot Street, 227 West Main Street. Private use not confirmed; look from the street.',
  links=[W('Springville station'), NR('91001669','Buffalo, Rochester and Pittsburgh Railroad Station (Springville)'), ['Clio: Buffalo, Rochester and Pittsburgh Railroad Station','https://theclio.com/entry/73453']],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Buffalo, Rochester and Pittsburgh Railway', archw='Wikipedia and Clio: built by the railway in 1910'),

N('old-sardinia-town-hall','Old Sardinia Town Hall (Sardinia Meeting House)','Sardinia','wny','civic','standing',42.54955,-78.50887,'exact','open','drive','','1828–1830',
  'Built between 1828 and 1830 for the First Baptist Church of Sardinia, a frame meeting house between the Federal and Greek Revival styles. Clio says the congregation had about 1,000 members and 14 pastors over some seventy years before it built a new church in 1896; the old one stood empty, was made a community hall from 1924, and the town took it as its town hall in 1945. The town offices left in 1979 and the Sardinia Historical Society has been there since.',
  look='The two-story frame meeting house with its attached carriage shed, whose hayloft holds the society\'s museum. Clio says the main building was being remodeled.',
  hook='A Baptist meeting house of 1830 that became the town hall.',
  accn='Sardinia Historical Society, 12070 Savage Road. Clio says the museum opens the first and third Sundays of the month, May to October, and gives tours on request; the society\'s own page was not read, so hours are not given here.',
  links=[W('Old Sardinia Town Hall'), NR('08001231','Sardinia Old Town Hall'), ['Clio: Sardinia Historical Society and Museum','https://www.theclio.com/entry/73459']],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('rider-hopkins-farm-olmsted-camp-sardinia','Rider-Hopkins Farm and Olmsted Camp','Sardinia','wny','landmark','standing',42.53029,-78.51050,'area','view','drive','','1840s–1921',
  'A 188-acre farm that keeps the bounds bought from the Holland Land Company in 1828, with a red brick Greek Revival farmhouse of the 1840s, the James and Abigail Hopkins House. Around 1900 John Bartow Olmsted of Buffalo found it on a fishing trip, summered in the farmhouse with his six sons and then camped in tents on the pasture. His son Harold LeRoy Olmsted, an architect, landscape architect and painter and a distant relative of Frederick Law Olmsted, designed the camp house begun in August 1909; a garage of 1909 got a sleeping loft about 1921. The Western New York Land Conservancy used the farmhouse as its first office from 1991 to 1997.',
  look='The brick farmhouse and the Arts and Crafts camp in the Adirondack great-camp manner: a six-bedroom camp house, the garage with its dormitory, two small sleeping cabins and a clay tennis court, set in naturalistic grounds. Interior not checked.',
  hook='A Buffalo family\'s great camp, built in a farmer\'s pasture.',
  accn='Private, 12820 Benton Road; look from the road. The camp\'s own site (olmstedcamp.com) has pages on lodging and a friends group, which were not read; who owns it now was not confirmed.',
  links=[W('Rider–Hopkins Farm and Olmsted Camp'), NR('98001613','Rider-Hopkins Farm and Olmstead Camp'), ['Olmsted Camp: history','https://olmstedcamp.com/history/']],
  conf=None, th=None, thn=None, brick='some', bcol='red', hours='',
  arch='Harold LeRoy Olmsted', archw='National Register record (architect Olmstead, Harold L.), Wikipedia and olmstedcamp.com (the camp house, to Harold\'s design, begun August 1909)'),

N('garrison-cemetery-cheektowaga','Garrison Cemetery (War of 1812 Cemetery)','Cheektowaga','wny','burial','standing',42.94709,-78.73037,'site','view','drive','cemeteries,forts','1814–1815',
  'In the summer of 1814 the army opened a General Military Hospital at Williams Mill (Williamsville), and the soldiers who died there of wounds and sickness were buried on nearby land. warof1812cemetery.com says more than 300 Americans are believed buried here, and nearly 100 British prisoners in one corner, many wounded in the sortie from Fort Erie on August 14, 1814. The Buffalo Historical Society took title in 1898 and that November set up a Parrott cannon and an arched gateway; the cannon was given to the World War II scrap drive in 1942.',
  look='About half an acre beside Eleven Mile Creek, with the Buffalo Historical Society\'s tablet "in honor of the American and British soldiers of the War of 1812 who died in the military hospital at Williamsville, New York and were buried here in 1814 and 1815". Whether the 1898 gateway still stands was not confirmed.',
  hook='Some 400 soldiers of both armies in a half-acre beside Eleven Mile Creek.',
  accn='On Aero Drive about a quarter mile east of Wehrle Drive (the marker\'s position). warof1812cemetery.com says the Buffalo Historical Society has held the title since 1898; no page read gave visiting rules, so look from Aero Drive.',
  links=[W('Garrison Cemetery (Cheektowaga, New York)'), NR('02001113','Garrison Cemetery'), ['Garrison Burying Ground (warof1812cemetery.com)','https://warof1812cemetery.com/'], ['Historical Marker Database: War of 1812 Cemetery','https://www.hmdb.org/m.asp?m=74884']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('reformed-mennonite-church-williamsville','Former Reformed Mennonite Church (Mennonite Meeting House)','Williamsville','wny','worship','standing',42.96073,-78.75960,'exact','view','drive','','1834',
  'A Greek Revival meeting house built in 1834 for the Reformed Mennonites of Williamsville, who worshipped in it until 1981. Buffalo Architecture and History says it was remodeled in 1880, when partitions came out to make one room and the door and windows on the north side were closed, and that U-shaped sheds stood behind it for members\' horses. It has been restored and is now a branch of Evans Bank.',
  look='The 1834 meeting house on Main Street in its new use as a bank. Interior not checked.',
  accn='Evans Bank branch, 5178 Main Street, Williamsville. Look from Main Street; banking hours were not read.',
  links=[W('Former Reformed Mennonite Church'), NR('03000596','Reformed Mennonite Church, Former'), ['Buffalo Architecture and History: stone houses of Amherst','https://buffaloah.com/h/WILL/stone/4.html']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('st-mary-of-the-angels-motherhouse-amherst','St. Mary of the Angels Motherhouse','Amherst','wny','inst','standing',42.97359,-78.74774,'site','view','drive','','1926–1928',
  'In 1901 John Blocher gave the Sisters of St. Francis 100 acres on condition that they build and run a home for the aged; they opened the Holy Family Home in 1902. The Gothic motherhouse and convent followed, designed by Dietel and Wade, the firm of Buffalo City Hall (1928 in Wikipedia and the marker; 1926 on the apartment owner\'s page). It was the order\'s headquarters until 1999, when the land went to the state and the Town of Amherst for a park; since 2004 it has been senior apartments (St. Mary\'s Commons).',
  look='A large Gothic Revival building at the edge of Amherst State Park, with oak entry doors and a two-story vestibule with a coffered ceiling and hand-laid tile trim (per the apartment owner\'s page). Interior not open to visitors.',
  hook='A Gothic motherhouse by the architects of Buffalo City Hall, now beside a state park.',
  accn='Apartments for people 55 and over, 400 Mill Street. The surrounding Amherst State Park is open ground: a marker stands at its west entrance on Mill Street, north of Stanton Street. Look from the park or the drive; there is a parking lot on Mill Street at the park\'s west entrance.',
  links=[W('St. Mary of the Angels Motherhouse Complex (Amherst, New York)'), NR('02001046','St. Mary of the Angels Motherhouse Complex'), ['Historical Marker Database: Former Saint Mary of the Angels','https://www.hmdb.org/m.asp?m=81521'], ['St. Mary\'s Commons: history','https://www.thecrscompanies.com/Rent_StMarys_History.php']],
  conf='mixed', th=[42.97295,-78.74852], thn='Amherst State Park lot, Mill Street', brick='?', hours='',
  arch='Dietel and Wade', archw='National Register record (architects Dietel and Wade) and Wikipedia'),

N('spaulding-sidway-boathouse-grand-island','Spaulding-Sidway Boathouse','Grand Island','wny','landmark','standing',42.97084,-78.97328,'area','view','drive','','1870',
  'A two-story Stick and Queen Anne boathouse built in 1870 for River Lawn, the Grand Island estate of Elbridge G. Spaulding (1809–1897). When the estate was taken for Beaver Island State Park, between 1935 and 1940, Spaulding\'s grandson Frank St. John Sidway saved the boathouse by moving it about 270 feet northwest onto his own land. Steel framing was added inside about 1990.',
  look='A clapboarded frame boathouse on concrete piers, used for light boats and parties since it was built; Wikipedia says it stands virtually as built, one of the few small boathouses on the island to survive.',
  hook='A Victorian party boathouse dragged off a state park to save it.',
  accn='Part of a private home on West Oakfield Road beside Beaver Island State Park; look from the road or the water. Do not go onto the property.',
  links=[W('Spaulding-Sidway Boathouse'), NR('98000552','Spaulding-Sidway Boathouse')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('lancaster-district-school-6','Lancaster District School No. 6 (1868 schoolhouse)','Lancaster','wny','civic','standing',42.88149,-78.64004,'site','open','drive','','1868',
  'A district school of 1868 on Bowen Road, Italianate in style, known as the Little Red Schoolhouse. It was listed on the National Register in 2008 and is now opened by the Lancaster Historical Society.',
  look='The 1868 schoolhouse, shown as a school museum on its open days. Interior not checked.',
  hook='',
  accn='Lancaster Historical Society, 3703 Bowen Road; hours from the society\'s page, which lists it as the "1868 Schoolhouse". The society\'s main museum is at 40 Clark Street.',
  links=[W('Lancaster District School No. 6'), NR('08001076','Lancaster District School No. 6'), ['Lancaster Historical Society','https://lancasternyhistoricalsociety.org/about']],
  conf=None, th=None, thn=None, brick='?', hours='June to October: third Sunday of the month, 10 a.m. to 2 p.m.'),

N('pioneer-cemetery-evans','Pioneer Cemetery (Evans Center Cemetery)','Evans','wny','burial','standing',42.65317,-79.03513,'site','view','drive','cemeteries','1810–1928',
  'A burying ground of the first settlers of Evans, in ten or eleven rows on a hill, with burials from 1810 to 1928, most of them before 1860. Three or more veterans of the Revolution and several of the Civil War lie here, and so does Asa Ames (1823–1851), the folk sculptor whose carved wooden portraits of children are now in museums of folk art; he died at 27.',
  look='Mostly simple tablet headstones on hilly ground with a rise in the middle. A Town of Evans Historical Society marker of 2012 on North Main Street names Ames\'s grave.',
  hook='The grave of Asa Ames, the young carver whose wooden children are in the big folk art museums.',
  accn='West side of North Main Street between Gold Street and Beach Road in Evans Center, reached from Route 5 (the marker\'s directions). Who maintains it was not read; look from the road.',
  links=[W('Pioneer Cemetery (Evans, New York)'), NR('11000997','Pioneer Cemetery'), W('Asa Ames'), ['Historical Marker Database: Burial Site of Asa Ames / Pioneer Cemetery','https://www.hmdb.org/m.asp?m=75199']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('baker-memorial-church-east-aurora','Baker Memorial Methodist Church','East Aurora','wny','worship','standing',42.76780,-78.62197,'exact','view','drive','','1928',
  'The Methodists of East Aurora, whose circuit riders came during the War of 1812, moved to this site on Main Street in 1878. The present Collegiate Gothic church, chapel and parish hall were finished in 1928, paid for largely by Carrie Baker Maxwell and named for her father, Chauncey Steele Baker, pastor from 1873 to 1876.',
  look='A limestone church with cast-stone trim and a three-story entrance tower, with a one-story chapel and a parish hall; a rectory, a garage and a frame caretaker\'s house stand on the grounds. The sanctuary has 17 Tiffany windows, six of them signed.',
  hook='Seventeen Tiffany windows in a village church.',
  accn='Baker Memorial United Methodist Church, 345 Main Street, East Aurora. Service times were not found on the church\'s page that was read; the church office opens Monday to Thursday mornings.',
  links=[W('Baker Memorial Methodist Episcopal Church'), NR('12000981','Baker Memorial Methodist Episcopal Church'), ['Baker Memorial: history','https://www.bakerchurch.org/baker-history.html']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Milton Earl Beebe; Charles Bolton and Sons', archw='National Register record (architects: Beebe, Milton; Bolton, Charles & Sons); which building each designed is not stated'),
]

PIN_NOTES={
 'gamel-hexadecagon-barn-north-collins':'The address point for 2258 Shirley Road fell on the farmhouse; moved about 150 m north-west onto the round, sixteen-sided roof plainly visible on the leaf-off aerial.',
 'rich-twinn-octagon-house-akron':'Address point for 145 Main Street (ArcGIS geocoder); on the aerial it sits on a house with a many-sided roof on Main Street.',
 'ebenezer-society-house-west-seneca':'Address point for 919 Mill Road (ArcGIS geocoder); on the aerial it is on a small gabled house set back from Mill Road with a paved strip in front, as the Register form describes.',
 'millard-fillmore-house-east-aurora':"Address point for 24 Shearer Avenue, matching the OpenStreetMap museum point; on the aerial it falls among trees by Shearer Avenue north of Main Street, beside small houses, so it is marked site (Wikipedia's point is about 70 m further south).",
 'orchard-park-station':'Wikipedia article coordinate; on the aerial it is on the long red-roofed depot beside the railroad, with the freight house close by.',
 'springville-station-ny':'Address point for 227 West Main Street (ArcGIS geocoder); on the aerial it is on a red-roofed building beside the railroad at Depot Street.',
 'old-sardinia-town-hall':'Address point for 12070 Savage Road (ArcGIS geocoder); on the aerial it is on a gabled building with a wing on the west side of the road.',
 'rider-hopkins-farm-olmsted-camp-sardinia':'Address point for 12820 Benton Road (ArcGIS geocoder), standing for a 188-acre farm; on the aerial it falls in a field below buildings at the edge of woods, and which building is which was not settled, so it is marked area.',
 'garrison-cemetery-cheektowaga':'Position of the Buffalo Historical Society tablet from the Historical Marker Database; on the aerial a small treed plot inside the bend of Aero Drive beside the creek, which fits the half-acre burying ground.',
 'reformed-mennonite-church-williamsville':'Address point for 5178 Main Street (ArcGIS geocoder); on the aerial it is beside a small building at a corner on Main Street.',
 'st-mary-of-the-angels-motherhouse-amherst':'Address point for 400 Mill Street (ArcGIS geocoder); on the aerial it is on the large many-winged building inside a loop drive at the edge of Amherst State Park.',
 'spaulding-sidway-boathouse-grand-island':'Address point for 2296 West Oakfield Road (ArcGIS geocoder); on the aerial it is among houses back from the river, and the boathouse itself was not picked out, so it is marked area.',
 'lancaster-district-school-6':'Address point for 3703 Bowen Road (ArcGIS geocoder); on the aerial it is on a small dark-roofed building among trees set back from the road, which may be the schoolhouse, so it is marked site.',
 'pioneer-cemetery-evans':'Position of the 2012 Town of Evans Historical Society marker from the Historical Marker Database; on the aerial it is on a small graveyard with rows of stones west of North Main Street.',
 'baker-memorial-church-east-aurora':'The address point for 345 Main Street fell on the street; moved about 30 m south-west onto the large church with a tower on the south side of Main Street, seen on the leaf-off aerial.',
}
