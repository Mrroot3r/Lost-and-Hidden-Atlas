# November 28, 2026: downtown Lafayette, Indiana, and the Purdue campus and old Soldiers' Home in West Lafayette.
# The names came from one video (a stranger's tip, never a source); every fact here is from a source opened while
# this batch was written: Wikipedia articles, National Register records and forms on NPGallery, the Lafayette-West
# Lafayette visitors bureau's downtown architecture guide, Purdue's own pages and the Indiana Veterans' Home's pages.
from data_b import N
from data_ma import W

BATCH={'key':'lafayette_slhp','label':'Lafayette, Indiana: courthouse square, downtown and Purdue','added':'2026-11-28 23:43'}

def NR(ref,label):
    return ['National Register form: '+label,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref]

GUIDE=['Lafayette-West Lafayette visitors bureau: downtown architecture guide','https://assets.simpleviewinc.com/simpleview/image/upload/v1/clients/westlafayettein/downtownarchitecture_2ed30e66-01b6-435f-99d7-365868d9349c.pdf']
DTR=['National Register record: Downtown Lafayette Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/80000067']
DT='Downtown Lafayette has street parking and several lots; OpenStreetMap maps lots on North Fifth Street, Columbia Street and Ferry Street within a block or two of the courthouse. Who may use each lot and what it costs were not checked.'
PU='Purdue University campus, West Lafayette. Campus parking is mostly by permit; OpenStreetMap maps a lot on North Grant Street and others nearby, but which are open to visitors and what they cost were not checked.'

