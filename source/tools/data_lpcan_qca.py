# National Historic Sites of Canada in western Quebec and round Montreal, from Wikipedia's list for the province.
# Read from English and French Wikipedia, the Canadian Register of Historic Places, Parks Canada's Directory of Federal
# Heritage Designations, two marker transcriptions, and the pages of the National Capital Commission, the Cité de l'Or,
# the Kateri shrine, Parks Canada's two sites, Public Services and Procurement Canada and the Valleyfield diocese.
from data_b import N
from data_ma import W

def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
def PC(t,i): return ['Parks Canada, Directory of Federal Heritage Designations: '+t,'https://pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=%d'%i]
def FR(t,u): return ['Wikipédia: '+t,'https://fr.wikipedia.org/wiki/'+u]
LISTE=W('List of National Historic Sites of Canada in Quebec')

BATCH={'key':'lpcan_qca','label':'National Historic Sites, Quebec (1)','added':'2026-12-23 01:47'}

PLACES=[
N('dispensaire-de-la-garde-la-corne','Dispensaire de la Garde','La Corne','qc','inst','standing',48.35627,-77.99623,'exact','open','drive','','1930s',
  'The nurse in charge here was also the midwife, the office clerk and at times the vet. Gertrude Duchemin worked for 40 years as the colony nurse of this Abitibi settlement, far from any town. It is one of the best preserved of the 174 nursing stations Quebec created between 1932 and 1975 for places too far from a doctor.',
  look='Two wooden buildings beside the main road. Inside, by the regional tourist office\'s page, are the treatment room and medical cabinet, a living room set in the 1940s, a kitchen set in the 1960s and a veranda.',
  hook='One nurse, 40 years, and patients that were sometimes animals.',
  accn='At 339 route 111, with free parking (regional tourist office page). It is a museum with tours in French, by booking. That page gave a 2026 season from June 7 to early September and no daily hours; visits out of season may be possible on request. Call 819-799-2181 first. The museum\'s own page was not read.',
  links=[['Tourisme Abitibi-Témiscamingue: Le Dispensaire de la Garde de La Corne','https://abitibi-temiscamingue.org/en/attractions/le-dispensaire-de-la-garde-de-la-corne-lieu-historique-national/'],LISTE],
  conf='mixed',th=None,thn=None,brick='no',hours='?'),

N('mine-lamaque-cite-de-l-or-val-dor','Old Lamaque Mine (La Cité de l\'Or)','Val-d\'Or','qc','industry','standing',48.09397,-77.76500,'exact','open','drive','','1934–1985',
  'Two headframes still stand over a gold mine that built a town. The Lamaque company put up its plant between 1934 and 1938 and dug gold here from 1935 to 1985. When the buildings started coming down in 1993, people in Val-d\'Or rallied to keep the rest, and the city bought them for the group that looks after the miners\' village. Visitors now go 300 feet (91 m) down into the old workings, and a bicycle race has used the tunnel and its 17 percent ramp as a time trial.',
  look='Headframes number 6 and 7, one painted yellow and one white over a red-roofed hall, with the plain mine buildings of the 1930s round them. Old machines and tools are shown underground. The log-house village the company built for its miners is a short walk west.',
  hook='A bicycle race has been run up out of this gold mine.',
  accn='Run by the Cité de l\'Or as a museum, off avenue Perreault. Underground visits are by guided tour, in summer only: its schedule page gave dates that disagree with each other (tours from June 20 to about the end of August 2026), so call 819-825-1274 before driving. Fees and rules for going underground were not on the page read.',
  links=[W("Cité de l'Or"),FR("Cité de l'Or","Cit%C3%A9_de_l%27Or"),["La Cité de l'Or: schedule",'https://www.citedelor.com/en/page/index.cfm?PageID=21']],
  conf='mixed',th=[48.09451,-77.76682],thn='Lot on avenue Perreault (OpenStreetMap)',brick='?',hours='Museum in summer: daily 9 a.m. to 5 p.m. to mid-September, then Thursday to Sunday to early October (2026); mine tours in summer'),

N('first-geodetic-survey-station-chelsea','First Geodetic Survey Station (King Mountain)','Chelsea','qc','curio','standing',45.48907,-75.86255,'exact','public','hike','','1905',
  'The careful measuring of Canada began on this rock. In the summer of 1905 C. A. Bigger had the first triangulation station put up here, on a hill that could be seen from the government observatory in Ottawa and from other points around. The tower that carried it is gone. What is left is a survey bolt of copper set in cement, with letters on its top. The National Capital Commission\'s sign on the spot says 1909 instead.',
  look='A small cairn and the bolt, on bare rock at the top of King Mountain with a lookout beside it. The summit is 1,129 feet (344 m) up.',
  hook='The measuring of Canada starts at a copper bolt on this hill.',
  accn='In Gatineau Park, looked after by the National Capital Commission. The King Mountain Trail is 1.9 km and starts beside its own free parking lot off the Gatineau Parkway. No dogs or other pets. Cars can get there from May to the end of October; in winter the trail is kept for skiers (the Commission\'s page).',
  links=[PC('First Geodetic Survey Station',624),['National Capital Commission: King Mountain','https://ncc-ccn.gc.ca/places/king-mountain'],['Historical Marker Database: First Geodetic Survey Station','https://www.hmdb.org/m.asp?m=286617']],
  conf='mixed',th=[45.49210,-75.86180],thn='King Mountain parking lot',brick='no',hours='Trail May to October, when the parkway is open'),

N('sir-wilfrid-laurier-house-saint-lin-laurentides','Sir Wilfrid Laurier National Historic Site','Saint-Lin-Laurentides','qc','house','standing',45.85251,-73.75772,'exact','open','drive','','1870',
  'The government bought the wrong house. In 1937 it took this small brick house for the birthplace of Wilfrid Laurier, prime minister from 1896 to 1911, pulled down everything round it and moved it to the middle of the lot. Later work showed that it was built in 1870, after his family had sold the land. It was kept, and it is now a period piece twice over: a village house, and the 1930s idea of what a humble one should look like.',
  look='A small brick village house set back in a lawn laid out by the landscape architect Frederick G. Todd. The folklorist Marius Barbeau chose the furniture in the 1930s, to show the handicrafts of rural Quebec.',
  hook='A national shrine to a prime minister who never lived in it.',
  accn='Run by Parks Canada, at 945 12e Avenue. Guided tours only in high summer; the grounds are open all year to walk round, and the visitor centre and toilets only during the tour season (Parks Canada\'s hours page). Parking not checked.',
  links=[PC('Sir Wilfrid Laurier',728),['Parks Canada: hours of operation','https://parks.canada.ca/lhn-nhs/qc/wilfridlaurier/visit/heures-hours'],FR('Lieu historique national de Wilfrid Laurier','Lieu_historique_national_de_Wilfrid_Laurier'),LISTE],
  conf=None,th=None,thn=None,brick='?',hours='Tours Saturday and Sunday 10 a.m. to 5 p.m., July 11 to August 16 (2026); grounds all year'),

N('eglise-saint-joachim-chateauguay','Église Saint-Joachim','Châteauguay','qc','worship','standing',45.36073,-73.74883,'exact','open','drive','','1774–1797',
  'A fieldstone church of the 1770s wearing a face from 1839. It took the place of one the British army partly wrecked in 1760. It opened in 1779 with a single steeple, and in 1839 and 1840 the old front was swapped for a showy one with a pediment and two towers. Thirteen people were buried under its floor between 1780 and 1892.',
  look='Walls of coursed fieldstone and a metal roof, with two three-storey towers ending in open belfries, small spires, crosses and weathervanes. A statue of Saint Joachim tops the front. Inside are carving by Philippe Liébert, a tabernacle and altar table by Amable Gauthier and paintings by Joseph Légaré, by the accounts of Parks Canada and French Wikipedia.',
  hook='Thirteen parishioners are still under the floor.',
  accn='A working Catholic parish church at 1 boulevard D\'Youville, by the Châteauguay River. The Mass time is from the parish bulletin for spring 2026; whether it is open at other times was not found. There is a large lot beside it on the aerial. Building dates differ: Parks Canada\'s plaque says 1774 to 1779, its description says begun in 1775, and its listing says 1774 to 1797.',
  links=[PC('Saint-Joachim Church',1003),FR('Église Saint-Joachim de Châteauguay','%C3%89glise_Saint-Joachim_de_Ch%C3%A2teauguay'),['Diocese of Valleyfield: Saint-Joachim parish bulletin, spring 2026','https://diocesevalleyfield.org/sites/default/files/saint-joachim-6e_-feuillet_paroissial_du_22_mars_au_5_avril_2026.pdf']],
  conf='mixed',th=None,thn=None,brick='no',hours='Sunday Mass 10:30 a.m. (parish bulletin, spring 2026)',
  arch='Victor Dapocas',builder='Basile Proulx',archw='Parks Canada\'s directory names Victor Dapocas as architect and Basile Proulx as builder; French Wikipedia gives Proulx as the architect'),

N('mission-saint-francois-xavier-kahnawake','St. Francis Xavier Mission, with Fort Saint-Louis','Kahnawake','qc','worship','standing',45.41558,-73.67669,'exact','open','drive','forts','1716–1845',
  'Pieces of a French fort still wrap the church of this Mohawk town. The Jesuit mission settled here in 1716 after several moves; a wooden palisade went up round it in 1725, and part was rebuilt in stone in 1747 when war was near. The church of 1845 holds the tomb of Saint Kateri Tekakwitha, moved into it in 1972. It also keeps a large crucifix for the men of Kahnawake, 35 by French Wikipedia\'s count, killed when the Quebec Bridge fell in 1907.',
  look='A church of large squared stone blocks with a square tower, painted altars and a ceiling painting of 1925. The presbytery beside it, dated 1719 on the list of National Historic Sites, is the oldest building of the mission, with fireplaces and panelled doors inside. Look for three bare lengths of the fort\'s stone wall, about 10 feet (3 m) high, and two corner bastions.',
  hook='A 1747 fort wall in a churchyard, and a saint inside.',
  accn='A working Catholic parish and the shrine of Saint Kateri, on River Road in Kahnawake Mohawk Territory: you are a guest in the community, and it is a place of worship first. The shrine\'s own page gives the museum and gift shop hours and takes group tours on Fridays by booking (450-632-6030). It does not say when the church itself is open. Parking not checked.',
  links=[HP('Caughnawaga Mission / Mission of St. Francis Xavier',15069),HP('Fort St-Louis',13717),['National Shrine of Saint Kateri Tekakwitha','https://www.nationalsaintkaterishrine.ca'],FR('Fort du Sault Saint-Louis','Fort_du_Sault_Saint-Louis')],
  conf=None,th=None,thn=None,brick='?',hours='Museum and gift shop Monday to Thursday 9 a.m. to 3 p.m.'),

N('penitencier-saint-vincent-de-paul-laval','Old Saint-Vincent-de-Paul Penitentiary','Laval','qc','inst','standing',45.61714,-73.64658,'exact','view','drive','','1873–1989',
  'Canada\'s second federal prison opened here in 1873 and held Charles Ponzi, Jacques Mesrine and Richard Blass. Prisoners set fires in a break-out attempt in 1932 and again in the riot of June 17, 1962, which destroyed nine buildings. It shut in 1989 and has stood empty since, apart from the film crews that have used it. The prison service began tearing down some of the blocks in 2012.',
  look='From the road, the high stone wall with its turreted guard towers and pedimented gates. On the aerial most of the yard inside is cleared ground; a domed rotunda with two wings and one smaller block remain. Most of what stood in modern times was of the 1930s and 1940s, by Parks Canada\'s account.',
  hook='Charles Ponzi did time here.',
  accn='CLOSED federal property at 160 montée Saint-François, beside prisons still in use: look from the public road only. In March 2025 the government said it would pass to the Canada Lands Company by the end of 2025, with housing in mind; whether that happened, and what will be kept, was not checked.',
  links=[PC('Saint-Vincent-de-Paul Penitentiary',632),FR('Saint-Vincent-de-Paul (Laval)','P%C3%A9nitencier_Saint-Vincent-de-Paul'),['Government of Canada: transfer to Canada Lands Company, March 2025','https://www.canada.ca/en/public-services-procurement/news/2025/03/government-of-canada-transfers-saint-vincent-de-paul-penitentiary-to-canada-lands-company.html']],
  conf=None,th=None,thn=None,brick='?',hours=''),

N('maison-de-salaberry-chambly','Maison De Salaberry','Chambly','qc','mansion','standing',45.44856,-73.26915,'exact','view','walk','','1814–1815',
  'The house a war hero built for himself, facing the rapids. Charles-Michel de Salaberry, who had turned back an American army at the Châteauguay in 1813, had it put up in 1814 and 1815 and lived in it until he died in 1829.',
  look='A large house of cut stone, three storeys high, in the manner of the country villas that well-off Montrealers were building then. The Register says fireplaces and pine floors, shutters and ceilings of his time are part of what makes it worth keeping inside.',
  hook='The victor of Châteauguay chose the loudest view in Chambly.',
  accn='A private home at 18 rue De Richelieu, not open: look from the street and stay off the drive. Trees stand thick round it, so it shows best with the leaves down. Fort Chambly is about 700 yards west along the river. Parking not checked.',
  links=[['Canadian Register of Historic Places: De Salaberry House','https://www.lieuxpatrimoniaux.ca/en/rep-reg/place-lieu.aspx?id=15708'],FR('Maison De Salaberry','Maison_De_Salaberry')],
  conf=None,th=None,thn=None,brick='no',hours='',
  builder='Pierre Papineau',archw='The Canadian Register names Pierre Papineau as the builder and gives no architect'),

N('canal-de-chambly-locks-1-2-3','Canal de Chambly, Locks 1, 2 and 3','Chambly','qc','canal','standing',45.44784,-73.28345,'exact','public','drive','canal','1831–1843',
  'Boats climb three locks in a row here, a staircase out of the Chambly basin, and the lock gates are still worked by hand. The canal was begun in 1831 and opened in 1843 to get past the rapids of the Richelieu River. It carried timber to the United States; its smallest lock is only 110 feet by 21 (33.5 by 7 m). Today the traffic is pleasure boats, and it takes one of them at least four hours to go the 12 miles (19 km).',
  look='The three locks one above the other, with grass on both sides. A path goes on beside the whole canal, past six more locks, to Saint-Jean-sur-Richelieu. About 4 miles (6.5 km) south it passes the site of Fort Sainte-Thérèse, a French fort of 1665 that was lost until it was spotted on a 1938 air photo in 2007: digging in 2008 and 2009 proved the spot, where there is now a sign and nothing standing.',
  hook='Three locks in a staircase, still worked by hand.',
  accn='Run by Parks Canada. The canal grounds and path are free to walk and are open daily from sunrise to 11 p.m., with the path looked after from April 15 to November 15. Boats pass from mid-May to mid-October; the lock times on the page read were for 2024. Parking not checked.',
  links=[W('Chambly Canal'),FR('Canal de Chambly','Canal_de_Chambly'),['Parks Canada: Chambly Canal, hours of operation','https://pc.gc.ca/lhn-nhs/qc/chambly/visit/heures-hours'],FR('Fort Sainte-Thérèse','Fort_Sainte-Th%C3%A9r%C3%A8se')],
  conf=None,th=None,thn=None,brick='?',hours='Daily, sunrise to 11 p.m.',
  arch='William R. Hopkins',archw='French Wikipedia names William R. Hopkins as the canal\'s designer'),

N('gare-du-grand-tronc-saint-jean-sur-richelieu','Grand Trunk Station (Gare du Grand Tronc)','Saint-Jean-sur-Richelieu','qc','rail','standing',45.30293,-73.25416,'exact','open','drive','stations','1890',
  'Night trains between Montreal and Washington stopped at this small station until September 1966. The Grand Trunk Railway built it in 1890. It is one storey high under a broad hipped roof, and the federal plaque on it says the roof, the deep eaves and the decorative brick together make it look long and low.',
  look='The hipped roof with its wide overhang, the decorative brickwork, and the track that still passes behind it.',
  hook='You could once board here for Washington, D.C.',
  accn='At 31 rue Frontenac, with a parking lot on its north side, by the aerial. Wikipedia and OpenStreetMap both have it as the regional tourist office; the office\'s hours were not checked.',
  links=[W("Saint-Jean-d'Iberville Railway Station (Grand Trunk)"),FR("Gare de Saint-Jean-d'Iberville","Gare_de_Saint-Jean-d%27Iberville")],
  conf=None,th=None,thn=None,brick='?',hours='?'),

N('ancien-bureau-de-poste-saint-hyacinthe','Old Post Office (Ancien bureau de poste)','Saint-Hyacinthe','qc','gov','standing',45.62368,-72.94858,'exact','view','walk','','1889–1894',
  'A post office built to be noticed. It went up between 1889 and 1894 under Thomas Fuller, the government\'s chief architect, for the mail, the customs and other federal offices. In those years a big stone building was how Ottawa showed a town it was there.',
  look='Rough-faced grey limestone, a stout corner tower with a pyramid roof, two entrances and an ornamented gable. Parks Canada points out Romanesque windows and Italianate details.',
  hook='Ottawa\'s calling card, in rough grey stone.',
  accn='On rue Girouard Ouest near avenue Saint-Joseph; Parks Canada gives number 1915. What is in it now was not found, so look from the sidewalk. The plaque stands across the street behind a low hedge. Parking not checked.',
  links=[PC('Saint-Hyacinthe Post Office',708),['Historical Marker Database: Former Saint-Hyacinthe Post Office','https://www.hmdb.org/m.asp?m=137609']],
  conf=None,th=None,thn=None,brick='no',hours='',
  arch='Thomas Fuller',archw='Parks Canada\'s directory and the federal plaque: built under the direction of Thomas Fuller, chief architect of the Department of Public Works'),
]

