# December 4, 2026: a leads session (tools/leadq.py next 12), six leads that stood up as places, in six states.
# Facts come from sources opened in this session: the GSA's 2024 prospectus for the Paducah courthouse, the 1974 Register form
# for Louisville's West Main Street district with an OnMilwaukee article and the Filson Historical Society's exhibit page,
# Historic Montana and KTVQ for the Fratt school, the Derby (Vermont) town page, Clio and HMdb for Derby Academy,
# the Park Service's Register record for the Oneida Lake church, Wikipedia and the Denali park's own visiting page.
# Red brick from the sources' words about what each is built of; '?' where none said.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_bakd','label':'Leads finished: Paducah, Louisville, Billings, Derby VT, Oneida Lake NY and Denali','added':'2026-12-04 03:00'}
PLACES=[
N('federal-courthouse-paducah','Federal Building and U.S. Courthouse','Paducah','ky','civic','standing',37.08619,-88.59970,'exact','view','walk','','1938',
  'The federal courthouse of Paducah, built in 1938 in the Georgian Revival style to a design by Harry B. Carter. It replaced an 1883 post office and courthouse, which was enlarged in 1911 and razed in the 1930s. It still houses the federal courts for the Western District of Kentucky and other federal offices, and it counts in the Paducah Downtown Historic District, listed in 1985. In 2023 the General Services Administration proposed a full repair, with a seismic retrofit, for which the building is to be emptied during the work.',
  'A three-storey red brick building on Broadway, with stone trim and a stone door surround, and a basement below. Carol M. Highsmith\'s photographs for the Library of Congress show murals of Paducah\'s history in the lobby and courtroom.',
  'A 1938 Georgian Revival courthouse on Broadway.',
  accn='At 501 Broadway, owned by the federal government (General Services Administration). Seen from the street; the inside is a working courthouse behind security screening, and the GSA planned to empty it for repairs between 2024 and 2029. Downtown street parking (not checked on site).',
  links=[L('GSA prospectus for the Federal Building and U.S. Courthouse, Paducah (2023)','https://gsa.gov/system/files/FY%202024%20Paducah%20KY%20Federal%20Building%20and%20US%20Courthouse.pdf'),L('Federal Judicial Center: the 1883 courthouse','https://www.fjc.gov/history/courthouse/paducah-kentucky-1883')],
  brick='yes',bcol='red',arch='Harry B. Carter',archw='The GSA prospectus (2023): "designed by Harry B. Carter".'),
N('fort-nelson-building-louisville','Fort Nelson Building (Michter\'s Fort Nelson Distillery)','Louisville','ky','industry','standing',38.25771,-85.76325,'exact','view','walk','','c. 1890',
  'A four-storey commercial block at Eighth and Main, named for Fort Nelson, the fort of 1781 to 1782 that stood between Main Street and the river from Seventh to Eighth Street. The 1974 Register form for the West Main Street district gives 1890 and calls it one of the few buildings on Main with a Richardsonian touch; other sources date it to the 1870s or 1880s, and the architect is not known. Tenants over the years included cigar makers, wholesale grocers, coffee roasters, the whiskey dealer N. M. Uri (1916 to 1919) and Ben Snyder\'s department store, which used it as a warehouse. After decades empty, with the Eighth Street wall bowed out 23 inches at the roof, Michter\'s spent about eight years and nearly $8 million rebuilding it as a distillery, opened in 2019.',
  'The ground floor is a row of cast iron columns shaped like arrowheads; above them rusticated limestone with Romanesque arched windows. A corner turret, stone for two thirds of its height, carries a cast iron cap about 15 feet tall. Along Eighth Street the wall is red brick with arched windows under stone hoods, and there is a ghost sign on the west wall. Fort Nelson Park, the small park on the fort\'s site, is just east.',
  'A turreted 1890 block on the fort that founded Louisville.',
  accn='At 801 West Main Street, privately owned by Michter\'s as a working distillery. Seen from Main and Eighth streets; whether and when it takes visitors was not checked. Downtown street meters and garages (not checked on site).',
  links=[L('West Main Street Historic District, Register form (1974)','https://npgallery.nps.gov/GetAsset/a80693cc-0276-413e-b63e-8038f6c89864'),L('OnMilwaukee: Louisville spelunking, Michter\'s','https://onmilwaukee.com/articles/louisville-spelunking-michters'),L('Filson Historical Society: Then and Now','https://filsonhistorical.omeka.net/exhibits/show/forgotten-foundations/revitalization/before')],
  conf='mixed',brick='some',bcol='red'),
N('kate-fratt-school-billings','Kate Fratt Memorial Parochial School (Fratt Condominiums)','Billings','mt','civic','standing',45.78114,-108.51173,'exact','view','walk','','1918–2017',
  'A Catholic school paid for by Kate Fratt, one of Montana\'s wealthiest women after her husband David\'s death in 1912. She bought twelve lots near St. Patrick\'s Church in 1917 and left $100,000 for the school when she died the next year. Link and Haire designed it as an "entirely fire proof" building, and it opened in 1919 with 170 pupils under the Sisters of Charity of Leavenworth; in 1950 it had 700. Also known as St. Francis, it closed in 2017, and in 2020 it was made into 13 condominiums. National Register listing.',
  'Blond "iron spot" brick. Italian Renaissance Revival on the whole, with a low hipped tile roof, deep eaves and concrete brackets, and a Collegiate Gothic entrance with a steep gable, a concrete pinnacle and a carved stone name panel.',
  'A school a cattle fortune built, now homes.',
  accn='At 235 North 32nd Street; the building is private condominiums. Seen from the street only.',
  links=[L('Historic Montana: Kate Fratt Memorial Parochial School','https://historicmt.org/items/show/3325'),L('KTVQ: Fratt school building remodeled into condominiums','https://www.ktvq.com/news/local-news/fratt-school-building-in-billings-remodeled-into-condominiums')],
  brick='no',bcol='buff',arch='Link & Haire',archw='Historic Montana: "The noted Montana architectural firm Link and Haire designed" the school.'),
N('derby-academy-old-north-hall','Derby Academy "Old North Hall" (Derby Historical Society Museum)','Derby Center','vtn','inst','standing',44.94976,-72.13175,'exact','open','walk','','1840',
  'The Danville Baptist Association founded the Derby Literary and Theological Institute here in 1840 as a private boarding school, on an acre given by Lemuel Richmond and Benjamin Hinman; townspeople gave money, labour and produce, and donated cattle were driven to market in Brighton, Massachusetts to raise funds. Classes began that September with 147 students. It became Derby Academy in 1845 and the public junior-senior high school in 1918, and merged into North Country Union High School in 1967. The 1840 building, known as Old North Hall, is now the Derby Historical Society\'s museum, holding the town\'s records and the academy\'s collection.',
  'The 1840 academy building. The historical marker of 1990 nearby says the early building was replaced by a brick one in 1957; Clio and the historical society say the museum is in the 1840 building.',
  'An 1840 academy, now the town\'s museum.',
  accn='At 35 Junior High Drive, Derby Center, run by the Derby Historical Society. Admission is free. The Derby Academy marker is on Main Street (Route 105), 0.3 miles south of US 5.',
  links=[L('Town of Derby: Derby Historical Society','https://derbyvt.org/?page_id=36'),L('Clio: Derby Historical Society','https://theclio.com/entry/21634'),L('HMdb: Derby Academy','https://www.hmdb.org/m.asp?m=75586')],
  brick='?',hours='Summer Sundays 2–4 pm, or by appointment'),
N('oneida-lake-congregational-church','Oneida Lake Congregational Church','Oneida Lake','cny','worship','standing',43.15581,-75.82905,'exact','view','drive','','1824',
  'A Congregational church gathered in 1814 at the hamlet of Oneida Lake, whose meeting house was built in 1824. Additions were made in 1922 and 1998. It was listed on the National Register in 2006; the Register record gives 1824, 1846 and 1892 as its significant years and calls its style Federal and Greek Revival.',
  'A post-and-beam building about 38 by 48 feet on a stone foundation, sheathed in clapboards, with a Greek Revival frame round the main door and a pediment, a low gable roof and a two-tier tower (Wikipedia). The additions are at the back.',
  'An 1824 meeting house by the lake.',
  accn='At 2508 State Route 31. Seen from the road; whether the church still holds services, and when, was not checked.',
  links=[W('Oneida Lake Congregational Church'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/06000159')],
  brick='no',hours='?'),
N('sanctuary-river-cabin-denali','Sanctuary River Patrol Cabin No. 31','Denali National Park','ak','landmark','standing',63.72278,-149.47333,'site','public','drive','','1926',
  'A log cabin the Alaska Road Commission built in 1926 as the centre of a camp for building the park road. Park rangers took it over for their winter dog sled patrols, in place of an older cabin about five miles south, and it is still one of the shelters in the park\'s patrol network. In the summer of 1939 the biologist Adolph Murie began his field study of wolves and Dall sheep here. It was listed on the National Register in 1986 with its outhouse and a tool and storage shed, one of sixteen Denali patrol cabins listed that year.',
  'A log cabin with an outhouse and a shed, by the Sanctuary River on the park road.',
  'Where Adolph Murie began watching Denali\'s wolves.',
  accn='In Denali National Park and Preserve (National Park Service), by the park road where it crosses the Sanctuary River, beyond Savage River (mile 15). The Park Service says private vehicles may drive only the first fifteen miles of the road in summer (about late May to early September), and beyond that the road is open to buses run by a contractor, mid-May to mid-September. The cabin is a working patrol cabin: look from outside. Park entrance fee and bus fares not checked.',
  links=[W('Sanctuary River Cabin No. 31'),L('National Park Service: Bus trips, how to explore Denali','https://home.nps.gov/dena/planyourvisit/visiting-denali.htm')],
  brick='no'),
]
PIN_NOTES={
 'federal-courthouse-paducah':'Address point for 501 Broadway from the ArcGIS geocoder; on the aerial it falls on a pale-roofed building on Broadway.',
 'fort-nelson-building-louisville':'Address point for 801 West Main Street from the ArcGIS geocoder; on the aerial it falls on a narrow corner building on Main Street.',
 'kate-fratt-school-billings':'Address point for 235 North 32nd Street from the ArcGIS geocoder; on the aerial it falls on a hip-roofed building among trees at a street corner.',
 'derby-academy-old-north-hall':'Address point for 35 Junior High Drive from the ArcGIS geocoder; on the Vermont state aerial it falls on a small building beside a loop drive north of the school.',
 'oneida-lake-congregational-church':'Address point for 2508 State Route 31 (the address in the Register record) from the ArcGIS geocoder, about 220 m south of the Register list coordinate; on the leaf-off aerial it falls on the rear of a building just south of the road, whose front with a small tower faces the road.',
 'sanctuary-river-cabin-denali':'Wikipedia\'s coordinate for the cabin; on the aerial it falls in the spruce by small clearings just east of where the park road bridges the Sanctuary River. The cabin itself is not clear under the trees.',
}
