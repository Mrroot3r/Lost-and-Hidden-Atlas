# Essex County, New York, the High Peaks side (north of Elizabethtown and west of the Champlain shore): National Register
# listings the Atlas did not yet have in St. Huberts and Keene Valley (the Ausable Club, Putnam Camp, the Keene Valley
# Library, the Keene Valley Country Club with the Notman Bridge, the Ranney and Beer's bridges), Keene (the Hurricane
# Mountain fire tower), Au Sable Forks and Upper Jay (Rockwell Kent's Asgaard Farm, the Graves Mansion, the Tahawus Masonic
# Lodge, Wellscroft) and four cure cottages in the Essex County part of Saranac Lake.
# Read from Wikipedia, the National Register records, the Ausable Club's 2025 boundary amendment and The Uplands' form
# (New York State Parks and the Park Service), the AuSable River Valley bridges multiple property form, the Keene Valley
# Country Club's statement of significance, the Historic Saranac Lake wiki, the Department of Environmental Conservation,
# Adirondack Life (2019), Whiteface Region (2022), the Lake Placid News (2021), Lakes to Locks Passage and Psychiatric News.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HSL(p, t): return ['Historic Saranac Lake wiki: ' + t, 'https://localwiki.org/hsl/' + p]
MPS = ['National Register multiple property form: Historic Bridges of the AuSable River Valley', 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64500443_text']

BATCH={'key':'essexmtn_pljf','label':'Essex County High Peaks, New York','added':'2026-12-17 19:39'}

PLACES=[
N('ausable-club-st-huberts','Ausable Club (St. Hubert\'s Inn)','St. Huberts','adk','hotel','standing',44.15159,-73.78011,'exact','view','walk','hotels','1890',
  "Beede's Hotel, opened in 1876 at the head of the Ausable valley, was one of the first Adirondack hotels for wealthy sportsmen. In 1887 a group of summer people led by William G. Neilson of Philadelphia formed the Adirondack Mountain Reserve and bought about 25,000 acres round the Ausable lakes to save them from the loggers; in 1890 they bought the hotel too, and in March of that year it burned. The Philadelphia firm Wilson Brothers & Company drew a new one, built in about four months by a large crew helped by local men, and it opened as St. Hubert's Inn on July 15, 1890. The inn failed, and since 1905 it has been the clubhouse of the Reserve's own Ausable Club.",
  look="A rambling wood-frame clubhouse of three and a half stories in painted clapboard, in two long blocks set at an angle and joined by a three-story octagonal porch that looks out at Giant, Noonmark and the Great Range; a porch runs the whole length of the ground floor. Only two-thirds of the 1890 plan was ever built. Wikipedia says the building has changed remarkably little inside or out. Cottages, the 1889 library (now the golf shop) and tennis courts of 1902 and 1907 stand round it. A private club: interior not open to the public.",
  hook="A hotel built in four months after the old one burned, still a private club under the High Peaks.",
  accn="Owned by the Adirondack Mountain Reserve and its Ausable Club; members and guests only. Wikipedia says trails on the Reserve's land are open to the public under an easement, with restrictions; hikers park at the Reserve's lot off Route 73, and from May 1 to October 31 a free parking reservation (hikeamr.org) is needed and walk-ins without one are not allowed (Department of Environmental Conservation, 2025). Stay on the road and trails and off the club grounds.",
  links=[W('Ausable Club'), NR('05000683','Ausable Club'), ['National Register boundary amendment: Ausable Club (New York State Parks)','https://parks.ny.gov/documents/shpo/national-register/AusableClubBoundaryAmendmentandAdditionalDocumentationKeeneEssexCounty.pdf'], ['DEC and the Adirondack Mountain Reserve: 2025 parking reservations','https://dec.ny.gov/news/press-releases/2025/4/dec-and-adirondack-mountain-reserve-announce-start-of-2025-parking-reservation-system']],
  conf=None, th=[44.14951,-73.76796], thn='Adirondack Mountain Reserve hiker parking, Ausable Club Road off Route 73 (reservation May to October)', brick='?', hours='',
  arch='Wilson Brothers & Company', archw="Wikipedia and the 2025 boundary amendment: designed by Wilson Brothers & Company of Philadelphia, plans prepared with H. A. Macomb of that firm"),

N('putnam-camp-st-huberts','Putnam Camp','St. Huberts','adk','inst','standing',44.15310,-73.76706,'site','ask','drive','','c. 1850, 1875–1905',
  "A farm first, the Beede farm, with a farmhouse and a timber-frame barn of about 1850. In 1875 and 1876 three Boston families, the Bowditches, Putnams and Jameses, made it their summer camp: the physiologist Henry Pickering Bowditch, the philosopher William James, Charles Pickering Putnam and the neurologist James Jackson Putnam. James Jackson Putnam helped bring Sigmund Freud to America in 1909, and after Freud's lectures at Clark University he spent a few days with Putnam at the camp. Eleven buildings were put on the National Register in 2012.",
  look="The Lower and Upper Camp: the Beede farmhouse and barn of about 1850 and cabins with names, the Shanty (about 1875), the Stoop, the Coop, the Nursery, Chatterbox and the Parent's Assistant (1877 to about 1890), the Ark (1905) and the Doctor's House (about 1905), in the rustic Adirondack manner. A private camp: interior not open, and whether the cabins can be seen from Route 73 was not checked.",
  hook="The camp where William James summered and Freud stayed in 1909.",
  accn="Private seasonal camp at 1196 Route 73, St. Huberts (Park Service record). Not open to visitors; do not go onto the property. The pin is on the buildings at that address.",
  links=[W('Putnam Camp'), NR('12000876','Putnam Camp'), W('James Jackson Putnam'), ['Psychiatric News (2009): Clark notes centenary of historic Freud visit','https://psychnews.psychiatryonline.org/doi/10.1176/pn.44.17.0004']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('keene-valley-library','Keene Valley Library','Keene Valley','adk','civic','standing',44.19045,-73.78621,'exact','open','drive','','1896',
  "The village library of Keene Valley, built in 1896 to plans the Park Service credits to the Rev. William Dodge, and enlarged in 1923, 1931, 1962, 1985 and 2017. The first block is a one-story timber-frame building on a random ashlar foundation, with features of the Shingle Style and of Adirondack building. It was put on the National Register in 2000.",
  look="The 1896 shingled main block on its stone foundation, with the later wings behind. A working public library; interior fittings not checked.",
  hook="A shingled 1896 village library in the High Peaks.",
  accn="The public library at 1796 Route 73 in the centre of Keene Valley. Hours not checked: no page of the library's own was read.",
  links=[W('Keene Valley Library'), NR('00001528','Keene Valley Library')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='William Dodge', archw="National Register record: architect Dodge, Rev. William"),

N('keene-valley-country-club-notman-bridge','Keene Valley Country Club and the Notman Bridge','Keene Valley','adk','landmark','standing',44.19139,-73.78472,'site','view','walk','','1902, 1913',
  "George Notman of Keene Valley joined two small riverbank houses, one of them Lont Hammer's, into an L before 1900, and in 1902 the Keene Valley Country Club was founded round them as a voluntary club, mostly for tennis, since the Ausable Club's golf course in St. Huberts could not be rivalled. Its other buildings were brought in too: a one-room village schoolhouse became the men's bathhouse and a former saloon was moved for the women's use; courts were added in 1905 and a pool in 1916. In 1913 Clarence Edmonds built the Notman Bridge across the Ausable to reach the Notman family cottage on a knoll above the river: a 62-foot concrete arch faced with stone, the earliest of the valley's bridges in the picturesque rustic manner (the bridges form also gives 1923 in one line).",
  look="The clubhouse of joined old houses, the little schoolhouse and the other moved buildings beside the river, with Notman's stone wall along the bank; the Notman Bridge is a single stone-faced arch, 16 feet wide, about 14 feet above the water. Interior not checked.",
  hook="A country club made of moved houses, a schoolhouse and a saloon, with a stone arch to the founder's cottage.",
  accn="A private members' club on Country Club Way off Route 73 in Keene Valley; Wikipedia says the bridge is privately owned and reached through the club. Look from the public road; do not go onto the club grounds or the bridge without leave.",
  links=[NR('99001328','Notman Bridge'), W('Notman Bridge'), MPS, ['Keene Valley Country Club: narrative statement of significance','https://haydaymarketing.wildapricot.org/resources/Documents/KVCC%20Narrative%20Statement%20of%20Significance.pdf']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Clarence Edmonds', archw="National Register record for the Notman Bridge: Edmonds, Clarence, builder"),

N('ranney-bridge-keene-valley','Ranney Bridge','Keene Valley','adk','landmark','standing',44.18194,-73.78417,'site','view','walk','','1902',
  "A Pratt pony truss built in 1902 by the Canton Iron Bridge Company, the only bridge on the Ausable that firm is known to have built. It first stood at the hamlet of New Russia and was moved here about 1925, where it carries a private road over the East Branch to summer houses south of Keene Valley; the bridges form says many of the valley's summer homes can be reached only over at least one public and one private bridge.",
  look="A small steel pony truss, 59 feet 9 inches long and 15 feet 9 inches wide, about 7 feet above the water. Whether it can be seen from a public road was not checked.",
  hook="A truss bridge that moved from New Russia to carry a private lane.",
  accn="On a private road (Park Service record); look only from public ground and do not cross without leave.",
  links=[W('Ranney Bridge'), NR('99001329','Ranney Bridge'), MPS],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Canton Iron Bridge Company', archw="Wikipedia and the National Register record: built by the Canton Iron Bridge Company"),

N('beers-bridge-keene-valley','Beer\'s Bridge','Keene Valley','adk','landmark','standing',44.16973,-73.78226,'site','view','walk','','c. 1900',
  "A Pratt pony truss over the East Branch of the Ausable south of Keene Valley, built about 1900 (Wikipedia and the Park Service credit the Pratt, Tomas & Caleb Company). The bridges form names it with the Ranney and Notman bridges as the spans that tie the summer homes of Keene Valley to the main road.",
  look="A small metal pony truss on a private road. Its size and abutments were not read; whether it can be seen from a public road was not checked.",
  hook="One of the private truss bridges that carry Keene Valley's summer lanes.",
  accn="On a private road (Park Service record); look only from public ground and do not cross without leave.",
  links=[W("Beer's Bridge"), NR('99001327',"Beer's Bridge"), MPS],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Pratt, Tomas & Caleb Company', archw="Wikipedia and the National Register record (architect field: Pratt, Tomas & Caleb)"),

N('hurricane-mountain-fire-tower-keene','Hurricane Mountain fire tower','Keene','adk','landmark','standing',44.23533,-73.71069,'exact','public','hike','','1919',
  "A 35-foot steel lookout tower that the Aermotor company made in prefabricated pieces and that was put up on the bare summit of Hurricane Mountain in 1919, one of the state's front line against forest fires in the Adirondack Park. The National Register listing of 2007 takes in the tower, two trails to the summit and the ruins of the observer's lean-to style cabin; the state now manages it as the Hurricane Mountain Fire Tower Historic Area.",
  look="The steel tower and cab on a bare rock summit with a view all round, to the High Peaks, Lake Champlain and the Green Mountains, and the ruins of the observer's cabin. Whether the cab is open was not checked.",
  hook="A 1919 Aermotor tower on a bald summit between the High Peaks and Lake Champlain.",
  accn="State Forest Preserve, Hurricane Mountain Wilderness (Department of Environmental Conservation). Three trails: from the Route 9N trailhead about 6.5 miles west of Elizabethtown, 3.4 miles and about 2,000 feet of climb, steep and rough; from the end of Hurricane Mountain Lane, 2.7 miles; from Crow's Clearing at the end of O'Toole Road, 3 miles. The DEC page gives the summit as 3,678 feet in one place and 3,694 in another.",
  links=[W('Hurricane Mountain Fire Observation Station'), NR('06001145','Hurricane Mountain Fire Observation Station'), ['NYSDEC: Hurricane Mountain Wilderness','https://dec.ny.gov/places/hurricane-mountain-wilderness']],
  conf=None, th=[44.21154,-73.72294], thn='Route 9N trailhead parking (DEC), about 6.5 miles west of Elizabethtown', brick='no', bcol='none', hours='',
  builder='Aermotor Company', archw="Wikipedia and the National Register record: a prefabricated tower built by the Aermotor company"),

N('asgaard-farm-au-sable-forks','Asgaard Farm (Rockwell Kent\'s farm)','Au Sable Forks','adk','landmark','standing',44.4230,-73.6754,'site','open','drive','','1927–1971',
  "In 1927 the painter, writer and illustrator Rockwell Kent moved to an Adirondack farmstead above Au Sable Forks, named it Asgaard, ran it as a dairy and lived and worked in his studio there for the rest of his life; he died in 1971 and is buried on the farm. In his book This Is My Own (quoted by Wikipedia) he wrote of the whole half-circle of the Adirondacks spread before it, Whiteface to the north and the highest peaks to the south. After more than twenty years of rebuilding it is a small farm and dairy again, owned and run by the Butler family, and it is on the National Register.",
  look="Kent's farm under the High Peaks, with his studio, his grave and the Emerson House that he designed and built for the family who ran his dairy, now a rented farm-stay cottage. Which of Kent's buildings can be seen from the farm store was not checked.",
  hook="Rockwell Kent's dairy farm, where he painted, wrote and is buried.",
  accn="A working farm, Asgaard Farm & Dairy, 74 Asgaard Way, Au Sable Forks, run by Rhonda Butler and David Brunner (Lakes to Locks Passage). Lakes to Locks Passage lists farm store hours on Thursday and Saturday all year; check the farm's own page before going, and keep to the store and public areas.",
  links=[W('Rockwell Kent'), NR('100004907','Asgaard Farm'), ['Lakes to Locks Passage: Asgaard Farm & Dairy','https://passageport.org/?p=3818'], ['Go Adirondack: Rockwell Kent and his mythic farm','https://goadirondack.com/post/coastal-tales-rockwell-kent-and-his-mythic-farm']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('graves-mansion-au-sable-forks','Graves Mansion','Au Sable Forks','adk','landmark','standing',44.4398,-73.6805,'area','view','walk','','1870s',
  "Henry Graves, treasurer of the J. and J. Rogers iron company, built this red brick Second Empire house in the 1870s for his wife Kate, daughter of the company's co-founder James Rogers, among the company workers' houses; President Cleveland called in August 1886. Thirty-two rooms on three floors with nine marble fireplaces, carved woodwork by R. Prescott and Sons of Keeseville and greenhouses. Adirondack Life (2019) repeats the story that Graves built it with company money; the town historian calls that legend untrue (2022). After the family it was cut into apartments and stood empty, robbed and leaking, until a new owner began clearing and repairing it in 2020; it is on the National Register.",
  look="Red brick laid in arches and herringbone patterns, with the master mason's initials set in the brick high on the outside wall. Inside, parquet floors, carved staircases and ceilings and tiled fireplaces, many of the brass hummingbird door fittings stolen. Under repair by a private owner; not open.",
  hook="An iron company treasurer's 32-room brick mansion, rescued after years of looting.",
  accn="Private, at the corner of Church and College streets in Au Sable Forks (Whiteface Region, 2022; Adirondack Life gives Rome Street). Look from the street; do not go onto the grounds. Updates on the owner's social media pages (Whiteface Region).",
  links=[NR('100008338','Graves Mansion'), ['Whiteface Region (2022): The grandest lady of them all','https://whitefaceregion.com/story/2022/the-grandest-lady-of-them-all'], ['Adirondack Life (2019): A Graves situation','https://www.adirondacklife.com/2019/12/03/a-graves-situation/']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='F. L. Perkins', archw="Whiteface Region (2022): designed by F. L. Perkins, a Burlington, Vermont architect"),

N('tahawus-masonic-lodge-au-sable-forks','Tahawus Masonic Lodge (Tahawus Cultural Center)','Au Sable Forks','adk','civic','standing',44.44089,-73.67589,'exact','ask','walk','','1911',
  "A Masonic hall on the main street of Au Sable Forks, built in 1911 to plans by C. F. Kingsley, with the Adirondack Record printed on its ground floor and, in later years, a laundromat. The Masons moved their meetings down to the ground floor and left the upper two floors empty, and the building spent years on the market. From about 2008 Rebecca Kelly and Craig Brashear, through their Appleby Foundation, bought and restored it to Kingsley's design as the Tahawus Cultural Center; it was put on the National Register in 2021.",
  look="The 1911 lodge building, with shops on the ground floor, the Windows Gallery on the second floor and the Cloudsplitter dance studio on the third. Interior fittings not checked.",
  hook="A 1911 Masonic hall turned into a gallery and dance studio.",
  accn="Tahawus Cultural Center, on Route 9N (Main Street) in Au Sable Forks; the Lake Placid News (2021) says visits are by appointment. Ground-floor shops are rented to tenants.",
  links=[NR('100006216','Tahawus Masonic Lodge'), ['Lake Placid News (2021): Tahawus Center lands on National Register','https://www.lakeplacidnews.com/news/local-news/2021/10/01/up-close-tahawus-center-lands-on-national-registry-of-historic-places']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='C. F. Kingsley', archw="Lake Placid News (2021): C.F. Kingsley, the building's architect"),

N('wellscroft-upper-jay','Wellscroft','Upper Jay','adk','landmark','standing',44.34486,-73.77341,'site','view','drive','','1903',
  "A large Tudor Revival summer estate built in 1903 above the Ausable at Upper Jay, designed, the Park Service says, by E. L. Bliss. The house is long and two and a half stories high, with projecting bays, porches, gables and dormers, a porte cochere, a service wing and a big half-round projection at the back. The estate kept its power house, fire house, gazebo, root cellar and reservoir, and it was put on the National Register in 2004.",
  look="The first story faced in native fieldstone, with Arts and Crafts woodwork inside (Wikipedia). Ruins of the caretaker's house and the carriage house and the remains of the landscaped grounds are on the property. A private estate; whether it can be seen from Route 9N was not checked.",
  hook="A 1903 Tudor summer estate with its own power house and fire house.",
  accn="Private, at 158 Route 9N, Upper Jay (Park Service record), up Wellscroft Way. Not open; do not go onto the grounds. Wells Memorial Library is nearby in Upper Jay.",
  links=[W('Wellscroft'), NR('03001513','Wellscroft')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='E. L. Bliss', archw="National Register record: architect Bliss, E.L"),

N('marquay-cottage-saranac-lake','Marquay Cottage','Saranac Lake','adk','inst','standing',44.32263,-74.12184,'exact','view','walk','','c. 1914',
  "A cure cottage built about 1914 by John Marquay, a guide, whose daughter Mildred was a nurse; the Park Service record names him as its architect. It is a Queen Anne house of rusticated cast-concrete blocks, which the Register form calls unusual for the area, made by John Norman at the Norman family's masonry business on Lake Flower Avenue. The Historic Saranac Lake wiki identifies the design as the Maytown of the Sears catalogue, though built here without Sears' pre-cut materials; a health survey of 1917 found a tuberculosis patient living in it.",
  look="Two and a half stories of rock-faced concrete block with a gable roof and cross gables, an octagonal corner tower with a pyramid roof, and a glazed cure porch across the back of the second floor. A private house: interior not checked.",
  hook="A Sears catalogue house in concrete block, with a tower and a cure porch.",
  accn="Private house at 67 Slater Avenue, Saranac Lake (formerly 6 Slater Street). Look from the street.",
  links=[W('Marquay Cottage'), NR('92001439','Marquay Cottage'), HSL('Marquay_Cottage','Marquay Cottage')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='John Marquay', archw="National Register record (architect Marquay, John); the Historic Saranac Lake wiki says the guide John Marquay built it"),

N('kennedy-cottage-saranac-lake','Kennedy Cottage (National Vaudeville Artists Cottage)','Saranac Lake','adk','inst','standing',44.32706,-74.12616,'exact','view','walk','','1897',
  "A large Queen Anne cure cottage of 1897 that A. G. Kennedy ran as a registered private sanatorium; the 1916 directory gives Mrs. A. G. Kennedy room for ten patients at 12 to 25 dollars a week. Before the Will Rogers hospital opened in 1928, the National Vaudeville Artists Philanthropic Association sent its sick performers here. The wiki lists it under other keepers' names until 1949, and it was put on the National Register in 1992; it stands in the Helen Hill Historic District.",
  look="A two and a half story frame house with a three-story tower set at 45 degrees on the northwest corner, a glass-enclosed verandah and three cure porches (a fourth, at the back, closed in). The Historic Saranac Lake wiki calls it relatively unaltered. A private house: interior not checked.",
  hook="Where vaudeville sent its consumptive actors before Will Rogers.",
  accn="Private house at 98 Shepard Avenue, Saranac Lake (formerly 24/26). Look from the street. Noyes Cottage and Coulter Cottage are on the same hill.",
  links=[W('Kennedy Cottage (Saranac Lake, New York)'), NR('92001437','Kennedy Cottage'), HSL('Kennedy_Cottage','Kennedy Cottage')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('coulter-cottage-saranac-lake','Coulter Cottage','Saranac Lake','adk','inst','standing',44.32655,-74.12601,'exact','view','walk','','1897–1899',
  "The Adirondack architect William L. Coulter (1865 to 1907) built this Shingle Style house on Helen Hill for himself between 1897 and 1899. It was later leased out as a cure cottage: the tuberculosis society's records list a nursing cottage and boarding houses here under several keepers between 1925 and 1930. It was put on the National Register in 1992 and stands in the Helen Hill Historic District.",
  look="A two and a half story frame house on a stone foundation under a gambrel roof, with a sitting-out porch, four upper sleeping porches and a large sleeping porch on the north side. A private house: interior not checked.",
  hook="An Adirondack architect's own house of sleeping porches.",
  accn="Private house at 82 Shepard Avenue, Saranac Lake (formerly 34). Look from the street.",
  links=[W('Coulter Cottage'), NR('92001438','Coulter Cottage'), HSL('Coulter_Cottage','Coulter Cottage'), W('William L. Coulter')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='William L. Coulter', archw="Wikipedia and the Historic Saranac Lake wiki: designed by William L. Coulter as his own residence"),

N('dr-henry-leetch-house-saranac-lake','Dr. Henry Leetch House','Saranac Lake','adk','inst','standing',44.32733,-74.12006,'site','view','walk','','1931–1932',
  "A Tudor Revival cure cottage built in 1931 and 1932 for Dr. Henry Leetch, a tuberculosis specialist who had the disease himself, designed by the Saranac Lake architect William Distin and built by Branch & Callanan. Leetch lived here until he retired in 1965. It was put on the National Register in 1992.",
  look="A two-story frame house on a fieldstone foundation, with a glass-enclosed cure porch over the garage, metal casement windows on three sides, and a second cure porch at the back under a shed dormer. The Historic Saranac Lake wiki says most of the original interior detailing survives. A private house: interior not open.",
  hook="A TB doctor with TB, and the cure porch he built over his garage.",
  accn="Private house at 12 Labrador Lane, Saranac Lake (formerly 3 Johnson Road). Look from the street.",
  links=[W('Dr. Henry Leetch House'), NR('92001471','Dr. Henry Leetch House'), HSL('Dr._Henry_Leetch_House','Dr. Henry Leetch House')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William L. Distin', builder='Branch & Callanan', archw="Wikipedia names William L. Distin; the Historic Saranac Lake wiki writes William G. Distin and names Branch & Callanan as the builders"),
]

PIN_NOTES={
 'ausable-club-st-huberts':"Wikipedia's coordinate was in the woods 70 m northwest; moved onto the long white clubhouse with its angled wings, seen on the aerial.",
 'putnam-camp-st-huberts':"OpenStreetMap's building at 1196 Route 73, the Park Service address, about 100 m southeast of Wikipedia's point; the aerial shows a cluster of buildings in a clearing there; which cabin is which was not settled.",
 'keene-valley-library':"OpenStreetMap's library at 1796 Route 73; the aerial shows the building on the west side of Route 73.",
 'keene-valley-country-club-notman-bridge':"Wikipedia's coordinate for the Notman Bridge, about 20 m from OpenStreetMap's clubhouse; the aerial shows a short crossing over the river beside the club's buildings, tennis courts and pool.",
 'ranney-bridge-keene-valley':"Wikipedia's coordinate; the aerial shows the river and a lane in leafless trees there, but the truss itself could not be made out.",
 'beers-bridge-keene-valley':"Wikipedia's coordinate was on Route 73; moved 19 m east onto the crossing where a lane leaves the highway eastward, seen on the aerial.",
 'hurricane-mountain-fire-tower-keene':"OpenStreetMap's summit of Hurricane Mountain, where the tower stands; the aerial shows the bare rock summit (the tower itself is too small to pick out); the trailhead point is OpenStreetMap's Hurricane Mountain Parking Area on Route 9N, 44 m from the DEC page's coordinate, in trees beside the road on the aerial.",
 'asgaard-farm-au-sable-forks':"The Register list's coordinate; the aerial shows it on the farm buildings and yard at the end of Asgaard Way among open fields; which building is which was not settled.",
 'graves-mansion-au-sable-forks':"The Register list's coordinate, near the corner of Church and College streets named by Whiteface Region (2022); the aerial shows two large buildings with lawns there, and which is the mansion was not settled, so it stays an area pin.",
 'tahawus-masonic-lodge-au-sable-forks':"OpenStreetMap's Tahawus Cultural Center building on Route 9N; the aerial shows it on a main-street building by the river bridge.",
 'wellscroft-upper-jay':"Wikipedia's coordinate was on a drive in the woods; moved about 160 m north onto the long house among the buildings on Wellscroft Way, seen on the aerial in an open clearing.",
 'marquay-cottage-saranac-lake':"OpenStreetMap's address point for 67 Slater Avenue; the aerial shows it on a house in the block.",
 'kennedy-cottage-saranac-lake':"OpenStreetMap's address point for 98 Shepard Avenue; the aerial shows it on a house south of the avenue.",
 'coulter-cottage-saranac-lake':"OpenStreetMap's address point for 82 Shepard Avenue; the aerial shows it on a house south of the avenue.",
 'dr-henry-leetch-house-saranac-lake':"OpenStreetMap's address point for 12 Labrador Lane; on the aerial it falls in pines by the shore of the pond, where the house is hidden by the trees.",
}
