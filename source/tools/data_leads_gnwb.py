# December 29, 2026: two places settled from the leads queue. The McComas House is written from its National Register
# nomination (the state's copy) and news of its listing; the Octagon from its Register nomination, a marker, LocalWiki, Wikipedia
# and local news. Pins were set on aerial pictures of 2025. Neither was checked on the ground.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_gnwb','label':'Leads settled: a turreted house in Barboursville and an eight-sided records hall in Santa Cruz','added':'2026-12-29 18:08'}
PLACES=[
N('george-mccomas-house-barboursville',
  'George McComas House','Barboursville','wv',
  'house','standing',
  38.40830,-82.28992,'exact',
  'view','drive',
  '','1902',
  'P. A. Vallandingham, a local builder who later served two terms as mayor, built this Queen Anne house in 1902. George Ellis McComas, born in 1859, was its first occupant and had moved to Huntington by 1910. It was sold again in 1918 and has stayed in one family for over a century.',
  'A white wooden house with an eight-sided turret under a pointed roof, scalloped shingles, red brick chimneys, a wraparound porch on columns and stained glass around the front door. A wrought iron fence runs along the front. Behind are an old garage, a workshop and a wooden outhouse. It is a lived-in home: interior not open.',
  'A turret out front and the old outhouse still out back.',
  'A private home at 1118 Main Street. Look from the public sidewalk only; do not go through the gate or into the yard. Parking was not checked.',
  [L('The National Register nomination, West Virginia copy','https://wvculture.org/wp-content/uploads/2026/01/WV_CabellCo_GeorgeMcComasHouse_form.pdf'),
   L('West Virginia Public Broadcasting: eight sites added to the National Register','https://wvpublic.org/story/arts-culture/8-w-va-sites-added-to-national-register-of-historic-places/')],
  stars=2,
  brick='some', bcol='red',
  builder='P. A. Vallandingham', archw='the National Register nomination'),
N('octagon-hall-of-records-santa-cruz',
  'The Octagon (Hall of Records)','Santa Cruz','ca',
  'gov','standing',
  36.97496,-122.02563,'exact',
  'open','walk',
  '','1882',
  'This eight-sided brick building went up in 1882, at a cost of $10,000, as the Santa Cruz County Hall of Records, and served as that until 1968. Its shape is said to copy an eight-sided $50 gold piece minted in San Francisco in the 1850s. It came through the fire of 1894 that destroyed the courthouse next door, and the earthquakes of 1906 and 1989.',
  'A small one-story octagon of red brick with sheet metal ornament, beside the Abbott Square food market. It was later a museum and a museum shop, and recent reports put food counters inside.',
  'A records hall built in the shape of a gold coin.',
  '118 Cooper Street, at Front Street, downtown. The county owns it. The outside can be seen from the sidewalk at any time; the food counters inside keep their own hours, which were not found. Parking was not checked.',
  [W('Octagon Building (Santa Cruz, California)'),
   L('The National Register nomination','https://npgallery.nps.gov/GetAsset/d4a1c7fc-58b4-44f1-8b19-5b23766f7a95'),
   L('Historical Marker Database: Santa Cruz Hall of Records 1882','https://www.hmdb.org/m.asp?m=126026'),
   L('Downtown Santa Cruz: Abbott Square Market','https://downtownsantacruz.com/go/abbott-square-market')],
  stars=3,
  brick='yes', bcol='red',
  arch='J. W. Newcum', archw='a historical marker put up in 2018 and LocalWiki both name Newcum',
  hours='?'),
]
PIN_NOTES={
'george-mccomas-house-barboursville':'Set from the Census address point for 1118 Main Street and moved onto the roof on an aerial picture of May 2025.',
'octagon-hall-of-records-santa-cruz':'Set from the Census address point for 118 Cooper Street and moved onto the eight-sided roof on an aerial picture of July 2025.',
}
