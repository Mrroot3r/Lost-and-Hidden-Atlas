# December 5, 2026: a leads session (tools/leadq.py next 12): the leads that stood up as places, in six states.
# Facts come from sources opened in this session: Wikipedia and the Penn Museum's own pages; Wikipedia and the Lakeside
# park's own calendar page; Clio and the "Kansas City Then vs Now" page for the Rialto; the 1983 Register form and the
# Newark Public Library's "Knowing Newark" for the Mutual Benefit building; the 1985 Register form for the Athens State
# College district, the university catalogue and the Muscle Shoals heritage area page for Founders Hall; and the Forest
# Service marker at Tipton as HMdb transcribes it. Red brick from the sources' words; '?' where none said.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_syth','label':'Leads finished: Penn Museum, Lakeside (White City) in Denver, the Rialto in Kansas City, Newark, Athens AL and Tipton OR','added':'2026-12-05 11:50'}
PLACES=[
N('penn-museum-philadelphia','Penn Museum (University Museum)','Philadelphia','pae','civic','standing',39.949,-75.1911,'exact','open','walk','','1899–1929',
  'The University of Pennsylvania\'s museum of archaeology and anthropology, founded in 1887 after the university\'s expedition to Nippur in what is now Iraq. Its building was designed by a team of Philadelphia architects who all taught at the university: Wilson Eyre, Cope and Stewardson and Frank Miles Day. The first part was finished in 1899 to hold the Nippur finds; the rotunda, with the Harrison Auditorium, followed in 1915, the Coxe Egyptian wing in the mid-1920s (Wikipedia gives both 1924 and 1926) and the Sharpe and administrative wings in 1929. An academic wing came in 1971 and a collections wing in 2002.',
  'A rotunda 90 feet across and 90 feet high, courtyards and gardens, a fountain and reflecting pool, glass mosaics, iron gates and stone statuary. Inside, among much else, a 13-ton granite sphinx of Ramesses II and columns from the palace of the pharaoh Merenptah. The Egypt galleries are shut for renovation until December 12, 2026 (the museum\'s page). Brick not checked.',
  'A museum built in stages from 1899 round its rotunda.',
  accn='At 3260 South Street, at 33rd Street, on the University of Pennsylvania campus. Hours from the museum\'s own home page and visit page; closed Mondays and major holidays. Admission charged; fees and parking not checked.',
  hours='Tuesday to Sunday 10 a.m. to 5 p.m.; closed Mondays and major holidays',
  links=[W('Penn Museum'),L('Penn Museum: plan your visit','https://www.penn.museum/visit/plan-your-visit'),L('Penn Museum home page (hours)','https://www.penn.museum/')],
  brick='?',arch='Wilson Eyre; Cope and Stewardson; Frank Miles Day; Charles Klauder',archw='Wikipedia: designed by "Wilson Eyre, Cope & Stewardson and Frank Miles Day"; "Charles Klauder designed the Coxe Memorial Wing".'),
N('lakeside-amusement-park-white-city','Lakeside Amusement Park (White City)','Lakeside','co','amuse','standing',39.78007,-105.05441,'site','open','drive','amusements','1908–',
  'Opened in 1908 as White City by a group led by the Denver brewer Adolph Zang, on about 57 acres beside Lake Rhoda (then West Berkeley Lake). It had a 150-foot Tower of Jewels at the gate, a natatorium, a ballroom, a skating rink, a boat house with a pier and a miniature train station modelled on Denver Union Station, lit by about 100,000 bulbs. Ben Krasner bought it in 1935 and added rides, among them the Cyclone roller coaster of 1940, and Art Deco ticket booths and buildings, many by Richard Crowther with much neon. Wikipedia calls it the oldest amusement park in Colorado still on its first site and the last White City park in the United States.',
  'The 1908 Tower of Jewels and the casino building still stand but are shut to the public, used for storage and offices (Wikipedia); the Cyclone coaster, the miniature train and the Art Deco ticket booths and neon of the Krasner years. Interior not checked.',
  'The last White City still running, with its 1908 tower.',
  accn='At 4601 Sheridan Boulevard; a family-owned, working amusement park. Gate admission or ride tickets; the season, days and times are from the park\'s own calendar for 2026 (closed Tuesdays and on many days, so check it). Parking at the park; fees not checked.',
  hours='Mid-May to early September (2026): weekday evenings from 6 p.m., weekends and holidays from 1 p.m.; closed Tuesdays and some days',
  links=[W('Lakeside Amusement Park'),L('Lakeside Amusement Park: prices, hours and calendar','https://www.lakesideamusementpark.com/')],
  brick='?',arch='Richard Crowther',archw='Wikipedia: "Crowther designed much of the park\'s architectural features during this period" (the Krasner years from 1935).'),
N('rialto-building-kansas-city','Rialto Building (AC Hotel)','Kansas City','kcmo','civic','standing',39.10331,-94.58112,'exact','open','walk','','1910–1911',
  'A thirteen-storey steel-framed office building at Ninth and Grand, built in 1910 and 1911 for the owner Albert Marty after fire destroyed an earlier five-storey Rialto of 1887 on the spot in 1909. The architects, Smith, Rea and Lovitt, went to Chicago to study its skyscrapers first. It was long full of doctors\' offices, with tenants such as Sinclair Oil. It is one of the five skyscrapers of 1907 to 1911 in the East Ninth Street-Grand Boulevard Historic District (Register nomination 2020), and after a $73 million renovation it reopened in 2024 as an AC Hotel.',
  'A U-shaped tower with a light court on the north. Detailed terra cotta on the top floor and ram\'s-head gargoyles and other ornament at the second storey (Clio). The ground floor held shops and a central entrance to a skylit banking lobby. Interior as it is now not checked; brick not checked.',
  'A 1911 skyscraper raised after the first Rialto burned.',
  accn='At 906 Grand Boulevard, now a working hotel (AC Hotel Kansas City Downtown); seen from the street, and the lobby is the hotel\'s. Downtown street parking or garages; not checked.',
  hours='?',
  links=[L('Clio: Rialto Building (1911); AC Hotel (2024)','https://theclio.com/entry/184293'),L('Kansas City Then vs Now: Rialto Building','https://kcyesterday.substack.com/p/rialto-building')],
  brick='?',arch='Smith, Rea and Lovitt',archw='Clio and Kansas City Then vs Now: "the architectural firm of Smith, Rea, and Lovitt".'),
N('mutual-benefit-life-300-broadway-newark','Mutual Benefit Life Insurance Company Building (former Essex Catholic High School)','Newark','njn','civic','standing',40.761111,-74.169444,'exact','view','walk','','1925–1927',
  'The home office of the Mutual Benefit Life Insurance Company, built from 1925 to 1927 to designs by the Newark architects John H. and Wilson C. Ely and finished on April 18, 1927, the company\'s move uptown from Broad Street. The "Knowing Newark" history gives it a cost of $6 million and room for 1,000 employees, with twelve elevator shafts (only six cars were ever put in) and a pneumatic tube system. It was meant as the first part of a larger plan that was never built. It became Essex Catholic High School, which stayed until 1979; it was listed on the National Register in 1983.',
  'Two classical fronts of ashlar limestone, on Broadway and on Second Avenue, with a portico on Second Avenue; the other walls are buff brick. Flat-roofed and E-shaped in plan, with an auditorium and gymnasium in the Summer Avenue wing and a rotunda and bronze elevator doors inside (the Register form). Present use not checked; the building shows on the aerial.',
  'An insurance temple of 1927 that became a Catholic boys\' school.',
  accn='At 300 Broadway, at Second Avenue. Privately owned; present use not checked. Seen from Broadway and Second Avenue.',
  links=[L('Register nomination form (1983)','https://npgallery.nps.gov/GetAsset/9c68f863-9feb-458d-b757-5a06af5220b4'),L('Knowing Newark: Mutual Benefit Life\'s legacy includes buildings of grandeur','https://knowingnewark.npl.org/mutual-benefit-lifes-legacy-includes-buildings-of-grandeur'),W('Essex Catholic High School')],
  brick='no',bcol='buff',arch='John H. Ely; Wilson C. Ely',archw='The Register form (1983): "The architects were John H. and Wilson C. Ely, of Newark".'),
N('founders-hall-athens-state','Founders Hall, Athens State University','Athens','al','civic','standing',34.80616,-86.96593,'exact','view','walk','','1842–1844',
  'The first building of what is now Athens State University, put up by the Methodist Church\'s Tennessee Conference for a female college; the Register form gives 1842 to 1844 and calls it one of the oldest buildings in Alabama built for women\'s higher education. The Athens architect Hiram Higgins designed it in the Greek Revival manner, with an unusual deep recessed porch. In 1892 the pediment and the belfry on it were taken off and a mansard roof put on for third-floor dormitory rooms, and wings were added from 1896 on. It holds the president\'s office and other university offices.',
  'Four Ionic columns set between blind outer bays and heavy square piers, with a balcony behind them at the second floor, under a later mansard roof with dormers. The university\'s catalogue says it also holds a parlour and a chapel; the Muscle Shoals heritage area page says the Altar of the New Testament, a wood carving of New Testament scenes, is kept here. The walls are painted white or cream (Commons picture). Interior visiting not checked.',
  'An 1842 Greek Revival college with a mansard hat.',
  accn='On the Athens State University campus off North Beaty Street. A working university building; seen from the lawn in front. When the altar may be seen was not checked.',
  links=[L('Register record: Athens State College Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/85000254'),L('Register nomination form','https://npgallery.nps.gov/GetAsset/87bcc7e4-aa5b-4034-b053-fd2684befa86'),L('Athens State University catalogue: campus buildings','https://athens.smartcatalogiq.com/en/2025-2026/graduate-catalog/introduction-and-general-information/athens-state-university-campus-buildings'),L('Muscle Shoals National Heritage Area: Founders Hall and the Altar of the New Testament','https://msnha.una.edu/sites-attractions/the-altar-of-the-new-testament-and-founders-hall/')],
  brick='no',bcol='painted',arch='Hiram Higgins',archw='The Register form (1985): "Designed by Hiram Higgins (1802-1874), a prominent local architect".'),
N('tipton-station-sumpter-valley','Tipton Station (Sumpter Valley Railway summit)','Tipton','or','rail','marker',44.65299,-118.41281,'site','public','drive','stations','1904–1947',
  'The summit station of the narrow-gauge Sumpter Valley Railway, at 5,100 feet. Rails reached Tipton from Baker by June 1904, and the agent at its full-sized depot handled supplies and gold for the Greenhorn mining district a few miles north. A sizeable town grew in the woods south of the line, and the railroad built two wyes to turn its helper engines; in winter several engines pushed a wedge plough to keep the line open for the log trains. The railway gave up all but a short yard track in 1947 (Wikipedia).',
  'A Wallowa-Whitman National Forest marker beside Highway 7 near Forest Road 2620 tells the story. Whether anything of the depot, the town or the wyes is left in the woods was not checked.',
  'A snowbound summit depot for gold and logs.',
  accn='On Wallowa-Whitman National Forest land beside Oregon Highway 7 (the Whitney-Tipton Highway), near Forest Road 2620; the marker is on the left travelling west. Pull off where it is safe.',
  links=[L('HMdb: Tipton Station marker','https://www.hmdb.org/m.asp?m=284119'),W('Sumpter Valley Railway')],
  brick='?'),
]
PIN_NOTES={
 'penn-museum-philadelphia':'Wikipedia\'s coordinate for the museum.',
 'lakeside-amusement-park-white-city':'Moved onto the ride grounds between the lake and Sheridan Boulevard, seen on the aerial; Wikipedia\'s coordinate fell on a shopping centre car park about 400 m south-west.',
 'rialto-building-kansas-city':'Address point for 906 Grand Boulevard from the ArcGIS geocoder (PointAddress).',
 'mutual-benefit-life-300-broadway-newark':'The National Register list point for 300 Broadway.',
 'founders-hall-athens-state':'OpenStreetMap building "Founder\'s Hall", 300 North Beaty Street; the point given with the lead fell on a drive about 80 m south-west.',
 'tipton-station-sumpter-valley':'The marker\'s position as HMdb gives it (44 39.179 N, 118 24.769 W).',
}
