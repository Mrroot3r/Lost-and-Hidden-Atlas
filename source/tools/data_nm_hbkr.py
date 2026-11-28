# November 28, 2026: New Mexico, a third scatter (72 places before this batch; Taos town and the Taos County villages had one
# or two). Chosen with tools/choose.py --thinnest. Taos County from the Rio Grande gorge to Red River and Ojo Caliente:
# a horizontal-wheel flour mill, adobe chapels, a stamp mill, a railroad water tower, a round adobe barn and Taos's art houses.
# Sources read: National Register records and nomination forms (npgallery.nps.gov), Wikipedia (tools/wiki_raw.py),
# the Taos Art Museum's visit page, the Mabel Dodge Luhan House's own page, and web search results quoting taos.org.
from data_b import N
from data_ma import W
BATCH={'key':'nm_hbkr','label':'New Mexico: Taos County mills, chapels, mines and art houses','added':'2026-11-28 21:27'}
def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('laureano-cordova-mill-vadito-nm','Laureano Cordova Mill','Vadito','nm','industry','standing',36.19049,-105.66944,'site','view','drive','','c. 1870',
  'A grist mill built about 1870 by Acorsino Cordova on the Rio Pueblo, in the pattern used since Spanish settler days: a horizontal waterwheel turning the upper millstone directly through a vertical shaft. The National Register form of 1974 calls it the only known horizontal grist mill in the state still working commercially at its original site.',
  'The form describes a millhouse of hewn square logs with double-notched corners, set on posts and stones in the ditch bed, with a clay-covered flat roof and a wooden hopper shaped like an inverted pyramid. The millstones were cut near Dixon. In 1974 it was still run at harvest time by Laureano Cordova. Whether it grinds today was not checked.',
  'A horizontal-wheel log mill, the last of its kind on its original ground.',
  'Beside NM 75 at Vadito, on the Rio Pueblo; the form puts it about 100 yards south of the road. It was private when listed and its present owner was not checked: look from the road and do not go in without asking. Parking not checked.',
  [NR('74001212','Laureano Cordova Mill'),W('Laureano Cordova Mill')],brick='no',arch='Acorsino Cordova',archw='National Register record, which names Acorsino Cordova as builder'),

N('san-ysidro-oratorio-los-cordovas-nm','San Ysidro Oratorio','Los Cordovas','nm','worship','standing',36.38666,-105.62852,'exact','view','drive','','1845',
  'A family chapel of mud-plastered adobe, built in 1845 by Don Juan Felipe Romero as part of a ten-room quadrangle with a central patio and a defensive tower. Archbishop Lamy later consecrated it, and the priest from Ranchos de Taos said Mass here every Sunday until the late 1960s. It was named for San Ysidro Labrador, patron saint of farmers, in the village\'s first religious building.',
  'One room with a double-leaf wood door facing east, vigas under a slight roof overhang, two small windows on the south wall and buttresses added to steady it. A coyote fence of upright poles encloses it. In 1975 the walls were replastered with mud, and two corner fireplaces were added when it was a residence; the altars had been replaced by fireplaces. One wing of the old quadrangle still stands next door, under separate ownership and not part of the listing.',
  'An 1845 family chapel, now a home, one of few oratorios left in the state.',
  'On NM 240 in Los Cordovas. The form of 1984 lists it as privately owned by the Romero family line and occupied; look from the road and do not enter the yard. No visiting hours were found.',
  [NR('84003060','San Ysidro Oratorio')],brick='no',arch='Don Juan Romero',archw='National Register record, which names Don Juan Romero as builder/architect'),

N('black-copper-stamp-mill-red-river-nm','Black Copper Mine and Stamp Mill','Red River','nm','industry','ruins',36.63733,-105.37081,'site','view','hike','','1896–1912',
  'A copper-and-gold mine and five-stamp mill on the north rim of Black Copper Canyon above the Red River, worked in the late 1890s and again about 1912; the claims were patented in 1904. The site was listed on the National Register in 2000 as a district with a shaft, two adits, a hoist tower, tailings and the mill.',
  'The nomination photographs show the stamp mill with its hopper, the stamps, a large wheel and the iron rods that drove them, a concrete boiler foundation with a stone foundation and wood retaining wall, a collapsed hoist tower beside a capped shaft, and a collapsed adit. Their present state was not checked.',
  'A stamp mill with its hopper and iron stamps left on a canyon rim.',
  'Reached from NM 578 along the Red River, about five miles south of the town, up Black Copper Canyon Road. A photograph of the entrance shows a National Register plaque beside a sign saying the property is private and managed by its landowner for wildlife habitat, so treat it as private: do not enter without permission. An old mine: stay out of shafts and adits.',
  [NR('00000875','Black Copper Mine and Stamp Mill'),['Western Mining History: Black Copper Mine','https://westernmininghistory.com/mine-detail/10012588']],brick='?'),

