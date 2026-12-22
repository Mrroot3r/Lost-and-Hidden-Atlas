# County courthouses of Vermont the Atlas did not yet have.
# Read from Wikipedia, the National Register records and forms, SAH Archipedia and courthouses.co.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def F(g): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + g]
def CC(n): return ['courthouses.co: the county\'s courthouses', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_vt','label':'County courthouses, Vermont','added':'2026-12-22 15:33'}

PLACES=[
N('chittenden-county-superior-courthouse-burlington','Chittenden County Superior Courthouse (old U.S. Post Office and Custom House)','Burlington','vtn','gov','standing',44.47564,-73.21199,'exact','view','drive','','1903–1907',
  'The federal government built this as Burlington\'s post office and custom house, to a design from the office of James Knox Taylor; Wikipedia dates it 1906 and SAH Archipedia 1903 to 1907. It later served as an Army Reserve center, and the county took it over in the 1970s. The county\'s courthouse next door, a many-colored stone building of 1872, burned on February 9, 1982.',
  look='A three-story block faced in marble and dressed granite, with big grooved marble blocks at street level and pairs of tall Ionic columns above, under a stone railing. SAH Archipedia notes marble and ironwork at the entrances and woodwork inside carved by Albert Whittekind.',
  hook='A marble post office that ended up as the county courthouse.',
  accn='A working courthouse at 175 Main Street, at the corner of Church Street. Seen from the street; visiting hours were not checked.',
  links=[W('Chittenden County Superior Courthouse'), NR('72000114'), ['SAH Archipedia: Chittenden County Courthouse','https://sah-archipedia.org/node/20672']],
  conf='mixed', brick='no', bcol='none', arch='James Knox Taylor', archw='National Register record'),

N('rutland-county-courthouse-rutland','Rutland County Courthouse','Rutland','vt','gov','standing',43.60715,-72.97594,'exact','view','drive','','1869',
  'The county\'s courthouse of 1792, on Main Street, burned in 1868, and this one went up the next year across from the federal courthouse and post office, now the Rutland Free Library, to make a pair with it. SAH Archipedia credits John Cain, a builder and newspaperman, and J. J. R. Randall; another source has Randall as architect and Cain as contractor, and a cost of $72,000.',
  look='An elaborate brick courthouse with hooded windows, keystones of different colored marbles, a Doric porch and a domed cupola. The cupola was over the middle of the roof until 1888, when it was moved forward above the entrance. Interior not checked.',
  hook='Marble-country courthouse whose dome was slid to the front in 1888.',
  accn='A working county courthouse at 83 Center Street, at Court Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Rutland Courthouse Historic District'), ['SAH Archipedia: Rutland County Courthouse','https://sah-archipedia.org/node/20911'], CC('44362'), NR('76000148')],
  conf='mixed', brick='yes', bcol='red', arch='J. J. R. Randall', builder='John Cain', archw='courthouses.co: architect Randall, contractor Kain; SAH Archipedia credits both men'),

N('washington-county-courthouse-montpelier','Washington County Courthouse','Montpelier','vtc','gov','standing',44.26084,-72.57724,'exact','view','drive','burned','1844; rebuilt 1880',
  'B. F. Walker designed this as a Greek temple in 1844. It was lengthened in 1879, and the very next year a fire wrecked the second floor and the tower. The county rebuilt in the fashion of 1880, with fireproof metal sheathing, 22 feet more length and a new tower, so the building wears two styles nearly forty years apart.',
  look='A gable-fronted brick building, painted, with four two-story wooden Doric columns and pilasters capped in Barre granite. On top is a two-stage tower with a mansard cap, a clock face on each side by E. Howard, iron cresting and a bell from the Meneely foundry. The courtroom inside was remodeled in 1968 and 1969.',
  hook='An 1840s temple wearing an 1880s hat, thanks to a fire.',
  accn='A working county courthouse at 61 State Street, a short walk from the State House; the grounds are public. Visiting hours were not checked.',
  links=[F('f9f593ec-2357-4027-bd39-d66487582b06'), NR('78000246')],
  conf=None, brick='no', bcol='painted', arch='B. F. Walker', archw='National Register form for the Montpelier Historic District: "It was designed by B.F. Walker"'),
]

PIN_NOTES={
 'chittenden-county-superior-courthouse-burlington':'OpenStreetMap has the building by name; the aerial shows the U-shaped block at the corner of Church and Main Streets.',
 'rutland-county-courthouse-rutland':'OpenStreetMap has the building by name; the aerial shows the hip-roofed courthouse with its red dome toward Center Street.',
 'washington-county-courthouse-montpelier':'OpenStreetMap has the building by name; the aerial shows the long gabled building with the tower at its State Street end.',
}
