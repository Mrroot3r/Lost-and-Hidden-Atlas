# December 3, 2026: a fourth scatter of places across Quebec (the province then had 110), taken by tools/choose.py --thinnest.
# Thirteen places in ten regions the earlier Quebec batches left out or touched lightly: Estrie (Barnston-Ouest, Lingwick),
# Charlevoix (L'Isle-aux-Coudres), Bas-Saint-Laurent (L'Isle-Verte), Abitibi-Témiscamingue (Rouyn-Noranda), Montérégie (Lacolle,
# Mont-Saint-Hilaire), Côte-Nord (Baie-Johan-Beetz), Chaudière-Appalaches (Saint-Jean-Port-Joli, Courcelles), Outaouais (Sheenboro),
# Capitale-Nationale (Cap-Santé), Laurentides (Mont-Tremblant). Source for every entry: its statement in the Canadian Register of
# Historic Places (historicplaces.ca, read with tools/page.py; the Quebec-listed ones are in French, from the Ministère de la
# Culture), with coordinates from the Wikipedia "List of historic places in <region>" pages. The Johan-Beetz page could be read only
# from an archived copy of November 2024. Owners' own pages were not read, so ownership and hours are "not checked" throughout.
# Nothing was seen on the ground. The Haskell Free Library (Stanstead) was left out: it is already on the map from the Vermont side.
from data_b import N
from data_ma import W
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

BATCH={'key':'qc_rvnb','label':'Quebec: thirteen more places across ten regions','added':'2026-12-03 09:28'}

