# December 7, 2026: a "leads" session (PROMPTS.md job 3) from the queue. Four leads that stood up: a bridge and a Yale
# society hall named in videos (the videos are tips, nothing here rests on them), a steamboat-era hotel and a mill district
# from earlier sessions' lists. Sources read: Wikipedia, the National Register record and forms, Walnut Hills Stories,
# GPSmyCity, Hotel-Scoop (2017), Explore Cabarrus and WBTV (2026). Pins are OpenStreetMap or ArcGIS address points,
# each looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_sdnf','label':'Leads settled: a Melan arch, a Yale hall, a bayou hotel, a Piedmont mill','added':'2026-12-07 01:49'}

PLACES=[
N('melan-arch-bridge-eden-park','Melan Arch Bridge, Eden Park','Cincinnati','oh','landmark','standing',39.11714,-84.48919,'exact','public','walk','','1894',
  'In 1894 the Cincinnati park board had relief workers cut a trench through the hill between Cliff Drive and the water tower in Eden Park, and hired the Melan Arch company to bridge it. The Melan system, a concrete arch with steel beams set inside it, was new from Europe; Walnut Hills Stories calls this the first such bridge in Ohio, with a central span of 70 feet, long for its day. GPSmyCity gives 1894 for the bridge and says it was rehabilitated in 2006, with the arch, spandrel walls and abutments kept.',
  'A closed-spandrel concrete arch, filled above the arch so that it looks like a stone bridge, carrying the park road from the Twin Lakes towards the Eden Park Overlook. GPSmyCity says it once carried stone eagles saved from the Chamber of Commerce building that burned in 1911; whether they are still there was not checked.',
  '',
  'In Eden Park, a city park run by Cincinnati Parks; the road over the bridge is open to walkers and cars. Mapped park parking on Lake Drive, about 200 m east. City park rules close the parks from 10 p.m. to 6 a.m. (as read for the Atlas\'s other Eden Park places).',
  [['Walnut Hills Stories: Eden Park circumferential route','https://walnuthillsstories.org/stories/eden-park-circumferential-route/'],
   ['GPSmyCity: Melan Arch Bridge','https://www.gpsmycity.com/attractions/melan-arch-bridge-40471.html'],W('Eden Park (Cincinnati)')],
  th=[39.11740,-84.48693],thn='Eden Park parking, Lake Drive',brick='no',bcol='none',hours='Park open 6 a.m. to 10 p.m.'),

N('old-castillo-hotel-st-martinville','Old Castillo Hotel','St. Martinville','la','hotel','standing',30.12160,-91.82784,'exact','view','walk','','about 1835–1840',
  'A two-and-a-half-storey building with brick bearing walls on the west bank of Bayou Teche, built between about 1835 and 1840 by Jean Pierre Vasseur, a merchant, who opened a ballroom in it in 1840. The Register form calls it the only surviving hotel of the kind that served the steamboat trade on the Teche; it was a hotel, restaurant and tavern and the setting for the town\'s balls, and took its name from Delia Greig Castillo, a steamboat captain\'s widow, who ran it in the later 1800s. In 1979 the Sisters of Mercy owned it as Mercy High School; Hotel-Scoop described it in 2017 as the Old Castillo Bed and Breakfast.',
  'The Register form (1979) lists what had changed by then: the front gallery and its balcony removed, the French doors of the front replaced by sash windows, chimneys and mantels gone and a rear wing added, with the form, bay pattern, three Federal dormers and roofline frieze surviving. A photograph on Wikimedia Commons shows red brick walls under a white two-storey front gallery and three dormers, so the gallery has been put back; other restoration was not checked. It faces Evangeline Boulevard near the Evangeline Oak, with the bayou behind. Interior not checked.',
  '',
  'Privately owned. Seen from Evangeline Boulevard (formerly Port Street). Whether it still takes guests was not checked: no page of the inn itself was found.',
  [['National Register record: Old Castillo Hotel','https://npgallery.nps.gov/AssetDetail/NRIS/79003122'],
   ['National Register form: Old Castillo Hotel','https://npgallery.nps.gov/GetAsset/5068f37c-69c5-4741-92fe-07c365495851'],
   ['Hotel-Scoop (2017): The Old Castillo B&B','https://www.hotel-scoop.com/the-old-castillo-bb-history-lesson-st-martinsville-la/']],
  conf='mixed',brick='yes',bcol='red',builder='Jean Pierre Vasseur',archw='National Register form and record: built by Jean Pierre Vasseur, a local merchant',
  apart='st-martin-de-tours-st-martinville: the church is across the square, about 160 m away'),

N('rosenfeld-hall-st-elmo-yale','Rosenfeld Hall (second St. Elmo Hall), Yale','New Haven','ctsw','civic','standing',41.31108,-72.92336,'site','view','walk','','1912',
  'Built in 1912 at 109 Grove Street as the second hall of the St. Elmo society, then a Sheffield Scientific School chapter of Delta Phi, next door to its first house of 1895 at 111 Grove Street. Kenneth MacKenzie Murchison designed it in an Elizabethan style; it cost $130,000. Yale leased the building from 1945 and bought it in 1962, renamed it Rosenfeld Hall, and in 1985 ended the society\'s lease. Wikipedia says it is used as a residential annex and for classrooms.',
  'A three-storey Elizabethan-style hall of red brick with a pale stone entrance tower, round a front lawn at the corner of Grove and Temple Streets (photographs on Wikimedia Commons). Interior not checked.',
  '',
  'Owned by Yale University; seen from Grove Street. Street parking in New Haven was not checked.',
  [W('St. Elmo Society')],
  brick='yes',bcol='red',arch='Kenneth MacKenzie Murchison',archw='Wikipedia, St. Elmo Society: the 1912 hall was designed by architect Kenneth MacKenzie Murchison'),

N('bost-mill-historic-district','Bost Mill Historic District','Georgeville','nc','industry','standing',35.32155,-80.49810,'area','open','drive','','about 1811–1912',
  'A farm and mill community on a ridge above the Rocky River in southeastern Cabarrus County, run by the Bost family for four generations. The Register form (1986) lists the Bost roller mill of 1912, a three-storey weatherboarded mill that E. T. Bost built on the ridge and ran by steam after the first mill by the river washed away in the 1912 flood; the John Bost House, built about 1811 and enlarged later; a tenant house; St. Paul\'s Methodist Church; and the Bost cotton gin across the highway. Explore Cabarrus now calls it Bost Grist Mill and Farms and says the restored mill welcomes visitors for tours and events.',
  'The form says the mill kept most of its machinery in 1986: three grind stones, chutes, belts, a grain elevator, a storage bin, a flour hopper and a scale. The buildings stand on both sides of Highway 200; the remains of the older mill by the river are in the district too. Interior and what is shown on a visit not checked.',
  '',
  'Privately owned (the Register form). The buildings line NC 200 and can be seen from the road. Explore Cabarrus (the county visitors bureau) gives 4701 Highway 200, Concord, and says the mill opens for special tours and events listed on its calendar; no page of the mill\'s own was found, so the days were not checked.',
  [['National Register record: Bost Mill Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/86000076'],
   ['National Register form (North Carolina copy)','https://files.nc.gov/ncdcr/nr/CA0838.pdf'],
   ['Explore Cabarrus: Bost Grist Mill and Farms','https://www.explorecabarrus.com/businesses/bost-grist-mill/'],
   W('Bost Mill Historic District')],
  brick='?',hours='?'),
]

PIN_NOTES={
'melan-arch-bridge-eden-park':'OpenStreetMap maps the bridge itself; the pin is on its deck.',
'old-castillo-hotel-st-martinville':'ArcGIS address point for 220 Evangeline Boulevard, 30 m from the Register point.',
'rosenfeld-hall-st-elmo-yale':'ArcGIS address point for 109 Grove Street; on the aerial it falls at the street edge of the block by the corner, and which roof is the hall could not be told, so the pin marks the site; Wikimedia Commons places the hall at the corner of Temple and Grove Streets, about 40 m west.',
'bost-mill-historic-district':'The address point for 4701 Highway 200 (the address Explore Cabarrus gives) fell on a house in its yard; the pin was moved about 100 m south onto NC 200 in front of it. Which building is the mill could not be told on the aerial, so the pin marks the area; the district lies on both sides of the road.',
}
