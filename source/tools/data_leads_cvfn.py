# Leads settled from the queue (tools/leadq.py), December 12, 2026: the places that stood up.
# Sources read: Wikipedia (wiki_raw.py), National Register records and forms (form.py),
# the Alberta historic sites page and Historic Places Days, and Postcard Past.
from data_b import N
from data_ma import W

BATCH={'key':'leads_cvfn','label':'Leads: two Bucknam houses, a Guard post, a fur-trade site, a Jackson church and Laurel','added':'2026-12-12 13:06'}

def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('john-bucknam-house-columbia-falls','Bucknam House (Capt. John Bucknam House)','Columbia Falls','men','landmark','standing',44.65417,-67.72583,'area','view','drive','','1792',
  'A two-and-a-half-story frame house on Main Street in Columbia Falls, built in 1792 by John Bucknam, one of the first settlers of the Pleasant River country. He came in the 1760s, cut the timber round about, built a sawmill and served in the militia in the Revolution, mustering in 1777 and 1779; he died at 46, not long after the house was finished. For so remote a place it is a large and careful late Georgian house, and it was listed on the National Register in 1975.',
  'Five bays wide under a side-gable roof with a big central chimney of red brick, on a granite foundation (Wikipedia says clapboard siding; a 2017 photograph shows dark shingles), with plain cornerboards and a simple doorway of rough pilasters under a pedimented top. It faces south toward the river. Inside, a narrow entry with a winding stair and largely original woodwork, as described in the Wikipedia article; the public is not known to go in. Interior not checked.',
  'A first settler\'s house of 1792, at the edge of the Maine woods.',
  'On the north side of Main Street in the village of Columbia Falls. A private house as far as known (ownership not checked): look from the street. The Ruggles House museum and the Samuel Bucknam House, built by John\'s grandson, are a short walk west.',
  [W('Bucknam House'),NR('75000113','Bucknam House')],
  conf='', th=None, thn=None, brick='some', bcol='red', hours='',
  builder='John Bucknam', archw='The National Register record lists Bucknam, John; Wikipedia says the house was built in 1792 by John Bucknam'),

N('samuel-bucknam-house-columbia-falls','Samuel Bucknam House','Columbia Falls','men','landmark','standing',44.6525,-67.72944,'site','view','drive','','1820–1821',
  'A one-and-a-half-story Federal Cape built in 1820-21 for Samuel Bucknam (1788-1867), grandson of John Bucknam, whose lumber mill and shipyard on the Pleasant River he carried on. The 1978 National Register form calls it one of the finest Federal Capes in Maine. Its carving, inside and round the front door, was the work of Alvah Peterson, who came from Duxbury, Massachusetts, in 1820 with the master carpenter Aaron Sherman; the two made the Ruggles House nearly across the street, and the form presumes Sherman built this house too.',
  'Five bays across, clapboarded, on a granite foundation, with a kitchen ell. The doorway has a wooden fan over the door, paired Doric pilasters at each side and carved wooden urns in relief above them; both chimneys are capped with arched brick covers. In 1978 the parlor still had its original wallpaper and the house was a private home. Interior not checked.',
  'The carver of the Ruggles House left his hand on this Cape across the street.',
  'On Main Street (the old Route 1) in Columbia Falls, nearly across from the Ruggles House museum. A private residence in the 1978 form; look from the street.',
  [W('Samuel Bucknam House'),NR('78000203','Samuel Bucknam House')],
  conf='', th=None, thn=None, brick='some', bcol='red', hours='',
  apart='ruggles-house-columbia-falls: a different house across the street, by the same carpenter and carver'),

N('harrisburg-military-post','Harrisburg Military Post','Harrisburg','pac','fort','standing',40.27889,-76.875,'site','view','drive','','1929–1938',
  'A Pennsylvania National Guard armory complex at 14th and Calder Streets in Harrisburg, now the headquarters of the 28th Infantry Division. Six of its ten buildings, put up between 1929 and 1938, count toward the National Register district listed in 1991: a three-story French Renaissance administration building of 1938, a warehouse of 1933, a Tudor Revival gun shed of 1930 and four stables of 1929 to 1932, from the days of horse-drawn guns.',
  'Guard buildings of the interwar years, the administration building the largest, with the old stables and the Tudor Revival gun shed among them. What can be seen from the street was not checked on the ground. Interior not checked.',
  'Stables for the Guard\'s horses, still standing at a division headquarters.',
  'An active Pennsylvania National Guard post, at the junction of 14th and Calder Streets. No source read says the public may go in: look from the public streets only.',
  [W('Harrisburg Military Post'),NR('91001755','Harrisburg Military Post')],
  conf='', th=None, thn=None, brick='?', hours=''),

