# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the J. W. Parmley House in Ipswich, South Dakota; Locks 6 and 7 of the Illinois and Michigan Canal at
# Channahon; the Merchants Bank at 1 West Hastings Street, Vancouver; Cunningham Hall (the 1909 fair's Women's Building)
# at the University of Washington; Battery 204 at Odiorne Point, New Hampshire; the Weckerling Brewery (the National
# WWII Museum's Louisiana Memorial Pavilion) in New Orleans; and Ernestine Schumann-Heink's house at Grossmont, La Mesa.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_pqvw','label':'Leads settled: the Parmley House, the Channahon locks, a Vancouver bank, the 1909 Women\'s Building, Battery 204, the Weckerling Brewery and Schumann-Heink\'s chalet','added':'2026-12-12 16:55'}
PLACES=[
N('parmley-house-ipswich','J. W. Parmley House','Ipswich','sd','landmark','standing',45.44734,-99.02930,'area','open','walk','','1920',
  "A one-and-a-half-storey bungalow of brick and granite, built in 1920 for J. W. Parmley, the land developer whose office still stands on Main Street, to designs the National Register credits to C. J. Madison. It was listed on the Register in 1980 as a Bungalow/Craftsman house. It is now the J. W. Parmley Museum, which keeps many of the Parmleys' belongings and other things from Ipswich's history.",
  "The brick and granite bungalow at Fourth Street and Fourth Avenue. Inside, the Parmley family's things and local history displays (the Edmunds County Tribune); the rooms themselves were not described in any source read.",
  '',
  "Run by the volunteer J. W. Parmley Museum organisation. It opens on set days rather than daily: the Edmunds County Tribune reported Sunday afternoons, 2 to 4:30 p.m., in the summer of 2021, and an afternoon opening during Trail Days in June 2024, when the group was seeking volunteers for its open-house tours. No current schedule from the museum itself was found. Street parking.",
  [W('J.W. Parmley House'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/80003720'),
   L('Edmunds County Tribune (June 16, 2021): Parmley House open','https://ipswichtribune.com/story/2021/06/16/news/parmley-house-open/2046.html'),
   L('Edmunds County Tribune (June 12, 2024): Museum seeks volunteers','https://ipswichtribune.com/story/2024/06/12/news/museum-seeks-volunteers/4268.html')],
  hours='?',brick='?',arch='C. J. Madison',archw='National Register record (Park Service), architect field: "Madison, C.J."'),

N('channahon-locks-6-7','Illinois and Michigan Canal Locks 6 and 7 and the locktender\'s house','Channahon','il','canal','standing',41.42335,-88.22895,'site','public','walk','canal','1848–1933',
  "Where the Illinois and Michigan Canal, opened in 1848, crossed the DuPage River at Channahon, a lock on each side of the river kept the canal's water level: Lock 6 on the north side and Lock 7 on the south, the last lock before the canal runs west to the Aux Sable Aqueduct. A dam between them held back the DuPage and fed it into the canal. Most of the canal's locks followed one plan, with a lift of about 10 feet and wooden gates swung on long balance beams. The canal closed in 1933, and the Civilian Conservation Corps restored both locks and the locktender's house at Lock 6, which now stand in Channahon State Park.",
  "The two stone lock chambers, about 250 m apart across the DuPage, and the original locktender's house beside Lock 6. The canal towpath is the I&M Canal State Trail. Inside of the house not checked.",
  '',
  "Channahon State Park, Illinois Department of Natural Resources. From U.S. 6 go into Channahon to Canal Street, left on Canal and right on Story Street into the park; if that lot is full, the Jessup Street lot is one block further on Canal Street (the department's park page). Park hours were not given on the pages read.",
  [W('Channahon State Park'),L('Illinois DNR: Channahon State Park','https://dnr.illinois.gov/parks/about/park.channahon.html'),
   L('Shaw Local (2019): Then & Now, Illinois and Michigan Canal Lock No. 7','https://www.shawlocal.com/2019/03/25/then-now-illinois-and-michigan-canal-lock-no-7-channahon/arw3tw3')],
  th=[41.42338,-88.22791],thn='Channahon State Park lot, Story Street',brick='?'),

N('merchants-bank-vancouver','Merchants Bank (1 West Hastings Street)','Vancouver','bc','civic','standing',49.28174,-123.10476,'site','view','walk','','1912–1913',
  "The Montreal-based Merchants Bank of Canada opened its Vancouver office on Carrall Street in 1906 and moved into this new branch at the corner of West Hastings and Carrall in 1913. Somervell and Putnam designed it as a three-storey Beaux-Arts temple bank of stone, on a steel frame strong enough for four to seven more floors that were never added, because business kept moving west along Hastings. The sandstone was carved on site. It later served the Bank of Montreal, and it is on the Canadian Register of Historic Places.",
  "A granite base, carved sandstone with classical carving in the frieze, the pilaster capitals and over the corner entry, carved metal spandrels and cast-iron window frames. The Canadian Register says the interior has been renovated beyond recognition and an addition built on behind. It faces the small park at Carrall and Hastings, made when the streetcar tracks were taken out in the 1930s.",
  '',
  "A commercial building on the north side of West Hastings Street at Carrall, one block from Gastown; seen from the street.",
  [L('Canada\'s Historic Places: Merchants Bank','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1518'),
   L('Vancouver Heritage Foundation: Heritage Site Finder, Merchants Bank','https://www.heritagesitefinder.ca/location/1-w-hastings-st-vancouver-bc')],
  brick='?',arch='Somervell and Putnam',archw='Canada\'s Historic Places: "Designed by the established architectural firm of Somervell and Putnam"'),

N('cunningham-hall-uw-seattle','Cunningham Hall (Women\'s Building of the 1909 fair)','Seattle','wa','inst','standing',47.65718,-122.31091,'exact','view','walk','','1908–1909',
  "Built in 1908 and 1909 as the Washington State Women's Building of the Alaska-Yukon-Pacific Exposition, held on the University of Washington campus in 1909, where it showed women's art and gave visiting women a place to rest. Saunders and Lawton designed it, with the fair's Forestry Building. After a remodel it was named for the photographer Imogen Cunningham, who graduated from the university in 1907, and it houses the university's Women's Center. In 2009 movers carried it across Stevens Way to its present site east of the Henry Art Gallery, to make room for a new engineering building. A 2008 report names Architecture Hall (the fair's Fine Arts Building) as the only other fair building left; a later architecture database calls Cunningham Hall the last one standing in 2020.",
  "A two-storey wood-frame building with a hipped roof, once tiled and now shingled, and a covered entry porch with an arched opening between wide piers. Interior not checked.",
  '',
  "On the University of Washington campus at 4101 George Washington Lane NE, just east of the Henry Art Gallery; seen from the campus walks. Paid parking in the university's garages.",
  [L('University of Washington Women\'s Center: about us','https://washington.edu/womenscenter/about-us'),
   L('BOLA Architecture + Planning (2008): Cunningham Hall historic resources addendum','https://facilities.uw.edu/files/media/cunningham-hra.pdf'),
   L('Pacific Coast Architecture Database: Women\'s Building, A-Y-P Exposition','https://pcad.lib.washington.edu/building/8722')],
  conf='mixed',brick='no',arch='Saunders and Lawton',archw='BOLA report (2008): "Saunders and Lawton designed a number of buildings for the AYP, including the Washington State Women\'s Building (now Cunningham Hall)"'),

N('battery-204-odiorne','Battery 204, Odiorne Point','Rye','nhl','fort','ruins',43.04476,-70.71487,'site','public','walk','forts','1940s',
  "A Second World War gun battery of Fort Dearborn, the fort built on Odiorne Point from 1942 and given up in 1947. It was the companion to Battery Seaman, which held the fort's two 16-inch guns: Battery 204 had two 6-inch guns in shielded mounts, with a large bunker between them for magazines and fire control.",
  "The concrete battery and its bunker near the Seacoast Science Center, where several 16-inch shells are on display. Battery Seaman and the fort's other remains are elsewhere in the park.",
  '',
  "Odiorne Point State Park, New Hampshire State Parks, on Route 1A in Rye. The state's page says the park is always open for recreation unless closed by posting; off season it is unstaffed and gates may be closed. A park fee is charged in season, and reservations are suggested on busy days. The Seacoast Science Center charges its own admission.",
  [W('Odiorne Point State Park'),L('New Hampshire State Parks: Odiorne Point State Park','https://www.nhstateparks.org/visit/state-parks/odiorne-point-state-park')],
  th=[43.04495,-70.71568],thn='Odiorne Point State Park lot by the Seacoast Science Center',brick='?',
  apart='fort-dearborn-odiorne: Battery Seaman, the 16-inch battery, is a separate work of the same fort, pinned about 800 m to the north-west'),

N('weckerling-brewery-new-orleans','Weckerling Brewery (Louisiana Memorial Pavilion, National WWII Museum)','New Orleans','la','industry','standing',29.94296,-90.07012,'site','open','walk','','1888',
  "The Weckerling Brewery building of 1888, designed by William Fitzner, in the Warehouse District. The National D-Day Museum opened in it, one floor of exhibits in the renovated brewery behind a new entrance. The museum, now the National WWII Museum, has grown around it into a campus of new pavilions, and the old brewery is its Louisiana Memorial Pavilion.",
  "The old brewery is the museum's first building, the Louisiana Memorial Pavilion, which has aircraft hung inside, a Higgins boat and the exhibits on the amphibious landings and the home front; its third floor has an observation deck. Original brewery fabric inside not checked.",
  '',
  "The National WWII Museum, 945 Magazine Street, with admission. The museum's own visiting page could not be opened when this was written, so hours were not checked.",
  [W('The National WWII Museum'),L('64 Parishes: National World War II Museum','https://64parishes.org/entry/national-world-war-ii-museum')],
  hours='?',brick='?',arch='William Fitzner',archw='Wikipedia, The National WWII Museum: "The brewery was designed by William Fitzner"'),

N('schumann-heink-house-la-mesa','Ernestine Schumann-Heink House (Casa Ernestina)','La Mesa','ca','landmark','standing',32.77620,-116.98417,'site','view','drive','','1916',
  "A Swiss Chalet house on Grossmont, the hill where Fletcher and Gross, the latter a theatrical agent, hoped for an artists' colony and drew well-known musicians as residents; built for the opera contralto Ernestine Schumann-Heink. San Diego County's historic sites office says William Henry Wheeler designed and built it in 1916, and calls it the Schumann-Heink and Hubert Guy Residence. In 1912 she had written of her hopes for her future home there, Casa Ernestina; it was not her only house.",
  "The large chalet-style house at 9951 El Granito Avenue. A San Diego Jewish World article (2015) says it still stands. Interior private.",
  '',
  "A private house in a residential neighbourhood of La Mesa: look from the street only, and do not go onto the property.",
  [L('San Diego County: Schumann-Heink and Hubert Guy Residence','https://www.sandiegocounty.gov/content/dam/sdc/pds/hsb/Schumann_Heink.pdf'),
   L('San Diego Jewish World: An opera star\'s abode','https://www.sdjewishworld.com/?p=62110')],
  brick='?',arch='William Henry Wheeler',archw='San Diego County historic sites sheet: "designed and constructed in 1916 by William Henry Wheeler"'),
]
PIN_NOTES={
 'parmley-house-ipswich':'Address lookup of the corner of Fourth Street and Fourth Avenue, the address the National Register gives; which corner the house stands on was not settled, so the pin marks the area.',
 'channahon-locks-6-7':'Lock 6 as mapped in OpenStreetMap, on the north side of the DuPage River; Lock 7 is about 250 m south across the river. The parking point is the Story Street lot.',
 'merchants-bank-vancouver':'Address lookup of 1 West Hastings Street, at the corner of Carrall Street.',
 'cunningham-hall-uw-seattle':'The building as mapped in OpenStreetMap at 4101 George Washington Lane NE, matching the address lookup; this is its site since the 2009 move.',
 'battery-204-odiorne':'Battery 204 as mapped in OpenStreetMap (a bunker) in Odiorne Point State Park. The parking point is the lot by the Seacoast Science Center.',
 'weckerling-brewery-new-orleans':'Address lookup of 945 Magazine Street, the museum\'s address; the old brewery is one of several buildings on the block.',
 'schumann-heink-house-la-mesa':'Address lookup of 9951 El Granito Avenue, the address San Diego Jewish World gives.',
}
