# December 4, 2026: a leads session (tools/leadq.py next 12): five places from leads that stood up, in North Dakota,
# New York, Texas, Massachusetts and South Carolina. Facts come from sources opened in this session: the State Historical
# Society of North Dakota's pages and its markers on HMdb, Scenic Hudson, Hudson Valley One and the New York State Parks page,
# D Magazine, Wikipedia read as raw text, the Texas Historical Commission's marker on HMdb and the cathedral's own pages,
# Clio, and the South Carolina marker on HMdb with the Park Service's Register record. Red brick '?' where no source said.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_edhr','label':'Leads finished: Cooperstown ND, Sam\'s Point, Dallas, Lowell and Cross Keys SC','added':'2026-12-04 05:52'}
PLACES=[
N('november-33-launch-facility','November-33 Launch Facility (Ronald Reagan Minuteman Missile Site)','Cooperstown','nd','fort','standing',47.43992,-98.06598,'site','public','drive','','1966–1997',
  'One of the unstaffed Minuteman launch sites of the 321st Strategic Missile Wing from Grand Forks Air Force Base. Markers at the site say it held a nuclear missile from 1966 to 1997. After the wing was stood down its silos were imploded; November-33 was kept with the Oscar-Zero control centre, which watched over it from about 20 miles away, as the state historic site. Its silo has been filled with gravel and sealed.',
  'The topside as it was when the site was in service, says the State Historical Society of North Dakota: the great launch closure door shut over the silo, the security fence, the electronic security system and the ventilation works that served the underground equipment rooms. Interpretive signs on the missile, its transport, maintenance and security.',
  'The lid of a nuclear missile silo, two miles out of Cooperstown.',
  accn='Part of a state historic site owned and run by the State Historical Society of North Dakota, two miles east of Cooperstown on Highway 200, reached by a gravel road. Its page says self-guided topside visits are offered here; the hours it gives are for the guided tours at Oscar-Zero, four miles north of town, and were not found for this site (not checked). No toilets and no room to turn a large vehicle: it must back out down the access road.',
  links=[L('State Historical Society of North Dakota: Ronald Reagan Minuteman Missile State Historic Site','https://www.history.nd.gov/historicsites/minutemanmissile/'),L('State Historical Society of North Dakota: questions and answers','https://www.history.nd.gov/historicsites/minutemanmissile/faq.html'),L('HMdb: Launch Facility Security','https://www.hmdb.org/m.asp?m=169341'),W('Ronald Reagan Minuteman Missile State Historic Site')],
  brick='?',apart='oscar-zero-missile-alert-facility: the launch facility two miles east of Cooperstown; Oscar-Zero is the control centre four miles north of it'),
N('sams-point-berry-picker-shacks','Berry pickers\' shacks, Sam\'s Point','Cragsmoor','midh','town','ruins',41.6752,-74.36015,'area','public','hike','','until about 1940',
  'From about the Civil War until just before the Second World War, pickers came up the Shawangunk Ridge every summer for the blueberries and huckleberries, whole families of them, from the towns below and from New York City. They lived as squatters in tarpaper shacks and tents beside the berry fields, and the fruit went by train to the city. Some of their camps were on top of Sam\'s Point.',
  'A small wooden cabin stands among the trees near the Loop Road (a 2018 photograph on Wikimedia Commons). Remains of pickers\' shacks beside the loop past Lake Maratanza, according to Hudson Valley One and Scenic Hudson; the visitor centre has picking tools and recordings of old pickers. What is left of each shack was not checked; the aerial shows only scrub and the road.',
  'Where the huckleberry pickers lived each summer.',
  accn='Minnewaska State Park Preserve, Sam\'s Point Area (New York State Parks), 2.8 miles off Route 52 in Cragsmoor. Vehicle fee $10; parking reservations needed on weekends and holidays from April 15 to November 15; dogs on a 6-foot leash. Park at the visitor centre lot and walk the Loop Road. Hours from the park\'s page.',
  links=[L('Scenic Hudson: Huckleberry picking, an old summer tradition in the Shawangunks','https://www.scenichudson.org/?p=19755'),L('Hudson Valley One: Exploring Sam\'s Point (2018)','https://hudsonvalleyone.com/2018/09/11/exploring-sams-point'),L('New York State Parks: Sam\'s Point Area','https://parks.ny.gov/visit/state-parks/minnewaska-state-park-preserve-sams-point-area')],
  th=[41.66989,-74.36175],thn='Sam\'s Point visitor centre lot',brick='no',bcol='none',
  hours='Open all year from 9 a.m.; closing time changes with the season'),
N('st-matthews-cathedral-dallas','St. Matthew\'s Cathedral (St. Mary\'s College chapel)','Dallas','tx','worship','standing',32.80823,-96.77221,'site','open','walk','','1907 or 1908; enlarged 1929',
  'The chapel of St. Mary\'s College, a school for women that the Episcopal bishop Alexander Garrett began building on College Hill in East Dallas in 1886 and opened three years later. The college closed in the summer of 1930 and its main building was pulled down in 1948. The chapel lives on: in 1929 the congregation of St. Matthew\'s left its downtown church for it, took on the college\'s debts and enlarged it, and it is the cathedral of the Episcopal Diocese of Dallas. Wikipedia dates the chapel to 1907; D Magazine says 1908.',
  'A Gothic Revival chapel in the shape of a Latin cross, its proportions changed by the 1929 enlargement. The college\'s Nativity window still stands at the centre, with windows of women\'s patron saints beside it; other windows came from the earlier cathedrals, and some show cowboys, Native Americans and a stagecoach. Cornerstones and plaques from those buildings are set round the close, and a Tiffany window from the old cathedral is in the foyer of the Great Hall. A Texas Historical Commission marker of 1976 stands at the site.',
  'The chapel of Dallas\'s first college for women.',
  accn='At 5100 Ross Avenue, at Henderson Avenue; an active Episcopal cathedral. Service times from the cathedral\'s own page; the office is open Monday to Friday 9 a.m. to 1 p.m. (214-823-8134).',
  links=[W('Cathedral Church of Saint Matthew (Dallas)'),L('D Magazine: Dallas\'s first women\'s university (2024)','https://www.dmagazine.com/publications/d-ceo/2024/june-july/dallas-first-womens-university/'),L('St. Matthew\'s Cathedral: our history','https://episcopalcathedral.org/our-history'),L('HMdb: Texas Historical Commission marker','https://www.hmdb.org/m.asp?m=151391')],
  conf='mixed',brick='?',hours='Sunday services 9 a.m. and 11:15 a.m.'),
N('southwick-hall-lowell-textile-school','Southwick Hall (Lowell Textile School)','Lowell','nshore','civic','standing',42.65323,-71.32548,'site','view','walk','','1903',
  'The Lowell Textile School opened in 1897 in three rented rooms on Middle Street, to train people for the textile trade at home rather than abroad. In 1903 it moved into Southwick Hall, built with more than $150,000 given by Frederick Fanning Ayer, and stayed there for over seventy years as it grew into Lowell Technological Institute. That became part of Lowell University and, in 1991, UMass Lowell; the old Tech campus is its North Campus.',
  'Yellow brick with pale trim and a row of round arches on University Avenue, from photographs on Wikimedia Commons. The 1903 hall still stands and is part of the university\'s Francis College of Engineering (Clio). Seen from University Avenue; the inside is a working university building and was not checked.',
  'Where Lowell trained its mill managers.',
  accn='UMass Lowell North Campus, 11 University Avenue in Pawtucketville; a working university building, seen from the street. Parking on campus is the university\'s (not checked).',
  links=[L('Clio: Lowell Textile School','https://theclio.com/tour/1100/9/reverse'),W('Lowell Technological Institute')],
  brick='no',bcol='buff'),
N('padgetts-creek-baptist-church','Padgett\'s Creek Baptist Church','Cross Keys','sc','worship','standing',34.62467,-81.74475,'exact','view','drive','','1844–1848; portico 1958',
  'A congregation founded on the Tyger River in 1784, renamed for Padgett\'s Creek by about 1800. Its first church was a log building about a mile south, its second a frame one of about 1810. This one, the third, was built from 1844 and finished in 1848; the marker calls it "elegant and commodious" in the words of an early church historian. A portico and steeple were added in 1958. It was listed on the National Register in 1971.',
  'A plain two-storey frame meeting house, white and clapboarded, on low brick supports, with the 1958 portico on Doric columns and a low steeple. Photographs on HMdb show the gallery with its balustrade, the pulpit and the old pews inside. A large cemetery lies beside it. The marker of 2004 stands on the church ground.',
  'An 1840s meeting house still in use in the Carolina upcountry.',
  accn='At 843 Old Buncombe Road, near Bombing Range Road, Cross Keys, Union County; an active Baptist church. Seen from the road; service times were not checked.',
  links=[W('Padgett\'s Creek Baptist Church'),L('HMdb: Padgett\'s Creek Baptist Church marker','https://www.hmdb.org/m.asp?m=13428'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/71000810')],
  brick='?'),
]
PIN_NOTES={
 'november-33-launch-facility':'HMdb position of the Launch Facility Security marker, one of seven at the site; on the satellite picture it falls on the fenced gravel pad at the end of a track off the highway.',
 'sams-point-berry-picker-shacks':'OpenStreetMap maps a "Berrypicker Shack" ruin here on the Loop Road; the leaf-off aerial shows the road through scrub and no shack, so the pin is an area pin.',
 'st-matthews-cathedral-dallas':'Wikipedia\'s coordinate fell on the tall apartment block beside the close, so the pin is OpenStreetMap\'s religious-ground point for the cathedral, 40 m east, within 30 m of the address point for 5100 Ross Avenue. On the aerial it is in the low, tree-shaded block of church buildings between the taller blocks; which roof is the chapel was not picked out.',
 'southwick-hall-lowell-textile-school':'OpenStreetMap\'s point for Southwick Hall, 11 University Avenue; checked on the aerial.',
 'padgetts-creek-baptist-church':'Wikipedia\'s coordinate fell in the cemetery; moved 51 m onto the white church with a steeple and a front portico beside the parking lot, south-east of the graves, seen on the satellite picture.',
}
