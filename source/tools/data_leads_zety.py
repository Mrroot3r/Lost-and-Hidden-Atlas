# December 8, 2026: leads job (PROMPTS.md job 3), sixteen leads from tools/leadq.py, settled one by one.
# What came of each lead is in tools/lead_zety.py. Every fact below comes from a source opened in this session:
# Wikipedia read as raw text, National Register records and forms (tools/form.py), the managing bodies' own pages,
# and the other pages named in each place's links.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
ST='On a city street: look from the pavement. Street parking only; no lot was looked for.'

BATCH={'key':'leads_zety','label':'Leads: a 1762 mill, a Chesapeake light, Contention City and city landmarks','added':'2026-12-08 07:57'}

PLACES=[
N('coffeetown-grist-mill','Coffeetown Grist Mill','Williams Township, Pennsylvania','pane','industry','standing',40.61936,-75.20814,'site','view','drive','','1762',
  'A stone grist mill at Coffeetown, about seven miles south of Easton, built in 1762 and given its present size by additions in the 1800s. It is a banked building, two and a half storeys high on the banked side and 36 by 50 feet. In the 1920s it became a fertilizer factory, and it also served for a time as a schoolhouse and a post office. It is now a private home, and was listed on the National Register in 1977.',
  'The rubble-stone walls and, in the south gable over a window, a datestone cut "I R 1762". Frey\'s Run passes close by. Interior not checked; it is a private house.',
  '',
  'A private residence (Wikipedia): look from the public road only. The Register record places it at Coffeetown and Kressman Roads. No parking was looked for; do not stop in a driveway.',
  [W('Coffeetown Grist Mill'),L('National Register record 77001179','https://npgallery.nps.gov/AssetDetail/NRIS/77001179')],
  conf=None,th=None,thn=None,brick='no',bcol='none',
  stone='I R 1762',stonew='A photograph on Wikimedia Commons of the south side, "Coffeetown Grist Mill 02.JPG", shows the stone; Wikipedia\'s caption gives it as "I.R. 1762".'),

N('pooles-island-light','Pooles Island Light','Pooles Island, Chesapeake Bay (Harford County), Maryland','md','light','standing',39.29044,-76.26633,'site','boat','boat','','1825–1939',
  'The oldest lighthouse still standing in Maryland: a roughly built granite tower on Pooles Island in the upper Chesapeake, near the mouths of the Gunpowder and Bush rivers. Congress gave $5,000 for it in 1824, and John Donahoo, who went on to build many of the bay\'s lights, built it with Simon Frieze. The army bought the island for Aberdeen Proving Ground in 1917; the light was decommissioned in 1939 and the station\'s other buildings torn down. The proving ground relit it with solar power in May 2011.',
  'The granite tower alone, seen from the open bay. The keeper\'s house and the fog bell tower are gone. The island is strewn with live shells from army training (Lighthousefriends).',
  'A light the public may only see from a boat, on an island nobody may set foot on.',
  'The island is part of Aberdeen Proving Ground and closed to the public: the federal rule for the proving ground\'s waters (33 CFR 334.140) forbids touching any land, docking or grounding inside its boundary at any time. The restricted waters round the island are normally open to boats only from 5 p.m. to 7:30 a.m. Monday to Thursday, from 5 p.m. Friday to 7:30 a.m. Monday, and over national holidays, and the proving ground may close them for tests; patrol boats and buoys mark the line. Lighthousefriends says the light is best seen from the water.',
  [W('Pooles Island Light'),L('Lighthousefriends: Pooles Island Lighthouse','https://www.lighthousefriends.com/light.asp?ID=414'),L('33 CFR 334.140 (Aberdeen Proving Ground waters)','https://www.law.cornell.edu/cfr/text/33/334.140')],
  conf=None,th=None,thn=None,brick='no',bcol='none'),

N('contention-city-az','Contention City','Cochise County, Arizona','az','town','ruins',31.76889,-110.20194,'area','public','hike','','1879–1880s',
  'A silver-milling town laid out in 1879 on the east bank of the San Pedro River, where there was water to run stamp mills for the Tombstone mines: the Sunset (later Head Center) and Contention mills stood here, with the town surveyed between them. It was a stage stop and, from March 1882, a railroad depot, until the line reached Fairbank four miles south late that year. When the Tombstone mines flooded in 1886 and 1887 the mills shut and the town was abandoned.',
  'Scattered adobe walls, cellar holes, rows of fence posts and what is left of a small cemetery (Wikipedia). Not checked on the ground, and the walls were not made out on the aerial: the pin is the article\'s point for the town.',
  '',
  'In the San Pedro Riparian National Conservation Area, managed by the Bureau of Land Management. Day use throughout the area is free and needs no permit; overnight camping needs one (BLM). BLM\'s pages name no trail or trailhead for Contention; the nearest named one is the Presidio Santa Cruz de Terrenate trailhead on Kellar Ranch (In Balance Ranch) Road, about two kilometres south-west and across the river. Desert heat and no water: carry your own.',
  [W('Contention City, Arizona'),L('BLM: San Pedro Riparian National Conservation Area','https://www.blm.gov/visit/san-pedro'),L('BLM: Presidio Santa Cruz de Terrenate','https://www.blm.gov/visit/presidio-santa-cruz-de-terrenate')],
  conf='mixed',th=None,thn=None,brick='no',bcol='none'),

N('heinz-hall-pittsburgh','Heinz Hall (Loew\'s Penn Theatre)','Pittsburgh','paw','civic','standing',40.44259,-80.00179,'exact','open','walk','','1926–1927',
  'A 1920s movie palace at 600 Penn Avenue, built as Loew\'s Penn Theatre on the site of the old Hotel Anderson. Marcus Loew had Rapp & Rapp design it; work began on January 6, 1926 and it opened in 1927. It closed in 1964 and was to be torn down for a parking lot, but the Heinz family\'s endowment and others bought it, and it reopened in 1971 as Heinz Hall, home of the Pittsburgh Symphony Orchestra.',
  'A pale, ornate front on Penn Avenue and Sixth Street. Inside, the Grand Lobby has a 50-foot vaulted ceiling, great ornamental columns, a marble staircase and bronze and crystal chandeliers (Pittsburgh Symphony, Wikipedia). You see the inside by going to a performance.',
  'A movie palace saved from the parking-lot wreckers by a symphony.',
  'Owned and run by the Pittsburgh Symphony; the hall seats 2,676 and holds about 200 performances a year (Wikipedia). The inside is seen with a ticket to a concert or show; the symphony\'s own site has the calendar and the box office. '+ST,
  [W('Heinz Hall'),L('Pittsburgh Symphony: history of Heinz Hall','https://pittsburghsymphony.org/pso_home/web/about-landing/history-of-heinz-hall/')],
  conf=None,th=None,thn=None,brick='no',bcol='maybe',hours='?',
  arch='Rapp and Rapp',archw='Wikipedia and the Pittsburgh Symphony\'s history of the hall: Marcus Loew engaged Rapp & Rapp to design the theatre.'),

N('loeser-annex-25-elm-place-brooklyn','Frederick Loeser & Co. annex, 25 Elm Place','Brooklyn (Downtown)','nyc','civic','standing',40.68958,-73.98427,'exact','view','walk','','1899–1900',
  'What is left to see of Loeser\'s, once the second largest department store in Brooklyn after Abraham & Straus. The firm, begun on Fulton Street as a trimmings business in 1860, moved into a new five-storey store at 484 Fulton Street in 1887 and grew until it held most of the block between Livingston Street, Elm Place and Bond Street. This annex facing Elm Place was built in 1899–1900 to designs by Francis H. Kimball. The store closed in 1952.',
  'Tall arcades with classical pilasters and garlands in white glazed terra-cotta that looks like stone or marble, above ground floors changed in the 1960s and 1970s. The Fulton Street front of the store has been much altered and partly torn down. Below, in the Hoyt–Schermerhorn subway station, an "L" in the tilework is the mark of the store\'s old entrance (Untapped Cities, 2014).',
  '',
  'Shops and offices; look from Elm Place, between Fulton and Livingston Streets. Not a designated landmark when Brownstoner wrote it up in 2012. '+ST,
  [W('Frederick Loeser & Co.'),L('Brownstoner: Building of the Day, 25 Elm Place (2012)','https://www.brownstoner.com/architecture/building-of-the-day-25-elm-place/'),L('Untapped Cities: remnants of a lost department store (2014)','https://untappedcities.com/2014/05/02/daily-what-remnants-of-a-lost-department-store-in-brooklyn-hoyt-schermerhorn-subway-station/')],
  conf=None,th=None,thn=None,brick='?',
  arch='Francis H. Kimball',archw='Brownstoner, Building of the Day (2012): the store hired architect Francis H. Kimball to design the Elm Place annex.'),

N('maison-blanche-building-new-orleans','Maison Blanche Building (now the Ritz-Carlton)','New Orleans','la','civic','standing',29.95526,-90.07077,'exact','open','walk','','1908–1909',
  'The second home of Maison Blanche, the New Orleans department store founded in 1897 by Isidore Newman and remembered for its Christmas mascot Mr. Bingle. The first store on Canal Street was pulled down around 1908 and this building, designed by the Stone Brothers, went up in 1908–1909, planned to hold a hotel, a theatre and a shopping arcade as well. The store closed in 1982, reopened in 1984 and shut for good after Dillard\'s bought the chain. Work to turn the upper floors into a hotel began in 1997; with the Kress building next door it opened as the Ritz-Carlton in October 2000.',
  'The Canal Street front of glazed white terra-cotta from the Atlantic Terra Cotta Company, with oversized columns and rich classical detail (SAH Archipedia). Interior not checked.',
  '',
  'A working hotel at 921 Canal Street (Wikipedia, SAH Archipedia); its own page was not read, so the hours of its public rooms are not checked; the front is seen from Canal Street. '+ST,
  [W('Maison Blanche'),L('SAH Archipedia: Ritz-Carlton Hotel (Maison Blanche Building)','https://sah-archipedia.org/buildings/LA-02-OR84')],
  conf=None,th=None,thn=None,brick='?',hours='?',
  arch='Stone Brothers',archw='SAH Archipedia: Stone Brothers Architects (Samuel Stone Jr. with his brothers Guy and Grover).'),

N('fresno-republican-printery','Fresno Republican Printery (the Archive on Kern)','Fresno','ca','industry','standing',36.73386,-119.78720,'exact','open','walk','','1919',
  'The print shop of the Fresno Morning Republican, a paper published from 1876 to 1932, built in 1919 to designs by Edward Glass and Charles Butner for the paper\'s job-printing work. Behind a narrow office front lies an 80 by 140 foot shop under a saw-tooth skylight roof. Leon Camy ran the printing business here into the 1970s; in 1982 it became a private dining club, the Downtown Club. The Fresno County and City Historical Society bought it in October 2023 to house its archive.',
  'A symmetrical front of plastered brick on Kern Street with brick sills and headers, diamond-shaped tiles, a canopy eave of red Spanish tile and Roman lettering naming the building; inside, solid oak panelling, counters and a staircase to the mezzanine, the saw-tooth skylights, and the 1919 press that printed the Republican until 1932 (Historic Fresno, the Historical Society).',
  'The press that printed Fresno\'s paper is still in the building.',
  'Owned by the Fresno County and City Historical Society, which shows it by booked tour: the building, its galleries and the 1919 press, $8 a guest with a 50 per cent deposit; private tours for groups of ten or more by appointment. The Society gives the address as 2120 Kern Street; the Register and Wikipedia give 2130. '+ST,
  [W('Fresno Republican Printery Building'),L('Fresno Historical Society: the Archive on Kern','https://www.valleyhistory.org/visitaok'),L('Historic Fresno: Fresno Republican Printery','https://www.historicfresno.org/nrhp/republic.htm')],
  conf=None,th=None,thn=None,brick='?',hours='By booked tour only, $8 a guest; groups of ten or more by appointment',
  arch='Glass and Butner',archw='Wikipedia and Historic Fresno: designed by architects Edward Glass and Charles Butner (Glass and Butner).'),

N('montgomery-hall-msu-starkville','Montgomery Hall, Mississippi State University','Starkville, Mississippi','ms','inst','standing',33.453611,-88.791389,'exact','view','walk','','1902–1903',
  'The "Scientific Building" of the Mississippi Agricultural and Mechanical College, now Mississippi State University, built in 1902–1903 to designs by R. H. Hunt of Chattanooga, for $36,577.75 under contract to McGee & Humphreys of Jackson. It held the agriculture and science departments, and the library and museum in a rounded rear wing, and was renamed for the trustee W. B. Montgomery in 1903. Its inside was gutted and rebuilt in 1939; the university renovated it again and rededicated it in 2004, restoring the vaulted ceiling of the old library apse.',
  'A three-storey Beaux-Arts block of red brick with a pavilion of four stuccoed-brick Corinthian columns, a pediment with stone lions on its ends, carved stone panels of fruit and flowers, and a five-storey apse with a lantern at the back. The cornerstone names the building committee, the Masonic Grand Master and the architect and builders (Register form, 1975). Interior not checked; it holds university offices.',
  '',
  'University offices on the Mississippi State campus (MSU, 2004): look from the campus walks. Parking on campus is the university\'s; no visitor lot was looked for.',
  [L('National Register record 75001054','https://npgallery.nps.gov/AssetDetail/NRIS/75001054'),L('National Register form (1975)','https://npgallery.nps.gov/GetAsset/35475416-f8e3-48e4-b34f-86a71179922c'),L('MSU News: Montgomery Hall reopens (2004)','https://www.newsarchive.msstate.edu/newsroom/article/2004/09/montgomery-descendents-msu-officials-reopen-historic-hall')],
  conf=None,th=None,thn=None,brick='yes',bcol='red',
  arch='R. H. Hunt',builder='McGee & Humphreys',archw='The 1975 Register form: the trustees named R. H. Hunt of Chattanooga architect in April 1902 and accepted the bid of McGee and Humphreys of Jackson in June 1902 (spelled Humphries on the cornerstone).',
  stone='J. C. Hardy, President / Building Committee / W. B. Montgomery A. T Dent / T. L. Wainwright J. J Coman / Jas. T. Harrison / E. N. Thomas Grand Master / A. L. 5903 A. D. 1903 / R. H. Hunt Architect McGee & Humphries Builders',
  stonew='The 1975 Register form quotes the complete inscription of the cornerstone.'),

N('ualbany-downtown-campus','University at Albany Downtown Campus (State College for Teachers)','Albany','alb','inst','standing',42.66029,-73.77062,'site','view','walk','','1909–1929',
  'The campus built for the New York State College for Teachers after its old home on Willett Street burned. Work began in 1909 on the first three buildings, Draper, Husted and Hawley halls, on four and a half acres between Washington and Western Avenues; Richardson Hall, Page Hall and the Milne School followed in 1929. The college became the University at Albany, which moved most of its work to a new campus uptown; the downtown buildings house its schools of public affairs, criminal justice and social welfare.',
  'The halls round the campus between Washington and Western Avenues at 135 Western Avenue, with additions of the 1960s to Draper and Richardson. Interiors not checked.',
  '',
  'University buildings: look from Western and Washington Avenues and the campus walks. '+ST,
  [W('University at Albany')],
  conf=None,th=None,thn=None,brick='?'),
]

PIN_NOTES={
 'coffeetown-grist-mill':'Wikipedia\'s coordinate for the mill; looked at on the aerial.',
 'pooles-island-light':'Wikipedia\'s coordinate for the light, on the island; looked at on the aerial.',
 'contention-city-az':'Wikipedia\'s coordinate for the town site on the east bank of the San Pedro; area only, the ruins were not made out on the aerial.',
 'heinz-hall-pittsburgh':'Address lookup for 600 Penn Avenue (ArcGIS, point address); looked at on the aerial.',
 'loeser-annex-25-elm-place-brooklyn':'Address lookup for 25 Elm Place (ArcGIS, point address); looked at on the aerial.',
 'maison-blanche-building-new-orleans':'Address lookup for 921 Canal Street (ArcGIS, point address); looked at on the aerial.',
 'fresno-republican-printery':'Address lookup for 2130 Kern Street (ArcGIS, point address); looked at on the aerial.',
 'montgomery-hall-msu-starkville':'The National Register list\'s coordinate for the listing; looked at on the aerial.',
 'ualbany-downtown-campus':'Address lookup for 135 Western Avenue (ArcGIS, point address), the campus address; site precision for a campus of several halls.',
}
