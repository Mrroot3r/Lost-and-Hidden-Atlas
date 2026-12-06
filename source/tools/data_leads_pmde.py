# December 6, 2026: leads from the queue (tools/leadq.py) that stood up as places: the Orient Insurance Company
# building in Hartford (Elm Street Historic District form), the old CN railway station at Clarenville,
# Newfoundland (now the Clarenville Heritage Museum), Kirkhill Cemetery with the foundation of the old kirk at
# Sussex, New Brunswick, and the French Market in New Orleans.
from data_b import N
from data_ma import W
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
BATCH={'key':'leads_pmde','label':'Leads: Hartford, Clarenville, Sussex and New Orleans','added':'2026-12-06 05:05'}
PLACES=[
N('orient-insurance-building-hartford','Orient Insurance Company Building','Hartford','cthv','civic','standing',41.76339,-72.68059,'exact','view','drive','','1905',
  "An insurance company's office on Trinity Street, beside the Bushnell and near the State Capitol, designed in the Beaux-Arts manner by the Hartford architects Davis and Brooks in 1905. It first had a large dome, which is gone. The office block behind was enlarged in 1923. The Register form of 1984 called it the State Treasury, and it is still used as state offices.",
  look="A white marble front of three bays with rusticated corner quoins, paired two-storey Ionic columns carrying a pediment over the door, carved festoons and a broken pediment with a cartouche above it, and a balustrade along the cornice. The plain three-storey grey-brick office part stands behind. The form says the inside was completely modernised.",
  accn="State offices at 20-22 Trinity Street, in the Elm Street Historic District: seen from the street. Whether the public may go in was not checked.",
  links=[['Elm Street Historic District, National Register form (1984)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84001003_text'],
         ['Historic Buildings of Connecticut: Orient Insurance Company Building','https://historicbuildingsct.com/?p=180']],
  brick='no',arch='Davis and Brooks',archw='Elm Street Historic District Register form: "Davis & Brooks, Hartford, architects, 1905"',hours=''),
N('clarenville-railway-station-nl','Clarenville Railway Station (Clarenville Heritage Museum)','Clarenville','nl','rail','standing',48.17247,-53.96322,'exact','open','drive','','1942–1988',
  "The railway reached Clarenville in 1891, and it became the first of five railway service centres in Newfoundland, with a roundhouse and service buildings. This single-storey wooden station with a hip roof, wide eaves and a verandah was built in 1942 and held the customs and telegraph offices; it is one of the few railway buildings left in the town. The last train ran on September 30, 1988. The station is a Municipal Heritage Building and now holds the Clarenville Heritage Museum, run by the Clarenville Heritage Society.",
  look="The wooden station with its hip roof and verandah. The museum keeps things from the railway, shipbuilding, logging and the transatlantic telephone cable that was landed at Clarenville in 1955. The building also houses the Shriners and a Masonic lodge.",
  accn="7 Stanley's Crescent, off Marine Drive. The Town of Clarenville says the volunteer museum is typically open Wednesday to Sunday from late June to September; check before going.",
  hours='Late June to September: typically Wednesday to Sunday (times not given)',
  links=[HP('Clarenville Railway Station',7280),['Town of Clarenville: Clarenville Heritage Museum','https://clarenville.ca/75th/museum/'],
         ['Town of Clarenville: historic sites','https://clarenville.ca/discover-clarenville/historic-sites/']],
  brick='no',bcol='none'),
N('kirkhill-cemetery-sussex-nb','Kirkhill Cemetery and the Old Kirk foundation','Sussex','nb','burial','traces',45.72711,-65.51819,'site','view','walk','','1853',
  "The oldest established cemetery in Sussex, on a hillside above the west side of the town. Land was deeded to the Sussex Presbyterian Church, which built a kirk halfway up the hill in 1853 with a graveyard round it. When the graveyard filled in the 1880s adjoining land was bought to enlarge it; in 1893 the kirk was moved to Pitt Street, nearer the townspeople, and the cemetery grew again in the 1940s. The foundation of the old kirk remains.",
  look="Gravestones on the hill, the earliest for William J. McAuley, born in Aberdeen in 1790 and died in 1853; the potter Kjeld Deichmann (1900–1963) is buried here, and his stone quotes the verse about the potter and the clay. Look for the foundation of the Old Kirk part way up.",
  accn="On Duke Street, Sussex. Who owns the cemetery and its visiting rules were not checked: see it from Duke Street, and treat it as a burial ground.",
  links=[HP('Kirkhill Cemetery',8704)],brick='?'),
N('french-market-new-orleans','French Market','New Orleans','la','civic','standing',29.95900,-90.06030,'site','open','walk','','1813',
  "A market and a row of market buildings running six blocks along the river side of the French Quarter. The ground has been a market since 1791, the oldest such market in the United States, and before that a Native American trading place; it began where Café du Monde stands now. The oldest buildings standing date from about 1813, and the Works Progress Administration renovated the market heavily in the 1930s. Many of the open, roofed stall arcades have since been walled in as shops and restaurants.",
  look="The long colonnaded market sheds between Decatur and North Peters streets, with the flea market and farmers market at the downriver end, near the Old U.S. Mint. The New Orleans Jazz National Historical Park visitor center is in the French Market. Which of the buildings are the 1813 ones was not checked.",
  accn="Run by the French Market Corporation. Its page gives the hours below and lists paid parking lots run by Premium Parking (among them 2150 and 2135 Decatur Street); shops and eateries keep their own hours. The same page also says the flea market runs from about 9 a.m. to 6 p.m.",
  hours='Daily, holidays included: flea market 10 a.m. to 4 p.m., farmers market 10 a.m. to 6 p.m.',
  links=[W('French Market'),['French Market Corporation: public markets','https://www.frenchmarket.org/?p=19'],
         ['French Market Corporation: location and hours','https://www.frenchmarket.org/?p=21']],
  conf='mixed',brick='?'),
]
PIN_NOTES={
 'orient-insurance-building-hartford':'Address point for 20 Trinity Street from the ArcGIS geocoder.',
 'clarenville-railway-station-nl':'The Canadian Register of Historic Places position for the station; the geocoder puts 7 Stanley\'s Crescent 30 m away.',
 'kirkhill-cemetery-sussex-nb':'The Canadian Register position, moved about 20 m west onto the cemetery seen on the aerial; the Old Kirk foundation itself was not picked out.',
 'french-market-new-orleans':'Wikipedia coordinate, on the French Market buildings on North Peters Street; the market runs six blocks, so the pin marks the site.',
}
