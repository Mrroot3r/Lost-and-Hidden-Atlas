# Malone and Franklin County, New York: National Register listings and other old buildings the Atlas did not yet have.
# Malone: the House of History. Saranac Lake: St. Luke's, the First United Methodist Church, the Free Library, the Leis Block.
# Tupper Lake: Beth Joseph Synagogue. Paul Smiths and the Saranac and St. Regis lakes: the log churches of the Ascension and
# St. Regis, Brighton Town Hall, the St. Regis Mountain fire tower, Eagle Island Camp and Camp Topridge. Read from Wikipedia, the National Register records, the Historic Saranac Lake wiki, the Franklin
# County Historical and Museum Society's pages and Beth Joseph's own page.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HSL(p, t): return ['Historic Saranac Lake wiki: ' + t, 'https://localwiki.org/hsl/' + p]

BATCH={'key':'frk_rpjy','label':'Malone and Franklin County, New York','added':'2026-12-17 16:59'}

PLACES=[
N('house-of-history-malone','Franklin County House of History (Knapp–Soper–Kirk house)','Malone','nny','landmark','standing',44.84725,-74.28805,'exact','open','walk','','1863–1864',
  'Nathan Knapp built this brick house in 1863 and 1864 on land that had belonged to Judge Hiram Horton; Martha P. Soper bought it new in 1864 for $3,250 and lived there until 1892. It passed to the Rev. John W. Asworth and then to the businessman George W. Crooks, whose daughter Elizabeth Crooks Kirk lived in it until her death in 1973. That year the Franklin County Historical and Museum Society bought it from the Kirk family and moved its collections in.',
  look='The society calls it an 1864 Tuscan-style brick home, one block from Main Street. Inside are period rooms, among them a kitchen and a dining room, local history exhibits, a small book shop and a showcase of the furniture and belongings of William A. Wheeler of Malone, Vice President of the United States from 1877 to 1881. The research library, the Schryer Center, is in the renovated carriage house behind.',
  hook='Vice President Wheeler\'s own furniture in a Civil War-era house a block off Main Street.',
  accn='Owned and run by the Franklin County Historical and Museum Society, 51 Milwaukee Street. Tours are by appointment only, $5 (the society\'s House of History page); the office keeps the hours below. The Schryer Center research room is open Tuesday and Thursday 10 a.m. to 3 p.m. or by appointment. Street parking.',
  links=[['Franklin County Historical and Museum Society','http://www.franklinhistory.org/'],['Franklin County Historical and Museum Society: House of History','https://www.franklinhistory.org/house-of-history']],
  conf=None, th=None, thn=None, brick='?', hours='Tours by appointment only; museum office Tuesday to Friday 11 a.m. to 3 p.m.',
  builder='Nathan Knapp', archw='Franklin County Historical and Museum Society, House of History page: "Nathan Knapp, who built the present structure in 1863-1864"'),

N('beth-joseph-synagogue-tupper-lake','Beth Joseph Synagogue','Tupper Lake','adk','worship','standing',44.22475,-74.46496,'exact','open','walk','','1906',
  'Beth Joseph\'s congregation was founded in the late 1800s by Yiddish-speaking peddlers from Russia and Lithuania and by German Jewish families from New York City who summered in the mountains. The land was bought by 1899, but that summer a great fire burned much of Tupper Lake, and the synagogue was finished in 1906 as the village rebuilt. It closed in 1963 for want of members, was restored and reopened in the mid-1980s for summer services, and is the oldest congregation in the Adirondacks and the region\'s only surviving early synagogue.',
  look='A two-and-a-half-story frame building in a plain Italianate style, clapboarded, with a false front over a steep gable roof, square corner towers, round-arched windows and a rose window under a "sun dial" arch. Wikipedia likens the front to the old Wooster Street Synagogue in Manhattan. Inside, the walls are pine and hemlock strips laid in diagonal, herringbone and square patterns; it holds a small Jewish museum. Interior not seen in this write-up.',
  hook='The oldest synagogue in the Adirondacks, paneled in herringbone pine.',
  accn='Run by the Beth Joseph congregation at 57 Lake Street (Wikipedia gives 59), at the corner of Mill Street. Its own page says it holds Friday services each summer in July and August and Rosh Hashanah services in the fall; Wikipedia says it is open only in the summer months. Times are on its schedule page. Street parking.',
  links=[W('Beth Joseph Synagogue'),NR('88001441','Beth Joseph Synagogue'),['Beth Joseph Synagogue','https://bethjosephtupperlake.org']],
  conf=None, th=None, thn=None, brick='no', hours='Summer only: Friday services in July and August; Rosh Hashanah services in the fall (times on the synagogue\'s schedule page)'),

N('st-lukes-church-saranac-lake','Church of St. Luke the Beloved Physician (St. Luke\'s Episcopal)','Saranac Lake','adk','worship','standing',44.32744,-74.12892,'site','view','walk','','1878–1879',
  'Saranac Lake\'s first church, begun in May 1878 and finished in January 1879 by the local contractor R. Eugene Woodruff, to plans given by the New York architect Richard M. Upjohn. A rectory and a parish hall were added in the 1890s, both by J. Lawrence Aspinwall, and the parish hall served as the village library for fifteen years from 1892. The sanctuary was enlarged in 1938 and 1939 with new paneling, an altar and reredos, a side chapel and a sacristy.',
  look='A one-story wood-frame Gothic Revival church with board-and-batten and shingle siding, at the head of the Church Street historic district. Paired pointed-arch stained-glass windows light the chancel and a rose window is in the west wall; windows remember Francis Berger Trudeau and Helen G. Trudeau. The shingled parish house (1891) and rectory (about 1893) stand beside it on Main Street. Interior not checked.',
  hook='The village\'s first church, where Dr. Trudeau\'s family is remembered in the glass.',
  accn='An active Episcopal parish on the corner of Main and Church streets; the Historic Saranac Lake wiki gives no service times and the parish site did not open, so look from the street. The Saranac Laboratory museum is a few doors down Church Street.',
  links=[HSL('Church_of_St._Luke_the_Beloved_Physician','St. Luke\'s'),HSL('Church_Street_Historic_District','Church Street Historic District'),NR('92001472','Church Street Historic District')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Richard M. Upjohn', builder='R. Eugene Woodruff', archw='Historic Saranac Lake wiki: "designed by architect R.M. Upjohn", built by local contractor R. Eugene Woodruff',
  apart='saranac-laboratory-museum: the church and the laboratory are separate buildings of the same historic district'),

N('first-methodist-church-saranac-lake','First United Methodist Church, Saranac Lake','Saranac Lake','adk','worship','standing',44.32607,-74.12891,'exact','view','walk','','1925–1927',
  'Saranac Lake\'s Methodists replaced their earlier church with this stone one: the cornerstone was laid on October 8, 1925, and it was dedicated on April 3, 1927. Charles W. Bolton & Son of Philadelphia designed it and the Saranac Lake firm of Branch & Callanan built it, with stone given by the Lemoy family. It stands in the Church Street historic district.',
  look='A stone church, the Historic Saranac Lake wiki gives quartz-bearing syenite, under a slate roof. Interior not checked.',
  hook='A church of donated Adirondack stone on Saranac Lake\'s street of churches.',
  accn='An active Methodist church at 63 Church Street. No service times were read, so look from the street.',
  links=[HSL('First_United_Methodist_Church','First United Methodist Church'),HSL('Church_Street_Historic_District','Church Street Historic District'),NR('92001472','Church Street Historic District')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Charles W. Bolton & Son', builder='Branch & Callanan', archw='Historic Saranac Lake wiki: architects "Charles W. Bolton & Son of Philadelphia"; the contract went to the local firm Branch & Callanan'),

N('saranac-lake-free-library','Saranac Lake Free Library','Saranac Lake','adk','civic','standing',44.3274,-74.13031,'site','open','walk','','1910',
  'The village library was kept in St. Luke\'s parish hall from 1892; the library association organized in 1907 raised money for a building of its own on Main Street. Scopes and Feustmann designed it and Branch and Callanan built it in 1910. It holds the Adirondack Research Room, which the Historic Saranac Lake wiki says helps hundreds of researchers a year, and some 70,000 books as of 2007.',
  look='A small village library on Main Street; memorial plaques inside name E. H. Baldwin, Ethel Saltus Ludington and George V. W. Duryee. What the walls are made of was not confirmed. Interior open in library hours.',
  hook='Where the tuberculosis century\'s papers are kept, in a 1910 library by the cure-cottage architects.',
  accn='A public library on Main Street, a short walk from Berkeley Square. Its own site did not open, so its hours were not read; check them before you go.',
  links=[HSL('Saranac_Lake_Free_Library','Saranac Lake Free Library')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Scopes and Feustmann', builder='Branch and Callanan', archw='Historic Saranac Lake wiki: Scopes and Feustmann designed the new building, "built, in 1910, by Branch and Callanan"'),

N('leis-block-saranac-lake','Leis Block','Saranac Lake','adk','civic','standing',44.32913,-74.13235,'site','view','walk','','before 1895; 1902; 1910–1914',
  'A three-story wood-frame block (Wikipedia gives 1902; the Historic Saranac Lake wiki says before 1895, rebuilt or renovated before 1903) that once held a blacksmith shop, a laundry, a pool hall and a dance hall. Henry P. Leis, the piano dealer, owned it until his death in 1940; between 1910 and 1914 he gave it a brick front and made the upper floors into four apartments for tuberculosis patients, each with a recessed sleeping porch. The storefronts held his piano and music store and Earl Finnegan\'s pharmacy, later the Terminal Pharmacy, the bus stop, and later still Hoffman Pharmacy.',
  look='A brick-fronted Classical Revival block with two storefronts and ten apartments; the inset cure porches in the middle of the upper floors are the thing to see. Not open as a building.',
  hook='A Main Street block built to let tuberculosis patients sleep in the open air above the shops.',
  accn='Privately owned shops and apartments at 12 Bloomingdale Avenue (the Register gives the old number, 3–5). Look from the sidewalk.',
  links=[W('Leis Block'),NR('92001449','Leis Block'),HSL('Leis_Block','Leis Block')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('church-of-the-ascension-saranac-inn','Church of the Ascension (log church), Saranac Inn','Saranac Inn','adk','worship','standing',44.3448,-74.3246,'area','open','drive','','1884; 1903–1904',
  'Summer Episcopal services began at the Prospect House hotel, later the Saranac Inn, and in 1884 a log church was built for them near Upper Saranac Lake to a design by D. & J. Jardine of New York. In 1903 and 1904 Branch and Callanan of Saranac Lake cut the church in half and set a new 24-foot section between the halves for $1,250; the first service in the enlarged church was July 3, 1904. A rectory and a boathouse followed in 1906, and church and rectory were listed on the National Register in 2021.',
  look='A log church whose logs were chinked with moss, under a cedar-shingled roof, on a pine-covered hill above the old Saranac Inn golf course and Upper Saranac Lake, with its rectory. Interior not checked.',
  hook='A Great Camp-era church built of logs and sawn in two to make it longer.',
  accn='An inter-denominational summer church. Wikipedia says it still held weekly summer services in the Anglican tradition in 2026; a 1984 article quoted by the Historic Saranac Lake wiki gave Sundays at 11 a.m. It is reached by a short road between the Saranac Inn post office and NY 30, then up a driveway (County Highway 46). The times were not confirmed on a page of the church\'s own.',
  links=[W('Church of the Ascension (Saranac Inn, New York)'),HSL('Church_of_the_Ascension','Church of the Ascension')],
  conf=None, th=None, thn=None, brick='no', hours='Summer only: Sunday services (11 a.m. in a 1984 report; not confirmed)',
  arch='D. & J. Jardine', builder='Branch and Callanan', archw='Wikipedia: the log church "was designed by the firm of D. & J. Jardine in New York City"; Historic Saranac Lake wiki: the 1903-1904 work "was done for $1,250 by Branch and Callanan of Saranac Lake"'),

N('st-regis-presbyterian-church-paul-smiths','St. Regis Presbyterian Church (log church), Keese Mill','Paul Smiths','adk','worship','standing',44.4324,-74.3006,'area','view','drive','','1898–1899',
  'The Rev. William B. Lusk held Sunday services for guides and local people in the Keese Mill schoolhouse from 1897; Paul Smith gave land on a knoll by the St. Regis River near the old mill dam, summer people on the St. Regis lakes gave the money, and William L. Coulter of Saranac Lake designed a log church. An 1898 newspaper put the cost at about $1,800 with seats for 300; it was dedicated on July 15, 1899. It was sold on April 24, 2014, to a Quebec company, and listed on the National Register in 2020.',
  look='A log church by the river, with Lusk Hall, the Christian education building, below it. Interior not checked.',
  hook='Paul Smith\'s log church for the guides, by the Great Camp architect William Coulter.',
  accn='On Keese Mills Road west of Paul Smiths. Privately owned since 2014; no source read says whether services are still held, so look from the road. The state lot for the St. Regis Canoe Area is close by.',
  links=[W('St. Regis Presbyterian Church'),HSL('Saint_Regis_Presbyterian_Church','St. Regis Presbyterian Church')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='William L. Coulter', archw='Wikipedia: "designed by Saranac Lake architect William L. Coulter"; Historic Saranac Lake wiki, from Lusk\'s memoir'),

N('brighton-town-hall-paul-smiths','Brighton Town Hall','Paul Smiths','adk','civic','standing',44.44095,-74.23239,'exact','view','drive','','1914',
  'In 1914 the Town of Brighton voted $3,000 for a town hall and had the local master builder Benjamin A. Muncil, who also built Marjorie Merriweather Post\'s Camp Topridge, design and build it. It is still the seat of the town board, the town court and the supervisor\'s office, and the Brighton food pantry hands out food from it.',
  look='A modest one-story Craftsman building, 35 by 58 feet, on a fieldstone foundation with cobblestone piers at the front and three stepped gables with exposed rafters and braces; inside is a meeting hall 30 by 34 feet. Interior not checked.',
  hook='A town hall by the builder of Marjorie Post\'s Great Camp.',
  accn='Town of Brighton offices at 12 County Route 31 (Jones Pond Road); the Historic Saranac Lake wiki places it on NY 86. Office hours were not read: look from outside, or go in on town business.',
  links=[W('Brighton Town Hall, New York'),NR('03001121','Brighton Town Hall'),HSL('Brighton_Town_Hall','Brighton Town Hall')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Benjamin A. Muncil', archw='National Register record (architect Muncil, Benjamin A.); Historic Saranac Lake wiki: "Designed and built by master builder Ben Muncil in 1914"'),

N('st-regis-mountain-fire-tower','St. Regis Mountain fire tower','Santa Clara','adk','landmark','standing',44.40864,-74.32963,'site','public','hike','','1918',
  'A 35-foot steel Aermotor lookout tower put up on St. Regis Mountain in 1918 to watch over the Forest Preserve for fires. The listed station also takes in the site of the observer\'s cabin and nine-tenths of a mile of foot trail from the cabin site to the summit. A friends group formed in 2013 restored it, and it reopened to the public in September 2016.',
  look='The steel tower on the bare summit, open to climb; the observer\'s cabin is gone and only its site is left on the trail.',
  hook='A restored 1918 tower looking down on Marjorie Post\'s Great Camp and the St. Regis lakes.',
  accn='State Forest Preserve, St. Regis Canoe Area. The trail starts from the state parking area on Keese Mills Road west of Paul Smiths, the old staff lot of Camp Topridge, and its first stretch runs beside Topridge\'s private land. Trail length and climb not read from DEC\'s page, which did not open.',
  links=[W('St. Regis Mountain Fire Observation Station'),NR('05000163','St. Regis Mountain Fire Observation Station'),HSL('Saint_Regis_Mountain','Saint Regis Mountain')],
  conf=None, th=[44.43217,-74.30014], thn='St. Regis parking area, Keese Mills Road', brick='no', hours='',
  arch='Aermotor Corporation', archw='National Register record (architect Aermotor Corp.); Wikipedia: "a prefabricated structure built by the Aermotor Corporation"'),

N('eagle-island-camp-upper-saranac-lake','Eagle Island Camp (Levi Morton\'s Great Camp)','Saranac Inn','adk','inst','standing',44.2744,-74.3325,'area','boat','boat','','1903',
  'A Great Camp built for Levi P. Morton, governor of New York and Vice President, by the contractors Trombley and Carrier between January and June 1, 1903, to designs by William L. Coulter (the Register record gives 1902). Henry Graves Jr. bought it in 1910, and his family gave the island to a Girl Scout council, which ran it as a camp from 1938 to 2008. Eagle Island, Inc. bought it in 2015 and runs it as a summer camp; it is a National Historic Landmark.',
  look='A main lodge, dining hall, staff house, separate kitchen, two boathouses and small log-cabin-style buildings on an island about half a mile from shore. Interior not checked.',
  hook='A Vice President\'s Great Camp that became a Girl Scout camp.',
  accn='A private youth camp owned by Eagle Island, Inc., on Eagle Island in Upper Saranac Lake, with a staging area on Gilpin Bay Road. Seen only from the water; do not land.',
  links=[W('Eagle Island Camp'),NR('86002941','Eagle Island Camp'),HSL('Eagle_Island_Camp','Eagle Island Camp')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William L. Coulter', builder='Trombley and Carrier', archw='National Register record (architect Coulter, William L.); Historic Saranac Lake wiki: "built by contractors Trombley and Carrier between January and June 1, 1903"'),

N('camp-topridge-upper-st-regis-lake','Camp Topridge (Marjorie Merriweather Post\'s Great Camp)','Keese Mill','adk','inst','standing',44.417,-74.2985,'area','boat','boat','','1920; 1923',
  'Marjorie Merriweather Post bought this camp on an esker between the Spectacle Ponds and Upper St. Regis Lake in 1920 and rebuilt it from 1923 into one of the largest Great Camps, 68 buildings designed by the local builder Ben Muncil with the New York architect Theodore Blake. Guests came by floatplane or launch and rode a covered funicular from the boathouse to the main lodge. Post left it to the State of New York; the lodge and most buildings were sold, the rest became Forest Preserve, and since 1994 it has belonged to Harlan Crow, who restored it and added buildings.',
  look='Seen from the lake: the boathouses at the water and the lodge on the ridge. Many of the original furnishings, including an Indian artifact collection, are in the Smithsonian. A Russian dacha built for Post\'s third husband is among the buildings.',
  hook='Marjorie Post\'s 68-building camp, reached by funicular from the boathouse.',
  accn='Private property. The St. Regis Mountain trailhead lot on Keese Mills Road, once the camp staff\'s parking, is public, and the trail passes near the property line: stay on the trail. Otherwise seen only from Upper St. Regis Lake.',
  links=[W('Camp Topridge'),NR('86002952','Camp Topridge')],
  conf=None, th=[44.43217,-74.30014], thn='St. Regis parking area, Keese Mills Road', brick='?', hours='',
  arch='Theodore Blake', builder='Benjamin A. Muncil', archw='Wikipedia (from the Register listing): architect Blake, Theodore; builder Muncil, Benjamin: "designed by local builder Ben Muncil in collaboration with New York architect Theodore Blake"'),
]

PIN_NOTES={
 'house-of-history-malone':'The address point for 51 Milwaukee Street from the ArcGIS geocoder; the aerial shows a house on a corner lot there, with a smaller building behind.',
 'beth-joseph-synagogue-tupper-lake':'The address point for 57 Lake Street from the ArcGIS geocoder, 30 m from the Wikipedia point; the aerial shows a building on the corner lot.',
 'st-lukes-church-saranac-lake':'The address point for 136 Main Street (the parish house) from the ArcGIS geocoder; the ring takes in the cluster of church buildings at the corner of Main and Church streets, which the aerial does not tell apart.',
 'first-methodist-church-saranac-lake':"OpenStreetMap's First United Methodist Church and the geocoder's 63 Church Street agree; the aerial shows a large building in the ring.",
 'saranac-lake-free-library':"OpenStreetMap's Saranac Lake Free Library on Main Street; the ring holds a large pale-roofed building and its neighbours, not told apart on the aerial.",
 'leis-block-saranac-lake':'The address point for 12 Bloomingdale Avenue from the ArcGIS geocoder, 70 m from the Register list point; the aerial shows a block at the street corner in the ring.',
 'church-of-the-ascension-saranac-inn':'The Wikipedia point, in woods south of the road between the golf course and Upper Saranac Lake; a small building shows about 60 m west, which may be the church but was not confirmed, hence area.',
 'st-regis-presbyterian-church-paul-smiths':'The Wikipedia point, in woods beside the loop of the state parking area on Keese Mills Road near the St. Regis River crossing; the church was not picked out on the aerial, hence area.',
 'brighton-town-hall-paul-smiths':"OpenStreetMap's Brighton Town Hall and the geocoder's 12 County Route 31 agree, 20 m from the Register list point; the aerial shows the hall in the ring.",
 'st-regis-mountain-fire-tower':"OpenStreetMap's summit of Saint Regis Mountain, on the bare rock top; the Register list point is 1.3 km northeast, off the summit. Trailhead: OpenStreetMap's St. Regis Parking Area, a gravel loop on the aerial.",
 'eagle-island-camp-upper-saranac-lake':"The Wikipedia point on Eagle Island; the aerial shows buildings along the island's north shore.",
 'camp-topridge-upper-st-regis-lake':'The Wikipedia point on the ridge above Upper St. Regis Lake; the aerial shows camp buildings in the ring and boathouses on the shore to the northeast.',
}
