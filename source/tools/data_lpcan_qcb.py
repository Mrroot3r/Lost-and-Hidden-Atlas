# National Historic Sites of Canada in the rest of Quebec, outside Montreal and Quebec City: the ones the Atlas lacked.
# Read: French and English Wikipedia, the Canadian Register of Historic Places, Parks Canada, Environment Canada's Cap Tourmente
# page, and the pages of A.C. Davie, the Musee maritime de Charlevoix, Maison Chapais, Manoir Le Boutillier, the Jardins de
# Metis and the City of Saguenay. Nothing was seen on the ground.
from data_b import N
from data_ma import W

def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
def FR(t,u): return ['French Wikipedia: '+t,'https://fr.wikipedia.org/wiki/'+u]
LISTE=W('List of National Historic Sites of Canada in Quebec')

BATCH={'key':'lpcan_qcb','label':'National Historic Sites, Quebec (2)','added':'2026-12-23 01:47'}

PLACES=[
N('gare-acton-vale','Gare d\'Acton Vale (Grand Trunk station)','Acton Vale','qc','rail','standing',45.64830,-72.56391,'exact','open','drive','stations','1900',
  'A small-town station the Grand Trunk Railway put up in 1900 on its Montreal to Portland line, dressed well above its size, with a turret, a dormer and a bellcast roof that flares out at the eaves. It became a National Historic Site in 1976 and closed as a station in 1994.',
  look='The turret and the flared roof, beside a track that is still in place. Inside it is a tourist office and exhibition centre; how much of the old station survives indoors was not checked.',
  hook='A turreted little station on the line to Portland, Maine.',
  accn='960 rue Boulay, by the town hall. Wikipedia says it serves as the town\'s tourist office and exhibition centre; no page with its hours was read. The aerial shows public-looking lots on both sides of the track; parking rules not checked.',
  links=[W('Acton Vale railway station'),FR('Gare d\'Acton Vale','Gare_d%27Acton_Vale'),LISTE],brick='?',hours='?',
  arch='Grand Trunk Railway',archw='French Wikipedia names the Grand Trunk company as architect'),

N('rue-des-ursulines-trois-rivieres','Rue des Ursulines (Trois-Rivières Historical Complex)','Trois-Rivières','qc','town','standing',46.34382,-72.53718,'exact','view','walk','','1699–1829',
  'The oldest street in Trois-Rivières, open since 1650, with five buildings that together make a National Historic Site: the Ursuline convent, the Récollet friary and church, and the De Gannes and Hertel de la Fresnière houses. The convent was begun in 1699 and has kept its original walls through fires in 1752 and 1806. Georges de Gannes, a French officer, built his house about 1756 meaning to end his days in it; the British victory sent him back to France in 1761. The fire of June 22, 1908 destroyed the south-west of the old town.',
  look='Walk the block from the convent at number 734 to the De Gannes house at 834, where the pin is. The convent carries a sundial with the Latin motto "Dies sicut umbra", the days are like a shadow. The Manoir de Tonnancour at 864 and the Place d\'Armes are just beyond. Interiors not checked.',
  hook='One street of New France that the big fire missed.',
  accn='A public street in the old town; look at the houses from the sidewalk. The last 56 nuns left the convent in July 2019 and the city accepted it as a gift in May 2022. The Musée des Ursulines is at number 734; its hours were not read. Parking not checked.',
  links=[FR('Rue des Ursulines','Rue_des_Ursulines_(Trois-Rivi%C3%A8res)'),FR('Vieux-Trois-Rivières','Vieux-Trois-Rivi%C3%A8res'),FR('Maison Georges-De Gannes','Maison_Georges-De_Gannes'),FR('Monastère des Ursulines','Monast%C3%A8re_des_Ursulines_de_Trois-Rivi%C3%A8res'),LISTE],brick='?',
  apart='maison-hertel-de-la-fresniere: this is the street as a whole, that is one house on it; saint-james-trois-rivieres: this is the street as a whole, that is the friars\' church on it'),

N('louis-s-st-laurent-compton','Louis S. St. Laurent birthplace and general store','Compton','qc','house','standing',45.24208,-71.82622,'exact','open','drive','','1839–1908',
  'The village house where Louis St. Laurent, Canada\'s twelfth prime minister, was born, and the general store his father kept in front of it. The family put the property together in 1881 and 1908, and St. Laurent kept his share until 1971. Parks Canada took it over in 1975 and opened it in 1982.',
  look='The wooden store stands at the street with the L-shaped wooden house set back behind it under big trees. Look for the warehouse, a small square shed built between 1885 and 1900 and the 1936 shelter for the weigh scale. Inside are the store, the family rooms and a sound-and-light show in the warehouse.',
  hook='A prime minister\'s childhood home, with his father\'s store out front.',
  accn='Parks Canada national historic site, 6790 route Louis-S.-St-Laurent, on the village main street. Open in summer only. The hours page that could be read gave the 2024 season, so check Parks Canada before you go. Fee and parking not checked.',
  links=[HP('Louis S. St. Laurent National Historic Site',7637),['Parks Canada: hours','https://parks.canada.ca/lhn-nhs/qc/stlaurent/visit/heures-hours'],FR('Lieu historique national Louis-S.-St-Laurent','Lieu_historique_national_Louis-S.-St-Laurent')],brick='?',
  hours='2024 season: Wednesday to Sunday and holidays 10 a.m. to 5 p.m., June 15 to September 2; later years not read'),

N('maison-page-rinfret-cap-sante','Maison Pagé-Rinfret (Maison Beaudry)','Cap-Santé','qc','house','standing',46.67174,-71.78364,'exact','view','drive','','1720–1803',
  'A house of New France built the old way: upright timbers with grooves cut in them, and planks slid into the grooves to make the wall. François Pagé-Rinfret built it in the 18th century on a rise above the St. Lawrence. The list of historic sites gives 1720; the Canadian Register gives a span of 1720 to 1803.',
  look='A long, low house with a steep gable roof that kicks out slightly over the front, tin plate on the south side, dormers and chimneys set in the slope, clapboard walls and a rubble stone foundation. Some of the original casement windows survive with cast iron hinges.',
  hook='Walls of planks slotted between grooved posts, still standing after two centuries.',
  accn='66 rue du Roy, in the village. No page read says who owns it or that it opens to visitors: treat it as a private home and look from the street. No parking was found.',
  links=[HP('Pagé - Rinfret House / Beaudry House',12893),LISTE],conf='mixed',brick='?',
  builder='François Pagé-Rinfret',archw='Canadian Register of Historic Places names François Pagé - Rinfret as builder'),

N('chapelle-sainte-anne-neuville','Chapelle de procession Sainte-Anne','Neuville','qc','worship','standing',46.69889,-71.58250,'area','view','walk','','c. 1830',
  'A processional chapel: a small roadside church where the parish walks in procession on feast days. This one, built about 1830 in place of a chapel of 1697, is unusually large for its kind and is still used for Corpus Christi and the novena to Saint Anne. The seigneur Eugène Larue and three other people are buried in it.',
  look='Rubblestone walls, a wood shingle roof with flared eaves, a high belltower in three stages, round-arched openings with a fan-shaped wooden light over the door, and round stone steps. The Register says the first furnishings are well kept inside: plaster walls, wood floor, altar and rail.',
  hook='A stone chapel made for walking to.',
  accn='660 rue des Érables, a short walk east of the parish church. Owner and opening were not found; look from the road. The pin marks the address, not the chapel itself, which could not be picked out under the trees.',
  links=[HP('Sainte-Anne Processional Chapel',12910),FR('Chapelle de procession Sainte-Anne','Chapelle_Sainte-Anne_(Neuville)')],brick='?'),

N('gare-intercoloniale-levis','Gare de Lévis (Intercolonial Railway terminus)','Lévis','qc','rail','standing',46.81036,-71.18718,'exact','open','walk','stations','1864',
  'Built in 1864 as the Halle Lauzon, with a public market of 17 stalls downstairs and the town hall upstairs. The Intercolonial Railway bought it in 1884 and made it the Quebec end of the line from Halifax. Trains came until 1998 and ferry passengers used it until a new terminal opened in 2015.',
  look='A long two-storey block, 109 by 46 feet (33 by 14 m), under a hipped roof with hipped dormers at each end and rows of windows with shallow arches. It stands alone between the ferry terminal and the bus loop. How much of the old inside survives was not checked.',
  hook='Market, town hall, railway terminus, ferry station: one building, four lives.',
  accn='At the Quai Paquet, beside the Quebec ferry. French Wikipedia says it has been a tourist information centre since 2015; its hours were not read. The old rail bed along the river is a path. Sources disagree on the walls: French Wikipedia says brick, the list of historic sites says stone.',
  links=[FR('Gare de Lévis','Gare_de_L%C3%A9vis'),LISTE],conf='mixed',brick='?',hours='?'),

N('chantier-ac-davie-levis','Chantier maritime A.C. Davie (Davie shipyard)','Lévis','qc','industry','standing',46.81402,-71.18543,'exact','open','walk','','1829–1989',
  'A yard that repaired wooden ships for 160 years. George Taylor and his son-in-law, Captain Allison Davie, bought the shore in 1829 and hauled out their first ship, the brig Rosalind, in June 1833. When Davie drowned in 1836 his widow Elizabeth, pregnant with their ninth child, took over the yard. In the 1960s it built the copy of Jacques Cartier\'s ship Grande Hermine for Expo 67.',
  look='The heavy timbers of the slipway still lie in rows on the shore, beside the riverside path. The yard\'s own page calls it the first in Canada and counts five historic buildings, among them the family house of 1832 across the road.',
  hook='Run from 1836 by a widow with her ninth child on the way.',
  accn='6210 rue Saint-Laurent, Lévis, a national historic site open as a museum. Free, with a suggested $5; hours from its own page. Outside the season, by reservation from May 15 to October 15. Parking not checked.',
  links=[['Chantier A.C. Davie: visits','https://acdavie.com/'],FR('Chantier maritime A.C. Davie','Chantier_maritime_A.C._Davie'),W('Davie Shipbuilding')],brick='?',
  hours='2027: Wednesday to Sunday 10:30 a.m. to 5 p.m., June 2 to August 29; Saturday and Sunday to October 3'),

N('poste-de-traite-chicoutimi','Poste de traite de Chicoutimi (Old Chicoutimi Trading Post)','Saguenay (Chicoutimi)','qc','landmark','traces',48.42870,-71.07562,'site','open','walk','','1676–1842',
  'The fur trade capital of the King\'s Domain, on a granite knoll where the Chicoutimi River meets the Saguenay. Traders had a house here by 1671; in 1676 the post, a warehouse and the mission chapel of Saint-François-Xavier went up in about two months. In 1684, by French Wikipedia\'s account, it shipped more furs than all the rest of Canada together. The Hudson\'s Bay Company\'s lease ran out in 1842 and the town began.',
  look='The buildings are gone. What there is to see is in the ground: archaeological remains that the city says are visible on the grounds, on a wooded river bank. Indigenous people camped and traded here long before the post.',
  hook='The spot that once out-traded the rest of Canada, now being dug up.',
  accn='A heritage site beside boulevard du Saguenay Ouest, on the west bank of the Chicoutimi River. For the town\'s 350th anniversary in summer 2026 the city announced free guided tours with archaeologists at work, in what it called the last dig. Later seasons were not known. Parking not checked. Take nothing from the ground.',
  links=[['City of Saguenay: 2026 programme at the trading post (PDF)','https://ville.saguenay.ca/files/medias/communiques/2026/260611-Communiqu%C3%A9-Programmation-Poste-de-Traite-de-Chicoutimi.pdf'],FR('Chicoutimi','Chicoutimi'),LISTE],brick='?',
  hours='Summer 2026: guided tours at 9, 11, 1:30 and 2:30, daily June 21 to 28, then Thursday to Sunday to the end of August; later years not read'),

N('seigneurie-ile-orleans','Île d\'Orléans (the old seigneury)','Sainte-Famille-de-l\'Île-d\'Orléans','qc','town','standing',46.97279,-70.96319,'area','view','drive','','1636–',
  'An island of six villages just below Quebec City, granted as a seigneury in 1636 and still laid out that way: long narrow fields running back from the water, and one road, the chemin Royal, that circles it past every parish church. The British occupied and sacked it in the summer of 1759 and only a few houses were spared, among them the Manoir Mauvide-Genest and Maison Drouin. More than 600 of its buildings are counted as heritage by the province.',
  look='Drive the loop, about 42 miles (67 km) of shore. Fieldstone houses stand close to the road; the Register names Maison Morency-Demers, Imbeau, Poitras, Drouin and Gendreau. The church of Saint-Pierre dates from 1717 and that of Sainte-Famille from 1743 to 1747. The pin is at Sainte-Famille, founded in 1661.',
  hook='A French seigneury you can drive around in an afternoon.',
  accn='Public roads, reached by the bridge from Beauport on Route 368. Most of the old houses are private homes: look from the road. The churches, the manor and Maison Drouin have pages of their own here, with their hours where known.',
  links=[HP('Île d\'Orléans Seigneury',13574),FR('Île d\'Orléans','%C3%8Ele_d%27Orl%C3%A9ans')],brick='?'),

N('petite-ferme-cap-tourmente','La Petite-Ferme du cap Tourmente','Saint-Joachim','qc','house','standing',47.06571,-70.79403,'exact','open','walk','','c. 1667; 1760',
  'Champlain set up a farm here in 1626 to feed Quebec, in thatched, half-timbered buildings like those of Normandy. The Kirke brothers\' men burned it in July 1628 to starve the town. The Quebec Seminary farmed the land from the 1660s to 1969. Its farmhouse is dated about 1667 in one account; another says Wolfe\'s soldiers burned the farm in 1759 and it was rebuilt in 1760.',
  look='A long, low farmhouse on the flats under the cape, now the office of the bird reserve, with cliff swallows nesting on the farm buildings. Nearby is the little Maison des Français, all that is left of a second farm, built between 1750 and 1752. In spring and fall tens of thousands of snow geese land on the marsh.',
  hook='The farm that fed Champlain\'s Quebec, and was burned for it.',
  accn='In the Cap Tourmente National Wildlife Area, 570 chemin du Cap-Tourmente, run by the Canadian Wildlife Service. Adults $6, children under 12 free. See the house from outside; whether anyone may go in was not checked. Hours from the reserve\'s own page.',
  links=[FR('Petite-Ferme du cap Tourmente','Petite-Ferme_du_cap_Tourmente'),W('Cap Tourmente National Wildlife Area'),['Cap Tourmente National Wildlife Area: hours and fees','https://www.canada.ca/en/environment-climate-change/services/national-wildlife-areas/locations/cap-tourmente.html']],conf='mixed',
  th=[47.06616,-70.79336],thn='Reserve parking lot (OpenStreetMap)',brick='?',
  hours='April 1 to November 1: daily 8:30 a.m. to 5 p.m.; shorter in winter, weekdays only mid-November to mid-December, closed December 19 to January 5 (2026-27)'),

N('chantier-maritime-saint-joseph-de-la-rive','Saint-Joseph-de-la-Rive shipyard (Musée maritime de Charlevoix)','Les Éboulements (Saint-Joseph-de-la-Rive)','qc','industry','standing',47.45614,-70.36250,'exact','open','drive','','1946–1973',
  'The winter berth of the St. Lawrence schooners, the wooden "goélettes" that carried goods along the coast. From 1946 the yard could haul out as many as 30 of them on a wheeled cradle of heavy timbers pulled by a diesel winch. It shut in 1973. A fire in 1998 destroyed three of the boats kept here.',
  look='Three schooners stand in the yard: the Jean-Yvan, the Saint-André and the Marie-Clarisse, protected in an $8.6 million project from 2022 to 2024. The sawmill, the workshop with its winch and the machinery that moved the ships are all here, at the foot of a steep hill.',
  hook='Wooden cargo schooners, high and dry on the river bank.',
  accn='The Musée maritime de Charlevoix, 305 rue de l\'Église. Season from its own page; tickets are sold, and the price was not read. A 4 km trail climbs into the museum\'s forest. Parking not checked.',
  links=[['Musée maritime de Charlevoix: about','https://museemaritime.com/about-the-museum/?lang=en'],HP('Saint-Joseph-de-la-Rive Shipyard',13961)],brick='?',
  hours='2026: daily 9:30 a.m. to 5:30 p.m., May 14 to October 12'),

N('la-malbaie-villegiature','La Malbaie summer colony (Pointe-au-Pic)','La Malbaie','qc','town','standing',47.62753,-70.14474,'area','view','drive','','1850s–1930',
  'One of the oldest summer resorts in Canada. Steamboats landed at the Pointe-au-Pic wharf from 1853, and between about 1880 and 1930 wealthy Canadians and Americans built wooden villas along five miles (8 km) of hillside above the St. Lawrence. The Register names one contractor, Jean-Charles Warren, as the builder of villas here. The grand hotel, the wooden Manoir Richelieu of 1899, burned to the ground on September 12, 1928, and was rebuilt over the next winter in concrete made to look like a château.',
  look='The big summer houses cluster on the chemin des Falaises, with wide verandas, broad roofs full of dormers and decorated shutters. The Manoir Richelieu stands on its cliff nearby; indoors, by the Register, its concrete girders are finished to pass for wooden beams.',
  hook='A hillside of wooden villas, and a château with fake wooden beams.',
  accn='Public streets. Treat the villas as private homes and look from the road. The Manoir Richelieu is a working hotel run by Fairmont. The pin is a point on the chemin des Falaises, not one house. Parking not checked.',
  links=[HP('La Malbaie Historic District',16521),FR('Manoir Richelieu','Manoir_Richelieu'),FR('La Malbaie','La_Malbaie')],brick='?'),

N('maison-chapais-saint-denis','Maison Chapais','Saint-Denis-De La Bouteillerie','qc','house','standing',47.50333,-69.93756,'exact','open','drive','','1832–1834',
  'A merchant\'s house of 26 rooms in a village of a few streets, built for Jean-Charles Chapais, who founded the parish and became one of the Fathers of Confederation. His son Thomas, a historian, newspaper owner and politician, lived here after him.',
  look='Clapboard walls and a red roof that sweeps out over a gallery running round the first floor, with a pair of curved staircases up to it and a columned door in the middle. The Register praises the woodwork inside, the pine ceilings and partitions, and a stone fireplace at the centre.',
  hook='Twenty-six rooms and two curling staircases, in a small river village.',
  accn='2 route 132 Est, by the church. A house museum shown by guided tour: adults $12, students $8, ages 6 to 17 $5 (its own page). It was closed for the whole 2026 season. Call before you go. Parking not checked.',
  links=[['Maison Chapais: visits','https://www.maisonchapais.com/'],HP('Chapais House',12285),FR('Maison Chapais','Maison_Chapais')],brick='?',
  hours='Closed for the 2026 season; its page says it reopens in spring 2027. Shown by guided tour'),

N('les-rochers-macdonald-riviere-du-loup','Les Rochers (Sir John A. Macdonald\'s summer house)','Rivière-du-Loup','qc','house','standing',47.81282,-69.57541,'exact','view','drive','','1850 or c. 1880',
  'This was the summer house of Canada\'s first prime minister. His family came to the Saint-Patrice shore for 14 summers between 1871 and 1890; Lady Macdonald bought the house in 1882 and named it Les Rochers, the rocks. Parks Canada says talks here helped shape the western railway and the handling of the Riel case.',
  look='A long covered veranda and big shuttered windows, on a rocky inlet looking out over the St. Lawrence. Parks Canada dates it to 1850, French Wikipedia to about 1880. Interior not checked.',
  hook='Where Canada\'s first prime minister spent his summers.',
  accn='336 rue Fraser, in the old Saint-Patrice quarter, west of the town centre. Parks Canada calls it well kept by its owners and names no visiting hours; look from the road. No parking was found.',
  links=[['Parks Canada: Summer Residence of Sir John A. Macdonald','https://www.canada.ca/en/parks-canada/news/2017/06/the_government_ofcanadarecognizesthenationalhistoricimportanceof2.html'],['Community Stories: Villa Les Rochers','https://www.communitystories.ca/v2/les-rochers'],FR('Maison John-A.-MacDonald','Maison_John-A.-MacDonald')],conf='mixed',brick='?'),

N('hotel-de-ville-riviere-du-loup','Hôtel de ville de Rivière-du-Loup','Rivière-du-Loup','qc','gov','standing',47.83579,-69.53666,'exact','view','walk','','1916',
  'A red-brick town hall with a clock tower, built in the middle of the First World War on the foundations of the public market, which had burned in 1910. The tower and its clock were not in the first plan and were added to it. Georges Ouimet designed it, and it borrows from both the Second Empire style and the Arts and Crafts movement.',
  look='A square clock tower over a grand central door, brick corner blocks, a stone entablature and deep eaves. It was enlarged in 1972 and 1973. Interior not checked.',
  hook='The clock tower was an afterthought.',
  accn='189 rue Lafontaine, on the corner of rue de l\'Hôtel-de-Ville. Owned by the city and still its town hall; office hours not read. There is a lot behind it; who may use it was not checked.',
  links=[HP('Rivière-du-Loup Town Hall',12725),W('Rivière-du-Loup Town Hall'),FR('Hôtel de ville de Rivière-du-Loup','H%C3%B4tel_de_ville_de_Rivi%C3%A8re-du-Loup')],brick='yes',bcol='red',
  arch='Georges Ouimet',builder='Lachance et Fils',archw='Canadian Register of Historic Places: architect "Georges Ouimet", builder "Lachance et Fils"'),

N('fours-basques-ile-aux-basques','Basque whale-oil ovens, Île aux Basques','Notre-Dame-des-Neiges (off Trois-Pistoles)','qc','industry','ruins',48.14626,-69.24148,'area','open','boat','','c. 1580–1637',
  'Basque whalers crossed from Europe to this small island in the summers between about 1580 and 1637 to boil whale and seal fat into lamp oil. They worked at three places on the island and left their stone ovens behind, along with glass beads and harpoons from their trade with Indigenous people, who had been coming here since about 1500 BC.',
  look='The remains of several ovens, three of them restored for visitors, on about a mile (2 km) of trails. The society that keeps the island also rents out cabins.',
  hook='European ovens on a Canadian island from before there was a Quebec.',
  accn='The Société Provancher has kept the island as a bird sanctuary since 1929. The only way over is its boat from Trois-Pistoles in summer, with guided visits; book ahead. This year\'s sailings were not read. The pin is on the Anse à la Baleine side of the island; the exact spots of the ovens were not found.',
  links=[W('Île aux Basques'),FR('Île aux Basques','%C3%8Ele_aux_Basques'),['BaladoDiscovery: tour of the island','https://baladodiscovery.com/circuits/1286'],LISTE],brick='?',hours='?'),

N('villa-estevan-jardins-de-metis','Jardins de Métis and Villa Estevan (Reford Gardens)','Grand-Métis','qc','mansion','standing',48.63019,-68.12892,'exact','open','walk','','1887; 1926–1958',
  'George Stephen, a founder of the Canadian Pacific Railway and its president, had this big fishing lodge built in the summer of 1887 and named it for the code word he used in secret telegrams. His niece Elsie Reford took up gardening when her doctor, after an operation, suggested it as less tiring than fishing. From 1926 to 1958 she turned the fishing camp into gardens that hold about 3,000 kinds of plants, some of which grow nowhere else in Canada.',
  look='The villa stands at the end of the gardens, enlarged in 1926 and restored in 2002 and 2003, with a museum upstairs in the family\'s and servants\' rooms and a restaurant. Blue Himalayan poppies grow here.',
  hook='A railway baron\'s fishing camp named after a secret code word.',
  accn='A public garden on the river at Grand-Métis, about halfway between Rimouski and Matane. Paid entry; the price was not read. The villa\'s museum is reached only by stairs. Visitor lot on site. Dates and hours from the gardens\' own page.',
  links=[['Jardins de Métis: visiting','https://jardinsdemetis.com/visitez/'],FR('Villa Estevan','Villa_Estevan'),W('Jardins de Métis')],
  th=[48.62839,-68.12638],thn='Jardins de Métis lot (OpenStreetMap)',brick='?',
  hours='2027: daily 9 a.m. to 6 p.m., May 29 to October 3; ticket office closes at 5',
  arch='William Tutin Thomas; Galt Durnford',builder='Simon Peters',archw='French Wikipedia: Stephen asked his architect William Tutin Thomas for the house, built by the contractor Simon Peters; enlarged in 1926 to plans by Galt Durnford'),

N('manoir-le-boutillier-gaspe','Manoir Le Boutillier','Gaspé (L\'Anse-au-Griffon)','qc','mansion','standing',48.93227,-64.30175,'exact','open','drive','','1850–1860',
  'The house and place of business of John Le Boutillier, a merchant and politician who dried and salted cod on this shore. It stands on an open field looking over the village.',
  look='Two and a half storeys of wood cladding under a gable roof with dormers, a big railed gallery and a front door with a fanlight. Inside, the first plan is intact: pine plank floors, walls and partitions, fine carving and a large central spiral staircase. An old barn stands beside it.',
  hook='A house built on salt cod.',
  accn='578 boulevard du Griffon, near Forillon National Park. A museum with guides in period costume. Its season, hours and prices were not on the pages that could be read; ask first. The aerial shows a gravel lot behind the house.',
  links=[['Manoir Le Boutillier','https://en.manoirleboutillier.ca/'],HP('Le Boutillier Manor',13303)],brick='?',hours='?'),
]

