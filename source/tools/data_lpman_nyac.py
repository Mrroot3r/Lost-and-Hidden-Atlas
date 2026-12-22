# Historic mansions, New York (part 3): rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked,
# Glen Cove to Lloyd Harbor by town, with Harriman and Irvington.
# Read from Wikipedia, the National Register form of the U.S. Merchant Marine Academy Historic District, and the pages of New York
# State Parks, Nassau County, Bailey Arboretum, Hofstra University, the Open Space Institute, the Morse Museum, the Park Service,
# the Huntington Historical Society, the villages of Lloyd Harbor, Irvington and Great Neck Estates, Hudson Valley Ruins and others.
from data_b import N
from data_ma import W

BATCH={'key':'lpman_nyac','label':'Historic mansions, New York (part 3)','added':'2026-12-22 16:17'}

USMMA=['National Register nomination: U.S. Merchant Marine Academy Historic District (PDF)','https://npgallery.nps.gov/GetAsset/7dbe888e-8775-4cf3-8ea6-8ae1bdef67c3']
LIST=W('List of historic mansions in the United States')
KP='Inside the grounds of the U.S. Merchant Marine Academy, a federal service academy, 300 Steamboat Road, Kings Point. No page of the academy could be read, so whether visitors are let through the gate was not checked: ask the academy before you go. '

