# Leads settled from the queue, December 2026: places that earlier research or videos named and nobody had written up.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wkcn','label':'Leads settled (December 2026, wkcn)','added':'2026-12-06 01:50'}

NRS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('keith-branch-ford-upper-jay','Keith and Branch Ford Motors Factory and Showroom (Old Seed Store)','Upper Jay','adk','industry','standing',44.33634,-73.77536,'exact','view','drive','','c. 1920',
  'A three-storey frame building put up about 1920 by two Upper Jay storekeepers, E. W. Keith and Robert Branch, to finish and sell Ford Model Ts: chassis came by rail to Au Sable Forks and were driven here to be completed and sold. From 1948 a New York seed company, Herbst Brothers, used it as a pine-cone seed factory. It was listed on the National Register in 2013.',
  look='A plain stuccoed frame block on Route 9N, six bays wide and four deep, with a nearly flat roof, a vehicle door and two large showroom windows facing the road, and its back to the east branch of the Ausable River just north of the Route 9N bridge. The Register form (2013) describes an upholstery business on the first floor and the room also used for public programs; interior otherwise not checked.',
  accn='Privately owned. Seen from Route 9N; the Register form describes parking beside the building, but it belongs to the property. No public hours found.',
  links=[W('Keith and Branch Ford Motors Factory and Showroom'),['National Register record',NRS+'13000329'],['National Register form','https://npgallery.nps.gov/GetAsset/0a84244d-4fa7-40ff-b933-7aafe37b0db9']],
  conf=None,brick='no',bcol='none',hours=''),
N('saenger-theatre-hattiesburg','Saenger Theater','Hattiesburg','ms','civic','standing',31.325556,-89.290278,'exact','open','walk','','1928–1929',
  'A movie palace built in 1928 and 1929 for the Saenger brothers\' chain of theatres across the South, to designs by Emile Weil of New Orleans. Paramount and later ABC ran it until 1974, when the owners gave it to the City of Hattiesburg; it was partly restored in 1976 and listed on the National Register in 1979, and is still used as a civic theatre.',
  look='Downtown at Forrest and Front streets, facing City Hall. The front is brick with brick detailing (the 1979 Register form calls it locally made buff brick; photographs on Wikimedia Commons show it reddish brown), coloured glazed terra-cotta tiles and cast-stone friezes, in the Art Deco manner the Register record names. Inside, the Register form (1979) describes Art Deco chandeliers, a terra-cotta wall fountain, plasterwork restored by the man who first installed it, and organ lofts behind Art Deco grilles; the 778-pipe Robert Morton organ is original to the building and still played.',
  accn='Owned by the City of Hattiesburg and run by the Hattiesburg Convention Commission as a venue (201 Forrest Street). A local news report of July 2023 said the theatre would open for walk-in visitors on Tuesday afternoons and Wednesday mornings, with the organ played on Tuesdays; that was not checked on the theatre\'s own page, so ask before going.',
  links=[['National Register record',NRS+'79001307'],['National Register nomination (Mississippi Department of Archives and History)','https://www.apps.mdah.ms.gov/nom/prop/6322.pdf'],['Our Mississippi Home, July 2023: reopening for tours','https://ourmshome.com/hattiesburgs-historic-saenger-theater-will-reopen-two-days-a-week-for-the-public-to-tour-and-enjoy-listening-to-the-robert-morton-organ'],['Visit Hattiesburg listing','https://www.visithburg.org/directory/hattiesburg-saenger-theater/']],
  conf=None,brick='?',hours='?',arch='Emile Weil',archw='National Register record (Weil, Emil) and the 1979 nomination: "designed by architect Emil Weil of New Orleans"'),
N('grace-episcopal-church-galveston','Grace Episcopal Church','Galveston','tx','worship','standing',29.294167,-94.806389,'exact','open','walk','','1894–1895',
  'A Gothic church of white limestone at 36th Street and Avenue L, designed by Nicholas J. Clayton and paid for by Henry Rosenberg, consecrated in 1895. It came through the 1900 storm and sheltered people during it, though the parish lost 93 members and its old wooden church behind was washed away; when the island\'s grade was raised after the storm the stone church was jacked up four and a half feet.',
  look='The limestone Gothic church on its raised floor. The parish says many of the stained-glass windows and the interior furnishings were the gift of Mollie Rosenberg; a plaque marks it as a survivor of the 1900 storm. Interior otherwise not checked.',
  accn='An active Episcopal parish at 1115 36th Street. Open for its services; street parking. Times from the parish\'s own page.',
  links=[W('Grace Episcopal Church (Galveston, Texas)'),['National Register record',NRS+'75001980'],['Grace Church history','https://gracechurchgalveston.org/about-us-2/history/'],['Grace Church (services)','https://gracechurchgalveston.org/'],['Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=56226']],
  conf=None,brick='no',hours='Sunday 8 and 10:30 a.m.; Morning Prayer Tuesday and Thursday 8:30 a.m.; evening service first Sunday 6 p.m.',
  arch='Nicholas J. Clayton',archw='National Register record (Clayton, Nicholas J.) and the parish history: "designed by noted architect Nicholas Clayton"'),