PLACES=[
N('grange-ronde-stanley-holmes',"Grange ronde Stanley-Holmes (Stanley-Holmes round barn)",'Barnston-Ouest','qc','landmark','standing',45.12038,-71.97498,'exact','view','drive','','1907',
  "A round three-storey wooden barn of 1907 on a working farm in Barnston-Ouest, protected as a historic monument by the municipality in 2001. The Register says only a few dozen round barns were built in Quebec between 1885 and 1920, many of them in the Eastern Townships near the American border, and that seven survive in the region. This is the oldest of those, one of the largest round barns in the province, and one of the few still used for farming. The round plan was meant to make dairy farms more productive: less outside wall, a central silo to spread the feed, more light in the stable, and a circular floor that spared horses from backing up while hay was stored.",
  "A circular building three storeys high under a broken (curb) roof topped by a six-sided ventilating cupola, with horizontal board siding, a sheet-metal roof, concrete foundations, square and rectangular windows, a diamond-shaped opening in the gable, and a covered ramp with a gabled dormer that leads to the top level. An annex and an off-centre ventilation chimney are listed too. Inside not checked.",
  "A 1907 round barn that is still a working dairy-country barn.",
  "At 2523 chemin Holmes, on a farm, so it is private land: look from the road and do not enter the farm without asking. Owner not checked. No parking lot is mapped nearby; pull off only where the road allows.",
  [HP("Grange ronde Stanley-Holmes",9671)],
  brick='no',bcol='none'),

N('pont-couvert-mcvetty-mckerry',"Pont couvert McVetty-McKerry (McVetty-McKerry covered bridge)",'Lingwick (Gould)','qc','landmark','standing',45.61938,-71.39499,'exact','view','drive','','1893',
  "A two-span wooden covered bridge of 1893 over the rivière au Saumon, set in the woods away from the village of Gould in Lingwick township. It is 62.81 m long and 5.51 m wide. The Register says about 1,500 covered bridges were built in Quebec between the early 1800s and the 1950s and that this is one of the few from the 1800s left; it is one of the last Quebec examples of the \"simple Town\" truss, patented in 1820 by Ithiel Town, and the contractor William McVetty followed the patent closely. The site was made a heritage site in 2003.",
  "Diagonal planks pegged together make a wide lattice between double top and bottom chords. Unusual details the Register lists: vertical boards cover only the lower half of the side, so the truss shows above them (as on some New England bridges); the abutments and the middle pier are hand-cut granite blocks; the portals have overhanging eaves; and the braces under the roof are curved tree roots cut in one piece. The ground beside it is laid out for festivals and gatherings.",
  "A long 1893 covered bridge with braces cut from curved roots.",
  "On a former regional road by the river in Lingwick. Owner and whether it still carries traffic were not checked. A lot is mapped on Route 257 about 200 m north (OpenStreetMap; not checked on the ground).",
  [HP("Site du patrimoine du Pont-Couvert-McVetty-McKerry",11237)],
  th=[45.61849,-71.39384],thn="Lot on Route 257, Gould (OpenStreetMap)",brick='no',bcol='none',
  builder='William McVetty',archw="Canadian Register of Historic Places (an archived copy of November 2024): the contractor William McVetty built the bridge"),

N('moulins-isle-aux-coudres',"Moulins de L'Isle-aux-Coudres (windmill and water mill)","L'Isle-aux-Coudres",'qc','industry','standing',47.3725,-70.3995,'exact','view','drive','','1826–1836',
  "Two flour mills side by side at the west end of L'Isle-aux-Coudres, an island in the St. Lawrence, both owned in their day by the Séminaire de Québec as lord of the island. The stone water mill (built 1826, protected in 1963) stands on the rivière Rouge; the stone windmill (built 1836, protected in 1962) was built for the Séminaire by Thomas Tremblay, who ran it until 1850. The Register says having both on one site, to use water and wind, is unique in Quebec. Islanders had often crossed the water to Baie-Saint-Paul or Les Éboulements to grind their grain until the water mill answered their requests to the seigneur; Alexis Tremblay supervised its works, including a channel bringing water from two streams because the river alone was too weak.",
  "The windmill is a two-storey round stone tower, nearly as wide as high, with a movable conical roof of cedar shingles and a four-arm sail. The Register says it keeps its original mechanism and can still work, with an uncommonly built wooden gear wheel fitted with iron teeth, and a tail with a winch that it calls unique among Quebec mills. The water mill is a rectangular stone building of two and a half storeys with a stone chimney in a gable wall, restored in the 1980s; it keeps all its machinery, and the wooden dam and the water channel still exist. Its windows are placed unevenly because one side was the miller's lodging and the other the works. Whether visitors can go in was not checked.",
  "A windmill and a water mill on one island lot, both still able to grind.",
  "On chemin du Moulin at the west end of the island. A ferry is needed to reach the island (not checked). Who runs the mills and whether they are open were not checked (interior not checked). A lot is mapped on chemin du Moulin about 90 m north-west of the pin (OpenStreetMap; not checked on the ground).",
  [HP("Moulin à vent de L'Isle-aux-Coudres",4859),HP("Moulin à eau de L'Isle-aux-Coudres",4939)],
  th=[47.37322,-70.40006],thn="Lot on chemin du Moulin (OpenStreetMap)",brick='no',bcol='none',
  builder='Thomas Tremblay; Alexis Tremblay',archw="Canadian Register of Historic Places: Thomas Tremblay built the windmill for the Séminaire de Québec; Alexis Tremblay supervised the water mill's works"),

N('moulin-du-petit-sault-lisle-verte',"Moulin du Petit-Sault",'L’Isle-Verte','qc','industry','ruins',48.0578,-69.2894,'site','view','drive','','1823',
  "A stone flour mill of 1823 beside Route 132 in L'Isle-Verte, protected as a historic site in 1962. The Register says it is the oldest surviving flour mill in the Lower St. Lawrence region and one of the last between Rivière-du-Loup and Gaspé. It stands where an older mill was built in the middle of the 1700s, and in the 1800s a sawmill stood next to it, which made the spot an important industrial site.",
  "The Register describes a rectangular stone building of two and a half storeys under a gable roof that keeps its original size, foundations and stone walls. A photograph on Wikimedia Commons dated 18 May 2015 shows the roof partly fallen in and trees growing against the walls, and older photographs show a stone mill by a small waterfall, so its condition today was not checked and it may be unsafe. Inside not checked.",
  "The oldest flour mill left in the Bas-Saint-Laurent, by a waterfall and showing its age.",
  "Beside Route 132; owner and whether it is open were not checked. No parking lot is mapped within 1.5 km; look for a pull-off along the road.",
  [HP("Moulin du Petit-Sault",1729)],
  brick='no',bcol='none'),

N('maison-dumulon-rouyn-noranda',"Site historique de la Maison-Dumulon",'Rouyn-Noranda','qc','landmark','standing',48.2393,-79.0156,'exact','open','walk','','1923–1924',
  "Two one-storey log buildings put up in 1923 and 1924, the oldest buildings in Rouyn: a general store that was also the town's first post office, and the Dumulon family house, built back to back on a point of land in lac Osisko. The Register says Jos Dumulon (1873–1926) followed the prospectors into the Abitibi gold and copper rush and opened the first store and post office in Rouyn, facing the camp of Noranda Mines on the far shore of the lake; he and his sons ran a transport route from Ville-Marie to the lake. The family lived here from 1924 to 1973. The site was classified in 1978 and an archaeological site is tied to it.",
  "Two rectangular log buildings with low-pitched gable roofs, sitting on a point of land that runs into the lake. The Register records the present use as an exhibition centre; what is shown and the opening times were not checked.",
  "Rouyn's first store and post office, in logs on a lake point.",
  "On the shore of lac Osisko in Rouyn-Noranda. Who runs the site and when it is open were not checked. A lot is mapped on Place de la citoyenneté et de la coopération about 180 m south (OpenStreetMap; not checked on the ground).",
  [HP("Site historique de la Maison-Dumulon",6684)],
  th=[48.23771,-79.01606],thn="Lot on Place de la citoyenneté et de la coopération (OpenStreetMap)",brick='no',bcol='none',hours='?'),

N('eglise-odelltown-lacolle',"Église d'Odelltown (Odelltown United Church)",'Lacolle (Odelltown)','qc','worship','standing',45.0425,-73.3869,'exact','view','drive','','1823–1825',
  "A stone church of 1823 to 1825 in farmland near the American border, built by the architect-contractor John Graves, and the scene of the last battle of the rebellions of 1837 and 1838. On 9 November 1838 some 600 Patriotes under Robert Nelson, Médard Hébert and Charles Hindelang came toward Odelltown; about 200 loyal volunteers under Colonel Taylor and Lieutenant-Colonel Lewis Odell took shelter in the church, and the siege lasted a few hours until men from Caldwell's Manor arrived and the Patriotes fled. The site was classified in 1984.",
  "A plain rectangular Methodist-tradition church with cornice returns that suggest a pediment, a small bell turret on the front ridge, large side windows for reading Scripture, and pointed windows on the front that the Register thinks date from work in the 1860s. Behind it stands an L-shaped wooden stable of about 1845, big enough for a congregation's horses, which the Register calls one of the rare survivals of that custom. Inside not checked.",
  "A stone church that stood a siege in the 1838 rebellion, with its churchgoers' stable behind.",
  "On a rural road in Lacolle. Who owns it and whether it is open or holds services were not checked (interior not checked). No parking lot is mapped within 1.5 km.",
  [HP("Site historique de l'Église-d'Odelltown",9115)],
  brick='no',bcol='none',
  arch='John Graves',archw="Canadian Register of Historic Places: built 1823–1825 to the plans of the architect-contractor John Graves"),

N('manoir-rouville-campbell',"Manoir Rouville-Campbell",'Mont-Saint-Hilaire','qc','landmark','standing',45.5601,-73.2004,'exact','view','drive','','1853–1860',
  "A Tudor-style Gothic Revival manor built from 1853 to 1860 on the east bank of the Richelieu under Mont Saint-Hilaire, by the last seigneur of Rouville, Thomas Edmund Campbell. It swallowed the older seigneurial manor that Jean-Baptiste-René Hertel de Rouville built in 1832. The architect Frederick Lawford (1821–1866) modelled it on the Campbell family's ancestral home at Inverawe in Scotland. The Register says it shows the shift of the word \"manoir\" from a seigneur's house to a rich villa, and Campbell also set up a model farm on the estate.",
  "An irregular house of two and a half storeys with projecting bays, a roof of many angles, gables, mullioned and bay windows and very tall brick chimneys, some of them twisted. The front of the house is red brick in a photograph on Wikimedia Commons, and L-shaped stables in red brick repeat the style, and a delicate cast-iron colonnade runs along them. The grounds are gardens, lawns and woods. Inside not checked.",
  "A Scottish-style manor with twisted brick chimneys under Mont Saint-Hilaire.",
  "Whether the manor is private, a business or open to visitors was not checked; look from public ground. Mapped lots in Beloeil about 500 m west and north-west (OpenStreetMap; not checked on the ground).",
  [HP("Manoir Rouville-Campbell",5488)],
  th=[45.56058,-73.20679],thn="Lot on rue Ledoux, Beloeil (OpenStreetMap)",brick='yes',bcol='red',
  arch='Frederick Lawford',archw="Canadian Register of Historic Places: designed by the architect Frederick Lawford (1821–1866)"),

N('maison-johan-beetz',"Maison Johan-Beetz",'Baie-Johan-Beetz','qc','landmark','standing',50.289,-62.8058,'exact','view','drive','','1899',
  "A Second Empire house of 1899 on a rocky point in the Gulf of St. Lawrence at the mouth of the rivière Piashti, home of the Belgian aristocrat Johan Beetz (1874–1949). Trained in natural science and medicine, he came to Quebec in 1897, bought furs from trappers (against the Hudson's Bay Company), and from 1903 bred foxes, working out the silver fox breed; he joined the Paris firm Révillon Frères in 1910, left in 1922, and wrote a book on raising silver foxes in 1931. The village, called Piastre Baie until it became a municipality in 1968, took his name.",
  "A two-storey rectangular wooden house with clapboard, a red mansard roof on four slopes, a symmetrical front, a large gabled dormer over the main door, dentil-trimmed roof edges, and a veranda on three sides, with a side wing in the same shape. Inside not checked.",
  "A Second Empire house on a Gulf shore point, built by a Belgian fox breeder.",
  "In Baie-Johan-Beetz on the Côte-Nord, a long way along Route 138 (the road distance was not checked). Owner, opening and whether it is a museum were not checked (interior not checked). Lots are mapped on rue de l'Église about 180 m north-east and rue du Nord about 250 m north (OpenStreetMap; not checked on the ground). Register text read from an archived copy of November 2024.",
  [HP("Maison Johan-Beetz",9371)],
  th=[50.28972,-62.80355],thn="Lot on rue de l'Église (OpenStreetMap)",brick='no',bcol='none'),

N('phare-pilier-de-pierre',"Pilier-de-Pierre Lighthouse",'Saint-Jean-Port-Joli (Les Piliers)','qc','light','standing',47.2057,-70.3596,'exact','boat','boat','','1843',
  "A grey stone lighthouse of 1843 on the east side of a small group of islands, Les Piliers, in the St. Lawrence off Saint-Jean-Port-Joli. The Register ties it to the efforts before Confederation to make the river a safe route into the interior of Canada. It was designed by Charles Atherton and is a Recognized Federal Heritage Building (1988).",
  "A round stone tower 15.8 m (52 ft) high from base to vane, with a circular lantern. Two casement windows in arched openings are painted red; the ground floor held a store and the upper floors living rooms. It can be seen from the south shore; whether it can be visited was not checked.",
  "A stone river lighthouse of 1843 on a small island group.",
  "On an island in the river, so a boat is needed (how and when, and who owns it today, were not checked). The Register's listing covers only the tower's footprint. No parking lot is mapped on the shore within 1.5 km.",
  [HP("Lighthouse at Pilier-de-Pierre",10472)],
  brick='no',bcol='none',
  arch='Charles Atherton',archw="Canadian Register of Historic Places: Architect / Designer listed as Charles Atherton"),

N('poste-de-traite-lac-aux-allumettes',"Poste de traite du Lac-aux-Allumettes (Hudson's Bay Company post)",'Sheenboro','qc','landmark','standing',45.9519,-77.2708,'site','view','drive','','1828–c. 1880',
  "A fur-trading post begun in 1828 by the Hudson's Bay Company on a sandy beach of lac aux Allumettes on the Ottawa River, classified as a historic site in 1981. The Register says what is left is the only trace of the company's posts in the Outaouais. It was used mostly by Algonquins, who had a chapel and a cemetery here (opened about 1845); the surplus of the post's farm was sold. Better transport and settlers nearby led to its sale and closing in 1869, and a new general store and a hotel (the Pontiac) went up about 1880 when the place became a holiday centre. A registered archaeological site lies within the grounds.",
  "The grounds hold the wooden bourgeois's house (1845), the wooden chapel (1857), a brick general store of about 1880 with a two-storey body, gable roof and stone foundation, the former Hôtel Pontiac in wood (about 1880), outbuildings, the ruins of a forge, and the Algonquin cemetery, set among partly wooded ground. The original store is gone.",
  "The last Hudson's Bay Company post left in the Outaouais, with a ruined forge and a chapel.",
  "In Sheenboro, on the Ottawa River shore. Who owns and runs the site, and whether it is open, were not checked; treat it as look-from-outside until a manager says otherwise. No parking lot is mapped within 1.5 km.",
  [HP("Poste de traite du Lac-aux-Allumettes",9807)],
  brick='some'),

N('fort-jacques-cartier-manoir-allsopp',"Fort Jacques-Cartier and Manoir Allsopp",'Cap-Santé','qc','fort','traces',46.6733,-71.7514,'site','view','drive','forts','1759–1760',
  "The remains of a French field fort begun on 27 September 1759 on orders of François de Lévis, at the meeting of the rivière Jacques-Cartier and the St. Lawrence beside the chemin du Roy. It was the bridgehead of the French troops in the St. Lawrence valley between the surrender of Quebec and that of Montreal, and the British stormed it on 10 September 1760; after a short battle the garrison laid down its arms. A farmhouse of the mid-1700s nearby served in 1759 and 1760 as headquarters and hospital, and after 1830 it was the manor of the Allsopp family, lords of Jacques-Cartier and Auteuil, until seigneurial tenure ended in 1854. The site was classified in 1978.",
  "On the promontory the ground still shows hollows and humps where the works stood, mostly earth banks, with cannon platforms strengthened with wood or stone; the Register says clay was used even for the barracks walls. The manor is a one-and-a-half-storey stone house with a gable roof, covered in clapboard, with an annex on the north wall. An archaeological site is registered here.",
  "A hasty 1759 French earth fort and the farmhouse that was its hospital.",
  "On the chemin du Roy on a promontory in Cap-Santé. Who owns the site and whether it is open were not checked. The nearest mapped lots are about 600 to 900 m east (OpenStreetMap; not checked on the ground).",
  [HP("Site historique du Fort-Jacques-Cartier-et-du-Manoir-Allsopp",13634)],
  th=[46.67599,-71.74475],thn="Lot on rue Notre-Dame, Les Écureuils (OpenStreetMap)",brick='no',bcol='none'),

N('pont-fer-quebec-central-courcelles',"Voie ferrée et pont de fer du Quebec Central, Courcelles",'Courcelles','qc','rail','ruins',45.8716,-70.9842,'exact','view','walk','','1891–1894',
  "A short surviving piece of the Quebec Central Railway kept in a village park: about 460 m of steel rail and an iron bridge over the rivière aux Bluets, built between 1891 and 1894 and protected by the municipality in 1991. The line, begun in 1890 to link the Beauce with Lac-Mégantic, was opened officially in 1894 and carried mostly lumber-industry traffic. Some twenty houses grew up around the station by the early 1900s and Courcelles became a parish in 1903. Freight came until 1985 and the rails between Lac-Mégantic and Tring-Jonction were pulled up in 1991, leaving this section.",
  "Steel rails and a metal-truss bridge with a wooden deck and concrete foundations resting on granite abutments, running beside the public road in the village centre. Photographs on Wikimedia Commons show the bridge no longer in use and overgrown (captioned as a ruin), with a red caboose lettered Lambton Station and the old Moulin Bernier, a mill museum with its own Register listing, close by; the bridge's present condition was not checked.",
  "A saved stretch of the Quebec Central line, with its iron bridge, in a village park.",
  "The Register places it in a municipal park in the village centre (so look from the park or road); rules and hours were not checked. A lot is mapped on avenue Sainte-Marie about 490 m north-east (OpenStreetMap; not checked on the ground).",
  [HP("Voie ferrée et pont de fer du Quebec Central",9122)],
  th=[45.87557,-70.98147],thn="Lot on avenue Sainte-Marie (OpenStreetMap)",brick='no',bcol='none'),

N('chapelle-saint-bernard-mont-tremblant',"Chapelle Saint-Bernard, Mont-Tremblant",'Mont-Tremblant','qc','worship','standing',46.2105,-74.5878,'exact','view','drive','','1941–1942',
  "A small wooden chapel built in 1941 and 1942 at the foot of Mont Tremblant by the family of the Philadelphia millionaire Joseph Bondurant Ryan, who founded the ski resort in 1938 and opened a hotel in 1939. It is dedicated to Saint Bernard, patron of skiers, and was a copy of the small parish churches of about 1700 on the Île d'Orléans, probably drawn by a New York architect. Each Sunday after Mass the priest blessed the skiers gathered outside, in French and in English. Ryan's widow gave it to the parish in 1965, on condition that a family graveyard be made nearby. The town cited it as a historic monument in 1988.",
  "A rectangular nave ending in a flat east end, a steep gable roof with upturned eaves, a bell turret on the front ridge, an arched door and a round window in the front, and vertical board siding, on a lot planted with conifers. Inside not checked.",
  "A ski-resort chapel built to look like a 1700s Île d'Orléans church.",
  "In the Mont-Tremblant resort area; the parish owns it. Whether it opens or holds services was not checked (interior not checked). Resort lots are mapped within 130 to 190 m, but who may use them and any fee were not checked (OpenStreetMap).",
  [HP("Chapelle Saint-Bernard",13268)],
  th=[46.20881,-74.58657],thn="Resort lot P8, chemin des Voyageurs (OpenStreetMap)",brick='no',bcol='none'),
]

