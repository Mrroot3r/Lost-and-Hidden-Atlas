# November 30, 2026: a third scatter of places across Quebec (the province then had 85), taken by tools/choose.py --thinnest.
# Twelve places in nine regions that the earlier Quebec batches left out: Estrie (Ulverton), Centre-du-Québec (Warwick),
# Chaudière-Appalaches (Kinnear's Mills), Côte-Nord (Tadoussac), Bas-Saint-Laurent (Île Verte, Saint-André), Lanaudière (Terrebonne),
# Laurentides (Saint-Eustache), Capitale-Nationale (Quebec Bridge, Sillery, Cap-Rouge, Grondines). Sources opened in this session: the
# Canadian Register of Historic Places statement for each place (historicplaces.ca, read with tools/page.py; the Quebec-listed ones
# in French, from the Ministère de la Culture), the Wikipedia "List of historic places in <region>" pages (raw text) for Register
# ids and coordinates, and the English Wikipedia articles on the Quebec Bridge, the Île Verte lighthouse and
# Charlesbourg-Royal. The operators' own pages were mostly not reachable, so hours are "not checked" throughout. Nothing was seen
# on the ground.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

BATCH={'key':'qc_wmtd','label':'Quebec: twelve more places across nine regions','added':'2026-11-30 02:40'}

