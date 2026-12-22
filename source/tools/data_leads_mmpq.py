# Leads queue, December 22, 2026: places from the leads list, the notes and video names, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_mmpq','label':'Leads: the Brooklyn Bridge, two Lotbinière mills, a Greenup County covered bridge, the Flick Cabin in Custer, the Dallas Sears complex','added':'2026-12-22 17:10'}

PLACES=[
N('brooklyn-bridge-nyc','Brooklyn Bridge','Brooklyn and Manhattan','nyc','bridge','standing',40.70422,-73.99451,'site','public','walk','','1870–1883',
  'The first fixed crossing of the East River, and the longest suspension bridge in the world when it opened on May 24, 1883, with a main span of 1,595.5 feet. John A. Roebling designed it; after his foot was crushed in 1869 his son Washington Roebling took over as chief engineer, helped by his wife, the engineer Emily Warren Roebling. Construction began in 1870, and the tower foundations were sunk in timber caissons where workers fell ill with caisson disease, Washington Roebling among them. It is a National Historic Landmark.',
  look='Two stone towers 278 feet tall, each pierced by a pair of Gothic pointed arches the roadways run through, built of limestone from the Clark quarry in Essex County, New York, and granite from Vinalhaven, Maine, set with Rosendale cement. Four main cables and some 400 diagonal stays hang from them. An elevated promenade for people on foot runs down the middle, above the two roadways, and climbs to balconies round each tower. On the Manhattan side some of the space under the approach reopened as a park, the Arches, in 2023 and 2024.',
  hook='The bridge whose builder was crippled in its own caisson.',
  accn='A city bridge open to the public: the promenade down the middle is for people on foot and on bicycles, and only passenger cars may use the roadways (Wikipedia). It runs from Park Row in Manhattan to Sands Street in Brooklyn. Hours and promenade rules were not checked. No parking of its own; reach either end by subway or on foot.',
  links=[W('Brooklyn Bridge')],
  brick='no', arch='John A. Roebling; Washington Roebling',
  archw='Wikipedia: designed by John A. Roebling; his son Washington Roebling, the chief engineer, did further design work, helped by Emily Warren Roebling.',
  hours=''),

N('moulin-du-portage-lotbiniere','Moulin du Portage','Lotbinière','qc','industry','standing',46.55447,-71.97011,'site','view','walk','','1815–1817',
  'The second seigneurial grist mill of the seigneury of Lotbinière, built from 1815 to 1817 for the fourth seigneur, Michel-Eustache-Gaspard-Alain Chartier de Lotbinière, because the stream at the older mill (the Moulin du Domaine) ran low in summer. Under the seigneurial system the tenants had to grind their grain at the lord\'s mill and pay him a share. It was protected as a heritage building in 1964. Fire gutted it in 1988, and it was rebuilt within the surviving stone walls to the old plans; it is now a performance hall.',
  look='A very long stone mill of two storeys and an attic, its walls of fieldstone set in mortar, with a hipped cedar-shingle roof and small-paned casement windows set at odd intervals. Water was once led to a large undershot wheel along a canal. It sits in a deep wooded valley inside a loop of the Rivière du Chêne, and the grounds hold an archaeological site. The rebuilt interior is a hall for shows; it was not checked for visitors.',
  hook='A seigneur\'s mill gutted by fire and rebuilt inside its own walls.',
  accn='At 1080 rang Saint-François (OpenStreetMap gives chemin du Vieux-Moulin), west of the village of Lotbinière. Wikipedia says the mill is hidden in a grove of trees, reached from the public road by a short path, and joined to the village of Leclercville by a 4.2 km hiking trail. It is used as a performance hall; who runs the grounds, the season and the show times were not checked (the regional tourism page could not be opened when this was written). Parking not checked.',
  links=[W('Moulin du Portage'),
         ['Canada\'s Historic Places: Moulin du Portage','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=5283']],
  brick='no', hours=''),

N('moulin-du-domaine-lotbiniere','Moulin du Domaine-de-Lotbinière','Lotbinière','qc','industry','standing',46.64582,-71.89232,'exact','view','drive','','1799–1942',
  'A water-powered grist mill built in 1799 for the seigneury of Lotbinière, the seigneury\'s first mill, at what was then the centre of the seigneury near the St. Lawrence. Millers worked it through the nineteenth century despite a stream that ran low; it closed in 1942. It was protected as a heritage building in 1964 and is now a private house. Digs on its grounds found signs of people before the Europeans came, and the remains of a church and a chapel.',
  look='A big stone mill of two storeys and a half-storey under a medium-pitched gable roof, with windows and doors set symmetrically in the neoclassical manner and small-paned casement windows; the back wall is blank but for a door. It stands in a large lot beside the road, on the Ruisseau Saint-Eustache upstream of the Rivière-du-Moulin ecological reserve. The interior is a private home.',
  hook='The seigneury\'s first mill, now somebody\'s house.',
  accn='A private residence (Wikipedia) at 7218 rue Marie-Victorin, Lotbinière: look from the road only and do not go onto the grounds. No parking of its own.',
  links=[W('Moulin du Domaine'),
         ['Canada\'s Historic Places: Moulin du Domaine-de-Lotbinière','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=6865']],
  brick='no', hours=''),

N('oldtown-covered-bridge-ky','Oldtown Covered Bridge','Oldtown, Greenup County','ky','bridge','standing',38.43147,-82.89511,'exact','public','drive','','1880',
  'A two-span wooden covered bridge over the Little Sandy River south of Oldtown, completed in 1880 on Theodore Burr\'s patented truss design for $4,000, according to the state historical marker. It is one of the few covered bridges left in Kentucky and was listed on the National Register in 1976. The marker says it was restored in 1972 and 1973; the City of Greenup\'s page says it was restored in 1992.',
  look='A long timber covered bridge on two spans. The state marker gives its length as 194 feet; the Kentucky Atlas and Gazetteer gives 187 feet and calls it a double post-and-brace bridge, where the marker and Wikipedia say Burr truss. The City of Greenup says it is now open only to people on foot.',
  hook='One of Kentucky\'s last covered bridges, closed to cars and open to walkers.',
  accn='A bridge on a public county road: Wikipedia says it carries Frazer Branch Road 750 over the river, while the City of Greenup calls it open to foot traffic only; who maintains it was not checked. It lies east of Kentucky Route 1; the City of Greenup\'s directions say the bridge is about a quarter mile up Frazer Branch on the left. Foot traffic only. Parking was not checked: leave the car where it does not block the road.',
  links=[W('Oldtown Covered Bridge'),
         ['Kentucky Historical Society marker 1585','https://history.ky.gov/markers/oldtown-covered-bridge'],
         ['City of Greenup: Covered Bridges','https://greenupky.net/?p=26'],
         ['Kentucky Atlas and Gazetteer: Oldtown Bridge','https://kyatlas.com/coveredbridges/oldtown.html']],
  conf='mixed', brick='?', hours=''),

N('flick-cabin-way-park-custer','Flick Cabin (Way Park Museum)','Custer','sd','house','standing',43.76559,-103.60121,'site','view','walk','','1875',
  'A 24 by 16 foot log house that Dr. Daniel W. Flick began in 1875, as Custer City was getting its start; the 1881 Courthouse Museum calls it the oldest known building still standing in the Black Hills. The Army soon marched the miners out of the Hills, and Captain Edwin Pollock finished the cabin and made it his headquarters; when Flick came back he found Captain Jack Crawford living in it, threw his things into the street, and won the county\'s first civil lawsuit. Flick lived and doctored there until the early 1900s. The National Register lists a "Way Park Museum", also called the Log Cabin Museum, at 4th Street and Mount Rushmore Road.',
  look='A small log cabin in Way Park, across the street from the 1881 Courthouse Museum. A storefront was once built on its front. Rotten foundation logs were replaced in 1999, and two pistols and a shotgun were found hidden inside the old ones; they are shown at the Courthouse Museum. Whether the cabin opens to visitors was not checked.',
  hook='Two pistols and a shotgun hidden in the foundation logs of the Black Hills\' oldest building.',
  accn='In Way Park, a city park in downtown Custer at 4th Street and Mount Rushmore Road, across from the 1881 Courthouse Museum; look from the park. Park on the street. Opening hours of the cabin not checked.',
  links=[['SDPB: The oldest building still standing in the Black Hills, the Flick Cabin in Custer','https://sdpb.org/blogs/images-of-the-past/the-1876-flick-cabin-custer'],
         ['National Register record 73001739','https://npgallery.nps.gov/AssetDetail/NRIS/73001739']],
  conf='mixed', brick='some', hours=''),

N('sears-roebuck-complex-dallas','Sears, Roebuck and Co. complex (South Side on Lamar)','Dallas','tx','industry','standing',32.76733,-96.79605,'site','view','walk','','1910–1993',
  'Sears, Roebuck and Co. opened a Dallas office in 1906, and four years later built a three-storey mail-order plant on Lamar Street in the Cedars. In 1913 it spent $625,000 on a nine-storey addition, one of the oldest parts standing, and a two-storey retail store followed in 1925. The complex covered more than six blocks and over 3 million square feet when Sears closed it on April 20, 1993. A developer bought it in 1997 and it reopened in 2000 as South Side on Lamar, with 457 loft apartments and shops.',
  look='Big red-and-white brick warehouse and store blocks, the tallest nine storeys. A railroad tunnel once ran through the building and was later made into a retail arcade (The Dallas Morning News). The Morning News says the old Sears staff showed the new owner a sub-basement and tunnels to the neighbouring Sears buildings. Interior not checked.',
  hook='Sears\' Southwest mail-order plant, now lofts.',
  accn='Privately owned apartments, shops and offices; look from the public streets. OpenStreetMap gives the address as 1409 Botham Jean Boulevard (the old South Lamar Street). Street parking and paid lots nearby were not checked.',
  links=[['The Dallas Morning News: What was South Side on Lamar before becoming lofts and businesses? (2019)','https://www.dallasnews.com/life/curious-texas/2019/04/04/south-side-lamar-before-becoming-lofts-businesses-curious-texas-investigates']],
  brick='yes', hours=''),
]

PIN_NOTES={
'brooklyn-bridge-nyc':'Moved from the Wikipedia point in mid-river to the Brooklyn end, where the tower stands at the water\'s edge, as seen on the New York aerial; the pin marks the Brooklyn tower area.',
'moulin-du-portage-lotbiniere':'OpenStreetMap point for the Moulin du Portage attraction, within 20 m of the Wikipedia point.',
'moulin-du-domaine-lotbiniere':'Wikipedia point; the aerial shows a building with a pale roof right at it, beside the road.',
'oldtown-covered-bridge-ky':'OpenStreetMap point for the covered bridge, within 20 m of the Register list point.',
'flick-cabin-way-park-custer':'OpenStreetMap point for Way Park; the aerial shows a small park with trees on the street corner; the cabin itself could not be picked out, so the pin marks the park.',
'sears-roebuck-complex-dallas':'OpenStreetMap point for a cafe at 1409 Botham Jean Boulevard, inside the South Side on Lamar complex.',
}
