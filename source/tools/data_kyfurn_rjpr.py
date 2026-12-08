# Kentucky iron furnaces of the charcoal era: stone stacks and ruins in the Red River, Hanging Rock, Rolling Fork and
# Green River iron regions. Read from Kentucky Historical Society marker texts (history.ky.gov), HMdb marker pages,
# the Bourbon Iron Works National Register nomination, the Forest Service's Daniel Boone history and site pages,
# the Kentucky Archaeological Survey, the Bullitt County History Museum, KET, and abandonedonline.net's furnace pages
# for what stands today. The aerial pin check could not be run when this was written.
from data_b import N
from data_ma import W

def KHS(slug, n): return ['Kentucky Historical Society marker %d' % n, 'https://history.ky.gov/markers/' + slug]
def HM(n, label): return [label + ' (HMdb)', 'https://www.hmdb.org/m.asp?m=%d' % n]
def AO(slug, label): return [label + ' (abandonedonline.net)', 'https://abandonedonline.net/location/' + slug + '/']
NOPARK = 'Parking not checked.'

BATCH={'key':'kyfurn_rjpr','label':'Kentucky iron furnaces','added':'2026-12-08 04:59'}

PLACES=[
N('bourbon-iron-works-owingsville','Bourbon Iron Works (Slate Furnace)','Owingsville','ky','industry','ruins',38.11417,-83.74806,'site','public','drive','','1791–1838',
  'Jacob Myers began this furnace on Slate Creek in March 1791, and it was worked by John Cockey Owings and Company, with Thomas Deye Owings managing it from 1795. It burned charcoal and its blast was driven by water from the creek. Its iron, made partly by enslaved workers, went into kettles, plowshares, nails and cannonballs, which the Kentucky Historical Society says were shipped down the Mississippi for the Battle of New Orleans in 1815. The last blast was in August 1838 (the bronze plaque on the site says 1836).',
  'A square stack of dry-laid, coursed limestone blocks, about 20 feet on a side and 25 feet high, shaped like a cut-off pyramid, with two roughly pointed arches at the hearth. A single iron beam over the western arch has bent upward with the heat, and iron slabs run through the lowest course. Most of the inner lining has fallen away. Glassy, spongy slag lies on the ground round it. The hill the furnace was charged from was cut away for Route 36.',
  'Probably the first iron furnace in Kentucky, and its cannonballs went to New Orleans.',
  'In the Old Slate Furnace (Bourbon Furnace) Park beside Route 36, about 2.6 miles south of Owingsville, opened by the state highway department in 1970. The state Fish and Wildlife page for Slate Creek calls it a public park with ample parking, used as a canoe take-out and put-in. Who owns the park now and its hours were not checked.',
  [W('Bourbon Iron Works'), ['National Register nomination 76000844','https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_KY/76000844.pdf'], ['Bourbon Iron Works (ExploreKYHistory)','https://explorekyhistory.ky.gov/items/show/467'], ['Slate Creek float (Kentucky Fish and Wildlife)','https://fw.ky.gov/Education/Pages/Slate-Creek.aspx'], ['Daniel Boone National Forest history, iron furnaces','https://npshistory.com/publications/usfs/region/8/daniel-boone/history/chap20.htm']],
  conf='mixed', th=None, thn=None, brick='no', builder='Jacob Myers', archw='National Register nomination and ExploreKYHistory: Jacob Myers built the furnace, begun March 1791'),

N('clear-creek-furnace-bath','Clear Creek Furnace (Bath Furnace)','Salt Lick','ky','industry','ruins',38.04936,-83.58880,'site','public','drive','','1839–1875',
  'A charcoal furnace on Clear Creek built in 1839 (the state marker names W. A. Lane and W. S. Allen) and worked as an iron plantation: skilled furnace men ran the stack while enslaved workers mined ore, cut timber, made charcoal and hauled the iron. It stood idle from 1857, was rebuilt as Bath Furnace with steam power (1872 by the state archaeology page, 1873 by the marker story) and made 1,339 tons of iron in 1874, mostly for railway car wheels. The last blast was in 1875.',
  'A cut-stone stack about 40 feet tall, fenced, as the backdrop of the Forest Service picnic area. Archaeologists recorded thirteen stone mounds from fallen chimneys of workers\' houses, a large cellar, foundations, the base of the charging deck, a charcoal kiln, mining trenches and the old road round it.',
  'One of the best-kept iron furnaces in Kentucky, at a picnic table.',
  'Daniel Boone National Forest, Clear Creek Picnic Area on Forest Road 129: from Route 60 at Salt Lick take Route 211 south 4 miles, then Forest Road 129 east 2 miles. No fee; vault toilets and drinking water. The Forest Service gives the picnic area as open all year, day and night.',
  [['Clear Creek Picnic Area (Forest Service)','https://fs.usda.gov/r08/danielboone/recreation/clear-creek-picnic-area'], ['Clear Creek Furnace (Kentucky Archaeological Survey)','https://archaeology.ky.gov/Find-a-Site/Pages/Clear-Creek-Furnace.aspx'], ['Clear Creek Furnace (ExploreKYHistory)','https://explorekyhistory.ky.gov/items/show/470'], ['Daniel Boone National Forest history, iron furnaces','https://npshistory.com/publications/usfs/region/8/daniel-boone/history/chap20.htm']],
  conf='mixed', th=None, thn=None, brick='no', hours='Open all year, 24 hours a day', builder='W. A. Lane; W. S. Allen', archw='ExploreKYHistory on state marker 1050: W. A. Lane and W. S. Allen built the furnace in 1839'),

N('buffalo-furnace-greenbo','Buffalo Furnace','Greenup','ky','industry','ruins',38.47967,-82.88837,'site','public','drive','','1851–1875',
  'A steam-blast charcoal furnace built by Hollister and Ross and worked from 1851 to 1875, one of the big producers of the Hanging Rock iron region and a supplier of the Union Army in the Civil War. It employed about 150 men and could make 15 tons of pig iron a day, which went down the Ohio by steamboat. A Waymarking writer gives its full name as the Buffalo Steam Warm-Blast Charcoal Furnace, run by P. C. Vandyke and Company, and its make in 1854 as 2,197 tons.',
  'The stone stack, first 36½ feet high, stands behind the state marker inside Greenbo Lake State Resort Park. One writer calls it partly restored, another a collapsed ruin; how much stands was not checked.',
  'A Union Army iron furnace inside a state park.',
  'Greenbo Lake State Resort Park (Kentucky Department of Parks), off Route 1 north of Argillite; the furnace and its marker are by the park\'s Main Road. Park hours not checked.',
  [KHS('buffalo-furnance', 976), HM(73782, 'Buffalo Furnace marker'), ['Buffalo Furnace (Waymarking)','https://www.waymarking.com/waymarks/WM2XJP_Buffalo_Furnace__Greenbo_Lake_State_Park_KY'], HM(162506, 'Greenbo Lake park sign'), AO('buffalo-furnace', 'Buffalo Furnace'), W('Greenbo Lake State Resort Park')],
  conf='mixed', th=None, thn=None, brick='?', builder='Hollister and Ross', archw='State marker 976: built by H. Hollister and Ross'),

N('estill-steam-furnace','Estill Steam Furnace','Furnace','ky','industry','ruins',37.76194,-83.83167,'area','view','drive','','1830–1874',
  'Built by Thomas Deye Owings, a leader of the Red River iron industry, in 1830 by the state marker (1829 by the Forest Service history). It was unusual in blowing its blast by steam and not by water. It passed through several partnerships, was rebuilt in 1849 and again after the Civil War, and made 1,967 tons of iron in 1872; its pig iron was worked up at the Clay City forge and rolling mill. The last blast was in 1874 (the Forest Service history says 1879). The community of Furnace took its name from it.',
  'A stone stack, first 34 feet high and 10 feet across inside, which a furnace writer says still stands and can be seen from Routes 213 and 1057. Not checked on the ground.',
  '',
  'On private land inside the Daniel Boone National Forest; the Forest Service history puts it at the junction of Routes 213 and 1057 with Forest Road 920. Look from the road only. The pin is on the community of Furnace, not on the stack. '+NOPARK,
  [KHS('estill-steam-furnace', 1055), AO('estill-furnace', 'Estill Furnace'), W('Furnace, Kentucky'), ['Daniel Boone National Forest history, iron furnaces','https://npshistory.com/publications/usfs/region/8/daniel-boone/history/chap20.htm']],
  conf='mixed', th=None, thn=None, brick='?', builder='Thomas Deye Owings', archw='State marker 1055: Thomas Deye Owings built the stone stack in 1830'),

N('belmont-furnace-bullitt','Belmont Furnace','Belmont','ky','industry','ruins',37.89272,-85.69375,'area','open','walk','','1844–1874',
  'A charcoal furnace of the Rolling Fork iron region, built in 1844 (the state marker says perhaps by John H. Baker) and rebuilt in 1853 with a steam hot blast. In six months of 1857 it made 1,140 tons of pig iron; J. B. Alexander and Company of Louisville bought it in 1858. It joined with Nelson Furnace in 1865, and both closed in 1874 (an 1884 directory says it had been idle since 1870).',
  'A 33-foot stone stack, 10 feet across inside, now fenced in a small county park with picnic tables and information boards, reached over a footbridge across the creek. How sound the stack is was not checked.',
  'A county park built round a forgotten furnace.',
  'Historic Belmont Iron Furnace County Park, leased from the owning family by Bullitt County and kept by the county parks department. Entrance and small car park on Pioneer Drive, about 500 yards east of the state marker at Route 61. Hours from the Bullitt County History Museum\'s account of the dedication (the county tourism page gives the same weekday hours).',
  [KHS('belmont-furnace', 1136), HM(174393, 'Belmont Furnace marker'), ['Belmont Furnace park dedication (Bullitt County History Museum)','https://bullittcountyhistory.com/memories/belmontfurnace-dedication.html'], ['Bullitt County iron furnaces (Bullitt County History Museum)','https://bullittcountyhistory.org/bchistory/ironfurnaces.html'], KHS('nelson-furnace', 1113)],
  conf='mixed', th=None, thn=None, brick='?', hours='Weekdays 8 a.m. to 5 p.m.'),

N('airdrie-furnace-muhlenberg','Airdrie Furnace','Paradise','ky','industry','ruins',37.27998,-86.98447,'site','ask','hike','','1855–1859',
  'Robert Alexander, a Kentucky-born heir of a Scottish family, bought about 17,000 acres of iron ground on the Green River, brought over Scottish miners and furnace men, and in 1855 built a furnace and a stone machinery house, naming the town Airdrie after the Scottish town. The Scots did not know Kentucky ore, and the furnace never made iron fit to sell; it was given up by 1859. The Union general Don Carlos Buell later lived at Airdrie, from 1866 to 1898, and his plans for an industrial town there came to nothing.',
  'The furnace and its blowing house are all that is left of the town: a stack on a stone base about 26 feet square and 20 feet high, with arches. The state marker gives the furnace as 55 feet high; a county history gives a cylindrical iron shell 48 feet high on the base. A friends group, Friends of Airdrie Park, has raised money to restore the furnace tower and the steam engine building.',
  'The Scottish iron town on the Green River that never made a ton.',
  'Private land on a hillside above the Green River near Paradise; KET quotes a supporter, "It is private property." Ask the owner first. The state marker stands about five miles west, on Route 431 in Drakesboro. '+NOPARK,
  [KHS('airdrie-furnace-site', 1086), ['Airdrie, Kentucky (KET)','https://ket.org/airdrie-kentucky/'], ['Old Airdrie Ironworks (Waymarking)','https://www.waymarking.com/waymarks/wm6X_Old_Airdrie_Ironworks'], ['Muhlenberg County furnaces (KYGenWeb)','https://kygenweb.net/muhlenberg/local-history/furnaces.htm'], ['Airdrie (Kentucky Atlas and Gazetteer)','https://www.kyatlas.com/ky-airdrie.html']],
  conf='mixed', th=None, thn=None, brick='?', builder='Robert Alexander', archw='State marker 1086: Robert Alexander built the furnace and a stone machinery house in 1855'),

N('hunnewell-furnace-greenup','Hunnewell Furnace (Greenup Furnace)','Hunnewell','ky','industry','ruins',38.41480,-82.84553,'area','view','drive','','1845–1885',
  'Built as Greenup Furnace in 1845 by John Campbell, John Peters and John Culbertson, it shipped its iron by ox cart to the Ohio at Greenupsburg until the Eastern Kentucky Railway came, whose owners bought it. Furnace and town were renamed for the businessman Walter Hunnewell. Rebuilt in 1870 to 47 feet high, it could make 6,000 tons a year. Its last blast was in 1885 by one state marker and 1889 by the other.',
  'The stack, which a furnace writer says still stands at the crossroads of Routes 207 and 3306 and can be seen from the road. Not checked on the ground.',
  '',
  'Private land: look from the road only. The railway marker stands on Route 207 just north of Route 3306, by the pin; the furnace marker is at Route 60 and Route 207, about five miles south. '+NOPARK,
  [KHS('hunnewell-furnace', 1017), HM(126269, 'E. K. Railway, Hunnewell marker'), AO('hunnewell-furnace', 'Hunnewell Furnace'), W('Hunnewell, Kentucky')],
  conf='mixed', th=None, thn=None, brick='?', builder='John Campbell; John Peters; John Culbertson', archw='State marker 1017: built 1845 by John Campbell, John Peters and John Culbertson'),

N('mount-savage-furnace-carter','Mount Savage Furnace','Hitchins','ky','industry','ruins',38.26718,-82.89433,'area','view','drive','','1848–1885',
  'Built in 1848 by R. M. Biggs and others (a furnace writer adds the German stonemason John Fauson), it made pig iron that ox teams hauled to the Ohio River, for rails, plows, cannon and machines. It was stopped at the start of the Civil War, worked again in the 1870s, and its last blast was in 1885 by the state marker (1880 by the furnace writer).',
  'The stack, which a furnace writer says still stands beside Route 773; one Kentucky writer notes that no group has taken it in to look after it. Not checked on the ground.',
  '',
  'Ownership not checked; look from the road only. The pin is on the old Mount Savage Furnace locale in the federal place-names file, not on the stack. The state marker is about six miles north, on Route 1 in Hitchins. '+NOPARK,
  [HM(144955, 'Mount Savage Furnace marker 914'), AO('mt-savage-furnace', 'Mt. Savage Furnace'), ['Kentucky by Heart: historic furnaces (NKyTribune)','https://nkytribune.com/?p=59902'], W('Mount Savage, Kentucky')],
  conf='mixed', th=None, thn=None, brick='?', builder='R. M. Biggs', archw='State marker 914: erected in 1848 by R. M. Biggs and others'),

N('raccoon-furnace-greenup','Raccoon Furnace','Greenup','ky','industry','ruins',38.51286,-82.89906,'site','view','drive','','1833–1884',
  'Built in 1833 by D. Trimble and J. T. Withrow (the state marker notes the second name should read J. T. Woodrow). The company held about 10,000 acres and mined its own ore and limestone and burned its own charcoal; in 1873 it made 1,467 tons of iron. It went out of blast after 1884, and a furnace writer says an explosion had badly damaged the stack.',
  'What is left of a stone stack first 35 feet high and 10½ feet across inside, which a furnace writer lists as a collapsed ruin that can be seen from Route 2. Not checked on the ground.',
  '',
  'Ownership not checked; look from the road only. The state marker is in Greenup at Route 23 and Route 2, about six miles north. '+NOPARK,
  [KHS('raccoon-furnace', 1009), HM(126376, 'Raccoon Furnace marker'), AO('raccoon-furnace', 'Raccoon Furnace'), ['Old Raccoon Furnace (Mapcarta, from OpenStreetMap)','https://mapcarta.com/20951912']],
  conf='mixed', th=None, thn=None, brick='?', builder='D. Trimble; J. T. Withrow', archw='State marker 1009: built in 1833 by D. Trimble and J. T. Withrow (the marker adds that the name should read J. T. Woodrow)'),

N('sandy-furnace-boyd','Sandy Furnace','Rush','ky','industry','ruins',38.24816,-82.75491,'area','view','drive','','1853–1854',
  'Built in 1853 by Young, Foster and Company (Dan and John Young, William Foster and Irwin Gilruth) on a 9,000-acre tract along Bolts Fork. Its only recorded year was 1854, when it made 1,000 tons of iron, hauled by ox cart to the Big Sandy River; it seems not to have run again.',
  'What is left of a stone stack first 32 feet high and 10½ feet across inside, which a furnace writer lists as a collapsed ruin seen from the roadside on Route 773. Not checked on the ground.',
  'A furnace that ran for one year.',
  'Private land (by a furnace writer): look from the road only. The pin is on the old Sandy Furnace locale in the federal place-names file, not on the ruin. The state marker is about four miles east, on Route 3 just south of Route 773. '+NOPARK,
  [HM(126132, 'Sandy Furnace marker 1131'), AO('sandy-furnace', 'Sandy Furnace')],
  conf='mixed', th=None, thn=None, brick='?', builder='Young, Foster and Company', archw='State marker 1131: built in 1853 by Young, Foster & Co. (Dan and John Young, William Foster, Irwin Gilruth)'),
]

