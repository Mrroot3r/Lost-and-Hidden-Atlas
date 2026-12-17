# Malone and northern Franklin County, New York: places the Atlas did not yet have. In Malone: the Franklin County
# Courthouse (the fourth on its site since 1813), the Downtown and Residential historic districts, the house of Vice
# President William A. Wheeler (now the Elks lodge), Morningside Cemetery with Wheeler's grave, the county fairgrounds
# where the Fenians gathered, and the Ballard woolen mill (now the college's Malone campus). Elsewhere: the mill hamlet of St. Regis Falls and the Hastings Farmstead at Dickinson Center.
# Read from Wikipedia, the National Register records, the New York courts' legal history of Franklin County,
# uscountycourthouses.org, the State Review Board minutes of December 2020, historypointer.com's Register summaries,
# the Historical Marker Database, the Village and Town of Malone's waterfront revitalization inventory, a 1977 Rootdrinker
# newsletter (St. Lawrence University collections), North Country Community College, the NNY Tombstone Project, the
# Adirondack Park Agency's Waverly community spotlight and the New York Central Ottawa Division station pages.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
LWRP = L('Village and Town of Malone waterfront revitalization program, inventory (section II)','https://docs.dos.ny.gov/opd-lwrp/LWRP/Malone%20V&T/Original/Final/MaloneSII.pdf')
HMM = L('Historical Marker Database: Historic Malone','https://www.hmdb.org/m.asp?m=78997')

BATCH={'key':'malone_ojji','label':'Malone and northern Franklin County, New York','added':'2026-12-17 20:01'}