N('tres-piedras-water-tower-nm','Tres Piedras Railroad Water Tower','Tres Piedras','nm','rail','standing',36.6476,-105.96591,'exact','view','drive','','1888–1892',
  'A wooden water tank built by the Denver & Rio Grande for its narrow-gauge "Chili Line" from Alamosa, Colorado, to Santa Fe. Tres Piedras was a railroad stop from 1880 until the line closed on September 1, 1941. The nomination says the tank is a standard 22-foot-diameter tower with staves 15 feet high, and it is the last piece of the railroad left in the village.',
  'The tower stands beside the old railroad grade. The 1977 nomination photograph (by Wendell Bell, taken for Texas Tech\'s engineering history program) shows it from the southwest; its present condition was not checked.',
  'The last thing left of the Chili Line at Tres Piedras.',
  'Off US 285 (US 64 in the village) at Tres Piedras, beside the old grade. Ownership and parking were not checked, and the aerial shows open ground round the tower: look from the road.',
  [NR('79001560','Tres Piedras Railroad Water Tower'),['Wikipedia: Tres Piedras, New Mexico','https://en.wikipedia.org/wiki/Tres_Piedras,_New_Mexico']],brick='?',arch='Denver & Rio Grande Western Railroad',archw='National Register record'),

N('ojo-caliente-round-barn-nm','Ojo Caliente Hot Springs Round Barn','Ojo Caliente','nm','landmark','standing',36.31047,-106.04727,'exact','view','drive','','1924',
  'A two-story round dairy barn of adobe on a concrete foundation, with a double-pitched domed roof and a hexagonal cupola, built in 1924 by Anthony F. Joseph, owner and manager of the Ojo Caliente hot springs, to supply the resort with milk and cream. Wikipedia calls it the only adobe round barn in the United States. It was restored in 2002 and listed on the National Register in 2003.',
  'From the road you see the domed roof and cupola; the hay hood over the door was added by later owners. Interior not checked.',
  'The only adobe round barn in the United States, built to feed a hot-springs resort.',
  'Within sight of US 285 at Ojo Caliente, on the grounds of the Ojo Caliente Mineral Springs resort, which owns it. Whether visitors who are not resort guests may walk to it was not checked: look from the road.',
  [NR('03000996','Ojo Caliente Hot Springs Round Barn'),W('Ojo Caliente Hot Springs Round Barn')],brick='no'),

N('santa-cruz-chapel-ojo-caliente-nm','Chapel of Santa Cruz, Ojo Caliente','Ojo Caliente','nm','worship','standing',36.30311,-106.04669,'exact','view','drive','','1793–1826',
  'An adobe chapel on the plaza of Ojo Caliente, built after 1793 during the last resettlement of the village on the Ute and Comanche frontier. It was licensed on January 13, 1811, blessed on January 3, 1812, and was a visita (outstation) of the church at Abiquiu. The Bishop of Durango\'s visitors inventoried its furnishings in 1818 and 1826.',
  'An 1885 visitor quoted in the National Register form describes a sloping buttress beside the door, a low gable with a wooden cross and a homemade bell, a round painted pulpit with a dove on its sounding board and a carved altar screen. The 1975 form says those furnishings had been removed and the building turned into a barn, with its vigas and corbels still in excellent condition. A plaque at the chapel says restoration by the community and volunteers began in April 1991, was finished on September 16, 1994, and that Archbishop Michael Sheehan blessed and rededicated it on September 24, 1994. A photograph shows a plastered adobe with a pitched metal roof and a small belfry.',
  'An 1812 frontier chapel on the Ojo Caliente plaza, saved from use as a barn.',
  'Off US 285 on the south side of the plaza at Ojo Caliente. The form listed it as private property in 1975; it was reopened as a church in 1994 (plaque), but who owns it and when it opens was not checked: look from the street.',
  [NR('75001174','Chapel of Santa Cruz')],brick='no'),

