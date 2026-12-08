# December 8, 2026: Tennessee iron furnaces of the charcoal era, a pass over the Western Highland Rim iron belt
# (Stewart, Dickson, Williamson, Perry and Lewis counties), with one furnace in the Unaka mountains of East Tennessee
# and the Bluff Furnace site at Chattanooga. Standing stacks, furnace sites, an ore pit and a mill race on the
# Natchez Trace Parkway, and three ironmasters' houses.
# Facts from the linked sources only, read in this session: National Register records and nomination forms
# (NPGallery), Wikipedia, HMdb markers, the National Park Service's Natchez Trace Parkway pages, the Perry County
# Chamber of Commerce driving tour, the Tennessee Encyclopedia, the Tennessee State Parks management plan for
# Montgomery Bell State Park, TNGenWeb, the American Battlefield Trust, Four Rivers Explorer and the Williamson Source.
# Most of the Western Highland Rim furnace sites are listed on the National Register with their addresses kept back;
# only those a source shows by a public road or on public land are here. Middle Tennessee keeps Central time.
from data_b import N
from data_ma import W

def NR(ref, label='National Register nomination form'):
    return [label, 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text' % ref]

def HM(num, label):
    return ['HMdb: ' + label, 'https://www.hmdb.org/m.asp?m=%s' % num]

MPS = NR('64500606', 'Iron Industry on the Western Highland Rim, National Register study (1987)')

BATCH = {'key': 'tnfurn_pdqf', 'label': 'Tennessee iron furnaces', 'added': '2026-12-08 05:01'}

PLACES = [
N('cedar-grove-furnace-linden', 'Cedar Grove Iron Furnace', 'Linden', 'tn', 'industry', 'ruins', 35.55806, -87.96111, 'site', 'public', 'drive', '', '1832–1862',
  'A charcoal iron furnace near the mouth of Cedar Creek on the Tennessee River, built as a single stack in 1832 and rebuilt in 1833 as a double stack. Sources give its builder as William Dixon and as Wallace Dixon. At its height it worked close to 120 Black and white workers, most of them enslaved, and made about 1,800 tons of pig iron a year, shipped from a landing on the river. In February 1862, after Fort Henry fell, three Union gunboats shelled the works; the ironmaster, William Bradley, was killed, and the furnace never ran again. By 1883 only the stone stacks were left.',
  'One truncated pyramid of local limestone holding two stacks, about 30 feet tall and 31 by 52 feet at the base, lined with handmade fire brick. It is the only double-stack charcoal furnace left in Tennessee. Two Civil War Trails and state markers stand on Buckfork Road.',
  'The only double-stack charcoal furnace left in Tennessee, shelled by Union gunboats in 1862.',
  'Owned by Perry County, which was given the stack and three and a half acres for a park in 1976. From Linden take U.S. 412 west 6.6 miles, turn left onto Buckfork Road and go south about 5.2 miles; the furnace is on the right (county chamber of commerce driving tour). Parking and any hours were not found on a page of the county\'s.',
  [W('Cedar Grove Iron Furnace'), ['Perry County Chamber of Commerce: driving tour, Cedar Grove Iron Furnace', 'https://chamber.perrycountytn.com/history/driving-tour/a-way-to-garden-2'],
   HM(74987, 'Cedar Grove Iron Furnace (Civil War Trails)'), ['American Battlefield Trust: Cedar Grove Iron Furnace', 'https://www.battlefields.org/visit/heritage-sites/cedar-grove-iron-furnace'],
   ['National Register record 73001814', 'https://npgallery.nps.gov/AssetDetail/NRIS/73001814']],
  conf='mixed', brick='?', fireb='Perry County Chamber of Commerce driving tour: the furnace was "lined with handmade firebricks".'),

N('bear-spring-furnace-dover', 'Bear Spring Furnace', 'Dover', 'tn', 'industry', 'ruins', 36.47583, -87.75278, 'site', 'view', 'drive', '', '1873',
  'Joseph and Robert Woods and Thomas Yeatman of Nashville, whose Cumberland Iron Works ran several Stewart County furnaces with enslaved labour, built a charcoal cold-blast furnace here in 1830 (one web history says about 1832). Union gunboats destroyed it after Fort Donelson fell in 1862. The stack standing today was built in 1873, with a railroad to Tennessee Ridge whose bed the highway follows. When it stopped is not settled: the state marker says operations ended in 1901, while a regional history says it ran until 1927 and calls it the last cold-blast charcoal furnace in the country; the county\'s iron marker gives 1927 as the closing of Dover Furnace No. 2.',
  'The stone stack and a support pillar beside it, seen along Tennessee 49 in the Bear Spring community. Everything else on the site was razed in 1928, and the village and rail line are gone. A regional history says an engraving on the stack names the men who built it in 1873; the words were not checked.',
  'A cold-blast stack of 1873 standing beside the highway that took the place of its railroad.',
  'The state marker stands on Tennessee 49 about a mile west of Cross Creek Road (near 2419 TN 49). The furnace site is listed on the National Register with its address kept back, and who owns the ground was not found: look from the road and do not go onto the land without leave.',
  [HM(155815, 'Bear Spring Furnace (state marker 3C 30)'), HM(278525, 'The Stewart County Iron Industry'), ['Four Rivers Explorer: Bear Spring Furnace', 'https://www.fourriversexplorer.com/bear-spring-furnace/'],
   ['Atlas Obscura: Bear Spring Furnace', 'https://atlasobscura.com/places/bear-spring-furnace'], W('National Register of Historic Places listings in Stewart County, Tennessee'), MPS],
  conf='mixed', brick='?'),

N('clarksville-iron-furnace-erwin', 'Clarksville Iron Furnace', 'Erwin', 'tn', 'industry', 'ruins', 36.14806, -82.52778, 'site', 'public', 'drive', '', '1833–1844',
  'A charcoal iron furnace on Clarks Creek (no relation to the city of Clarksville), built in the spring of 1833 by Edward West and Co., a partnership of Elijah Embree, Montgomery Stuart and Edward West Jr. It smelted ore from Bumpass Cove with charcoal, its bellows driven by a water wheel, and went into blast late in 1833 or early in 1834. In 1844 a failure of the mill race flooded the works and the owners never rebuilt.',
  'The ruin of the stack, of native stone, about two storeys high according to the 1973 Register form, beside Clarks Creek; a hiking guide says to look left for the stone walls after crossing the bridge over the creek. It is easiest to see in winter, when the leaves are down.',
  'An 1833 furnace the creek put out of business.',
  'In the Cherokee National Forest, on Forest Service land (the Register form names the Forest Service as owner), off a narrow dirt road along Clarks Creek south of Tennessee 107. Parking was not found on a Forest Service page.',
  [W('Clarksville Iron Furnace'), NR('73001852', 'Clarksville Iron Furnace Register form (1973)'), ['Hiking Project: Clarksville Iron Furnace', 'https://hikingproject.com/gem/1045/clarksville-iron-furnace']],
  brick='?', builder='Edward West and Co.', archw='Wikipedia and the 1973 Register form: the furnace was built by Edward West and Co., formed in 1833 by Elijah Embree, Montgomery Stuart and Edward West Jr.'),

N('cumberland-furnace-iron-plantation', 'Cumberland Furnace iron plantation', 'Cumberland Furnace', 'tn', 'town', 'standing', 36.26861, -87.35972, 'area', 'view', 'drive', '', '1793–1942',
  'James Robertson bought land here in 1793 (the 1977 Register form says 1792) and built the first iron works west of the Cumberland Mountains. Montgomery Bell bought it in 1804 (the form says 1812) and cast cannon shot for Andrew Jackson\'s army in the War of 1812; Anthony Wayne Van Leer owned it from 1825 to 1863, and James Drouillard ran it until 1889. A coke furnace replaced the charcoal one in 1892 and 1893, the Warner Iron Company worked it from 1899 to 1938, and the last iron was made here in 1942. The village was listed on the National Register as a historic district in 1988.',
  'A company village of the iron works: the Drouillard mansion on its hill, St. James Episcopal Church of 1878, a log cabin of the early iron plantation (Stark\'s cabin, on Cinder Road), houses, and a depot of about 1920 and a limestone quarry named in the Register study. Markers of the village association stand at the buildings. No furnace stack is described as standing: Robertson\'s furnace stood on Furnace Creek, and Bell\'s about half a mile east of it, east of the Methodist church.',
  'The iron village Montgomery Bell bought, which made iron from the 1790s to 1942.',
  'An unincorporated village on Tennessee 48 north of Charlotte. The state marker is on Tennessee 48 near 5395 Highway 48 North. The buildings are private or in church use; see them from the roads.',
  [HM(151422, 'Cumberland Furnace Iron Plantation (state marker 3E 16)'), HM(151425, 'Stark\'s Cabin'), W('Cumberland Furnace, Tennessee'),
   ['TNGenWeb Dickson County: Cumberland Furnace, a frontier industrial village', 'https://tngenweb.org/dickson/?p=956'], ['National Register record 88001109', 'https://npgallery.nps.gov/AssetDetail/NRIS/88001109'], MPS],
  conf='mixed', brick='?'),

N('drouillard-house-cumberland-furnace', 'Drouillard House', 'Cumberland Furnace', 'tn', 'landmark', 'standing', 36.26625, -87.3581, 'area', 'view', 'drive', '', '1868–1870',
  'The house of James Pierre Drouillard, a Union captain, and Mary Florence Drouillard, who had inherited the Cumberland Furnace iron works from her grandfather Anthony Wayne Van Leer. It was built in 1868 to 1870 by craftsmen sent from Nashville, and Drouillard ran the furnace from it until the family sold the works in 1889. It was their main home until their brick house in Nashville was finished in 1886.',
  'A two-and-a-half-storey Italianate frame house with clapboard walls on a limestone foundation, one-storey wings, a veranda more than 100 feet long and a lookout on the roof ridge. The 1977 Register form found the original woodwork, mantels, floors and a hand-carved three-storey spiral staircase in place, and the house being restored as a private home. Interior not open to visitors on any page read.',
  'The ironmaster\'s house, with a spiral staircase three storeys high.',
  'A private house. The village association\'s marker stands at the foot of the Hunt Road driveway, off Leach Road, near 1044 Old State Highway 48. Look from the road.',
  [HM(151430, 'Drouillard House'), NR('77001267', 'Drouillard House Register form (1977)'), W('Drouillard House')],
  apart='cumberland-furnace-iron-plantation: the whole iron village and one house in it', brick='?'),

N('laurel-furnace-montgomery-bell', 'Laurel Furnace', 'Burns', 'tn', 'industry', 'ruins', 36.09312, -87.28723, 'area', 'public', 'walk', '', '1815–1850s',
  'A charcoal iron furnace built in 1815 by the ironmaster Richard C. Napier (Wikipedia names him Robert Napier), not by Montgomery Bell, whose name the park carries. By 1820 it made 660 tons of iron a year, worth over $32,000, and its pig iron went to Turnbull Forge in Cheatham County to be worked into wrought iron. It made iron until the late 1850s.',
  'The ruins of the furnace, which the park keeps as the Laurel Furnace interpretive site; its 2025 plan calls for clearing the growth that has crept over it and for more signs. The Ore Pit Loop trail, from a picnic area on Church Hollow Road, passes iron ore pits dug in the 1800s.',
  'The furnace in Montgomery Bell State Park that Montgomery Bell never owned.',
  'Montgomery Bell State Park, run by Tennessee State Parks, off U.S. 70 at Burns. The furnace site is listed on the National Register with its address kept back; the pin is the federal place-names point for the site, so ask at the park office for the way to it. A storm on November 7, 2025 brought down hundreds of trees and closed parts of the park for a time; what is open now, and the park\'s hours, were not checked (the park\'s own page could not be opened when this was written).',
  [W('Montgomery Bell State Park'), ['Tennessee State Parks: Montgomery Bell State Park management plan (2025)', 'https://www.tn.gov/content/dam/tn/environment/state-parks/ppp/strategic-mgmt-plans/updated-2025/tdec_montgomery-bell-state-park_strategic-mgmt-plan_final-2025.pdf'],
   ['National Register record 88000244', 'https://npgallery.nps.gov/AssetDetail/NRIS/88000244'], ['Richard C. Napier House Register form', 'https://npgallery.nps.gov/GetAsset/c8ea926f-59de-4db2-a81f-722a275fa622']],
  conf='mixed', brick='?', builder='Richard C. Napier', archw='The Richard C. Napier House Register form lists Laurel Furnace among the works Richard C. Napier established in 1815, and the park\'s 2025 plan calls it "Richard Napier\'s Laurel Furnace"; Wikipedia names the builder Robert Napier.'),

N('bluff-furnace-chattanooga', 'Bluff Furnace site', 'Chattanooga', 'tn', 'industry', 'marker', 35.05632, -85.30755, 'site', 'public', 'walk', '', '1854–1860',
  'The blast furnace of the East Tennessee Iron Manufacturing Company, built in 1854 on the bluff above the Tennessee River, with the ironmaster Robert Cravens as the one partner who knew the trade. It was a charcoal furnace with a 40-foot stack, loaded from the bluff top. In 1859 the stack was replaced by an iron-clad furnace fired with coke, the first plant in the South to use coke to smelt iron ore; it ran short of coke in May 1860, failed again after a second blast that November and never restarted. Its machinery went to Alabama, Union troops destroyed what stood in 1863, and the lower stack served for a time as a lime kiln.',
  'Nothing stands: the marker says every trace above ground was gone or buried by the end of the war. River erosion bared the walls of the casting shed in the late 1970s, and digs then worked out how the plant ran. The marker is on the Riverwalk under the Walnut Street Bridge, just north of the Williams Stairway.',
  'The first furnace in the South to smelt iron with coke, under the Walnut Street Bridge.',
  'On the Tennessee Riverwalk, a public path, reached from Bluff View Avenue or Riverfront Parkway (near 10 Bluff View Avenue).',
  [HM(184210, 'Bluff Furnace Historic Site'), ['Tennessee Encyclopedia: East Tennessee Iron Manufacturing Company', 'https://tennesseeencyclopedia.net/?p=749'],
   ['National Register record 80003808', 'https://npgallery.nps.gov/AssetDetail/NRIS/80003808']],
  conf='mixed', brick='?'),

N('caney-fork-furnace-fairview', 'Caney Fork Furnace', 'Fairview', 'tn', 'industry', 'ruins', 35.93685, -87.11132, 'area', 'view', 'drive', '', '1832–1848',
  'A limestone furnace stack built in 1832 by Moses Speer, the easternmost of the iron works of the Western Highland Rim, where 33 furnaces were in blast by 1847. It changed hands many times, failed and was out of blast by 1848; the land then went to timber and farming. The stack is on the National Register and is the only piece left in Williamson County of an industry that peaked in the 1850s. In March 2021 the land had just been sold for building, and the new owner agreed to hold off clearing while preservationists talked with him.',
  'The stone stack, photographed from four sides beside the county historical society\'s marker in July 2022. Whether it still stands after that was not checked.',
  'The last iron furnace stack in Williamson County, on land sold for building in 2021.',
  'The Williamson County Historical Society\'s marker is on Caney Fork Road near 7544 Caney Fork Road. The stack is on private land: look from the road.',
  [HM(202655, 'Caney Fork Furnace'), ['Williamson Source: historic site may be lost to indifference (March 2021)', 'https://williamsonsource.com/historic-site-may-be-lost-to-indifference/']],
  conf='mixed', brick='?', builder='Moses Speer', archw='Williamson Source, March 2021: "The limestone furnace stack was built in 1832 by Moses Speer"; the marker says the works ran under Moses Speer from 1832.'),

N('napier-house-charlotte', 'Richard C. Napier House', 'Charlotte', 'tn', 'landmark', 'standing', 36.22272, -87.36423, 'exact', 'view', 'drive', '', 'c. 1800',
  'A Federal brick house built about 1800 by Richard Napier Sr., father of the ironmaster Richard C. Napier (1773 to 1834), who managed Cumberland Furnace until 1804, began Tennessee Furnace and Forge about 1805, and set up Laurel Furnace and Turnbull Forge in 1815. The Register form calls it the only building known to survive that is tied to him.',
  'A two-storey brick house with walls about eighteen inches thick on a limestone foundation, jack-arch lintels and end chimneys, with a frame addition behind. The form found walnut doors, the original mantels and a stair with a six-sided newel post inside. A private home; interior not open.',
  'The house of the family that ran Laurel Furnace.',
  'A private house at 385 Old Highway 48, north of Charlotte. Look from the road.',
  [['Richard C. Napier House Register form, with the 2018 amendment', 'https://npgallery.nps.gov/GetAsset/c8ea926f-59de-4db2-a81f-722a275fa622'], ['National Register record 88001110', 'https://npgallery.nps.gov/AssetDetail/NRIS/88001110']],
  brick='?', builder='Richard Napier Sr.', archw='Register form: "Constructed circa 1800 by Richard Napier, Senior".'),

N('hollister-house-cumberland-city', 'Henry Hollister House', 'Cumberland City', 'tn', 'landmark', 'standing', 36.38222, -87.67444, 'site', 'view', 'drive', '', 'c. 1850',
  'Henry Hollister, an ironmaster from Ohio, bought this land in 1850, took down the Brunson furnace that stood on it and rebuilt it as Ashland Furnace, part of the Ashland Iron Works with Byron Forge; he also owned Poplar Spring Furnace in Montgomery County. He is believed to have built this brick house about 1850, and by 1860 he was reported worth $30,000.',
  'A two-storey brick house laid in Flemish bond, in a style between Greek Revival and Italianate that the Register form calls rare in Stewart County, with pedimented porches front and back and later additions on one side. A family cemetery with a cast-iron fence goes with it. Interior not open.',
  'An Ohio ironmaster\'s brick house on the site of the furnace he rebuilt.',
  'On Chapel Ridge Road about two and a half miles east of Cumberland City. Private: look from the road.',
  [['Henry Hollister House Register form', 'https://npgallery.nps.gov/GetAsset/5b9506b5-6515-4f42-b48f-01e93f2833e2'], W('National Register of Historic Places listings in Stewart County, Tennessee'), MPS],
  brick='?'),

N('stacker-house-dover', 'Samuel Stacker House', 'Dover', 'tn', 'landmark', 'standing', 36.46083, -87.795, 'site', 'view', 'drive', '', 'c. 1856',
  'Samuel Stacker, born in Pennsylvania in 1788, came to Nashville in 1819 as a contractor on the first bridge over the Cumberland and stayed to make iron: with his brother John he bought a Montgomery County furnace in the 1820s, and he held shares in the Cumberland Iron Works, which ran the Bear Spring and Bellwood furnaces, and in the LaGrange and Lafayette furnaces. He built this house about 1856 and died in 1859, leaving an estate of $60,000.',
  'A vernacular Greek Revival house with paired chimneys, a transom and sidelights at the door and its interior woodwork, with outbuildings of limestone, weatherboard and log, among them log quarters of enslaved workers that had been moved and were in poor condition in 1988. The only building known in Tennessee that is tied to Stacker. Interior not open.',
  'The house of a bridge builder who became an ironmaster.',
  'On Long Creek Road outside Dover (the Register record says Long Branch Road; Wikipedia gives 345 Long Creek Road). Private: look from the road.',
  [['Samuel Stacker House Register form', 'https://npgallery.nps.gov/GetAsset/c370eb14-9eae-4738-8a40-4d9d09a54f23'], W('National Register of Historic Places listings in Stewart County, Tennessee')],
  brick='?'),

N('steeles-iron-works-metal-ford', 'Steele\'s Iron Works (Metal Ford)', 'Hohenwald', 'tn', 'industry', 'traces', 35.46357, -87.47907, 'site', 'public', 'walk', '', 'c. 1820',
  'About 1820 a charcoal furnace here on the Buffalo River made pig iron, its blowing machinery driven by water led from the river in a mill race. The old Natchez Trace crossed the river at the same spot, Metal Ford, named for its hard stone bottom.',
  'No trace of the furnace itself has been found. A short trail, five to ten minutes on foot, leads to the mill race, and a slag pile lies along it.',
  'An iron works of the 1820s where the Natchez Trace forded the Buffalo River.',
  'Natchez Trace Parkway, run by the National Park Service: the Metal Ford turnoff at milepost 382.8, with car and bus parking, picnic tables and the trailhead at the end of Metal Ford Road (the park\'s accessibility page gives milepost 382.2).',
  [['National Park Service: Metal Ford', 'https://www.nps.gov/places/metal-ford.htm'], HM(84657, 'Steele\'s Iron Works')],
  brick='?'),

N('napier-mine-natchez-trace', 'Napier Mine', 'Hohenwald', 'tn', 'industry', 'traces', 35.4506, -87.46962, 'site', 'public', 'drive', '', '1820–1923',
  'An open-pit iron ore mine worked by hand from about 1820: the ore was dug with picks, broken with sledges, washed and hauled by mule wagon to the furnaces. John Catron, later a justice of the United States Supreme Court, was its chief promoter in the 1820s and 1830s, and the mine takes its name from the Napiers before him. The Napier Ironworks took it over in 1890 and built a railroad to Summertown, and the furnace was blown out for the last time in 1923.',
  'The abandoned open pit, behind a fence a few steps from two interpretive signs, and the old railroad grade. The pit\'s sides are loose: stay behind the fence.',
  'A hand-dug iron ore pit beside the Natchez Trace Parkway.',
  'Natchez Trace Parkway, run by the National Park Service, at milepost 381.8, with car and bus parking.',
  [['National Park Service: Napier Mine', 'https://www.nps.gov/places/napier-mine.htm'], ['Waymarking: Napier Mine, Natchez Trace Parkway', 'https://www.waymarking.com/waymarks/WMWYF0_Napier_Mine_Natchez_Trace_Parkway_Lewis_Co_TN']],
  brick='?'),
]

PIN_NOTES = {
  'cedar-grove-furnace-linden': 'Wikipedia infobox point; the HMdb markers on Buckfork Road give 35.55893, -87.96130, about 100 m away. Not checked on an aerial picture, so the pin marks the site.',
  'bear-spring-furnace-dover': 'The Register list point on Wikipedia; OpenStreetMap maps the ruin at 36.47592, -87.75264 and the state marker stands at 36.47600, -87.75248. Atlas Obscura gives 36.47546, -87.77014, about 1.5 km west, which does not agree. Not checked on an aerial picture.',
  'clarksville-iron-furnace-erwin': 'Wikipedia infobox point, which matches the latitude on the 1973 Register form (its longitude seconds cannot be read). Not checked on an aerial picture, so the pin marks the site.',
  'cumberland-furnace-iron-plantation': 'Wikipedia (federal place-names) point for the village; the district spreads over the village, so the pin marks the area.',
  'drouillard-house-cumberland-furnace': 'HMdb point for the village association marker at the foot of the driveway; the house is up the hill from it and was not found on an aerial picture, so the pin marks the area.',
  'laurel-furnace-montgomery-bell': 'Federal place-names point for "Laurel Furnace (historical)" (TopoQuest); the site\'s exact place is kept back by the Register and was not checked on an aerial picture, so the pin marks the area.',
  'bluff-furnace-chattanooga': 'HMdb point for the Bluff Furnace marker on the Riverwalk under the Walnut Street Bridge.',
  'caney-fork-furnace-fairview': 'HMdb point for the county historical society marker on Caney Fork Road; the stack is near it but its exact place was not checked on an aerial picture, so the pin marks the area.',
  'napier-house-charlotte': 'Latitude and longitude given for the house in the 2018 amendment to its Register form.',
  'hollister-house-cumberland-city': 'Register list point on Wikipedia. Not checked on an aerial picture, so the pin marks the site.',
  'stacker-house-dover': 'Register list point on Wikipedia. Not checked on an aerial picture, so the pin marks the site.',
  'steeles-iron-works-metal-ford': 'HMdb point for the National Park Service marker at the end of Metal Ford Road; the race is a short walk from it.',
  'napier-mine-natchez-trace': 'Waymarking point for the Napier Mine signs on the parkway. Not checked on an aerial picture.',
}