PLACES=[
N('chapelle-de-tadoussac',"Chapelle de Tadoussac",'Tadoussac','qc','worship','standing',48.1418,-69.7152,'exact','view','walk','','1747–1750',
  "A small wooden mission chapel built from 1747 to 1750 above the bay where the Saguenay meets the St. Lawrence. The Register calls it one of the oldest surviving wooden places of worship in Quebec. Tadoussac was a trading place long before: the first fur-trading post of New France was set up here in 1600, Recollets founded a mission in 1615, Jesuits served it from 1641 to 1782, and Oblates from 1845. After the parish church went up in 1884 the chapel became a place summer visitors came to see.",
  "A rectangular nave with a choir ending in a cut-corner apse, a rear sacristy, a steep two-pitch roof with flared eaves painted red (cedar shingles), and white-painted clapboard over a log frame built piece on piece. The Register lists inside: a plank barrel vault, a richly carved and gilded tabernacle by Pierre Émond (made in 1790, given in 1880), a wooden altar crucifix, the grave slabs of the Jesuit fathers Coquart and de La Brosse, a candle chandelier and small engraved Stations of the Cross. A bell said to have come from France in 1647 is the oldest object there. The grounds include part of the old cemetery.",
  "One of the oldest wooden churches in Quebec, on a bay where two rivers meet.",
  "On Rue du Bord-de-l'Eau in the village; the owner and when it is open to visitors were not checked (interior not checked). Mapped lots on Rue du Bord de l'Eau and rue de l'Église, both within about 170 m (OpenStreetMap; not checked on the ground).",
  [HP("Chapelle de Tadoussac",12432)],
  th=[48.14314,-69.71423],thn="Lot on rue de l'Église (OpenStreetMap)",brick='no',bcol='none',
  arch='Claude-Godefroy Coquart',archw="Canadian Register of Historic Places: built to the plans of the Jesuit father Claude-Godefroy Coquart (1702–1765)"),

N('ile-des-moulins-terrebonne',"Site historique de l'Île-des-Moulins",'Terrebonne','qc','industry','standing',45.6927,-73.6384,'site','view','walk','','1720–19th century',
  "A cluster of stone mills and dams on an island in the rivière des Mille Îles in the old centre of Terrebonne. Water power was used here between 1720 and 1745, faded in the later 1700s, and came back in the early 1800s, when the Montreal fur merchant Simon McTavish owned the island. Joseph Masson bought it in 1832 and made it more industrial; the island then held flour, carding, fulling and saw mills, warehouses, docks and a bakery. The complex declined late in the century as new sources of power arrived (Register, in French). Recognised as a historic site in 1973.",
  "The Register lists: a three-and-a-half-storey rubble-stone bakery with a shingled roof, the seigneurial office (two and a half storeys of cut stone, with plain woodwork, a staircase, built-in cupboards, shutters and cast-iron door locks inside), the \"new mill\" of rusticated stone with huge fireplaces, three mills on the jetty (the flour mill keeps two wooden-toothed gear wheels and the saw mill its original mechanism) and the spillway, feeder and control dams of concrete. Which buildings can be entered was not checked.",
  "An island of stone mills in the middle of a river, a few steps from a village street.",
  "900 rue du Moulin, Terrebonne. Who manages the island, whether it is open and when were not checked. Mapped lots on rue Saint-Pierre and boulevard des Braves, about 150–200 m away (OpenStreetMap; not checked on the ground).",
  [HP("Site historique de l'Île-des-Moulins",5282)],
  th=[45.69234,-73.63646],thn="Lot on rue Saint-Pierre (OpenStreetMap)",brick='no',bcol='none'),

N('phare-ile-verte',"Île Verte Lighthouse",'Notre-Dame-des-Sept-Douleurs (Île Verte)','qc','light','standing',48.0511,-69.4243,'exact','boat','boat','','1806–1809',
  "A squat white lighthouse at the north-west end of Île Verte in the St. Lawrence. The Register says it is among the earliest lighthouses in Canada and the first light tower on the St. Lawrence shore. It was built for the Quebec Trinity House, which looked after navigation on the lower river, and it served as the model for later St. Lawrence lighthouses. The Register gives construction dates of 1806 to 1809.",
  "A tapering round masonry tower 17 m (56 ft) high, covered with vertical white wood boards held by five metal hoops, with three windows one above the other, a small porch at the foot, and a railed deck and copper lantern on top. It stands among a few other buildings on rough ground. Whether visitors can climb it was not checked.",
  "The first lighthouse on the St. Lawrence, still standing with its metal hoops.",
  "On an island, so a boat is needed (how and when, and who runs the site, were not checked). The Register's listing covers only the tower's footprint. Parking is not mapped near the pin.",
  [HP("Île-Verte Lighthouse National Historic Site of Canada",3675),W('Île-Verte Lighthouse')],
  brick='no',bcol='none'),

N('eglises-kinnears-mills',"Churches of Kinnear's Mills","Kinnear's Mills",'qc','worship','standing',46.2200,-71.3799,'site','view','drive','','1873–1951',
  "A village that has four churches of different faiths in one small centre: Candlish United Church (1873, originally Presbyterian), the former Methodist church (1876), St. Mark's Anglican church (1897–1899) and the Catholic church of Sainte-Catherine-Labouré (1950–1951). The Register says no other Eastern Townships village has such a concentration. The township of Leeds was settled by British immigrants, which explains the mix. Recognised as a historic site in 1985 (Register, in French).",
  "Three of the churches are clad in white-painted clapboard and the Catholic one in asbestos shingles; each is a plain rectangle with a straight two-pitch roof, and all but the old Methodist church have a bell tower on the ridge of the front. The graveyards of three of the churches are part of the protected ground. The village sits by the Osgood river among hills of woods and fields. The interiors were not checked.",
  "Four churches, four denominations, one little street.",
  "On Rue des Églises; whether any church is open to visitors was not checked (interior not checked). Mapped lots on Rue des Églises and Rue Guy, about 450–500 m from the pin (OpenStreetMap; not checked on the ground).",
  [HP("Site historique des Églises-de-Kinnear's Mills",10527)],
  th=[46.22356,-71.38231],thn="Lot on Rue des Églises (OpenStreetMap)",brick='no',bcol='none'),

N('pont-couvert-warwick',"Pont couvert de Warwick (Warwick covered bridge)",'Warwick','qc','landmark','standing',45.95639,-72.00582,'exact','view','walk','','1908',
  "A one-span wooden covered bridge of 1908 over the rivière des Pins in Warwick, 30.2 m long. The Register says about 1,500 covered bridges were built in Quebec between the early 1800s and the 1950s, and that this is one of the last in the Centre-du-Québec region. It was made a protected historic monument in 1999.",
  "A bridge of the \"Town québécois\" type, a Quebec form of the lattice truss patented in 1820 by the American architect Ithiel Town: diagonal planks make a wide lattice, with vertical posts between single top and bottom chords. The sides are boarded horizontally and the roof is a plain two-pitch gable.",
  "A 1908 covered bridge, one of the last left in its region.",
  "At 28 route Saint-Albert in Warwick. Who owns it and whether it still carries traffic were not checked. Mapped lot on route Saint-Albert about 150 m east of the pin (OpenStreetMap; not checked on the ground).",
  [HP("Pont couvert de Warwick",11353)],
  th=[45.95610,-72.00470],thn="Lot on route Saint-Albert (OpenStreetMap)",brick='no',bcol='none'),

N('moulin-a-laine-ulverton',"Moulin à laine d'Ulverton (Ulverton wool mill)",'Ulverton','qc','industry','standing',45.6905,-72.2695,'exact','view','drive','','before 1849',
  "A water-powered wool mill built before 1849 on the Ulverton river, recognised as a historic monument. The Register calls it representative of the mills that turned wool into cloth in the 1800s, large because they held many machines.",
  "Four levels: a base of fieldstone, two storeys and an attic in wood covered with cedar shingles, a one-storey wooden lean-to against the north face, and a gable roof built in two tiers to make a lantern. The Register says each floor had a job: the basement used the river for power and for the hot water and steam to wash and dye wool, and the upper floors held the machines that worked the fibre. What survives inside was not checked.",
  "A shingled wool mill on a stone base, beside the river that once drove it.",
  "At 210 chemin Porter, Ulverton. Who owns it and whether it is open were not checked. Mapped lot on chemin Porter about 100 m north (OpenStreetMap; not checked on the ground).",
  [HP("Moulin à laine d'Ulverton",7030)],
  th=[45.69142,-72.26944],thn="Lot on chemin Porter (OpenStreetMap)",brick='no',bcol='none'),

N('eglise-saint-andre-kamouraska',"Saint-André-de-Kamouraska Church",'Saint-André (Kamouraska)','qc','worship','standing',47.67363,-69.72893,'exact','view','drive','','1805–1811',
  "A stone parish church built from 1805 to 1811 beside the St. Lawrence to replace a chapel of 1791, and named a national historic site in 1985. It follows the \"Recollet plan\" of the small churches of the French period. The Register says its carved interior, done between 1834 and 1836 by the sculptor Louis-Xavier Leprohon, is among the best-kept examples of his work. The annex of about 1822, one of the first in rural Quebec, served as presbytery and sacristy.",
  "A plain rectangle with a narrow semicircular apse, a centre door and a two-stage spired bell tower on the front, in modest stone. Inside, the Register points to the Leprohon decoration and part of the original furnishings. Whether visitors can go in was not checked (interior not checked).",
  "A Recollet-plan stone church with a carved interior of the 1830s.",
  "At 128 Main Street (rue Principale), Saint-André. The Register's listing is the building on its own lot. Owner and opening times not checked; no parking lot is mapped near the pin.",
  [HP("Saint-André-de-Kamouraska Church National Historic Site of Canada",7840)],
  brick='no',bcol='none'),

N('pont-de-quebec',"Québec Bridge",'Quebec City and Lévis','qc','rail','standing',46.7458,-71.2878,'site','view','drive','','1917',
  "A steel cantilever bridge over the St. Lawrence a few kilometres above Quebec City, whose 500 m central span is the longest of its kind in the world (Register). Its first attempt failed: on August 29, 1907, the south arm and part of the middle section fell into the river, killing 75 of the 86 men on it, 33 of them Mohawk men from Kahnawake (Wikipedia). After an inquiry a second bridge was built; the first train crossed on October 17, 1917 and it opened for rail traffic on December 3, 1917 (Wikipedia gives 1919 for the bridge's final opening). It was named a national historic site in 1995.",
  "A bridge 987 m long and 95 m high with two main piers on the river bed. The Register says it was the first major bridge to use the K truss, whose diagonals form a K with a vertical, and the first in North America built of nickel steel. It is best seen from the shores of both cities. The pin is on the bridge itself; where the best viewing points are was not checked.",
  "The world's longest cantilever span, and the story of a bridge that fell down once on its way.",
  "A working railway and road bridge, so it is looked at from the shore, not walked on. Who owns it and where to stand were not checked; no parking lot is mapped near the pin.",
  [HP("Québec Bridge National Historic Site of Canada",13400),W('Quebec Bridge')],
  brick='no',bcol='none'),

N('maison-des-jesuites-sillery',"Maison des Jésuites-de-Sillery",'Quebec City (Sillery)','qc','landmark','standing',46.7685,-71.2579,'exact','view','drive','','1702–1733',
  "An old farmhouse of stone built at some date between 1702 and 1733 on the site of the first house of the Saint-Joseph mission, which Jesuit missionaries founded in 1637 to settle and convert Indigenous people; the Register calls it the first such \"reduction\" in North America. It was classified in 1929 and belongs to the historic district of Sillery (Register, in French).",
  "A rectangular rendered stone house, one and a half storeys at first and raised by a storey on the front, with an uneven pair of roof slopes and a hip-roofed wooden annex at the west end. The grounds on both sides of the chemin du Foulon hold a memorial, an Indigenous and French-Canadian archaeological site and remains of the mission and of later buildings worked into the landscaping. Whether the house can be entered was not checked.",
  "The house on the spot where the first Indigenous mission in North America was set up.",
  "At 2320 chemin du Foulon, between the river and the Sillery escarpment. Who runs it and when it is open were not checked (interior not checked). Mapped lot on chemin du Foulon about 280 m south-west (OpenStreetMap; not checked on the ground).",
  [HP("Maison des Jésuites-de-Sillery",6877)],
  th=[46.76687,-71.26066],thn="Lot on chemin du Foulon (OpenStreetMap)",brick='no',bcol='none'),

N('fort-charlesbourg-royal-cap-rouge',"Fort Charlesbourg-Royal",'Quebec City (Cap-Rouge)','qc','fort','traces',46.7476,-71.3421,'area','view','walk','','1541–1543',
  "The traces of two forts set up in 1541 by Jacques Cartier at the mouth of the Cap-Rouge river on his third voyage, France's first attempt at a colony in North America. It was given up in 1543. Wikipedia says 35 of Cartier's men died the first winter, and that archaeologists announced in August 2006 that the lost settlement had been found. A national historic site since 1923.",
  "The Register describes uncovered remains of an upper fort on a wooded point 40 m above the junction of the Cap-Rouge river and the St. Lawrence, and a lower fort about 500 m to the north-west on the river bank, which together had three towers. Only the two excavated areas are designated. What a visitor can see on the ground, and any signs, were not checked.",
  "Where Cartier tried to start a colony in 1541, now a quiet corner of a suburb.",
  "In Cap-Rouge, a residential part of Quebec City; the public way in and who owns the ground were not checked. Mapped lot on chemin de la Plage-Jacques-Cartier about 60 m east of the pin (OpenStreetMap; not checked on the ground).",
  [HP("Fort Charlesbourg Royal National Historic Site of Canada",16661),W('Charlesbourg-Royal')],
  th=[46.74755,-71.34130],thn="Lot on chemin de la Plage-Jacques-Cartier (OpenStreetMap)",brick='no',bcol='none'),

N('moulin-a-vent-grondines',"Moulin à vent de Grondines (Grondines windmill)",'Deschambault-Grondines (Grondines)','qc','industry','standing',46.588,-72.0378,'site','view','drive','','1674',
  "A stone windmill of 1674 on the St. Lawrence at Grondines, listed as an archaeological property and part of the larger site of the abandoned village of Grondines. The Register ties it to the seigneurial system: from 1686 lords had to build a flour mill for their tenants, who had to grind their grain there and pay a toll in return, which is why such a mill is called a \"banal\" mill.",
  "A round three-storey tower of stone, whitewashed and capped by a conical shingle roof. The Register says it has lost its original machinery. Whether it is open to visitors was not checked.",
  "A 1674 stone windmill left by the river from the days of the seigneurs.",
  "On route des Ancêtres Ouest. Owner and opening times not checked. Mapped lot on route du Quai about 240 m west (OpenStreetMap; not checked on the ground).",
  [HP("Moulin à vent de Grondines",1728)],
  th=[46.58728,-72.04073],thn="Lot on route du Quai (OpenStreetMap)",brick='no',bcol='none'),

N('eglise-saint-eustache',"Église de Saint-Eustache",'Saint-Eustache','qc','worship','standing',45.55722,-73.88881,'exact','view','drive','','1780–1783',
  "A stone church built from 1780 to 1783 by the contractor Augustin Grégoire, among the oldest in Quebec, and the last stronghold of the Patriots in the battle of Saint-Eustache on December 14, 1837, when Dr Jean-Olivier Chénier and his men held it against British troops. The Register says the fire there destroyed every village building until then spared, and that the church was rebuilt in 1841–1842 and still shows cannonball marks on its front (Register, in French).",
  "An imposing cut-stone screen front with two orders in the classical manner and two bell towers, a narrow rounded apse and a stone annex holding the sacristy and Sainte-Anne chapel. The nave was lengthened and given the front in 1831–1833 by the master mason Joseph Robillard and master carpenter François Parizeau, and widened in 1905–1907 to plans by the architect Joseph Sawyer, who added the gable topped by a statue of Saint Eustache by Olindo Gratton. The choir keeps its mid-1800s high altar and two canvases glued to the wall by Ippolito Zapponi. It stands on a point of land where the rivière des Mille Îles meets the rivière du Chêne.",
  "A 1780s church with cannonball marks from the 1837 rebellion still on its front.",
  "On rue de l'Église in old Saint-Eustache, between the convent and the presbytery. Hours and whether the public can go in were not checked (interior not checked). Mapped lot on rue de l'Église about 15 m south (OpenStreetMap; not checked on the ground).",
  [HP("Église de Saint-Eustache",7681)],
  th=[45.55667,-73.88843],thn="Lot on rue de l'Église (OpenStreetMap)",brick='no',bcol='none',
  builder='Augustin Grégoire',archw="Canadian Register of Historic Places: built 1780–1783 by the contractor Augustin Grégoire; the 1905–1907 work to plans by Joseph Sawyer"),
]