N('fort-george-buckingham-house-elk-point','Fort George and Buckingham House','Elk Point','ab','fort','gone',53.862,-110.757,'area','open','walk','','1792–1800',
  'Two rival fur-trade posts on the north bank of the North Saskatchewan River, a few hundred yards apart across a gully. The North West Company built Fort George in 1792, with sixty to eighty men and nearly as many women and children; the Hudson\'s Bay Company answered the same autumn with Buckingham House, where Peter Fidler was among those in charge. By 1800 the beaver were gone and both posts were abandoned for others upriver. The province has run an interpretive centre at the site since 1993.',
  'The forts themselves are long gone. Guided tours (about an hour and a half) take in the interpretive centre, with artifacts, and a walk through aspen parkland to the archaeological sites where the two posts stood.',
  'Two rival fur posts a gully apart, and the well they fought over.',
  'A provincial historic site of Alberta at 6015 Township Road 565, County of St. Paul, east of Elk Point; telephone 780-724-2611. Admission in 2026: adults $5, seniors $4, youth $2, family $14 (the province\'s site page). The centre is accessible; the walk to the fort sites is less so. Hours from the province\'s page, which said it was closed for the season; the summer days are from Historic Places Days, not the province.',
  [W('Buckingham House (fur-trade post)'),['Alberta: Fort George and Buckingham House','https://www.history.alberta.ca/fortgeorge/default.aspx'],['Historic Places Days: Fort George and Buckingham House','https://historicplacesdays.ca/places/fort-george-and-buckingham-house/']],
  conf='', th=[53.86297,-110.75605], thn='End of the access road, by the interpretive centre', brick='?',
  hours='Closed September 8, 2026 to May 21, 2027. In season, Wednesday to Sunday 10 a.m. to 5 p.m. (Historic Places Days)'),

N('first-church-christ-scientist-jackson-mi','First Church of Christ, Scientist (1925)','Jackson','mi','worship','standing',42.24818,-84.41462,'exact','view','drive','','1925',
  'A classical revival Christian Science church at 416 Wildwood Avenue, designed by Leonard H. Field Jr., a member of the congregation. The congregation, organized in 1895, bought the lot in 1914 and hired Field in 1922; work began in January 1925 and the church was ready for a Thanksgiving service in late November that year. The congregation moved to a storefront on East Michigan Avenue in the 2010s, and the building was sold in 2020.',
  'Ionic columns across the front and, by its 2022 photograph, still much as built; someone has defaced the lettering over the entrance. The auditorium inside is naturally lit; inside today not checked.',
  'A textbook Christian Science temple, built in under a year.',
  'At 416 Wildwood Avenue, Jackson. Privately owned since 2020: look from the street.',
  [['Postcard Past: First Church of Christ, Scientist, Jackson','https://postcard-past.com/first-church-of-christ-scientist-jackson']],
  conf='', th=None, thn=None, brick='no', bcol='buff', hours='',
  arch='Leonard H. Field Jr.', archw='Postcard Past, from 1920s Jackson newspapers: the congregation hired architect Leonard H. Field Jr. in 1922'),

N('laurel-downtown-historic-district-mt','Laurel Downtown Historic District','Laurel','mt','town','standing',45.66911,-108.7723,'area','public','walk','','1906–1960',
  'About eight blocks of Main Street in Laurel, facing the rail yards, built after 1906, the year the Northern Pacific, Great Northern and Burlington lines made their junction here. The district, listed on the National Register in 2010, has 59 contributing buildings and structures: shops, bars, two former hotels, a motel, service stations, civic buildings, a church and two grain elevators.',
  'The 2010 form singles out the Laurel State Bank (Laird Apartments) at 301 West Main, the town\'s earliest brick building; the Westbrook Held brick block, once the Lennox Hotel, at 217-221 West Main; the false-front Laurel Trading Company at 119 West Main; the old Occident grain elevator at 102 West Main, downtown\'s landmark; and the 1940s Lohoff Motel with its roadside sign at 320 West Main.',
  'A railroad junction town\'s Main Street, grain elevator and all.',
  'Public streets: Main Street from about Fifth Avenue to Wyoming Avenue, Laurel. The buildings are private businesses and homes. Street parking. The land south of Main Street is railroad property: stay off the tracks.',
  [NR('10000768','Laurel Downtown Historic District'),['National Register nomination form (2010)','https://npgallery.nps.gov/GetAsset/fdd57360-1fbd-4a92-a69f-af80618d71ee']],
  conf='', th=None, thn=None, brick='some', bcol='red', hours=''),
]

PIN_NOTES={
 'john-bucknam-house-columbia-falls':'The position in the Wikipedia article; on the aerial it falls on Main Street itself, with houses along the north side, so the house is close by but not marked exactly.',
 'samuel-bucknam-house-columbia-falls':'The position in the Wikipedia article; on the aerial it falls on a house beside the main road.',
 'harrisburg-military-post':'The position in the Wikipedia article; on the aerial it falls among the long buildings of the Guard complex. The Register gives the junction of 14th and Calder Streets.',
 'fort-george-buckingham-house-elk-point':'The Wikipedia position for the site, in aspen woods above the river beside a building at the end of the access road, taken to be the interpretive centre; the fort sites themselves are reached on the guided walk and are not marked exactly. The address lookup put the centre in an open field a kilometre north, so the parking point is the end of the access road seen on the aerial.',
 'first-church-christ-scientist-jackson-mi':'Address lookup of 416 Wildwood Avenue; on the aerial it falls on a building at a bend of the road.',
 'laurel-downtown-historic-district-mt':'On Main Street in front of 102 West Main, the grain elevator at the main crossing of the district: the address lookup fell on the open lot between Main Street and the tracks and was moved onto the street. The position first given fell in the houses to the north.',
}
