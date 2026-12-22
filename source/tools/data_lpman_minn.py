# Historic mansions, Minnesota, Wisconsin, Iowa, Missouri and Kansas: the rows of Wikipedia's list of historic mansions in the
# United States that the Atlas lacked and that still stand. Minnesota 3, Wisconsin 1, Iowa 2, Missouri 2, Kansas 4.
# Read from Wikipedia, the National Register records and forms, and the pages of whoever runs each house.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_minn','label':'Historic mansions, Minnesota, Wisconsin, Iowa, Missouri and Kansas','added':'2026-12-22 17:42'}

PLACES=[
N('james-j-hill-house-st-paul','James J. Hill House','St. Paul','mn','mansion','standing',44.9451,-93.10893,'exact','open','drive','','1889–1891',
  'The railroad builder James J. Hill put up this house on the edge of the bluff above St. Paul, and ran the job himself. He turned down the Tiffany company\'s window designs as "anything but what I want", and in 1889 he dismissed his architects for overriding his orders to the stonecutters and had a Boston firm, Irving and Casson, finish the work. In 1925 four of his daughters bought it and gave it to the Catholic archdiocese, which used it for offices, homes and a teachers\' college until the state historical society took it over in 1978.',
  look='Four stories of heavy, rock-faced red sandstone with a great arched carriage porch, many dormers and tall chimneys, and porches with thick Romanesque columns on the river side. Inside are a reception hall nearly 100 feet long, 22 fireplaces, carved woodwork, a pipe organ and a two-story art gallery lit from the roof. Most of the original furniture was sold in the church years.',
  hook='The railroad baron who fired his own architects halfway through.',
  accn='Run by the Minnesota Historical Society; 240 Summit Avenue. Admission buys a look round the first floor and a 60-minute guided tour of the whole house; regular adult price $15. Free street parking on Summit Avenue and nearby. The days come from the society\'s page, which lists no tours in December.',
  links=[W('James J. Hill House'),['Minnesota Historical Society: James J. Hill House','https://www.mnhs.org/hillhouse'],NR('66000405','Hill, James J., House')],
  conf=None, brick='no', hours='January to November, Thursday to Sunday; last tour 3:30 p.m.', arch='Peabody and Stearns', archw='National Register form: built by Peabody and Stearns of Boston, with Mark Fitzpatrick of St. Paul the supervising architect; Wikipedia: Irving and Casson finished it after Hill dismissed the architects in 1889'),

N('van-dusen-mansion-minneapolis','Van Dusen Mansion','Minneapolis','mn','mansion','standing',44.96393,-93.27975,'exact','view','drive','','1891–1893',
  'George Van Dusen, who built lines of grain elevators along the railroads, had this 12,000-square-foot house begun in 1891. The family sold it in 1940 and it was a string of schools, among them a law school and a business college, before it stood empty from 1987 to 1994 and was stripped by thieves. A buyer took it on in December 1994, two weeks before it was reportedly to be demolished, and restored it. Later owners used it as the showpiece of an investment fraud, for which two men were convicted.',
  look='Pink Sioux quartzite from Luverne, Minnesota, in rough blocks of random size, under dark slate roofs with seven tall stone chimneys, pinnacles and a slender four-story turret with a copper point. The best view is from the northeast, at the corner of LaSalle and Groveland. A matching carriage house stands behind, joined by a 40-foot pink stone wall with an arch. Ten fireplaces, a grand staircase and a mosaic floor are recorded inside.',
  hook='A pink stone castle saved with two weeks to go.',
  accn='Privately owned and hired out for weddings and events; no public tours were found. 1900 LaSalle Avenue, at Groveland. Look from the sidewalk.',
  links=[W('George W. and Nancy B. Van Dusen House'),['City of Minneapolis: Van Dusen Mansion','https://www.minneapolismn.gov/resident-services/property-housing/preservation/landmarks-districts/landmarks/van-dusen-mansion/'],NR('95000607','Van Dusen, George W. and Nancy B., House')],
  conf=None, brick='no', arch='Edgar E. Joralemon', builder='G. H. Hoit and Company', archw='City of Minneapolis landmark page: designed by Edgar E. Joralemon, then a draftsman for the Orff firm; contractor G.H. Hoit & Co.; the National Register form also names Joralemon'),

N('turnblad-mansion-minneapolis','Turnblad Mansion (American Swedish Institute)','Minneapolis','mn','mansion','standing',44.95521,-93.26581,'exact','open','drive','','1903–1908',
  'Swan Turnblad was born in Sweden, took over a Swedish-language newspaper in 1887 and had made it the largest of its kind in the country by 1897. He had this 33-room castle built on six city lots, moved in with his wife and daughter in 1908, and by 1915 was living mostly in an apartment across the street. In 1929 he gave the house, the paper and his collections to found what is now the American Swedish Institute. Wikipedia and the institute say it was finished in 1908; the city gives 1903 to 1910.',
  look='A three-story French-style castle of Indiana limestone, heavily carved, with fossils to be seen in the stone. Inside are 11 tile stoves brought from Sweden, a different design in every room, carved wood, sculpted plaster ceilings and a painted glass window over the grand hall. A large modern museum wing was added beside it in 2012.',
  hook='He built a castle, then moved into an apartment across the street.',
  accn='Run by the American Swedish Institute; 2600 Park Avenue. Admission covers the house and the museum: adults $20. Free parking in the institute\'s lot at 27th Street and Park Avenue. Closed on major holidays. Hours from the institute\'s page.',
  links=[W('Swan Turnblad'),['American Swedish Institute: the mansion','https://asimn.org/visit/mansion/'],['American Swedish Institute: hours and prices','https://asimn.org/visit/hours-prices/'],['City of Minneapolis: Turnblad House','https://www.minneapolismn.gov/resident-services/property-housing/preservation/landmarks-districts/landmarks/swan-turnblad-house/']],
  conf='mixed', brick='no', hours='Tuesday to Sunday 10 a.m. to 4 p.m., Thursday to 8 p.m.; closed Monday', arch='Boehme and Cordella', archw='The American Swedish Institute\'s page and the City of Minneapolis both name Christopher Boehme and Victor Cordella; the city adds that Herman Schlink did the exterior carving and the plaster'),

N('holway-house-la-crosse','Holway House (Castle La Crosse)','La Crosse','wi','mansion','standing',43.80915,-91.23504,'exact','view','drive','','1891–1892',
  'First designed in 1891 as a frame Queen Anne house for the lumber baron Nymphus B. Holway, then faced in stone a year later, which gave it its castle look. Holway died before it was finished, and his widow Jessie lived there until the 1920s. The Catholic diocese bought it as the bishop\'s house and kept it for decades; it was cut into apartments and has since been put back into one house.',
  look='Three and a half stories of rough-faced stone, which a local tour calls limestone, with a round tower at one end, a cone-topped bay at the other corner, a round-arched stone porch and small knobbed turrets. The state calls it the only mansion left in La Crosse with a strong Romanesque look. It stands among other lumber-era houses on Cass and King Streets. Interior not checked.',
  hook='A wooden house that put on a stone coat and became a castle.',
  accn='Privately owned; 1419 Cass Street. The state tourism office lists it as a bed and breakfast for guests who book. The inn\'s own page was not read, so ask before you count on going in. Otherwise look from the sidewalk.',
  links=[['Wisconsin Historical Society: 1419 Cass Street','https://wisconsinhistory.org/Records/Property/HI29814'],['SAH Archipedia: Cass and King Street district','https://sah-archipedia.org/buildings/WI-01-LC4'],['Footsteps of La Crosse: Cass and King tour (PDF)','https://www.footstepsoflacrosse.org/pdfs/Cass%20and%20King%20tour.pdf'],['Travel Wisconsin: Castle La Crosse','https://www.travelwisconsin.com/listing/castle-la-crosse/17011/']],
  conf=None, brick='no', arch='Stoltze and Schick', archw='Wisconsin Historical Society and SAH Archipedia: Gustave Stoltze and Hugo Schick of La Crosse'),

N('fred-b-sharon-house-davenport','Fred B. Sharon House','Davenport','ia','house','standing',41.52764,-90.56708,'exact','view','drive','','1891',
  'Home of Fred B. Sharon, a New York schoolteacher who came to Davenport in 1882 to publish a Catholic newspaper with his brother and ran it alone for nearly fifty years after the brother died. The paper went to the Davenport diocese in 1936. The house stands in what the Register form calls the traditional Irish neighborhood, and its mansard-roofed style was already old-fashioned when it went up.',
  look='A brick house with a tower at the center, steep flared mansard roofs and a wrought iron railing along the roof edge that the Register form calls particularly noteworthy. When it was surveyed in 1981 all the brick was under paint of one color. The front porch is a copy of the original. Interior not checked.',
  accn='Private home, not open; 728 Farnam Street. Look from the sidewalk.',
  links=[W('Fred B. Sharon House'),NR('83002503','Sharon, Fred B., House')],
  conf=None, brick='?'),

N('peirce-mansion-sioux-city','Peirce Mansion','Sioux City','ia','mansion','standing',42.52097,-96.40266,'exact','open','drive','','1891–1893',
  'Built for John Peirce, who made his money in Sioux City land and railroads. In 1900 he put the house up as the prize in a national lottery and sold about 40,000 tickets at a dollar each. A man from Vinton, Iowa was announced as the winner, but the deed had been made out to a New York thread maker a week before the drawing: it was fixed. The house later held student nurses, then the city museum from about 1960 to 2011.',
  look='Walls of South Dakota quartzite in the Romanesque style. The museum has been restoring it to its Victorian look since it moved downtown in 2011. The museum counts 21 rooms, Wikipedia 23.',
  hook='Forty thousand people paid a dollar for a chance at this house, and the draw was rigged.',
  accn='Owned by the Sioux City Public Museum; 2901 Jackson Street, at 29th. Open only for the museum\'s quarterly open houses, private hire and events. Check its events page for the next date.',
  links=[W('Peirce Mansion'),['Sioux City Public Museum: Peirce Mansion','https://siouxcitymuseum.org/peirce-mansion'],['Sioux City Public Museum: mansion history','https://siouxcitymuseum.org/peirce-mansion-history']],
  conf='mixed', brick='no', hours='Quarterly open houses only; dates on the museum\'s events page', arch='Charles P. Brown', builder='Hansen Brothers', archw='The museum\'s history page: the architect was Charles P. Brown, who also designed the 1890 Corn Palace; Wikipedia lists the builder as Hansen Bros.'),

N('wyeth-tootle-mansion-st-joseph','Wyeth-Tootle Mansion','St. Joseph','mo','mansion','standing',39.76472,-94.8461,'exact','open','drive','','1879',
  'William Wyeth grew a small store into a hardware company and a saddle factory, and in 1879 had this 43-room house built to look like the castles on the Rhine. He sold it in 1887 to Kate Tootle, a merchant\'s widow, who brought in the New York firm of Pottier and Stymus to redo the rooms. After her son died in 1946 a brewing company and the museum split the price, and it became the city\'s museum.',
  look='The front is native sandstone with a turret on the north side; the kitchen and servants\' wing behind is plain brick, and the city says more than a million bricks went into the house. Inside are parquet floors that change from room to room, walnut woodwork, hand-painted ceilings and imported stained glass. The first floor is partly restored, and upstairs is an exhibit on the architect, who designed much of the city.',
  hook='A Rhine castle in front, a million bricks behind.',
  accn='Run by the St. Joseph Museums; 1100 Charles Street, at 11th. Adults $12. Closed on holidays and sometimes for private events. Few parts are step-free. Hours from the museum\'s page.',
  links=[['St. Joseph Museums: Wyeth-Tootle Mansion','https://stjosephmuseum.org/wyeth-tootle-mansion'],['St. Joseph Museums: hours and admission','https://www.stjosephmuseum.org/hours-and-admission'],['City of St. Joseph: Wyeth Tootle Mansion','https://mo-stjoseph.civicplus.com/521/Wyeth-Tootle-Mansion']],
  conf=None, brick='?', hours='April to October, Friday and Saturday 10 a.m. to 4 p.m.; groups of ten or more by appointment', arch='Edmond Jacques Eckel', archw='The St. Joseph Museums and the City of St. Joseph both name E. J. Eckel'),

N('samuel-cupples-house-st-louis','Samuel Cupples House','St. Louis','mo','mansion','standing',38.63674,-90.23578,'exact','open','walk','','1888–1890',
  'Samuel Cupples was sent to St. Louis in 1851 to open a branch of a woodenware business and grew rich on it. His purple stone house is now surrounded by Saint Louis University, which bought it in 1946 for $50,000 and used it as a student center, with a bowling alley and a bar in the basement. A Jesuit, Maurice McNamee, was given the job of restoring it in 1973, and it has been a museum since.',
  look='Purple Colorado sandstone on a base of pink Missouri granite, with carved beasts and dwarfs clinging to the gutters and downspouts. Inside are English oak floors, carved wood panels with Celtic patterns, a minstrels\' gallery with stained glass, and a collection of Art Nouveau and Art Deco glass. The basement is an art gallery.',
  hook='A purple stone mansion that once had a bowling alley for students.',
  accn='Owned by Saint Louis University and free to enter; 3673 West Pine Mall, a walkway through the campus. It has no lot: paid two-hour parking on Lindell, or the Laclede Garage at $2 an hour. Shut on December 25 and 31. Hours from the university\'s page.',
  links=[W('Samuel Cupples House'),['Saint Louis University: visiting Cupples House','https://www.slu.edu/cupples-house/visits.php'],['Saint Louis University: architecture and design','https://www.slu.edu/cupples-house/about/architecture-and-design.php'],NR('76002260','Cupples, Samuel, House')],
  conf=None, brick='no', hours='Tuesday to Saturday 11 a.m. to 4 p.m.; closed all of January', arch='Thomas B. Annan', archw='Saint Louis University\'s page and the National Register record'),

N('lebold-mansion-abilene','Lebold Mansion','Abilene','ks','mansion','standing',38.91568,-97.22367,'exact','open','drive','','1880–1881',
  'The banker Conrad Lebold, part owner of the Abilene townsite, built this house over the dugout where the town\'s first settlers, the Herseys, had lived. A history of 1883 called it the finest dwelling west of Topeka. He was bankrupt by 1889, with 322 creditors on the court\'s list. It was later a home for young working women, by some accounts an orphanage, and apartments, and was a house museum from 1973 to 2010.',
  look='Rough limestone blocks in even rows with smooth stone at the corners, stone brackets under the eaves and a square tower that rises nearly two stories above the roof. A newspaper of the day said the brown stone came from Russell County and the white trim from Ellis County. The Herseys\' dugout is kept in the basement and is shown on tours. Parquet floors and the staircase survive.',
  hook='The town\'s first home is still there, in the basement.',
  accn='A private home whose owner gives tours by appointment and on days listed on the house\'s own calendar; about two hours, with a donation of $15 asked. 106 North Vine Street: park in front on Vine Street. There are stairs to every floor. Do not go up without a booking.',
  links=[W('Lebold Mansion'),['Lebold Mansion','http://leboldmansion.com/'],NR('73000751','Lebold, C. H., House')],
  conf=None, brick='no', hours='Tours by appointment, or on the days listed on the house\'s calendar page', builder='Hallock', archw='National Register form: an 1880 newspaper said a builder named Hallock had the contract; the architect is unknown'),

N('johnson-house-lindsborg','Johnson House','Lindsborg','ks','house','standing',38.57378,-97.67885,'exact','view','drive','','1887',
  'Built for the merchant Dan Johnson, starting in April 1887 by the newspapers of the day and finished that summer. The town took pride in it, and putting up such a house seems at times to have been seen as a merchant\'s duty. It was split into two apartments around 1930 and rented for years, then bought as a private home again in 1995.',
  look='A two-story brick house with a nearly upright mansard roof on wide bracketed eaves, a many-sided bay that runs up into a wooden cupola above the flat roof, and a one-story porch round two sides. The brick was painted white when the Register form was written. The trim was made in Lindsborg, by the form\'s account. Pocket doors and the old staircase were still inside when it was put up for sale in 2019.',
  accn='Private home, not open; 226 West Lincoln Street. Look from the sidewalk.',
  links=[W('Johnson House (Lindsborg, Kansas)'),NR('98000251','Johnson House'),['National Register form: D. Johnson House','https://npgallery.nps.gov/GetAsset/e466484d-b699-4bb3-8ee1-4d63ce3a6fac'],['The Old House Life: the Johnson House','https://theoldhouselife.com/2019/12/18/the-johnson-house-circa-1887-located-in-kansas-289000']],
  conf=None, brick='no', bcol='painted'),

N('red-rocks-emporia','Red Rocks (William Allen White House)','Emporia','ks','mansion','standing',38.4096,-96.17548,'exact','open','drive','','1887–1889; rebuilt 1920–1921',
  'The home of the newspaper editor William Allen White from 1899 until he died in 1944; five presidents were guests here. A judge had begun it in the late 1880s and lost his money before it was done. In 1920 a fire took the roof and the top floor. White had already asked Frank Lloyd Wright for a new design and found it too modern, so Wight and Wight of Kansas City rebuilt the house, keeping much of Wright\'s plan. Sources put the start at 1887 or April 1888, and one says the house was built in 1889.',
  look='A first story of bright red Colorado sandstone, which gave the house its name, with red pressed brick, stucco and wood strips above in the Tudor style. The garden has a pergola and pond from Wright\'s ideas. Next door is the brick and stone house White built for his mother in 1903 or 1904.',
  hook='He turned down Frank Lloyd Wright for being too modern.',
  accn='A state historic site run by the Kansas Historical Society; 927 Exchange Street, at East 10th Avenue. It shuts for the winter: the society\'s page says it closed October 4, 2026 and opens again in April 2027. Closed on state holidays. Any fee was not on the page read.',
  links=[W('Red Rocks State Historic Site'),['Kansas Historical Society: Red Rocks','https://www.kansashistory.gov/p/red-rocks-home-of-the-william-allen-white-family/19569'],['Kansapedia: Red Rocks','https://www.kansashistory.gov/kansapedia/red-rocks-state-historic-site/11952'],['Red Rocks architecture brochure (PDF)','https://www.kansashistory.gov/places/white/pdfs/brochure_architecture.pdf']],
  conf='mixed', brick='some', bcol='red', hours='April to early October: Wednesday to Saturday 10 a.m. to 5 p.m., Sunday 1 to 5 p.m.; closed in winter', arch='Wight and Wight', archw='Kansas Historical Society: Wight and Wight of Kansas City designed the 1920-1921 rebuilding, keeping much of a plan by Frank Lloyd Wright; the first architect is not named'),

N('cedar-crest-topeka','Cedar Crest (Kansas Governor\'s Residence)','Topeka','ks','mansion','standing',39.06593,-95.74684,'exact','view','drive','','1928–1929',
  'A newspaper publisher, Frank MacLennan, bought 244 acres on a hill above the Kansas River in 1928 and had this French-looking house built, but lived in it only a few years before he died in 1933. His widow left it to the state in 1955 on condition that it house the governor, and governors have lived here since 1962. A thistle is carved above the front door, and printers\' marks are cut into the library panels.',
  look='A symmetrical front centered on a three-story tower, under a Pennsylvania slate roof. The walls are stone and brick covered with stucco, painted white in 1975, with bare stone at the corners, the base and the ground-floor windows. The land around it is MacLennan Park, with a two-mile limestone path, dirt trails, ponds and a view of the river valley.',
  accn='State property and the governor\'s home: the historical society\'s page says tours are not currently available. See it from the park. A Topeka trails guide puts one trail lot on the west side of the house and others on the south side of the park, on 6th west of Fairlawn. How close you may walk to the house was not confirmed; keep to the paths.',
  links=[W('Cedar Crest (mansion)'),['Kansas Historical Society: Cedar Crest','https://www.kansashistory.gov/p/cedar-crest-governor-s-residence/20693'],['Visit Topeka: trails guide','https://www.visittopeka.com/blog/post/topeka-trails-guide/'],['National Register form: Cedar Crest','https://npgallery.nps.gov/GetAsset/a0fb2174-35f5-44eb-9475-12d5a32f2cc3']],
  conf=None, th=[39.06593,-95.74769], thn='Trail lot west of the house, Cedar Crest Road', brick='no', arch='Wight and Wight', archw='National Register form and SAH Archipedia: William Drewin Wight, of the Kansas City firm Wight and Wight'),
]

