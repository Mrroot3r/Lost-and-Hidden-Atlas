# December 2, 2026: a fifth scatter of places across British Columbia, claimed with tools/choose.py --thinnest (bc had
# 103 places, nearly all in Victoria, Vancouver and the West Kootenay). Nine places in the interior and on the islands:
# the courthouses of Nelson, Revelstoke, Kamloops and Fernie, the CPR station at Nelson, the Pandosy Mission at Kelowna,
# the Last Spike site at Craigellachie, the Chinese cemetery at Cumberland and the heritage farm
# in Ruckle Park on Salt Spring Island. Sources read in this session: the Canadian Register statements (historicplaces.ca),
# the City of Fernie's court house page and history sheet, the Okanagan Historical Society page, # BC Parks' Ruckle page, Parks Canada's Eagle Pass record and Wikipedia (tools/wiki_raw.py). Nothing was checked on the ground.
from data_b import N
from data_ma import W
BATCH={'key':'bc_nrtq','label':'British Columbia: a fifth scatter','added':'2026-12-02 03:36'}

PLACES=[
N('nelson-courthouse','Nelson Courthouse','Nelson','bc','civic','standing',49.49295,-117.29538,'exact','view','walk','','1908–1909',
  'A four-storey stone courthouse on Ward Street, designed by Francis Mawson Rattenbury, the architect of the Parliament Buildings in Victoria. The Register says it stands on the site of Nelson\'s first courthouse, that court has sat on the site since 1893 and in this building since 1909, and calls it the city\'s most significant architectural landmark. The Register gives its construction date as 1908. Local architect Alexander Carrie and the contractor W. G. Gillett, a former mayor, worked on it.',
  'A rusticated stone front with an arched entry, a square corner tower and a round turret, in a mix of Chateauesque and Baronial styles. The Register says the walls are Kootenay marble laid over brick, with Douglas fir woodwork inside. The brick is covered, so none shows. The interior was not checked.',
  'Rattenbury\'s stone castle of a courthouse, still in use.',
  'A working courthouse at 320 Ward Street, at Vernon Street, in the middle of Nelson\'s government block, with the old post office (now the Touchstones museum) and the Hume Hotel across the corner. Look from the sidewalk; hours for the public not checked. The Register lists the owner as a government body, not named. Street parking, not checked.',
  [['Nelson Courthouse (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=22997']],
  brick='no',bcol='none',
  arch='Francis Mawson Rattenbury',builder='W. G. Gillett',archw='Canadian Register statement: a work of Rattenbury, with Alexander Carrie as local architect and W. G. Gillett, former mayor, as primary contractor'),

N('nelson-cpr-station','Canadian Pacific Railway Station, Nelson','Nelson','bc','rail','standing',49.48925,-117.30121,'site','view','walk','stations','1900',
  'A two-storey wooden railway station built in 1900 near the Nelson waterfront, where rail met the Kootenay Lake steamboats at the height of the silver rush. The Register calls it a good example of the picturesque style applied to a station, with complex massing and rich detail, and says the wood construction reflects the local supply of timber and perhaps the CPR\'s doubts that the mining town would last. A west addition was made in 1910. It is a Heritage Railway Station under federal law.',
  'A big hipped roof with many gabled and shed dormers, bay windows, clapboard with half-timbering and stucco in the gables, and a wide bracketed platform canopy on three sides. The Register lists the 1910 west addition as in keeping with the original. The interior was not checked.',
  'A wooden station built where the trains met the lake steamers.',
  'At 90 Baker Street at the foot of the main street. The Register gives its present use as a historic or interpretive site; the days and hours it opens, and who owns it, were not checked. Look from the sidewalk and the platform side. Street parking, not checked.',
  [['Canadian Pacific Railway Station at Nelson (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=4562']],
  brick='no',bcol='none'),

N('revelstoke-courthouse','Revelstoke Courthouse','Revelstoke','bc','civic','standing',51.00457,-118.20763,'exact','view','walk','','1911–1913',
  'A four-storey Neoclassical courthouse built in 1911 to 1913 to a design by Thomas Hooper, with William Foote as builder, to replace a smaller courthouse of 1897. The Register says the town\'s newspaper called it the finest building of its kind in the interior of the province, and that the laying of the cornerstone was marked by a parade several blocks long. It was listed on the City of Revelstoke\'s heritage register in 2002.',
  'A symmetrical front with marble pilasters and Doric marble columns on a granite plinth, a stone portico on granite steps, and a sixteen-sided dome with an eight-sided lantern. The Register also names leaded-glass windows over the stair and in the courtroom, gold-leaf lettering over the oak entrance doors, and war memorials either side of the lower door. It lists Clayburn brick among the building materials. A Commons photograph of the front (Revelstoke Courthouse main facade.jpg) shows red brick walls between the stone and marble work.',
  'Marble columns and a ribbed dome in a Kootenay railway town.',
  'A working courthouse at 1123 Second Street West, filling the city block between Second and Third Streets. Look from the sidewalk; hours for the public not checked, and the owner is not named in the Register statement. Street parking, not checked.',
  [['Revelstoke Courthouse (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=11783']],
  brick='some',bcol='red',
  arch='Thomas Hooper',builder='William Foote',archw='Canadian Register statement: architect Thomas Hooper, builder William Foote'),

N('old-kamloops-courthouse','Old Kamloops Courthouse','Kamloops','bc','civic','standing',50.67508,-120.33941,'exact','view','walk','','1909–1911',
  'A three-storey Edwardian Baroque courthouse on a terraced corner above the Thompson River, with a corner tower and copper cupola. The province gave $20,000 for it in 1907; the courthouse and its perimeter wall were finished in 1909 and the Land Registry building behind it was added in 1911. The Register says it replaced two earlier courthouses and was part of a chain of courthouses built in Vancouver, Revelstoke, Kamloops, Nelson, Vernon and Fernie. It is now owned by the City of Kamloops.',
  'Pressed red brick walls over a granite rubble foundation, with dressed limestone trim, slate roofs, a central granite staircase and the corner tower with its turret. The Register says the formal courtroom survives inside, and that the interior has an Arts and Crafts feel. The Land Registry stands behind, joined by an open breezeway.',
  'A red brick courthouse with a copper-capped tower, now city property.',
  'At 7 Seymour Street West, at First Avenue, owned by the City of Kamloops according to the Register. Look from the sidewalk and the terraced grounds. Whether the inside can be visited, and its present use, were not checked. Street parking, not checked.',
  [['Old Kamloops Courthouse (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=12791']],
  brick='yes',bcol='red',
  arch='Provincial Department of Public Works',archw='Canadian Register: the Land Registry building was designed by the Provincial Department of Public Works; the Register lists the department as the courthouse\'s designer'),

N('fernie-court-house','Fernie Court House','Fernie','bc','civic','standing',49.50296,-115.06370,'exact','view','walk','burned','1909',
  'Fernie\'s third courthouse. The second, a wooden building of 1908 by J. J. Honeyman, burned in the Fernie fire of August 1, 1908, and the province approved new plans within two months. The City of Fernie says this one was built in 1909, to plans by George Stanley Rees of Honeyman and Curtis, by the local contractor James A. Broley, and that the glory of the old one was not repeated but outdone: it calls the second-floor courtroom the most majestic in the province. The city lists the cost as about $70,000 on a winning bid, and likely nearer $100,000 by the end.',
  'A steep slate roof (copper from the 1940s until slate returned in 1992), brick, with red pressed brick pilasters on the front by the plans, a granite-faced basement and Calgary sandstone trim. Inside the city describes an oak and stained-glass vestibule with a tile floor, a slate and steel stair with a figured metal balustrade and hand-carved dogwood posts, and a courtroom lit by six tall stained glass windows with cedar panelling and a panelled dome ceiling.',
  'The courthouse built within a year of the fire that levelled the town.',
  'At 401 4th Avenue. The city says it houses ServiceBC offices, with the Provincial Court sitting only for first appearances and arraignments (the Fernie location is unstaffed); the grounds can be rented for events. Hours not stated on the page read, so inside is not checked. Street parking, not checked.',
  [['Fernie Court House (City of Fernie)','https://www.fernie.ca/EN/main/residents/community-life/court-house.html'],['The Fernie Court House (City of Fernie history sheet, PDF)','https://www.fernie.ca/assets/Residents/docs/Fernie%20Court%20House.pdf']],
  brick='?',conf='mixed',
  arch='George Stanley Rees',builder='James A. Broley',archw='City of Fernie history sheet: plans by George Stanley Rees of Honeyman and Curtis; contract awarded in May 1909 to James A. Broley of Fernie'),

N('pandosy-mission-kelowna','Father Pandosy Mission','Kelowna','bc','worship','standing',49.84970,-119.46752,'site','public','drive','','1859',
  'The first permanent non-native settlement in the Okanagan Valley, founded in 1859 by the Oblate priests Charles Pandosy and Pierre Richard. The Register says four acres remain of the original two thousand and hold seven nineteenth-century log buildings. Three stand where they were first built: the chapel, a root house and the Brothers\' House; the barn and others were moved in. The Okanagan Historical Society saved the site from demolition in the 1950s and restored the chapel, root house, barn and Brothers\' House.',
  'Squared log buildings in a field: the small chapel, a half-buried root house for storing food and the Brothers\' dwelling, with the barn, a blacksmith shop and two relocated houses, the John McDougall House and the Joseph Christien House. Interiors not checked.',
  'Log buildings from the first European settlement in the Okanagan.',
  'The Society and the Roman Catholic Bishop of Nelson own and run it together. The Society\'s page says the grounds are open dawn to dusk from Easter to Thanksgiving, with a suggested donation of $2 a person. The site is at 3685 Benvoulin Road in Kelowna; parking not checked.',
  [['Pandosy Mission (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=3331'],['Father Pandosy Mission (Okanagan Historical Society)','https://okanaganhistoricalsociety.org/father_pandosy_mission.php'],W('Okanagan Mission')],
  brick='no',bcol='none',hours='Grounds open dawn to dusk, Easter to Thanksgiving; $2 donation suggested'),

N('last-spike-craigellachie','Craigellachie, the Last Spike','Craigellachie','bc','curio','marker',50.97463,-118.72403,'site','public','drive','','1885',
  'The spot in Eagle Pass where Sir Donald Smith drove the last spike of the Canadian Pacific Railway on November 7, 1885. Parks Canada designated Eagle Pass a national historic event in 1971, and its plaque tells of Walter Moberly finding the pass in 1865 and of the railway choosing it after 1881. Wikipedia notes that Smith drove two spikes: the first bent, and the one called the last spike was a replacement.',
  'A highway rest area beside the railway with a stone cairn and a plaque. A web search result for the site (not a page read here) also mentions a large last-spike monument and a gift shop open in season. Nothing was checked on the ground.',
  'Where the rails from east and west met in 1885.',
  'The pin is the gift shop and rest area mapped on OpenStreetMap beside Highway 1, between Sicamous and Revelstoke. Open ground; hours and rules were not checked, and the managing body was not confirmed. Active main line railway beside it: do not cross the tracks.',
  [['Eagle Pass National Historic Event (Parks Canada)','https://pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=1691'],W('Craigellachie, British Columbia')],
  conf='mixed',brick='?'),

N('cumberland-chinese-cemetery','Cumberland Chinese Cemetery','Cumberland','bc','burial','standing',49.63132,-125.01043,'exact','public','drive','cemeteries','1897',
  'A cemetery made in 1897 for the Chinese miners and families of Cumberland\'s Chinatown, which stood outside the coal town of Union. The Register says it records the part Chinese Canadians played in coal mining and railway building under the Dunsmuirs, and that the siting follows feng shui, facing east with a forest to the north. Graves were first marked with cedar head posts, and the Chinese Benevolent Association kept a register of the dead. It is still an operating cemetery.',
  'About three-quarters of a hectare with a sign, a picket fence, a pavilion and grave sites. The Register says Miners Memorial Weekend ceremonies are held here.',
  'The burying ground of Cumberland\'s lost Chinatown.',
  'At 3400 Union Road, southwest of the Inland Island Highway interchange. Locally designated by the Village of Cumberland in 2007; the Register says it is still in use, so go quietly. Parking and hours not checked.',
  [['Cumberland Chinese Cemetery (Canadian Register of Historic Places)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=21262']],
  brick='no',bcol='none'),

N('ruckle-heritage-farm','Ruckle Heritage Farm','Salt Spring Island','bc','landmark','standing',48.77164,-123.37830,'site','view','walk','','1872',
  'The farm of Henry Ruckle, an Irish emigrant who first homesteaded here in 1872; his descendants have farmed it for more than a century. The family gave the land to BC Parks in 1972 for Ruckle Park and still run the active farm part and keep several residences under a life tenancy. BC Parks calls it one of the oldest continually operating farms in the province.',
  'BC Parks says the heritage farm has a number of old farm buildings still in use. The big orchard barn has open access on a schedule posted at the site; the other buildings can be seen from outside only. Dates for individual buildings were not checked.',
  'A working farm of 1872 inside a provincial park.',
  'In Ruckle Park, run by BC Parks. BC Parks says the active farm is not open to the public and visitors must not interfere with farming; the barn opens on its posted schedule. Parts of the park trails are closed to dogs because of livestock. The pin is on the farm buildings seen on the aerial beside Beaver Point Road; which of them are the old ones was not checked.',
  [['Ruckle Park (BC Parks)','https://bcparks.ca/ruckle-park/'],W('Ruckle Provincial Park')],
  brick='?',conf='mixed'),
]

