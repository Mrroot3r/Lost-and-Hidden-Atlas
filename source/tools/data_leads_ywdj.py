# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Three places added: the Milwaukee-Downer "Quad" and the Cudahy Tower in Milwaukee, Wisconsin, and Ladbury Church
# near Dazey, North Dakota. Sources: the National Register records and forms, Wikipedia read as raw text,
# SAH Archipedia (Buildings of Wisconsin) and Radio Milwaukee.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
REC=lambda ref,t: L('National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+ref)

BATCH={'key':'leads_ywdj','label':'Leads settled: a Milwaukee college quad, a lakefront apartment tower and a moved prairie church','added':'2026-12-23 06:55'}

PLACES=[
N('milwaukee-downer-quad','Milwaukee-Downer "Quad" (Merrill, Holton, Johnston and Greene Halls)','Milwaukee','wi','school','standing',43.07830,-87.87860,'site','view','walk','','1897–1905',
  "Milwaukee-Downer College was formed in 1895 when Milwaukee College and Downer College of Fox Lake merged, and for years it was the only four-year liberal arts college for women in the Midwest, the Register form says. Ground was broken for Merrill and Holton Halls in 1897 and they were finished in 1899, when the college moved in; Johnston and Greene Halls followed over the next six or seven years. All four were designed by the Milwaukee architect Alexander C. Eschweiler. In 1964 the college merged into Lawrence University at Appleton, and the University of Wisconsin-Milwaukee took over the campus.",
  look="Four Collegiate Gothic buildings of red sandstone and red pressed brick with terra-cotta trim, three of them round a semicircular drive called the horseshoe at the north-west corner of Hartford and Downer Avenues. Merrill Hall, the old classroom building at the north end, has a four-storey square entrance tower with crenellated parapets and corner turrets and a round observatory tower; Holton Hall, the first dormitory with its gymnasium wing, is on the west side; Johnston Hall, on the east side along Downer Avenue, has a string course of carved heads and grotesques; Greene Hall, built as the library, is the chapel-like building north of Johnston along Downer Avenue. The 1974 form says the slate roofs had been replaced with asphalt. Interiors not checked.",
  hook="A women's college that was the only one of its kind in the Midwest, still standing round its horseshoe drive.",
  accn="Owned by the University of Wisconsin-Milwaukee and in university use. The buildings can be seen from Hartford and Downer Avenues and the campus walks; going inside was not checked. Street parking on the neighbourhood streets is limited; the campus has its own parking.",
  links=[W('Milwaukee-Downer "Quad"'),REC('74000106','Milwaukee-Downer "Quad"'),L('National Register form: Milwaukee-Downer "Quad" (1974)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/74000106_text'),W('Milwaukee-Downer College'),L('SAH Archipedia: University of Wisconsin-Milwaukee','https://sah-archipedia.org/buildings/WI-01-MI175')],
  brick='yes',bcol='red',arch='Alexander C. Eschweiler',archw='National Register form (1974): "The architect was Alexander C. Eschweiler"',
  apart='greene-memorial-museum-milwaukee: the Greene Memorial Museum of 1913 is a separate building on the same campus, not Greene Hall'),

N('cudahy-tower-milwaukee','Cudahy Tower (Buena Vista Flats)','Milwaukee','wi','landmark','standing',43.04132,-87.89984,'site','view','walk','','1908–1929',
  "An apartment building in two parts put up twenty years apart on the bluff above Lake Michigan. Patrick Cudahy, of the meat-packing family, built the seven-storey south end in 1908 and 1909 to designs by Ferry and Clas, and it opened in 1909 as the Buena Vista Flats, faced in white glazed brick, then a new material; the fourteen-storey north tower by Holabird and Root followed in 1928 and 1929 in white glazed terra-cotta to match, SAH Archipedia says. Radio Milwaukee says it was laid out so that every apartment has a view of the lake and the park. The two parts have been joined inside since 1929 and it is still a rental apartment building.",
  look="Two white buildings, plain to see from the lakefront: the older seven-storey block with deep light courts and big windows, and the taller, flatter tower of 1929 behind it. Interior not checked.",
  hook="A meat-packer's lakefront flats of 1909, with a 1929 tower dressed to match.",
  accn="Private apartments, at 925 East Wells Street, at the corner of North Prospect Avenue, downtown. See it from the street; the building is not open to visitors. Street and garage parking downtown.",
  links=[L('SAH Archipedia: Cudahy Tower Apartments','https://sah-archipedia.org/node/21478'),L('Radio Milwaukee: the Cudahy Tower','https://radiomilwaukee.org/story/urban-spelunking/built-with-luxury-and-lake-views-the-cudahy-tower-is-a-downtown-gem')],
  brick='no',bcol='glazed',arch='Ferry and Clas; Holabird and Root',archw='SAH Archipedia: "1908-1909, Ferry and Clas; 1928-1929, Holabird and Root"'),

N('ladbury-church-dazey','Ladbury Church (Union Congregational Church) and Sunnyside Cemetery','Dazey','nd','worship','standing',47.22607,-98.07516,'exact','view','drive','','1899–1900; moved 1926',
  "A small wooden Gothic Revival church built in 1899 and 1900 as the first church in Kensal, shared by the whole town whatever its members' denomination. When Kensal sold it in 1926, the people of this farm neighbourhood bought it, set it on a trailer and pulled it about twenty-five miles by tractor to land given by the Ladbury family beside Sunnyside Cemetery, and renamed it, the Register form says. It held its last regular services in 1936 but was never abandoned: it has been used since for Memorial Day picnics and services, funerals, gatherings and a few weddings. Volunteers helped by Preservation North Dakota mended its foundation and roof in 2001, and it was listed on the National Register in 2005.",
  look="A white clapboard church with bands of fish-scale shingles above a belt course, pointed Gothic windows and a corner tower with a crenellated parapet and an octagonal spire, and a cemetery of plain granite headstones on the slope behind it, among fields. The 2005 form describes the inside: original pews, a pressed-metal ceiling, a raised chancel, some of the original etched glass, and a restored kerosene cook stove; the inside was not seen.",
  hook="A town's church pulled twenty-five miles across the prairie by tractor in 1926.",
  accn="Owned by the Sunnyside Cemetery Association (2005). It stands on a dirt road with a small parking lot, about 6 miles east of Dazey on ND 26, then 3 miles north and a quarter-mile west, as the Register gives it. Look from the road and the lot; the church opens for occasional events, which were not checked, and the land round it is farmed.",
  links=[W('Ladbury Church'),REC('05001140','Ladbury Church'),L('National Register form: Ladbury Church (2005)','https://npgallery.nps.gov/GetAsset/e4272cf0-5bc6-4d19-af8a-f5d30dec6ac2')],
  brick='no'),
]

PIN_NOTES={
 'milwaukee-downer-quad':'The National Register list point for the Quad, at the horseshoe drive north-west of Hartford and Downer Avenues.',
 'cudahy-tower-milwaukee':'Address lookup of 925 East Wells Street.',
 'ladbury-church-dazey':'Moved onto the small building seen on the aerial in the northern half of the property, south of the east-west dirt road, with the cemetery\'s headstones below it to the south; it agrees with the corner coordinates in the 2005 Register form and with OpenStreetMap\'s point for the church.',
}
