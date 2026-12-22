# Historic mansions, Connecticut: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked.
# The Lockwood-Mathews Mansion in Norwalk, Mark Twain's house in Hartford, Mailands (McAuliffe Hall) in Fairfield, Copper Beech
# Farm, Indian Harbor and the Conyers Farm stone barn in Greenwich, Marion Castle in Stamford, and what is left of P. T. Barnum's
# last two Bridgeport houses.
# Read from Wikipedia, the National Register records and forms, the pages of the two museums, the Bridgeport History Center, the
# Greenwich Historical Society, the Greenwich Sentinel, the Brant Foundation, Fairfield University and the Stamford Historical Society.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(n, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/' + n + '_text']

BATCH={'key':'lpman_conn','label':'Historic mansions, Connecticut','added':'2026-12-22 15:38'}

PLACES=[
N('lockwood-mathews-mansion-norwalk','Lockwood-Mathews Mansion','Norwalk','ctsw','mansion','standing',41.10888,-73.41718,'exact','open','drive','','1864–1868',
  'LeGrand Lockwood, a New York banker and railroad man, began this 60-odd-room granite house in 1864 and brought stonemasons and woodworkers from Italy to build it. He moved in, with the house nearly done, in 1868; the gold panic of 1869 broke him, he died in 1872, and the estate was lost to foreclosure. The Mathews family lived here from 1876 to 1938. Norwalk bought it for a park in 1941 and in 1959 planned to pull it down for a city hall, but local people fought that off and turned it into a museum.',
  look='Walls of hand-cut granite with big granite quoins under gable and mansard roofs edged with iron cresting. Inside, every room opens off an eight-sided rotunda 42 feet high under a double skylight, with an entrance hall of Florentine marble columns, frescoed ceilings and carved walnut. It reopened in June 2025 after a two-year closing for new heating, cooling and fire systems.',
  hook='The house that set the pattern for the Vanderbilts, thirty years early, and ruined the man who built it.',
  accn='Owned by the city and run as a museum at 295 West Avenue, in Mathews Park. Shown only by guided tour, with a fee; the tour days come from the museum\'s own page, whose heading still carried an old closing notice, so check before a long drive. Parking was not checked.',
  links=[W('Lockwood–Mathews Mansion'),['Museum: plan your visit','https://www.lockwoodmathewsmansion.com/?p=10'],NF('70000836','Lockwood-Mathews Mansion')],
  brick='?', hours='Guided tours Wednesday to Sunday: 45 minutes at 1 and 3 p.m., 90 minutes at 12 and 2 p.m.',
  arch='Detlef Lienau', archw='National Register form: Detlef Lienau, a Danish-born, French-trained architect of New York City, was commissioned to prepare the plans'),

N('mark-twain-house-hartford','Mark Twain House','Hartford','cthv','mansion','standing',41.76707,-72.70136,'exact','open','drive','','1873–1874; enlarged 1881',
  'Samuel Clemens and his wife Olivia had this house built with her inheritance and moved in when it was finished in September 1874. He wrote Tom Sawyer and Huckleberry Finn while they lived here. Bad investments drove the family to Europe in 1891; their daughter Susy died in the house in 1896, and they never lived in it again, selling it in 1903. It was a boys\' school, a warehouse and apartments, and was marked for demolition when local people raised the money to buy it in 1929.',
  look='A lopsided brick house with patterns worked in black and vermilion brick, sweeping wood gables and porches, and a patch of tin roof Clemens added so he could hear the rain. Inside are the 1881 rooms decorated by Louis Comfort Tiffany and his Associated Artists, and the top-floor billiard room where he wrote. A museum center stands beside it.',
  hook='Part steamboat, part medieval stronghold, part cuckoo clock, in the words of his biographer.',
  accn='A museum at 351 Farmington Avenue. The house is shown only by guided tour, with a fee, and tours can sell out days ahead. The museum\'s pages disagree on the last tour (3:15 or 4:15 p.m.), so book. Parking was not checked. Harriet Beecher Stowe\'s house is next door.',
  links=[W('Mark Twain House'),['Museum: hours and admission','https://marktwainhouse.org/admission/'],['Museum: visit','https://marktwainhouse.org/visit/'],NR('66000884','Mark Twain House')],
  brick='yes', hours='Every day 9:30 a.m. to 4:30 p.m.; closed Tuesdays January to March and on main holidays',
  arch='Edward Tuckerman Potter', archw='National Register record and Wikipedia'),

N('mailands-mcauliffe-hall-fairfield','Mailands (McAuliffe Hall, Fairfield University)','Fairfield','ctsw','mansion','standing',41.16231,-73.25536,'exact','view','drive','','1905–1906',
  'Oliver Gould Jennings, a businessman and politician, tore down the house that stood here and built this forty-room French chateau on a 76-acre estate he ran as a country retreat and working farm. The university\'s archive dates it to 1905 and the Fairfield museum to 1906, at a cost of a million dollars. The Jesuits bought the estate in December 1941 for $42,089. They renamed the house for the bishop of Hartford and opened Fairfield College Preparatory School in it on September 9, 1942, with classrooms, laboratories, a library and a chapel in the old rooms.',
  look='A large French Renaissance house with a long steep dormered roof, on the east side of the campus with a lawn falling away to the south. The university lists its finance and purchasing offices inside, so it is one to see from the outside; how much of the old interior is left was not checked.',
  hook='Built for a million dollars, sold 35 years later for $42,089.',
  accn='Owned by Fairfield University and used as offices; not open as a museum. Seen from the campus walks. Visitor parking rules were not checked: ask at the campus entrance.',
  links=[['Fairfield University archive: McAuliffe Hall','https://digitalcommons.fairfield.edu/image-archive/70'],['Fairfield Museum: Jennings family (PDF)','https://www.fairfieldhistory.org/wp-content/uploads/2023/01/Jennings-Family.pdf'],W('Oliver Gould Jennings'),W('List of historic mansions in the United States')],
  conf='mixed', brick='?',
  arch='Flagg and Chambers', archw='Wikipedia\'s list of historic mansions in the United States names Flagg & Chambers; the university\'s and museum\'s pages name no architect'),

N('copper-beech-farm-greenwich','Copper Beech Farm (Lauder Greenway Estate)','Greenwich','ctsw','mansion','standing',41.01891,-73.60150,'exact','ask','drive','','1896–1898',
  'John Hamilton Gourlie built this house on a rise above Long Island Sound; Wikipedia dates it to 1896 and the Greenwich Sentinel to 1898. Harriet Lauder Greenway, a niece of Andrew Carnegie, and her husband James bought it soon after 1900, added two wings and kept it until their son died. For a time it was the most expensive house ever sold in the United States: $120 million in 2014, and $138.8 million in 2023. The Greenways also gave the town the island that is now its public Island Beach.',
  look='A French Renaissance house of stone and shingle with two stone towers, a stone carriage house with a clock tower, and a gatehouse. None of it could be confirmed as visible from a public road: the drive is about a third of a mile long and runs through woods.',
  hook='Once the most expensive house in America.',
  accn='Private home on a private peninsula off Indian Field Road; not open. Do not enter the drive.',
  links=[W('Lauder Greenway Estate'),['Greenwich Historical Society','https://greenwichhistory.org/preserving-greenwichs-architectural-history/'],['Greenwich Sentinel','https://www.greenwichsentinel.com/?p=114563']],
  conf='mixed', brick='?'),

N('indian-harbor-benedict-greenwich','Indian Harbor (E. C. Benedict estate)','Greenwich','ctsw','mansion','standing',41.01067,-73.61865,'exact','ask','drive','','1895; altered about 1938',
  'Elias Cornelius Benedict, a New York banker and commodore of a yacht club, bought a big shorefront hotel, tore it down and had Carrere and Hastings put a 30-room Beaux-Arts house in its place. Presidents and tycoons came by yacht: trees on the drive were planted by Grover Cleveland and Andrew Carnegie. Mary Pickford lost her slipper on its stairs in the 1914 film of Cinderella. Benedict died here in 1920, the 80 acres were divided, and about 1938 the house lost its top floor.',
  look='A long house on the point, lower than it was built. It stands among later houses on a private road, so nothing of it was confirmed as visible from public ground.',
  hook='Cinderella\'s palace of 1914, with its top floor taken off.',
  accn='Private home in a private association on the point; not open. Look at the harbor from public ground on Steamboat Road instead.',
  links=[W('Elias Cornelius Benedict'),['Greenwich Sentinel: Indian Harbor','https://www.greenwichsentinel.com/?p=142675'],['Greenwich Historical Society: Indian Harbor on film','https://greenwichhistory.org/tt_indianharbor/'],W('List of historic mansions in the United States')],
  conf='mixed', brick='?',
  arch='Carrère and Hastings', archw='Wikipedia: Benedict commissioned Carrère and Hastings; the Greenwich Sentinel names Thomas Hastings'),

N('conyers-farm-stone-barn-greenwich','Conyers Farm stone cold-storage barn (Brant Foundation)','Greenwich','ctsw','landmark','standing',41.13175,-73.63906,'exact','ask','drive','','1900s; mansion burned 1985',
  'Edmund C. Converse, first president of Bankers Trust, joined twenty worn-out farms into one 1,481-acre estate from 1904, with a 52-room manor house by Donn Barber, some forty other buildings and more than 200 workers. After he died in 1921 the manor stood mostly empty for over forty years. Arsonists burned it in 1985 and what was left was pulled down. This big barn, built of stones from the farm\'s own fields to keep its apples and other crops cold, is the building that came through.',
  look='A large fieldstone barn, later a polo club and since 2009 an art gallery with a modern addition. The foundation dates it to 1909, its architects to 1902. The rest of the farm is a gated community of private estates; no sign of the manor was looked for.',
  hook='The mansion is gone; the icebox is an art gallery.',
  accn='Private, at 941 North Street, beside the polo grounds. The Brant Foundation gives free tours by appointment when the building is open, but its page said the Greenwich space was temporarily closed. Contact the foundation before going.',
  links=[W('Conyers Farm'),['Greenwich Historical Society: Conyers Manor','https://greenwichhistory.org/conyers-manor/'],['Greenwich Sentinel: then and now','https://www.greenwichsentinel.com/?p=111869'],['Brant Foundation: Greenwich','https://www.brantfoundation.org/location/brant-foundation-greenwich/'],['Gluckman Tang, architects of the conversion','https://gluckmantang.com/projects/brant-foundation-art-study-center']],
  conf='mixed', brick='?'),

N('marion-castle-stamford','Marion Castle (Terre Bonne)','Stamford','ctsw','mansion','standing',41.02311,-73.52861,'exact','view','drive','','1914–1916',
  'Frank J. Marion got rich making silent films as a partner in the Kalem Company and retired in 1916 to this chateau on Shippan Point, which he named after his family\'s French Canadian birthplace. It cost more than $140,000. He lived here until he died in 1963, at 93. Later owners got it onto the National Register in 1982.',
  look='Steep slate roofs with copper finials and a 15-foot weathervane, a round turret and a half-timbered bay over the street. It looks like cut stone but is stucco over concrete and hollow tile brick on a steel frame. The street wall is plain; the big windows and terraces face the water. The form describes a balconied hall, a 22-foot-high ballroom and a hidden stair, none open to visitors.',
  hook='A Loire chateau bought with nickelodeon money, on a steel skeleton.',
  accn='Private home at 1 Rogers Road; not open. It stands right at the street line, so look from Rogers Road and Ocean Drive West. Parking on these residential streets was not checked.',
  links=[W('Marion Castle'),NF('82004341','Marion Castle'),['Stamford Historical Society','https://www.stamfordhistory.org/cc_mcastle.htm']],
  brick='no',
  arch='Hunt and Hunt', builder='F. H. Wakeham Co.', archw='National Register form: designed by Joseph Howland Hunt of the firm Hunt & Hunt; the general contractor was the F.H. Wakeham Co. of New York City'),

N('waldemere-parlor-stratford','Waldemere, surviving part of P. T. Barnum\'s house (Lordship)','Stratford','ctsw','mansion','standing',41.14991,-73.12419,'exact','view','drive','','1869; moved by 1899',
  'Waldemere was the third of P. T. Barnum\'s four Bridgeport mansions, put up in 1869 beside Seaside Park and lived in until he built Marina next to it in 1888 and 1889. It was not simply torn down: it was cut up. One piece crossed the water to Lordship on a barge and became a house by the beach. The local paper calls it the library and says it was moved in 1899; the Connecticut Post called it the center parlor. A second piece, part of a bedroom wing, was built into a house at Rennell Street and Atlantic Avenue in Bridgeport.',
  look='A Victorian house near the shore, given by the Bridgeport library as 1 Pauline Street. The local paper says it can still be seen from the beach near Lordship. Nothing marks it as Barnum\'s in the sources read.',
  hook='A room of Barnum\'s mansion that went to sea on a barge and is still somebody\'s house.',
  accn='Private home at 1 Pauline Street; not open. Look from the street. Beach parking in Stratford was not checked.',
  links=[['Bridgeport History Center: Barnum\'s later years','https://bportlibrary.org/hc/barnum-and-related-items/p-t-barnumthe-later-years/'],['Stratford Crier','https://stratfordcrier.com/a-woman-of-substance/'],['Connecticut Post, 2009, reprinted','https://centralshistory.blogspot.com/2014/11/last-remains-of-pts-mansion.html']],
  conf='mixed', brick='?'),

N('barnum-marina-gates-bridgeport','Marina gates (P. T. Barnum\'s last mansion)','Bridgeport','ctsw','mansion','traces',41.16327,-73.19123,'area','view','drive','','1888–1889; razed 1961',
  'Marina was the last of P. T. Barnum\'s four Bridgeport houses, a brick one begun beside the old Waldemere because he wanted a home without drafts. He had a stroke here in 1890 and died here in April 1891. The University of Bridgeport bought it from the family in the 1940s and tore it down in 1961 for a dining hall. His other two houses are gone completely: Iranistan, with its onion domes, burned in December 1857, and Lindencroft was razed in 1924.',
  look='Look for stone and wrought-iron gates with a large M on them, at Marina Circle near Iranistan and Waldemere Avenues; a newspaper found them standing in 2009, and the Bridgeport library\'s history page says an iron gate with an M is what remains. The exact spot was not found on the aerial. Late Victorian houses of the Marina Park historic district stand close by.',
  hook='All that is left of the showman\'s last house: a gate with an M.',
  accn='By the University of Bridgeport campus and Seaside Park; look from the public street. Parking was not checked.',
  links=[['Bridgeport History Center: Barnum\'s later years','https://bportlibrary.org/hc/barnum-and-related-items/p-t-barnumthe-later-years/'],['Connecticut Post, 2009, reprinted','https://centralshistory.blogspot.com/2014/11/last-remains-of-pts-mansion.html'],['Barnum\'s four mansions','https://www.schoolfieldcountryhouse.com/the-house/2018/2/19/the-greatest-showmans-showplaces-the-homes-of-pt-barnum'],W('Iranistan')],
  brick='?',
  arch='Longstaff and Hurd', archw='Wikipedia\'s list of historic mansions in the United States'),
]

