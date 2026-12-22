# Historic mansions, Maryland: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked:
# Glenview in Rockville, Evergreen in Baltimore, the Shaw Mansion in Barton, Hartefeld Hall at Pioneer Point and Wye Hall on Wye Island.
# Read from Wikipedia, the National Register records and forms, and the pages of the City of Rockville, the Johns Hopkins
# University Museums and the Maryland Historical Trust, and local write-ups of Pioneer Point.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_mary','label':'Historic mansions, Maryland','added':'2026-12-22 15:38'}

PLACES=[
N('glenview-mansion-rockville','Glenview Mansion (Glenview Farm)','Rockville','md','mansion','standing',39.08657,-77.12929,'exact','open','drive','','1838; rebuilt 1926',
  'About two dozen enslaved people built the first Glenview in 1838 and cleared and worked the farm of Richard and Catharine Bowie round it. In the 1920s Irene and James Alexander Lyon of Washington hired the young firm of Porter and Lockie to swallow the old house in a five-part country mansion, finished in 1926. The city of Rockville bought it in 1957 for $125,000, and the grounds are its civic center park.',
  look='Buff granite laid as random ashlar, with a rosy cast, under slate roofs: a middle block with a two-story white portico, and lower wings joined on by links. The entry hall inside is said to cover the footprint of the 1838 house. Round it are terraced lawns, boxwood parterres, the Lyon daughter\'s playhouse of 1936 (now the Civic Center Cottage) and the old iron entrance gates on Baltimore Road.',
  hook='A 1926 mansion with an 1838 farmhouse inside it.',
  accn='Owned by the City of Rockville, 603 Edmonston Drive, in Rockville Civic Center Park, with parking on the grounds. Free. The hours are those of the art gallery upstairs. The city closes the house, gardens and front lawn on private-event days and lists the dates on its Glenview page, so check before you go.',
  links=[W('Glenview Mansion (Rockville)'),['City of Rockville: Glenview Mansion','https://www.rockvillemd.gov/glenview'],['City of Rockville: art gallery','https://www.rockvillemd.gov/places/glenview-mansion-art-gallery'],NR('07001073','Glenview Farm')],
  brick='no', bcol='none', hours='Monday to Friday 9 a.m. to 4:30 p.m.; closed city holidays and private-event days',
  arch='Porter and Lockie', archw='National Register record: Irwin S. Porter and Joseph A. Lockie, with James H. Small III as landscape architect; Wikipedia: the firm of Porter and Lockie'),

N('evergreen-house-baltimore','Evergreen Museum and Library (Evergreen House)','Baltimore','md','mansion','standing',39.34907,-76.62085,'exact','open','drive','','1850s',
  'Built between 1850 and 1860, by tradition for the Broadbent family, and bought in 1878 by the Garretts of the Baltimore and Ohio Railroad, who kept adding to it for sixty years. The 1885 wing held a billiard room, bowling alley and gymnasium; in 1922 the gymnasium became a private theater and the alley an art gallery. The family left it to Johns Hopkins University in 1952.',
  look='A cream-painted brick house with a tall two-story portico of fluted Corinthian columns at the head of a wooded drive, and 48 rooms behind it: a theater with stenciled decoration by Leon Bakst, the Ballets Russes designer, a library of about 30,000 books, mosaic floors, and a bathroom tiled in gold mosaic. The brick carriage house and formal gardens are still there.',
  hook='A railroad family\'s house with a gold bathroom and a theater painted by the Ballets Russes\' designer.',
  accn='Run by the Johns Hopkins University Museums at 4545 North Charles Street, with free parking. Inside by guided tour only, about 75 minutes, ten people at most, cashless; the grounds tour is free. Its page gives closures on December 24 and 25 and from December 28 to January 1.',
  links=[W('Evergreen Museum & Library'),['Johns Hopkins University Museums: visitor information','https://museums.jhu.edu/evergreen-museum-library/visitor-info/'],NR('83002932','Evergreen House')],
  brick='no', bcol='painted', hours='Tuesday to Sunday 11 a.m. to 4 p.m., by guided tour',
  arch='Charles L. Carson; Laurence Hall Fowler', archw='National Register form: Charles L. Carson for the 1885 additions, Laurence Hall Fowler for the theater and all later work; the first house is only attributed to Niernsee and Neilson'),

N('shaw-mansion-barton','Shaw Mansion','Barton','md','mansion','standing',39.54181,-79.00691,'exact','view','drive','','1872',
  'Andrew Shaw built this big Italianate house above the coal valley of Georges Creek and finished it at Christmas 1872. When it was listed on the National Register in the 1980s it belonged to a church school. The state\'s record calls it one of the finest and best-preserved Italianate houses in the valley.',
  look='A large brick house on a dressed-stone foundation, with an off-center cross plan, laid in an odd bond: six courses of stretchers between each patterned course. The windows have brick lintels with carved stone keystones and stops. Inside, by the 1980s record, were its original stair, woodwork and marbled iron mantels. A brick outbuilding stands near it.',
  hook='A coal-valley mansion finished on Christmas Day.',
  accn='Private; who owns it now was not checked, and it is not known to be open. It stands a few hundred yards back on the west side of Maryland Route 36, at Laurel Run Road, facing the road and the creek. Look from the public road only.',
  links=[W('Shaw Mansion (Barton, Maryland)'),['Maryland Historical Trust: Shaw Mansion','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=886'],['National Register form','https://npgallery.nps.gov/GetAsset/e2539657-dfc1-4fa5-abe1-960732741d63'],NR('85001345','Shaw Mansion')],
  brick='?',
  builder='Andrew Shaw', archw='National Register form: Andrew Shaw constructed the house'),

N('hartefeld-hall-pioneer-point-centreville','Hartefeld Hall (Pioneer Point)','Centreville','md','mansion','standing',39.07751,-76.14376,'exact','ask','drive','','1925–',
  'John J. Raskob, the businessman who built the Empire State Building, bought 1,600 acres here in 1925 and put up this 19-room house, later adding another for his thirteen children. In 1972 the Soviet government bought the house and 45 acres as a retreat for its diplomats; Russia had it after 1991. The United States ordered it shut at the end of 2016 over election hacking. No newer word on its state was found.',
  look='A red brick Georgian house in Flemish bond on the point where the Corsica River meets the Chester, with old boxwoods between it and the water. Described inside: teak floors and a library paneled in walnut.',
  hook='The Empire State Building\'s builder made it; the Soviets turned it into a dacha.',
  accn='Russian government property, ordered shut at the end of 2016, and off limits. No public road or path passes the house, and woods stand between it and both rivers, so there may be nothing to see from the water either. Do not go in and do not land.',
  links=[W('Pioneer Point, Maryland'),['Eastern Shore Brent: Pioneer Point, part 1','https://easternshorebrent.com/2017/01/12/pioneer-point-part-1/'],['Common Sense for the Eastern Shore','https://www.commonsenseeasternshore.org/will-the-russians-come-back-to-the-eastern-shore'],['CBS Baltimore, July 2017','https://cbsnews.com/baltimore/news/trump-admin-russian-property-md']],
  conf='mixed', brick='yes', bcol='red'),

N('wye-hall-wye-island','Wye Hall','Queenstown','md','mansion','standing',38.88903,-76.11865,'exact','boat','boat','','1792 terraces; house 1937–1938',
  'William Paca, a signer of the Declaration of Independence and governor of Maryland, had a five-part mansion built here about 1792 on great earth terraces raised by the people he enslaved. It burned in 1879 and was patched up on its old walls. In 1936 the businessman Wellesley Stillwell bought the ruinous house, and Tilden, Register and Pepper of Philadelphia set a new five-part brick mansion on the old foundations; it was finished in July 1938 for $176,590.',
  look='A long brick Georgian Revival house with slate roofs and two wings, on Paca\'s stepped terraces, which are the real survivor: two platforms up to eight feet high and more than 250 feet long. A smokehouse of Paca\'s time and a stable rebuilt in 1937 with round windows stand near it.',
  hook='A signer\'s earth terraces from 1792, with a 1937 mansion standing where his burned.',
  accn='A private home at the east end of Wye Island, not open. Its north side is on the Wye Narrows, where boats pass; the state land of Wye Island borders the other three sides, but no public view of the house from there was confirmed. Do not go up the drive.',
  links=[W('Wye Hall'),NR('15000759','Wye Hall')],
  brick='?',
  arch='Joseph Clark; Tilden, Register and Pepper', builder='Rupert and Fulenwider', archw='National Register form: Joseph Clark for the house of 1792, Tilden, Register and Pepper for the present one, Rupert and Fulenwider its contractor'),
]

PIN_NOTES={
'glenview-mansion-rockville':'On OpenStreetMap\'s building for the mansion; the aerial shows the long house and its terraces.',
'evergreen-house-baltimore':'On OpenStreetMap\'s museum point, which falls on the main house on the aerial.',
'shaw-mansion-barton':'Moved 76 m east from Wikipedia\'s coordinate, which is in trees, to the large cross-plan house with outbuildings on the aerial.',
'hartefeld-hall-pioneer-point-centreville':'Moved 13 m west from Wikipedia\'s coordinate to the middle of the large flat-roofed house on the aerial.',
'wye-hall-wye-island':'On OpenStreetMap\'s building at 505 Wye Hall Drive; the aerial shows a central block with wings on stepped terraces.',
}
