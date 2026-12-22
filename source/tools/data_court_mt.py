# Montana county courthouses the Atlas did not have. Read from the National Register forms that open, Historic Montana (the Montana Historical
# Society's site), courthouses.co, county and museum pages and Wikipedia.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def CO(s): return ['Courthouses.co', 'https://courthouses.co/us-states/m/montana/' + s + '/']
def HM(n): return ['Historic Montana (Montana Historical Society)', 'https://historicmt.org/items/show/' + n]

BATCH={'key':'court_mt','label':'County courthouses, Montana','added':'2026-12-22 17:31'}

PLACES=[
N('chouteau-county-courthouse-fort-benton','Chouteau County Courthouse','Fort Benton','mt','gov','standing',47.8176,-110.67157,'exact','view','drive','','1883–1884',
  'The county\'s first courthouse, a wooden one of 1880, burned on January 5, 1883, and this brick one was up by 1884 at a cost of $43,000. The architects came from Minneapolis and the stair builder from Cleveland, Ohio. It is the second oldest courthouse still in use in Montana.',
  look='Two stories of red brick with cut granite trim, and a tall square tower on the corner with a wooden top and a gold-colored dome. The main stair climbs inside the tower. By Courthouses.co, the upstairs courtroom still has its first furniture.',
  hook='A frontier courthouse with its first furniture still upstairs.',
  accn='A working county courthouse at 1308 Franklin Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Chouteau County Courthouse'), CO('choteau-county'), NR('80002404','Chouteau County Courthouse')],
  brick='yes', bcol='red', arch='Kees & Fisk', builder='Gus Senieur', archw='National Register record and Courthouses.co'),

N('deer-lodge-county-courthouse-anaconda','Deer Lodge County Courthouse','Anaconda','mt','gov','standing',46.12319,-112.95515,'exact','view','drive','','1898–1900',
  'Anaconda was made by a copper company in 1883 and had taken the county seat from the town of Deer Lodge by 1896. Voters passed the bonds on January 25, 1898, work began that spring, and the building was finished early in 1900. With its jail it cost a little over $100,500. Charles E. Bell, one of its two architects, used nearly the same design again at Fargo, North Dakota.',
  look='Three stories of dressed buff sandstone on a low hill at the south end of Main Street, looking straight down it. A two-stage tower carries a tall dome, with round openings on four sides that look meant for clocks. Inside, a double stair has marble treads and cast-iron risers patterned with leaves, and the two upper floors look at each other through a round opening under the dome.',
  hook='Copper money put a dome at the top of Main Street.',
  accn='A working county courthouse at the south end of Main Street, at 8th Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Deer Lodge County Courthouse'), NF('63c2f8f1-bf18-4488-a569-9bbf37d3efd3'), NR('78001681','Deer Lodge County Courthouse')],
  brick='no', bcol='none', arch='Bell & Kent', builder='Dolan & Hamill', archw='National Register form'),

N('fergus-county-courthouse-lewistown','Fergus County Courthouse','Lewistown','mt','gov','standing',47.06247,-109.43102,'exact','view','drive','','1907–1909',
  'A Spanish mission in central Montana. Voters approved $100,000 in 1906. The first bid came in at $108,000, citizens sued over it, and Newton C. Gauntt of Yakima, Washington, trimmed his plans until William Oliver could build it for $91,000.',
  look='Two-toned brick, pink-brown over a dark brown base, with curved mission gables, Ionic columns and a terra-cotta arch at the door. A gold-colored dome in the middle has a clock on four sides. Historic Montana says the inside has Italian marble and Spanish tile.',
  hook='A Spanish mission with a gold clock dome, in Montana.',
  accn='A working county courthouse at 721 West Main Street; the grounds are public. Visiting hours were not checked.',
  links=[HM('3487'), CO('fergus-county')],
  brick='no', bcol='dark', arch='Newton C. Gauntt', builder='William Oliver', archw='Historic Montana'),