PIN_NOTES={
'nelson-courthouse':'Address point for 320 Ward Street from the ArcGIS geocoder; the Register gives the address and the corner.',
'nelson-cpr-station':'Address point for 90 Baker Street from the ArcGIS geocoder; on the aerial the pin sits in the car park beside the tracks, a few metres from the station, so the precision is site.',
'revelstoke-courthouse':'Address point for 1123 Second Street West from the ArcGIS geocoder; the Register gives the address and the city block.',
'old-kamloops-courthouse':'Address point for 7 Seymour Street West from the ArcGIS geocoder; the Register gives the address and the corner.',
'fernie-court-house':'Address point for 401 4th Avenue from the ArcGIS geocoder; the address is from the Provincial Court and city pages.',
'pandosy-mission-kelowna':'Address point for 3685 Benvoulin Road from the ArcGIS geocoder; the Register gives the address.',
'last-spike-craigellachie':'The OpenStreetMap point of the gift shop at the Last Spike rest area, found with nom.py.',
'cumberland-chinese-cemetery':'The OpenStreetMap cemetery point found with nom.py, 100 m from the geocoder\'s point for 3400 Union Road.',
'ruckle-heritage-farm':'Wikipedia\'s point for the park fell in woods; moved with pix.py to the farm buildings on the aerial beside Beaver Point Road (prec site, not matched to individual old buildings).',
}