PIN_NOTES={
 'bourbon-iron-works-owingsville':'The coordinate of the National Register listing as Wikipedia\'s county list gives it; the aerial pin check could not be run.',
 'clear-creek-furnace-bath':'The Forest Service\'s coordinate for the Clear Creek Picnic Area, where the furnace stands; the aerial pin check could not be run.',
 'buffalo-furnace-greenbo':'The Waymarking coordinate for the furnace, which agrees with HMdb\'s for the state marker in front of it; the aerial pin check could not be run.',
 'estill-steam-furnace':'Wikipedia\'s coordinate for the community of Furnace, not for the stack; the aerial pin check could not be run.',
 'belmont-furnace-bullitt':'HMdb\'s coordinate for the state marker, moved 457 m (500 yards) east, where the marker says the stack stands; the aerial pin check could not be run.',
 'airdrie-furnace-muhlenberg':'The Waymarking coordinate for the ruins; the aerial pin check could not be run.',
 'hunnewell-furnace-greenup':'HMdb\'s coordinate for the E. K. Railway marker on Route 207 just north of Route 3306, the crossroads where the stack is said to stand; the aerial pin check could not be run.',
 'mount-savage-furnace-carter':'The federal place-names file\'s point for the old Mount Savage Furnace locale, not the stack; the aerial pin check could not be run.',
 'raccoon-furnace-greenup':'The OpenStreetMap and GeoNames point "Old Raccoon Furnace" as Mapcarta shows it; the aerial pin check could not be run.',
 'sandy-furnace-boyd':'The federal place-names file\'s point for the old Sandy Furnace locale, not the ruin; the aerial pin check could not be run.',
}