PIN_NOTES={
 'dispensaire-de-la-garde-la-corne':'OpenStreetMap has the building by name at 339 route 111; the pin was moved onto its roof on the aerial, which is blurred here.',
 'mine-lamaque-cite-de-l-or-val-dor':'Moved between the two headframes, which show plainly on the aerial; Wikipedia\'s point is a few metres away.',
 'first-geodetic-survey-station-chelsea':'OpenStreetMap\'s point for the survey monument, on the bare rock of the summit; the monument itself is too small to see on the aerial.',
 'sir-wilfrid-laurier-house-saint-lin-laurentides':'On the roof of the house in its lawn, seen on the aerial beside the mapped name; Wikipedia\'s point was about 100 m to the north.',
 'eglise-saint-joachim-chateauguay':'On the church roof, seen on the aerial; OpenStreetMap maps the church by name at this spot.',
 'mission-saint-francois-xavier-kahnawake':'On the church roof, seen on the aerial, with the presbytery wing running west behind it.',
 'penitencier-saint-vincent-de-paul-laval':'On the domed block left inside the walled yard, seen on the aerial; Wikipedia\'s point is a few steps away.',
 'maison-de-salaberry-chambly':'On the large roof at the list\'s coordinate, between the street and the rapids; the house number was not checked against a map.',
 'canal-de-chambly-locks-1-2-3':'On the middle of the lock staircase at the Chambly basin, seen on the aerial; the pin marks these locks, not the whole canal.',
 'gare-du-grand-tronc-saint-jean-sur-richelieu':'On the long station roof beside the track, seen on the aerial; mapped as the tourist office in OpenStreetMap.',
 'ancien-bureau-de-poste-saint-hyacinthe':'On the large corner-towered roof at the list\'s coordinate on rue Girouard, seen on the aerial.',
}
