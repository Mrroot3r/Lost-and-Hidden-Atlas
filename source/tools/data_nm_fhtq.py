# December 2, 2026: New Mexico, a fourth scatter (107 places before this batch). Chosen with tools/choose.py --thinnest.
# Colfax County (Springer, Cimarron, Eagle Nest, the Catskill ovens) and Dona Ana County (Las Cruces, Dona Ana, Organ, La Mesa, Radium Springs).
# Sources read: National Register records and nomination forms (npgallery.nps.gov, via tools/form.py), Wikipedia (tools/wiki_raw.py),
# the Rio Grande Theatre's own page.
from data_b import N
from data_ma import W
BATCH={'key':'nm_fhtq','label':'New Mexico: Colfax and Dona Ana counties, ovens, mansions, missions and a timber bridge','added':'2026-12-02 20:33'}
def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('catskill-charcoal-ovens-nm','Catskill Charcoal Ovens','Catskill','nm','industry','ruins',36.96036,-104.84666,'site','view','hike','','1892',
  'Twenty-five beehive-shaped brick ovens, in two groups about two miles either side of the vanished townsite of Catskill, where charcoal was burned in 1892. Wikipedia counts 14 in the western group and 11 in the eastern, each about 28 feet tall with two six-foot arched openings and walls 15 inches thick. They were listed on the National Register in 1978.',
  'The 1975 nomination photographs show a domed oven from the west bank of the creek, its lower doorway and an air vent. How many still stand, and in what state, was not checked.',
  'Beehive brick ovens in the mountains, left from a charcoal works.',
  'About 35 miles west of Raton in the foothills of the Sangre de Cristo Mountains. Who owns the ground was not checked and no public way in was found: treat it as private and ask before going near. No parking is known.',
  [NR('78001813','Catskill Charcoal Ovens'),W('Catskill Charcoal Ovens')],brick='yes',bcol='red'),

N('dorsey-mansion-nm','Dorsey Mansion','Abbott','nm','landmark','standing',36.48669,-104.19165,'area','view','drive','','1878–1886',
  'A log-and-stone mansion built from 1878 to 1886 by Stephen W. Dorsey, a former United States Senator from Arkansas, on his Mountain Spring cattle ranch near Chico Springs. Wikipedia describes a 36-room Gothic Victorian house, a log section of 1878 to 1880 and an Arthurian stone fortress of 1884, with a dining room for 60, a marble fireplace from Italy and the region\'s first indoor toilet. The money came partly from the mail contracts that earned Dorsey the name "Star Route Stephen". After his debts it was a tuberculosis sanatorium, then passed through many owners, and the state of New Mexico held it from 1973 to 1987.',
  'Wikipedia lists a tower with gargoyle portraits of Dorsey, his wife and his brother, and a front-yard pool with three islands and a gazebo. What survives of those features was not checked.',
  'A senator\'s log and stone castle on the high plains, built on mail-contract money.',
  'Twelve miles north of US 56 north-east of Springer. Wikipedia says it has been privately owned since December 1987 and is not open for tours; no tour page could be read for this entry. Treat it as private and look only from public roads, if any give a view.',
  [W('Dorsey Mansion')],brick='?'),

N('mills-house-springer-nm','Mills House (Clegg Mansion)','Springer','nm','landmark','standing',36.35798,-104.59642,'site','view','drive','','1877',
  'A three-story, 32-room adobe house with a metal mansard roof, built in 1877 for Melvin W. Mills, a lawyer, politician and one of the founders of Springer, who needed room for his wife, his parents and five adopted children. Mills lost it to bankruptcy in 1905, and townspeople came to call it the Clegg Mansion after Luke and Myrtle Clegg, who lived there from about 1915. The 1970 National Register form calls it probably unique in the nation for mixing French Academic and Greek Revival styles.',
  'The form describes white-painted adobe walls, the mansard roof with four chimneys, and a six-room basement of which only five rooms could be reached. Interior not checked.',
  'A 32-room adobe house with a Paris-style mansard roof, in a ranch town.',
  '509 First Street, Springer. Its present owner and whether it can be visited were not checked: look from the street.',
  [NR('70000400','Mills House'),W('Mills House (Springer, New Mexico)')],brick='no',bcol='painted'),

