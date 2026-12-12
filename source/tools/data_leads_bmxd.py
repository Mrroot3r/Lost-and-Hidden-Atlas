# Leads settled from the queue (tools/leadq.py), December 12, 2026: the places that stood up.
# Sources read: Wikipedia (wiki_raw.py), National Register records and forms (form.py), Historic Fresno's Local Register page,
# Temple University's building-namesakes story and Gerry Wilkinson's Carnell Hall history, losthistory.net and Harriman Hiker,
# New York State Parks' Harriman page.
from data_b import N
from data_ma import W

BATCH={'key':'leads_bmxd','label':'Leads: Ottawa\'s Main Street, a Davenport Turner hall, Conwell Hall and an old iron mine','added':'2026-12-12 20:53'}

def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('historic-ottawa-central-business-district-ks','Historic Ottawa Central Business District','Ottawa','ks','town','standing',38.61425,-95.26868,'area','public','walk','','1871–c.1950',
  'The commercial heart of Ottawa, Kansas: about 80 acres along Main Street (U.S. 59) between the Marais des Cygnes levee and 5th Street, and between Walnut and Hickory streets. Its National Register form counts 108 contributing buildings put up between 1871 and about 1950, mostly two-story brick commercial blocks in Italianate, Late Victorian and Renaissance Revival dress, with four late-1800s churches, the 1893 Franklin County Courthouse and a 1923 post office among them. It takes in the smaller Downtown Ottawa Historic District of 1972 on the east side of the 200 block; fire destroyed three of that district\'s buildings (219, 221 and 225 South Main) in 1992, and 201-203 South Main was pulled down about 1990.',
  'Pressed-metal bracketed cornices, decorative window hoods and patterned brickwork on block after block of two-story storefronts; many first floors have newer display windows. The courthouse stands on its own lawn in the 400 block. At 202 West Walnut a limestone "Coca-Cola" sign was uncovered when a later addition was taken off. The Carnegie library, City Park and the old high school are just south of the district, and the railroad depot is to the north by the river.',
  'Block after block of Kansas brick storefronts, with a Coca-Cola sign in stone.',
  'Public streets in the city of Ottawa: walk Main Street from the levee south to 5th Street. Street parking downtown. The buildings are shops and offices; look from the sidewalk unless a business is open.',
  [NR('06000622','Historic Ottawa Central Business District'),['National Register form (text): Historic Ottawa Central Business District','https://npgallery.nps.gov/GetAsset/b02e7efa-08ca-428d-89cc-0c971dc828a9'],['Kansas Historical Society: Register listings in Franklin County','https://www.kansashistory.gov/natreg/natreg_listings/search/page:1/county:FR/records:all/submit:SEARCH']],
  conf='', th=None, thn=None, brick='some', bcol='mixed', hours='',
  apart='franklin-county-courthouse-ottawa-ks: the courthouse is one building inside this downtown district, which is entered as a whole'),

N('northwest-davenport-turner-hall-ia','Northwest Davenport Turner Society Hall','Davenport','ia','civic','standing',41.53600,-90.59672,'exact','view','drive','','1882; enlarged 1904, 1926',
  'The hall of the Northwest Davenport Turner Society, one of the German gymnastic and social clubs (Turnvereine) of Davenport\'s large German community. The society was founded in 1871 and first met at Jacobsen\'s Hall at Locust and Division streets, which burned on July 4, 1882; this hall at 16th and Washington streets was built soon after. Architect Frederick G. Clausen enlarged it in 1904, and his son Rudolph\'s firm, Clausen, Kruse and Klein, renovated it in 1926. It was listed on the National Register in 1979; in 2017 Compassion Church bought it for its breakfast ministry, Timothy\'s House of Hope.',
  'A brick hall on a stone foundation and raised basement, its side walls four bays long, divided by flat brick piers with corbelling along the top. The front on Washington Street was turned into two storefronts with an apartment above. A photograph on Wikimedia Commons shows the walls now covered in pale siding. Interior not checked. Davenport\'s Central Turner Hall downtown (built 1888) is gone; the East Turner Hall of 1891 still stands in the Village of East Davenport.',
  'Where the German gymnasts of northwest Davenport met, exercised and argued politics.',
  'Owned by Compassion Church (Wikipedia, citing the Quad-City Times); look from 16th and Washington streets. Street parking.',
  [W('Northwest Davenport Turner Society Hall'),NR('79000941','Northwest Davenport Turner Society Hall')],
  conf='', th=None, thn=None, brick='no', bcol='maybe', hours='',
  arch='Frederick G. Clausen; Clausen, Kruse and Klein', archw='Wikipedia: Davenport architect Frederick G. Clausen designed the 1904 enlargement, and the 1926 renovation was the work of his son Rudolph\'s firm, Clausen, Kruse and Klein'),