PLACES=[
N('franklin-county-courthouse-malone','Franklin County Courthouse','Malone','nny','civic','standing',44.84904,-74.29528,'exact','view','drive','','1930',
  "Franklin County has held court on this rise on West Main Street, a few rods west of the Salmon River bridge, since its first courthouse: a hip-roofed wooden building by Noah Moody, finished in 1813 at a cost of $5,757.25, with the sheriff's kitchen and two tiers of dark cells in its basement. A second courthouse followed on the same site in 1852 (with a separate stone jail, pulled down in 1892) and a third in 1883 at a cost of $35,000; the present Neo-Classical courthouse, the fourth, was built in 1930 on $425,000 of bonds. The courts' history gives 1813, 1852 and 1883 for the older buildings, while uscountycourthouses.org gives 1811, 1852 and 1885, and names William J. Beardsley as the designer of the 1930 building.",
  look="A masonry Neo-Classical courthouse on Main Street (US 11) between Amsden and Brewster streets, at 355 West Main Street. A four-storey addition for county offices was built on the north side in 1988, by the courts' history (uscountycourthouses.org says the building was enlarged in 2010); the court spaces were remodelled in 2007-08 and the main courtroom was restored to its original look in 2009. Interior otherwise not checked.",
  hook="The fourth courthouse on a hill where the first one's prisoners nearly burned their own jail down.",
  accn="A working county courthouse of the State of New York and Franklin County. Look from the street; the public goes in on court business, through whatever security the court keeps (not checked). Parking not checked.",
  links=[L('New York courts history: County Legal History, Franklin County (PDF)','https://history.nycourts.gov/wp-content/uploads/2019/07/County-Legal-History_Franklin-compressed.pdf'),L('uscountycourthouses.org: Franklin County, New York','https://uscountycourthouses.org/?p=21918'),HMM],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William J. Beardsley', archw='uscountycourthouses.org, Franklin County, New York: "William J. Beardsley is the building designer" of the 1930 courthouse'),

N('malone-downtown-historic-district','Malone Downtown Historic District','Malone','nny','town','standing',44.84930,-74.29250,'area','public','walk','','',
  "The commercial heart of Malone round the Salmon River crossing, listed on the National Register on March 3, 2021: 67 contributing buildings, two sites, a structure and an object, roughly bounded by Brewster, Main, Church and Elm streets and Wheeler Avenue. At the State Review Board in December 2020 the Malone Revitalization Foundation said state staff had counted about 300 old buildings in the village and suggested splitting them into three districts, of which this was the first. Two of its landmarks are gone: the 1848 Paddock Building on West Main Street, burned in 2017 and pulled down in 2021, and the Flanagan Hotel at Main and Elm, built in 1914 (Wikipedia says 1917), burned out in the late 1990s and demolished in April 2026.",
  look="Main Street's blocks either side of the river bridge, with the Horton Gristmill ruin, the Anselm Lincoln stone house, the armory and the post office (all listed on their own) close by. A Historical Marker Database marker, Historic Malone, stands in a small overlook lot at the east end of the US 11 bridge. The district's own description in its Register form was not read, so which buildings contribute was not checked.",
  hook="One of three districts carved out of a village of about 300 old buildings.",
  accn="Public village streets lined with private and business buildings; walk the sidewalks. The Historic Malone marker's overlook lot on East Main Street, south side, at the east end of the bridge, holds a few cars.",
  links=[L('historypointer.com: Malone Downtown Historic District (Register summary)','https://historypointer.com/nris/resource/100006217'),L('New York State Review Board minutes, December 3, 2020 (PDF)','https://www.parks.ny.gov/documents/shpo/srb/2020/182SRBMeetingMinutesDecember32020.pdf'),W('Flanagan Hotel (Malone, New York)'),L('WCAX, April 13, 2026: demolition of the Flanagan Hotel','https://www.wcax.com/2026/04/13/demolition-starts-former-north-country-hotel-vacant-nearly-30-years/'),HMM],
  conf='mixed', th=[44.84863,-74.29296], thn='Historic Malone marker overlook, East Main Street', brick='?', hours=''),

N('malone-residential-historic-district','Malone Residential Historic District','Malone','nny','town','standing',44.85480,-74.28930,'area','view','walk','','',
  "The old residential streets of Malone north and east of downtown, listed on the National Register on March 17, 2025. The Register summary gives its bounds as the Salmon River on the west and south, Fourth Street at the north end, and Prospect and Morton streets on the east.",
  look="Streets of houses inside those bounds; the Register form was not read, so the number of buildings, their dates and styles were not checked.",
  accn="Public village streets lined with private houses; look from the sidewalk.",
  links=[L('historypointer.com: Malone Residential Historic District (Register summary)','https://historypointer.com/nris/resource/100011536')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('wheeler-house-elks-lodge-malone','Home of William Almon Wheeler (Elks Lodge)','Malone','nny','landmark','standing',44.85128,-74.28853,'site','view','drive','','',
  "The Malone home of William Almon Wheeler (1819-1887), born in the village and schooled at Franklin Academy, who practised law here from 1845 and rose through the Assembly, the State Senate and Congress to be Vice President of the United States under Rutherford Hayes from 1877 to 1881. He came back to Malone when his term ended on March 4, 1881, died in 1887 and is buried in Morningside Cemetery. The state put up a marker at the house in 1932; the Historical Marker Database says the house is now Elks Lodge No. 1303.",
  look="The house at 67 Elm Street (NY 30) at the corner of Wheeler Avenue, with the 1932 state marker between the front fence and the Elks sign. Interior not checked.",
  hook="A vice president's house that became the Elks lodge.",
  accn="Used by the Elks lodge; look from Elm Street. Parking not checked.",
  links=[L('Historical Marker Database: Home of William Almon Wheeler','https://www.hmdb.org/m.asp?m=78983'),W('William A. Wheeler')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('morningside-cemetery-malone','Morningside Cemetery','Malone','nny','burial','standing',44.85311,-74.27609,'site','public','walk','cemeteries','',
  "The village cemetery of Malone at 21 Boyer Avenue, best known as the burial place of William A. Wheeler, the 19th Vice President of the United States, who died in Malone in 1887.",
  look="Burial sections laid out by changes in level, roads and grassed-over roads (the NNY Tombstone Project numbers them 2, 3, 6, 7, 12 and 12A). Wheeler's grave is here; where in the grounds was not checked.",
  hook="The grave of Vice President William A. Wheeler.",
  accn="Owner not checked. From Route 11 in Malone turn north on Raymond Street; the cemetery is about half a mile along on the right (NNY Tombstone Project). Cemetery rules and gate hours not checked.",
  links=[W('Morningside Cemetery (Malone, New York)'),W('William A. Wheeler'),L('NNY Tombstone Project: Morningside Cemetery','https://nnytombstoneproject.net/franklin/malone/morningside/morningside.htm')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('franklin-county-fairgrounds-malone','Franklin County Fairgrounds','Malone','nny','amuse','standing',44.84872,-74.27748,'area','view','drive','','1852',
  "The Franklin County Fair has been held on this ground since 1852, and Laura Ingalls Wilder described it in Farmer Boy, the book about Almanzo Wilder's boyhood on the farm in nearby Burke. The county historical society's marker adds that the fairground was the marshalling ground for two Irish Fenian invasions of Canada. Malone's waterfront inventory says the fair was first held in 1850, before it moved here.",
  look="The fairground off Spruce Street on the east side of the village, used for the county fair each August (livestock, exhibits, music, tractor pulls and a demolition derby, by Wikipedia). The aerial shows an oval track with long exhibition barns along its east side; their age was not checked.",
  hook="Farmer Boy's fair, and the camp ground for an invasion of Canada.",
  accn="The fair's grounds; open to the public during the fair in August (Wikipedia); other times not checked. The marker stands on East Main Street at Raymond Street.",
  links=[L('Historical Marker Database: Franklin Co. Fair','https://www.hmdb.org/m.asp?m=57179'),W('Malone, New York'),LWRP],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('ballard-mill-malone','Ballard Mill (North Country Community College, Malone)','Malone','nny','industry','standing',44.84618,-74.27992,'site','view','drive','','',
  "J. O. Ballard and Company's woolen mill on the Salmon River, which spun wool yarn and made the woollen winter wear Malone was known for; local histories list it with the McMillan woolen mill, the Tru-Stitch moccasin company and the bronze powder works among the village's industries of the early 1900s. By 1977 it was a derelict, windowless shell, and the Greater Malone Community Council was turning it into an arts centre, with North Country Community College leasing the third floor for classes in weaving, wood carving, quilting and printmaking and a theatre for plays, concerts and films. The college's Malone campus is now on the mill site.",
  look="The college's Malone campus at 75 William Street: on the aerial a long red-roofed building stands on the riverbank beside the Ballard Mill dam, which the waterfront inventory lists as a small run-of-river hydro dam. How much of the old mill fabric survives under the college's buildings was not checked; in 1977 its lobby was being fitted with marble and maple panels given by Paul Smith's College, and a Westinghouse generator was planned to make power from the river.",
  hook="A wool mill that became a craft school and then a college.",
  accn="North Country Community College's Malone campus; look from the street. The college's own page gives no visitor information. Parking not checked.",
  links=[LWRP,L('Rootdrinker newsletter, 1977: the Ballard Mill arts centre (St. Lawrence University collections, PDF)','https://digitalcollections.stlawu.edu/sites/default/files/rootdrinker_v2_n8_1977-15.pdf'),L('North Country Community College: campuses','https://www.nccc.edu/about/campuses/'),W('Malone, New York')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('st-regis-falls-hamlet','St. Regis Falls (mill and railroad hamlet)','St. Regis Falls','nny','town','standing',44.67395,-74.54490,'area','public','drive','','1856–1937',
  "A lumber town on the St. Regis River in the Town of Waverly that, in the Adirondack Park Agency's words, flourished as a mill town from 1856 to 1937. The Northern Adirondack Railroad reached it from Moira in 1883; its station, open from 1883 to 1937, had a water tower, a turning loop, an engine house and repair shop, and spurs into the Brooklyn Cooperage Company's mill and another factory. The town's churches date from the boom: St. Anne's Roman Catholic church and rectory (established 1883), Trinity Methodist (1888) and the Free Methodist church (1914).",
  look="The falls at the west end of the hamlet. The Old School of 1927, empty from 2001, now holds the town office, town hall and fire and rescue departments, and the Old Bank houses the Waverly reading centre. The St. Regis Falls Scenic Campsite at 19 Water Street has day-use picnic grounds over the river and a 150-foot footbridge over Lindsay Falls, damaged by ice and floods. Whether the railroad station or any mill building survives was not checked.",
  hook="A lumber boom town at the end of an Adirondack branch line.",
  accn="Public streets of the hamlet; the town's campsite and picnic area at 19 Water Street (Town of Waverly; season and fees not checked).",
  links=[W('St. Regis Falls, New York'),W('Moira, New York'),L('Adirondack Park Agency: Waverly community spotlight, 2025 (PDF)','https://apa.ny.gov/meeting/2025/02/files/communications/waverly-community-spotlight.pdf'),L('New York Central Ottawa Division: St. Regis Falls station','https://www.nyc-ottawadivision.com/stations/american-stations/st-regis-falls/')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('hastings-farmstead-dickinson-center','Hastings Farmstead','Dickinson Center','nny','landmark','standing',44.77189,-74.51262,'area','view','drive','','1820s–1940',
  "A farm at 12 Conservation Road, Dickinson Center, listed on the National Register in 2007. The farmhouse of 1896 is a T-shaped, two-and-a-half-storey Victorian house of balloon frame with clapboards and decorative shingles; the one-and-a-half-storey wing behind it was built in the 1820s as a summer kitchen and pantry. Seven outbuildings of 1820 to 1940 stand with it: five barns, a springhouse and milk house, and a garage. Wikipedia gives the farm 137 acres in its infobox and 162 acres in the county's Register list.",
  look="The house and barns, seen from the road; which farm on Conservation Road is number 12 was judged from the aerial and not confirmed. Interior not checked.",
  accn="A private farm; look from Conservation Road and do not go onto the farm.",
  links=[W('Hastings Farmstead'),NR('07000872','Hastings Farmstead')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'franklin-county-courthouse-malone':'OpenStreetMap\'s courthouse point fell on Main Street; moved onto the front of the large white-roofed courthouse block on the north side of the street, seen on the aerial with its addition behind.',
 'malone-downtown-historic-district':'Set in the downtown blocks between the Register point and Elm Street; it stands for the district as a whole.',
 'malone-residential-historic-district':'The Register list point; it stands for the district as a whole.',
 'wheeler-house-elks-lodge-malone':'An unnamed OpenStreetMap building on the east side of Elm Street beside the marker\'s point (44.85130, -74.28894); on the aerial a large house with a parking lot behind it at the Wheeler Avenue corner.',
 'morningside-cemetery-malone':'OpenStreetMap\'s cemetery point.',
 'franklin-county-fairgrounds-malone':'OpenStreetMap\'s point for the Franklin County Fair grounds off Spruce Street; on the aerial it is inside the oval racetrack, with long exhibition barns along the east side.',
 'ballard-mill-malone':'OpenStreetMap\'s North Country Community College building at Ballard Park; on the aerial the pin is on a long red-roofed building beside the dam and mill pond.',
 'st-regis-falls-hamlet':'The hamlet\'s centre point from the place-name lookup.',
 'hastings-farmstead-dickinson-center':'The Wikipedia point is in woods and the address does not geocode; Conservation Road runs south from Route 11B, and the pin is on the barn group of the farm at its north end, just south of 11B (a house and about five barns on the aerial), taken as number 12 but not confirmed.',
}
