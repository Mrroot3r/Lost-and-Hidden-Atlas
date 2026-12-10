# December 10, 2026: places taken from the leads queue (names heard in walk-through videos and rows of the leads list),
# each checked in sources opened for this batch. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(t,n): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n]

BATCH={'key':'leads_mfsv','label':'Leads: Talladega square, a Hartford children\'s village, a Cincinnati YMCA and an Annapolis Royal inn','added':'2026-12-10 05:52'}

PLACES=[
N('talladega-courthouse-square','Talladega Courthouse Square','Talladega','al','town','standing',33.43491,-86.10283,'site','public','walk','','1836–1912',
  "The county courthouse in the middle of the square dates from 1836, the year Talladega County was created, and has been its seat of government ever since. Round it stand two- to four-storey brick store fronts of the town's growth years, most from the 1870s to about 1904: the east side burned in 1866 and was rebuilt at once, and the Leverette Hardware building there is said to date from about 1835. The square and the buildings within a block of it were listed on the National Register as a district in 1972.",
  "The Register form of 1972 names, among others: the classic revival courthouse (1836); on the east side Talladega Hardware (early 1870s, pilasters and crenellated cornice) and Wright's Drug Store (1870s, round-arched windows); on the west side the four-storey yellow-brick Bingham building (about 1875) and the Weaver-Ragstall building's elaborate parapet (about 1888); on the north side the Otts building (1887, fan windows and a central pediment); the old Chambers Opera House at Battle and Court Streets; the 1912 post office with Doric columns at the northwest corner; the Isbell Bank (1887) at 106 North Street East; and the L&N depot of about 1906 at 210 East Street South. Which of these still stand as described, and what shops are in them now, was not checked: the form is from 1972. Interiors not checked.",
  "A whole Alabama courthouse square of brick store fronts round an 1836 courthouse.",
  accn="Public streets round the courthouse in the middle of town (Court, Battle, East and North Streets). The shops are private businesses; the courthouse is a working county building. Parking on the surrounding streets and in the town's lots was not checked.",
  links=[NR('Talladega Courthouse Square Historic District','72000181'),['National Register nomination form (1972)','https://npgallery.nps.gov/GetAsset/3dc7b4a2-a701-4bcc-a517-5e2100b85bb9']],
  brick='yes',bcol='red'),

N('childrens-village-hartford-orphan-asylum','Children\'s Village of the Hartford Orphan Asylum','Hartford','cthv','inst','standing',41.78698,-72.71107,'site','view','drive','','1923–1928',
  "The Hartford Orphan Asylum was founded in 1833 and in 1865 merged with the Female Beneficent Society of 1809, keeping the asylum's name; it built a dormitory-style home on Putnam Avenue in 1879. In the 1920s it moved to a new campus on land given by the Reverend Francis Goodwin, laid out on the \"cottage plan\" as a group of smaller buildings in the manner of an English country village, designed by the New York architect Grosvenor Atterbury. The campus was listed on the National Register in 1982, and the agency that grew out of the asylum, The Village for Families and Children, still works from it.",
  "A cluster of village-like buildings at the junction of Albany Avenue (US 44) and Bloomfield Avenue (Route 189), each a little different from the next by design. The Register record gives 1923, 1925 and 1928 as its key years. It is a working social-service campus: what can be seen from the two avenues was not checked, and interiors are not open.",
  "An orphanage built to look like an English village.",
  accn="1680 Albany Avenue, the campus of The Village for Families and Children, a working agency for children and families. Look from the public sidewalks of Albany and Bloomfield Avenues; do not go onto the grounds. Parking not checked.",
  links=[W('The Village (Hartford, Connecticut)'),NR("Children's Village of the Hartford Orphan Asylum",'82004404')],
  brick='yes',bcol='red',arch='Grosvenor Atterbury',archw='Wikipedia, The Village (Hartford, Connecticut), from the Register nomination: designed by New York architect Grosvenor Atterbury; the National Register record lists Atterbury as architect'),

N('central-parkway-ymca-cincinnati','Central Parkway YMCA','Cincinnati','oh','civic','standing',39.10698,-84.51797,'exact','view','walk','','1917–1918',
  "The Cincinnati YMCA's main building, nine storeys of Renaissance Revival at Elm Street and Central Parkway. William Howard Taft laid its cornerstone in 1917 and it was completed in 1918, with two gymnasiums, a swimming pool, handball courts, bowling alleys, a cafeteria and 331 rooms for resident men; it was also known for its educational programme and law school, and was a USO centre in the Second World War. After a renovation of 19 months and more than $30 million it reopened in July 2016, with the Y in the building and 65 affordable apartments for older people on the upper floors.",
  "The whole nine-storey front can be seen from Elm Street and Central Parkway. Inside, the Y kept a renovated full-court gymnasium and added a two-storey fitness room and a new lap pool; what original interior fabric survives was not checked.",
  "A nine-storey 1917 YMCA in Over-the-Rhine, cornerstone laid by William Howard Taft.",
  accn="1105 Elm Street, a working YMCA of the YMCA of Greater Cincinnati, open to its members (the Y's own page gives its building hours); the upper floors are private apartments. Look from the street. A mapped parking lot lies about 90 m west on Gandolfo Alley; its owner and fees were not checked.",
  links=[['WCPO: Central Parkway YMCA reopens to the public (July 2016)','https://www.wcpo.com/news/local-news/hamilton-county/cincinnati/central-parkway-ymca-reopens-to-the-public'],['YMCA of Greater Cincinnati: Central Parkway YMCA','https://myy.org/locations/central-parkway-ymca/'],['YMCA of Greater Cincinnati: history','https://myy.org/?p=8643']],
  th=[39.10718,-84.51898],thn='Parking lot on Gandolfo Alley (owner not checked)',brick='yes',bcol='red'),

N('bailey-house-annapolis-royal','Bailey House','Annapolis Royal','ns','hotel','standing',44.74671,-65.51846,'exact','open','walk','hotels','c. 1770 or 1815–1820',
  "A two-storey Georgian wooden house on lower St. George Street, facing the Annapolis Basin. Its date is not settled: the Canadian Register gives about 1770, with Loyalist Joseph Totten taking the property in 1783 and a local tradition of a ball held there for Prince Edward in 1794, while Wikipedia says it was likely built between 1815 and 1820 and that Totten's property seems not to have held it yet; the inn's own page says about 1817. From 1837 Elizabeth Bailey, a widow and daughter-in-law of the Loyalist Rev. Jacob Bailey, kept it as an inn for well-to-do guests, and it has taken lodgers on and off ever since.",
  "Little changed since it was built, by the Register's account: the square plan, two storeys, low hipped roof, two inset chimneys and a five-bay front with a central door, with clapboard on the front and shingles on the other sides; the narrow central dormer was probably rebuilt. It is a four-room inn today; the old dining room is used for guests' breakfast.",
  "One of the oldest wooden houses in Canada, and an inn since 1837.",
  accn="150 St. George Street, privately owned and run as the Bailey House Inn, a four-room bed and breakfast: the house is seen from the street, and the inside by guests. No visiting hours are given on its page. Town parking lots lie off St. James and St. Anthony Streets, a few minutes' walk; their rules were not checked.",
  links=[W('Bailey House (Annapolis Royal)'),['Canadian Register of Historic Places: Bailey House','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=2911'],['Bailey House Inn','https://baileyhouse.ca/']],
  conf='mixed',hours='?',brick='some',bcol='red'),
]

PIN_NOTES={
 'talladega-courthouse-square':'OpenStreetMap point of the Talladega County Courthouse, 1 West Battle Street, in the middle of the square; on the aerial the pin is on the courthouse, with the blocks of store fronts round it.',
 'childrens-village-hartford-orphan-asylum':'OpenStreetMap point of The Village for Families and Children, 1680 Albany Avenue; the ArcGIS geocoder puts the address 80 m away. On the leaf-off aerial the pin is in the middle of the ring of cottage buildings, set well back from Albany Avenue.',
 'central-parkway-ymca-cincinnati':'OpenStreetMap point of the Central Parkway YMCA, 1105 Elm Street; the ArcGIS geocoder agrees within 20 m. On the aerial the pin is on the building at the corner of Elm Street and Central Parkway; the parking point is a surface lot to the west.',
 'bailey-house-annapolis-royal':'ArcGIS geocoder point for 150 St. George Street; the Wikipedia point agrees within 5 m. On the aerial the pin is on a house on the street side facing the Basin.',
}
