# November 29, 2026: Virginia, Fauquier County (Virginia had 74 places, the fewest of any state or province not held by
# another session; claimed with tools/choose.py --thinnest). Twelve standing places from Warrenton to Upperville and
# Casanova, taken from the county's National Register listings: a jail of 1808, a mid-1700s house, a mill,
# a castle-style house, a tavern of 1760, a one-room school, the oldest horse-show grounds in America, a Second World War
# listening station and three villages.
# Sources read in this session: the Park Service's Register records (tools/form.py), the Virginia Department of Historic
# Resources register pages, Wikipedia (tools/wiki_raw.py), and the pages of the Fauquier History Museum and the Cold War Museum.
# Nothing was checked on the ground. Interiors were not visited by any source opened unless the entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'va_fqmx','label':'Virginia: Fauquier County, Warrenton to Upperville','added':'2026-11-29 02:29'}

PLACES=[
N('old-fauquier-county-jail','Old Fauquier County Jail (Fauquier History Museum)','Warrenton','va','civic','standing',38.71361,-77.79611,'exact','open','walk','','1808–1966',
  'Fauquier County\'s sixth jail, a brick building finished in 1808 and handed to the sheriff that October. Fifteen years later a parallel stone jail with plank-lined cells and a high-walled yard was built behind it, and the brick jail became the jailer\'s house, with a two-storey stone kitchen and bedroom added. The pair served the county until 1966, when the Fauquier Historical Society saved them from demolition and made them a museum. Wikipedia says the four-cell jail of 1808 saw death and disease from neglect; the state\'s register page calls the complex a singular example of early county jail architecture.',
  'Two connected jail buildings beside the courthouse: the 1808 brick jail-turned-house with its stone addition, and the 1823 stone jail with its original cells and walled yard. The museum shows the cells, rotating exhibits and county history. The museum\'s own page says the exhibits cover prisoners, jailers and community members; other listings say the building is not wheelchair accessible.',
  'A county jail that became a house, then a museum.',
  'Run by the Fauquier Historical Society, 10 Ashby Street, next to the courthouse. Hours from the museum\'s page (read November 29, 2026): Sunday noon to 4 p.m.; Monday and Wednesday to Saturday 11 a.m. to 4 p.m.; closed Tuesdays and on Thanksgiving, Christmas Eve and Day, New Year\'s Day, Easter, July 4 and Labor Day, and in winter when county schools are closed for weather. Admission prices differ between listings, so none is given here. Parking: Municipal Parking Lot F on South 4th Street, about 300 m away, is mapped, and there is street parking round the courthouse square; neither checked on site.',
  [W('Old Fauquier County Jail'),['Fauquier History Museum: Hours','https://www.fauquierhistory.org/hours'],['Virginia Department of Historic Resources: Old Fauquier County Jail','https://www.dhr.virginia.gov/historic-registers/156-0004/']],
  th=[38.71206,-77.79334],thn='Municipal Parking Lot F',brick='some',hours='Sunday noon to 4 p.m.; Monday and Wednesday to Saturday 11 a.m. to 4 p.m.; closed Tuesdays and major holidays'),

N('paradise-warrenton','Paradise (Warrenton\'s oldest house)','Warrenton','va','landmark','standing',38.71722,-77.79889,'exact','view','walk','','c. 1758',
  'A two-storey timber-frame house on Winchester Street, believed to be the oldest building in Warrenton and put up about 1758. The state\'s register page says it keeps much of its original woodwork, doors, windows and mantels; its one-storey front porch was added about 1870 with brackets, modillion cornices and scrollwork. It is tied to Martin Pickett, a county leader at the Virginia convention of 1776 and the Constitutional Convention of 1787, and to Judge William Gaines, who bought it after the Civil War and lived here until 1888. A smokehouse of about 1830 and a summer kitchen of 1870 stand with it.',
  'A frame house with an 1870 porch full of Italianate and Folk Victorian woodwork over a much older core. Seen from Winchester Street. Interior not checked; it is a private house.',
  '',
  'A private house on Winchester Street, seen from the sidewalk; the Register notes that many listed properties are private and asks visitors to respect owners\' privacy. Street parking in the town; not checked on site.',
  [W('Paradise (Warrenton, Virginia)'),['Virginia Department of Historic Resources: Paradise','https://www.dhr.virginia.gov/historic-registers/156-0019-0320/']],
  brick='no',bcol='none'),

N('brentmoor-warrenton','Brentmoor (the Spilman–Mosby house)','Warrenton','va','landmark','standing',38.71139,-77.79083,'exact','view','walk','','1859–1861',
  'An Italian Villa house built in 1859–1861 for Judge Edward M. Spilman. Andrew Jackson Downing\'s Architecture of Country Houses (1850) shows a design like it. In 1875 the Confederate ranger John Singleton Mosby bought it; he sold it in 1877 to the former general and congressman Eppa Hunton, whose son Eppa Hunton III grew up here. The house briefly held a Mosby museum from 2001; the town sold it back into private ownership in 2018 and it was being renovated as a family home in 2019.',
  'The tall Italianate villa on Main Street, in the Warrenton Historic District. It is a private house again, so it is a view from the street only. Interior not checked.',
  '',
  'Private house at 173 Main Street; look from the street. The museum that used the house is not there any more (Wikipedia, read November 29, 2026). Street parking in town; not checked on site.',
  [W('Brentmoor'),['Virginia Department of Historic Resources: Brentmoor','https://www.dhr.virginia.gov/historic-registers/156-0014/']],
  brick='?'),

N('number-18-school-marshall','Number 18 School (one-room school, Marshall)','Marshall','va','civic','standing',38.86944,-77.83139,'exact','view','drive','','1887–1964',
  'A one-room frame school built in 1887 on land given by Samuel Fisher Shackelford, about a mile east of Marshall. It taught white children until a new school was built in 1907, then became one of 31 elementary schools for Black children in the county and the last of them to close, in 1964. Only seven of the 31 one-room buildings were standing in 1964. The state\'s register page calls it the only unaltered one-room schoolhouse left in Fauquier County and says the Fauquier Heritage Society led its restoration.',
  'A weatherboarded frame school on a stone foundation, with a metal gable roof, a brick stove flue through the middle and a rebuilt cupola on top. Interior not checked; whether it opens for visits was not found.',
  'The last one-room Black school in the county.',
  'Stands at the junction of Routes 55 and 622 east of Marshall. Who owns it now and whether it opens were not found in any source read; treat it as a view from the road. Parking not checked.',
  [W('Number 18 School in Marshall'),['Virginia Department of Historic Resources: Number 18 School','https://www.dhr.virginia.gov/historic-registers/030-0135/']],
  brick='?'),

N('mill-house-chinns-mill','The Mill House (Chinn\'s Mill)','Middleburg','va','industry','standing',38.96972,-77.79222,'exact','view','drive','','1768–1929',
  'A grist mill worked here by Charles Chinn as early as 1768. Leven Powell, who founded nearby Middleburg, built most of what stands: the mill, the miller\'s house, the cooper\'s house, a dairy-smokehouse and the mill owner\'s house. After the mill stopped, John S. Phipps, son of Carnegie\'s partner Henry Phipps, bought it and from 1924 to 1929 enlarged the house, turned outbuildings into guest quarters and added a stable and pool, making it a hunt-country estate. The buildings are random-rubble stone, some mixed with frame.',
  'A cluster of stone mill-village buildings turned country estate on U.S. 50, in the Cromwell\'s Run Rural Historic District. Private; the mill is not open to visitors in any source read. Interior not checked.',
  '',
  'Private estate off U.S. 50 west of Middleburg; glimpsed from the road at best. No public parking was found.',
  [W('Mill House (Middleburg, Virginia)'),['Virginia Department of Historic Resources: The Mill House','https://www.dhr.virginia.gov/historic-registers/030-0659/']],
  brick='no',bcol='none'),

N('melrose-castle-casanova','Melrose Castle','Casanova','va','landmark','standing',38.67324,-77.70932,'site','ask','drive','','1857–1860',
  'A castle-style country house on the edge of a cliff, built in 1857–1860 for Dr. James H. Murray, who named it for Melrose Abbey in Scotland, which he claimed as an ancestral home. The state\'s register page says it was designed by Edmund George Lind, an English-born architect who set up in Baltimore in 1856; Wikipedia names the Philadelphia architect George Washington Holtzclaw instead, so the architect is given as the state gives him with the other version noted. Federal troops held it in 1862 during the battle of Auburn, and it inspired Mary Roberts Rinehart\'s novel The Circular Staircase. A large service wing was added about 1920.',
  'A battlemented stone house with a three-storey octagonal tower in the middle bay, set on a cliff. A wartime photograph in the National Archives shows it as "Castle Murray". Private; interior not checked.',
  'A Gothic Revival castle on a cliff, held by Federal troops in the war.',
  'Private farm on Route 602 north of Casanova; ask the owners first, and do not enter the property. No public viewing point or parking was found.',
  [W('Melrose (Casanova, Virginia)'),['Virginia Department of Historic Resources: Melrose','https://www.dhr.virginia.gov/historic-registers/030-0070/']],
  brick='no',bcol='none',arch='Edmund George Lind',archw='Virginia DHR register page (Wikipedia gives George Washington Holtzclaw)'),

N('oakley-upperville','Oakley (Richard Henry Dulany\'s house)','Upperville','va','landmark','standing',38.98483,-77.86611,'site','ask','drive','','1853–1857',
  'An Italian Villa house of brick finished in 1857 for Colonel Richard Henry Dulany, who founded the Upperville Colt and Horse Show in 1853. It is a two-and-a-half-storey, T-shaped house with tall panelled chimneys, hexagonal bays in the gable ends, a central pavilion and a glazed cupola, on an English basement. Cavalry skirmished on the farm in the Civil War and both armies used the house. The state\'s register page calls the style rare in the region; a later owner kept it as a leading horse farm.',
  'The brick villa and its original smokehouse, with the horse-show grounds of 1853 nearby on U.S. 50. Private farm; interior not checked.',
  '',
  'Private horse farm on U.S. 50 east of Upperville; ask first and stay out of the drive. No public parking was found.',
  [W('Oakley (Upperville, Virginia)'),['Virginia Department of Historic Resources: Oakley','https://www.dhr.virginia.gov/historic-registers/030-0046/']],
  brick='?'),

N('upperville-horse-show-grounds','Upperville Colt and Horse Show Grounds','Upperville','va','landmark','standing',38.98740,-77.85626,'site','view','drive','','1853–1950',
  'The show grounds of the oldest horse show in the United States, founded in 1853 by Richard Henry Dulany of Oakley to improve the breeding of work and sport horses. They keep a grandstand of about 1895, about 180 feet long, facing the main ring, a concession building of 1950, smaller rings, and announcers\', judges\' and camera stands inside a wooden fence round 19.5 acres. The Dulany family sold the land in 1963; Upperville Colt & Horse Show, Inc. owns it, and it was listed on the National Register in 2022.',
  'A wooden-fenced field with a long old grandstand beside U.S. 50. It is busiest at the June show; at other times the grounds are a view over the fence. Interior of the stand not checked.',
  'The country\'s oldest horse show, still held on its original ground.',
  'Owned by Upperville Colt & Horse Show, Inc. The grounds are the show\'s, held each June; the dates and admission were not read from the show\'s page. Outside the show, look from U.S. 50.',
  [W('Upperville Colt & Horse Show'),['Virginia Department of Historic Resources: Upperville Colt & Horse Show Grounds','https://www.dhr.virginia.gov/historic-registers/030-5917/']],
  brick='?'),

N('yew-hill-ashbys-tavern','Yew Hill (Robert Ashby\'s Tavern)','Delaplane','va','landmark','standing',38.90724,-77.91961,'site','view','drive','','1760–1761',
  'A tavern house put up between 1760 and 1761 by Robert Ashby, the year he was licensed to keep an ordinary, which makes it the earliest dated house in Fauquier County. It stands on a hill facing the old Shenandoah–Winchester road, now U.S. 17. Edward Shacklett added a porch about 1808 and it was then Shacklett\'s Tavern. The tavern was a one-and-a-half-storey, three-bay frame house on a stone foundation; near it are a stone dairy and meat house, a barn of about 1798–99 (the earliest dated barn in the county to come through the Civil War undamaged) and the ruins of a stone springhouse of about 1800. Wikipedia says the house served as an ordinary until 1879; the state\'s page gives no end date.',
  'A hilltop frame tavern with its outbuildings and barn, seen from the highway. Private; interior not checked.',
  'Fauquier County\'s oldest dated house, once a roadside tavern.',
  'Private farm at 10030 John Marshall Highway (U.S. 17 and Route 55); view from the road only. No parking was found.',
  [W('Yew Hill-Robert Ashby\'s Tavern-Shacklett\'s Tavern'),['Virginia Department of Historic Resources: Yew Hill','https://www.dhr.virginia.gov/historic-registers/030-0060/']],
  brick='no',bcol='none',builder='Robert Ashby',archw='Virginia DHR register page: tavern "built between 1760 and 1761" by Robert Ashby'),

N('vint-hill-farms-station','Vint Hill Farms Station (the Cold War Museum)','Vint Hill','va','fort','standing',38.74305,-77.67641,'site','open','drive','','1942–1997',
  'A secret Army station set up in 1942 on Vint Hill farm, in the country north-east of Warrenton, to listen to enemy radio and break codes. On November 10, 1943 a private there deciphered a Japanese ambassador\'s report from Berlin on the Atlantic Wall, and the report fed into the D-Day plans. Japanese Americans and Women\'s Army Corps members worked here. Cold War listening went on to 1974 and the post stored intelligence material until it closed in 1997. A 126-acre historic district was listed in 2021, with two large barracks standing at the south end; the Cold War Museum opened on the grounds in 2011.',
  'The Cold War Museum and the old Army buildings round it, now a business park. The museum, a charity founded in 1996, shows Cold War exhibits. Interior of the other buildings not checked.',
  'Where Army listeners read the Atlantic Wall in 1943.',
  'The museum is at 7172 Lineweaver Road. Hours from its page (read November 29, 2026): Saturday 11 a.m. to 4 p.m., Sunday 1 to 4 p.m., other days by appointment. The rest of the business park is private. Parking: on the museum\'s own road; not checked.',
  [W('Vint Hill Farms Station'),['The Cold War Museum','https://coldwar.org/'],['Virginia Department of Historic Resources: Vint Hill Farms Station Historic District','https://www.dhr.virginia.gov/historic-registers/030-0020/']],
  brick='?',hours='Saturday 11 a.m. to 4 p.m.; Sunday 1 to 4 p.m.; other days by appointment'),

N('casanova-historic-district','Casanova (rail-spur village with a steam mill)','Casanova','va','town','standing',38.6577,-77.71736,'area','view','drive','stations','1879–1920',
  'A small crossroads village that began as "Three Mile Station" on the Warrenton Branch Railroad in the mid-1800s, became Melrose Station after the castle nearby, and was renamed Casanova for Juan Casanova, who married into the Murray family. The state\'s register page says it is a remarkably intact cluster of 1879–1920 buildings: a rare steam-powered mill, a late 19th-century schoolhouse, a tiny post office, a parish house and rectory, and shops and houses. The train station and all the other rail buildings are gone.',
  'A walk or drive round the village streets: the two-storey stone mill, now a house, the former store, the Gothic Revival parish hall of Grace Church, the old school and the small post office in a former garage. Interiors not checked; most are private.',
  'A rail-spur village almost untouched since 1920.',
  'The streets are public roads; the buildings are private or the church\'s. Look from the street. No parking was checked.',
  [W('Casanova Historic District'),['Virginia Department of Historic Resources: Casanova Historic District','https://www.dhr.virginia.gov/historic-registers/030-5163/']],
  brick='?'),

N('upperville-historic-district','Upperville (the long village on the turnpike)','Upperville','va','town','standing',38.9917,-77.8855,'area','view','drive','','1797–1950',
  'A linear village laid out in 1797 by Joseph Carr along the Alexandria–Winchester Turnpike, now U.S. 50, with the commercial end to the west and the houses to the east. The state\'s register page says the whole length keeps country versions of 19th-century styles in brick, wood and log under old trees. Wikipedia lists the Carr houses (1796, 1810), the Doctor Smith House (1830s), the Methodist church (1833), the library (1826), the Primitive Baptist church (1840) and the Baptist church (1889). The 1950s Trinity Episcopal Church, in the style of a French country church, is a modern accent the state itself calls out.',
  'Walk the main street between the old shops and the churches. Most buildings are private or in use; the grandstand of the horse show and the manor of Oakley lie just outside.',
  '',
  'The street is public (U.S. 50); the buildings are private or belong to the churches. Street parking in the village; not checked.',
  [W('Upperville Historic District'),['Virginia Department of Historic Resources: Upperville Historic District','https://www.dhr.virginia.gov/historic-registers/030-5438/']],
  brick='?'),
]

