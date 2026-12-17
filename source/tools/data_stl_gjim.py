# St. Lawrence County, New York: National Register listings the Atlas did not yet have, in Ogdensburg (the 1898 armory,
# the 1858 Arsenal, the 1868 Oswegatchie pumping station, the 1867-1870 post office, the public library in the Rosseel
# mansion, the marble-fronted Acker and Evans office, the Judge John Fine house), Heuvelton (Pickens Hall), Canton (the
# Silas Wright House, Richardson Hall), Potsdam (Bayside Cemetery, the Clarkson office building, the Market Street
# district) and Lisbon (the town hall).
# Read from Wikipedia, the National Register records, the Historical Marker Database's lists round Ogdensburg, Canton and
# Potsdam, and the St. Lawrence County Historical Association's own pages.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
HM_OGD = ['HMdb: markers in downtown Ogdensburg', 'https://www.hmdb.org/nearbylist.asp?nearby=yes&Latitude=44.6975&Longitude=-75.4925&Miles=1&MilesType=1']
HM_CAN = ['HMdb: markers in Canton', 'https://www.hmdb.org/nearbylist.asp?nearby=yes&Latitude=44.5955&Longitude=-75.1690&Miles=1&MilesType=1']
HM_POT = ['HMdb: markers in Potsdam', 'https://www.hmdb.org/nearbylist.asp?nearby=yes&Latitude=44.6700&Longitude=-74.9860&Miles=1&MilesType=1']

BATCH={'key':'stl_gjim','label':'St. Lawrence County, New York','added':'2026-12-17 16:59'}

