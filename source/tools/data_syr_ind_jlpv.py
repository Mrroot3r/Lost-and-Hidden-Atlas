# Syracuse, New York: the city's factories, warehouses, commercial buildings and its 1936 railroad station, from the
# National Register listings the Atlas did not yet have: the Dietz lantern works and the General Ice Cream plant on
# Wilkinson Street, the Syracuse Lighting Company's 1893 power house, the Oak Knitting mill, the Amphion player-piano
# factory and the Merrell-Soule (None Such mincemeat) works round Franklin Square, the West Brothers knitting mill,
# the Lipe-Rollway "Building J", the Moyer carriage factory with the house on its roof, the German Odd Fellows' lodge,
# the National Casket Company's showroom building and Archimedes Russell's Marshall & Son warehouse.
# Read from the National Park Service's records and Register forms (npgallery), the state's copy of the National Casket
# form, Wikipedia, the Park Service's place page for the ice cream plant, the Governor's Register announcements of 2022
# and 2023, WAER, the Daily Orange, Atlas Obscura, the Central New York Business Journal, Empire State Development and
# the state Department of Environmental Conservation.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(a, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/GetAsset/' + a]
GOV22='https://www.governor.ny.gov/news/governor-hochul-announces-11-nominations-state-and-national-registers-historic-places'
GOV22M='https://www.governor.ny.gov/news/governor-hochul-announces-21-nominations-recommended-state-national-registers-historic-0'
GOV23='https://www.governor.ny.gov/news/governor-hochul-announces-37-nominations-state-and-national-registers-historic-places'

BATCH={'key':'syr_ind_jlpv','label':'Syracuse industry, New York','added':'2026-12-17 14:52'}