N('cowan-livery-stable-springer-nm','R. H. Cowan Livery Stable','Springer','nm','civic','standing',36.35959,-104.59523,'exact','view','drive','','1883',
  'A livery barn of local sandstone built in 1883 on Maxwell Avenue, Springer\'s main street, by R. H. Cowan, who moved to the town after the railroad arrived. The walls are 18 inches thick under a pitched roof, and the building is about 50 by 140 feet. The form calls it an excellent example of the sandstone building common in north-eastern New Mexico in the late 1800s. When it was used as a garage, part of the stone wall dividing it was taken out for heavy equipment.',
  'Random ashlar sandstone walls shaded by a large cottonwood on the north side. Present use not checked.',
  'A sandstone horse barn from the first years of the railroad town.',
  '220 Maxwell Avenue, Springer, on the main street. The 1979 form lists it as private. Look from the street.',
  [NR('79001538','R. H. Cowan Livery Stable')],brick='no',bcol='none',builder='R. H. Cowan',archw='National Register form, which says Cowan built the stone livery barn'),

N('colfax-county-courthouse-springer-nm','Colfax County Courthouse (Santa Fe Trail Museum)','Springer','nm','civic','standing',36.36354,-104.59571,'area','open','drive','','1882',
  'The Second Empire courthouse of Colfax County, used from 1881 until 1897, when a vote and a law moved the county seat 40 miles north to Raton. The clerk at Springer refused to give up the records until officials took them by force. From 1910 to 1917 it was the first home of the New Mexico Reform School, and since a vote of Springer residents in 1965 it has been a museum of the Santa Fe Trail. In 1885 one of the last gun battles of the Colfax County War was fought on its lawn.',
  'A two-story building of painted brick with a three-story tower in the middle of the front, mansard and shingled roofs and a bracketed cornice; the clock pediments are gone. A small brick jail extension stands at the back. What the museum shows inside was not checked.',
  'A territorial courthouse with a mansard tower, now a Santa Fe Trail museum.',
  '614 Maxwell Avenue, Springer, on the main street, with street parking. It is run as a museum, but no page giving its days and times could be read.',
  [NR('87000883','Colfax County Courthouse in Springer'),W('Colfax County Courthouse (Springer, New Mexico)')],brick='no',bcol='painted',hours='?'),

N('villa-philmonte-nm','Villa Philmonte','Cimarron','nm','landmark','standing',36.45922,-104.94944,'exact','open','drive','','1926',
  'A Mediterranean Revival ranch house built in 1926 by the Oklahoma oil man Waite Phillips to oversee his 300,000-acre cattle ranch. He named it by joining the start of his own name to "monte", Spanish for mountain. Phillips gave the villa and the land round it to the Boy Scouts of America in 1941, and it stands in the Philmont Scout Ranch, which runs it as a museum. The house, a guesthouse, two courtyards, a pool, a pergola and a pond are the district listed in 1995.',
  'Layers of plaster over the years have given the house an adobe look. Interior not checked.',
  'A Mediterranean villa in the Sangre de Cristo foothills, left by an oil baron to the Scouts.',
  'On the Philmont Scout Ranch outside Cimarron, owned by the Boy Scouts of America. Wikipedia says regular tours run in summer; the ranch\'s own page could not be read, so days and times are not checked. Ask at the ranch.',
  [NR('95001018','Villa Philmonte Historic District'),W('Villa Philmonte')],brick='no',hours='?'),

