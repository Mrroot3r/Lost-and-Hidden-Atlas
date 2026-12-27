#!/usr/bin/env python3
# Allamakee County, Iowa (Lansing, Waukon, Postville, New Albin, Waterville, Dorchester, Harpers Ferry), batch ia_fzgm. Sources:
# National Register forms, IAGenWeb's Allamakee and Clayton County pages, the Iowa Department of Transportation's historic
# bridge pages, the Iowa DNR, the National Park Service, the Waukon Standard, Loras College's parish records, Preservation
# Iowa, Mississippi Valley Traveler, Dale Travis's round barn list and KTTC. Every pin was looked at on a satellite picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def F(u): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+u)
def G(p,t): return L(t,'https://iagenweb.org/allamakee/'+p)

BATCH={'key':'ia_fzgm','label':'Iowa: Allamakee County','added':'2026-12-27 03:14'}

PLACES=[
N('kerndt-elevator-lansing','Kerndt Elevator and Warehouses','Lansing','ia','industry','standing',43.36201,-91.21432,'exact','open','walk','','c.1868',
'Grain warehouses on the Mississippi levee, once Nos. 11, 12 and 13 of the 14 that the Kerndt brothers from Germany ran at Lansing. Grain came '
'in from the street and went out through arches at the river straight onto barges, or down spouts into rail cars on Front Street. The tall '
'elevator on top went up about 1890. The local river museum is here now.',
look='Native limestone below, brick at street level and a gabled elevator tower sheathed in metal. Six wide arches face the river. In 1979 '
'the building still held its grain machinery and a small push-car railway; whether they are still shown was not checked.',
accn='60 South Front Street. The Museum of River History is run by volunteers: listings say some Saturday afternoons in summer or by '
'appointment, so call ahead. The outside can be seen from the street.',
links=[F('7ef56758-bf27-42ae-9ce4-d2a87c0d50f1'),L('Museum of River History (Travel Iowa)','https://www.traveliowa.com/places/museum-of-river-history/479'),
L('Lansing (Mississippi Valley Traveler)','https://mississippivalleytraveler.com/lansing/')],
conf='mixed',hours='?',brick='?',stars='4'),

N('kerndt-brothers-office-block-lansing','Kerndt & Brothers Office Block','Lansing','ia','shop','standing',43.36159,-91.21862,'exact','view','walk','','1861–1860s',
'The store, bank and family home of Gustav, William and Moritz Kerndt, built as one half in 1861 and a matching half a few years later (1866 in '
'its own National Register form, 1863 in the form for the street). Farmers began leaving their cash in the store\'s iron safe, and that grew '
'into a savings bank.',
look='Three stories of painted brick with six-over-six windows, star-shaped tie rods and a rounded corner that once carried iron balconies. The '
'ground floor was refaced in light brick in 1960.',
accn='391 Main Street, at Fourth Street. Private business property: look from the sidewalk. Interior not checked.',
links=[F('NRHP/82000402_text'),F('NRHP/14000624_text')],
conf='mixed',builder='Gustav Kerndt; William Kerndt; Moritz Kerndt',archw='The National Register form names the three Kerndt brothers as builders.',
brick='no',bcol='painted',stars='2'),

N('lansing-main-street','Lansing Main Street Historic District','Lansing','ia','town','standing',43.36186,-91.21633,'site','public','walk','','c.1855–1964',
'The main street of a steamboat town under the Mississippi bluffs, listed with 42 contributing buildings. The limestone came from a quarry '
'straight behind the north side of the 200 block. Eleven fronts on the south side were rebuilt in 1885 after a fire.',
look='A street 80 feet wide with a bend in it and curbs so tall that they have steps. Stone buildings, many with brick fronts, a stone livery '
'stable at 105 Main turned into the fire station, a stone warehouse at 20 North Front, and an Art Deco City Hall of 1938 in buff brick at 377 Main.',
accn='See it from the public sidewalks. The buildings are businesses and private or city property.',
links=[F('NRHP/14000624_text'),L('Lansing (Mississippi Valley Traveler)','https://mississippivalleytraveler.com/lansing/')],
brick='some',bcol='mixed',stars='3'),

N('lansing-stone-school','Lansing Stone School','Lansing','ia','school','standing',43.36060,-91.22091,'exact','view','walk','','1863–1973',
'A limestone school of the Civil War years, opened in 1864 with walls two feet thick and in use until 1973. The city owns it. Preservation Iowa '
'put it on its Most Endangered list in 2017, and University of Iowa students drew up plans for it in 2022. At a public meeting in 2023 it '
'was said to have good bones and a good roof.',
look='Native limestone in a plain Greek Revival manner, with later stone wings and a bell cupola on the roof.',
accn='509 Center Street, at Fifth. Empty at the last report and not open: look from the street. What has happened since 2023 was not checked.',
links=[F('a03d187f-e516-4dce-888d-aa8e6cb15d28'),G('school/oldschool_lansing.htm','Old stone school (IAGenWeb)'),
L('Most Endangered: Stone Schoolhouse (Preservation Iowa)','https://preservationiowa.org/most-endangered/endangered-stone-schoolhouse-lansing/'),
L('Waukon Standard on the 2023 meeting','https://waukonstandard.com/node/79648')],
builder='Thomas Gotlieb Engelhorn',archw='IAGenWeb, quoting the Des Moines Register of July 8, 1973: built in 1863 by Thomas Gotlieb Engelhorn for $5,000.',
brick='no',bcol='none',stars='3'),

N('lansing-fisheries-building','Lansing Fisheries Building','Lansing','ia','inst','standing',43.36049,-91.21350,'exact','view','walk','','c.1915–1970s',
'The state\'s base for fish rescue on the upper Mississippi. Each summer crews seined fish out of drying backwaters and put them back in the '
'river or shipped them inland in a railroad car called Hawkeye No. 2: more than 50 million fish in 1917 and 1918. Records give 1915 and 1917 '
'as the year it was built. It closed in the late 1970s and was leased to the local veterans\' post in 1984.',
look='A long wooden building with drop siding on a concrete base. It stands on the slope, so it looks one story high from the road and much '
'taller from the river.',
accn='Between South Front Street and the river, south of the business district. Look from the road; present use and interior not checked.',
links=[F('091576dc-779f-4f67-8691-c4d57600f9f7')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('black-hawk-bridge-lansing','Black Hawk Bridge site','Lansing','ia','bridge','gone',43.36528,-91.21500,'site','public','walk','','1931–2025',
'For most of a century a steel cantilever bridge carried the road from Lansing to Wisconsin. Engineer Melvin B. Stone '
'designed it and McClintic-Marshall built it, opening in 1931. Its main spans were brought down with explosives in December 2025, and the new '
'bridge opened on November 6, 2026.',
look='The old trusses are gone. In November 2026 the old piers were still to be taken out of the river, so some may be seen beside the new bridge.',
accn='See the crossing from the streets along the Lansing riverfront.',
links=[W('Black Hawk Bridge'),L('New Lansing bridge opens (KTTC, November 2026)','https://www.kttc.com/2026/11/06/new-165m-lansing-bridge-across-mississippi-river-opens-5-months-early/')],
arch='Melvin B. Stone',builder='McClintic-Marshall',archw='Wikipedia names Melvin B. Stone as engineer and McClintic-Marshall as builder.',
brick='no',bcol='none',stars='1'),

N('iron-post-new-albin','Iron Post','New Albin','ia','curio','standing',43.50082,-91.28320,'site','public','walk','','1849',
'A cast-iron post set at 43 degrees 30 minutes north in 1849 as the starting point of the survey of the Iowa and Minnesota line. Captain Thomas '
'J. Lee of the Army\'s topographical engineers placed it, and it was hauled over the river ice by oxen. Vandals knocked it down about 1980 and '
'the town put it back.',
look='A short four-sided obelisk, painted silver, on a concrete slab on a small mound, with a bronze plate about Captain Lee\'s monument and '
'steel posts round it. Each face has its own words. Sources give its height as anything from four and a half to seven feet.',
accn='At the north end of Main Street, on open ground on the state line. The National Register form describes a loop of the street '
'running past it; whose land it is was not checked, so stay to the post and the street.',
links=[F('9b3662bd-6ba0-42ca-bc8b-a8ad3c45109a'),G('history4/ironpost.htm','The Iron Post (IAGenWeb)')],
stone='MINNESOTA / IOWA / 1849 / Lat 43 degrees 30 minutes',stonew='The National Register form gives the words on the north, south, east and west faces.',
builder='A. Dowling',archw='The National Register form names A. Dowling as the maker.',
brick='no',bcol='none',stars='3'),

N('red-bridge-yellow-river-postville','Red Bridge','Postville','ia','bridge','ruins',43.13084,-91.42470,'exact','view','drive','','1920',
'The last uncovered timber truss bridge known in Iowa when it was listed in 1998. The county built it in 1920 of wood posts and iron rods at a '
'time when nearly every new bridge was steel. It was later closed, and its deck was taken out.',
look='A bare skeleton of a truss, 98 feet long, over the Yellow River. The satellite picture still shows the ribs from bank to bank with water '
'between them. One upright had partly fallen by the 1990s.',
accn='Beside the gravel of Fuel Hollow Road, about seven miles northeast of Postville. There is no deck and it cannot be crossed: look from the '
'road. Who owns the banks was not checked.',
links=[F('6741a654-f5c0-44c7-b85c-08184362276d'),W('Red Bridge (Postville, Iowa)')],
builder='A. L. Powell; Worden-Allen Company',archw='The National Register form: the county engineer\'s design, built by A. L. Powell with steel from the Worden-Allen Company of Milwaukee.',
brick='no',bcol='none',stars='3'),

N('upper-iowa-river-bridge-dorchester','Upper Iowa River Bridge','Dorchester','ia','bridge','standing',43.43268,-91.41198,'exact','public','drive','','1914',
'A steel truss with a 16-foot roadway, also called the Hartley Bridge, finished in July 1914 for a county road that had crossed here since about 1870. The '
'state\'s bridge survey calls it one of the last trusses put up in Iowa before the state\'s standard designs took over.',
look='A riveted Pratt through truss 120 feet long on concrete piers, with an unusual builder\'s plate. The satellite picture shows it in '
'place with its deck.',
accn='Hartley Drive (Mays Prairie Road in the older form), a gravel road about five miles southeast of Dorchester. Whether it is still open to '
'cars was not confirmed.',
links=[F('cb318e48-55e7-47c2-aebb-22e94ecf2867'),
L('Upper Iowa River Bridge (Iowa DOT)','https://iowadot.gov/transportation-development/location-environment/all-historic-bridges/pratt/upper-iowa-river-bridge')],
builder='Clinton Bridge and Iron Works; Chambers and Dobson',archw='The Iowa DOT: Clinton Bridge and Iron Works made and raised the truss; Chambers and Dobson of New Hampton built the concrete.',
brick='no',bcol='none',stars='3'),

N('old-east-paint-creek-lutheran-church','Old East Paint Creek Lutheran Church','Waterville','ia','worship','standing',43.26444,-91.27042,'exact','view','drive','','1870',
'A Norwegian Lutheran church on a ridge east of Waukon, built of limestone quarried a few hundred feet to the south. The cornerstone was dedicated '
'on May 24, 1869, and the church on August 24, 1870. Its graveyard is older than the building.',
look='Stone walls more than three feet thick at the base, covered in 1906 with stucco scored to look like blocks. A 100-foot wooden steeple of '
'the same year. The form describes the first altar, pulpit and pews, a pressed metal ceiling and painted stencil bands inside.',
accn='On County Road A52 just east of the Dalby crossroads. An active congregation at the last report: look from the road and the churchyard. '
'Service times were not found.',
links=[F('62a3f069-0c74-4224-b758-bef6b2d6da84'),G('church/oepc.htm','Old East Paint Creek (IAGenWeb)')],
builder='W. A. Eriksen',archw='The National Register form names W. A. Eriksen of Lansing as builder, for $5,350.',
brick='no',bcol='none',stars='3'),

N('west-paint-creek-synod-church','West Paint Creek Synod Church and Cemetery','Waukon','ia','worship','standing',43.26071,-91.35929,'exact','view','drive','','1892',
'A country church put up by its own members after Norwegian Lutherans split in 1887 over predestination. The older church they left stands less '
'than half a mile south. No regular services are held now; it is opened for special events.',
look='White wooden Carpenter Gothic with a three-stage bell tower and spire, a bell cast by H. Stuckstede of St. Louis and an eight-sided '
'chimney. The altar was carved by hand and holds a Resurrection by the Norwegian-American painter Herbjorn Gausta. The outhouse of 1938 is '
'listed too.',
accn='1351 Elon Drive, east of Waukon. The graveyard is open ground; the church is locked except for events.',
links=[F('219411e2-9c3e-4a15-a86f-91f92bcccc2d')],
brick='no',bcol='none',stars='3'),

N('old-west-paint-creek-lutheran-church','Old West Paint Creek Lutheran Church','Waukon','ia','worship','standing',43.25485,-91.35966,'exact','view','drive','','1880s',
'A stone church that has been through fire twice. Lightning burned the first wooden church of 1858, and the stone one replaced it in the '
'1880s; two newspaper histories disagree on whether the fire was in 1880 or 1889. In May 1968 a second fire left only the stone walls, and the '
'congregation rebuilt inside them.',
look='Stone walls plastered over in 1910, with a steeple of 1898 that replaced one struck by lightning in 1893. The inside dates from 1969. '
'A modern wing stands on the east side.',
accn='Beside a large graveyard at a gravel crossroads east of Waukon. A church in use at the last report: look from the road. Service times '
'were not checked.',
links=[G('church/OWPC.htm','Old West Paint Creek (IAGenWeb)')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('waterloo-ridge-lutheran-church','Waterloo Ridge Lutheran Church','Dorchester','ia','worship','standing',43.48557,-91.60060,'exact','view','drive','','1912–1913',
'A Norwegian Lutheran church on the highest ground in the county, dedicated on June 1, 1913. It replaced a stone church of the 1860s, whose '
'stones went into the new foundation.',
look='A wooden cross-shaped Gothic church, now under vinyl siding. An iron gate arch reads "Kom til Guds Hus", Norwegian for "Come to God\'s '
'House". Inside are a pressed tin ceiling in white and gold and a chandelier of 1877.',
accn='On the ridge northwest of Dorchester, near the Minnesota line. An active church: look from the road and the graveyard. Service times '
'were not found.',
links=[F('9bd95f45-be89-43e6-8841-878fe2b8c84e'),W('Waterloo Ridge Lutheran Church')],
builder='Gustav Melby',archw='The National Register form: contract let to Gustav Melby of Mabel, Minnesota, for $9,275.',
brick='no',bcol='none',stars='2'),

N('turner-hall-postville','Turner Hall','Postville','ia','lodge','standing',43.08698,-91.56735,'exact','view','walk','','1914',
'The hall of Postville\'s German gymnastic society, opened on February 4, 1914. Later that month more than 700 people packed it to hear John R. '
'Mott, a Postville boy who went on to win the Nobel Peace Prize. It was the city hall from 1940 to 1990.',
look='Hollow brick made at nearby Clermont and laid in red mortar, 48 by 106 feet, with a stage and a gallery inside. Low city buildings '
'lean on it from both sides.',
accn='119 East Greene Street. City property: look from the street. Whether it opens for events was not checked.',
links=[F('2feb2ba6-cc66-4ffa-9c0e-0e15b7d2fe22'),W('Turner Hall (Postville, Iowa)')],
brick='?',stars='2'),

N('immaculate-conception-wexford','Immaculate Conception Church, Wexford','Harpers Ferry','ia','worship','standing',43.27115,-91.13508,'exact','open','drive','','c.1870',
'The church of an Irish colony. Father Thomas Hore led families here from County Wexford around 1850, and they began with a log church named '
'for St. George. For this one they gave their own labor and hauled the limestone from the hills with oxen. Sources date it 1867, 1868 or 1870.',
look='A small limestone church under a wooded bluff, with its graveyard on three sides and the Great River Road below.',
accn='1416 Great River Road, between Harpers Ferry and Lansing. Usually open to visitors in the daytime, according to Mississippi Valley '
'Traveler; no hours are posted.',
links=[L('Wexford (Mississippi Valley Traveler)','https://mississippivalleytraveler.com/wexford/'),G('church/WexfordChurch.htm','Wexford church (IAGenWeb)')],
conf='mixed',hours='?',brick='no',bcol='none',stars='3'),

N('barnes-octagon-house-waukon','Barnes Octagon House','Waukon','ia','house','standing',43.26958,-91.47419,'exact','view','walk','','1865',
'An eight-sided stone house built in 1865 for a Dr. Barnes. By 1996 it was in use as a dentist\'s '
'office.',
look='Two stories of stone, about 32 feet across, with a porch and a cupola when it was photographed around 2000. The eight-sided roof shows '
'clearly from above, with a wing at the back.',
accn='22 East Main Street, just off the business district. Private property: look from the sidewalk. Interior not checked.',
links=[L('Waukon octagon (Dale Travis)','https://dalejtravis.com/barn/iowa/htm/ia00310.htm'),L('Barnes family (IAGenWeb)','https://www.iagenweb.org/allamakee/album/barnes_family.htm')],
brick='no',bcol='none',stars='3'),

N('schroeder-twelve-sided-barn-dorchester','Schroeder Twelve-Sided Barn','Dorchester','ia','barn','standing',43.47962,-91.46547,'exact','view','drive','','1911',
'A barn with twelve sides, built in 1911 close to the Minnesota line. A thunderstorm in 2002 took one of the county\'s '
'other round barns, and the list this comes from counts several more as gone.',
look='A many-sided metal roof with a cupola, close to the highway. It was photographed standing in 2000 and still shows on the satellite picture.',
accn='On Iowa 76 east-northeast of Dorchester. A working private farm: look from the highway only.',
links=[L('Schroeder barn (Dale Travis)','https://dalejtravis.com/barn/iowa/htm/ia00308.htm'),L('Iowa round barn list (Dale Travis)','https://dalejtravis.com/rblist/rbia.htm')],
brick='?',stars='3'),

N('otto-hager-house-waukon','Otto J. Hager House','Waukon','ia','house','standing',43.27303,-91.47598,'exact','view','walk','','1907–1908',
'A Prairie School house by the Chicago architect Robert C. Spencer Jr., who was influenced by '
'the English Arts and Crafts movement. The National Register form calls it his only known work in Iowa. By 1985 it had been divided into four apartments.',
look='Long and low, in red Monona brick with narrow raked joints and bands of buff Postville limestone, under eaves almost four feet deep. '
'The casement windows have a tulip pattern in the glass, repeated on the porch columns.',
accn='On Allamakee Street a few blocks north of the business district. Private home: look from the sidewalk.',
links=[F('a4d161a7-cc76-425f-86eb-5b847dd9f11b')],
arch='Robert C. Spencer Jr.',archw='The National Register form names Robert Closson Spencer Jr. of Chicago.',
brick='yes',bcol='red',stars='3'),

N('st-patricks-church-waukon','St. Patrick\'s Church','Waukon','ia','worship','standing',43.26818,-91.47929,'exact','view','walk','','1913–1915',
'A Spanish mission church in the Iowa hills. The cornerstone was laid on August 24, 1913, and the church was dedicated on October 6, 1915.',
look='White pressed brick under a red tile roof, 160 feet long, with a green-topped tower at the front corner. The parish history describes '
'Italian marble altars and stained glass from Munich.',
accn='In town, a few blocks southwest of the courthouse. An active parish: look from the street. Mass times were not checked.',
links=[G('church/stpats_hx.htm','St. Patrick\'s history (IAGenWeb)')],
brick='no',bcol='buff',stars='3'),

N('st-marys-church-lycurgus','St. Mary\'s Church, Lycurgus','Waukon','ia','worship','standing',43.33199,-91.42444,'exact','view','drive','','c.1913',
'A big parish church standing nearly alone in farm country, for a farm settlement that began in 1851. It took the place of a '
'stone church of 1860 that the settlers quarried and laid themselves. A parish history says the design matches St. Patrick\'s in Waukon. The '
'parish has closed.',
look='A long church with a red roof on a four-acre plot, with its graveyard, rectory and hall beside it.',
accn='Just off the highway at Lycurgus, north of Waukon. No longer a parish church: look from the road and the graveyard. Interior not checked.',
links=[G('church/stmary_lycurgus.htm','St. Mary\'s, Lycurgus (IAGenWeb)'),L('St. Mary parish records (Loras College)','https://digitalcollections.loras.edu/items/show/5761')],
arch='Parkinson and Dockendorff',archw='Loras College\'s list of the parish records: specifications by Parkinson and Dockendorff, architects, about 1913.',
brick='?',stars='2'),

N('st-marys-church-hanover','St. Mary\'s Church, Hanover','Waukon','ia','worship','standing',43.36962,-91.52496,'exact','view','drive','','1898',
'A little limestone church on the highway between Waukon and Dorchester, built in 1898 under Father Francis McCullough for a parish begun in '
'1875. The hamlet of Hanover it is named for has all but gone.',
look='Native limestone blocks quarried close by, with a steeple replaced in 1948. An outdoor altar under a redwood shelter stands in the churchyard.',
accn='On Iowa 76 northwest of Waukon. An active parish in 2023: look from the road and the churchyard. Mass times were not found.',
links=[L('Hanover church at 125 (Waukon Standard)','https://waukonstandard.com/node/78906'),G('church/stmary_hanover.htm','St. Mary\'s, Hanover (IAGenWeb)')],
brick='no',bcol='none',stars='2'),

N('mount-hope-church-english-bench','Mount Hope Church','New Albin','ia','worship','standing',43.43832,-91.42327,'exact','view','drive','','c.1870',
'A white country church in the woods on the side of a 300-foot bluff over the Upper Iowa River, for a Presbyterian congregation formed in 1858. '
'One history has it built in 1870 and 1871, another in 1868. In 1972 its denomination called it the most picturesque church in the upper Midwest.',
look='A white wooden church with a steeple in a clearing, its graveyard behind.',
accn='On Church Road on the English Bench, southwest of New Albin. The last account read is from 1980, so whether services are still held is '
'not known: look from the road and the graveyard.',
links=[G('church/MtHope.htm','Mt. Hope Presbyterian Church (IAGenWeb)')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('old-stone-church-watson','Old Stone Church','Watson','ia','worship','standing',43.08170,-91.33002,'exact','view','drive','','1859–c.1862',
'A German Methodist meeting house that its members built themselves, hauling the stone by ox team from a nearby farm. Regular use ended around '
'1920. In 1929 descendants of the founders repaired it as a memorial, and they have met here for a homecoming on the third Sunday of August.',
look='A small, plain stone building with a wooden cross added to the front in 1958 and a bronze tablet of 1929. A history of 1996 says the '
'inside is in ruins; the roof looks whole from above.',
accn='On a gravel ridge road north of Watson, just inside the county line. Kept by the Pioneer Memorial Association: look from the road.',
links=[G('church/oldstone_linton.htm','Old Stone Church (IAGenWeb, Allamakee)'),L('Old Stone Church, Watson (IAGenWeb, Clayton)','https://iagenweb.org/clayton/church/oldstone_watson.htm')],
builder='Thomas Roach; John Schmeiser Sr.',archw='IAGenWeb: Thomas Roach laid the walls and John Schmeiser Sr. set the joists, roof and window frames.',
conf='mixed',brick='no',bcol='none',stars='3'),

N('old-stone-house-stonebrook','Old Stone House site','Postville','ia','house','traces',43.15325,-91.51175,'area','view','drive','','1856–1957',
'Reuben Smith\'s stone house by the Yellow River, begun in 1853 and finished in 1856 with walnut woodwork inside. The county bought it in 1921 '
'as the centerpiece of a picnic ground. In November 1957 a fire took the roof and everything within the walls.',
look='The house is gone, and no source read says whether any of its walls or foundation can still be seen. The pin is beside the highway at '
'the park, because the exact spot is not known.',
accn='Beside Iowa 51 halfway between Postville and Waukon, across the road from Stonebrook, a county park with river access and a shelter. Stop '
'at the park and look from there: the other side of the road may be private.',
links=[L('The Old Stone House (IAGenWeb)','https://www.iagenweb.org/allamakee/history4/oldstone.htm'),L('Waukon Standard','https://waukonstandard.com/node/70647'),
L('Stonebrook (Travel Iowa)','https://www.traveliowa.com/places/stonebrook/9026')],
brick='no',bcol='none',stars='1'),

N('fish-farm-mounds','Fish Farm Mounds State Preserve','New Albin','ia','burial','standing',43.45560,-91.27930,'site','public','walk','','c.100 BC–AD 650',
'About thirty round burial mounds above the Mississippi, raised by Native American people between about 100 BC and AD 650. The '
'Fish family gave the land to the state in 1935. The Iowa DNR keeps it as a state preserve and invites visitors.',
look='Low domes of earth, most of them 20 to 40 feet across, on a wooded terrace under tall sandstone bluffs. Wooden steps lead up from the '
'parking lot.',
accn='On Iowa 26 about six miles north of Lansing, with a gravel lot. The mounds are graves and are protected by law: stay off them and leave '
'everything as it is.',
links=[L('Fish Farm Mounds State Preserve (Iowa DNR)','https://iowadnr.gov/places-go/state-preserves/fish-farm-mounds-state-preserve')],
th=[43.45624,-91.27865],thn='Gravel lot of the state preserve, off Iowa 26',
brick='no',bcol='none',stars='3'),

N('effigy-mounds','Effigy Mounds National Monument','Harpers Ferry','ia','burial','standing',43.09392,-91.18206,'site','public','hike','','c.550–1200',
'Burial and ceremonial mounds on the bluffs over the Mississippi, some of them shaped like bears and birds. The Park Service places the '
'people who built the animal shapes in the Late Woodland period, about 1,400 to 750 years ago. It keeps the mounds and invites visitors to walk among them.',
look='The pin is at Great Bear Mound. The Fire Point loop passes it, Little Bear and more than 25 mounds in all, with views of the river. In '
'the south unit a separate four-mile walk leads to the Marching Bear Group, ten bears and three birds.',
accn='Start at the visitor center on Iowa 76, north of Marquette. The Fire Point loop is two miles and climbs 350 feet on a steep path. The '
'mounds are graves: stay off them. Check opening hours with the park.',
links=[L('Trails and things to do (National Park Service)','https://www.nps.gov/efmo/planyourvisit/things2do.htm'),L('Effigy Mounds National Monument (NPS)','https://www.nps.gov/efmo/planyourvisit/basicinfo.htm'),
L('Effigy Moundbuilders (NPS)','https://nps.gov/efmo/learn/historyculture/effigy-moundbuilders.htm')],
th=[43.08888,-91.18660],thn='Visitor center parking lot, Iowa 76',
brick='no',bcol='none',stars='4'),
]

PIN_NOTES={
'kerndt-elevator-lansing':'Address finder result for 60 South Front Street, on the riverside block with the elevator roof on the satellite picture.',
'kerndt-brothers-office-block-lansing':'Address finder result for 391 Main Street, moved onto the corner roof with the rounded front at Fourth Street.',
'lansing-main-street':'Middle of the Main Street blocks described in the National Register form.',
'lansing-stone-school':'Address finder result for 509 Center Street, moved onto the cross-shaped roof at Fifth Street.',
'lansing-fisheries-building':'National Register point, moved a few meters onto the long roof between the road and the river.',
'black-hawk-bridge-lansing':'Middle of the old bridge, which still shows on the satellite picture taken before it came down.',
'iron-post-new-albin':'Mapped point of the Iron Post, moved to the square slab with a standing object and a shadow at the north end of Main Street.',
'red-bridge-yellow-river-postville':'National Register point, moved onto the bare truss that shows over the Yellow River.',
'upper-iowa-river-bridge-dorchester':'National Register point, moved onto the truss that shows over the river.',
'old-east-paint-creek-lutheran-church':'National Register point, moved west onto the church roof beside the graveyard.',
'west-paint-creek-synod-church':'National Register point, moved onto the roof with the spire.',
'old-west-paint-creek-lutheran-church':'Mapped point of the church, moved onto its roof beside the graveyard.',
'waterloo-ridge-lutheran-church':'National Register point, moved onto the cross-shaped roof.',
'turner-hall-postville':'Address finder result for 119 East Greene Street, on the long brown roof between the two low city buildings the form describes.',
'immaculate-conception-wexford':'Address finder result for 1416 Great River Road, moved onto the church roof among the graves.',
'barnes-octagon-house-waukon':'Address finder result for 22 East Main Street; an eight-sided roof is under it.',
'schroeder-twelve-sided-barn-dorchester':'Coordinate from the round barn list, moved onto the many-sided roof.',
'otto-hager-house-waukon':'National Register point, moved onto the long north-south brown roof facing east that fits the size and plan in the form.',
'st-patricks-church-waukon':'Mapped point of the church, moved onto the long red tile roof.',
'st-marys-church-lycurgus':'Found on the satellite picture: the large red roof beside the graveyard at Lycurgus.',
'st-marys-church-hanover':'Mapped point of the church, moved onto its roof beside the graveyard.',
'mount-hope-church-english-bench':'Mapped point of the church, on the roof in the clearing below the graveyard.',
'old-stone-church-watson':'Mapped point of the church, moved onto the small roof beside the road.',
'old-stone-house-stonebrook':'Beside the highway at Stonebrook park; the sources give the place only as across the road from the park, and no walls show from above.',
'fish-farm-mounds':'National Register point, moved into the clearing above the parking lot.',
'effigy-mounds':'Mapped point of Great Bear Mound in the north unit; the mound itself is under trees.',
}