N('carson-school-nm','Carson School','Carson','nm','civic','standing',36.36441,-105.76626,'exact','view','drive','','1920–1924',
  'A one-room schoolhouse of basalt hauled three miles by horse and wagon from the Rio Grande Gorge, started in 1920 and finished within three or four years by local men. A local stonemason, Mr. Willis, shaped the stone; the form calls it the only stone building of his in the area still in good condition.',
  'About 40 by 60 feet with 12-foot ceilings, a wood-shingled hipped roof with exposed rafters, a square belfry with fish-scale shingles over the south door, concrete sills and lintels, and a basement under two-thirds of it. The original bell was taken to Ojo Caliente in 1983. The north windows, boarded up when listed, were set high to give light without glare. A wooden outhouse stands behind it.',
  'A one-room school of Rio Grande basalt, built by the neighbours.',
  'Beside NM 96 at Carson. Listed in 1986 as privately owned and vacant (it was sold in 1983 by the school district); look from the road and do not enter. Present use not checked.',
  [NR('86000233','Carson School')],brick='no',arch='Troy Shupe',archw='National Register record names Troy Shupe; the form itself names a stonemason, Mr. Willis'),

N('blumenschein-house-taos-nm','Ernest L. Blumenschein House','Taos','nm','landmark','standing',36.40581,-105.5767,'exact','open','walk','','c. 1797–1960',
  'An eleven-room, single-story adobe round a courtyard, 1½ blocks south of the Taos plaza. Wikipedia says its oldest parts probably predate the 1820s and the date of construction is uncertain. The painter Ernest Blumenschein, a founder of the Taos Society of Artists, lived and worked here from 1919 until 1960. Herbert Dunton had used it as a home and studio before him.',
  'Now a house museum furnished as the Blumenschein family had it: family belongings, their art, works by other Taos artists and European and Spanish Colonial antiques (Wikipedia). It is a National Historic Landmark.',
  'The Taos painter\'s house, furnished as the family left it.',
  'At 222 Ledoux Street, owned and run by Taos Historic Museums; telephone 575-758-0505 according to a web search result. Street parking in town; fees not checked on the museum\'s own page, which could not be opened.',
  [NR('66000495','Blumenschein House'),W('Ernest L. Blumenschein House')],brick='no',hours='?'),

N('mabel-dodge-luhan-house-taos-nm','Mabel Dodge Luhan House','Taos','nm','landmark','standing',36.40806,-105.56444,'site','open','drive','','1917–1922',
  'The "Big House" of Mabel Dodge Luhan, where she held one of the best-known artistic salons of the early 1900s. Built between 1917 and 1922 largely by Pueblo methods, under the eye of Tony Luhan, it swallowed two older buildings into a house of more than twenty adobe rooms up to three stories high. D. H. Lawrence and Georgia O\'Keeffe were among the guests she hosted. The actor Dennis Hopper later owned it.',
  'An early example of Pueblo Revival: the public rooms include the two-part "Big Room" and the "Rainbow Room", named for the colours on the latillas of the ceiling. It is a National Historic Landmark.',
  'A twenty-room adobe salon where Lawrence and O\'Keeffe stayed.',
  'At 240 Morada Lane, run as a historic inn and conference center by a nonprofit. Its own page says to call ahead for visiting hours, and that the house and grounds are closed to visitors during some retreats and workshops.',
  [NR('78001832','Mabel Dodge Luhan House'),['Mabel Dodge Luhan House','https://www.mabeldodgeluhan.com/'],W('Mabel Dodge Luhan House')],brick='no',hours='?'),

N('martinez-hacienda-taos-nm','Martinez Hacienda (Hacienda de los Martinez)','Taos','nm','landmark','standing',36.40028,-105.60889,'site','open','drive','','1804–1827',
  'A fortress-like adobe hacienda on the Rio Pueblo de Taos, begun in 1804 as a four-room house when Severino Martinez moved his family here from Abiquiu, and grown to 21 rooms round two courtyards, with thick walls and no outside windows to defend against Comanche and Apache raids. Severino traded on the Camino Real and the Santa Fe Trail; his son was Padre Antonio José Martinez.',
  'Now a living museum with exhibits on the Camino Real trade. Wikipedia calls it one of the few Spanish colonial haciendas open to the public all year.',
  'A 21-room adobe trading house built like a fort.',
  'At 708 Hacienda Road, about two miles southwest of the plaza, owned by Taos Historic Museums; telephone 575-758-1000. Hours are from a web search result that quotes taos.org for November 1, 2026 to February 28, 2027 (the page itself could not be opened); admission not checked.',
  [NR('73001153','Severino Martinez House'),W('Martinez Hacienda')],brick='no',hours='Nov. 1 to Feb. 28: Mon, Tue, Fri, Sat 11 a.m. to 4 p.m., Sun noon to 4 p.m.; closed Wed and Thu, weather permitting'),