N('flathead-county-courthouse-kalispell','Flathead County Courthouse','Kalispell','mt','gov','standing',48.19064,-114.31082,'exact','view','drive','','1903–1905',
  'It stands in the middle of Main Street, and the traffic goes round it. The site was chosen in June 1902, half a mile from the railroad depot at the other end of the street; one critic of the time called it a monumental blunder. Bell & Kent of Helena drew it. It was given a clock tower and never a clock. The Register form says it was finished in 1903; Courthouses.co gives 1903 to 1905.',
  look='A small French castle in cream brick, with belts of orange concrete stamped in a swirling pattern, a high base of native rock and a steep roof. The square tower is about 60 feet tall with four little corner turrets, and a terra-cotta plaque over the front window gives the county\'s name. The old jail behind it is in the same style.',
  hook='A cream and orange castle in the middle of the road, with a clock tower that never got a clock.',
  accn='County offices at 800 South Main Street, on an island with the street running round it; cross with care. The grounds are public. Visiting hours were not checked.',
  links=[W('Courthouse Historic District (Kalispell, Montana)'), NF('970e10e4-439b-4043-90f4-9ad29e75d1c3'), CO('flathead-county'), HM('394'), ['Flathead Beacon: the courthouse','https://flatheadbeacon.com/2014/03/18/landmarks-flathead-county-courthouse/']],
  brick='no', bcol='buff', conf='mixed', arch='Bell & Kent', builder='Hastie & Dougan', archw='Flathead Beacon and Courthouses.co'),

N('gallatin-county-courthouse-bozeman','Gallatin County Courthouse','Bozeman','mt','gov','standing',45.67962,-111.04188,'exact','view','drive','','1935–1936',
  'The town\'s businessmen wanted a Depression building grant so much that they had the old courthouse, only 55 years old, condemned to justify a new one. Fred F. Willson, who designed most of what was built in Bozeman between 1900 and 1956, drew it. The courts now sit in a justice center built from 2022 to 2024.',
  look='Three square stories faced in limestone on a granite base, with a flat roof, metal panels between the windows and stone lamp stands beside the steps. Marble walls and stairs inside. Next door is the old county jail of 1911, now the county museum.',
  hook='They condemned a sound courthouse to get the grant for this one.',
  accn='The county\'s own building at 311 West Main Street; the courts are now elsewhere. The grounds are public. Visiting hours were not checked.',
  links=[W('Gallatin County Courthouse (Montana)'), NF('5976f06e-5bce-413d-8993-50de47747a7d'), CO('gallatin-county'), NR('87001794','Gallatin County Courthouse')],
  brick='no', bcol='none', apart='gallatin-history-museum-old-county-jail-bozeman: the old county jail of 1911 next door, now the museum; this is the courthouse of 1935', arch='Fred F. Willson', builder='Mead & Mount', archw='National Register form; Courthouses.co (contractor)'),

N('jefferson-county-courthouse-boulder','Jefferson County Courthouse','Boulder','mt','gov','standing',46.23622,-112.12186,'exact','view','drive','','1888–1889',
  'Built for the mining camps in the hills around Boulder. The county seat had moved here from Radersburg in 1883. The plans are dated July 11, 1888, work began at once, and it was finished in February 1889. The architect was John Paulsen, trained in Germany, whose biggest works in Helena are all gone.',
  look='Two and a half stories of red brick with sandstone corners and a sandstone arch at the door. The square tower ends in four gables and an eight-sided spire, and two turrets with cone roofs stand at the back. The tower clock was taken out long ago. Hardwood floors and a carved stair are inside.',
  hook='A turreted brick courthouse for the mining camps.',
  accn='A working county courthouse at 200 Centennial Avenue; the front door is on the other side, on 3rd; the grounds are public. Visiting hours were not checked.',
  links=[W('Jefferson County Courthouse (Montana)'), NF('0c9d2fe6-2fef-42c0-90c1-61c95139e654'), NR('80002422','Jefferson County Courthouse')],
  brick='yes', bcol='red', arch='Paulsen & McConnell', builder='J. S. MacKenzie', archw='National Register form'),