PLACES=[
N('tippecanoe-courthouse-lafayette','Tippecanoe County Courthouse','Lafayette','in','civic','standing',40.41868,-86.89367,'exact','open','walk','','1881–1884',
  'The third courthouse on Lafayette\'s public square. The county rented rooms until a two-storey brick courthouse went up in 1829; a larger brick one replaced it in 1845, and the present building was begun in 1881, its cornerstone laid by the Masons on October 26, 1882, and finished in 1884 for about $500,000 (Register form). Wikipedia calls it the most expensive courthouse in the state until Allen County\'s. Who designed it is argued: the Register form says the plans were long credited to the builder Elias Max but match the ones first sent in by the Lafayette architect James F. Alexander; the visitors bureau\'s guide names Alexander as the architect. Listed on the National Register in 1972.',
  'Indiana limestone, with brick behind it (Register form; the photographs show only stone), in the shape of a Greek cross, mixing Second Empire, Beaux-Arts and Neo-Classical: a hundred columns, a slender dome on a clock tower, nine-and-a-half-foot figures of the four seasons in niches under the clock faces, and figure groups in the pediments (Register form and the visitors bureau\'s guide). The figure on the dome is "Liberty" in the 1972 Register form; the guide says that after the renovation it was decided she is "Justice", holding scales found in the clock tower. The clock was installed in 1884; the guide gives the bell as 3,300 pounds, cast in Baltimore, and says the Grand Army of the Republic gave the cannons on the lawn in 1897. Interior not checked.',
  'A limestone courthouse of a hundred columns that cost twice its contract.',
  'Owned by Tippecanoe County and still its courthouse, on the square bounded by Main, Columbia, Third and Fourth streets. The grounds are open; the offices inside keep county business hours, which were not read from the county\'s own page. Expect a security check at the door. '+DT,
  [W('Tippecanoe County Courthouse'),NR('72000013','Tippecanoe County Court House'),GUIDE],
  conf='mixed',brick='no',hours='?',arch='James F. Alexander',builder='Farman & Pearce; Charles Pearce; Elias Max',
  archw='Register form (1972): plans long credited to the builder Elias Max were found to match those first submitted by James F. Alexander, who was made superintendent of construction; the visitors bureau\'s guide names Alexander as architect. Farman & Pearce held the first contract, Charles Pearce the second, with Max as his builder.'),

N('cyrus-ball-house-lafayette','Judge Cyrus Ball House','Lafayette','in','landmark','standing',40.41389,-86.88702,'exact','view','walk','','1868–1869',
  'Built in 1868–1869 for Cyrus Ball (1804–1893), who came to Lafayette in the 1820s as a storekeeper, was admitted to the Indiana bar in 1828, was an associate judge in 1840–41 and cashier of the Lafayette branch of the State Bank of Indiana for many years, and helped bring the railroad to Indianapolis. He built it on his retirement and lived here until he died. The Register form of 1984 says it was still owned by his descendants and almost unaltered. Also known as the Ball Mansion; listed on the National Register in 1984 with its carriage house.',
  'A brick Second Empire house on a wooded hilltop on South Ninth Street, with a three-storey mansard-roofed entrance tower crowned with iron cresting, carved limestone window hoods, paired brackets under a deep cornice and a slate roof. The front doors have stained glass and a stained-glass arched transom. The form (1984) describes original woodwork, doors and floors, marble fireplaces and an ornate staircase inside; the interior is not open. A two-storey brick carriage house stands behind.',
  'A banker\'s mansard-towered house, still in the family a century later.',
  'A private house: look from South Ninth Street only. Who owns it now was not checked. Street parking on the neighbouring streets was not checked; the nearest mapped lots are downtown, about 450 m north.',
  [W('Judge Cyrus Ball House'),NR('84001649','Judge Cyrus Ball House')],
  brick='?',arch='George Post',archw='National Register record and form: builder/architect George Post.'),

N('lahr-house-lafayette','Lahr House','Lafayette','in','landmark','standing',40.41906,-86.89168,'site','view','walk','','1851–1880s',
  'A hotel corner at Fifth and Main: the visitors bureau\'s guide says the site has been used for lodging since about 1831, that John Lahr bought the hotel in 1848 and called it the Galt House, and that by 1850 it was known as Lahr\'s Hotel or House, a name it kept after he sold it in 1863. The oldest part, 507–517 Main, dates from 1851; the original corner hotel was pulled down about 1885 to build 501–505, and the present building is mostly of the mid-1880s. The guide says Ulysses Grant came to a banquet here in 1871 and Mark Twain stayed in 1885. It is a contributing building of the Downtown Lafayette Historic District (photographed for the 1980 Register form) and was renovated, with the Milwaukee Block next door, into some seventy apartments over ground-floor shops.',
  'Four storeys of brick, Italianate, with wide eaves on paired brackets, ornate cast-iron window hoods, stone sills and altered shopfronts (the guide). The Knickerbocker Saloon on North Fifth Street, in the building, is believed by the guide to be the oldest bar in Indiana still in its first place. Interior not checked.',
  'Grant dined here and Twain slept here.',
  'Privately owned apartments with a restaurant and a bar on the ground floor; their hours were not checked. Look from Main and Fifth streets. '+DT,
  [GUIDE,DTR],brick='?'),

N('lafayette-life-building','Lafayette Life Building','Lafayette','in','landmark','standing',40.41937,-86.89406,'exact','view','walk','','1918',
  'A ten-storey office tower of 1918 at Third and Main, facing the courthouse square, built as the offices of the Lafayette Life Insurance Company. The visitors bureau\'s guide calls it a traditional example of the early skyscraper in three parts (base, shaft and top) and names James Alexander & Sons as its architects. It is a contributing building of the Downtown Lafayette Historic District.',
  'Steel frame faced in brick, with pilasters, large single-pane windows, an attic storey and a copper cornice on wide paired brackets (the guide). Interior not checked.',
  'Lafayette\'s early skyscraper, on the courthouse square.',
  'Privately owned offices; look from Main and Third streets. '+DT,
  [GUIDE,DTR],brick='?',arch='James Alexander & Sons',archw='Visitors bureau\'s downtown architecture guide: "James Alexander & Sons–architect".'),

N('lafayette-loan-trust-building','Lafayette Loan & Trust Building','Lafayette','in','landmark','standing',40.41894,-86.89279,'exact','view','walk','','1914',
  'An eight-storey steel-framed bank and office building of 1914 on North Fourth Street, across from the courthouse. The visitors bureau\'s guide calls it the first modern office and bank building put up in Lafayette, in the Chicago School manner, and the start of the building that followed downtown. It was occupied for many years by the Lafayette Loan & Trust Company and is now called the Lafayette Business Tower.',
  'The guide is plain that the outside has been much changed: modernised in 1998, not to its historical design, with the facade renovated again in 2008 and buildings added beside it. Go for the height and the setting on the square, not the original detail. Interior not checked.',
  'Lafayette\'s first modern office tower, much changed outside.',
  'A working bank and offices; look from North Fourth Street. '+DT,
  [GUIDE,DTR],brick='?'),

N('fowler-hotel-lafayette','Fowler Hotel','Lafayette','in','landmark','standing',40.41994,-86.89268,'exact','view','walk','','1915',
  'A Neo-Classical downtown hotel built in 1915 by Cecil Fowler at 407 Ferry Street (the visitors bureau\'s guide). It was photographed as "The Fowler Hotel" for the Downtown Lafayette Historic District\'s Register form in 1980. It was turned into apartments for older people in 1975–76 and is now the Fowler Apartments, with 103 apartments and offices on half the ground floor.',
  'Outside only; the guide gives the style but no detail of the front. Interior not checked.',
  'A 1915 hotel, now apartments.',
  'Private apartments: look from Ferry Street. '+DT,
  [GUIDE,DTR],brick='?'),

N('st-boniface-church-lafayette','St. Boniface Catholic Church','Lafayette','in','worship','standing',40.42074,-86.8871,'exact','open','walk','','1865',
  'The church of Lafayette\'s German Catholics. The visitors bureau says the parish was founded in 1853 as a mission of the Franciscan friars of Cincinnati, that the present Gothic Revival church was built in 1865, and that its spire and tower were added in 1887. A timeline of the Lafayette Catholic schools gives 1863 for the church at Ninth and North streets; the dates are left as the sources give them. The parish\'s first brick church of 1854 on Tenth Street became its German school in 1866; that school building still stands at 211–215 North Tenth Street, with its German name and date over the door (Jefferson Historic District Register form).',
  'A red-brick Gothic Revival church with a tall central spire on North Ninth Street (Wikimedia Commons photograph); a plaque by the door reads "Erected A.D. 1865". The visitors bureau describes tall marble columns, bright statues and stained glass inside, and a painting with a gold monstrance above the altar. Interior otherwise not checked.',
  'The German parish\'s Gothic church, steeple added twenty years on.',
  'An active Catholic parish of the Diocese of Lafayette; anyone may come to Mass. Mass times could not be read from the parish\'s own site when this was written. Street parking; OpenStreetMap maps a lot on Brown Street about 150 m north-west.',
  [['Visit Lafayette-West Lafayette: must-see churches in downtown Lafayette','https://homeofpurdue.com/blog/post/must-see-churches-in-downtown-lafayette'],
   ['Lafayette Catholic School System: history','https://lcss.org/history/'],NR('01000976','Jefferson Historic District')],
  conf='mixed',brick='yes',bcol='red',hours='?'),

N('soldiers-home-commandants-row-lafayette','Indiana State Soldiers\' Home: Commandant\'s Row','West Lafayette','in','civic','standing',40.47201,-86.89017,'area','view','drive','','1895–1900s',
  'The Indiana State Soldiers\' Home on the bluff north of Lafayette. The Veterans\' Home says the General Assembly voted for it in 1895 and the first resident came in 1896; by 1910 it held over 1,400 residents and ran like a small town, with a hospital, an electric light plant, a bakery and a fire department. Most of the first buildings came down in the 1950s. The Commandant\'s Home, the old Administration Building and the Lawrie Library building (once the commissary) survive as "Commandant\'s Row"; with the Post Exchange they make the historic district listed on the National Register in 1974. The Commandant\'s Home was a bed and breakfast from 1997 to 2010. It is still the Indiana Veterans\' Home, run by the state.',
  'Three buildings of the late 1800s and early 1900s, which the Home is raising money to restore. The 1972 Register photographs show the Commandant\'s House with a columned portico, a second-floor balcony and cast-metal statues on the front porch. Selections from the Lawrie collection of over 180 portraits of Union Civil War officers hang in the Lawrie Library on the first floor of the MacArthur building, open to the public during the Home\'s hours (the Home\'s walking-tour brochure). Interiors otherwise not checked.',
  'The last buildings of a soldiers\' home that ran like a town.',
  'A working state veterans\' nursing home at 3851 North River Road; be quiet and courteous. Its brochure has a visitor map with visitor parking and offers guided tours through the admissions office. The pin marks the middle of the campus, by the inner circle: which building is which on the ground was not checked.',
  [W('Indiana State Soldiers Home Historic District'),NR('74000034','Indiana State Soldiers Home'),
   ['Indiana Veterans\' Home: Commandant\'s Row buildings','https://www.in.gov/ivh/ivh-history-art-and-culture/commandants-row-buildings'],
   ['Indiana Veterans\' Home: walking-tour brochure','https://secure.in.gov/ivh/files/Walking-Tour-Brochure-2018-optimizedsm.pdf']],
  brick='?',th=[40.47232,-86.89221],thn='Lot on Lincoln Circle, on the campus (OpenStreetMap); whether it is the visitor lot was not checked'),

N('purdue-memorial-union','Purdue Memorial Union','West Lafayette','in','civic','standing',40.42493,-86.91131,'exact','open','walk','','1922–1929',
  'Purdue\'s student union, built as a memorial to the Purdue men and women who served in the First World War. Purdue\'s history page says Pond & Pond of Chicago were chosen to design it in the winter of 1921–22, that 25-ton sections of limestone for the arches over the main entrance were set in August 1923, and that it opened in 1924, with the second floor and the first wing of the Union Club Hotel finished in 1929. The Great Hall on the main floor is the memorial room.',
  'Limestone arches over the main entrance, stone arches inside and stained-glass windows that Purdue says stand for the mixing of students of all races and creeds; the Great Hall, the ballrooms and the lounges. Still the union, with restaurants, a hotel and a bowling alley (Wikipedia).',
  'A war memorial you can eat lunch in.',
  'Owned by Purdue University and open to visitors; the Union\'s hours page gives hours that change day by day and with the university calendar, so they are not copied here. '+PU,
  [['Purdue Memorial Union: history','https://www.purdue.edu/operations/pmu/about/history/'],W('Purdue Memorial Union'),
   ['Purdue Memorial Union: hours','https://www.purdue.edu/operations/pmu/visit/hours/']],
  brick='?',hours='?',arch='Pond & Pond',archw='Purdue Memorial Union history page: "Pond & Pond Architects of Chicago were selected to design the PMU".'),

N('cary-quadrangle-purdue','Cary Quadrangle','West Lafayette','in','inst','standing',40.43208,-86.91805,'area','view','walk','','1927–1941',
  'Purdue\'s first modern residence hall, a quadrangle of halls built in stages from 1927 to 1941. Purdue News says Lafayette industrialist Frank Cary gave $50,000 in 1927 for a hall in memory of his son Franklin Levering Cary, who died in 1912, the year he was to enter Purdue; Cary East came first, a second gift helped build Cary Northeast, and the rest was paid for with Public Works Administration grants and university bonds. Purdue News calls it five units; the firm that renovated Cary East calls it six.',
  'Red-brick Collegiate Gothic halls with stone trim and towered gateways (Wikimedia Commons photographs), round a courtyard on Stadium Avenue. The renovators say Cary East (finished in 1928, renovated from 2001) keeps its original Collegiate Gothic character. Interior not checked.',
  'A father\'s memorial to a son who never got to enrol.',
  'A Purdue residence hall: look from Stadium Avenue and the campus walks; the halls are for residents. '+PU,
  [['Purdue News (1999): Venerable Cary first of modern residence halls','https://www.purdue.edu/uns/html3month/1999/9904.Cary.first.modernhall.html'],
   ['SchoolDesigns: Purdue University, Cary Quadrangle East','https://schooldesigns.com/Projects/purdue-university-cary-quadrangle-east']],
  conf='mixed',brick='yes',bcol='red'),
]