PIN_NOTES={
 'lockwood-mathews-mansion-norwalk':"OpenStreetMap's point for the named building; the spring 2023 aerial shows the ring on the big cross-shaped house in Mathews Park.",
 'mark-twain-house-hartford':"OpenStreetMap's point for the named house; the spring 2023 aerial shows the ring on it, on its lawn south of Farmington Avenue.",
 'mailands-mcauliffe-hall-fairfield':"OpenStreetMap's point for the building it names McAuliffe Hall moved about 14 m onto the middle of its roof; the spring 2023 aerial shows a long steep-roofed building with many dormers, a parking lot on its north side and lawn to the south.",
 'copper-beech-farm-greenwich':"OpenStreetMap's building at Wikipedia's coordinate; the spring 2023 aerial shows the ring on the large house above the shore, with its terraced garden and pool to the south.",
 'indian-harbor-benedict-greenwich':"A map listing's coordinate for the former Benedict estate, moved 13 m on the spring 2023 aerial to the middle of the big red-roofed house at the tip of the point.",
 'conyers-farm-stone-barn-greenwich':"OpenStreetMap's address point for 941 North Street and the building there; the spring 2023 aerial shows the ring on one large long building at the edge of the polo field.",
 'marion-castle-stamford':"OpenStreetMap's point for the named building; the spring 2023 aerial shows the ring on it, beside Rogers Road.",
 'waldemere-parlor-stratford':"OpenStreetMap's address point for 1 Pauline Street and the building at it; the spring 2023 aerial shows the ring on a detached house behind the beach.",
 'barnum-marina-gates-bridgeport':"OpenStreetMap's point for the street called Marina Park Circle; the spring 2023 aerial shows an open green with streets round it, and gates are too small to be told apart, so the pin marks the area only.",
}
