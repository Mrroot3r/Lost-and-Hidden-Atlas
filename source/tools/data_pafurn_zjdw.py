# Pennsylvania iron furnaces of the charcoal era, with two ironmasters' mansions: stone stacks and furnace sites in the
# South Mountain, Juniata, Blacklick Valley, Laurel Highlands, Allegheny River and Schuylkill iron districts. Read from the
# state park history pages of the Department of Conservation and Natural Resources, the Pennsylvania Historical and Museum
# Commission, the county historical societies that own or keep the stacks (Centre, Blair, Indiana, Cambria, Clinton), the
# Indiana County Parks furnace leaflet, SAH Archipedia, the State Historic Preservation Office blog, the Appalachian Trail
# Museum, the Hay Creek Valley Historical Association, the National Register records and Wikipedia.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
DCNR = 'https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/'
PGF_HIST = ['Pine Grove Furnace State Park history (DCNR)', DCNR + 'pine-grove-furnace-state-park/history']
PGF_PARK = ['Pine Grove Furnace State Park (DCNR)', DCNR + 'pine-grove-furnace-state-park']
CAL_HIST = ['Caledonia State Park history (DCNR)', DCNR + 'caledonia-state-park/history']
CAL_PARK = ['Caledonia State Park (DCNR)', DCNR + 'caledonia-state-park']
ICP_LEAF = ['Iron furnaces of the Ghost Town Trail (Indiana County Parks leaflet)', 'https://indianacountyparks.org/wp-content/uploads/2023/11/iron-furnaces-of-Ghost-Town-Trail.pdf']

BATCH={'key':'pafurn_zjdw','label':'Pennsylvania iron furnaces','added':'2026-12-08 18:22'}