PIN_NOTES={
'chapelle-de-tadoussac':"Register coordinate (also Wikipedia's list), over the chapel above the bay.",
'ile-des-moulins-terrebonne':"Register coordinate for the whole island; the pin marks the site.",
'phare-ile-verte':"Register and Wikipedia coordinate for the lighthouse.",
'eglises-kinnears-mills':"Register coordinate for the group of four churches; the pin marks the site.",
'pont-couvert-warwick':"The Register's point was about 60 m south-west of the bridge on the aerial, so the pin was moved onto the covered bridge.",
'moulin-a-laine-ulverton':"Register coordinate, beside the river on chemin Porter.",
'eglise-saint-andre-kamouraska':"The Register's coordinate falls in the river (it is the village's centre point), so the pin is OpenStreetMap's position for the church on rue Principale.",
'pont-de-quebec':"Register and Wikipedia coordinate, on the bridge itself; the pin marks the site.",
'maison-des-jesuites-sillery':"Register coordinate for the house.",
'fort-charlesbourg-royal-cap-rouge':"Register coordinate near the river mouth under the railway viaduct, by the marina. The excavated areas could not be seen on the aerial, so the pin marks the area; the lower fort is about 500 m north-west.",
'moulin-a-vent-grondines':"Register coordinate on the shore road; the mill is not plain under the trees on the aerial, so the pin marks the site.",
'eglise-saint-eustache':"The Register's point fell on the car park south-east of the church, so the pin was moved onto the church's roof on the aerial.",
}