PIN_NOTES={
'grange-ronde-stanley-holmes':"The Register's point fell about 70 m south-east of the farm buildings, so the pin was moved onto the round, pink-roofed barn seen on the aerial.",
'pont-couvert-mcvetty-mckerry':"The Register's point was in the trees about 130 m south-east of the road crossing, so the pin was moved onto the covered bridge seen on the aerial.",
'moulins-isle-aux-coudres':"Register coordinate for the windmill; the water mill is a few metres away on the same lot.",
'moulin-du-petit-sault-lisle-verte':"Register and Wikipedia coordinate beside Route 132; the mill could not be told apart under the trees on the aerial, so the pin marks the site.",
'maison-dumulon-rouyn-noranda':"Register coordinate, on the point of land in lac Osisko.",
'eglise-odelltown-lacolle':"Register coordinate for the church.",
'manoir-rouville-campbell':"Register coordinate for the manor.",
'maison-johan-beetz':"Register coordinate for the house on its rocky point.",
'phare-pilier-de-pierre':"Register and Wikipedia coordinate for the tower on the islands.",
'poste-de-traite-lac-aux-allumettes':"Register coordinate for the whole trading post; the pin marks the site.",
'fort-jacques-cartier-manoir-allsopp':"Register coordinate for the fort and manor; the pin marks the site.",
'pont-fer-quebec-central-courcelles':"Register coordinate for the rail section and its bridge.",
'chapelle-saint-bernard-mont-tremblant':"Register coordinate for the chapel.",
}
