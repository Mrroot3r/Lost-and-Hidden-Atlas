# Canandaigua and Clifton Springs, Ontario County, New York: National Register listings the Atlas did not yet have.
# Canandaigua: Sonnenberg Gardens and Mansion, the Granger Homestead, the Main Street historic district, the county
# courthouse, the old post office, Woodlawn Cemetery, the veterans hospital, the Miller Corsets factory, two ward
# schools, and the Chapin, Benham, Gorham (Oak Hill) and Cobblestone Manor houses. Clifton Springs: the 1892 sanitarium
# building of Dr. Henry Foster's water cure and Foster Cottage.
# Read from Wikipedia, the National Register records, the Woodlawn Cemetery and Gorham House nominations, the pages of
# Sonnenberg Gardens, the Granger Homestead and the Clifton Springs Historical Society, Finger Lakes 1 news, the Wood
# Library audio tour and Exploring Upstate.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'cdga_uryo','label':'Canandaigua and Clifton Springs, New York','added':'2026-12-17 15:32'}

PLACES=[
N('sonnenberg-gardens-canandaigua','Sonnenberg Gardens and Mansion State Historic Park','Canandaigua','wny','inst','standing',42.89943,-77.27126,'site','open','walk','','1863–1923',
  'New York banker Frederick Ferris Thompson and his wife Mary Clark Thompson, daughter of Governor Myron Holley Clark, bought the hill called Sonnenberg ("sunny hill") as their summer place in 1863, and in 1885 to 1887 replaced the farmhouse with a forty-room Queen Anne mansion. Nine gardens in different styles were laid out between 1902 and 1919. After Mary Thompson died in 1923 her nephew sold the estate to the federal government, which built the veterans hospital on the farm next door; an act of Congress passed it to a local nonprofit in 1972, it opened to the public in 1973, and New York State bought it in 2005, with the nonprofit still running it.',
  look='The mansion is rusticated graystone trimmed with Medina sandstone, with timber and stucco gables and a slate roof; two of its three floors are furnished and shown. Around it: a Lord and Burnham conservatory complex of 1903 to 1915 with a domed palm house, a Japanese garden with a tea house, the Sub Rosa garden\'s white marble fountain, a rose garden of over 2,500 bushes, the Italian garden\'s fleur-de-lis beds, a puddingstone rock garden with streams and falls, and a 1914 Roman bath and bathhouse.',
  hook='A banker\'s widow\'s nine gardens and a domed glasshouse on a sunny hill above the lake.',
  accn='A state historic park run by the nonprofit Sonnenberg Gardens, at 151 Charlotte Street. Admission is charged (adults $16 when read), tickets sold only at the booth. Hours from the park\'s own visit page, December 2026.',
  links=[W('Sonnenberg Gardens'), NR('73001240','Sonnenberg Gardens'), ['Sonnenberg Gardens: visit','https://sonnenberg.org/visit/']],
  conf=None, th=[42.89648,-77.27089], thn='Sonnenberg parking lot off Gibson Street', brick='no', hours='May 1 to October 31: Thursday to Monday 9:30 a.m. to 4:30 p.m. (admissions close 4 p.m.); closed Tuesday and Wednesday',
  arch='Francis R. Allen; Ernest Bowditch', archw='Wikipedia (mansion and Roman bath by Francis R. Allen); National Register record lists Bowditch, Ernest (gardens)'),

N('granger-homestead-canandaigua','Granger Homestead and Carriage Museum','Canandaigua','wny','landmark','standing',42.89764,-77.28679,'site','open','drive','','1816',
  'Gideon Granger, Postmaster General under Jefferson and Madison, built this Federal mansion on North Main Street in 1816 as his retirement home, and four generations of Grangers kept it. It faced demolition in 1945 and was saved; the museum was founded in the 1960s with carriages given by Joseph Cribb.',
  look='The Federal house on Main Street, shown only by guided tour, and barns holding close to a hundred carriages, sleighs and wagons from the early 1800s on, with the Granger family\'s farm tools.',
  hook='The Postmaster General\'s retirement house and a hundred carriages out back.',
  accn='Run by the Granger Homestead Society at 295 North Main Street; admission charged (adults $10 when read). Its visit page, read December 2026, said the season had ended and tours reopen May 1, 2027, without days or times; check before going.',
  links=[W('Granger Homestead'), ['Granger Homestead: visit','https://grangerhomestead.org/visit/']],
  conf=None, th=[42.89817,-77.28674], thn='Mapped parking lot just north of the house, off Chapel Street', brick='?', hours='Guided tours only; season from May 1 (reopens May 1, 2027); days and times not given on its page'),

N('canandaigua-historic-district','Canandaigua Historic District (Main Street)','Canandaigua','wny','town','standing',42.89000,-77.28306,'area','public','walk','','1810s–1930s',
  'Oliver Phelps opened a land office here in 1789, the year Ontario County was made, and Canandaigua became the county seat; Phelps gave land for a public square on high ground on Main Street, and the street was laid out wider than the others, with deep lawns. The district listed in 1984 holds 354 properties from the 1810s to the 1930s, the historic core of the town, including the old North Main Street district; 68 more were added in 2016.',
  look='Commercial blocks, churches and houses in Greek Revival, Italianate and Colonial Revival dress along Main Street, with the county courthouse on the square, the city hall, the old post office and the First Congregational Church.',
  accn='Public streets and sidewalks in the center of the city; Main Street is NY 21 and 332. The buildings are private, public or church property; look from the street unless a building opens.',
  links=[W('Canandaigua Historic District'), NR('84002856','Canandaigua Historic District'), ['Woodlawn Cemetery nomination (history of the village)','https://npgallery.nps.gov/AssetDetail/NRIS/14000914']],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart=['ontario-county-courthouse-canandaigua: the courthouse is one building inside the district','old-post-office-canandaigua: the post office is one building inside the district']),

N('ontario-county-courthouse-canandaigua','Ontario County Courthouse','Canandaigua','wny','civic','standing',42.88879,-77.28109,'exact','view','walk','','1857–1858; 1908',
  'The courthouse on the public square at 27 North Main Street dates from 1857 or 1858 (the sources differ), and its north and south end bays were added in 1908. In 1873 Susan B. Anthony was tried here and found guilty of voting in the presidential election of the year before. A large boulder at the southwest corner of the grounds marks the Canandaigua Treaty between the United States and the Haudenosaunee (the Wood Library tour gives the year as 1798; no other source was read for it).',
  look='A domed courthouse with a gilded statue of Justice on top; the second-floor courtrooms hold a gallery of portraits of county people. Interior not checked for visitors.',
  hook='Where Susan B. Anthony was tried for voting.',
  accn='A working county courthouse on Main Street in the historic district: look from the square and the street. No visiting arrangements were read.',
  links=[W('Ontario County Courthouse'), ['Wood Library audio tour: Ontario County Courthouse','https://woodlibraryaudiotour1.blogspot.com/2013/02/a-ontario-county-courthouse-27-north.html']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  apart='canandaigua-historic-district: the district takes in the whole of Main Street; this is one building in it'),

N('old-post-office-canandaigua','Old U.S. Post Office and Courthouse (YMCA)','Canandaigua','wny','civic','standing',42.88840,-77.28241,'exact','view','walk','','1910–1912; 1938',
  'Mary Clark Thompson bought the site in 1910, gave it to the government and paid the Boston firm Allen and Collens to design the post office, one of only three in the state designed privately under the Tarsney Act and the only one outside New York City. The 1850 Atwater Block was pulled down for it; building began in 1910 and it opened two years later, also serving as a federal courthouse. A third story was added in 1938 under Louis A. Simon; the Postal Service left about 1991 and the YMCA next door bought it and joined it to its own building.',
  look='Three stories of granite on a raised basement, with a portico of four fluted Doric columns; the windows behind it follow the Erechtheion in Athens. The architrave is cut "United States Post Office And Courthouse" and the top of the portico "A.D. MCMXI". Inside, Wikipedia describes a white marble lobby with Doric pilasters and a terrazzo floor, and the old courtroom at the back.',
  accn='Now part of the YMCA on North Main Street opposite the courthouse; look from the street.',
  links=[W('United States Post Office (Canandaigua, New York)'), NR('88002465','US Post Office--Canandaigua')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Allen and Collens; Louis A. Simon', archw='National Register record (Allen & Collens; US Treasury Dept.) and Wikipedia (1938 story under Louis Simon)',
  stone='A.D. MCMXI', stonew='Wikipedia, describing the front: an anthemion set between the engraved words "A.D. MCMXI"',
  apart='canandaigua-historic-district: the district takes in the whole of Main Street; this is one building in it'),

N('woodlawn-cemetery-canandaigua','Woodlawn Cemetery and the Thompson chapel','Canandaigua','wny','burial','standing',42.88833,-77.29889,'area','public','walk','cemeteries','1884',
  'Citizens led by undertaker Oscar Crane formed the Canandaigua Cemetery Association in 1884, when the settlement-era burying grounds were full, and hired Joseph Earnshaw of Cincinnati to lay out a "landscape lawn plan" cemetery beside Sucker Brook; the first burial was a Civil War veteran in November 1884. Mary Clark Thompson gave the stone Gothic Revival chapel of 1909, designed by Francis R. Allen, which replaced the receiving vault. Governor Myron Holley Clark and the Thompsons are buried here, and Gideon Granger has a memorial marker.',
  look='The nomination of 2014 describes an iron arch and gates in a long stone wall on North Pearl Street, the Shingle-style superintendent\'s cottage of 1892, stone-arched bridges over the brook and a limestone and Medina sandstone bridge by the chapel, the Thompson plot on the ridge (a curved wall with a relief of Christ), the Sutherland monument with its mourning figure, and the Grand Army section. The chapel, with English glass, tile floors and carved pews, was then shuttered awaiting restoration.',
  accn='An active cemetery owned and run by the Canandaigua Cemetery Association (per the 2014 nomination); the one entrance is on North Pearl Street near West Gibson Street. Visiting hours not checked; be respectful of services.',
  links=[W('Woodlawn Cemetery (Canandaigua, New York)'), NR('14000914','Woodlawn Cemetery')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Joseph Earnshaw; Francis R. Allen; John Handrahan', archw='National Register nomination: cemetery by Joseph Earnshaw, chapel by Francis R. Allen, entrance arch and gates by John Handrahan'),

N('canandaigua-va-hospital','Canandaigua Veterans Hospital','Canandaigua','wny','inst','standing',42.90103,-77.27015,'area','view','drive','','1932–1950',
  'Built in 1932 on the former Sonnenberg farm, which the federal government bought from the Thompsons\' heir in 1931, the Veterans Administration opened it in 1933 as a neuropsychiatric hospital for veterans. The district listed in 2012 counts 29 buildings of 1931 to 1950: main building, dining hall, acute and continued-treatment buildings, recreation hall, laundry, boiler plant, quarters and gatehouse.',
  look='Brick Tudor and Jacobethan Revival buildings with crenellation, gabled parapets, half-timbering and Tudor arches on landscaped grounds at 400 Fort Hill Avenue.',
  accn='A working VA medical center: outside view only, from Fort Hill Avenue. Its grounds are for patients and staff.',
  links=[W('Canandaigua Veterans Hospital Historic District'), NR('12000161','Canandaigua Veterans Hospital Historic District'), W('Sonnenberg Gardens')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Construction Division, Veterans Bureau', archw='National Register record: Const. Div., Veterans Bureau Const. Service, VA'),

N('miller-corsets-factory-canandaigua','Miller Corsets factory (Hunter House)','Canandaigua','wny','industry','standing',42.88702,-77.28192,'site','view','walk','','',
  'A four-story brick factory at 10 Chapin Street that housed the Miller Corset factory and later Labelon; the site made parachutes in the Second World War, then stood empty from 2002. It was listed on the National Register as the Miller Corsets, Inc. Factory, and in 2025 work began turning it into 51 apartments called Hunter House.',
  look='The four-story brick factory, under conversion to apartments in December 2026. Dates of building were not found in what was read.',
  accn='Private; a construction site at 10 Chapin Street, behind Main Street. Look from the street.',
  links=[['Finger Lakes 1: old corset factory to become apartments (2025)','https://www.fingerlakes1.com/2025/11/23/old-corset-factory-to-become-canandaigua-apartments/'], ['Finger Lakes 1: Hunter House hearing (2026)','https://www.fingerlakes1.com/2026/12/09/canandaigua-hearing-hunter-house-labelon-factory-apartments/']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('thaddeus-chapin-house-canandaigua','Thaddeus Chapin House','Canandaigua','wny','landmark','standing',42.88220,-77.29173,'exact','view','drive','','1820s',
  'A two-story, six-bay brick Federal house on a slightly raised basement, built in the 1820s, with a late 19th-century frame barn on the lot. Listed on the National Register in 1984.',
  look='Brick Federal front with a steep gabled roof and a center porch at the door; the barn stands behind. Private.',
  accn='Private house at 128 Thad Chapin Street: look from the street.',
  links=[W('Thaddeus Chapin House'), NR('84002861','Chapin, Thaddeus, House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('adelaide-avenue-school-canandaigua','Adelaide Avenue School','Canandaigua','wny','civic','standing',42.88371,-77.28606,'exact','view','drive','','c. 1890',
  'A one-story ward school of polychrome brick on a raised basement, built about 1890 and designed by Orlando K. Foote; with the Saltonstall Street School it is one of the town\'s two surviving late 19th-century ward schools. Listed in 1984.',
  look='Queen Anne trim: a many-gabled roof with a louvred cupola on top. Present use not checked.',
  accn='At 108 to 116 Adelaide Avenue: look from the street.',
  links=[W('Adelaide Avenue School'), NR('84002822','Adelaide Avenue School')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Orlando K. Foote', archw='National Register record (Foote, Orlando K.)'),

N('saltonstall-street-school-canandaigua','Saltonstall Street School','Canandaigua','wny','civic','standing',42.88427,-77.27599,'exact','view','drive','','1875; 1890',
  'A one-story polychrome brick ward school on a raised basement, begun in 1875 with a large addition in 1890; the Register names Orlando K. Foote and Albion Ellis as architects. A twin in style to the Adelaide Avenue School. Listed in 1984.',
  look='Queen Anne gables under a louvred cupola. Present use not checked.',
  accn='At 47 Saltonstall Street: look from the street.',
  links=[W('Saltonstall Street School'), NR('84002877','Saltonstall Street School')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Orlando K. Foote; Albion Ellis', archw='National Register record (Foote, Orlando K.; Ellis, Albion)'),

N('cobblestone-manor-canandaigua','Cobblestone Manor','Canandaigua','wny','landmark','standing',42.90316,-77.29169,'exact','view','drive','','1830s',
  'A two-story Greek Revival house of cobblestone, built in the 1830s; in the early 20th century it gained a Colonial Revival front porch. Listed in 1984.',
  look='Cobblestone walls; the porch has fluted Doric columns and a cornice with modillions. Private.',
  accn='Private house at 495 North Main Street: look from the street.',
  links=[W('Cobblestone Manor'), NR('84002862','Cobblestone Manor')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('benham-house-canandaigua','Benham House','Canandaigua','wny','landmark','standing',42.88339,-77.27871,'exact','view','drive','','c. 1876',
  'A two-story, three-bay Italianate brick house built about 1876 at 280-282 South Main Street. Listed in 1984.',
  look='Low hipped roof topped by a cupola with cast iron cresting, a full-width front porch and a two-story projecting bay window. Private.',
  accn='Private house on South Main Street: look from the street.',
  links=[W('Benham House'), NR('84002823','Benham House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('gorham-house-oak-hill-canandaigua','William W. Gorham House (Oak Hill)','Canandaigua','wny','landmark','standing',42.86575,-77.30469,'site','view','drive','','1827–1832',
  'William Wood Gorham was his own contractor for this stone farmhouse, built by Malachi Loveland and Jonathan Wells: the walls went up in 1827 and 1828, the inside was finished in 1828 and 1829, and marble mantels came in 1831. The nomination calls it one of the largest and best-kept early stone farmhouses in the county. The children\'s illustrator Eloise Wilkin lived here from 1945 to 1961, and the house turns up in several of her Little Golden Books.',
  look='Early Greek Revival: a front of rough-faced cut stone with Onondaga limestone trim, fieldstone sides and back, and tapered stone piers at the center door with an Egyptian air. Inside, the nomination describes black-and-gold Portoro marble mantels and the original windows, doors and woodwork. Private.',
  hook='The stone farmhouse in the Little Golden Books.',
  accn='Private home at 5266 Parrish Street Extension, outside the city: look from the road.',
  links=[NR('100010386','William W. Gorham House'), ['National Register nomination (New York State)','https://www.parks.ny.gov/documents/shpo/national-register/WilliamGorhamHouseCanandaiguaOntarioCo.pdf']],
  conf=None, th=None, thn=None, brick='no', hours='',
  builder='Malachi Loveland; Jonathan Wells', archw='National Register nomination: William Wood Gorham acted as his own contractor; Malachi Loveland and Jonathan Wells did the work'),

N('clifton-springs-sanitarium','Clifton Springs Sanitarium (Spa Apartments)','Clifton Springs','wny','inst','standing',42.96120,-77.13632,'exact','view','walk','','1892–1974',
  'Dr. Henry Foster founded his Water Cure at the sulphur springs here in 1850, and the village grew up around it. The five-story sanitarium building, begun in 1892, was designed by Pierce and Bickford of Elmira; the sanitarium closed in 1974 and the building became apartments for older people. Its chapel holds a Tiffany glass mosaic of the Last Supper, about 16 feet wide, shown at the Pan-American Exposition in Buffalo in 1901 and given in Foster\'s memory; residents saved the chapel from demolition in the early 1970s.',
  look='An L-shaped Richardsonian Romanesque brick block 244 feet long, eleven bays wide with a conical-roofed tower at each end and a square tower in the middle. The historic district round it adds the Foster Block (1865, with 1899 and 1920 additions), the 1879 YMCA, the 1896 sanitarium, Maxwell Hall (1926) and the Woodbury Building (1927). The chapel is inside a private apartment building: ask the building\'s management about seeing the mosaic.',
  hook='A water cure palace with a Tiffany Last Supper in its chapel.',
  accn='Private apartment building at 11 East Main Street; look from the street. Foster Cottage, the historical society\'s museum, is next door.',
  links=[W('Clifton Springs Sanitarium'), W('Clifton Springs Sanitarium Historic District'), NR('79001615','Clifton Springs Sanitarium'), ['Foster Cottage Museum: the Tiffany mosaic','https://fostercottage.org/content/museum/Tiffany-Mosaic'], ['Exploring Upstate: the Last Supper mosaic (2016)','https://exploringupstate.com/the-last-supper-tiffany-mosaic-in-clifton-springs/']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Pierce and Bickford', archw='National Register record (Pierce & Bickford) and Wikipedia',
  apart='foster-cottage-museum-clifton-springs: Dr. Foster\'s 1854 house, a separate building on the same grounds'),

N('foster-cottage-museum-clifton-springs','Foster Cottage Museum','Clifton Springs','wny','landmark','standing',42.96125,-77.13765,'exact','open','walk','','1854',
  'The 1854 home of Dr. Henry Foster, who founded the Clifton Springs Water Cure in 1850, stands on the sanitarium grounds and is part of the Clifton Springs Sanitarium Historic District. It is now the museum of the Clifton Springs Historical Society.',
  look='A museum of the village and the water cure; free admission.',
  accn='Clifton Springs Historical Society, 9 East Main Street; free, groups book ahead. Hours from the museum\'s own page, December 2026.',
  links=[['Foster Cottage Museum','https://fostercottage.org/content/museum/Tiffany-Mosaic'], W('Clifton Springs Sanitarium')],
  conf=None, th=None, thn=None, brick='?', hours='June to August: Wednesday to Saturday 10 a.m. to 4 p.m.; September to May: Tuesday to Friday 10 a.m. to 4 p.m.; free',
  apart='clifton-springs-sanitarium: the big 1892 sanitarium building next door'),

]

PIN_NOTES={
 'sonnenberg-gardens-canandaigua':'Address point for 151 Charlotte Street from the ArcGIS geocoder; the aerial shows it on the mansion, beside the Italian garden. The parking point is the mapped lot on the park off Gibson Street.',
 'granger-homestead-canandaigua':'Address point for 295 North Main Street from the ArcGIS geocoder, matching Wikipedia; the aerial shows it on the house set back from Main Street, with a parking lot to the north.',
 'canandaigua-historic-district':'The Register list point for the district, on Main Street among the commercial blocks; the district is long, so the precision is area.',
 'ontario-county-courthouse-canandaigua':'Address point for 27 North Main Street from the ArcGIS geocoder; the aerial shows it on the building on the square with a round dome at its middle, west of a larger white building.',
 'old-post-office-canandaigua':'Address point for 28 North Main Street from the ArcGIS geocoder; the aerial shows it on the front block on the west side of Main Street, joined to the larger YMCA building behind.',
 'woodlawn-cemetery-canandaigua':'Wikipedia point; the aerial shows it among the graves and curving drives of the older part of the cemetery, with the brook and ridge to the north. The entrance is on North Pearl Street.',
 'canandaigua-va-hospital':'Address point for 400 Fort Hill Avenue from the ArcGIS geocoder; the aerial shows it on a lawn beside the large hospital buildings, with construction on the north side, so the precision is area.',
 'miller-corsets-factory-canandaigua':'Address point for 10 Chapin Street from the ArcGIS geocoder; the aerial shows it on a large flat-roofed building south of the railroad, a block off Main Street.',
 'thaddeus-chapin-house-canandaigua':'Address point for 128 Thad Chapin Street from the ArcGIS geocoder, matching the Register list; the aerial shows it on a house with an outbuilding behind.',
 'adelaide-avenue-school-canandaigua':'Address point for 108 Adelaide Avenue from the ArcGIS geocoder, matching the Register list; the aerial shows it on a larger building among houses.',
 'saltonstall-street-school-canandaigua':'Address point for 47 Saltonstall Street from the ArcGIS geocoder, matching the Register list; the aerial shows it on a larger building among houses.',
 'cobblestone-manor-canandaigua':'Address point for 495 North Main Street from the ArcGIS geocoder, matching the Register list; the aerial shows it on a house on the east side of Main Street.',
 'benham-house-canandaigua':'Address point for 280 South Main Street from the ArcGIS geocoder, matching the Register list; the aerial shows it on a house at the corner of South Main Street.',
 'gorham-house-oak-hill-canandaigua':'Address point for 5266 Parrish Street Extension from the ArcGIS geocoder; the aerial shows it on a house in trees just off the road, among fields.',
 'clifton-springs-sanitarium':'Address point for 11 East Main Street from the ArcGIS geocoder, matching the Spa Apartments building in OpenStreetMap; the aerial shows the long building on the south side of Main Street with a round tower at each end.',
 'foster-cottage-museum-clifton-springs':'The Foster Cottage Museum point in OpenStreetMap, moved from the geocoder point for 9 East Main Street, which fell on the sanitarium wing; the aerial shows a smaller building west of the sanitarium on the south side of Main Street.',
}