N('fechin-house-taos-nm','Nicolai Fechin House','Taos','nm','landmark','standing',36.41028,-105.56917,'exact','open','walk','','1917–1933',
  'A two-story adobe house bought in 1927 by the Russian artist Nicolai Fechin, who spent several years enlarging it and carving its doors, fittings and furniture in Russian designs, with triptych windows. The Fechins divorced in 1933; his daughter Eya restored it from the 1970s and opened it to visitors in 1981. A foundation later bought it and set up the Taos Art Museum there.',
  'Wikipedia says the whole mixes Russian, Native American, Spanish and Art Deco work. The museum\'s page says admission to the Fechin Studio and Gardens is always free.',
  'A Russian painter\'s hand-carved adobe house.',
  'Run as part of the Taos Art Museum at Fechin House. Its visit page gives Tuesday to Sunday, 11 a.m. to 5 p.m. in one line and noon to 4 p.m. in another, without saying which season each is; closed Independence Day, Thanksgiving, Christmas and New Year\'s Day. Taos County residents free on Sundays.',
  [NR('79001558','Fechin, Nicholai, House'),['Taos Art Museum: visit','https://taosartmuseum.org/visit/'],W('Nicolai Fechin House')],brick='no',hours='Tue to Sun, 11 a.m. to 5 p.m.; the museum page also lists noon to 4 p.m. (season not stated)',arch='Nicolai Fechin',archw='National Register record names Fechin as the architect of his house'),

N('dh-lawrence-ranch-nm','D. H. Lawrence Ranch (Kiowa Ranch)','San Cristobal','nm','landmark','standing',36.58147,-105.59428,'area','view','drive','','1890s–1956',
  'A 160-acre mountain ranch about 18 miles northwest of Taos, on the slope of Lobo Mountain at about 8,600 feet. Mabel Dodge Luhan gave it to Frieda Lawrence in 1924 (D. H. Lawrence had declined it); it had been homesteaded and had buildings from the 1890s. It was the summer home of the Lawrences, and Frieda lived there until her death in 1956. She left it to the University of New Mexico.',
  'Wikipedia says it has two original dwellings and a small barn from Lawrence\'s time, and that his ashes were mixed with concrete into a stone in a small covered building, the Lawrence Memorial. Frieda is buried on the property. It is on the National Register and the state register.',
  'Where D. H. Lawrence lived in 1924–25, with his memorial.',
  'Owned by the University of New Mexico. Wikipedia says the ranch was closed from 2008 to 2014 for repairs and reopened in March 2015, with the gate 4.2 miles by road from a marker on NM 522; present opening times and whether it is open at all were not checked, so treat it as look-from-the-road until confirmed.',
  [NR('03001410','Lawrence, D. H., Ranch Historic District'),W('D. H. Lawrence Ranch')],brick='?'),
]

PIN_NOTES={
'laureano-cordova-mill-vadito-nm':'The National Register point, checked against the aerial for the millhouse beside the Rio Pueblo.',
'san-ysidro-oratorio-los-cordovas-nm':'The National Register point, checked against the aerial for a small adobe with a coyote fence.',
'black-copper-stamp-mill-red-river-nm':'The National Register point for the district. The aerial shows only forest here, so the mill itself was not seen; it lies somewhere within the site.',
'tres-piedras-water-tower-nm':'The National Register point, checked against the aerial for the round tower beside the old grade.',
'ojo-caliente-round-barn-nm':'Moved about 58 m west of the National Register point onto the round roof seen on the aerial.',
'santa-cruz-chapel-ojo-caliente-nm':'The National Register point, checked against the aerial on the plaza.',
'carson-school-nm':'Moved about 42 m west and south of the National Register point onto the dark-roofed building beside the crossroads on the aerial.',
'blumenschein-house-taos-nm':'The National Register point, checked against the aerial on Ledoux Street.',
'mabel-dodge-luhan-house-taos-nm':'The National Register point at the end of Morada Lane; the large compound was not picked out on the aerial.',
'martinez-hacienda-taos-nm':'The National Register point in trees beside the Rio Pueblo; the courtyards were not picked out on the aerial.',
'fechin-house-taos-nm':'The National Register point, checked against the aerial.',
'dh-lawrence-ranch-nm':'The National Register point for the district; the aerial tile was under cloud, so the buildings were not seen.',
}
