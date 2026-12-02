# December 2, 2026: a fourth scatter across Newfoundland and Labrador (region nl drawn by tools/choose.py --thinnest).
# Twillingate, Brigus, the Port au Port isthmus, Woody Point (Bonne Bay) and Okak on the Labrador coast.
# Sources opened: the Canadian Register of Historic Places statement for each place (historicplaces.ca); Heritage Foundation of
# Newfoundland and Labrador property pages (heritagenl.ca, for map positions); Wikipedia (Okak);
# OpenStreetMap (positions of the Masonic hall, the Woody Point theatre, the Port au Port church and the Hearn House).
from data_b import N
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
BATCH={'key':'nl_vkdp','label':'Newfoundland and Labrador: Twillingate, Brigus, Port au Port, Woody Point, Okak','added':'2026-12-02 08:35'}
PLACES=[
N('masonic-temple-twillingate','Twillingate Masonic Temple','Twillingate','nl','civic','standing',49.64613,-54.76783,'exact','view','walk','','1906–1907',
  "A wooden two-and-a-half-storey lodge hall with a steep gable roof on Main Street, built in 1906. The Register calls it one of the finest examples of wooden lodge construction on the northeast coast of Newfoundland. The Twillingate lodge was constituted in 1889 under the Grand Lodge of England and the present building was dedicated in 1907; the cornerstone was laid at the same time as the dedication because it had not been available when construction began (Register).",
  "An offset tower that gives the front something of a church's look, topped by an oval dome; a heavily bracketed eave over the front gable with a large panel of carved Masonic emblems beneath it; pedimented windows on the ground floor and fanlit, round-arched windows above (Register). Inside was not checked.",
  "A wooden lodge hall with a domed tower and carved Masonic panel.",
  "A lodge building: nothing found says it is open to visitors, so look from Main Street. Who owns it was not checked. Parking was not checked.",
  [HP('Twillingate Masonic Temple',2172)],brick='no',bcol='none'),
N('hodge-brothers-premises-twillingate','Hodge Brothers Premises','Twillingate','nl','landmark','standing',49.65765,-54.774615,'exact','view','walk','','1888–1914',
  "A wooden two-storey fish merchant's store at the water's edge on the north shore of Twillingate harbour. The Register says the back of the building extends past the high-water mark and stands on wooden posts, so schooners and boats could do business from the water. The Hodge brothers ran a fish and retail business on the Northside until the 1960s; the building is the last of its type left on the Northside, and the other buildings of their premises are gone (Register). Heritage NL lists the dates as 1888 to 1914 for the Register entry's range and gives 1914 for completion on its own page.",
  "A four-bay front with a traditional storefront, large plate-glass windows and a moulded sign band between big brackets; bracketed eaves under the gable and flat roofs. The wooden posts under the harbour side show best from the water or the shore path (Register). Inside was not checked.",
  "The last fish merchant's store of its kind on Twillingate's Northside, standing on posts over the harbour.",
  "Heritage NL gives the address as 18 Path End. Nothing found says it is open to visitors; look from the road. Parking was not checked.",
  [HP('Hodge Brothers Premises',5356),L('Heritage Foundation of Newfoundland and Labrador: Hodge Brothers Premises','https://heritagenl.ca/heritage-property/hodge-brothers-premises-registered-heritage-structure/')],brick='no',bcol='none'),
N('lakeview-brigus','Lakeview','Brigus','nl','landmark','standing',47.533936,-53.208161,'exact','view','walk','','1872',
  "A two-and-a-half-storey wooden saltbox house on the side of Thunderbolt Hill above Beaver Pond, built in 1872 over a stone cellar. The Register praises it as a wonderful example of Newfoundland saltbox building, with its sharply peaked roof and long rear slope ending in a one- or two-storey rear room (the linhay). Jabez Thompson, who owned it from 1896 to 1938, published the Twillingate Sun, sat in the House of Assembly for Twillingate from 1882 to 1895, and then became magistrate at Brigus, where he started the Vindicator and Brigus Reporter (Register).",
  "Wooden clapboard, six-over-six windows, a single peaked dormer in the middle of the front, and an enclosed, rounded-roof porch the Register calls a Brigus Porch. Two tall chimneys at the back rise from small dormer-like crickets in the rear roof (Register).",
  "A Brigus saltbox with the town's rounded porch, home of a newspaper publisher-turned-magistrate.",
  "Treat it as a private house and look from the road; no source says it is open. Parking was not checked.",
  [HP('Lakeview',8005),L('Heritage Foundation of Newfoundland and Labrador: Lakeview','https://heritagenl.ca/heritage-property/lakeview-registered-heritage-structure/')],brick='no',bcol='none'),
N('bartlett-burke-house-brigus','Bartlett/Burke House','Brigus','nl','landmark','standing',47.532636,-53.207391,'exact','view','walk','','about 1830',
  "A two-and-a-half-storey wooden house with a mid-pitched roof and dormers, built about 1830. The Register says its front breaks the usual rules of 19th-century design: the middle window and the porch under it sit slightly off centre, and the gable ends are lopsided too. Abram Bartlett, a sealing captain, was the first of the family to live here, followed by his son John, a member of the House of Assembly, and John's son Moses, a sealing captain and Arctic expedition commander (Register).",
  "An intact large open fireplace on the main floor, which the Register notes was common in early settlers' houses but now rarely survives; wooden roof shingles, corner boards and a rounded porch roof are on its list of features. The interior is not open to visitors as far as any source says.",
  "A house of the Bartlett sealing and Arctic family, with an asymmetrical front and an open hearth.",
  "A private house: look from the road. Parking was not checked.",
  [HP('Bartlett/Burke House',2050),L('Heritage Foundation of Newfoundland and Labrador: Bartlett/Burke House','https://heritagenl.ca/heritage-property/bartlettburke-house-registered-heritage-structure/')],brick='?'),
N('hearn-house-brigus','Hearn House','Brigus','nl','landmark','standing',47.53484,-53.21048,'exact','view','walk','','1820–1840',
  "A large two-storey wooden Georgian house on Irishtown Road, built between about 1820 and 1840. The Register calls it a good outport version of the Georgian style, typical of what Brigus built in its prosperous years: a fairly symmetrical front, a central doorway, and a foundation of hand-hewn logs and stone walls, made from what could be found locally. Behind the house stands the one remaining outbuilding, with pilasters and an entablature that match the house (Register).",
  "Steeply pitched gable roof, narrow clapboard, and the outbuilding with its classical trim, set among large trees (Register).",
  "A Georgian outport house with its trimmed outbuilding, in Brigus.",
  "Treat it as private and look from Irishtown Road. Parking was not checked.",
  [HP('Hearn House',2177)],brick='no',bcol='none'),
N('our-lady-of-mercy-port-au-port','Our Lady of Mercy Church','Port au Port West-Aguathuna-Felix Cove','nl','worship','standing',48.55685,-58.74388,'exact','open','drive','','1914–1925',
  "A Renaissance Revival Roman Catholic church on the isthmus between St. George's Bay and Port au Port Bay, built 1914–1925 to a design by the St. John's architect William F. Butler. The Register calls it one of the largest and finest churches in Newfoundland and says its interior is superbly preserved. It stands 35 m tall, with corner columns topped by cupolas, a central tower between scrolls and a large cupola. The parishioners imported the interior wood from mainland Canada and local craftsmen carved it and made the pews; residents donated many of the statues, and the pulpit was a gift of St. Patrick's Church in St. John's in 1925 (Register).",
  "Trefoil, quatrefoil and multifoil windows, stained glass, narrow wooden clapboard outside, and the carved wooden interior with its pews, statues and pulpit (Register). OpenStreetMap shows a heritage church museum beside it.",
  "A 35-metre wooden church with a carved interior, designed by W. F. Butler.",
  "Heritage church and museum on the Port au Port peninsula road; the church's own site is ourladyofmercynl.com. Visiting times were not found in a source opened, so check ahead. Parking was not checked.",
  [HP('Our Lady of Mercy Church',2280)],brick='no',bcol='none',arch='William F. Butler',archw='Canadian Register of Historic Places: "designed by one of the province\'s noted architects William F. Butler"',hours='?'),
N('lord-nelson-orange-lodge-woody-point','Lord Nelson Loyal Orange Lodge No. 149 (Woody Point Heritage Theatre)','Woody Point','nl','civic','standing',49.50279,-57.91656,'exact','open','drive','','1908',
  "A two-storey lodge on Main Road, hill-set above Woody Point in Bonne Bay and surrounded by Gros Morne National Park. The Register dates it to 1908 (one entry line says 1900) and says it is one of the oldest buildings in the community. It has a simple basilica plan with a gable roof, large round-arched windows with eared trim and keystones, and over the doors the Orange Lodge arch with a crescent and star. The Register calls the design unique on the Northern Peninsula. The Register's links point to the Woody Point Heritage Theatre, which now uses it, and OpenStreetMap maps the theatre here.",
  "Panelled arched double doors, narrow classical pilasters on the corner boards, rosettes on the window trim, and a band of panels between the storeys (Register). Interior not checked.",
  "A round-windowed Orange Lodge on a hill above Bonne Bay, now a theatre.",
  "Now used as the Woody Point Heritage Theatre (Register link; OpenStreetMap). Show dates and times were not found in a source opened, so check ahead. Parking was not checked.",
  [HP('Lord Nelson Loyal Orange Lodge #149',2229)],brick='?',hours='?'),
N('okak-mission-labrador','Okak (abandoned Moravian mission and sites)','Okak Island','nl','town','traces',57.56239,-61.98425,'area','boat','boat','','1776–1919',
  "A national historic site made of over 60 archaeological sites around Okak Bay on the northern Labrador coast, from about 5550 BCE to recent Inuit. The Moravian Church founded its second Labrador mission here in 1776, prefabricated at Nain and shipped north with a provisions house and bake house; Inuit families built houses nearby. In 1918–1919 the Spanish influenza killed 204 of Okak's 263 people and the mission was abandoned in 1919 (Wikipedia, Register). The Register says foundations of mission buildings, walkways and a wharf are visible on tundra-covered hills on Okak Island.",
  "Foundations, walkways and a wharf of the mission among low vegetation, and sod-house groups and tent rings on raised beaches, spread over the mainland, inner islands and outer islands (Register). The pin marks the general area of the former community (Wikipedia's position), not a single ruin.",
  "An abandoned 1776 Moravian mission on the far Labrador coast, emptied by influenza in 1918.",
  "Remote: no road, reached only by boat or aircraft along a coast with no services. Who manages the land and whether visitors need permission were not checked; ask the Nunatsiavut Government or Parks Canada's Labrador office before planning a trip. Do not disturb archaeological remains.",
  [HP('Okak National Historic Site of Canada',14408),L('Wikipedia: Okak','https://en.wikipedia.org/wiki/Okak%2C_Newfoundland_and_Labrador')],brick='no',bcol='none'),
]
PIN_NOTES={
'masonic-temple-twillingate':"OpenStreetMap's building for the Twillingate Masonic Lodge No. 7 on Main Street.",
'hodge-brothers-premises-twillingate':"The Heritage Foundation of Newfoundland and Labrador's map position for the store.",
'lakeview-brigus':"The Heritage Foundation of Newfoundland and Labrador's map position for the house.",
'bartlett-burke-house-brigus':"The Heritage Foundation of Newfoundland and Labrador's map position for the house.",
'hearn-house-brigus':"OpenStreetMap's point for Hearn House on Irishtown Road.",
'our-lady-of-mercy-port-au-port':"OpenStreetMap's building for Our Lady of Mercy Heritage Church.",
'lord-nelson-orange-lodge-woody-point':"OpenStreetMap's building for the Woody Point Heritage Theatre, which the Register names as the lodge's present use.",
'okak-mission-labrador':"Wikipedia's position for the former community of Okak; the pin marks the general area, not one ruin.",
}
