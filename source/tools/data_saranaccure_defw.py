# Saranac Lake, New York: the "cure cottages" of the tuberculosis years that the Atlas did not yet have, from the
# Register's Saranac Lake Multiple Property Submission (1992) and later listings: the 1890 Seeley Cottage, the 1893 Ryan
# Cottage, a barn turned cottage, cottages by William G. Distin, Maurice Feustmann, Scopes and Feustmann, William H. Scopes
# and Coulter and Westhoff, boardinghouse-style nursing cottages, the Prairie-style Stonaker Cottage, Cottage Row and the
# Helen Hill districts, the Mary Prescott Reception Hospital, William Morris's Camp Intermission on Lake Colby, and a 1932
# Sears "Strathmore" kit house.
# Read from Wikipedia, the National Register records (NPGallery), the Register forms for the Valentine house and the
# Helen Hill district, the Historic Saranac Lake wiki and the Adirondack Daily Enterprise.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HSL(t, p): return ['Historic Saranac Lake wiki: ' + t, 'https://localwiki.org/hsl/' + p]

PRIV = 'A private home. Look from the street and do not go onto the porch or the lawn; park on the street where signs allow.'

BATCH={'key':'saranaccure_defw','label':'Saranac Lake cure cottages, New York','added':'2026-12-17 20:01'}