PIN_NOTES={
 'tippecanoe-courthouse-lafayette':'Address point for 301 Main Street, which agrees with Wikipedia\'s coordinate; the National Register list\'s point is about 400 m east and was not used.',
 'cyrus-ball-house-lafayette':'Address point for 402 South Ninth Street.',
 'lahr-house-lafayette':'Address point for 501 Main Street, the corner of Fifth and Main; the building runs east along Main.',
 'lafayette-life-building':'Address point for 300 Main Street, the corner of Third and Main.',
 'lafayette-loan-trust-building':'Address point for 133 North Fourth Street.',
 'fowler-hotel-lafayette':'Address point for 407 Ferry Street.',
 'st-boniface-church-lafayette':'Address point for 318 North Ninth Street.',
 'soldiers-home-commandants-row-lafayette':'The address point for 3851 North River Road fell in a field east of the campus; moved onto the campus by its inner circle, next to the chapel mapped on OpenStreetMap. The aerial is too coarse here to pick out Commandant\'s Row, so the pin marks the campus, not one building.',
 'purdue-memorial-union':'Address point for 101 North Grant Street.',
 'cary-quadrangle-purdue':'Address point for 1016 West Stadium Avenue (Cary Quadrangle South in OpenStreetMap); the pin marks the quadrangle.',
}