N('madison-county-courthouse-virginia-city','Madison County Courthouse','Virginia City','mt','gov','standing',45.29335,-111.94471,'exact','view','drive','','1875–1876',
  'The oldest courthouse in Montana still used as one, on the main street of a gold-rush town that had just lost the territorial capital. Loren B. Olds, who came to Montana in 1863, designed it, and it was dedicated on July 4, 1876, the country\'s hundredth birthday. It cost $35,000. Its vaults hold some of the territory\'s first records.',
  look='Two stories of red brick under wide eaves with paired brackets, tall arched windows, a small porch with a balcony on it and a white cupola. A curving stair with fine carved posts leads to the courtroom; Historic Montana wonders if Olds had been a millwright. Additions are from 1913 and 1962.',
  hook='Dedicated on the Fourth of July, 1876, and still in session.',
  accn='A working county courthouse at 100 West Wallace Street; the grounds are public. Visiting hours were not checked.',
  links=[HM('3223'), ['Madison County: courthouse trivia','https://madisoncountymt.gov/472/Madison-County-Courthouse-Trivia'], CO('madison-county')],
  brick='yes', bcol='red', arch='Loren B. Olds', builder='Daniel Steele', archw='Historic Montana; Courthouses.co (contractor)'),

N('missoula-county-courthouse-missoula','Missoula County Courthouse','Missoula','mt','gov','standing',46.87325,-113.99593,'exact','view','drive','','1908–1910',
  'A. J. Gibson, Missoula\'s own architect, built it on the site of the first courthouse. In the south entry hang eight paintings of the region\'s history by Edgar S. Paxson, a well-known painter of the old West, who was paid $1,000 for them.',
  look='Local sandstone on a rough base three feet thick, with Ionic columns at the front, a slate roof and a clock tower. The tower\'s dome is concrete covered with sheets of iron, and the bell in it weighs two tons. Under it is a hall open through two floors. A large plain office block of 1966 is attached at the back.',
  hook='Eight frontier paintings under a two-ton bell.',
  accn='A working county courthouse at 220 West Broadway; the grounds are public. Visiting hours were not checked.',
  links=[W('Missoula County Courthouse'), NF('385fa492-5267-4d47-998f-b820a6ffd70e'), NR('76001125','Missoula County Courthouse')],
  brick='no', bcol='none', arch='A. J. Gibson', builder='Williams & Oliver Co.', archw='National Register form and record'),

N('pondera-county-courthouse-conrad','Pondera County Courthouse','Conrad','mt','gov','standing',48.16892,-111.94805,'exact','view','drive','','1937–1938',
  'A Depression courthouse by A. V. McIver, who did a sister building for the next county at Cut Bank. Before this the county used the second-hand city hall across the street, which is now the library.',
  look='Three stories of buff brick with a flat roof and dark stone round the door. A gold eagle sits over the entrance under a tall panel of glass. The courtroom is on the third floor.',
  hook='A gold eagle over an Art Deco door.',
  accn='A working county courthouse at 20 4th Avenue SW; the grounds are public. Visiting hours were not checked.',
  links=[CO('pondera-county-2')],
  brick='no', bcol='buff', arch='A. V. McIver', builder='Lease & Leigland', archw='Wikipedia\'s list of Montana courthouses and Courthouses.co'),

N('ravalli-county-courthouse-hamilton','Old Ravalli County Courthouse (Ravalli County Museum)','Hamilton','mt','gov','standing',46.2444,-114.15781,'exact','open','drive','','1900–1901',
  'The Anaconda copper company gave the land and voters gave $20,000. A. J. Gibson of Missoula designed it, eight years before his bigger courthouse at home. The county used it until 1974, and it has been the county museum since.',
  look='Two stories of red brick and stone with round-arched windows and a square corner tower that steps up to a small dome. The hall has dark-stained pine and tamarack woodwork and hardwood stairs.',
  hook='You can walk right through this one: it is the county museum.',
  accn='The Ravalli County Museum, 205 Bedford Street at South 3rd Street. The museum\'s page, read in December 2026, asks $10 a person and is free on Thursdays.',
  links=[W('Ravalli County Courthouse'), ['Ravalli County Museum: visitor information','https://ravallimuseum.org/?p=7911'], CO('ravali-county'), NR('79001424','Ravalli County Courthouse')],
  brick='yes', bcol='red', hours='Tue, Wed and Fri 10 to 4; Thu 10 to 6 (to 8 May to September); Sat 9 to 1; closed Sun and Mon', arch='A. J. Gibson', builder='Charles Stabern', archw='National Register record'),