PLACES=[
N('seeley-cottage-saranac-lake','Seeley Cottage','Saranac Lake','adk','inst','standing',44.32792,-74.13487,'exact','view','walk','','c. 1890',
  "One of the oldest of Saranac Lake's cure cottages, built about 1890 and owned by the Seeley family from 1890 to 1978. Margaret Seeley ran it for years as a registered private sanatorium: the 1916 tuberculosis directory gave it room for 11 patients, with four cure porches, at 10 to 15 dollars a week.",
  look='A two-and-a-half-story, side-gabled wood house on a raised basement, with a two-story rear wing, in Queen Anne and Colonial Revival dress. A large open verandah wraps the south and east sides; its east end is glazed, and two big cure porches sit on top of it. Siding is a mix of clapboard, aluminum and asbestos. Interior not checked.',
  hook='An 1890 house that took in eleven tuberculosis patients at a time.',
  accn=PRIV + ' 127 Olive Street (27 Olive Street before the village renumbered).',
  links=[W('Seeley Cottage'), NR('92001423','Seeley Cottage'), HSL('Seeley Cottage','Seeley_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('ryan-cottage-saranac-lake','Ryan Cottage','Saranac Lake','adk','inst','standing',44.31856,-74.15259,'site','view','walk','','1893',
  "John Ryan, a local guide and caretaker, built this Queen Anne cottage in 1893 on Algonquin Avenue, out toward the old Algonquin Hotel. Its wraparound verandah was once glazed all the way round, and the 1917 health survey found tuberculosis patients living here. It is one of the earliest houses in the village built with cure porches.",
  look='A one-and-a-half-story wood house with clapboard siding on a fieldstone foundation; a central hipped roof is almost hidden by gables and gabled dormers, and a verandah wraps round it. Interior not checked.',
  accn=PRIV + ' 29 Algonquin Avenue (62 Algonquin Avenue before renumbering), on the west edge of the village.',
  links=[W('Ryan Cottage'), NR('92001445','Ryan Cottage'), HSL('Ryan Cottage','Ryan_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='John Ryan', archw='National Register record (architect/builder Ryan, John) and the Historic Saranac Lake wiki: built by John Ryan, a local guide and caretaker'),

N('barngalow-saranac-lake','Barngalow','Saranac Lake','adk','inst','standing',44.33399,-74.12906,'site','view','walk','','1905, c. 1910',
  "A barn built about 1905 for the house of the Reverend Walter Larom, rector of St. Luke's Episcopal Church from 1889 to 1909, and turned into a bungalow-like cure cottage about 1910. The Laroms moved into the barn and let the big house next door. The 1917 health survey found a tuberculous person living here, whom the Historic Saranac Lake wiki takes to be Mrs. Larom or her sister Anna Nash.",
  look='A two-story wood house with a gable roof and shed-roof dormers, still shaped like the barn it was. Interior not checked.',
  hook='The cure cottage that was a barn: the rector moved in and rented out his house.',
  accn=PRIV + ' 40 Cliff Road (108 1/2 Park Avenue before renumbering), beside the Larom-Welles Cottage, on the Essex County side of the village.',
  links=[W('Barngalow'), NR('92001427','Barngalow'), HSL('Barngalow','Barngalow')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='larom-welles-cottage-saranac-lake: the barn of that house, converted to a separate cottage and listed on its own'),

N('larom-welles-cottage-saranac-lake','Larom-Welles Cottage','Saranac Lake','adk','inst','standing',44.33388,-74.12851,'site','view','walk','','1905',
  "Built in 1905 for the Reverend Walter Larom, priest of St. Luke's Episcopal Church, and his wife Caroline; a glass-enclosed cure porch was added on the second floor for Larom's brother. In 1915 it was let to Mr. and Mrs. Herman Duryea and their six servants. It was later the home of Dr. Edward Welles, a pioneer of chest surgery who practised at the Adirondack Cottage Sanitarium, and it has since been divided into six units.",
  look='A three-story Shingle Style house on a stone foundation under a metal jerkinhead roof, with a two-story wing, a two-bay verandah and entrance porch, a sleeping porch and a cure porch upstairs. A laboratory built about the same time stands on the lot. Interior not checked.',
  accn='Private apartments. Look from Cliff Road and do not go onto the grounds. 50 Cliff Road (110 Park Avenue before renumbering), beside the Barngalow.',
  links=[W('Larom-Welles Cottage'), NR('92001478','Larom--Welles Cottage'), HSL('Larom-Welles Cottage','Larom-Welles_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='barngalow-saranac-lake: that is this house\'s former barn, a separate building listed on its own'),

N('distin-cottage-saranac-lake','Distin Cottage','Saranac Lake','adk','inst','standing',44.31953,-74.12942,'area','view','walk','','c. 1920',
  "The Saranac Lake architect William G. Distin designed this cottage for his father, the photographer William L. Distin. Wikipedia dates it about 1920 and the Historic Saranac Lake wiki between 1915 and 1925. Wikipedia says Albert Einstein rented it the summers of 1936 and 1937; the wiki, which does not mention Einstein, names J. Cloyd and Mabel Downs as its people from 1936 to 1954.",
  look='A two-story L-shaped wood house with Colonial Revival details, a hipped roof with a clipped gable and dormers, and a cure porch 8 by 10 feet. Interior not checked.',
  hook='A cure cottage an architect designed for his photographer father; Einstein summered in it, says Wikipedia.',
  accn=PRIV + ' 186 Kiwassa Road (11 Kiwassa Road before renumbering).',
  links=[W('Distin Cottage'), NR('92001416','Distin Cottage'), HSL('Distin Cottage','distin%20cottage')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William G. Distin', builder='Branch & Callahan',
  archw='National Register record (architects Distin, William G.; Branch & Callahan) and Wikipedia; the Historic Saranac Lake wiki spells the builders Branch and Callanan'),

N('feustmann-cottage-saranac-lake','Feustmann Cottage (Catherine Street)','Saranac Lake','adk','inst','standing',44.33310,-74.13014,'site','view','walk','','1923',
  "The architect Maurice Feustmann, of the Saranac Lake firm Scopes and Feustmann, designed this cottage in 1923 for his own family's use. It has three cure porches: a glass-enclosed one 12 by 18 feet off the living room, one above it off the main bedroom, and a third at the northwest corner. The Historic Saranac Lake wiki says the architect Arthur Wareham admired its proportions.",
  look='A two-story Colonial Revival wood house under a gambrel roof with shed dormers front and back, and its three cure porches. Interior not checked.',
  accn=PRIV + ' 83 Catherine Street (28 Catherine Street before renumbering), at the east end of Cottage Row. Another Feustmann Cottage stands on Park Avenue inside the district.',
  links=[W('Feustmann Cottage'), NR('92001455','Feustmann Cottage'), HSL('Feustmann Cottage','Feustmann_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Maurice Feustmann', archw='National Register record (architect Feustmann, Maurice) and the Historic Saranac Lake wiki: designed by the architect for his own family'),

N('allen-cottage-saranac-lake','Dr. A. H. Allen Cottage','Saranac Lake','adk','inst','standing',44.33188,-74.12957,'site','view','walk','','1909',
  "Scopes and Feustmann designed this cottage in 1909 for Dr. Albert Henry Allen. It was let to a string of tenants from 1910 to 1915; the 1917 health survey found tuberculosis patients here, and the 1925 census lists a doctor, a boarding mistress and a patient. Dr. Daniel M. Brumfiel bought it in 1935.",
  look='A two-story Craftsman house clad in cedar shingles, with a gable roof, a big shed dormer at the north end, a verandah and a sleeping porch; the first-floor cure porch is intact. Interior not checked.',
  accn=PRIV + ' 11 Woodycrest Road (22 Catherine Street before renumbering), on the hillside above Catherine Street.',
  links=[W('Dr. A. H. Allen Cottage'), NR('92001454','Dr. A. H. Allen Cottage'), HSL('Dr. A. H. Allen Cottage','Dr._A._H._Allen_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Scopes and Feustmann', archw='National Register record (architects Scopes & Feustmann) and the Historic Saranac Lake wiki'),

N('sloan-cottage-saranac-lake','Sloan Cottage (W. Lee Knight Cottage)','Saranac Lake','adk','inst','standing',44.32260,-74.13500,'exact','view','walk','','c. 1907',
  "A single-family cure cottage of about 1907 by Coulter and Westhoff, the firm of the Adirondack camp architect William L. Coulter, on 18 acres of what was called Blood Hill. Seaver A. Miller owned it from 1910 to 1944, when the tuberculosis society listed it as a rented cure cottage; it was never turned into a house for many patients. The Historic Saranac Lake wiki quotes an 1899 newspaper on a new cottage of Benson Bennett Sloan, which does not fit the 1907 date, and leaves the two unreconciled.",
  look='A two-story Shingle Style house in plain wood shingles with half-timbering above, an irregular gabled roofline, a sleeping porch and a first-floor sitting-out porch 9 by 32 feet. The wiki counts 104 windows and five fireplaces. Interior not checked.',
  accn=PRIV + ' 31 View Street (21 View Street before renumbering).',
  links=[W('Sloan Cottage'), NR('92001442','Sloan Cottage'), HSL('Sloan Cottage','Sloan_Cottage')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Coulter and Westhoff', archw='National Register record (architects Coulter & Westoff) and the Historic Saranac Lake wiki (Coulter and Westhoff)'),

N('magill-cottage-saranac-lake','Magill Cottage','Saranac Lake','adk','inst','standing',44.32249,-74.12918,'area','view','walk','','c. 1911',
  "Built about 1911 for Lemuel B. Magill, who founded the Troy Laundry in 1909, the biggest and longest-lived of the village's commercial laundries. After his death his widow, by then Mrs. Edwin Doyle, ran it as a registered private sanatorium: four upstairs bedrooms, each with its own bath and porch, let for 45 to 75 dollars a week. Fred Everett, who had brought his family to Saranac Lake for his wife's tuberculosis, bought it in 1926 and made it a family house again.",
  look='A two-and-a-half-story wood house on a concrete foundation, a hipped roof with two steep cross gables, a big one-story porch and two second-story sleeping porches. Wikipedia calls the style Queen Anne, the Register record Stick/Eastlake. Interior not checked; the wiki links it to a bed and breakfast, which was not checked.',
  accn=PRIV + ' 74 Kiwassa Road (37 Riverside Drive before renumbering).',
  links=[W('Magill Cottage'), NR('92001430','Magill Cottage'), HSL('Magill Cottage','Magill_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Benjamin Woodruff; Lynn Woodruff', archw='National Register record (architect/builder Woodruff, Benjamin; Woodruff, Lynn); the Historic Saranac Lake wiki says local carpenters built it'),

N('witherspoon-cottage-saranac-lake','Witherspoon Cottage','Saranac Lake','adk','inst','standing',44.32012,-74.12893,'exact','view','walk','','1910',
  "A boardinghouse-style cure cottage that a Mr. Buck built about 1910. From 1923 to 1928 Mrs. Dorothy Witherspoon ran it as a private sanatorium and boarding cottage with a Veterans Administration contract for sick soldiers, as 45 other Saranac Lake cottages then had. It was also known as the Bellack and Buck cottage.",
  look='A square two-and-a-half-story Queen Anne frame house with a gable roof and hipped dormers, a verandah along the southeast side glazed at its west end, and two surviving cure porches, one over the verandah and one on four posts along the northwest side; marks of others removed show. Interior not checked.',
  accn=PRIV + ' 164 Kiwassa Road (3 Kiwassa Road before renumbering).',
  links=[W('Witherspoon Cottage'), NR('92001415','Witherspoon Cottage'), HSL('Witherspoon Cottage','Witherspoon_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Mr. Buck', archw='National Register record (architect/builder Buck, Mr.) and the Historic Saranac Lake wiki: the house was built by a Mr. Buck'),

N('stonaker-cottage-saranac-lake','Stonaker Cottage','Saranac Lake','adk','inst','standing',44.31603,-74.13461,'area','view','walk','','1916',
  "A Prairie-style cottage that Edwin and Jeanne Stonaker had made for their daughter, who had tuberculosis, in the hope that sunlight would help her. Wikipedia and the Register give 1916; the Historic Saranac Lake wiki says it stood before 1911, when Glenwood Estates owned it. Later owners included Alice G. Laidlaw, an heiress to the Hershey chocolate fortune (1945 to 1950), and Dr. Harry A. Bray, director of the Ray Brook state hospital, who put in an elevator.",
  look='A one-story shingled house with a low roof and deep eaves, built round a large octagonal cure porch flanked by smaller hexagonal and octagonal rooms. The Stonakers had special "quartz" glass panes made for the octagon, the largest nine by six feet. The exposed basement walls and the chimney are anorthosite. Later owners enclosed the space under the octagon and added a portico. Interior not checked.',
  hook='An octagon of quartz glass, built so a sick girl could lie in the sun.',
  accn=PRIV + ' 92 Glenwood Drive (once Glenwood Road), south of the village.',
  links=[W('Stonaker Cottage'), NR('92001465','Stonaker Cottage'), HSL('Stonaker Cottage','Stonaker_Cottage')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('walker-cottage-saranac-lake','Walker Cottage','Saranac Lake','adk','inst','standing',44.33248,-74.13318,'exact','view','walk','','1904',
  "Built in 1904 as a two-family Colonial Revival house, it grew into a nursing cottage with eight cure porches in all. In 1916 it was the Knabe Cottage, with room for seven patients at 12 to 25 dollars a week; in 1934 Alfred and Ethel Nickerson Walker registered it as a nursing cottage for eight, and their patients included Spanish-speaking and Asian patients and Norwegian sailors.",
  look='A two-and-a-half-story rectangular wood house with front and rear additions; an open verandah runs across the front with three sleeping porches above, and a small gabled portico stands out from the verandah. Interior not checked.',
  accn=PRIV + ' 134 Park Avenue (67 Park Avenue before renumbering).',
  links=[W('Walker Cottage'), NR('92001424','Walker Cottage'), HSL('Walker Cottage','Walker_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Robert Durgan; David Durgan', archw='National Register record (architect/builder Durgan, Robert; Durgan, David); the Historic Saranac Lake wiki spells them Robert and David Dugan'),

N('cottage-row-historic-district-saranac-lake','Cottage Row Historic District','Saranac Lake','adk','town','standing',44.33306,-74.13333,'area','view','walk','','1900–1940',
  "Three blocks along the north side of Park Avenue, from Rosemont Avenue to Catherine Street: 27 private houses built between 1900 and 1940, most between 1907 and 1917. The Historic Saranac Lake wiki says every one of them took in tuberculosis patients for money at some time, the thickest group of large commercial cure cottages in the village; Smithwick Cottage is said to have been the first built for that purpose. The composer Béla Bartók lived in one in the last two years of his life and wrote his Concerto for Orchestra there, and the novelist Walker Percy waited at Smithwick Cottage for a bed at the Trudeau Sanatorium.",
  look='Two- and three-story wood houses with gable or gambrel roofs, clapboard, shingles or stucco with half-timbering, fieldstone foundations, second-story sleeping porches, cure porches glazed with sliding sash, wide doorways and call-bell systems. The Gonzalez Cottage could take 25 patients. All are private homes.',
  hook='The street where Bartók wrote the Concerto for Orchestra on a cure porch.',
  accn='A street of private homes. Walk Park Avenue and look from the sidewalk; do not go onto porches or lawns. The pin is the middle of the district.',
  links=[W('Cottage Row Historic District'), NR('92001473','Cottage Row Historic District'), HSL('Cottage Row','Cottage_Row')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart=['walker-cottage-saranac-lake: one house on Park Avenue beside the district, listed on its own', 'feustmann-cottage-saranac-lake: a house at the end of the district, listed on its own']),

N('chester-valentine-house-saranac-lake','Chester Valentine House (Strathmore Cottage)','Saranac Lake','adk','landmark','standing',44.32248,-74.14010,'exact','view','walk','','1932',
  "A Sears, Roebuck mail-order house, the \"Strathmore\" model that Sears sold from its Modern Homes catalogue from 1930 to 1937 as English outside and modern within. It was built in 1932 for Chester George Valentine (1897 to 1972), a First World War veteran, and the original Sears blueprints survive, which is why the Register listed it in 2015. Sears reckoned it sold 70,000 to 75,000 houses in the program's 32 years.",
  look='A one-story L-shaped Tudor Revival house with shingled walls on a coursed concrete-block foundation, a gabled entrance with an arched door, diamond-pane casement windows, and a big chimney of rough granite and red pressed brick with stone set among the upper courses. Inside, the form says, the living room keeps a polychrome brick fireplace and a coved cornice. It is a private home.',
  hook='A Sears kit house in the cure-cottage town, blueprints and all.',
  accn=PRIV + ' 182 Lake Street.',
  links=[W('Chester Valentine House'), NR('15000028','Valentine, Chester, House'), ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/4dfaea1e-02c5-466c-88d5-29bfbb840162']],
  conf=None, th=None, thn=None, brick='some', bcol='red', hours=''),

N('peyton-clark-cottage-saranac-lake','Peyton Clark Cottage (Woodthorpe)','Saranac Lake','adk','inst','standing',44.33093,-74.11958,'site','view','walk','','1915',
  "A large Tudor Revival cure cottage designed in 1915 by William H. Scopes for J. Peyton Clark, a civil engineer whose wife had tuberculosis. Two stacked cure porches run the whole south side. A fire in 1971 destroyed five bedrooms, the roof and all the original windows.",
  look='A two-and-a-half-story rectangular house with stucco walls, green wood trim and a gable roof, and its two tiers of cure porches on the south. Roof and windows date from after the 1971 fire. Interior not checked.',
  accn=PRIV + ' 36 Rockledge Lane (9 Rockledge Road before renumbering), on the Essex County side.',
  links=[W('Peyton Clark Cottage'), NR('92001435','Clark, Peyton, Cottage'), HSL('Peyton Clark Cottage','Peyton_Clark_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='William H. Scopes', archw='National Register record (architect Scopes, William), Wikipedia and the Historic Saranac Lake wiki (William H. Scopes)'),

N('hill-cottage-saranac-lake','Hill Cottage','Saranac Lake','adk','inst','standing',44.32704,-74.12520,'exact','view','walk','','c. 1913',
  "A Craftsman cottage of about 1913 built into the hillside and designed as a private sanatorium, with nine cure porches. In 1915 a Canadian nurse, Constant E. Thorpe, ran it; by 1923 it was registered as a private sanatorium, and in 1935 it took 12 patients at 20 to 25 dollars a week. The MacDowell family bought it in 1947 for 1,200 dollars and still had it in 2010.",
  look='A shingled frame house on a stone foundation, two stories at the street and four at the back, under a jerkinhead roof with big overhangs; open porch below and cure porch above on the front, and at the rear four floors of cure porches, two to a floor. Interior not checked.',
  hook='Four stories of cure porches stacked down a hill.',
  accn=PRIV + ' 76 Franklin Avenue (36 Franklin Avenue before renumbering), in the Helen Hill district.',
  links=[W('Hill Cottage (Saranac Lake, New York)'), NR('92001475','Hill Cottage'), HSL('Hill Cottage','Hill_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='helen-hill-historic-district-saranac-lake: a house inside the district, listed on its own'),

N('lane-cottage-saranac-lake','Lane Cottage','Saranac Lake','adk','inst','standing',44.32994,-74.12219,'site','view','walk','','1923',
  "Edward Shaw had this cottage built in 1923 for his wife Isabel, who had tuberculosis. Afraid their two young children would catch it from her, the Shaws had a separate house built for them nearby, on what is now Forest Hill Avenue. Isabel Shaw died in 1926, and the house was sold in 1933.",
  look='An L-shaped Shingle Style house in cedar shingles under a jerkinhead roof, with an open gabled portico with curved returns, and a cure porch on the left side reached from the living room. Interior not checked.',
  hook='A mother\'s cure cottage, with a second house next door so her children would not catch it.',
  accn=PRIV + ' 5 Rockledge Road (4 Rockledge Road before renumbering), on the Essex County side.',
  links=[W('Lane Cottage (Saranac Lake, New York)'), NR('92001434','Lane Cottage'), HSL('Lane Cottage','Lane_Cottage')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('camp-intermission-lake-colby','Camp Intermission (William Morris camp, Camp Colby)','Saranac Lake','adk','inst','standing',44.348611,-74.148889,'site','view','drive','','c. 1928',
  "A Great Camp on Lake Colby built for the theatrical agent William Morris, founder of the William Morris Agency, designed by William G. Distin and A. G. Wilson and built by J. J. O'Connell and Sons; Wikipedia dates it 1928, and the Historic Saranac Lake wiki says the land was bought in 1911 and the camp may be as early as 1916. Guests included Harry Lauder, Eddie Cantor and Sophie Tucker. The state Department of Environmental Conservation bought it in 1961 and opened Camp Colby, a children's summer camp, there in 1963; in 2016 the Adirondack Daily Enterprise found the mansion unused and fallen into disrepair, with trees growing from its chimneys.",
  look='A two-and-a-half-story wood and stone house with patterned stone arches over the windows, basement walls of boulders, a massive stone chimney at each end, a two-story cure porch and a basement room about 65 feet long; seven outbuildings (wood shed, machine shed, wellhouse, root cellar, ice house, barn, caretaker\'s house). The entrance gates are stone with Greek theatre masks set in them. Closed; interior not checked.',
  hook='A vaudeville agent\'s stone Great Camp, now an empty mansion in a state summer camp.',
  accn='Owned by the state Department of Environmental Conservation as Camp Colby, off Camp Colby Road on the north side of Lake Colby. The mansion is unused and closed. Whether visitors may enter the camp grounds was not checked: do not go in without asking DEC, and never while camp is in session.',
  links=[W('Camp Intermission'), NR('92001421','Camp Intermission'), HSL('Camp Intermission','Camp_Intermission'), ['Adirondack Daily Enterprise (2016): Camp Colby mansion','https://www.adirondackdailyenterprise.com/news/local-news/2016/08/camp-colby-mansion-has-gone-from-grandeur-to-an-unused-backdrop/']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William G. Distin; A. G. Wilson', builder="J. J. O'Connell & Sons", archw='Historic Saranac Lake wiki (architects William G. Distin and A.G. Wilson, builder J.J. O\'Connell & Sons) and Wikipedia (designed by William G. Distin)'),

N('helen-hill-historic-district-saranac-lake','Helen Hill Historic District','Saranac Lake','adk','town','standing',44.32800,-74.12560,'area','view','walk','','c. 1856–1954',
  "A hilltop of about 20 acres east of downtown, used to pasture sheep until Frederick A. Isham gathered the land and had it laid out in house lots in the last years of the 1800s. It filled with cure cottages, houses with porches where patients took the fresh-air cure, and the Register listed 77 buildings and 38 structures here in 2015. Coulter Cottage, Kennedy Cottage, Noyes Cottage and Hill Cottage are among those listed on their own.",
  look='Queen Anne, Colonial Revival, Tudor and Craftsman houses along Helen Street, Prescott Place and parts of Shepard, Franklin and Clinton avenues, most with glazed or open cure porches stacked on their sunny sides, and granite-block retaining walls. At 103 Helen Street the upstairs bedroom and porch of the D\'Aigneau Cottage Annex (about 1923) have been fitted out as a cure cottage museum; its visiting times were not checked. The brick Mary Prescott Reception Hospital stands on Franklin Avenue.',
  accn='A neighbourhood of private homes and apartments. Walk the streets and look from the sidewalk. The pin is on Helen Street in the middle of the district.',
  links=[W('Helen Hill Historic District'), NR('15000754','Helen Hill Historic District'), ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/6b53047d-ae9c-485b-953e-8a6ee08f18f0']],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart=['hill-cottage-saranac-lake: a house inside the district, listed on its own', 'reception-hospital-saranac-lake: a hospital building inside the district, listed with it', 'coulter-cottage-saranac-lake: a house inside the district, listed on its own', 'kennedy-cottage-saranac-lake: a house inside the district, listed on its own', 'noyes-cottage-saranac-lake-ny: a house inside the district, listed on its own']),

N('reception-hospital-saranac-lake','Mary Prescott Reception Hospital (Prescott House)','Saranac Lake','adk','inst','standing',44.32883,-74.12608,'exact','view','walk','','1905–1949',
  "Mary R. Prescott founded this hospital and paid much of its running costs, including the care of poor patients. It opened in 1905 as a clearing house where seriously ill newcomers were received and then sent on to sanatoria as their health and money allowed; Scopes and Feustmann, then a new firm, won a competition to design it. It became Prescott House in 1943 and closed in 1949; it was later a craft guild school that trained X-ray technicians, then a dormitory for North Country Community College, and in 2017 it was turned into lodgings.",
  look='A two-and-a-half-story brick building with a hipped roof in a high Neoclassical (or Colonial Revival) style: a two-tier porch across two-thirds of the front with a monumental portico in its centre, Ionic columns, a Palladian window in the gable and heavy dentils. The 2015 Register form calls it apartments. Interior not checked.',
  hook='The hospital where tuberculosis patients were received and sorted on arrival.',
  accn='A private building (apartments or lodgings). Look from Franklin Avenue. 129 Franklin Avenue by the 2015 Register form; the Historic Saranac Lake wiki gives 5 Franklin Avenue, at the north end of the street.',
  links=[HSL('Reception Hospital (Prescott House)','Reception_Hospital_(Prescott_House)'), ['National Register nomination, Helen Hill Historic District (PDF)','https://npgallery.nps.gov/GetAsset/6b53047d-ae9c-485b-953e-8a6ee08f18f0']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Scopes and Feustmann', archw='Helen Hill Historic District Register form (built to the designs of the architectural office of Scopes & Feustmann) and the Historic Saranac Lake wiki (the firm won a competition to design it)',
  apart='helen-hill-historic-district-saranac-lake: one building of that district'),
]

PIN_NOTES={
'seeley-cottage-saranac-lake':'Address point for 127 Olive Street from the ArcGIS geocoder, beside the Register point; the leaf-off aerial shows it on a house at the corner of the street.',
'ryan-cottage-saranac-lake':'Address point for 29 Algonquin Avenue from the ArcGIS geocoder, matching the Register point; the aerial shows houses under trees beside it, and which one is the cottage was not settled.',
'barngalow-saranac-lake':'Address point for 40 Cliff Road from the ArcGIS geocoder, matching the Register point; the aerial shows a small building at the edge of the ring under trees.',
'larom-welles-cottage-saranac-lake':'Address point for 50 Cliff Road from the ArcGIS geocoder, matching the Register point; a large roof shows just east of the pin under trees.',
'distin-cottage-saranac-lake':'Address point for 186 Kiwassa Road from the ArcGIS geocoder, beside the Register point; the aerial shows only trees at the pin and houses 60 m east along Kiwassa Road, so the house was not identified: an area pin.',
'feustmann-cottage-saranac-lake':'Address point for 83 Catherine Street from the ArcGIS geocoder, matching the Register point; the aerial shows a house in the ring at the corner of Catherine Street.',
'allen-cottage-saranac-lake':'Address point for 11 Woodycrest Road from the ArcGIS geocoder, matching the Register point; a roof shows in the ring under trees.',
'sloan-cottage-saranac-lake':'Address point for 31 View Street from the ArcGIS geocoder, beside the Register point; the aerial shows a large house alone in a wooded lot at the pin.',
'magill-cottage-saranac-lake':'Address point for 74 Kiwassa Road from the ArcGIS geocoder; it falls in woods about 65 m west of the houses along Kiwassa Road and Lake Flower, and the house was not identified: an area pin.',
'witherspoon-cottage-saranac-lake':'Address point for 164 Kiwassa Road from the ArcGIS geocoder, beside the Register point; the aerial shows a house at the pin.',
'stonaker-cottage-saranac-lake':'Address point for 92 Glenwood Drive from the ArcGIS geocoder, beside the Register point; the aerial shows woods at the pin with houses round it, and the octagonal house was not picked out: an area pin.',
'walker-cottage-saranac-lake':'Address point for 134 Park Avenue from the ArcGIS geocoder, matching the Register point; the aerial shows a house on the south side of Park Avenue at the pin.',
'cottage-row-historic-district-saranac-lake':'Register list point for the district, on the houses of Park Avenue between Rosemont Avenue and Catherine Street (seen on the aerial); an area pin.',
'chester-valentine-house-saranac-lake':'Address point for 182 Lake Street (the address in the Register form) from the ArcGIS geocoder; the Register list point is 200 m west; the aerial shows a house beside Lake Street at the pin.',
'peyton-clark-cottage-saranac-lake':'Address point for 36 Rockledge Lane from the ArcGIS geocoder; the Register list point is 250 m west; the aerial shows woods with a pale roof 20 m east of the pin.',
'hill-cottage-saranac-lake':'Address point for 76 Franklin Avenue from the ArcGIS geocoder, matching the Register point; the aerial shows a house on Franklin Avenue at the pin.',
'lane-cottage-saranac-lake':'Address point for 5 Rockledge Lane from the ArcGIS geocoder (the Register gives Rockledge Road), about 55 m from the Register point; the aerial shows a clearing with a roof under trees at the pin.',
'camp-intermission-lake-colby':'Register list point on the north shore of Lake Colby below Camp Colby Road; the aerial shows woods to the shore with roofs under the trees, and the mansion was not picked out.',
'helen-hill-historic-district-saranac-lake':"On Helen Street in the middle of the district (the Register form lists Helen Street, Prescott Place, Shepard, Franklin and Clinton avenues), on houses on the aerial; an area pin. Wikipedia's point for the district is about 4 km east, in the woods.",
'reception-hospital-saranac-lake':"Address point for 129 Franklin Avenue (the address in the 2015 Register form) from the ArcGIS geocoder, by the federal names file's Reception Hospital point; the aerial shows a large hipped-roof building at the pin.",
}