N('first-presbyterian-church-galveston','First Presbyterian Church','Galveston','tx','worship','standing',29.3042,-94.7886,'site','open','walk','','1872–1889',
  'Galveston\'s Presbyterian congregation was organised in 1840 and from 1843 met in the first church building in the city. The present Romanesque church, designed by Nicholas J. Clayton, was begun in 1872 and completed in 1889, by the state historical marker; it escaped the great fire of 1885 and housed classes from schools that burned, and was badly damaged by Hurricane Carla in 1961 and restored in 1962.',
  look='A Romanesque church at 1903 Church Street. Wikipedia shows a dedication stone; interior not checked.',
  accn='An active congregation (Presbyterian Church U.S.A.). Open for Sunday worship; the church lists three parking lots on Sunday mornings, with the ramp and accessible spaces at the Church Street entrance.',
  links=[W('First Presbyterian Church (Galveston, Texas)'),['National Register record',NRS+'79002942'],['Texas Historical Commission atlas','https://atlas.thc.texas.gov/Details/5167007444'],['Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=51228'],['First Presbyterian Church (worship)','https://www.galvpres.net/worship']],
  conf=None,brick='?',hours='Sunday 11 a.m.',
  arch='Nicholas J. Clayton',archw='National Register record (Clayton, Nicholas J. et al.) and Wikipedia: "designed by Nicholas J. Clayton"',
  apart=''),
N('tuskegee-va-hospital','Tuskegee Veterans Administration Hospital','Tuskegee','al','inst','standing',32.44528,-85.71306,'site','view','drive','','1922–1950',
  'Built from 1922 and opened in 1923 as the Tuskegee Home, a federal hospital for Black veterans of the First World War, who were often refused or neglected at other veterans\' hospitals in the segregated South. Tuskegee Institute gave 300 of its 464 acres. It grew to 27 buildings, came under the Veterans Administration in 1930, and since 1997 has been the East Campus of the Central Alabama Veterans Health Care System. The campus was listed on the National Register in 2012.',
  look='A campus of brick buildings: a three-storey H-plan main building, ward and treatment buildings, kitchens, a canteen and recreation building and a boiler plant, the first ones (1923) in a restrained Colonial Revival manner and the later ones more classical, with 1923 frame houses for staff round a circular drive. The Register form (2012) counts 43 contributing buildings and other works.',
  accn='A working Veterans Affairs medical centre beside Tuskegee University, inside a fence line. See it from the public roads; the grounds are for patients, visitors and staff.',
  links=[W('Tuskegee Veterans Administration Medical Center'),['National Register form','https://npgallery.nps.gov/GetAsset/39bf4f42-540e-498a-9d54-600eade60c71']],
  conf=None,brick='?'),
N('baker-ranger-station-nv','Baker Ranger Station','Baker','nv','civic','standing',39.01472,-114.12306,'site','view','drive','','1935–1936',
  'A Forest Service compound on the north edge of Baker, set aside as an administrative site in 1911 and a year-round ranger station from 1918. Its 1930s buildings (a cottage, an office, a barn and a garage and fire cache) were built from standard Forest Service plans by men on the local relief rolls, with other works by the Civilian Conservation Corps. The Forest Service left in 1986 when Great Basin National Park was made, and the site passed to the Park Service.',
  look='Small white wood-frame buildings with green trim inside a fenced plot of about two and a half acres on the east side of Highway 487, some 300 yards north of the turn to the park on Highway 488. The first 1911 ranger house was moved into Baker and, by the Register form (1995), forms the front of the Outlaw Cafe and Bar. What the buildings are used for now was not checked.',
  accn='Federal land, Great Basin National Park. A fenced work and housing compound: see it from Highway 487.',
  links=[W('Baker Ranger Station'),['National Register record',NRS+'95001224'],['National Register form','https://npgallery.nps.gov/GetAsset/0dfa66c6-ab58-4bad-b73e-c6c7ed381490']],
  conf=None,brick='?',builder='Civilian Conservation Corps',archw='National Register record: architects "USFS; CCC"; the form says the buildings were built by local relief labour and other works by the CCC'),
N('omni-shoreham-hotel-dc','Omni Shoreham Hotel','Washington','dc','hotel','standing',38.9225,-77.0535,'site','open','walk','hotels','1929–1930',
  'A resort and convention hotel in Woodley Park, built by the developer Harry M. Bralove to designs by the Washington architect Joseph H. Abel; work began in 1929 and it opened on October 30, 1930. It took the name of the first Shoreham, an 1887 hotel downtown that was pulled down in 1929. Franklin D. Roosevelt\'s first inaugural ball was held here in 1933, and the hotel hosted inaugural balls for every president of the 20th century.',
  look='A large working hotel a block west of Connecticut Avenue and Calvert Street. The glassed-in balcony of the third-floor Roosevelt suite can still be seen, by Wikipedia. Interior not checked.',
  accn='A working hotel owned by Omni Hotels, a member of Historic Hotels of America. The lobby is for guests and visitors of the hotel.',
  links=[W('Omni Shoreham Hotel')],
  conf=None,brick='?',hours='?',arch='Joseph H. Abel',archw='Wikipedia: "designed by Washington architect Joseph H. Abel"'),
]

PIN_NOTES={
 'keith-branch-ford-upper-jay':'Address lookup of 12198 State Route 9N, Upper Jay; the Register form puts the building between Route 9N and the river just north of the bridge. On the aerial the pin sits on the building by the river at the north end of the bridge.',
 'saenger-theatre-hattiesburg':'Coordinate from the National Register list on Wikipedia; on the aerial it is on a downtown building.',
 'grace-episcopal-church-galveston':'Coordinate from the National Register list on Wikipedia.',
 'first-presbyterian-church-galveston':'Coordinate from the National Register list on Wikipedia. On the aerial it falls on open ground just east of a large gabled building that is probably the church; not moved, so the pin marks the block.',
 'tuskegee-va-hospital':'Coordinate from the Wikipedia article; the pin marks the campus.',
 'baker-ranger-station-nv':'Coordinate from the Wikipedia article. On the aerial it falls in the trees of a small compound of buildings east of the highway.',
 'omni-shoreham-hotel-dc':'Coordinate from the Wikipedia article; on the aerial it is on the hotel roof.',
}