PLACES=[
N('bogheid-glen-cove','Bogheid (Cashelmara)','Glen Cove','nyc','mansion','standing',40.89365,-73.62278,'exact','view','drive','','1937–1938',
  'Helen Porter Pryibil, daughter of a partner in J. P. Morgan and Company, had this French manor house built to plans by Delano and Aldrich where her father\'s earlier house of the same name had stood until 1930. Wikipedia dates it 1938; a 2021 auction notice says 1937. She sold the 120-acre estate to the City of Glen Cove, which made it a golf course, and kept the use of the house until she died in 1969. It was later a company conference center, then stood vacant and decaying, and was on a list of endangered historic places in 2010. It was sold again in July 2021 to a buyer who planned to restore it.',
  look='A long house with a very large indoor tennis building joined to one end, standing by itself among the fairways of the city golf course above Long Island Sound. The 2021 auction notice also lists a bowling alley and a tavern room inside. Interior not open.',
  hook='A Gold Coast manor with its own indoor tennis hall, marooned in the middle of a city golf course.',
  accn='A private house at 1 Lattingtown Road, not open. The golf course round it belongs to the City of Glen Cove. How much shows from the road was not checked, and neither was how far the restoration has got; stay off the drive.',
  links=[W('Bogheid'), ['duPont Registry: Cashelmara, up for auction, June 2021','https://news.dupontregistry.com/the-lifestyle/real-estate/home-of-the-day-cashelmara-the-great-gatsby-era-estate-is-up-for-auction/']],
  conf='mixed', brick='?', arch='Delano and Aldrich', archw='Wikipedia: designed by Delano and Aldrich in the French manor style'),

N('rynwood-old-brookville','Rynwood (Villa Banfi)','Old Brookville','nyc','mansion','standing',40.83075,-73.59576,'exact','ask','drive','','1927–1928',
  'Samuel Salvage, called the father of rayon in America, named this 60-room house for his wife Katherine, "Ryn" for short. Roger Bullard designed it as a Cotswold manor and Ellen Biddle Shipman laid out the gardens. Salvage opened it in 1928 with a $30,000 housewarming for 1,500 people, the British ambassador among them. After he died in 1946 it changed hands and decayed until the wine importers Banfi bought it in 1979, spent three years restoring it as their headquarters and planted a vineyard. They sold it in 2019 to a company that planned a private club.',
  look='A rambling Cotswold-style house with walled gardens at one end, set deep in trees. Wikipedia describes stone archways, leaded glass, oak paneling, beamed ceilings and 17 fireplaces, and lanterns, hinges and a weathervane made by the blacksmith Samuel Yellin. Interior not open.',
  hook='A rayon king\'s Cotswold manor that became the headquarters of an Italian wine company.',
  accn='Private, at 1111 Cedar Swamp Road; the house stands well back in woods and should not be expected to show from the road. Whether the club planned in 2019 has opened was not checked. Ask before going up the drive.',
  links=[W('Rynwood')], conf=None, brick='?', arch='Roger Bullard', archw='Wikipedia: designed by architect Roger Bullard for Samuel Agar Salvage'),

N('great-neck-estates-village-hall','Great Neck Estates Village Hall (Atwater house)','Great Neck Estates','nyc','house','standing',40.79026,-73.73201,'exact','view','drive','','1913',
  'The village hall of Great Neck Estates is a private house put to public use: it was the home of John Jacob Atwater, and the plaza in front still has his name. Wikipedia\'s list of historic mansions says it was built in 1913 for Frank and Isabel Crowell and sold to Atwater in 1920; no second source for those dates was found. A plaque was put up in it in 1981 for the village\'s 70th anniversary.',
  look='A house among houses, with the village parking beside it. The list of mansions calls it Dutch Colonial Revival. Interior not checked.',
  accn='Village Hall, 4 Atwater Plaza (also mapped as 4 Gateway Drive), a working village office; its office hours were not found. Look from the street.',
  links=[W('Great Neck Estates, New York'), LIST, ['Village of Great Neck Estates','https://greatneckestates-ny.gov']],
  conf='mixed', brick='?'),

N('westbrook-great-river','Westbrook (Bayard Cutting Arboretum manor house)','Great River','nyc','mansion','standing',40.73574,-73.16246,'exact','open','drive','','1886',
  'William Bayard Cutting, a New York lawyer and financier, bought land on the Connetquot River in 1884 and had Charles C. Haight design him this great rambling country house in 1886; the grounds were planned by Frederick Law Olmsted. In 1895 Cutting and his brother laid out a golf course here that is called the first private one in the United States. His widow and daughter gave the estate to the public as an arboretum, "to provide an oasis of beauty and quiet".',
  look='Many gables and tall chimneys over a lawn running down to the river. Inside, the rooms are kept with furnishings of the time: heavy oak, imported fireplaces, and stained glass by Louis Comfort Tiffany, with a Tiffany fireplace in the breakfast room. Sources count 60 or 68 rooms. The gatehouse at Montauk Highway and Great River Road was thatched with heather shipped from Scotland.',
  hook='A Tiffany-glass country house you can walk into, on a river lawn planned by Olmsted.',
  accn='Bayard Cutting Arboretum State Park. The state charges $8 a car daily in summer and on weekends and holidays in spring and fall. Guided house tours are seasonal, $15 for adults and $7 for children under 12, at most 15 people: call 631-581-1002 ahead. The Hidden Oak Cafe is open the same days. Closed Mondays except summer holidays.',
  links=[W('Westbrook, Suffolk County, New York'), W('Bayard Cutting Arboretum State Park'), ['New York State Parks: Bayard Cutting Arboretum','https://parks.ny.gov/visit/state-parks/bayard-cutting-arboretum-state-park'], ['National Register record: Bayard Cutting Estate','https://npgallery.nps.gov/AssetDetail/NRIS/73001271'], ['Fire Island News: Bayard Cutting Arboretum','https://www.fireislandnews.com/communities/bay-shore/great-spaces-bayard-cutting-arboretum-rvpjc/']],
  conf=None, th=[40.73723,-73.16254], thn='Arboretum visitor parking', brick='?', hours='Manor house Tuesday to Sunday, 9 a.m. to 5 p.m. April to October, to 4 p.m. from November; closed in February',
  arch='Charles C. Haight', archw='National Register record: architects Charles Haight and Frederick Law Olmsted (the grounds)'),

N('arden-house-harriman','Arden House','Harriman','midh','mansion','standing',41.29670,-74.11860,'exact','ask','drive','','1905–1909',
  'The railroad magnate Edward H. Harriman blasted a 50-acre shelf out of a mountaintop for this house, and used the stone to build it. To get men and materials up he put in a cog railway straight up the slope, in place of the three-mile carriage road. Carrere and Hastings designed it, and Harriman insisted on American artists and craftsmen throughout. He moved in during the summer of 1909 and was dead by September. It was a Navy convalescent hospital in the Second World War and was given to Columbia University in 1948 or 1950 (the accounts differ), which used it as what is called the country\'s first conference center. It is a National Historic Landmark.',
  look='A 100,000-square-foot stone house round a courtyard, its copper roofs gone green, on a 1,300-foot summit with walled terraces below. Inside, not open to the public, are murals by Barry Faulkner, a fountain by Charles Rumsey, and a marble fireplace with a caricature of the architect Thomas Hastings carved on it.',
  hook='Harriman built his mountaintop palace with a cog railway and lived in it for a few months.',
  accn='Private: owned since 2011 by the nonprofit Research Center on Natural Conservation, and used as a conference center with guest rooms, at the top of Arden House Road off NY 17. Wikipedia says it is not open to the public. Whether it takes guests now was not checked: ask before going up.',
  links=[W('Arden (estate)'), ['American Aristocracy: Arden House','https://americanaristocracy.com/houses/arden-house'], ['Open Space Institute: purchase of Arden House, 2007','https://www.openspaceinstitute.org/news/the-open-space-institute-purchases-arden-house-and-450-acres-from-columbia-university']],
  conf='mixed', brick='?', arch='Carrère and Hastings', archw='Wikipedia: Harriman hired Carrère and Hastings to design Arden House'),

N('hofstra-hall-hempstead','Hofstra Hall (The Netherlands)','Hempstead','nyc','mansion','standing',40.71409,-73.60035,'exact','view','walk','','1903–1904',
  'William Hofstra, a lumber man of Dutch descent, and his wife Kate bought 15 acres in Hempstead in 1903 and built this house to retire to, naming it The Netherlands. Both of them died in it. Kate Hofstra left the house and a trust in her husband\'s memory, and the trustees used it to found a branch of New York University in 1935; it grew into Hofstra University. At first every office, the cafeteria and the student lounges were in the house.',
  look='The old house in the middle of the south campus, wrapped in trees and later buildings, facing a lawn. The university\'s library says Mrs. Hofstra kept her 27 cats in a heated outbuilding behind it, and that dances, pep rallies and plays were held on the back porch. Interior not checked.',
  hook='The house a whole university grew out of, and once home to 27 cats with their own heated building.',
  accn='On the south campus of Hofstra University, south of Hempstead Turnpike. A university office building: look from the campus paths. The lots nearest it are marked for permit holders, and the campus rules for visitors were not checked.',
  links=[W('William S. Hofstra'), ['Hofstra University Library: interesting facts about the buildings (PDF)','https://www.hofstra.edu/pdf/library/libspc-archives-hu-buildings-interesting-facts.pdf'], W('Hofstra University')],
  conf=None, brick='?', arch='H. Craig Severance; H. Wellington Ward', archw='Hofstra University Library fact sheet names both as architects; Wikipedia names Severance alone'),

N('beltzhoover-teahouse-rochroane-irvington','Beltzhoover Teahouse, last of Rochroane Castle','Irvington','hud','mansion','standing',41.02939,-73.85804,'exact','ask','walk','','1902–1905',
  'Melchior Beltzhoover, an oil and cotton millionaire and village president, had the local architect Arthur J. Manning build him a castle here, finished in 1905 and named Rochroane. Later owners called it Grey Towers, and in the end it was Halsey\'s Castle, after Benjamin Halsey, who bought it in 1927. It burned in 1977, not long after developers bought it, and was pulled down. Its Tiffany window had been taken out first and is now in the Corning Museum of Glass. The teahouse on the pond was left, and volunteers restored it between 1994 and 1997.',
  look='A small stone teahouse on a point in Halsey Pond: an open six-sided tower with Gothic-arched windows, and a flat stone terrace over a barred lower room. You can stand in the tower and on the terrace. Elsewhere on the old estate Hudson Valley Ruins found a stone bridge, a dam, bits of a fountain and foundations in the woods; some pieces are now in private back yards.',
  hook='The castle burned in 1977. Its teahouse still stands on the pond.',
  accn='In Halsey Pond Park, owned by the Village of Irvington, open sunrise to sunset, dogs on a leash. A hiking site said in 2020 that the park is for village residents only, while the village pages read here do not say so: ask the Irvington Recreation and Parks Department first. Paths come in from the ends of Havemeyer Road and Hamilton Road, with a few marked spaces at each; a half-mile path goes round the pond.',
  links=[['Hudson Valley Ruins: Halsey Teahouse','https://www.hudsonvalleyruins.org/yasinsac/irvington/halsey.html'], ['Mark History Donovan: Halsey\'s Castle and its end in 1977','https://markhistorydonovan.blogspot.com/2021/02/halseys-castle-its-demise-in-1977.html'], ['Village of Irvington code: parks','https://ecode360.com/11799132'], ['Scenes from the Trail: Halsey Pond Park, 2020','https://scenesfromthetrail.com/2020/04/26/halsey-pond-park/']],
  conf='mixed', brick='?', arch='Arthur J. Manning', archw='Hudson Valley Ruins and Mark History Donovan both name A. J. Manning of Irvington as architect of the castle'),

N('wiley-hall-forker-house-kings-point','Wiley Hall (Forker House, the Bendel and Chrysler mansion)','Kings Point','nyc','mansion','standing',40.81214,-73.76268,'exact','view','drive','','1916',
  'Henri Bendel, who made his name selling fashion in New York and brought Coco Chanel to American customers, had this house built in 1916 by the architect of his 57th Street store. He sold it in 1923, and Walter Chrysler, founder of the car company, came next; his family called it Forker House. The government bought it in 1942 for the new Merchant Marine Academy, which set its barracks and classrooms in a ring round it.',
  look='A Beaux-Arts mansion of reinforced concrete under stucco, with columns, balustrades and Palladian windows, looking down terraces to Long Island Sound. In front is the pool Chrysler added, with a statue of the sea goddess Amphitrite and small frogs round her. Inside are a two-story entrance hall, carved and painted ceilings and a music room that is now a classroom; the basement swimming pool is offices.',
  hook='Built for the man behind Bendel\'s, lived in by the man behind Chrysler, now the front office of the Merchant Marine Academy.',
  accn=KP+'The house faces the Sound and can be seen from the water.',
  links=[USMMA, W('United States Merchant Marine Academy')], conf=None, brick='no',
  arch='Henry Otis Chapman', archw='National Register nomination: "It was designed by Henry Otis Chapman as a two-story residence with a full-height basement"'),

N('land-hall-claralea-kings-point','Land Hall (Claralea)','Kings Point','nyc','mansion','standing',40.81078,-73.76290,'exact','ask','drive','','c. 1920',
  'Sidney March had this house, first called Claralea, about 1920 in the seaside development of Grenwolde. The comedian Ed Wynn paid $250,000 for it in 1925: 24 rooms, nine baths and a five-car garage. Two years later it belonged to the hotel man Ellsworth Statler, who remodeled it and died in 1928, and in 1929 it was bought by Nicholas Schenck, head of Loew\'s and through it of MGM, who added a private theater and an 80-foot swimming pool against the seawall. It has been part of the Merchant Marine Academy since the 1940s.',
  look='A large two-story Italian Renaissance house, stucco under a wide hipped roof of green clay tile that stands out from everything round it. The academy uses it for cadets\' recreation. Interior not open.',
  hook='Home in turn to a vaudeville clown, a hotel king and the head of MGM.',
  accn=KP+'It stands behind the academy buildings, so do not count on seeing it from the street.',
  links=[USMMA, W('United States Merchant Marine Academy')], conf=None, brick='no'),

N('melville-hall-meighan-kings-point','Melville Hall (Pittman and Meighan house)','Kings Point','nyc','mansion','standing',40.81026,-73.76302,'exact','ask','drive','','1920s',
  'The silent film star Thomas Meighan, said to be earning $10,000 a week in 1925, bought this waterfront place from Trabue Pittman of St. Louis in November 1923. Whether he kept the Pittmans\' house is not known: the National Register nomination thinks it likely that he replaced it, because his own agent said in 1942 that the house "was originally built by Thomas Meighan", while Wikipedia\'s list of mansions dates it 1916. Meighan\'s parties here were part of the Great Neck set that F. Scott Fitzgerald knew.',
  look='A large two-story Mediterranean house of stucco with a hipped roof of mixed Spanish tile. The academy made it an officers\' club in the 1950s and later wrapped a one-story ballroom round the water side; it is now for meetings and conferences.',
  hook='A silent film star\'s party house from the Great Gatsby years.',
  accn=KP+'It stands near the shore at the south end of the grounds.',
  links=[USMMA, LIST], conf='mixed', brick='no'),

N('quarters-a-bryan-house-kings-point','Quarters A (Joseph Bryan house)','Kings Point','nyc','house','standing',40.80993,-73.76272,'exact','ask','drive','','c. 1915',
  'One of the first houses of Grenwolde, a private seaside development of the 1910s that was advertised to New Yorkers who wanted a country place and could not afford an estate. Mrs. C. H. Smithers had it built, and Architecture magazine showed it in June 1915. Joseph Bryan, a financier, owned it in the 1920s and Charles Neiley, of the American Tobacco Company, in the 1930s. The government took it over in 1943 as the home of the Merchant Marine Academy\'s superintendent.',
  look='A large Dutch Colonial house a story and a half high, of brick painted white under a slate roof, with long shed dormers. Its brick garage, with a greenhouse on one side, stands nearby and is staff quarters too. Interior not open.',
  accn=KP+'It is a residence: keep your distance.',
  links=[USMMA, LIST], conf=None, brick='no', bcol='painted',
  arch='Caretto and Forster', archw='National Register nomination: "was designed by Caretto & Forster and completed at the latest by 1915"'),

N('quarters-c-vreeland-house-kings-point','Quarters C (Walter J. Vreeland house)','Kings Point','nyc','house','standing',40.81125,-73.75917,'site','ask','drive','','1914',
  'Walter Vreeland was president of the company that laid out Grenwolde, and he owned this house in 1914, when Architectural Record published it. He lived elsewhere in Kings Point, so the National Register nomination takes it for a model house, built to show buyers what an English cottage by the Sound could look like. It later belonged to the Friedman family and a trust company before the Merchant Marine Academy took it in.',
  look='Two and a half stories, the ground floor of brick painted white and the upper floors half-timbered with stucco. The roof is shingle made to look like English thatch: it curls round over the edges of the gables. Interior not open.',
  hook='A show house with a shingle roof pretending to be thatch.',
  accn=KP+'It is staff housing on the Grenwolde Drive edge of the grounds: keep your distance.',
  links=[USMMA, LIST], conf=None, brick='no', bcol='painted',
  arch='Caretto and Forster', archw='National Register nomination: "was designed by Caretto & Forster", from Architectural Record, 1914'),

N('bonnie-blink-phipps-great-neck','Bonnie Blink (Phipps Administration Building)','Great Neck','nyc','mansion','standing',40.76531,-73.70281,'exact','view','drive','','1916–1919',
  'Henry Phipps, Andrew Carnegie\'s boyhood friend and partner in steel, bought 89 acres here in 1916 and had Horace Trumbauer design a 39-room house, finished in 1919. The name is Scots for "pretty view". Phipps died in 1930 and his wife Anne in 1934. During the Second World War the house took in evacuated British children. In 1949 the family gave it, with nine acres, to the Great Neck schools, which later built two schools on the rest of the land.',
  look='A big Georgian Revival house of brick with a columned portico, now the school district\'s offices. Interior not checked.',
  hook='Carnegie\'s partner\'s country house, now where a school district does its paperwork.',
  accn='The Phipps Administration Building of the Great Neck public schools, 345 Lakeville Road, beside the South High and Middle Schools. Working school offices on school grounds: look from Lakeville Road, and do not walk the grounds in school hours.',
  links=[W('Henry Phipps Jr.'), ['Schoolfield Country House: the Phipps family and their Long Island estates','https://www.schoolfieldcountryhouse.com/the-house/2020/4/1/the-phipps-family-and-their-fabulous-long-island-estates'], ['The Southerner: the rich history of South\'s estate','https://shssoutherner.org/7392/features/the-rich-history-of-souths-estate']],
  conf=None, brick='?', arch='Horace Trumbauer', archw='Schoolfield Country House: Horace Trumbauer designed the 39-room manor house'),

N('munnysunk-bailey-arboretum-lattingtown','Munnysunk (Bailey Arboretum manor house)','Lattingtown','nyc','house','standing',40.88685,-73.58540,'exact','open','drive','','early 1800s; altered from 1912',
  'Frank Bailey had a large real estate business in Brooklyn, headed a title insurance company there, and called his summer place Munnysunk. He bought the old farm in 1911 or 1912 and planted it with rare trees, bringing many from France between 1916 and 1920. The house is a farmhouse about 200 years old that became the family\'s summer home. His heirs gave the estate to Nassau County in 1968 and it opened to the public on August 5, 1969.',
  look='A long house with a row of dormers by Bayville Road, facing a round drive. Thirteen local decorators repaired and refitted 15 of its rooms in 1993, when it was falling into disrepair. Round it are 42 acres of specimen trees, two ponds, a restored greenhouse, a carriage barn and woodland trails.',
  hook='A Brooklyn financier called his country place Munnysunk.',
  accn='Nassau County\'s Bailey Arboretum, 194 Bayville Road, Locust Valley. The grounds are free for the 2026 season; everyone must leave by 5 p.m. The house itself is used for classes, meetings and rentals, not regular tours: ask at 516-801-1458.',
  links=[W('Bailey Arboretum'), ['Bailey Arboretum: visitor information','https://www.baileyarboretum.org/information-2'], ['Nassau County: Bailey Arboretum','https://www.nassaucountyny.gov/2818/Bailey-Arboretum']],
  conf=None, th=[40.88837,-73.58495], thn='Arboretum parking lot, Bayville Road', brick='?', hours='Grounds Wednesday to Sunday, 9 a.m. to 5 p.m.; the house by arrangement'),

N('laurelton-hall-minaret-laurel-hollow','Laurelton Hall: the minaret chimney','Laurel Hollow','nyc','mansion','ruins',40.87297,-73.48223,'site','view','drive','burned','1902–1905; burned 1957',
  'Louis Comfort Tiffany designed Laurelton Hall for himself, 84 rooms in his own mix of Art Nouveau and Islamic forms, on what Wikipedia gives as 600 acres above Cold Spring Harbor. He filled it with his best glass and ran a school for artists in it. After he died in 1933 the contents were auctioned and the land divided, and on March 6, 1957, the long-empty house burned. Hugh and Jeannette McKean bought what could be saved for the Morse Museum in Winter Park, Florida; the loggia went to the Metropolitan Museum of Art.',
  look='The smokestack of the estate\'s power house, dressed up as a minaret, with Tiffany\'s blue glass still at the top. It stands behind a private house by the shore. A 2015 write-up says you can see it from the beach beside Laurel Hollow Village Hall. A piece of a covered bridge and one wall also survive on private ground, and a caretaker\'s house shows from Tiffany Road.',
  hook='Tiffany disguised his power-plant chimney as a minaret, and it outlived the mansion.',
  accn='Everything left is on private land: look from the shore by Village Hall, 1492 Laurel Hollow Road, and go no closer. Whether the village beach and its lot are open to people from outside the village was not checked: ask at Village Hall. To see the best of the house itself, go to the Morse Museum or the Metropolitan Museum.',
  links=[W('Laurelton Hall'), ['Morse Museum: Laurelton Hall','https://morsemuseum.org/louis-comfort-tiffany/laurelton-hall/'], ['Chasen Antiques: the remains of Laurelton Hall, 2015','https://blog.chasenantiques.com/2015/01/05/the-remains-of-louis-c-tiffanys-home-laurelton-hall/'], ['Vanderbilt Cup Races: Laurelton Hall','https://www.vanderbiltcupraces.com/blog/article/a_delayed_mystery_friday_foto_33_a_long_island_estate_linked_to_the_vanderbilt_cup_races'], ['Clyde\'s Guides: Laurelton Hall, 2011','https://clydesguides.blogspot.com/2011/03/laurelton-hall-louis-comfort-tiffany.html']],
  conf='mixed', brick='?', arch='Louis Comfort Tiffany', archw='Wikipedia\'s list of historic mansions names Louis Comfort Tiffany; the Morse Museum credits the design of the house to him'),

N('rosemary-farm-amphitheater-lloyd-harbor','Rosemary Farm: Conklin amphitheater and mansion ruins','Lloyd Harbor','nyc','mansion','ruins',40.90700,-73.47840,'exact','ask','walk','burned','1907–1912; burned 1990',
  'Roland Conklin, a financier from Kansas City, had Wilson Eyre design a country house here in 1907. In 1912 he asked the Olmsted Brothers to turn a natural bowl beside it into an outdoor theater for about 3,000 people, with a moat between the stage and the seats; the Red Cross staged a national pageant in it in 1917. He sold the farm to the Diocese of Brooklyn, which built a seminary on it. The house was abandoned and burned in 1990, and most of it was torn down.',
  look='Curved rows of stone-edged grass seats stepping down a wooded hillside to a stage and a moat, with stone steps and arches. Volunteers cleared and partly rebuilt it in 1987. East of it are the last of the house, a doorway and garden walls, and the red-roofed stable court, which still stands.',
  hook='A private Greek-style theater for 3,000, hidden in the woods behind a seminary.',
  accn='Ask first. The Village of Lloyd Harbor finished buying 20.53 acres from the seminary, a purchase planned to take in the amphitheater, and said so in May 2026; the state bought most of the rest as open land, and the seminary keeps its building and 16 acres off West Neck Road. None of them was found saying the ruins are open, and Atlas Obscura lists the site as closed to visitors. Call Village Hall, 631-549-8893.',
  links=[['Huntington Historical Society: the Conklin amphitheater, 2024','https://huntingtonhistoricalsociety.org/former-conklin-amphitheater-on-seminary-land-restored/'], ['National Park Service: Rosemary Farm','https://www.nps.gov/places/rosemary-farm.htm'], W('Seminary of the Immaculate Conception'), ['Village of Lloyd Harbor: mayor\'s message, May 2026 (PDF)','https://www.lloydharbor.org/wp-content/uploads/2026/08/Mayors_Message_Acquisition_2026.pdf'], ['The North Shore Leader: seminary grounds saved, October 2023','https://www.thenorthshoreleader.com/single-post/lloyd-harbor-seminary-grounds-saved'], ['Atlas Obscura: Seminary of the Immaculate Conception','https://atlasobscura.com/places/seminary-of-the-immaculate-conception']],
  conf='mixed', brick='?', arch='Wilson Eyre; Olmsted Brothers', archw='Huntington Historical Society: the house by Wilson Eyre, 1907; the amphitheater from the Olmsted Brothers firm'),
]

