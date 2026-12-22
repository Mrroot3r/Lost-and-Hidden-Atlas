# Historic mansions, New Hampshire: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked.
# Windermere on Long Island and Castle in the Clouds (Lucknow) in Moultonborough, and the Amory House, Knollwood and Spur House in Dublin.
# Read from Wikipedia, the National Register forms, the Castle in the Clouds site, the Valley News and the Lake Winnipesaukee Historical Society.
from data_b import N
from data_ma import W

def NF(n, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/' + n + '_text']

BATCH={'key':'lpman_newh','label':'Historic mansions, New Hampshire','added':'2026-12-22 15:38'}

PLACES=[
N('windermere-long-island-moultonborough','Windermere, Long Island','Moultonborough','nhl','mansion','standing',43.63400,-71.34243,'exact','ask','drive','','1891–1893',
  'Dr. Frank Eugene Greene, who got rich on patent medicine, built this estate at the south end of the largest island in Lake Winnipesaukee. The building materials came by water, and a crew of a hundred or more lived in tents for two years while they put it up. The Greenes kept steam yachts for fishing parties and grand social events; the first, the Mohawk, burned in 1906. The main house and outbuildings are now private condominiums, with newer houses set round them.',
  look='A sprawling three-story wooden house, faced with clapboards and hand-cut shingles, wrapped in columned porches. Granite posts with iron gates mark the drive. The L-shaped barn, on a granite foundation, had stalls for ten horses and ten cows and a 2,000-gallon wooden water tank in its peak that fed the house by gravity.',
  hook='An island palace built by a camp of men in tents, from a fortune in patent medicine.',
  accn='Private condominiums; not open. The register form describes a paved road to the gates; how much shows from it was not settled, so do not go past them.',
  links=[W('Windermere (Moultonborough, New Hampshire)'),NF('79000195','Windermere'),['Lake Winnipesaukee Historical Society','https://www.lwhs.us/moultonboro/windermerejewel.htm']],
  brick='no',
  arch='J. H. Besarick', archw='National Register form: plans prepared by the Boston architect J.H. Besarick'),

N('amory-house-dublin','Amory House','Dublin','nhs','mansion','standing',42.89349,-72.10035,'exact','ask','drive','','1898–1899',
  'The Boston architect John Lavalle designed this summer house on the lower slope of Mount Monadnock for William Amory, who died in 1900. His widow Louise built a much bigger Italian villa up the hill about 1910 and let this one to summer tenants. Senator Albert J. Beveridge had it in 1910 and the historian Henry Adams in 1915. Of the villa only the ballroom is left.',
  look='A rambling white clapboard house in three parts under gambrel roofs, with half-round windows in the gable ends, odd half-octagon dormers and corner porches facing the mountain. The carriage house nearby repeats the same half-round window.',
  hook='Henry Adams rented it for a summer; the bigger house that replaced it is the one that vanished.',
  accn='Private home at the end of a long private road off Old Troy Road. The state\'s survey says it cannot be seen from the road. Not open.',
  links=[W('Amory House'),NF('83004006','Amory House')],
  brick='no',
  arch='John Lavalle', archw='National Register form: designed 1898-99 by architect John Lavalle of Boston'),

N('knollwood-dublin','Knollwood','Dublin','nhs','mansion','standing',42.89404,-72.05925,'exact','ask','drive','','1899–1900',
  'Franklin MacVeagh, a Chicago banker, had this big shingled summer house built in 1899 and 1900. He was later Secretary of the Treasury under President Taft, who stayed here twice in the summer of 1910. Taft came back in 1912 and planted two maples near the house, as the British ambassador James Bryce did too. Ernest Henderson, who founded the Sheraton hotels, bought the place in 1954.',
  look='A long shingled house on a plateau with Mount Monadnock in view: a hipped roof with flared chimneys, a main block shaped like an H, a wing running west, and a deep porch along the south side that swells into a half-circle at one point. A newspaper in 2025 gave it 13 bedrooms and about 14,500 square feet.',
  hook='A summer White House for a few days in 1910.',
  accn='Private home at 4 Windmill Hill Road, up a private drive; it was for sale in late 2025. The state\'s survey says it cannot be seen from the road. Not open.',
  links=[W('Knollwood (Dublin, New Hampshire)'),NF('83004039','Knollwood'),['Valley News, December 2025','https://vnews.com/2025/12/13/historic-mansion-dublin-sale/']],
  brick='no',
  arch='Shepley, Rutan and Coolidge', builder='Alamander L. Ball', archw='National Register form: architect Shepley, Rutan and Coolidge, builder Alamander L. Ball'),

N('spur-house-dublin','Spur House','Dublin','nhs','mansion','standing',42.90868,-72.06759,'exact','view','drive','','1901',
  'Charles A. Platt drew this house at the request of his sister, Mrs. Francis Jencks, for her husband\'s sister and that sister\'s husband, the physician E. Lindon Mellus. It sits on a spur of Beech Hill, below Beech Hill, the bigger house Platt finished for his own sister two years later, which was pulled down in 2021 after heavy vandalism. The artist Josefa Backus lived here from about 1920.',
  look='A two-story clapboard house under a hipped roof with a chimney at each end. The doorway has a Doric pediment, a round-topped window lights the stairs, and a pergola porch opens at one end. Walled terraces run round the south and west sides.',
  hook='The small house on the hill outlived the big one.',
  accn='Private home off Old Common Road; not open. A survey in 1979 found it visible from the road, but trees may have grown since. Do not go up the drive.',
  links=[W('Spur House'),NF('83004075','Spur House'),W('Beech Hill (Dublin, New Hampshire)')],
  brick='no',
  arch='Charles A. Platt', builder='Herbert Patterson', archw='National Register form: architect Charles A. Platt, builder Herbert Patterson'),

N('castle-in-the-clouds-moultonborough','Castle in the Clouds (Lucknow)','Moultonborough','nhl','mansion','standing',43.72836,-71.32198,'exact','open','drive','','1913–1914',
  'Thomas Gustave Plant made his money in shoes and built this stone house on a mountain shelf above Lake Winnipesaukee for his second wife, Olive. He called it Lucknow. Nearly a thousand men, hundreds of them Italian masons living in camps, put up the house, its outbuildings and forty miles of roads in 1913 and 1914. Bad investments took the money and the house was foreclosed on, but he was allowed to live here until he died in 1941. New owners opened it to tourists in the late 1950s. It was named a National Historic Landmark in December 2024.',
  look='A Craftsman house that seems to grow out of the ledge: walls of five- and six-sided stone blocks, heavy timber, a roof of clay tiles in browns and reds, and small leaded-glass windows. Among the sixteen rooms are a circular shower and a central vacuum cleaner, novelties in 1914. The lake lies below, and trails run over the land around.',
  hook='He lost the fortune and the castle, but his creditors let him stay in it until he died.',
  accn='Run by the Castle Preservation Society at 455 Old Mountain Road. There is a fee ($23 for an adult in 2026), and a trolley runs from the Carriage House to the mansion, the last at 4:15 p.m. The grounds and the land trust\'s trails are open sunrise to sunset all year. Days are the 2026 season\'s, from the castle\'s own page; check for the new year.',
  links=[W('Castle in the Clouds'),['Castle in the Clouds: hours and admission','https://www.castleintheclouds.org/hours-admission/'],NF('100002642','Lucknow')],
  brick='?', hours='2026 season: May 23 to October 25, every day, tickets 10 a.m. to 4 p.m.; mansion closes 5:30 p.m.',
  arch='J. Williams Beal and Sons', archw='Wikipedia and the National Register form',
  th=[43.72900,-71.32346], thn='Main parking (OpenStreetMap)'),
]

PIN_NOTES={
 'windermere-long-island-moultonborough':"Wikipedia's coordinate, moved 87 m to the mansion on the state's spring 2021-22 aerial: a large many-gabled house with porches among smaller ones, southwest of the L-shaped red-roofed barn the National Register form describes.",
 'amory-house-dublin':"Wikipedia's coordinate, moved 53 m on the state's spring 2021-22 aerial to the larger of two buildings on this drive, in a clearing; the smaller one 125 m north, by the drive, fits the form's carriage house.",
 'knollwood-dublin':"Wikipedia's coordinate, which falls in a field, moved 110 m north on the state's spring 2021-22 aerial to the large H-shaped house with a long wing to the west.",
 'spur-house-dublin':"Wikipedia's coordinate, moved 45 m on the state's spring 2021-22 aerial to the one house there, with a drive curving round its south and east sides as the National Register form says.",
 'castle-in-the-clouds-moultonborough':"OpenStreetMap's outline for the mansion, moved 24 m onto the middle of its red roof; the state's spring 2021-22 aerial shows it on its terrace with a curved wall.",
}
