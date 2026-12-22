# County courthouses of Maine the Atlas did not yet have.
# Read from Wikipedia, the National Register records and forms, SAH Archipedia, courthouses.co and the Portland Press Herald.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def F(g): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + g]
def CC(n): return ['courthouses.co: the county\'s courthouses', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_me','label':'County courthouses, Maine','added':'2026-12-22 15:33'}

PLACES=[
N('androscoggin-county-courthouse-auburn','Androscoggin County Courthouse and Jail','Auburn','mes','gov','standing',44.09781,-70.2268,'exact','view','drive','','1857',
  'Androscoggin County was put together in 1854 from parts of four older counties, and the towns fought hard over which would be its seat. Auburn won, and the commissioners hurried up a courthouse and jail in one block to settle the matter; it was ready in 1857. The architect was Gridley J. F. Bryant of Boston and the builder Albert Currier, and a wing of about 1915 to 1920 copies their work.',
  look='A long two-story brick block on a high basement of cut stone, with round-arched windows set between brick pilasters, a steep hipped roof and an eight-sided tower with a cupola. The old jail, with its own hipped roof, is joined to the north side. Interior not checked.',
  hook='Built in a hurry so nobody could take the county seat away.',
  accn='A working county courthouse at 2 Turner Street; the grounds are public. Visiting hours were not checked. The jail behind it is in use and is not open.',
  links=[W('Androscoggin County Courthouse and Jail'), F('483c917e-1174-42b8-b124-699931332e72'), NR('83003633'), CC('43903')],
  conf=None, brick='yes', bcol='red', arch='Gridley J. F. Bryant', builder='Albert Currier', archw='National Register form'),

N('franklin-county-courthouse-farmington','Franklin County Courthouse','Farmington','mec','gov','standing',44.67155,-70.15173,'exact','view','drive','','1885',
  'For its first decades Franklin County held court in a converted meeting house on this spot. In 1885 it put up its first real courthouse here, designed by George M. Coombs of Lewiston, one of Maine\'s leading architects of the day. His son Harry S. Coombs designed the annex of 1917.',
  look='A red-brick courthouse in a small park at the north edge of downtown. The lower windows have flattened arches and the tall upper ones round heads, and there are terracotta mosaic panels above them in the projecting bays. A small square tower with a clock, a sheet-metal dome and a weathervane stands in the middle of the slate roof. Interior not checked.',
  hook='Father built the courthouse; son built the annex.',
  accn='A working county courthouse at 140 Main Street, on Anson Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Franklin County Courthouse (Maine)'), F('19a95a45-eb88-4246-ba2b-a5868f7a8ee9'), NR('83003641')],
  conf=None, brick='yes', bcol='red', arch='George M. Coombs', archw='National Register form'),

N('kennebec-county-courthouse-augusta','Kennebec County Courthouse','Augusta','mec','gov','standing',44.31474,-69.77717,'exact','view','drive','','1829–1830',
  'The county asked for a courthouse of "split stone" in 1828, and got one of the first Greek temple fronts in Maine. James Cochran drew the plans and oversaw the work with Robert C. Vose; the cornerstone was laid on May 29, 1829, and the courts moved in on June 1, 1830. It was finished two years before the Maine State House, and it grew in matching granite in 1851 and 1907.',
  look='Rough granite walls with smooth granite trim. The front has square stone piers below and a row of Doric columns above, with a cast-iron railing between them, under a full triangular pediment. The open wooden belfry, each corner held up by a cluster of three columns, was added within a few years. Interior altered several times.',
  hook='Maine\'s earliest Greek temple front, in split granite, and older than the State House.',
  accn='County offices at 95 State Street; most court business is now in the modern courthouse behind. The grounds are public. Visiting hours were not checked.',
  links=[W('Kennebec County Courthouse'), F('2745c2e6-b581-4970-910e-48377a49e7bf'), NR('74000169')],
  conf=None, brick='no', bcol='none', arch='James Cochran', builder='Robert C. Vose', archw='National Register form'),

N('knox-county-courthouse-rockland','Knox County Courthouse','Rockland','mec','gov','standing',44.104,-69.11167,'exact','view','drive','','1874–1875',
  'Knox County was split from Lincoln County in 1860 because Wiscasset was too far to go for court, and for years its offices were scattered through rooms in various buildings. The county borrowed $50,000 in 1874 to build this courthouse and had to borrow again when the cost reached $83,000 (another account says $81,000). Gridley J. F. Bryant of Boston designed it with Lewis P. Rogers, and it opened in 1875.',
  look='Three tall stories of brick with granite trim on a granite basement, with a porch on stone columns topped by four granite urns, a big pediment and a square cupola. The courtroom was described when new as 44 by 52 feet and 24 feet high, with windows 16 feet tall. The rest of the block is an addition of the 1970s. Interior not checked.',
  hook='Voted at $50,000, finished at $83,000.',
  accn='A working county courthouse at 62 Union Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Knox County Courthouse (Maine)'), F('9ed6542e-23e3-475f-a24a-17d6e7c13996'), NR('77000075'), CC('45039')],
  conf='mixed', brick='yes', bcol='red', arch='Gridley J. F. Bryant; Lewis P. Rogers', archw='National Register form'),