PLACES=[
N('ogdensburg-armory-elizabeth-street','Ogdensburg Armory (1898)','Ogdensburg','nny','fort','standing',44.69917,-75.48972,'site','view','drive','','1898',
  'A National Guard armory designed by the state architect Isaac G. Perry and built in 1898: a two-story administration building with a hipped roof and a big gable-roofed drill shed behind it. A marker at the building reads "Dedicated 1898" for the 40th Separate Company of the New York National Guard, with a centennial line for 1998. It was listed on the National Register in 1995.',
  look='Load-bearing walls of reddish-brown Potsdam sandstone on a raised, rusticated foundation of light-grey limestone, with towers of five, four and three and a half stories on the main block. Its present use was not checked; the interior is not open to visitors as far as any source read says.',
  hook='A sandstone castle for a hometown militia company, with three towers of different heights.',
  accn='At 225 Elizabeth Street. Look from the street; nothing read says the building is open to the public. The 1858 Arsenal, an older armory, is on Lafayette Street about a kilometre south-west.',
  links=[W('Ogdensburg Armory'), NR('95000088','Ogdensburg Armory'), HM_OGD],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Isaac G. Perry', archw='National Register record (architect Perry, Isaac) and Wikipedia ("designed by State architect Isaac G. Perry")'),

N('ogdensburg-arsenal-lafayette-street','New York State Armory ("The Arsenal")','Ogdensburg','nny','fort','standing',44.69061,-75.4926,'site','view','drive','','1858',
  'The state\'s armory of 1858 in Ogdensburg, known as "The Arsenal", designed by the Syracuse architect Horatio Nelson White in the Gothic Revival manner. The state militia stopped using it in 1873 and the city of Ogdensburg used it into the 1960s. Wikipedia says the state still owns it and that a New York Army National Guard battalion occupies it, and that the city has no use of it without the state\'s approval; that line may describe the newer armory on Elizabeth Street, so it was not taken as settled.',
  look='A rectangular two-story block of random ashlar with central pavilions on the north and south sides; on the main front a central tower rises above the roofline and ends in a corbelled, battlemented parapet. Interior not checked.',
  hook='A battlemented 1858 arsenal that outlived its militia by a century and a half.',
  accn='At 100 Lafayette Street, state property. Look from the street.',
  links=[W('New York State Armory (Ogdensburg)'), NR('76002174','New York State Armory')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='Horatio Nelson White', archw='National Register record (architect White, Horatio Nelson) and Wikipedia ("designed by noted Syracuse architect Horatio Nelson White")'),

N('oswegatchie-pumping-station-ogdensburg','Oswegatchie Pumping Station','Ogdensburg','nny','water','standing',44.69139,-75.49222,'site','view','drive','','1868',
  'The city\'s waterworks pumping station on the Oswegatchie River, built in 1868 of random ashlar limestone and listed on the National Register in 1990. The Register record names A. A. Paquette as its architect and gives 1868, 1897 and 1912 as its significant years.',
  look='A two-story stone building built like a fortress, with tower-like projections at each of its four corners, on the river bank north of Lafayette Street. Whether any pumping machinery survives inside, and what the building is used for now, was not checked.',
  hook='A waterworks dressed up as a four-towered fort.',
  accn='On Mechanic Street north of Lafayette Street, by the Oswegatchie River. Look from the street; nothing read says it is open.',
  links=[W('Oswegatchie Pumping Station'), NR('90000816','Oswegatchie Pumping Station')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='A. A. Paquette', archw='National Register record: architect Paquette, A.A.'),

N('ogdensburg-post-office-1870','United States Post Office and Courthouse (Frederic Remington Post Office Building)','Ogdensburg','nny','civic','standing',44.69558,-75.49133,'exact','open','drive','','1867–1870',
  'Built in 1867 to 1870 to plans from the Treasury\'s Supervising Architect, Alfred B. Mullett, for the post office, a federal courtroom and Treasury offices; the marker at the building puts its cost at $265,000 and says President Ulysses S. Grant attended a reception there on August 7, 1872. It lost its octagonal domed cupola in 1906. The marker calls it the oldest working post office in New York State; in 2009 Congress named it the Frederic Remington Post Office Building, for the painter who spent his boyhood in the city.',
  look='A two-story building of regular ashlar blocks, 120 feet by 60 feet; the marker says the stone is Berea sandstone. The cupola is gone. As a working post office its lobby is open in post office hours (not read here).',
  hook='Grant shook hands here in 1872, and you can still buy stamps.',
  accn='At 431 State Street. A working post office: the lobby is open in its business hours, which were not read for this entry.',
  links=[W('United States Post Office (Ogdensburg, New York)'), NR('77001525','U.S. Post Office'), HM_OGD],
  conf=None, th=None, thn=None, brick='no', hours='?',
  arch='Alfred B. Mullett', archw='National Register record (architect Mullett, Alfred B.), Wikipedia and the HMdb marker "Federal Building" (designed by Alfred B. Mullett)'),

N('ogdensburg-public-library','Ogdensburg Public Library (Rosseel mansion)','Ogdensburg','nny','civic','standing',44.69915,-75.49322,'exact','open','drive','','1810',
  'The middle of the building was the Rosseel mansion; Wikipedia\'s article on the Library Park district dates the library to 1810. The marker outside says the house was later the summer home of George C. Clark of New York City and became the public library in 1895 through his gift and the contributions of townspeople, and that George Hall and John C. Howard rebuilt it in 1922, as they rebuilt the Parish mansion next door as the Remington memorial.',
  look='A working public library at the head of Library Park, with the Remington Museum and the Soldiers and Sailors Monument beside it in the Library Park Historic District. Which parts of the house survive inside the 1922 rebuilding was not checked.',
  hook='A merchant\'s mansion turned into the town library by a summer resident.',
  accn='At 312 Washington Street, the public library: open in library hours, which were not read for this entry. Street parking round Library Park.',
  links=[W('Library Park Historic District (Ogdensburg, New York)'), NR('82001270','Library Park Historic District'), HM_OGD],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('acker-evans-law-office-ogdensburg','Acker and Evans Law Office (Ogdensburg Bank)','Ogdensburg','nny','civic','standing',44.69708,-75.4925,'site','view','drive','','c. 1830',
  'Built about 1830 as a bank, the Ogdensburg Bank, then used in turn as a ticket agency, an insurance office, an express office and at last a law office. It was listed on the National Register in 1983.',
  look='A small rectangular Greek Revival building with a front of smooth-faced white marble quarried nearby. Interior not checked.',
  hook='A marble-fronted 1830 bank the size of a house.',
  accn='In downtown Ogdensburg near Library Park. Look from the street; nothing read says it is open.',
  links=[W('Acker and Evans Law Office'), NR('83001792','Acker and Evans Law Office')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('judge-john-fine-house-ogdensburg','Judge John Fine House','Ogdensburg','nny','landmark','standing',44.69611,-75.49139,'site','view','drive','','c. 1823',
  'A two-story Greek Revival house added to an older story-and-a-half rear wing built about 1823, both of local blue limestone. John Fine came to Ogdensburg in 1815; a marker in the city says he was county judge for 18 years, went to Congress in 1839 and the state Senate in 1848, and promoted women\'s rights.',
  look='Three bays wide with a gabled roof, the stone wing behind. A private house: look from the street.',
  hook='',
  accn='A private home near the post office downtown; look from the sidewalk only.',
  links=[W('Judge John Fine House'), NR('86000012','Judge John Fine House'), HM_OGD],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('pickens-hall-heuvelton','Pickens Hall','Heuvelton','nny','civic','standing',44.61743,-75.40606,'exact','open','drive','','1858',
  'A three-story Italianate stone building of 1858, 65 feet wide and 74 feet deep, with shops below, offices and storage on the second floor and a hall on the top floor that served as a vaudeville stage. The Heuvelton Historical Association restored it with a $50,000 state grant of 2007 among other money; Wikipedia gives the whole restoration as $2.75 million and says it won the Preservation League of New York State\'s Excellence in Historic Preservation award.',
  look='The stone block on North State Street, with Pickens General Store on the ground floor, a function room on the second and the restored opera house on the third, which holds performances. Days and times were not read from the store\'s or the association\'s own page.',
  hook='A village general store with a restored vaudeville opera house two floors up.',
  accn='At 83 North State Street, Heuvelton; run by the Heuvelton Historical Association. Hours not checked.',
  links=[W('Pickens Hall'), NR('04001205','Pickens Hall')],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('silas-wright-house-canton','Silas Wright House and Museum','Canton','nny','landmark','standing',44.59612,-75.16822,'exact','open','drive','','1833–1834',
  'Moses Whitcomb built a two-room cottage here in 1833 and 1834; in 1834 Silas Wright and his wife Clarissa bought it, with a garden, orchard and pasture, and enlarged it in the Greek Revival style over the next ten years. Wright was a United States senator from 1833 to 1843 and governor of New York from 1844 to 1846. After them it was a Universalist parsonage, a boarding house and tea room called the Tea Cozy in the 1930s and a home whose owner ran a pizza parlor in the old livery; the St. Lawrence County Historical Association bought it in 1973 and 1974 and opened it as a museum after restoring it in 1976 to 1978.',
  look='The Greek Revival house on the village park, with a 1980s rear wing and the Red Barn addition of 2000 to 2001 that holds exhibits, the research room and archives. A marker in front reads "Home of Silas Wright".',
  hook='A senator and governor\'s house that was later a tea room and a pizza parlor.',
  accn='St. Lawrence County Historical Association, 3 East Main Street. Admission $5 for non-members, free for members and children 12 and under; free parking behind the house, accessible entrance by the Red Barn at the back. Hours from the association\'s own page: it gives reduced museum hours to December 22, 2026, while its header says Tuesday to Saturday 10 to 4.',
  links=[['St. Lawrence County Historical Association','https://slcha.org/'], ['SLCHA: The Silas Wright House','https://slcha.org/about/the-silas-wright-house/'], HM_CAN],
  conf=None, th=None, thn=None, brick='?', hours='Tuesday to Friday 10 a.m. to 4 p.m. (reduced hours to December 22, 2026; otherwise Tuesday to Saturday 10 to 4)'),

N('richardson-hall-st-lawrence-university','Richardson Hall, St. Lawrence University','Canton','nny','inst','standing',44.59206,-75.16318,'exact','view','walk','','1855–1856',
  'The first building of St. Lawrence University, which the state legislature chartered on April 3, 1856; the university\'s marker says Richardson Hall\'s cornerstone was laid on June 18, 1856, and the hall\'s own marker says it was erected in 1856. The Register record gives 1855 and 1856 and lists it for education, architecture and religion.',
  look='A hall on the old campus near Herring–Cole Hall, with a Register marker. What it is used for now and whether visitors may go in was not checked.',
  hook='The building the university started with.',
  accn='On the St. Lawrence University campus off Romoda Drive. Walk the campus paths; the interior was not checked.',
  links=[NR('74002204','Richardson Hall, St. Lawrence University'), HM_CAN],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('bayside-cemetery-potsdam','Bayside Cemetery and Gatehouse','Potsdam','nny','burial','standing',44.65675,-74.99072,'site','public','walk','cemeteries','1865',
  'A rural cemetery laid out in 1865, with a gatehouse complex built in 1901 that held a receiving room for the dead and mourners, the caretaker family\'s quarters and a bell tower. Among its monuments are the Clarkson mausoleum of 1873, the Morgan family obelisk and the Soldiers Monument of 1903. It was listed on the National Register in 2004.',
  look='The gatehouse is Châteauesque, of red Potsdam sandstone laid in ashlar. The marker at the gate says visitors are welcome, that it is open in daylight and that it is still an active burial ground.',
  hook='A sandstone château at the gate of the dead.',
  accn='At 115 Clarkson Avenue. The cemetery\'s own marker at the grounds says visitors are welcome in daylight hours; who owns it was not read. An active cemetery: keep clear of services.',
  links=[W('Bayside Cemetery and Gatehouse Complex'), NR('03000026','Bayside Cemetery and Gatehouse Complex'), HM_POT],
  conf=None, th=None, thn=None, brick='no', hours='Daylight hours'),

N('clarkson-office-building-potsdam','Clarkson Office Building','Potsdam','nny','civic','standing',44.66778,-74.98889,'area','view','walk','','1901',
  'A small office building of 1901 for the Clarkson family, Potsdam\'s leading family, in the Romanesque manner. A marker on the river walk says it was built in the ashlar style of masonry. It was listed on the National Register in 2003.',
  look='Two stories, three bays by three, square, of red Potsdam sandstone, with a battlemented roofline. Interior not checked.',
  hook='',
  accn='On Maple Street near Trinity Episcopal Church. Look from the street.',
  links=[W('Clarkson Office Building'), NR('03000031','Clarkson Office Building'), HM_POT],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('market-street-historic-district-potsdam','Market Street Historic District','Potsdam','nny','town','standing',44.67028,-74.98667,'area','public','walk','','1820–1900',
  'What is left of the village\'s nineteenth-century business core: 27 contributing buildings from 1820 to 1900, on Market and Raymond streets, in Federal, Italianate and Romanesque styles. It was listed on the National Register in 1979.',
  look='A walk along Market Street by the Raquette River, near Trinity Church and the Civic Center. Which buildings are of Potsdam sandstone was not checked building by building.',
  hook='',
  accn='The village of Potsdam\'s own streets; the buildings are private businesses and homes, seen from the sidewalk. Street parking.',
  links=[W('Market Street Historic District (Potsdam, New York)'), NR('79003171','Market Street Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('lisbon-town-hall','Lisbon Town Hall','Lisbon','nny','civic','standing',44.72904,-75.32046,'exact','view','drive','','1889',
  'The town hall of 1889, a big frame building shaped like a barn, with Queen Anne decoration and a gambrel roof. It was listed on the National Register in 1980.',
  look='Two and a half stories over a basement of local stone that shows above ground. Interior not checked.',
  hook='A town hall built like a gambrel-roofed barn.',
  accn='At 6963 County Road 10 in Lisbon; the Lisbon depot museum is a short walk away. Look from the road outside office hours.',
  links=[W('Lisbon Town Hall'), NR('80004336','Lisbon Town Hall')],
  conf=None, th=None, thn=None, brick='no', hours=''),
]

PIN_NOTES={
 'ogdensburg-armory-elizabeth-street':'Wikipedia coordinate for 225 Elizabeth Street; the leaf-off aerial shows it on a large pale-roofed building with a long wing, the biggest on its block.',
 'ogdensburg-arsenal-lafayette-street':'Wikipedia coordinate for 100 Lafayette Street; the aerial shows it at the east end of the Lafayette Street bridge over the Oswegatchie, among trees beside a building that is taken to be the Arsenal (not confirmed).',
 'oswegatchie-pumping-station-ogdensburg':'Wikipedia coordinate; the aerial shows it on a square building on the east bank just below the dam, in Crescent Park.',
 'ogdensburg-post-office-1870':'OpenStreetMap address point for 431 State Street; the aerial shows it on a large flat-roofed block by the Oswegatchie.',
 'ogdensburg-public-library':'OpenStreetMap library point, 312 Washington Street; the aerial shows it on a red-roofed building in the middle of Library Park.',
 'acker-evans-law-office-ogdensburg':'Wikipedia coordinate; the aerial shows it at a street edge among downtown buildings, so the building itself was not picked out.',
 'judge-john-fine-house-ogdensburg':'Wikipedia coordinate; the aerial shows it on a house on the street a block from the river.',
 'pickens-hall-heuvelton':'OpenStreetMap point for Pickens Hall at 83 North State Street (the Wikipedia point is about 200 m north); the aerial shows it on a large block at the river bridge.',
 'silas-wright-house-canton':'OpenStreetMap building mapped as the Silas Wright House, 3 East Main Street; the aerial shows it on a house with a long rear wing.',
 'richardson-hall-st-lawrence-university':'OpenStreetMap building mapped as Richardson Hall; the aerial shows it on a building on the old quad where the campus paths meet.',
 'bayside-cemetery-potsdam':'OpenStreetMap area for Bayside Cemetery; the aerial shows it among rows of graves and drives. The gatehouse was not picked out.',
 'clarkson-office-building-potsdam':'Wikipedia coordinate; the aerial shows it on the road at the east end of a bridge over the Raquette River, beside small buildings, so the office building was not picked out.',
 'market-street-historic-district-potsdam':'Wikipedia coordinate for the district; the aerial shows it among the downtown commercial blocks on Market Street.',
 'lisbon-town-hall':'OpenStreetMap town hall point, 6963 County Road 10; the aerial shows it on a large building on the road through the hamlet.',
}