PLACES=[
N('re-dietz-factory-syracuse','R. E. Dietz Company Factory (lantern works)','Syracuse','cny','industry','standing',43.05050,-76.16455,'exact','view','drive','','1892–1956',
  'Robert E. Dietz, credited with inventing the kerosene lantern in 1853, founded his company in Brooklyn in 1840. After an 1897 fire in its Greenwich Village factory, his son Frederick bought out the Steam Gauge and Lantern Company, which had come to this Wilkinson Street site from Rochester in 1888, and Dietz took it over in 1898. The architect Albert L. Brockway, a Syracuse University professor trained at the Ecole des Beaux-Arts, designed the four-story wings of 1904, 1913 and 1915, which replaced nearly all the older shops; Dietz lanterns lit the building of the Panama Canal, and the company was a pioneer of automobile lamps. In 1956 the family set up R. E. Dietz Co., Ltd. in Hong Kong and the machinery began to move there.',
  look='A long U of four-story brick factory wings on a raised cut-stone basement, ten bays along Wilkinson Street, with big factory windows of small panes; the Register form calls its construction a step from mill building toward thinner walls and larger windows. Storm damage of 1998 to two corners was rebuilt in brick in a rehabilitation finished about 2018, when the form says the old factory floors held apartments, offices and furniture showrooms with the timber framing, brick walls and wood floors kept. Interior not open to visitors as such.',
  hook='The factory of the man who gave America the kerosene lantern.',
  accn='Private: apartments and businesses at 225 Wilkinson Street, on the Near West Side. Look from Wilkinson Street and Leavenworth Avenue.',
  links=[NR('100003097','R. E. Dietz Company Factory'), NF('d60422c8-b1b6-4ee6-b919-d5457c35e218','R. E. Dietz Company Factory')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Albert L. Brockway', archw='National Register record and form (architect Albert L. Brockway, for the 1904 wing and after)'),

N('general-ice-cream-factory-syracuse','General Ice Cream Corporation Factory','Syracuse','cny','industry','standing',43.05102,-76.16119,'exact','view','drive','','1935–1988',
  'The Syracuse Ice Cream Company, begun in 1909, pioneered pre-packaged novelty ice creams and became part of the General Ice Cream Corporation, formed by mergers in 1925 and joined to Kraft in 1928 while keeping its own name. This Art Deco plant was built in 1935 to make the new flavors meant to lift sales, and it was laid out for the public to watch Fro-Joy and Sealtest products being made, through observation windows and from a walkway above the factory floor. Ice cream was made here until 1988.',
  look='A two-story brown brick factory with an ornate Art Deco front entrance, on Wilkinson Street at Barker Avenue. The Park Service says it is privately owned and not open to the public; interior not checked.',
  hook='An ice cream plant built so the public could watch from a catwalk.',
  accn='Private, at 112–120 Wilkinson Street and 212 Barker Avenue. Look from the street. The Dietz lantern works is a short walk west on Wilkinson Street.',
  links=[['National Park Service: General Ice Cream Corporation Factory','https://www.nps.gov/places/general-ice-cream-corporation-factory.htm']],
  conf=None, th=None, thn=None, brick='no', bcol='dark', hours=''),

N('syracuse-lighting-company-plant','Syracuse Lighting Company power house','Syracuse','cny','industry','standing',43.05764,-76.15461,'exact','view','drive','','1893–1954',
  'Syracuse lit its first twenty-one electric street lamps from a small coal-fired plant in 1883; when street lights were first permitted, one alderman moved that every pole be fenced ten feet high to keep pedestrians from electricity running down it in the wet, and was voted down. The Syracuse Lighting Company was running this generating plant on what was then Fulton Street, beside the Oswego Canal, by 1893, and coal came in on a rail spur behind it; its engines and dynamos fed a thousand arc lamps and twenty-five thousand incandescent lights besides railways and motors. An office wing of 1899 burned on March 15, 1910, and a concrete building was raised inside its brick walls in 1911; the brick firewall saved the power house. The company and its successors made power here into the second half of the twentieth century and used the building, last as a National Grid training center, until about 2002.',
  look='A long brick industrial building filling a block between Genant Drive and North Clinton Street, built in five stages from 1893 to 1954. The boiler-room chimneys (six of metal and one great brick one) came down when that part became a garage in 1954; inside, the Register form says, truss and column supports and infilled brick arches remain, and the foundation level has massive stone and brick piers. The form (2017) says it had stood empty since 2003; its present use was not checked.',
  hook='The power house that brought electric light to Syracuse, beside the vanished Oswego Canal.',
  accn='Private, at 311 Genant Drive beside Interstate 81, where the Oswego Canal once ran; National Grid equipment stands to the north. Look from Genant Drive or North Clinton Street.',
  links=[NR('100000497','Syracuse Lighting Company'), NF('bbaffb24-d1ce-4b7e-8574-e5df25e944b8','Syracuse Lighting Company')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('oak-knitting-company-syracuse','Oak Knitting Company mill','Syracuse','cny','industry','standing',43.05960,-76.15580,'exact','view','drive','','1899–1920s',
  'Charles E. Crouse, a wholesale grocer and financier, and Adolph G. Velasko, who had managed knitting mills in New York and Philadelphia, started the Oak Knitting Company and had the Syracuse architect Archimedes Russell design this mill on West Division Street, by the Oswego Canal and two railroads, in 1899–1900. It was enlarged in 1900–1901 and again from 1908 to the 1930s. Knitting stopped in the 1920s, and for more than fifty years it was a warehouse, owned from 1931 to 1955 by the American Stores Company of Philadelphia.',
  look='A four-story red brick mill on a raised basement, seventeen bays along Genant Drive and ten deep, with a four-story stair tower on West Division Street and big window openings; the oldest part stands on limestone. The Register form (2016) found it in use for offices and businesses with its timber interior largely kept and some apartment space; the newest section was out of use for structural problems.',
  accn='Private, at 102 West Division Street at Genant Drive, beside Interstate 81. Look from the street.',
  links=[NR('16000843','Oak Knitting Company'), NF('840c95de-b98b-42cc-a414-88b88112ad3f','Oak Knitting Company')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Archimedes Russell', archw='National Register record and form (designed by Archimedes Russell)'),

N('amphion-piano-player-factory-syracuse','Amphion Piano Player Factory','Syracuse','cny','industry','standing',43.05810,-76.15836,'site','view','drive','','1902–1920s',
  'The oldest part was built in 1902 by the Syracuse Wallpaper Company. In 1910 the Amphion Piano Player Company, led by Lewis Domin, took it over and made player pianos here in quantity through the 1910s and 1920s, adding a steel-framed wing in 1920. It was listed on the National Register in 2022, and in 2023 the state granted money toward renovating it together with the Merrell-Soule factory nearby.',
  look='The 1902 section has brick walls and heavy timber framing; the 1920 addition has a steel frame and steel factory windows. Interior not checked; what the renovation has made of it was not checked.',
  hook='Where Syracuse mass-produced player pianos.',
  accn='Private, at 156 Solar Street in the Franklin Square area (the state\'s brownfield cleanup site "Amphion Piano Player Redevelopment Project"). Look from Solar Street.',
  links=[['Governor\'s announcement of Register nominations, December 12, 2022', GOV22],
         ['Empire State Development notice: Amphion Piano and Merrell-Soule redevelopment (2023)','https://esd.ny.gov/sites/default/files/AmphionPianoMerrellSouleRedevelopmentLEGALNOTICE.pdf'],
         ['NYS DEC: Amphion Piano Player Redevelopment Project (brownfield)','https://content.govdelivery.com/accounts/NYSDEC/bulletins/2fb818b']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('merrell-soule-factory-syracuse','Merrell-Soule None Such Mince Meat Factory','Syracuse','cny','industry','standing',43.05728,-76.15749,'site','view','drive','','1904–1981',
  'Lewis Merrell and Oscar Soule built a canned fruit and vegetable business known worldwide; in the 1880s they found a way to take water out of mincemeat, so None Such could keep and be sold across the country. About 1900 they began making powdered eggs and Klim, powdered milk ("milk" spelled backwards), and after the great Japanese earthquake of the early 1920s they shipped tons of it to survivors. At its height in the 1920s the company had 26 factories and 900 workers, half of them in Syracuse; Borden bought most of it in the 1920s, enlarged this Franklin Square plant in the late 1950s, and closed it in 1981, when production went to Pennsylvania.',
  look='WAER names a 1904 Merrell-Soule factory building in the complex; the Register list describes a meat-processing complex built over the first half of the twentieth century. It is now a mixed-use building, the Merrell-Soule Lofts apartments at 600 North Franklin Street. Materials and interior not checked.',
  hook='Home of None Such mincemeat and Klim, milk spelled backwards.',
  accn='Private apartments and businesses at 600 North Franklin Street, Franklin Square. Look from the street.',
  links=[['WAER: Mincemeat and ministry, the history behind two CNY sites (December 26, 2019)','https://www.waer.org/community/2019-12-26/mincemeat-and-ministry-the-history-behind-two-cny-sites-nominated-to-registers-of-historic-places'],
         ['Empire State Development notice: Amphion Piano and Merrell-Soule redevelopment (2023)','https://esd.ny.gov/sites/default/files/AmphionPianoMerrellSouleRedevelopmentLEGALNOTICE.pdf']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('west-brothers-knitting-syracuse','West Brothers Knitting Company mill','Syracuse','cny','industry','standing',43.05506,-76.18838,'exact','view','drive','','1906–1928',
  'A knitting mill built in 1906–1907 to designs by the Syracuse architect Gordon A. Wright, in the standard heavy-timber mill construction of the day. After three decades in Syracuse the West Knitting Corporation announced at the end of 1927 that it was moving to Wadesboro, North Carolina, where mill wages were lower, and it left in 1928. The building then held a maker of corrugated paper boxes, from 1945 the Gray Brothers ladies\' shoe company, and from 1966 Edco Sales, makers of air filters.',
  look='A three-story red brick mill on a raised basement, twenty bays by six, with a four-story elevator tower in the middle of the front, brick pilasters between the windows, a corbelled brick dentil band under a metal cornice and star-shaped tie-rod plates. The Register form (2014) found it still a factory; interior not open to visitors.',
  accn='Private, at 700–710 Emerson Avenue on the West Side. Look from Emerson Avenue.',
  links=[W('West Brothers Knitting Company'), NR('14000582','West Brothers Knitting Company'), NF('ebb88f5e-ae0f-44fb-bf8b-d13e93f31e58','West Brothers Knitting Company')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Gordon A. Wright', archw='National Register form (Architect/Builder: Wright, Gordon A., architect, Syracuse)'),

N('lipe-rollway-building-syracuse','Lipe-Rollway Corporation Building (Building J)','Syracuse','cny','industry','standing',43.04621,-76.17356,'exact','view','drive','','1920–1950',
  'The inventors Charles and Willard Lipe ran the Brown-Lipe Gear Company on West Fayette Street, and Willard Lipe founded the Railway Roller Bearing Company in 1908; its successor, Lipe-Rollway, had this six-story "Building J" put up in 1920–1921 by the Syracuse firm Gaggin & Gaggin, with Henry Shenk Co. as contractor, on Julius Kahn\'s patented system for concrete factories. In the Second World War the government took it over to build transmissions, among them the 600-pound transmission of the Sherman tank. Morris Distributing bought it in 1950 as a warehouse; most of the rest of the Brown-Lipe works is gone.',
  look='A six-story reinforced concrete and painted brick "daylight factory", four bays by seven along West Fayette Street, with big window openings. A coal silo and a chimney stack stand on the site too. In 2018 the Daily Orange found a yarn shop and the Stout Beard brewery in it and the owner planning a restoration; present use not checked.',
  hook='Sherman tank transmissions were built in this concrete daylight factory.',
  accn='Private, at 1153 West Fayette Street on the West Side. Businesses here may be open; look from West Fayette Street.',
  links=[NR('100002078','Lipe-Rollway Corporation Building'), NF('db87b40a-01d1-4bbb-8647-35d4fc40c084','Lipe-Rollway Corporation Building'),
         ['Daily Orange: Syracuse\'s industrial past highlighted in preservation of historic building (January 23, 2018)','https://dailyorange.com/?p=219104']],
  conf=None, th=None, thn=None, brick='no', bcol='painted', hours='',
  arch='Gaggin & Gaggin', builder='Henry Shenk Co.', archw='National Register record and form (Gaggin & Gaggin Architects; Henry Shenk Co., contractor)'),

N('moyer-carriage-factory-syracuse','H. A. Moyer Factory Complex (the house on the roof)','Syracuse','cny','industry','standing',43.07027,-76.16576,'site','view','drive','','1881–1925',
  'The H. A. Moyer Company, begun in 1876, built luxury horse-drawn carriages here in four connected factory buildings put up between about 1881 and 1909 (Atlas Obscura gives 1880 for the first), and from 1908 to 1914 automobiles for a well-off clientele across the country, until assembly-line makers left it behind. The Ner-A-Car, a cross between a car and a motorcycle, was then built here until 1925; later the buildings made machine equipment and power tools (Porter-Cable), and mattresses for Penfield Manufacturing. Empty from 2005, the complex was turned into the Moyer Carriage Lofts, 128 apartments, in a $55 million project begun in 2022 and since opened.',
  look='A brick factory complex of about 200,000 square feet on the North Side, with a small red house-shaped shell on its roof that has stood there for more than a century: a 1993 book and Moyer\'s daughter both called it an advertising stunt, and in 2018 it held elevator machinery. The building on Park Street, of about 1883, was added to the listing in 2023. Interior is private apartments.',
  hook='A carriage factory with a little house on the roof.',
  accn='Private apartments (Moyer Carriage Lofts), at North Salina, Wolf and Park streets. Look from the street; the roof house shows best from a distance.',
  links=[['Governor\'s announcement of Register nominations, March 10, 2022', GOV22M], ['Governor\'s announcement of Register nominations, December 29, 2023', GOV23],
         ['Atlas Obscura: the carriage factory house','https://www.atlasobscura.com/articles/carriage-factory-house'],
         ['Governor: start of construction, Moyer Carriage Lofts (June 1, 2022)','https://www.governor.ny.gov/news/governor-hochul-announces-start-construction-55-million-mixed-use-housing-development-syracuse'],
         ['Central New York Business Journal: Moyer Carriage Lofts','https://cnybj.com/tag/moyer-carriage-lofts']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('odd-fellows-lincoln-lodge-syracuse','Odd Fellows Lodge and Temple (Lincoln Lodge)','Syracuse','cny','civic','standing',43.05960,-76.15118,'exact','view','drive','','1887–1945',
  'Lincoln Lodge of the Odd Fellows began in 1856 as Lafayette Lodge, among the German people of Syracuse, and when it built this hall in 1887 it was counted the strongest lodge in the city. The ground floor held a public library, the second floor rooms let as dwellings, and the third the lodge\'s own meeting hall; it was enlarged before 1892. The mortgage was foreclosed in 1944 and the lodge left in 1945.',
  look='A three-story Romanesque Revival brick building on a stone foundation, with decorative brickwork, at Ash and North Townsend streets. Inside, the Register form describes a ceiling medallion of ribbon and torches with traces of gilding over the main stair; the third floor has been divided into living space. The form (2014) found it empty; present use not checked.',
  accn='Private, at 212 Ash Street and 823 North Townsend Street, north of downtown. Look from the street.',
  links=[W('Odd Fellows Lodge and Temple'), NR('14000128','Odd Fellows Lodge and Temple'), NF('633aa846-f398-45eb-b4c2-da29225f712b','Odd Fellows Lodge and Temple')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('national-casket-company-syracuse','National Casket Company Building','Syracuse','cny','civic','standing',43.04770,-76.14043,'exact','view','drive','','1930',
  'The National Casket Company had kept a sales office and showrooms in Syracuse from about 1902, and in early 1930 it built this one on East Genesee Street, with a grand opening in March 1930. The Syracuse architect Gustavus A. Young designed it and the Dawson Brothers Company built it. The company used it as a sales office until 1981 and sold it in 1982; since then it has held offices, a small café and a health spa.',
  look='Three stories over a partial basement, mixing Art Deco with Tudor and Gothic Revival, and a Collegiate Gothic central bay: a front of dark red wire-cut brick with cast-stone trim made to look like granite, over a steel frame and clay-tile walls; the rear part is in lighter common brick. The Register form found the second-floor details in good condition, the windows replaced, and the building empty; present use not checked.',
  accn='Private, at 719 East Genesee Street, east of downtown. Look from the street.',
  links=[['National Register form (state copy): National Casket Company','https://parks.ny.gov/documents/shpo/national-register/NationalCasketCompanySyracuseOnondagaCounty.pdf']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Gustavus A. Young', builder='Dawson Brothers Company', archw='National Register form (architect Gustavus A. Young; builder Dawson Brothers Company)'),

N('marshall-son-warehouse-syracuse','Marshall & Son Warehouse (One Webster\'s Landing)','Syracuse','cny','civic','standing',43.05426,-76.15270,'area','view','drive','','1893',
  'Archimedes Russell designed this five-story brick warehouse in 1893 for the hide and wool business of Jacob Marshall, a Jewish immigrant from Bavaria, close to the canal and the railroads and a short walk from the banks. Marshall let space to a tobacco dealer, a wholesale grocer and a dealer in electrical and mill supplies. The state calls it a rare surviving example of Russell\'s commercial work and a notably intact "slow-burning" warehouse; it was nominated to the Register in 2023.',
  look='A five-story Romanesque Revival brick commercial building, now known as One Webster\'s Landing. Interior and present use not checked.',
  accn='Private, at Webster\'s Landing on the north edge of downtown. Look from the street.',
  links=[['Governor\'s announcement of Register nominations, December 29, 2023', GOV23],
         ['WRVO: 4 Onondaga County sites nominated for historic status (January 15, 2024)','https://www.wrvo.org/regional-news/2024-01-15/4-onondaga-county-sites-nominated-for-historic-status']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Archimedes Russell', archw='Governor\'s Register announcement of December 29, 2023 and WRVO (architect Archimedes Russell)'),

N('nyc-railroad-station-syracuse','New York Central Railroad Passenger and Freight Station','Syracuse','cny','rail','standing',43.05107,-76.13993,'exact','view','drive','stations','1936–1962',
  'The third of the four stations the New York Central built in Syracuse, put up in 1936 when the main line was lifted off Washington Street, where trains had run through the city at street level among people and cars. The Art Deco station and the elevated line opened together on September 24, 1936. In 1962 the state bought the right-of-way for Interstate 690 and trains moved to a "temporary" station in East Syracuse; the building was a car dealership, then a Greyhound bus terminal from 1964 until a fire in 1996. Time Warner Cable renovated it in 2001–2003 as offices and the studios of the local news channel, now Spectrum.',
  look='An Art Deco station building with bas-relief panels, on Erie Boulevard East; the highway behind it took all but two of its platforms. In use as Spectrum\'s Central New York offices and studios, not open to visitors.',
  hook='An Art Deco station that lost its trains to an interstate.',
  accn='Private offices (Charter Spectrum), at 815 Erie Boulevard East and 400 Burnet Avenue. Look from Erie Boulevard.',
  links=[W('Syracuse station (New York Central Railroad)'), NR('09000701','New York Central Railroad Passenger and Freight Station')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='J. P. Galleger', archw='National Register record (architect Galleger, J.P.)'),
]

PIN_NOTES={
 're-dietz-factory-syracuse':'225 Wilkinson Street from the ArcGIS address geocoder (PointAddress); the ring sits on the four-story north wing of the long factory block on Wilkinson Street on the leaf-off aerial.',
 'general-ice-cream-factory-syracuse':'112 Wilkinson Street from the ArcGIS address geocoder (PointAddress); the ring sits on a two-story factory roof on Wilkinson Street at Barker Avenue on the leaf-off aerial.',
 'syracuse-lighting-company-plant':'311 Genant Drive from the ArcGIS address geocoder (PointAddress); the ring sits on a long block-filling industrial building beside Interstate 81 on the leaf-off aerial.',
 'oak-knitting-company-syracuse':'102 West Division Street from the ArcGIS address geocoder (PointAddress); the ring sits on a large flat-roofed mill at Genant Drive and West Division Street beside Interstate 81 on the leaf-off aerial.',
 'amphion-piano-player-factory-syracuse':'156 Solar Street (the brownfield site address) from the ArcGIS address geocoder; the ring sits on a dark-roofed factory building beside a cleared lot on the leaf-off aerial.',
 'merrell-soule-factory-syracuse':'600 North Franklin Street (Merrell-Soule Lofts) from the ArcGIS address geocoder; the ring sits on a large white-roofed factory building just north of the Franklin Square park on the leaf-off aerial.',
 'west-brothers-knitting-syracuse':'700 Emerson Avenue from the ArcGIS address geocoder, 5 m from the Wikipedia point; the ring sits on the mill building at the street corner, houses round it, on the leaf-off aerial.',
 'lipe-rollway-building-syracuse':'1153 West Fayette Street from the ArcGIS address geocoder (PointAddress); the ring sits on a tall flat-roofed building (long shadow) on West Fayette Street by the railroad on the leaf-off aerial.',
 'moyer-carriage-factory-syracuse':'1710 North Salina Street (the address Atlas Obscura maps) from the ArcGIS geocoder, 30 m from the Register list point; the ring sits on a white-roofed factory building in the North Side complex on the leaf-off aerial; the house on the roof is not made out at this scale.',
 'odd-fellows-lincoln-lodge-syracuse':'212 Ash Street from the ArcGIS geocoder, matching the Wikipedia point; the ring sits on a small brick commercial building at the corner of Ash and North Townsend streets on the leaf-off aerial.',
 'national-casket-company-syracuse':'719 East Genesee Street from the ArcGIS address geocoder (PointAddress); the ring sits on a three-story building facing East Genesee Street on the leaf-off aerial.',
 'marshall-son-warehouse-syracuse':'1 Websters Landing from the ArcGIS address geocoder; the sources give no street number, so area only; the ring sits on a mid-rise building beside the Interstate 81 and 690 ramps on the leaf-off aerial, which cannot show whether it is the 1893 warehouse.',
 'nyc-railroad-station-syracuse':'815 Erie Boulevard East from the ArcGIS geocoder, matching the Wikipedia and Register point; the ring sits on the station building between Erie Boulevard East and Interstate 690 on the leaf-off aerial.',
}