PIN_NOTES={
'james-j-hill-house-st-paul':'OpenStreetMap point for the James J. Hill House; on the aerial it is on the big dark roof below Summit Avenue.',
'van-dusen-mansion-minneapolis':'OpenStreetMap point for the Van Dusen Mansion; on the aerial it is on the steep-roofed house at LaSalle and Groveland.',
'turnblad-mansion-minneapolis':'OpenStreetMap has the institute as a whole; the pin was moved north on the aerial to the turreted mansion on Park Avenue.',
'holway-house-la-crosse':'OpenStreetMap point for the inn at 1419 Cass Street; on the aerial it is on a large house north of Cass Street.',
'fred-b-sharon-house-davenport':'Address point for 728 Farnam Street, moved about 20 m west on the aerial to the flat-topped roof at that corner; the house itself was not told apart by anything but its place and roof.',
'peirce-mansion-sioux-city':'OpenStreetMap outline of the mansion, moved a few meters on the aerial to the roof seen through trees at Jackson and 29th.',
'wyeth-tootle-mansion-st-joseph':'OpenStreetMap point for the museum; on the aerial it is on the large pale-roofed building at 11th and Charles.',
'samuel-cupples-house-st-louis':'Wikipedia coordinate; on the aerial it is on the many-gabled reddish house in the middle of the campus.',
'lebold-mansion-abilene':'Address point for 106 North Vine, moved about 30 m north-west on the aerial to the house with a square tower that faces Vine Street.',
'johnson-house-lindsborg':'Address point for 226 West Lincoln, which fell at the street; moved about 30 m on the aerial to the flat-topped house set back on the lot. The Wikipedia coordinate is 800 m north and wrong for this address.',
'red-rocks-emporia':'OpenStreetMap area of the state historic site; on the aerial it is on the main house south of 10th Avenue.',
'cedar-crest-topeka':'OpenStreetMap point for the mansion; on the aerial it is on the slate-roofed house at the head of the loop drive, with the trail lot to its west.',
}