N('lincoln-county-courthouse-wiscasset','Lincoln County Courthouse','Wiscasset','mec','gov','standing',44.00427,-69.66798,'exact','view','drive','','1824',
  'Wiscasset gave the land beside its common in 1823 and put Nathaniel Coffin in charge; he chose the master builder Tileston Cushing of Bath. The model was Portland\'s early courthouse, and this one is said to be the oldest in Maine still used as a courthouse. It was made 18 feet longer in 1850, and an office wing came in 1949. One source credits the design to three men, Ebenezer Clap, John Dole and Isaac Reed; another names only Coffin and Cushing.',
  look='A gable-fronted brick courthouse on big blocks of cut granite, with a recessed arched doorway, marble window sills and a white wooden tower whose open eight-sided top has little Doric columns and a spire. The front is smooth pressed brick and the sides are in a patterned bond. Interior not checked.',
  hook='Maine\'s oldest courthouse still at work, about 200 years on.',
  accn='A working county courthouse at 32 High Street, beside the town common; the grounds are public. Visiting hours were not checked.',
  links=[['SAH Archipedia: Lincoln County Courthouse','https://sah-archipedia.org/buildings/ME-01-015-0030'], CC('45042')],
  conf='mixed', brick='yes', bcol='red', builder='Nathaniel Coffin; Tileston Cushing', archw='SAH Archipedia: Coffin oversaw the construction and chose Cushing to erect it'),

N('somerset-county-courthouse-skowhegan','Somerset County Courthouse','Skowhegan','mec','gov','standing',44.76731,-69.71794,'exact','view','drive','','1873',
  'In 1872 the county seat was moved from Norridgewock to Skowhegan on condition that Skowhegan quickly found room for the court. The commissioners rejected the rooms it offered and the two towns went to law. Abner Coburn, a former governor and perhaps the richest man in Maine, ended it by offering to pay for a courthouse in his own town. Charles F. Douglas designed it in 1873, and John Calvin Stevens lengthened it in 1904, repeating the first design outside.',
  look='Three stories of brick with stone trim, round-arched windows, heavy brackets under the roof and a small porch on granite posts. It had a cupola until 1904. A plainer flat-roofed wing of 1938 is at the back. The National Register form found the 1904 woodwork inside largely intact.',
  hook='A county-seat fight, ended by a governor with a checkbook.',
  accn='At 41 Court Street, at High Street; the grounds are public. Visiting hours were not checked. In 2024 the courts were due to move to a new building across High Street, with county offices staying on here.',
  links=[W('Somerset County Courthouse (Maine)'), F('731eef37-e739-4a96-affd-7c1ec3eb822b'), NR('84000332'), CC('43906'),
         ['Portland Press Herald, May 8, 2024: a new courthouse for Skowhegan','https://www.pressherald.com/2024/05/08/somerset-county-superior-courthouse-in-skowhegan-to-get-45-million-replacement/']],
  conf=None, brick='yes', bcol='red', arch='Charles F. Douglas; John Calvin Stevens', archw='National Register form: Douglas in 1873, Stevens in 1904'),

N('washington-county-courthouse-machias','Washington County Courthouse','Machias','men','gov','standing',44.71606,-67.45948,'exact','view','drive','','1853–1854',
  'Col. Benjamin S. Deane of Bangor, a militia officer with no recorded training as an architect, designed this courthouse in 1853, the same year as its near twin for Waldo County in Belfast. A storm in 1869 damaged it badly enough that the courtroom had to be rebuilt. The old county jail stands next door.',
  look='A brick building on a granite foundation, its gable treated as a full pediment, with tall arched windows that run up into the cornice and granite bands round the walls. A square open belfry on the front carries a pair of brass scales of justice. The Register form describes iron fire doors, iron window shutters and curving metal stairs inside.',
  hook='Brass scales of justice on top, iron shutters inside.',
  accn='A working courthouse and county offices at 85 Court Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Washington County Courthouse (Maine)'), F('2c208e43-5185-4e21-987f-1747099f8f5f'), NR('76000119'), CC('43879')],
  conf=None, brick='yes', bcol='red', arch='Benjamin S. Deane', archw='National Register form'),
]

PIN_NOTES={
 'androscoggin-county-courthouse-auburn':'OpenStreetMap has the building by name; moved about 20 m on the aerial onto the original courthouse at the corner of Turner and Court Streets, with the tower\'s shadow beside it.',
 'franklin-county-courthouse-farmington':'OpenStreetMap has the building by name; the aerial shows the hip-roofed courthouse in its small park at that point.',
 'kennebec-county-courthouse-augusta':'OpenStreetMap has the building by name; the aerial shows the slate-roofed old courthouse there, with the big modern courthouse behind it.',
 'knox-county-courthouse-rockland':'OpenStreetMap has the building by name; moved about 25 m on the aerial onto the old courthouse, the north-east arm of the U-shaped block.',
 'lincoln-county-courthouse-wiscasset':'OpenStreetMap has the building by name; moved about 18 m on the aerial onto the old gabled building with the tower, in front of the later wing.',
 'somerset-county-courthouse-skowhegan':'OpenStreetMap has the building by name; moved a few metres on the aerial to the middle of the green-roofed old part.',
 'washington-county-courthouse-machias':'OpenStreetMap has the building by name; the aerial shows the gabled courthouse with its belfry at the street end.',
}