PIN_NOTES={
 'bogheid-glen-cove':'Wikipedia coordinate, moved a few meters onto the house; the aerial shows the long house with the large tennis building at its east end, ringed by golf fairways.',
 'rynwood-old-brookville':'OpenStreetMap names the house Rynwood, 1111 Cedar Swamp Road; the ring is on the long gabled house in the woods, walled gardens beside it.',
 'great-neck-estates-village-hall':'OpenStreetMap names the building Great Neck Estates Village Hall; the ring is on a house with a parking lot on its east side.',
 'westbrook-great-river':'Wikipedia coordinate moved 15 m to the middle of the many-gabled house on the aerial. The parking point is the lot north of it.',
 'arden-house-harriman':'OpenStreetMap names the house; moved 57 m southwest to the middle of the green-roofed main block on the mountaintop.',
 'hofstra-hall-hempstead':'OpenStreetMap names the building Hofstra Hall; the ring is on an irregular old roof among the newer dormitory blocks, north of a lawn.',
 'beltzhoover-teahouse-rochroane-irvington':'Read off the aerial: the pale stone terrace and small round tower stand on a point at the northwest side of Halsey Pond.',
 'wiley-hall-forker-house-kings-point':'OpenStreetMap names the building Wiley Hall; the ring is on the flat-roofed mansion with its terrace to the west and the long pool to the east.',
 'land-hall-claralea-kings-point':'OpenStreetMap names the building Land Hall; the ring is on the house with the green tile roof the National Register nomination describes.',
 'melville-hall-meighan-kings-point':'OpenStreetMap names the building Melville Hall; the ring is on the house with a red tile roof and the curved ballroom on its water side.',
 'quarters-a-bryan-house-kings-point':'OpenStreetMap names the building Quarters A; the ring is on a long slate-roofed house with a round drive.',
 'quarters-c-vreeland-house-kings-point':'OpenStreetMap names this house Quarters C and the one 45 m west of it Quarters B; the roof colors in the National Register nomination would fit them better the other way round, so the pin may be one house off.',
 'bonnie-blink-phipps-great-neck':'OpenStreetMap names the building Phipps Administration Building, 345 Lakeville Road; on the aerial the ring is on the large old house just north of the school building.',
 'munnysunk-bailey-arboretum-lattingtown':'Read off the aerial: the long dormered house with a round drive inside the arboretum, beside Bayville Road. No source gives its exact position; it is the only large house on the grounds.',
 'laurelton-hall-minaret-laurel-hollow':'Read off the aerial: a small round hollow structure throwing a long shadow, behind a house on the shore 90 m southeast of Village Hall. It matches the descriptions, but no source gives its exact position.',
 'rosemary-farm-amphitheater-lloyd-harbor':'Read off the aerial, where the curved rows of seats and the stage are plain; the garden walls of the house are 130 m east and the stable court 270 m northeast.',
}