PLACES=[
N('pine-grove-furnace-stack','Pine Grove Furnace','Cooke Township','pac','industry','ruins',40.03187,-77.30646,'exact','public','walk','','1764–1895',
  'George Stevenson, Robert Thornburgh and John Arthur built Pine Grove Iron Works on Mountain Creek in 1764; it cast ten-plate stoves, fireplace backs and kettles. Michael Ege bought it in 1782 and his son Peter added Laurel Forge in 1830. Jay Cooke and Company took it over in 1864, and in the winter of 1878 the engineer John Birkinbine rebuilt and enlarged the furnace so it could burn coke and coal as well as charcoal; it made 6,000 tons of iron in 1883, its best year, and went out of blast in 1895 after 131 years. The state bought the 17,000-acre property in 1913 for its forest reserve.',
  'The stone furnace stack stands in the middle of the park\'s historic area. The state park lists the furnace, the ironmaster\'s mansion, the clerk\'s office, a stable, the grist mill (now the Appalachian Trail Museum), the second ironmaster\'s house (now the park office) and several workers\' houses as still standing from the iron village, with traces of races and charcoal hearths in the woods. Fuller Lake, the swimming lake, is the flooded ore pit.',
  'The furnace that a Civil War financier owned, halfway along the Appalachian Trail.',
  'Pine Grove Furnace State Park (Pennsylvania Department of Conservation and Natural Resources), on Route 233 about 8 miles from exit 37 of Interstate 81. The park is open every day of the year, sunrise to sunset; day use areas close at dusk (DCNR park page). No fee for day use was mentioned on the page read.',
  [PGF_HIST, PGF_PARK, W('Pine Grove Furnace State Park')],
  conf=None, th=[40.03153,-77.3058], thn='Park lot on Quarry Road, beside the furnace', brick='no', bcol='none', hours='Every day, sunrise to sunset (state park)',
  builder='George Stevenson; Robert Thornburgh; John Arthur', archw='DCNR park history: partners George Stevenson, Robert Thornburgh and John Arthur built the furnace in 1764'),

N('ironmasters-mansion-pine-grove','Ironmaster\'s Mansion (Pine Grove Furnace)','Cooke Township','pac','landmark','standing',40.03213,-77.30795,'exact','open','drive','','1829',
  'Peter Ege, ironmaster of Pine Grove Iron Works, built this house in 1829 for his wife, Jane Arthur Ege; the state park\'s history calls it a red brick mansion in the English Tudor manner. Later owners of the works who held it included Frederick Watts, a founder of what became Penn State, and the banker Jay Cooke. It fell out of use after the furnace closed in 1895, passed to the state with the iron works in 1913, and became a hostel for Appalachian Trail hikers. The Central Pennsylvania Conservancy restored it and reopened it in April 2011; the Appalachian Trail Museum has run the hostel since 2020.',
  'A large brick house a short walk west of the furnace stack, still used as a hostel and meeting place, with the Appalachian Trail passing close by. Interior not checked beyond the operator\'s word that it has hostel rooms and a private suite.',
  'Hikers sleep in the ironmaster\'s house at the midpoint of the Appalachian Trail.',
  'Owned by the state (DCNR) inside Pine Grove Furnace State Park; run as a hostel by the Appalachian Trail Museum. The museum\'s hostel page says it is open from April 1 to the end of October, 8 a.m. to 10 p.m. in hiker season, and by appointment only the rest of the year. The grounds are park land, open sunrise to sunset.',
  [['History of the Ironmasters Hostel (Appalachian Trail Museum)','https://atmuseum.org/ironmasters-history.html'], ['Ironmasters FAQs (Appalachian Trail Museum)','https://atmuseum.org/ironmasters-faqs.html'], PGF_HIST, W("Ironmaster's Mansion Hostel")],
  conf=None, th=[40.03182,-77.3091], thn='Park lot on Bendersville Lane by the mansion', brick='yes', bcol='red', hours='April 1 to end of October, 8 a.m. to 10 p.m. (hostel); by appointment the rest of the year',
  builder='Peter Ege', archw='DCNR park history and the Appalachian Trail Museum: Peter Ege built the mansion in 1829', apart='pine-grove-furnace-stack: the ironmaster\'s house and the furnace stack are separate buildings about 160 m apart'),

N('caledonia-furnace','Caledonia Furnace (Thaddeus Stevens iron works)','Greene Township','pac','industry','ruins',39.90643,-77.47788,'site','public','drive','','1837–1870; stack rebuilt 1927',
  'Thaddeus Stevens, the abolitionist congressman, built this charcoal iron works after finding better ore in Franklin County, and it went into blast in 1837. In June 1863, on the way to Gettysburg, Confederate cavalry under Jubal Early burned it; the state park quotes Early as saying Stevens was an enemy of the South and his property must be destroyed. Rebuilt with Stevens\'s money, it ran at reduced capacity until 1870 by the state park\'s history (Wikipedia says it was closed by 1902, when the land was sold to the state). The furnace foreman, William Hammett, was a conductor on the Underground Railroad. In 1927 the Pennsylvania Alpine Club rebuilt the stack as a smaller-scale monument to the works.',
  'The stack seen today is the Alpine Club\'s reduced-scale rebuilding of 1927, not the working furnace. Beside it is the iron works\' blacksmith shop, later a trolley station when the ground was a trolley park; the park says it has summer opening hours, with a guest blacksmith at times. The old mill race runs along the Ramble Trail, and charcoal hearths and roads survive in the woods.',
  'An abolitionist\'s furnace, burned by Confederates on the way to Gettysburg.',
  'Caledonia State Park (DCNR), at U.S. Route 30 and Route 233 near Fayetteville. The park is open every day of the year, sunrise to sunset; day use areas close at dusk (DCNR park page). The Thaddeus Stevens Blacksmith Shop has operating hours in summer only; those hours were not checked.',
  [CAL_HIST, CAL_PARK, W('Caledonia State Park')],
  conf='mixed', th=[39.90661,-77.47772], thn='Park lot on Pine Grove Road beside the furnace', brick='some', bcol='red', hours='Park every day, sunrise to sunset; blacksmith shop summer hours only',
  builder='Thaddeus Stevens', archw='DCNR park history: Stevens built a new charcoal iron works, in blast 1837; the Pennsylvania Alpine Club reconstructed the stack in 1927'),

N('cornwall-iron-furnace','Cornwall Iron Furnace','Cornwall','pac','industry','standing',40.27098,-76.40719,'exact','open','drive','','1742–1883',
  'Peter Grubb built a bloomery here in 1737 to test the ore of the Cornwall banks and replaced it in 1742 with a charcoal cold blast furnace about 30 feet high. His sons ran it in the Revolution and supplied Washington\'s army; Robert Coleman, who became Pennsylvania\'s first millionaire, owned most of it by 1798. A rebuilding in 1856 and 1857 enlarged the furnace and put in blowing tubs, a 20-horsepower steam engine and boilers heated by the furnace\'s waste gas (Wikipedia puts the steam engine at 1841). It shut down in 1883, and in 1932 Margaret Coleman Buckingham gave it to the state. The state calls it the only surviving intact charcoal cold blast furnace in the Western Hemisphere.',
  'The furnace stack inside its building, with the blowing engine, the wheel pit and the charging bridge, and round it the charcoal barn and other works buildings; the Coleman family\'s Buckingham Mansion stands next to the property. Inside is shown by guided tour (the Pennsylvania Historical and Museum Commission). A National Historic Landmark and an engineering landmark of the American Society of Mechanical Engineers.',
  'The only charcoal furnace in the Americas still whole on its own plantation.',
  'A state historic site run by the Pennsylvania Historical and Museum Commission, 94 Rexmont Road, Cornwall. Admission $8 adults, $7 seniors, $4 ages 3 to 11 (PHMC page). Tours Friday and Saturday at 9:30, 11, 12:30 and 2, Sunday at 12:30 and 2:30.',
  [['Cornwall Iron Furnace (PHMC)','https://www.pa.gov/agencies/phmc/historic-sites-and-museums/industrial-heritage-trail/cornwall-iron-furnace'], ['#106 Cornwall Iron Furnace (ASME)','https://www.asme.org/About-ASME/Engineering-History/Landmarks/106-Cornwall-Iron-Furnace'], W('Cornwall Iron Furnace')],
  conf='mixed', th=None, thn=None, brick='some', bcol='red', hours='Friday and Saturday 9 a.m. to 4 p.m., Sunday noon to 4 p.m.; guided tours',
  fireb='Wikipedia: Grubb\'s furnace was built as a tall chimney-like structure lined with refractory brick',
  builder='Peter Grubb', archw='Wikipedia and ASME: established and erected by Peter Grubb in 1742'),

N('centre-furnace-state-college','Centre Furnace stack and ironmaster\'s mansion','State College','pac','industry','ruins',40.80524,-77.84347,'exact','open','drive','','1791–1858',
  'John Patton and Samuel Miles, both Revolutionary War officers, built Centre Furnace in 1791 and it went into blast the next year, the first charcoal iron furnace in what became Centre County, which takes its name from it. It stood idle from 1809, was restarted in 1826, and was bought in 1828 by a partnership that included James Irvin, who built the stack that still stands. Irvin and his brother-in-law Moses Thompson, ironmaster from 1842, offered 200 acres of furnace land in 1855 for the Farmers\' High School, which became Penn State. The furnace shut in 1858; Thompson\'s family lived in the mansion until 1891. A bypass ramp planned in the late 1960s would have razed both; local protest had the plans redrawn.',
  'The remains of the stone stack on East College Avenue, and across Porter Road the ironmaster\'s mansion, restored and furnished for the Thompson years, with gardens, interpretive signs and a path to the stack. The Centre County Historical Society has its headquarters in the mansion and looks after the stack.',
  'The furnace that gave its land to found Penn State.',
  'Owned by the Centre County Historical Society. Grounds open daily dawn to dusk; mansion tours Sunday, Wednesday and Friday 1 to 4 p.m., free, about an hour, walk-ins welcome (society visit page; it was closed for a holiday event until December 11 when this was written).',
  [['Visit (Centre County Historical Society)','https://centrehistory.org/visit-us/visit/'], ['Centre Furnace (Centre County Encyclopedia of History and Culture)','https://centrehistory.org/article/centre-furnace/'], W('Centre Furnace'), W('Centre Furnace Mansion House')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='Grounds daily dawn to dusk; mansion tours Sunday, Wednesday and Friday 1 to 4 p.m., free',
  builder='John Patton; Samuel Miles', archw='Centre County Encyclopedia: Col. John Patton and Gen. Samuel Miles built the furnace in 1791; James Irvin built the present stack after 1828'),

N('eliza-furnace-vintondale','Eliza Furnace','Vintondale','paw','industry','ruins',40.48427,-78.92211,'exact','public','walk','','1846–1849',
  'David Ritter and George Rodgers built this furnace in 1845 and 1846 of stone laid without mortar (SAH Archipedia). It was a hot blast furnace: a nest of cast-iron pipes on its top heated the air blown into it, and that heat exchanger is still in place, one of few left in the United States. At its peak it employed 90 men and boys and 45 mules and made 1,080 tons of pig iron a year, but it never paid and shut in 1849. The village round it had a casting shed, wheel and bellows sheds, an office, a store, a blacksmith shop and 21 log cabins (Indiana County Parks leaflet).',
  'The stone stack beside Blacklick Creek, with the hot blast pipes on its top. The Cambria County Historical Society keeps it in repair (SAH Archipedia).',
  'A furnace that still wears its hot blast pipes, on a rail trail.',
  'In Vintondale\'s community park, beside the Ghost Town Trail, a rail trail run by Indiana and Cambria counties and open all year to walking, cycling and cross-country skiing (Wikipedia). Trail hours and parking not checked.',
  [['Eliza Furnace (SAH Archipedia)','https://sah-archipedia.org/node/17252'], ICP_LEAF, NR('91001138','Eliza Furnace'), W('Ghost Town Trail')],
  conf=None, th=[40.48505,-78.924], thn='Ghost Town Trail, Rexis trailhead on Rexis Road', brick='no', bcol='none',
  builder='David Ritter; George Rodgers', archw='SAH Archipedia: built in 1845-1846 by David Ritter and George Rodgers'),

N('buena-vista-furnace-indiana','Buena Vista Furnace','Brush Valley Township','paw','industry','ruins',40.4807,-79.0465,'site','public','walk','','1847–1856',
  'Henry McClelland, Elias McClelland and Stephen Johnston bought the land in April 1847 and built a 30-foot cold blast charcoal furnace, named for the Mexican War battle of that February. It began work in 1848 with about 61 men and boys and 30 mules, but the sheriff sold it in 1850 to Dr. Alexander Johnston; it made 560 tons of iron in 1854 and closed in 1856. In the 1930s Henry Ford was rumoured to want it for Greenfield Village; a park association formed to keep it, and the Historical and Genealogical Society of Indiana County bought it in 1957.',
  'The stone furnace stack in the woods by Blacklick Creek, about half a mile downstream of the Route 56 bridge. Nothing else of the furnace village (store, houses, log cabins, sawmill) was said to survive in the sources read.',
  'The furnace Henry Ford wanted to take to Michigan.',
  'Owned by the Historical and Genealogical Society of Indiana County and leased to Indiana County Parks and Trails. Reached on the Ghost Town Trail between the Heshbon and Dilltown access areas: the parks leaflet gives 3 miles east of the Heshbon access on Route 259. Trail hours not checked.',
  [['Buena Vista Furnace (Historical and Genealogical Society of Indiana County)','https://www.hgsic.org/buena-vista-furnace'], ICP_LEAF, ['Buena Vista Furnace (Waymarking)','https://www.waymarking.com/waymarks/WMF7GH_Buena_Vista_Furnace_Indiana_County_Pennsylvania']],
  conf=None, th=None, thn=None, brick='no', bcol='none',
  builder='Henry T. McClelland; Elias B. McClelland; Stephen A. Johnston', archw='Historical and Genealogical Society of Indiana County: the three partners erected the furnace from 1847'),

N('laurel-hill-furnace','Laurel Hill Furnace','New Florence','paw','industry','ruins',40.36667,-79.05889,'site','view','drive','','1845–c.1860',
  'A charcoal iron furnace of cut stone with four arches at its base, built in 1845 and in blast until somewhere between 1855 and 1860 (Wikipedia). Besides pig iron it cast pots, pans, kettles, bells, weather vanes, stoves and horseshoes, and it was one of nine furnaces in the Ligonier Valley. It was given to the Western Pennsylvania Conservancy in 1973; the Ligonier Valley Historical Society now looks after it and has had a new concrete top put on the stack and sealed against water.',
  'A square stone stack with four arches, one of the best preserved of the old Pennsylvania furnaces by the historical society\'s account; the inner chimney is said to be in good shape and the outer stone worn.',
  'A furnace on the way into the game lands, kept up by volunteers.',
  'Kept by the Ligonier Valley Historical Society. The Tribune-Review gives the way: Route 711 north to New Florence, right on Furnace Lane, then the second road on the right, which leads into State Game Lands 42 and crosses Baldwin Run; the furnace is on the left, about a mile from New Florence. Who owns the ground under the stack now and any hours were not checked, so it is given here as a place to see from the way in; the game lands lot on Furnace Lane is about 700 m to the south-east.',
  [W('Laurel Hill Furnace'), ['Preservation efforts continue for Laurel Hill iron furnace (Tribune-Review)','https://archive.triblive.com/news/preservation-efforts-continue-for-laurel-hill-iron-furnace'], NR('75001679','Laurel Hill Furnace')],
  conf=None, th=[40.36094,-79.05447], thn='Game lands lot on Furnace Lane', brick='no', bcol='none'),

N('rockland-furnace-venango','Rockland Furnace','Rockland Township','paw','industry','ruins',41.23571,-79.7475,'site','view','drive','','1832',
  'A stone charcoal furnace about 25 feet tall built in 1832, with an 11-foot casting arch and a 9-foot tuyere arch; the wheel pit and mill race survive beside it (Wikipedia, from the National Register listing of 1991).',
  'The stack, the wheel pit and the race, near Freedom Falls and Rockland Station Road, half a mile from the Rockland Tunnel on the Allegheny River Trail. A visitor\'s blog of 2016 found one arch open and the stack not stable looking: keep clear of it.',
  '',
  'Who owns the ground was not checked: see it from Rockland Station Road. The Allegheny River Trail and the Rockland Tunnel are close by.',
  [W('Rockland Furnace'), NR('91001139','Rockland Furnace'), ['Freedom Falls, Rockland Furnace, and Rockland Tunnel (Interesting Pennsylvania)','https://www.interestingpennsylvania.com/2016/03/freedom-falls-rockland-furnace-and.html']],
  conf=None, th=[41.23695,-79.74794], thn='Freedom Falls parking on Rockland Station Road', brick='no', bcol='none'),

N('buchanan-furnace-clarion','Buchanan Furnace','Licking Township','paw','industry','ruins',41.13259,-79.55811,'site','view','drive','','1844–1858',
  'A cold blast charcoal furnace built in 1844 and named for James Buchanan, 30 to 33 feet across at the base and 33 feet tall. It could make 1,200 tons of iron a year and was abandoned in 1858 for want of timber to burn. It was one of thirty-one iron furnaces built in Clarion County, most of them between 1840 and 1850, which supplied the region and the rolling mills of Pittsburgh (Wikipedia; state historical marker).',
  'A well preserved stone stack a short way northwest of the state marker on Route 58 (the marker\'s words). Clarion County\'s tourism office lists it as a place to see.',
  '',
  'Who owns the ground was not checked: see it from the road. The state historical marker stands on Route 58 near Callensburg.',
  [W('Buchanan Furnace'), ['Buchanan Furnace state marker (HMdb)','https://www.hmdb.org/m.asp?m=60100'], ['Buchanan Furnace (Discover Clarion County)','https://discoverclarioncounty.com/listing/buchanan-furnace/'], NR('91001129','Buchanan Furnace')],
  conf=None, th=None, thn=None, brick='no', bcol='none'),

N('farrandsville-iron-furnace','Farrandsville Iron Furnace','Farrandsville','pac','industry','ruins',41.17472,-77.51444,'site','view','drive','','1836–1838',
  'Boston investors paid for this furnace in 1836 at the head of the West Branch Canal; finished in 1837, it was 43 feet square and 54 feet high, one of the largest in the country, and an early attempt to smelt with coke from local bituminous coal, using hot blast that was new then. It made fifty tons of iron a week, but the ore came from more than 100 miles away by canal and the Panic of 1837 closed it in 1838 (Wikipedia). John P. Salmon was the master mason; Wikipedia says John Thomas likely supervised the building, a Michigan Tech archive note names Edward Thomas of Wales as designer. A brick furnace was later built on the same property.',
  'The great stone stack at the northern end of Farrandsville Road. Harbison-Walker Refractories gave it to the Clinton County Historical Society in 1951.',
  'A giant of 1837 that tried to make iron with coke a generation too early.',
  'Owned by the Clinton County Historical Society. Whether visitors may walk up to it, and parking, were not checked: see it from Farrandsville Road.',
  [W('Farrandsville Iron Furnace'), W('Farrandsville, Pennsylvania'), ['Farrandsville Furnace (Industrial Archaeology Image Archive, Michigan Tech)','https://indarch.mtu.edu/node/156'], NR('91001137','Farrandsville Iron Furnace')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none',
  arch='Edward Thomas', builder='John P. Salmon', archw='The Michigan Tech industrial archaeology archive names Edward Thomas of Wales as designer; Wikipedia names John P. Salmon as master mason'),

N('allegheny-furnace-altoona','Allegheny Furnace','Altoona','pac','industry','ruins',40.49222,-78.40722,'exact','view','drive','','1811–1870s',
  'Built in 1811, out of blast from 1817 and started again in 1835; Elias Baker and his cousin Roland Diller bought it in 1836, and it was altered in 1847 and 1852. It burned charcoal until it was turned over to coke in the 1860s and closed for good in the 1870s (Wikipedia). The furnace company store still stands nearby as the Woman\'s Club of Altoona.',
  'What is left of the furnace stands directly behind the old company store, now the Woman\'s Club of Altoona, a few blocks from the Baker Mansion (PA Bucket List, which shows a photograph of the remains). The exact spot was not settled from the aerial.',
  '',
  'In a city neighbourhood; the remains are behind a club building whose grounds were not checked: see them from the street.',
  [W('Allegheny Furnace'), NR('91001131','Allegheny Furnace'), ['Exploring the Baker Mansion in Altoona (PA Bucket List)','https://pabucketlist.com/exploring-the-baker-mansion-in-altoona-pa/']],
  conf=None, th=None, thn=None, brick='?'),

N('baker-mansion-altoona','Baker Mansion (Allegheny Furnace ironmaster\'s house)','Altoona','pac','landmark','standing',40.49009,-78.40852,'exact','open','drive','','1845–1849',
  'Elias Baker, ironmaster of Allegheny Furnace, hired the Baltimore architect Robert Cary Long Jr. in 1844 to design a house; work began in 1845 and, after many delays, finished in 1849 at about $15,000, which with falling iron prices brought Baker near ruin. It is a three-storey Greek Revival house of dressed stone with six fluted Ionic columns across a five-bay front. The Blair County Historical Society leased it in 1922 as a museum and bought it in 1941.',
  'The house is shown by guided tour, beginning in the gift shop in the old carriage house; the original basement kitchen is part of the tour (PA Bucket List). The Allegheny Furnace remains are a few blocks away.',
  'An ironmaster\'s temple that nearly bankrupted him.',
  'Blair County Historical Society, 3419 Oak Lane, Altoona. Public tours Friday to Sunday, 11 a.m. to 4 p.m. (society home page); a 2020s visitor page gives May to December and $10 adults, not checked against the society.',
  [W('Baker Mansion'), ['Blair County Historical Society','https://www.blairhistory.org/'], ['Exploring the Baker Mansion in Altoona (PA Bucket List)','https://pabucketlist.com/exploring-the-baker-mansion-in-altoona-pa/']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='Friday to Sunday 11 a.m. to 4 p.m., guided tours',
  arch='Robert Cary Long Jr.', archw='Wikipedia: Elias Baker contracted with Baltimore architect Robert Cary Long, Jr. in 1844 to design the house'),

N('joanna-furnace-berks','Joanna Furnace','Robeson Township','pae','industry','ruins',40.19111,-75.88944,'site','open','drive','','1792–1898',
  'Samuel Potts and Thomas Rutter III opened this charcoal furnace on Hay Creek in 1792 and named it for Potts\'s wife, Joanna. Round it grew tenant houses, barns, an ironmaster\'s mansion and in time more than 4,000 acres. It was upgraded in 1889 and blown out after its owner L. Heber Smith died in 1898 (Wikipedia). Bethlehem Steel gave the remaining site to the Hay Creek Valley Historical Association in 1979, and the association has owned it outright since 2019.',
  'The furnace stack, its top capped with concrete, with the bosh (the fire-brick-lined lower part) stabilized with a state grant, the blowing engine house, the charcoal barn under a new slate roof, a tenant house with an open-hearth fireplace, the blacksmith shop, and the stone shell of the ironmaster\'s mansion (State Historic Preservation Office blog, 2023).',
  'A whole furnace village kept by volunteers for fifty years.',
  'Owned by the Hay Creek Valley Historical Association. Its site says the grounds may be visited dawn to dusk all year on a self-guided tour; the buildings open only during events (the Hay Creek Festival in September, the Apple Festival in October, Christmas at Joanna in December). Parking not checked.',
  [W('Joanna Furnace Complex'), ['Hay Creek Valley Historical Association','https://www.haycreek.org/'], ['Celebrating Hay Creek Valley Historical Association (PA State Historic Preservation Office)','https://pahistoricpreservation.com/celebrating-hay-creek-valley-historical-association/'], NR('80003426','Joanna Furnace Complex')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='Grounds dawn to dusk all year; buildings open only during events',
  fireb='PA State Historic Preservation Office blog: the bosh, the firebrick lining of the lower funnel-shaped section of the blast furnace',
  builder='Samuel Potts; Thomas Rutter III', archw='Wikipedia: founded by Samuel Potts and Thomas Rutter III'),
]

PIN_NOTES={
 'pine-grove-furnace-stack':'Moved about 40 m onto the square stone stack seen on the state\'s leaf-off aerial of 2021-23, beside OpenStreetMap\'s point for the iron furnace.',
 'ironmasters-mansion-pine-grove':"The OpenStreetMap building of the Ironmaster's Mansion; the state's leaf-off aerial of 2021-23 shows the pin on the house.",
 'caledonia-furnace':'The OpenStreetMap point for the Caledonia Furnace monument, which falls on the crossing of Routes 30 and 233; the stack is close by but was not picked out on the aerial, so the pin marks the site.',
 'cornwall-iron-furnace':'The OpenStreetMap point of the Cornwall Iron Furnace museum; the aerial shows the pin on the furnace building.',
 'centre-furnace-state-college':'The OpenStreetMap point of the Centre Furnace ruin on East College Avenue; the aerial shows a small structure at the pin beside the road.',
 'eliza-furnace-vintondale':'The OpenStreetMap point of the Eliza Furnace ruin; the aerial shows the stack in a mown clearing at the pin.',
 'buena-vista-furnace-indiana':"The Waymarking coordinate for the furnace (the address finder's point is within 60 m); the aerial shows a structure in a clearing at the pin, above Blacklick Creek.",
 'laurel-hill-furnace':"The coordinate of Wikipedia's article, from the National Register listing; the pin falls in woods by a stream and the stack was not picked out on the aerial, so the pin marks the site.",
 'rockland-furnace-venango':'The OpenStreetMap point of the Rockland Furnace ruin; under the trees the stack was not picked out on the aerial or the bare-ground LiDAR, so the pin marks the site.',
 'buchanan-furnace-clarion':'The OpenStreetMap point of the Buchanan Furnace ruin, above the Clarion River; under the trees the stack was not picked out on the aerial, so the pin marks the site.',
 'farrandsville-iron-furnace':"The coordinate of Wikipedia's article, from the National Register listing; on the aerial a dark square structure a few metres south of the pin, among houses, may be the stack, but it was not settled.",
 'allegheny-furnace-altoona':"On a small square roofed structure in a wooded hollow between houses, about eight meters across, seen on the satellite picture with the leaves down (looked at December 27, 2026). The National Register's own point falls on it.",
 'baker-mansion-altoona':'The OpenStreetMap point of the Baker Mansion museum; the aerial shows the pin on the house.',
 'joanna-furnace-berks':"The coordinate of Wikipedia's article, from the National Register listing; it falls in woods about 100 m north-west of the group of furnace buildings seen on the aerial, and the stack was not picked out, so the pin marks the site.",
}