PIN_NOTES={
'gare-acton-vale':"OpenStreetMap building by the track, moved onto the roof of the station as the aerial shows it.",
'rue-des-ursulines-trois-rivieres':"OpenStreetMap outline of Maison Georges-De Gannes, 834 rue des Ursulines, in the middle of the block.",
'louis-s-st-laurent-compton':"OpenStreetMap building for the site, moved onto the store at the street as the aerial shows it.",
'maison-page-rinfret-cap-sante':"Coordinate of the French list of heritage places for 66 rue du Roy; the aerial shows a long dark-roofed house with dormers there.",
'chapelle-sainte-anne-neuville':"Wikipedia's coordinate, which is also the mapped address 660 rue des Érables; the aerial shows trees there and the chapel could not be told apart from the houses.",
'gare-intercoloniale-levis':"OpenStreetMap building named Ancienne gare fluviale, moved onto the middle of the hipped roof on the aerial.",
'chantier-ac-davie-levis':"The timbers of the slipway, plain on the aerial, across the road from the buildings OpenStreetMap names as the site.",
'poste-de-traite-chicoutimi':"OpenStreetMap archaeological site of that name; the aerial shows a wooded river bank with a path.",
'seigneurie-ile-orleans':"A point on the chemin Royal in Sainte-Famille, to stand for the whole island.",
'petite-ferme-cap-tourmente':"OpenStreetMap building named Petite-Ferme, moved onto the roof of the long farmhouse on the aerial.",
'chantier-maritime-saint-joseph-de-la-rive':"The yard between the schooners, which show plainly on the aerial.",
'la-malbaie-villegiature':"A point on the chemin des Falaises from OpenStreetMap; it stands for a strip five miles long.",
'maison-chapais-saint-denis':"Address 2 route 132 Est, moved onto the red roof at the corner on the aerial.",
'les-rochers-macdonald-riviere-du-loup':"Address 336 rue Fraser from the French list of heritage places, moved onto the house on the river side of the road.",
'hotel-de-ville-riviere-du-loup':"OpenStreetMap town hall, moved onto the middle of the roof on the aerial.",
'fours-basques-ile-aux-basques':"A stop of the island's audio tour in OpenStreetMap, on the Anse à la Baleine; the ovens do not show on the aerial.",
'villa-estevan-jardins-de-metis':"OpenStreetMap building named Villa Estevan; the big roof is plain on the aerial.",
'manoir-le-boutillier-gaspe':"OpenStreetMap building named Manoir Le Boutillier, moved onto the middle of the roof on the aerial.",
}
