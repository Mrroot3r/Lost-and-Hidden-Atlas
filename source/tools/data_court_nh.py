# County courthouses of New Hampshire the Atlas did not yet have.
# Read from Wikipedia, the National Register records and forms, courthouses.co, the Conway and Laconia Daily Sun and OpenTable.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def F(g): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + g]
def CC(n): return ['courthouses.co: the county\'s courthouses', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_nh','label':'County courthouses, New Hampshire','added':'2026-12-22 15:33'}

PLACES=[
N('carroll-county-courthouse-ossipee','Carroll County Court House (old courthouse)','Ossipee','nhl','gov','standing',43.68504,-71.1173,'exact','view','drive','','1916',
  'The county\'s 1839 courthouse stood on this spot. Its replacement was put out to bid in September 1915, designed by Albert H. Dow, who came from nearby Tuftonboro and worked in Boston; the masons had finished by the middle of January and the spring court opened in it on May 23, 1916. The last court left in 2004, the Ossipee Historical Society bought it for $1 and could not keep it up, and in 2023 the county sold it for $1 again. In September 2025 it opened as a charter school with 17 pupils.',
  look='Red brick with limestone corner blocks and keystones, a slate roof and a two-story wooden porch on paired Doric columns, over a wide doorway with a fan-shaped window of 22 panes. The tall courtroom fills the middle of the building, between the front and back wings. Inside altered for the school; not checked.',
  hook='Sold for a dollar, twice.',
  accn='North Star Academy, a public charter school, 20 Courthouse Square, Ossipee village. Look from the square; it is a working school and is not open to visitors.',
  links=[W('Carroll County Court House (New Hampshire)'), F('27c71d38-fae5-47a2-8c1a-8c508f2930df'), NR('07000949'), CC('44981'),
         ['Conway Daily Sun, September 22, 2025: the school opens in the old courthouse','https://www.conwaydailysun.com/news/local/north-star-academy-opens-its-doors-in-ossipee/article_5373b264-e7aa-4716-b801-1200a56a9636.html']],
  conf=None, brick='yes', bcol='red', arch='Albert H. Dow', builder='Wallace Building Company', archw='National Register form'),

N('cheshire-county-courthouse-keene','Cheshire County Courthouse','Keene','nhs','gov','standing',42.93441,-72.27974,'exact','view','drive','','1858–1859',
  'The first foundation stones went down on April 26, 1858, some of the stone reused from the county records building that had stood here, and the courts moved in on March 15, 1859. Gridley J. F. Bryant of Boston drew the plans and Joel Bullard of Alstead built it for nearly $28,000. It is thought to be the oldest courthouse in regular use in New Hampshire.',
  look='Two stories of local red brick on rough granite, with round-headed windows, an arched porch on brick piers and a granite band between the floors. An eight-sided belfry with a gilded roof and a weathervane sits on top. The Register form says the iron window shutters, woodwork and staircases survive inside.',
  hook='Foundation to first court in under eleven months, winter included.',
  accn='A county courthouse at 12 Court Street, just off Central Square; the grounds are public. Visiting hours were not checked.',
  links=[W('Cheshire County Courthouse'), F('01f2397d-c24d-4a73-807d-972d63158e16'), NR('78000210')],
  conf=None, brick='yes', bcol='red', arch='Gridley J. F. Bryant', builder='Joel Bullard', archw='National Register form'),

N('grafton-county-courthouse-woodsville','Grafton County Courthouse (old courthouse, Woodsville)','Woodsville','nhw','gov','standing',44.15162,-72.03786,'exact','view','drive','','1889–1890',
  'Grafton County held its court at Haverhill Corner until the railroads made Woodsville the place everyone could reach; a town history says that is what drew the courthouse and county offices away. This one was put up in 1889 and 1890, designed by C. Willis Damon of Haverhill, Massachusetts, and built by S. S. Ordway. The county moved out to North Haverhill in 1972 and the building became housing.',
  look='A two-story red-brick building on a coarse stone foundation, with a hipped roof and a big square brick corner tower with a steep cap. The brick Woodsville Opera Building is a short walk up the street. The inside is private.',
  hook='The railroad moved the county seat; now people live in it.',
  accn='Private housing at 35 South Court Street, off Central Street. Look from the street.',
  links=[CC('44978'), ['History of the Town of Haverhill, New Hampshire: Woodsville','https://ldsgenealogy.com/NH/books/History-of-the-town-of-Haverhill-New-Hampshire-part-47.htm']],
  conf=None, brick='yes', bcol='red', arch='C. Willis Damon', builder='S. S. Ordway', archw='courthouses.co, the entry for the old courthouse in Woodsville'),

N('hillsborough-county-courthouse-nashua','Hillsborough County Courthouse (former; later the Registry of Deeds)','Nashua','nhs','gov','standing',42.76142,-71.46436,'exact','view','drive','','1901–1903',
  'Nashua outgrew its old court rooms in the 1890s, and in February 1901 the legislature let the county spend up to $130,000 on a new courthouse. The land came from Dr. Edward Spalding, whose house was moved off it. The building was finished in the spring of 1903, with vaults and jail cells in the basement. The National Register names the architects as Dana and Woodbury; Wikipedia names Daniel H. Woodbury of Dean and Woodbury. The courts have since moved to Spring Street.',
  look='A red-brick block on a rough granite basement, trimmed with granite and cast stone, with heavy grooved corners and a carved eagle in the pediment over the entrance. It had a low dome, taken off some time after 1946. The windows and doors are modern. Interior not checked.',
  hook='There used to be a dome on it.',
  accn='A county building at 19 Temple Street, a block east of Main Street. Seen from the street; what is in it now and any hours were not checked.',
  links=[W('Hillsborough County Registry of Deeds'), F('b9db6b52-861c-4a81-96ad-a90d17916ff3'), NR('85001196')],
  conf='mixed', brick='yes', bcol='red', arch='Dana and Woodbury', archw='National Register form'),

N('old-sullivan-county-courthouse-newport-nh','Old Sullivan County Courthouse','Newport','nhs','gov','standing',43.36456,-72.17203,'exact','open','drive','','1825–1826',
  'Newport built this before there was a Sullivan County, to win the county seat. The town voted $2,000 in January 1825 and private gifts paid the rest; the building was certified complete on February 11, 1826, with the court upstairs and the town hall below. The county was set up in 1827, and the voters chose Newport over Claremont. It was later the Central School, from 1896 the Grange hall, a district courthouse again, and now a restaurant.',
  look='A two-and-a-half-story red-brick building on a knoll, with end chimneys and a projecting front bay that carries a wooden bell tower. The door has sidelights and a deep fan arch, with a flat-topped three-part window above. Inside is the dining room of the Old Courthouse restaurant.',
  hook='They built the courthouse first and got the county afterwards.',
  accn='The Old Courthouse restaurant, 30 Main Street, behind the Newport Opera House. The hours are the restaurant\'s, from its booking page; check before you go.',
  links=[W('Old Sullivan County Courthouse'), F('4d620bbb-16a0-4841-98d3-64877bac0eee'), NR('73000178'), CC('44989'),
         ['The Old Courthouse restaurant on OpenTable','https://www.opentable.com/r/the-old-courthouse-newport?lang=fr']],
  conf=None, brick='yes', bcol='red', hours='Lunch Wednesday to Saturday from 11:30 a.m.; dinner Wednesday to Saturday from 5 p.m.; Sunday brunch from 9 a.m.'),
]

PIN_NOTES={
 'carroll-county-courthouse-ossipee':'OpenStreetMap has the street address; the point was on the road, so it was moved on the aerial onto the I-shaped, hip-roofed courthouse on the south-west side of the square.',
 'cheshire-county-courthouse-keene':'OpenStreetMap has the street address; moved about 25 m on the aerial onto the slate-roofed building with the gilded belfry.',
 'grafton-county-courthouse-woodsville':'The street address placed it south of the Woodsville Opera Building; on the aerial the pin was put on the hip-roofed building there whose north-east corner tower throws a long shadow, which matches the description.',
 'hillsborough-county-courthouse-nashua':'OpenStreetMap has the building by name; the aerial shows the flat-roofed block with its rear wing at that point.',
 'old-sullivan-county-courthouse-newport-nh':'OpenStreetMap has the restaurant in it by name; the aerial shows the gabled building with its belfry on the west side, behind the opera house.',
}
