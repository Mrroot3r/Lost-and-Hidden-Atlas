# December 8, 2026: places finished from the leads queue (tools/leadq.py, sixteen leads handed out to a scheduled session).
# Every fact below comes from a page opened when this was written: Wikipedia read as raw text, National Register records and
# forms (npgallery), HMdb marker pages and their photographs, and the managing bodies' own pages where they opened.
# Leads that came from videos were tips only: the narrator's words are not used.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def HM(n,t): return ['HMdb marker: '+t,'https://www.hmdb.org/m.asp?m='+str(n)]

BATCH={'key':'leads_brrk','label':'Leads finished: Saginaw, Seattle, Portland (Maine), Beaver Meadow, Custer State Park, Jackson','added':'2026-12-08 20:53'}

PLACES=[
N('first-presbyterian-church-saginaw','First Presbyterian Church, Saginaw','Saginaw','mi','worship','standing',43.41860,-83.96668,'exact','view','walk','','1883–1885',
  'The Reverend Hiram L. Miller and twelve others founded the church on March 1, 1838, the first congregation in the Saginaw Valley; they met at first in a carpenter\'s shop. In 1852 they put up a white clapboard church on this lot, the first lasting church building in the valley. The cornerstone of the present church, designed by the local architect Fred W. Hollister, was laid on November 10, 1883, and it was dedicated on November 22, 1885 (the state marker of 2012). It has been added to and restored since.',
  'The church at South Harrison and Court Streets, with the state marker. A 750-pound bell given to the first church by townspeople hangs in this one (the marker). The Tiffany census lists two memorial windows signed by Tiffany Studios, the Wells window, "Peace", and the Stone window, "Charity", as still in place. A photograph on Wikimedia Commons shows walls of buff stone with a tall spire on the corner tower. Whether the church opens outside services was not checked.',
  'The first church in the Saginaw Valley, and two Tiffany windows.',
  'A working church. Look from South Harrison Street; service times were not read. Street parking.',
  [HM(168097,'First Presbyterian Church (Michigan Historical Commission, 2012)'),
   L('Tiffany Census: First Presbyterian Church, Saginaw','https://cambridge2000.com/tiffany/html/site/23.10.2.html')],
  brick='no',hours='?',arch='Fred W. Hollister',archw='The state marker of 2012 (HMdb 168097): "designed by local architect Fred W. Hollister"; the Tiffany census gives the same name.'),

N('plymouth-pillars-park-seattle','Plymouth Pillars Park: the columns of Plymouth Church','Seattle','wa','curio','standing',47.6136,-122.3294,'site','public','walk','','1911–1912',
  'Four columns from the portico of the third home of Plymouth Congregational Church, a Georgian Revival church at Sixth Avenue and University Street designed by John Graham Sr.; its cornerstone was laid on July 30, 1911 and it was finished on May 12, 1912 (the Pacific Coast Architecture Database). The 1965 earthquake damaged the church and it was pulled down in 1966; the columns were sold to the collector John Hauberg, who gave them to the city. They were set up here in April 1967 and the small park was dedicated on October 24, 1967 (Wikipedia).',
  'The four columns standing on their own in a narrow park at Pike Street and Boren Avenue, on the edge of Capitol Hill above Interstate 5. The park has an off-leash dog area, benches and a footpath (the city\'s park page). Nothing else of the church survives; the congregation\'s present church on the old site is a later building.',
  'A demolished church\'s front door columns, standing alone above the freeway.',
  'A Seattle city park at 1050 Pike Street, open to all. Street parking only; no lot was looked for.',
  [W('Plymouth Pillars Park'),W('Plymouth Church Seattle'),
   L('Seattle Parks: Plymouth Pillars Park','https://www.seattle.gov/parks/allparks/plymouth-pillars-park'),
   L('Pacific Coast Architecture Database: Plymouth Congregational Church #3','https://pcad.lib.washington.edu/building/5373/')],
  brick='?',arch='John Graham Sr.',archw='The Pacific Coast Architecture Database: the church was designed by John Graham Sr. (the firm John Graham and Company).'),

N('baxter-library-building-portland','Baxter Library Building (Baxter Building)','Portland','mes','civic','standing',43.65385,-70.26429,'exact','view','walk','','1887–1889',
  'The gift of James Phinney Baxter to the city, designed by Francis H. Fassett in the Romanesque Revival manner. The cornerstone was laid on September 9, 1887 and the building was dedicated on February 21, 1889 for the Portland Public Library and the Maine Historical Society (Maine Memory Network); Wikipedia gives it as completed in 1888. John Calvin Stevens altered it in 1928. The library left in 1978 or 1979 (the sources differ), the Maine College of Art used it from the early 1980s to 2010, and it was then made into offices.',
  'The building at 619 Congress Street, in the Congress Street Historic District. Greater Portland Landmarks says the 2010 rehabilitation kept the many-coloured exterior and, inside, the marble floors, barrel-vaulted ceilings, wood panelling and the old card-catalogue cases and shelving. It is now offices: the interior is not open to visitors.',
  'Portland\'s old public library, polychrome Romanesque on Congress Street.',
  'Private offices. Look from Congress Street. Street parking downtown.',
  [W('Baxter Building (Portland, Maine)'),
   L('Greater Portland Landmarks: Baxter Library Building','https://portlandlandmarks.org/baxter-library'),
   L('Maine Memory Network: Baxter Building, Portland, ca. 1889','https://mainememory.net/record/25038')],
  conf='mixed',brick='?',hours='?',arch='Francis H. Fassett',archw='Wikipedia and Greater Portland Landmarks: designed by Francis H. Fassett; altered in 1928 by John Calvin Stevens (Wikipedia).'),

N('beaver-meadow-hotel-otselic','Beaver Meadow Hotel (former)','Beaver Meadow','cny','hotel','standing',42.65978,-75.68023,'site','view','drive','hotels','c. 1872–1916',
  'A country hotel built about 1872 at the crossroads of Beaver Meadow, in the hills of northern Chenango County. It gave overnight guests a place to stop until it closed in 1916 (the Pomeroy Foundation marker of 2017).',
  'A two-storey sided frame building with a long front porch and a red brick chimney, with the blue and yellow marker on the lawn (the marker\'s photographs of 2019 and 2023). It is lived in.',
  '',
  'A private home. Look from County Road 16 at Cole Hill Road, where the marker stands; do not go onto the lawn or porch. Roadside only; no parking was looked for.',
  [HM(132756,'Former Hotel (Pomeroy Foundation, 2017)')],
  brick='some',bcol='red'),

N('state-game-lodge-custer','State Game Lodge (Coolidge\'s Summer White House)','Custer State Park','sd','hotel','standing',43.76436,-103.38100,'site','open','drive','hotels','1922',
  'The first game lodge in the new Custer State Park was finished in August 1921 and burned two months later; the present lodge, designed by Phelps Wyman of Minneapolis with Monroe Nystrom as stone mason, went into use in June 1922 (the National Register form; the CCC Museum of South Dakota). President Calvin Coolidge made it his Summer White House from June 15 to September 9, 1927; while here he dedicated the start of work on Mount Rushmore and gave out his "I do not choose to run" statement. President Eisenhower visited in 1953 (the resort\'s page). It is still the park\'s main hotel.',
  'A long rustic lodge in the Western Stick style over a high stone basement, on a hillside above a meadow (the Register form); the motel and kitchen wings are later. Upstairs over the restaurant are the original lodge rooms, among them the Coolidge Room and the Eisenhower Room, and the gift shop is in the old lodge (the resort\'s page).',
  'Where Coolidge said he did not choose to run.',
  'A working hotel and restaurant run for the state park by its concessionaire, on US 16A in Custer State Park; the restaurant and gift shop are open to visitors. Opening hours and seasons were not given on the page read; the park\'s entry rules and fees were not checked. Parking at the lodge.',
  [NR('83003007','Custer State Game Lodge'),
   L('National Register nomination form (text)','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003007.pdf'),
   L('Custer State Park Resorts: State Game Lodge','https://custerresorts.com/plan-your-trip/state-game-lodge'),
   L('CCC Museum of South Dakota: Custer State Park architecture','https://southdakotaccc.org/custer-state-park/architecture.php')],
  brick='?',hours='?',arch='Phelps Wyman',builder='Monroe Nystrom',archw='The National Register record and form: designed by Phelps Wyman of Minneapolis; Monroe Nystrom of Minnesota was the stone mason.'),

N('maxwell-farm-jackson','Maxwell Farm (O\'Donnell-Hill Farm)','Jackson','wash','landmark','standing',43.10668,-73.39926,'site','view','drive','','c. 1790–1920',
  'A farm in the town of Jackson listed on the National Register in 2012. Its main barn dates from about 1790 and later, the house and corn crib from about 1815; the house was enlarged in the Greek Revival manner about 1850, when a second barn and an east barn were also built, and a milk house and garage followed about 1920 (Wikipedia, from the Register listing).',
  'A two-storey, five-bay timber-frame farmhouse with a rear ell, the main barn of about 1790, a corn crib, two more barns, a milk house, and a well with a hand pump. How much of the barns can be seen from County Route 61 was not checked on the ground.',
  'A barn of about 1790 on a working farm.',
  'Private farm. Look from County Route 61 only; do not go into the farmyard. No parking was looked for.',
  [W('Maxwell Farm'),NR('12000368','Maxwell Farm')],
  brick='?'),
]

PIN_NOTES={
  'first-presbyterian-church-saginaw':'Address point for 121 South Harrison Street, Saginaw; the Tiffany census and the marker page give the same corner.',
  'plymouth-pillars-park-seattle':'Wikipedia\'s coordinate for the park, at Pike Street and Boren Avenue.',
  'baxter-library-building-portland':'Address point for 619 Congress Street, Portland.',
  'beaver-meadow-hotel-otselic':'The marker\'s position on HMdb (County Road 16 at Cole Hill Road); the house stands just behind it.',
  'state-game-lodge-custer':'Wikipedia\'s Register-list coordinate fell on the drive about 80 m south; moved onto the large lodge building with wings seen on the satellite picture, above the meadow the Register form describes. Which roof is the 1922 lodge and which the later wings was not told apart.',
  'maxwell-farm-jackson':'Address point for 311 County Route 61, the address in the National Register record; Wikipedia\'s coordinate lies about 380 m west.',
}