N('eagle-nest-dam-nm','Eagle Nest Dam','Eagle Nest','nm','water','standing',36.53176,-105.22956,'exact','view','drive','','1916–1918',
  'A concrete arch dam on the Cimarron River, begun in 1916 and finished in 1918 by the ranchers Frank and Charles Springer and the Cimarron Valley Land Company to water their farms. Wikipedia calls it the largest privately built dam in the United States: 140 feet high, 400 feet along the arc and 9.5 feet wide at the top. Laborers from Taos Pueblo built it, and US 64 had to be moved over McAvoy Hill to make room. It holds back Eagle Nest Lake, which the state later made a state park.',
  'The dam stands between two granite walls just east of the town. The sources do not say what can be seen from the road or the lake shore.',
  'The biggest private dam in the country, in a granite notch of the Cimarron.',
  'Just east of Eagle Nest on US 64. Wikipedia says the dam is on private property while the lake is a state park; where the public may stand to see it was not checked.',
  [NR('79001537','Eagle Nest Dam'),W('Eagle Nest Dam')],brick='no',bcol='none'),

N('rio-grande-theatre-las-cruces-nm','Rio Grande Theatre','Las Cruces','nm','civic','standing',32.31071,-106.77882,'site','view','drive','','1926',
  'A downtown movie house that opened on July 29, 1926 with the silent film Mare Nostrum. Seale and Dyne built it for the Central Theatres Corporation of Denver; Fox West Coast Theatres bought it in 1929 and put in sound that October. It came through an earthquake and a fire in the early 1930s, closed in 1997 for lack of money, and was bought and restored by the Dona Ana Arts Council, reopening in 2005 as a concert hall.',
  'A downtown theatre on the National Register (listed 2003). Interior and what is left of its 1926 fittings were not checked.',
  'A 1926 movie palace on Las Cruces\'s main street, back as a concert hall.',
  'On the downtown streets of Las Cruces, with street and public parking nearby (not checked). Seen from outside any day; inside on show nights. Its page gives the box office as Monday to Friday, 9am to 4pm.',
  [NR('03001352','Rio Grande Theatre'),W('Rio Grande Theatre'),['Rio Grande Theatre','https://riograndetheatre.com/']],brick='?'),

N('our-lady-of-purification-dona-ana-nm','Our Lady of Purification Church','Dona Ana','nm','worship','standing',32.38723,-106.81696,'exact','view','drive','','c. 1844–1865',
  'A cross-shaped adobe church in the old Rio Grande village of Dona Ana. Wikipedia calls it the oldest adobe church of its kind in southern New Mexico and dates it to about 1844 (the Register record gives 1865). Parishioners moulded the adobe bricks and carried them up from the valley fields. Its floor was dirt until the 1920s, and its first roof was flat, of vigas and latillas sealed with mud.',
  'The 1985 form lists later changes: a small wood-louvred bell tower of about 1900, a curved parapet with brick coping from the 1920s, a large poured-concrete bell tower of about 1930 on the east side, field-stone and cinder-block buttresses against settling, and a garden wall with an open arch beside the entrance. Interior not checked.',
  'Mud-brick mission church of a Rio Grande village, with a 1930s concrete tower.',
  'Camino Real and 2nd Street, Dona Ana. A working parish church; Mass times were not checked. Look from the street.',
  [NR('85001386','Our Lady of Purification Catholic Church'),W('Our Lady of Purification Catholic Church')],brick='?'),

N('san-jose-church-la-mesa-nm','San Jose Church','La Mesa','nm','worship','standing',32.12316,-106.70508,'site','view','drive','','1868–1877',
  'A small cross-shaped adobe church with a single-aisle nave, built between 1868 and 1877 in the village of La Mesa and listed on the National Register in 1993. The form says it was altered during that period: a pitched roof was put over the original flat roof, a curved gable was added to the front, and a belfry went on top of the open bell tower.',
  'Brick-faced arched openings with deep-set windows and the main doors, a bell tower in line with the west side of the front, and a low sacristy at the north-east end. Interior not checked.',
  'A cross-shaped adobe village church of the 1870s, still used.',
  'At 317 Josephine Street, La Mesa. A parish church; its Mass times were not checked. Look from the street.',
  [NR('92001817','San Jose Church'),W('San Jose Church (La Mesa, New Mexico)')],brick='?'),