N('conwell-hall-temple-philadelphia','Conwell Hall, Temple University','Philadelphia','pae','civic','standing',39.98082,-75.15688,'exact','view','walk','','1922–1924',
  'A Temple University building on the northeast corner of Broad Street and Montgomery Avenue, built in 1922 of marble and dedicated in 1924 to Russell Conwell, the Baptist minister who founded Temple. In 1928 the twelve-story Carnell Hall went up beside it, first called "Unit No. 2" as the start of a planned block-long "Temple of Learning" reaching to the Baptist Temple; on its north side Carnell Hall\'s upper floors were built over part of Conwell Hall.',
  'A marble front on North Broad Street with grotesque carvings like gargoyles set on it, joined to the taller Carnell Hall on its north side. Dance students perform inside in the fall and spring terms; the interior otherwise was not checked.',
  'Temple\'s marble first hall, with gargoyle-like grotesques on Broad Street.',
  'Temple University campus, North Broad Street at Montgomery Avenue; the Cecil B. Moore stop of the Broad Street Line is a short walk. Look from the sidewalk; the building is in university use.',
  [['Temple University: Behind the Temple building namesakes','https://templeuniv.shorthandstories.com/temples-140th-anniversary-behind-the-temple-building-namesakes/index.html'],['Gerry Wilkinson: Carnell Hall, some history','https://www.oocities.org/collegepark/field/5657/carnellhall.html']],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('us-post-office-fresno-1939','U.S. Post Office and federal building (1939)','Fresno','ca','civic','standing',36.73674,-119.78696,'exact','view','walk','','1939',
  'Fresno\'s main post office from 1939 until the mid-1970s, which also held the federal courtrooms and offices. It was designed by Lewis A. Simon and William Dewey Foster in what Historic Fresno calls the Monumental Moderne style, and is on the city\'s Local Register of Historic Resources. It now holds administrative offices of the Fresno Unified School District.',
  'A large white Moderne federal building on Tulare Street, its smooth walls and tall windows shown in a 2025 photograph on Wikimedia Commons. Historic Fresno says it has many works of art paid for by the Works Projects Administration. Historic Fresno says a small post office is still in the building; its hours were not checked. Interior not checked.',
  'The 1930s federal building where Fresno mailed its letters and held its federal trials.',
  'Fresno Unified School District offices, 2309 Tulare Street; look from the street. Street and lot parking downtown. Hours of the post office inside not checked.',
  [['Historic Fresno: Local Register no. 50, U.S. Post Office (1939)','https://www.historicfresno.org/lrhr/050.htm']],
  conf='', th=None, thn=None, brick='no', bcol='maybe', hours='',
  arch='Lewis A. Simon; William Dewey Foster', archw='Historic Fresno, Local Register no. 50: "Lewis A. Simon & William Dewey Foster, Architects"'),

N('hasenclever-mine-harriman','Hasenclever Mine','Stony Point','midh','industry','ruins',41.25131,-74.08296,'site','public','hike','','1760s–1860s',
  'An early iron mine in what is now Harriman State Park. Losthistory.net gives its history: Peter Hasenclever uncovered the ore here in 1765 (the same page also says the mine was begun in 1760 and appears on the maps Robert Erskine drew for George Washington), Samuel Brewster worked it under lease during the Revolution, and it passed through many hands until 1864, run, the page says, unprofitably. Hasenclever also dammed the local waters, joining Cedar Pond to what is now Lake Tiorati, for his Cedar Pond furnace.',
  'Along the Red Cross Trail: an open area with several old mine holes, a tailings heap, and a large mine opening filled with water, which losthistory.net says is 100 feet deep; the trail runs straight through the mine area and past the dumps. Straight parallel ditches and beds carried a narrow-gauge railroad that was never finished; the bed runs a few hundred feet before it stops. An old marker for Hasenclever Road stands beside the trail. Water-filled pits and spoil heaps: keep to the trail.',
  'One of the oldest iron mines in the Highlands, a water-filled pit on a marked trail.',
  'Harriman State Park (New York State Parks), open every day from dawn to dusk; the park page says vehicle fees are charged only at a few listed spots between Memorial Day and Labor Day, and that the park is open for deer hunting in season. Park on Tiorati Brook Road where the red-blazed Red Cross Trail crosses it and follow the trail south and west to the mine. The pin is the position mapped in OpenStreetMap.',
  [['Losthistory.net: Hasenclever Mine','https://losthistory.net/nynjctbotany/whudson/hasenclv.html'],['Harriman Hiker: Hasenclever Mountain and Mine','https://www.harrimanhiker.com/2017/11/hasenclever-mountain-and-mine.html'],['New York State Parks: Harriman State Park','https://parks.ny.gov/parks/harriman/details.aspx']],
  conf='mixed', th=[41.25314,-74.06640], thn='Tiorati Brook Road parking', brick='no', bcol='none', hours='Every day, dawn to dusk (park hours)'),
]

PIN_NOTES={
 'historic-ottawa-central-business-district-ks':'Pin is an address lookup of 300 South Main Street, in the middle of the district; the district runs along Main Street from the levee to 5th Street.',
 'northwest-davenport-turner-hall-ia':'Pin is an address lookup of 1602 Washington Street, the address in the Wikipedia article; it agrees with the article\'s coordinate to within about 30 m.',
 'conwell-hall-temple-philadelphia':'Pin is an address lookup of 1801 North Broad Street, the northeast corner of Broad Street and Montgomery Avenue.',
 'us-post-office-fresno-1939':'Pin is an address lookup of 2309 Tulare Street, the address Historic Fresno gives.',
 'hasenclever-mine-harriman':'Pin is the mine as mapped in OpenStreetMap (historic=mine on the Red Cross Trail); the parking point is the mapped lot on Tiorati Brook Road.',
}