PIN_NOTES={
 'old-fauquier-county-jail':'Wikipedia and Park Service coordinate beside the courthouse; checked on the aerial.',
 'paradise-warrenton':'Wikipedia coordinate for the house on Winchester Street.',
 'brentmoor-warrenton':'Wikipedia coordinate for the house on Main Street.',
 'number-18-school-marshall':'Wikipedia coordinate at the junction of Routes 55 and 622.',
 'mill-house-chinns-mill':'Wikipedia coordinate for the mill complex off U.S. 50.',
 'melrose-castle-casanova':'OpenStreetMap building on Rogues Road; on the aerial it is an L-shaped dark-roofed house on a wooded edge, which fits the L-shaped castle. Wikipedia\'s coordinate fell in woods 80 m away.',
 'oakley-upperville':'OpenStreetMap building named Oakley, on Horsefields Lane; Wikipedia\'s coordinate for it falls on a lane loop about 800 m south and was not used.',
 'upperville-horse-show-grounds':'Park Service coordinate, on the show grounds beside the main ring and grandstand.',
 'yew-hill-ashbys-tavern':'OpenStreetMap address point for 10030 John Marshall Highway, on a hilltop house facing U.S. 17; Wikipedia\'s coordinate fell in an empty field. Which building is the 1760 tavern was not told apart on the aerial.',
 'vint-hill-farms-station':'OpenStreetMap point for The Cold War Museum, on a small building on the old station\'s grounds.',
 'casanova-historic-district':'Park Service coordinate for the village centre; Wikipedia\'s coordinate for it is wrong by about 17 km.',
 'upperville-historic-district':'Pin marks the village in general, on a lane among the houses; the Park Service coordinate fell in a field.',
}
