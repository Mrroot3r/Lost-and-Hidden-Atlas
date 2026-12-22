# Historic mansions, District of Columbia: the rows of Wikipedia's list of historic mansions in the United States that the Atlas
# lacked, all in the Dupont Circle and Embassy Row blocks of Massachusetts Avenue. Read from Wikipedia, the National Register records
# and forms, SAH Archipedia, DC Historic Sites, and the pages of the Cosmos Club, the Society of the Cincinnati and the American
# Revolution Institute, and Cornucopia.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_wadc','label':'Historic mansions, District of Columbia','added':'2026-12-22 15:38'}

PLACES=[
N('townsend-house-cosmos-club-washington-dc','Townsend House (Cosmos Club)','Washington','dc','mansion','standing',38.91144,-77.04769,'exact','open','drive','','1873; rebuilt 1898–1901',
  'Curtis J. Hillyer\'s Second Empire house of 1873 was bought in 1898 by Mary Scott Townsend, heiress of William Lawrence Scott, and her husband Richard, who had Carrère and Hastings wrap it in a French palace with two new wings. The old house still gives the center block its shape. Franklin D. Roosevelt stayed here before his 1933 inauguration, and the Cosmos Club, founded in 1878, bought it in 1950 and moved in two years later.',
  look='Smooth Indiana limestone in the French manner: a rusticated base, five giant Corinthian pilasters across the middle and corner quoins on the wings, set back in a garden of nearly an acre. The club keeps the grand rooms, the Warne Ballroom among them.',
  hook='A French palace built around an 1870s house, and you can get in free six Saturdays a year.',
  accn='A private club at 2121 Massachusetts Avenue NW. The club\'s page offers free mansion tours by reservation only, ages 12 and up, with a dress code (no jeans, shorts or T-shirts); the form closes at noon on the Thursday before. Otherwise look from the sidewalk. Dupont Circle Metro is nearby.',
  links=[W('Townsend House (Washington, D.C.)'),['Cosmos Club: mansion tours','https://www.cosmosclub.org/activities/visiting-the-club/mansion-tours/'],['Cosmos Club: the club house','https://www.cosmosclub.org/the-club/about-the-club/the-club-house/'],['SAH Archipedia: Cosmos Club','https://sah-archipedia.org/buildings/DC-01-DU35'],NR('73002079','Cosmos Club')],
  brick='no', bcol='none', hours='Free tours by reservation, one Saturday morning every other month (January 9 to November 13 in 2027)',
  arch='Carrère and Hastings', archw='National Register record and SAH Archipedia: Carrère and Hastings, for the rebuilding of 1898 to 1901'),

N('walsh-mclean-house-washington-dc','Walsh-McLean House (Embassy of Indonesia)','Washington','dc','mansion','standing',38.91028,-77.04615,'exact','view','drive','','1901–1903',
  'Thomas F. Walsh, an Irish carpenter who struck gold at the Camp Bird Mine in Ouray, Colorado, spent $835,000 on this house, said to have been the most expensive in the city when it was finished in 1903. His daughter Evalyn lived here after he died in 1910, and it was then that her husband Ned McLean bought her the Hope Diamond. The house was sold to Indonesia in 1952 to cover her debts, and is its embassy. Sources differ on when it was built, giving 1901, 1902 and 1903.',
  look='The walls curve and swell round the corner in tan Roman brick with limestone bands, under a mansard of red tile shaped to the same curves. Double Ionic columns of variegated yellow marble frame the Massachusetts Avenue door, and a copper-clad conservatory with stained glass stands on the east side. Inside is a three-story galleried hall with an Art Nouveau stair.',
  hook='A gold miner\'s mansion that bends round the corner like a ship.',
  accn='The Embassy of Indonesia, 2020 Massachusetts Avenue NW, not open day to day. It has let the public in for embassy open days; ask the embassy. Look from the sidewalk.',
  links=[W('Walsh-McLean House'),['SAH Archipedia: Embassy of Indonesia','https://sah-archipedia.org/buildings/DC-01-DU30'],NR('73002091','Indonesian Embassy')],
  conf='mixed', brick='no', bcol='buff',
  arch='Henry Andersen', archw='SAH Archipedia: Danish-born architect Henry Andersen; the National Register record spells it Henry Anderson'),

N('anderson-house-washington-dc','Anderson House (Larz Anderson House)','Washington','dc','mansion','standing',38.91071,-77.04772,'exact','open','drive','','1902–1905',
  'Winter home of the diplomat Larz Anderson and the author Isabel Weld Perkins, built for entertaining and finished in the spring of 1905 at a cost of nearly $750,000. After he died in 1937 she gave the house and what was in it to the Society of the Cincinnati, of which he had been a member for more than 40 years, which has run it as a museum since 1939. It is a National Historic Landmark.',
  look='A forecourt closed by a screen wall with two round-arched gateways, a two-story semicircular portico of Corinthian columns, and tan limestone walls with few windows; the garden side has large ones. The tour takes in the first two floors, still furnished with the Andersons\' own collection: marble floors, carved wood walls, gilded papier-mache ceilings, painted illusions overhead and iron stairs.',
  hook='Fifty rooms, still full of the first owners\' things, and open for tours.',
  accn='Owned by the Society of the Cincinnati and home of the American Revolution Institute, 2118 Massachusetts Avenue NW. Guided tours only, starting at a quarter past each hour, the last at 3:15 p.m.; $12 for adults, children 12 and under free. No parking on site; Dupont Circle Metro (Q Street exit) is a block away. Closed December 24, 25 and 31 and January 1.',
  links=[W('Larz Anderson House'),['American Revolution Institute: hours and directions','https://www.americanrevolutioninstitute.org/hours-directions/'],['American Revolution Institute: tours','https://www.americanrevolutioninstitute.org/take-a-tour/'],['National Historic Landmark nomination','https://npgallery.nps.gov/GetAsset/548abe2d-6b5f-498c-bf0f-eb61942fac68'],['Society of the Cincinnati: the story of Anderson House','https://www.societyofthecincinnati.org/the-story-of-anderson-house/'],['SAH Archipedia: Anderson House','https://sah-archipedia.org/buildings/DC-01-DU34'],NR('71000993','Anderson, Larz, House')],
  brick='no', bcol='none', hours='Tuesday to Saturday 10 a.m. to 4 p.m., Sunday noon to 4 p.m.; closed Tuesdays too from January 1 to March 15',
  arch='Little and Browne', builder='Connery and Wentworth', archw='National Historic Landmark nomination: Arthur Little and Herbert W. C. Browne, architects; Connery and Wentworth, builder'),

N('everett-house-turkish-residence-washington-dc','Edward Hamlin Everett House (Turkish Ambassador\'s Residence)','Washington','dc','mansion','standing',38.91153,-77.05098,'exact','view','drive','','1910–1915',
  'Winter house of Edward Hamlin Everett, a bottling millionaire, designed by George Oakley Totten Jr., who had worked in Turkey as architect to Sultan Abdul Hamid II. After Everett\'s death his widow offered the house to the Turkish government; the ambassador moved in during 1934, and it has been Turkish ever since. A restoration in the 2000s cost $20 million.',
  look='A broad curved front with a giant Corinthian colonnade facing Sheridan Circle, with shallow carved panels and friezes in the French Renaissance manner. Inside, not open, the rooms jump from Baroque to Ottoman to Renaissance to Art Nouveau.',
  hook='A bottling millionaire\'s palace, by an architect who had worked for the Sultan.',
  accn='The residence of the Ambassador of Turkey, 1606 23rd Street NW at Sheridan Circle; private, not open. Look from the sidewalk and the circle.',
  links=[W('Edward Hamlin Everett House'),['SAH Archipedia: Embassy of Turkey','https://sah-archipedia.org/buildings/DC-01-SK15'],['Cornucopia: the Everett House','https://www.cornucopia.net/guide/listings/sights/the-everett-house/']],
  brick='?',
  arch='George Oakley Totten Jr.', archw='SAH Archipedia and Wikipedia: designed by George Oakley Totten Jr.'),

N('patterson-mansion-dupont-circle-washington-dc','Patterson Mansion (Washington Club)','Washington','dc','mansion','standing',38.90992,-77.04247,'exact','view','drive','','1901–1903',
  'Built for Robert Wilson Patterson, editor of the Chicago Tribune, and his wife Elinor Medill Patterson, to designs by Stanford White of McKim, Mead and White. Paint cans in the attic caught fire in November 1902, days before their son\'s wedding, and the damage had to be made good before it was finished in January 1903. It went to the Red Cross in 1948, was the Washington Club, a women\'s club, from 1951, and was turned into small furnished apartments with a new wing behind in 2017.',
  look='White marble over the whole front, bent to fit the angle of the circle, with panels of colored marble between the windows, swags of fruit and small carved masks, and a loggia over the door. One of only two of the old mansions left on Dupont Circle itself; the other is the Wadsworth House, now the Sulgrave Club.',
  hook='Stanford White\'s white marble palace, one of the last two on the circle.',
  accn='Private apartments and short stays at 15 Dupont Circle NW; not open to visitors otherwise. Look from the sidewalk or the park in the middle of the circle. Dupont Circle Metro is close by.',
  links=[W('Patterson Mansion'),['DC Historic Sites: Patterson House','https://historicsites.dcpreservation.org/items/show/465']],
  brick='no', bcol='none',
  arch='McKim, Mead and White', archw='DC Historic Sites: designed by Stanford White of McKim, Mead and White'),

N('blaine-mansion-washington-dc','James G. Blaine Mansion','Washington','dc','mansion','standing',38.90996,-77.04520,'exact','view','drive','','1881–1882',
  'Built for James G. Blaine, Speaker of the House, senator, twice Secretary of State and the man who lost the presidency to Grover Cleveland in 1884. He moved in that December but soon leased it to Levi Leiter for $10,000 a year, noted then as the dearest house rent in the city; a fire on New Year\'s Day 1891 burned most of the top floor. George Westinghouse bought it in 1901. Later it was apartments, a New Deal office and wartime offices for Mayor La Guardia, and the Asia Society bought it in 2026.',
  look='A large red brick house mixing Queen Anne and Second Empire with chateau details, older than the pale stone palaces round it. Much of the original trim, inside and out, has been changed or taken away; a narrow six-story apartment building was put up beside it about 2010.',
  hook='A red brick mansion that a man who nearly became president built, then rented out.',
  accn='Private offices and a home at 2000 Massachusetts Avenue NW; not open to visitors. Look from the sidewalks of Massachusetts Avenue, 20th Street and P Street.',
  links=[W('James G. Blaine Mansion')],
  brick='yes', bcol='red',
  arch='John Fraser', archw='Wikipedia: Blaine chose John Fraser to design his home'),
]

PIN_NOTES={
'townsend-house-cosmos-club-washington-dc':'OpenStreetMap\'s Cosmos Club at 2121 Massachusetts Avenue; on the aerial it falls on that building.',
'walsh-mclean-house-washington-dc':'OpenStreetMap\'s Embassy of Indonesia at 2020 Massachusetts Avenue; on the aerial it falls on the corner house.',
'anderson-house-washington-dc':'OpenStreetMap\'s Anderson House museum at 2118 Massachusetts Avenue; on the aerial it falls on the green-roofed house.',
'everett-house-turkish-residence-washington-dc':'OpenStreetMap\'s residence of the ambassador at 1606 23rd Street; on the aerial it falls on the large house south of Sheridan Circle.',
'patterson-mansion-dupont-circle-washington-dc':'OpenStreetMap\'s Washington Club at 15 Dupont Circle; on the aerial it falls on the old house in front of the new wing.',
'blaine-mansion-washington-dc':'OpenStreetMap\'s address points for 2000 Massachusetts Avenue and Wikipedia\'s coordinate agree; on the aerial it falls on the building between Massachusetts Avenue and P Street.',
}