N('radium-springs-timber-bridge-nm','Rio Grande Bridge at Radium Springs','Radium Springs','nm','landmark','standing',32.48601,-106.92493,'exact','view','drive','','1933',
  'A timber beam bridge of 1933 that carried NM 185 over the Rio Grande about a mile south of Radium Springs: 19 spans of 25 feet, on 18 creosoted timber bents of seven piles each, 475 feet long and 29 feet wide, listed on the National Register in 1997. Wikipedia says that by 2018 it was used only by pedestrians, beside a newer bridge.',
  'A long low timber trestle with steel stringers and a timber deck. Whether it can still be walked was not checked.',
  'A 475-foot timber trestle over the Rio Grande, left beside its replacement.',
  'On NM 185 south of Radium Springs. Wikipedia says only pedestrians use it now. The pin is not on mapped public land and who owns the old bridge was not checked; whether there is a place to park was not checked either.',
  [NR('97000734','Rio Grande Bridge at Radium Springs'),W('Rio Grande Bridge at Radium Springs')],brick='no',bcol='none'),

N('bentley-store-organ-nm','L. B. Bentley General Merchandise (Organ Assay Office)','Organ','nm','civic','standing',32.42620,-106.59847,'site','view','drive','','1884–1909',
  'A store and assay office in the mining village of Organ, built of adobe and stone between 1884 and 1909: a store with a hipped west part and a gabled adobe core, a stone storeroom and a stone cottage inside a stone fence. It is also named the Organ Custom Assay Office, and the Register form gives its period of significance as 1902 to 1955.',
  'Walls of sandstone and adobe under tin roofs. The form says half a dozen old stone buildings, some in poor shape, are scattered through the village, and a stone schoolhouse of 1907 stands two blocks west.',
  'A stone-and-adobe mining-camp store and assay office, with its yard walls.',
  'At 16125 Old Organ Main Street, Organ. The form lists it as privately owned; look from the street.',
  [NR('06000155','Bentley, L.B., General Merchandise'),W('L.B. Bentley General Merchandise')],brick='no',bcol='none'),
]
PIN_NOTES={
 'catskill-charcoal-ovens-nm':'The Register point; the Wikipedia point is about four miles to the east. Checked on the aerial and LiDAR.',
 'dorsey-mansion-nm':'The Register point and the Wikipedia point agree; the aerial shows an open yard, and the mansion itself could not be picked out, so the pin marks the area.',
 'mills-house-springer-nm':'The address point for 509 First Street; the Register point is about 400 m east. Checked on the aerial.',
 'cowan-livery-stable-springer-nm':'The address point for 220 Maxwell Avenue, which agrees with the Register point.',
 'colfax-county-courthouse-springer-nm':'The Register and Wikipedia points are 15 km north of Springer; this is the street-address point for 614 Maxwell Avenue, which lands on the road, so it marks the block, not the building.',
 'villa-philmonte-nm':'The Register point. Checked on the aerial.',
 'eagle-nest-dam-nm':'The Register point on the dam. Checked on the aerial.',
 'rio-grande-theatre-las-cruces-nm':'The Register point. Checked on the aerial.',
 'our-lady-of-purification-dona-ana-nm':'The Register point. Checked on the aerial.',
 'san-jose-church-la-mesa-nm':'The Register point. Checked on the aerial.',
 'radium-springs-timber-bridge-nm':'The Register point. Checked on the aerial.',
 'bentley-store-organ-nm':'The address point for 16125 Old Organ Main Street; the Register point is about 170 m north. Checked on the aerial.',
}