N('rosebud-county-courthouse-forsyth','Rosebud County Courthouse','Forsyth','mt','gov','standing',46.26777,-106.67516,'exact','view','drive','','1912–1914',
  'A grand building for a railroad division town on the Yellowstone. It was budgeted at $125,000 and came to $173,000, and a grand jury was called to find out why; it decided the county had got its money\'s worth. Link & Haire designed it.',
  look='Concrete and gray masonry on a sandstone base, with a tall columned porch, copper cornices and a copper dome on an eight-sided base, made to hold clocks and topped by a 20-foot flagpole. Inside are marble, imitation-marble columns, murals and a round stained-glass skylight.',
  hook='Copper dome, copper cornice, and a grand jury over the bill.',
  accn='A working county courthouse at 1200 Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Rosebud County Courthouse'), NF('418369f0-fc2d-4fe3-8144-07ca99c9218a'), CO('rosebud-county'), NR('86000807','Rosebud County Courthouse')],
  brick='no', bcol='none', arch='Link & Haire', builder='Gray Construction Company', archw='National Register form'),

N('teton-county-courthouse-choteau','Teton County Courthouse','Choteau','mt','gov','standing',47.81067,-112.18219,'exact','view','drive','','1905–1906',
  'The county had been renting its courtrooms, one in a building condemned as unsafe, when voters narrowly backed a real one in 1905. The stone was cut at Rattlesnake Butte near town. Lease & Richards of Great Falls won the job at $27,295 that August and had it done by November 22, 1906.',
  look='An Italian villa in tan-gray sandstone, with a square tower over the door that opens into a stone-pillared lookout at the top. The county\'s name is carved over the arch. Wide eaves have wooden brackets. The first railings, vault doors and paneling are still inside. The plain part at the back is from 1915 and 1941.',
  hook='A square stone lookout tower over the front door.',
  accn='A working county courthouse at 1 Main Avenue South; the grounds are public. Visiting hours were not checked.',
  links=[W('Teton County Courthouse (Montana)'), NF('1c9ab321-30e1-40ac-af99-548891db1aaa'), CO('teton-county'), NR('06001093','Teton County Courthouse')],
  brick='no', bcol='none', arch='Gibson & Shanley', builder='Lease & Richards', archw='National Register form'),

N('glacier-county-courthouse-cut-bank','Glacier County Courthouse','Cut Bank','mt','gov','standing',48.63237,-112.32639,'exact','view','drive','','1938–1939',
  'While most of Montana was broke, Cut Bank had oil, and called itself the "Oil Capital of the World." This was the boom\'s courthouse, designed by Angus V. McIver in 1938 and finished in November 1939 with federal help.',
  look='Tan Great Falls brick and gray terra cotta in smooth, tall bays, three stories, with an eagle over the door, the county\'s name with thirteen stars, and "1938" in iron numbers high on the front. Inside, the stair railings are wrought iron with prickly pears worked into them and chrome on top. A one-story jail of 2009 is behind.',
  hook='Stair railings of wrought-iron prickly pear, paid for by oil.',
  accn='A working county courthouse at 512 East Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Glacier County Courthouse'), NF('4153c78e-028e-4200-b55a-da5aa82aac55'), CO('glacier-county'), NR('13000446','Glacier County Courthouse')],
  brick='no', bcol='buff', stone='GLACIER COUNTY COURTHOUSE / 1938', stonew='quoted in the National Register form (over the door, and iron numbers above)', arch='A. V. McIver', builder='S. M. Askevold', archw='National Register form; Courthouses.co (contractor)'),
]

PIN_NOTES={
 'chouteau-county-courthouse-fort-benton': 'The Register coordinate falls in the river; OpenStreetMap marks the courthouse at 1308 Franklin Street, and the aerial shows the building under the pin.',
 'deer-lodge-county-courthouse-anaconda': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'fergus-county-courthouse-lewistown': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'flathead-county-courthouse-kalispell': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'gallatin-county-courthouse-bozeman': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'jefferson-county-courthouse-boulder': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'madison-county-courthouse-virginia-city': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'missoula-county-courthouse-missoula': 'The Register coordinate; the aerial shows the courthouse roof under the pin.',
 'pondera-county-courthouse-conrad': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'ravalli-county-courthouse-hamilton': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'rosebud-county-courthouse-forsyth': 'The Register coordinate; the aerial shows the courthouse roof under the pin.',
 'teton-county-courthouse-choteau': 'The Register coordinate falls in a yard to the east; OpenStreetMap marks the courthouse in its oval green, and the aerial shows it there.',
 'glacier-county-courthouse-cut-bank': 'The Register coordinate; the aerial shows the courthouse roof under the pin.',
}
