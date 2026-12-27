#!/usr/bin/env python3
# Buchanan County, Iowa (Independence, Quasqueton, Brandon, Hazleton, Aurora, Chatham and Littleton), batch ia_nzgt,
# December 27, 2026. Sources: National Register forms (Park Service), the Buchanan County Historical Society, the Iowa Department
# of Transportation's historic bridge pages, SAH Archipedia (Buildings of Iowa, 1993), the county conservation board and local news.
# Every pin was looked at on Esri satellite pictures; no Iowa state flight is wired in.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def DOT(p): return L('Iowa Department of Transportation: historic bridges','https://iowadot.gov/historicbridges/historic-bridges/'+p)
def SAH(n): return L('SAH Archipedia: Buildings of Iowa','https://sah-archipedia.org/buildings/IA-01-'+n)
def SOC(t,p): return L('Buchanan County Historical Society: '+t,'https://www.buchanancountyhistory.com/'+p)
MUS=L('County museums and their hours (PDF)','https://www.growbuchanan.com/wp-content/uploads/Bucahan-County-Museums.pdf')

BATCH={'key':'ia_nzgt','label':'Iowa: Buchanan County','added':'2026-12-27 14:31'}

PLACES=[
N('taylors-ford-bridge-ia','Taylor\'s Ford Bridge','Independence','ia','bridge','standing',42.39978,-91.81225,'exact','public','drive','','1872; moved 1891',
'Half of an old city bridge, set down in the country. The flood of February 1871 took the Main Street bridge at Independence, so the county ordered an iron one of two spans '
'from the Wrought Iron Bridge Company at $30 a foot, finished in 1872. Heavier traffic wore it out and in 1891 the two spans were carried off to country crossings. '
'The other one is gone. This one still spans the Wapsipinicon, closed, beside the gravel road that replaced it.',
look='A long bowstring of wrought iron, 145 feet across the water, with the two arches leaning over a narrow deck. It stands on iron cylinder piers. The newer '
'bridge right beside it gives a full side view.',
hook='An 1872 iron bowstring that began as half of Main Street.',
accn='Iron Bridge Woodland and River Access, a county conservation area at 2707 Nolen Avenue, about 4 miles southeast of Independence. Open 6 am to 10:30 pm, with parking and a paved path by the river on the south bank. '
'Do not walk on the old bridge: the county closed it because of structural damage. A plan to restore it was announced in 2020. Hunting is allowed on part of the land.',
links=[L('County conservation board: Iron Bridge Access','https://www.mycountyparks.com/County/Buchanan/Park/Iron-Bridge-Woodland-River-Access'),FORM('5bce9071-e849-41bb-ad35-276bc89b9325'),DOT('taylors-ford-bridge'),W('Taylor\'s Ford Bridge')],
th=[42.39920,-91.81260],thn='Iron Bridge Access parking, south bank',
builder='Wrought Iron Bridge Company',archw='The National Register form names the company, of Canton, Ohio.',brick='no',stars='4'),

N('underground-independence-ia','Underground Independence','Independence','ia','shop','standing',42.46843,-91.89314,'exact','view','walk','','1860s–1874',
'Main Street once ran about six feet lower. To get clear of the river\'s floods the town raised it, one newspaper says in 1864, and the ground floors of the shops became cellars with bricked '
'up doors and windows. Fires in 1873 and May 1874 then burned most of the business street, and the new shops went up on the old limestone walls. Work on the sidewalk in April 2012 laid some of '
'the buried fronts open to view. The space under the walk is best known at 119 First Street East, half of the double store that Henry Fisher and Robert Plane built in 1874.',
look='Iron posts with a rope twist, cast by Frank Megow\'s foundry in town, and a mosaic floor at the door that reads I.C. Plane Hardware. The brick fronts beside it are nearly all of the '
'years right after the fire, among them the Maas building of 1874 at number 209.',
hook='The old shop fronts are still down there, below the sidewalk.',
accn='119 and 121 First Street East, across from the foot of 2nd Avenue NE. The street is public and the shops are private. The buried part is shown on tours, most years on the third Saturday of August, '
'and to groups by arrangement with the Buchanan County Historical Society.',
links=[L('The Gazette: beneath the streets','https://www.thegazette.com/?p=216798'),SOC('downtown tour','downtown-tour/'),FORM('9565fec4-d004-4f09-9ea8-c45796a552a1'),
FORM('25be40f0-c36f-4a03-8c7d-fb5ec070fb13','National Register form, Maas building (PDF)'),MUS],
arch='George Netcott Jr.',archw='The National Register form for the Fisher and Plane store names him.',conf='mixed',brick='?',stars='3'),

N('kings-hall-independence-ia','King\'s Opera House','Independence','ia','theatre','standing',42.46901,-91.89057,'exact','open','walk','','1876',
'Charles King built this hall for about $10,000 and opened it on October 3, 1876, with reserved seats at a dollar. It held about 800 people under a 26 foot ceiling, with gas footlights and painted '
'backdrops. After the shows ended it was a YMCA, a National Guard drill hall, a roller rink and a chicken hatchery. A plan to make it a community center was turned '
'down in 1947, and it stood empty for years until a developer bought it in 2021.',
look='One very big room, 120 feet by 56, behind a downtown front. Inside, the shops have left the brick walls bare.',
hook='Opera house, roller rink, chicken hatchery, shops.',
accn='330 First Street East, on the north side at 4th Avenue. Older pages give 329. A kitchen shop, The Brick Kitchen, and a bicycle shop opened here after 2021. One listing marks the bicycle shop as closed, '
'so check before you go. Hours were not found.',
links=[SOC('King\'s Opera House','kings-opera-house/'),L('Waymarking: 1876 King\'s Hall','https://www.waymarking.com/waymarks/wm7C12_1876_Kings_Hall_Independence_Iowa'),
L('The Brick Kitchen, on MapQuest','https://mapquest.com/us/iowa/the-brick-kitchen-430265562')],hours='?',brick='?',stars='3'),

N('illinois-central-depot-independence-ia','Illinois Central Depot','Independence','ia','rail','standing',42.47868,-91.88982,'exact','open','drive','','about 1891; moved 1996',
'Crowds bound for the races came through this station when Independence was the trotting horse capital. Sources give 1888, 1891 or 1892 for it. By 1994 the railroad was done with it and sold it for $1, '
'on the condition that it be moved. The whole station was rolled to this lot in 1996 and turned into a museum.',
look='Brick on a stone base with stepped up gable ends, and an iron platform roof far longer than the depot itself, running on to the baggage building. A Grand Trunk Western steam '
'engine, number 8300, stands beside it with a caboose. It was built in 1923, or 1926 by another account.',
hook='Sold for a dollar, if you could move it.',
accn='1111 5th Avenue NE, on Highway 150 north of the tracks. The county\'s museum list gives May 15 to October 15, Tuesday to Sunday, noon to 4. The state tourism page says by appointment, so call first. '
'The engine and the outside can be seen at any time.',
links=[L('Travel Iowa','https://www.traveliowa.com/places/illinois-central-railroad-depot/475'),SAH('NO184'),MUS,
L('Only In Your State','https://www.onlyinyourstate.com/iowa/one-remaining-unique-train-ia/')],hours='?',conf='mixed',brick='?',stars='3'),

N('capt-lee-mansion-independence-ia','Captain D. S. Lee Mansion','Independence','ia','mansion','standing',42.46859,-91.88497,'exact','view','walk','','1867',
'The house of the first mayor of Independence, who was also the first man from the county to volunteer in the Civil War. From 1917 it was swallowed by a hospital, which built on to it in 1923, 1930, 1950 and 1957. Those wings '
'are gone, and the brick house has come back into view. The county historical society owns it and is putting it right slowly: windows in 2016, sliding doors in 2019.',
look='A square Italianate house of soft brick on limestone, with a belvedere on the roof. A shadow on one brick wall shows where a side porch used to be.',
hook='A mansion that spent decades inside a hospital.',
accn='803 First Street East, beside the public library. Look from the sidewalk. The county\'s museum list says it is shown once a year on Flag Day, June 14.',
links=[FORM('24d37dc6-d354-416a-bc34-fa63b1be090d'),SOC('Captain D. S. Lee Mansion','captain-d-s-lee-mansion/'),MUS,W('Lee House (Independence, Iowa)')],
builder='David J. Roberts',archw='The National Register form names him.',brick='?',stars='3'),

N('munson-building-independence-ia','Munson Building','Independence','ia','inst','standing',42.47004,-91.89251,'exact','view','walk','','1893–1895',
'Perry Munson came to town as a blacksmith in the 1850s and left $5,000 for a school where young people could learn a trade. The building that came of it, opened in 1895, had a gymnasium in the '
'basement, classes in printing, woodworking, drafting and sewing, and the public library on the second floor. The library stayed until 2008.',
look='Brown pressed brick on a base of split field boulders, a red tile roof and a square tower with a steep four sided cap. Trim in terra cotta and stamped tin. Over the door sits a sculpted woman reading a book.',
hook='A blacksmith\'s gift, with a reader over the door.',
accn='210 2nd Street NE. Closed: look from the street. What it is used for now is not settled.',
links=[FORM('1dffce40-98a1-45a9-a4fc-f3d8c3dd1cec'),L('Clio','https://theclio.com/entry/140008'),SAH('NO188'),L('St. Louis Patina: Munson Building','https://stlouispatina.com/munson-building-independence-iowa/')],
brick='no',bcol='dark',stars='3'),

N('malek-theatre-independence-ia','Malek Theatre','Independence','ia','theatre','standing',42.46937,-91.89286,'exact','view','walk','','1946',
'The Grand theater here burned on March 3, 1945. The Malek family put up this one in its place, with 825 seats, in glass and neon. A trade paper set the opening for October 29, 1946, though the Register form dates the building 1947. It '
'closed in the 1990s and the roof began to leak. Volunteers have been bringing it back, partly on more than 100,000 donated aluminum cans, and the marquee lights are on again.',
look='A stepped tower of curved glass block between panels of beige, white and blue structural glass, with rough limestone on either side. Red, blue and orange neon runs through the marquee and the lobby.',
hook='Neon paid for with 100,000 aluminum cans.',
accn='116 2nd Avenue NE, half a block north of First Street. Closed for repairs when last reported: look from the sidewalk. No opening date was found.',
links=[FORM('ec8e27da-0ad2-440c-adb0-0e31e09c80c9'),L('Only In Your State: the lights are back on','https://www.onlyinyourstate.com/experiences/iowa/the-lights-are-back-on-at-this-abandoned-art-deco-theater-ia'),
L('Cinema Treasures','https://cinematreasures.org/theaters/786/comments'),SOC('Malek Theatre','?p=314')],
arch='Wetherell and Harrison',archw='The National Register form names the Des Moines firm.',conf='mixed',brick='no',stars='3'),

N('weins-building-independence-ia','Weins Commercial Building','Independence','ia','shop','standing',42.46980,-91.89360,'exact','view','walk','','1892',
'Theodore Weins built this block of two stores in 1892, when the money and the horse crowds were at their height. The Register form calls it the more elaborate of the only two '
'Romanesque shop buildings left in town from those years. The shop fronts below were redone in the early 1960s.',
look='Look above the shops. The bricks are set cornerwise so the wall is full of small wedge shaped hollows, two brick columns climb past the roof, heavy limestone arches span the middle, '
'and a row of terra cotta rosettes runs along the top under a stone with the date.',
hook='Brickwork laid cornerwise to catch the shadows.',
accn='129 and 131 2nd Avenue NE. Private shops: look from the sidewalk.',
links=[FORM('55321297-d76a-42bc-9473-94164cf79928'),L('St. Louis Patina: Second Avenue Northeast','https://stlouispatina.com/second-avenue-northeast-independence-iowa/')],brick='?',stars='2'),

N('st-james-episcopal-independence-ia','St. James Episcopal Church','Independence','ia','worship','standing',42.47031,-91.89297,'exact','view','walk','','1863–1873',
'A very small Gothic church, begun in the middle of the Civil War. The cornerstone went down on September 9, 1863, the first service was at Christmas, and the bishop consecrated it on May 8, 1864, all for $1,750. '
'The bell tower, the vestry and a skin of brick were added in 1873; what the first walls were made of is not recorded. It was painted gray in 1961, and in 2002 the paint came off and showed warm brick again.',
look='A guide to Iowa\'s buildings calls it a Gothic church miniaturized nearly to the scale of a dollhouse. Low buttresses, pointed side windows with painted glass, a tiny chimney on the front wall, and an iron railing from Megow\'s foundry.',
hook='A Gothic church nearly the size of a dollhouse.',
accn='East side of 2nd Avenue NE, just north of 2nd Street NE. Look from the sidewalk. Service times were not found.',
links=[SOC('St. James Episcopal Church','st-james-episcopal-church/'),SAH('NO189')],brick='?',stars='3'),

N('st-johns-catholic-independence-ia','St. John\'s Catholic Church','Independence','ia','worship','standing',42.47024,-91.89011,'exact','view','walk','','1911',
'The third church of a parish that built its first in 1856 and its second in 1864. This one, of 1911, was modeled on French churches of the 1400s. A tornado damaged it in 1953.',
look='Red brick trimmed with cast stone, and a pair of towers over the corner that show from far down the street.',
hook='',
accn='Northeast corner of 2nd Street NE and 4th Avenue NE. An active parish. Look from the street, or come for a service.',
links=[L('SAH Archipedia: Buildings of Iowa','https://sah-archipedia.org/node/12456'),L('Loras College: parish history','https://digitalcollections.loras.edu/items/show/5982')],brick='yes',bcol='red',stars='2'),

N('seeland-house-brewery-independence-ia','Seeland House and Brewery','Independence','ia','house','standing',42.47231,-91.88129,'exact','view','drive','','1859–1880s',
'Christian Seeland, from Baden in Germany, started a brewery here in 1859. It made 650 barrels of lager a year, the smaller of the town\'s two, with a copper kettle, a malt house and an ice house that held 250 tons. In '
'1873 he built this brick house beside it for $7,000. He died in 1888. A guide of 1993 says the brewery was then in ruins along the creek.',
look='A balanced Italianate front with a double door, narrow French doors on each side, and pale stones set into the window arches. The guide calls it one of the most handsome of its kind in Iowa. It has lost its cupola and porch.',
hook='A brewer\'s house with his brewery in ruins below.',
accn='1010 4th Street NE. A private home, being remodeled about 2020: look from the street only. The brewery ground is on the same private land in the trees by the creek, and how much is left is not known.',
links=[SAH('NO180'),SOC('two breweries','two-breweries-in-independence-now-maybe-a-new-one-2020/')],brick='?',stars='2'),

N('plane-house-independence-ia','Plane House','Independence','ia','house','standing',42.46636,-91.89211,'exact','view','drive','','1885',
'Robert Plane left Illinois in 1853 with a wagon full of hardware and opened what the Register form calls the first hardware store west of Dubuque. The great fire of 1874 cost him $22,000, with $6,000 of it insured. '
'He rebuilt, married again, and in 1885 had this house. His store went on until 1964.',
look='Stick Style, all geometry: flat boards cut the walls into panels, and each panel is filled with something different. Little wooden awnings covered in fish scale shingles hang over the windows. The '
'slate roof, now gone, was once striped in colors.',
hook='The house that a wagonload of hardware built.',
accn='301 3rd Avenue SE, on Highway 150. A private home: look from the sidewalk.',
links=[FORM('07ef5d08-08d3-490c-aa43-429d1e0f3716')],builder='Jacob Manz',archw='The National Register form names him from the owners\' oral history.',brick='no',stars='2'),

N('purdy-house-independence-ia','Purdy House','Independence','ia','house','standing',42.46715,-91.89690,'exact','view','drive','','1881–1882',
'The largest and fanciest of five houses of one pattern in Independence. Work began in 1881 and the Purdy family moved in on January 8, 1882. It had central heat and gas light. A later owner saw a picture of it at '
'work, wanted it at once, and took several months to talk her husband into it. They moved from Cedar Falls in 1985 and set about bringing it back.',
look='Redwood clapboard and heavy brackets, with a little bracketed hood on every window and a turned wooden spindle standing on each hood. Iron railings line the roofs. A low turret has a wooden finial.',
hook='A turned spindle stands over every window.',
accn='215 3rd Avenue SW. A private home: look from the sidewalk.',
links=[FORM('bdef9245-3c63-47f8-a339-ec3715c7d4e8')],builder='David J. Roberts',archw='The National Register form names him.',brick='no',stars='2'),

N('shellito-house-independence-ia','Shellito House','Independence','ia','house','standing',42.46588,-91.88904,'exact','view','drive','','1917',
'A wedding present. Dr. Amos Shellito and his wife had this house built for their son, also a doctor, and his bride. When it was finished in 1917 he was in France with the army, so his '
'parents hired a photographer and mailed him the house in pictures.',
look='A five bay Colonial Revival front in brick, still under its original red clay tile roof, with cut stone around the door and half circles of brick over the lower windows. A garage and garden wall match.',
hook='The groom first saw his house in the mail.',
accn='310 5th Avenue SE. A private home: look from the sidewalk.',
links=[FORM('acc7940f-e578-48ef-9af3-a781d54a41e8')],arch='Harry E. Netcott',archw='The National Register form names him.',brick='?',stars='2'),

N('oakwood-cemetery-independence-ia','Oakwood Cemetery','Independence','ia','burial','standing',42.46284,-91.89303,'exact','public','walk','','1868',
'The town\'s old burying ground, 13 acres between the highway and the river. The first lot was sold on June 9, 1868, though older stones, back to 1848, stand here too. The first mayor, Captain Lee, and the '
'family of Charles W. Williams, who made the town a racing capital, are buried here. The city took it over in 2005.',
look='The wrought iron fence of 1873, made in town by the blacksmith Frank Megow along with the urns and seats, and the Edwards Angel, carved by J. Lundy, a local stonecutter.',
hook='',
accn='At the south entry to Independence, off 3rd Avenue SE (Highway 150). A city cemetery with drives through it. No hours were found: go by daylight.',
links=[SOC('Oakwood Cemetery','oakwood-cemetary/')],brick='?',stars='2'),

N('rush-park-kite-track-independence-ia','Rush Park and the Kite-Shaped Track','Independence','ia','amuse','gone',42.46599,-91.91586,'area','public','walk','','1886–1906',
'For a few years this field was the center of American harness racing. Charles W. Williams, who had run a dairy farm, bred two trotters, Axtell and Allerton, that broke world records. He sold Axtell for $105,000 and in 1890 built '
'a mile track in the shape of a kite, with one turn and long straights. It was called the fastest track on earth. Nancy Hanks trotted a mile in 2:05 here in 1892. He added a three story hotel, '
'an opera house and an electric trolley. The crash of 1893 finished him. The last races were in 1904 and it closed in 1906.',
look='Open field and school ground. The great show barn, the last of the buildings, stood into the 1990s and was bulldozed for a drive-in and a parts store. A visitor in 2023 wrote that the track was a cornfield and that Williams\'s house '
'still stands. The address was not found.',
hook='The fastest track on earth is a cornfield.',
accn='West end of Independence, south of First Street West. The school district owns most of the ground, and its paved American Trotter Trail crosses the old site. The pin is on the trail. The exact line of the track was not found.',
links=[W('Rush Park'),SOC('American Trotter Trail','american-trotter-trail/'),L('Weekly Wilson: a visit in 2023','https://weeklywilson.com/?p=20009'),L('SAH Archipedia: Rush Park Show Barn','https://sah-archipedia.org/buildings/IA-01-NO197')],brick='?',stars='2'),

N('liberty-trail-bridges-independence-ia','Liberty Trail Bridges','Independence','ia','bridge','standing',42.46159,-91.91030,'area','public','walk','','about 1870 and 1898',
'Two old iron road bridges, saved from country crossings and put to work on a footpath. The Otter Creek Bridge, a 79 foot truss of about 1870 from northwest of Hazleton, is of unknown make. The state\'s '
'historians think it was moved once before, in 1874. The 280th Street Bridge is only 39 feet, one of eight the county bought in 1898 for $3,304.70 the lot.',
look='Two sizes of an old idea. The longer is a low sided truss put together with pins. The shorter is a kingpost, close to the simplest truss there is. The path follows the old Rock Island railroad bed.',
hook='Two iron bridges that retired to a footpath.',
accn='The Liberty Trail is a mile and a half long, from First Street West by West Elementary School to 20th Avenue SW at the state hospital grounds. The state puts the smaller bridge at the 6th Street SW park. '
'The pin is where the old railroad bed meets the creek, because the bridges themselves are under trees in the satellite picture.',
links=[DOT('otter-creek-bridge'),L('Iowa Department of Transportation: 280th Street Bridge','https://iowadot.gov/historicbridges/historic-bridges/280th-street-bridge'),
FORM('342a584e-772d-403a-9019-71c317267efe','National Register form, 280th Street Bridge (PDF)'),SOC('Liberty Trail','liberty-trail/')],
builder='D. H. Young',archw='The state\'s page names D. H. Young of Manchester for the 280th Street Bridge. The maker of the other is not known.',brick='no',stars='2'),

N('wapsipinicon-river-bridge-independence-ia','Wapsipinicon River Bridge','Independence','ia','bridge','standing',42.45956,-91.89094,'exact','public','walk','','1926–1927',
'Four concrete arches that carry Highway 150 into town from the south. The state highway commission drew it and the Miller-Taylor company built it for $57,530, finished in 1927. It was repaired in 1999 and is still the main road.',
look='From the riverbank, four even arches of 87 feet, filled solid above, 341 feet in all. A separate footbridge runs beside it.',
hook='',
accn='Iowa Highway 150 at the south edge of Independence, by the cemetery. A paved trail with its own bridge runs along the east side.',
links=[FORM('53eac20c-e3b3-46b3-b9f4-7a56e011446c'),DOT('wapsipinicon-river-bridge'),L('Bridge inspection record','https://bridgelookup.com/bridge/161331'),W('Wapsipinicon River Bridge')],
arch='Iowa State Highway Commission',builder='Miller-Taylor Construction Company',archw='The National Register form names both.',brick='no',stars='2'),

N('brandon-trail-bridge-ia','Brandon Trail Bridge','Brandon','ia','rail','standing',42.31319,-91.99319,'exact','public','walk','','1913',
'A concrete double arch built for electric trains. The Waterloo, Cedar Falls and Northern reached Brandon in August 1913 and the little town doubled to about 500 people. Passenger cars ran until the mid 1950s and freight until 1977. '
'Now the Cedar Valley Nature Trail crosses it. The flood of 2008 destroyed two of the trail\'s other old bridges, and this is the last working double arch of its time on the line.',
look='Two low arches of 50 feet each over Lime Creek, the shape the railway used all along its line. The best view is from the creek bank below the trail.',
hook='Built for an electric railway, used by bicycles.',
accn='Just east of Brandon, on the Cedar Valley Nature Trail, a short walk east from Finley Avenue near 330th Street, where a marker of 2023 tells its story. The trail lot in town is about half a mile west.',
links=[L('Rails to Trails Conservancy: the bridge in Brandon','https://www.railstotrails.org/trailblog/century-old-bridge-in-brandon-is-a-legacy-to-iowas-railroad-heyday'),
L('John Marvig: Brandon Trail Bridge','https://www.johnmarvigbridges.org/Brandon%20Trail%20Bridge.html')],th=[42.31207,-92.00372],thn='Cedar Valley Nature Trail lot in Brandon',
arch='Thomas Edsall Rust',builder='Gould Construction Company',archw='John Marvig\'s bridge site names Rust as the engineer and Gould, of Davenport, as the contractor. It dates the bridge 1914.',conf='mixed',brick='no',stars='3'),

N('richardson-jakway-house-ia','Richardson-Jakway House','Aurora','ia','house','standing',42.58880,-91.72959,'exact','public','walk','','1851',
'The last house of a vanished town. Abiathar Richardson, from Maine, built it in 1851 and in 1857 laid out a village around it called Buchanan, or Buffalo Grove, or Mudville. The house was its post office, '
'polling place and stage stop. When the railroad went by to the north in 1886, the town picked up its buildings and moved to Aurora. This one stayed.',
look='A plain two story house of hewn oak sided in black walnut, once painted barn red and called the old red house. A loop path with signs goes around it and the town site, and there is a bit of old stonework, a cellar or a cave, to the north.',
hook='A whole town moved away and left its first house.',
accn='Jakway Forest Park, 2791 136th Street, about 2 miles south of Aurora. A county park, open every day from 6 am to 10:30 pm. The house is kept locked. The county conservation board opens it for groups on request.',
links=[L('Silos and Smokestacks','https://www.silosandsmokestacks.org/attraction/richardson-jakway'),L('County conservation board: the historic site','https://mycountyparks.com/County/Buchanan/Park/Jakway-Park/Activities.aspx'),
FORM('9ee3d7a4-4ef2-4563-bd03-e1bb0e4c96e4'),W('Richardson-Jakway House')],builder='Abiathar Richardson',archw='The county conservation board says he built it.',brick='no',stars='3'),

N('fontana-mill-dam-hazleton-ia','Fontana Mill Dam','Hazleton','ia','mill','ruins',42.60423,-91.90909,'exact','public','walk','','1849–1912',
'Ike Richmond dammed Otter Creek here in 1849 to run a sawmill, and later a gristmill. Floods kept taking the dam. Adam Kiefer, who had the mill from the mid 1890s to 1912, finally built it in concrete. His son and '
'a friend gave the place a fancy name, Fontania Park, and it has been Fontana since. The mill is gone.',
look='Water still pours over Kiefer\'s dam from a wide pond. The park\'s big shelter stands on the mill\'s old foundation, with the millstones set out beside it.',
hook='Picnic on the foundation of the old mill.',
accn='Fontana Park, 1883 125th Street, a county park south of Hazleton. Open 6 am to 10:30 pm. Keep off the dam.',
links=[L('County conservation board: Fontana Mill','https://mycountyparks.com/County/Buchanan/Park/Fontana-Park/Events/2366/Buchanan-County-History-Fontana-Mill'),SOC('mills of the county','mills-of-buchanan-county/')],
builder='Adam Kiefer',archw='The county conservation board says he completed the present concrete dam.',brick='no',stars='2'),

N('state-savings-bank-quasqueton-ia','State Savings Bank','Quasqueton','ia','bank','standing',42.39465,-91.76147,'exact','open','drive','','1852; rebuilt 1902',
'A warehouse of 1852 in disguise. It was three stories when Quasqueton was a mill town and trading center. In 1902 the top story came off and a new brick front in the latest style went on, with a bank in the north half and a '
'shop in the south. It is the only brick store left in town, and holds the local museum.',
look='An uneven front: the bank\'s half has arched windows and rises a little higher than the shop\'s half. The vault and the stamped tin ceilings are still inside. A block away the '
'river runs over rock rapids where the mill dam was.',
hook='Lost a story, gained a vault.',
accn='103 North Water Street. The Quasqueton Area Historical Society\'s museum. The county\'s museum list gives weekends and holidays from 1 to 3, Memorial Day to Labor Day. Check first.',
links=[FORM('043354f5-12fd-401f-ab88-2c35a04fec8d'),MUS,W('State Savings Bank (Quasqueton, Iowa)'),L('Iowa Whitewater: Quasqueton Dam','https://www.iowawhitewater.org/lhd/LHDquasqueton.html')],hours='?',brick='?',stars='2'),

N('pleasant-grove-presbyterian-chatham-ia','Pleasant Grove Presbyterian Church','Littleton','ia','worship','standing',42.53358,-92.02308,'exact','ask','drive','','1907',
'A country church in the twin villages of Chatham and Littleton, put up in 1907 for $2,910.35 in place of one of 1865. The last members closed it in 2014. The Littleton and Chatham '
'Historical Society took it on as a museum.',
look='Nearly square, with the entrance and a capped bell tower at one corner and pointed windows. The stained glass look is a plastic film from a later anniversary, which the society meant to take off. A small bracketed hood shelters the door.',
hook='',
accn='601 State Street (175th Street, County Road D-16) in Chatham, next to Littleton. A small museum with no set hours: the county\'s museum list says to call. The outside can be seen from the road.',
links=[FORM('fd2b2072-6487-43b6-afa2-4a9fec3f5376'),MUS],builder='F. W. Chapman',archw='The National Register form names Chapman, of Waterloo, as the carpenter.',brick='no',stars='2'),
]

PIN_NOTES={
'taylors-ford-bridge-ia':'On the old arched span, plain on the satellite picture beside the newer road bridge.',
'underground-independence-ia':'The street address, matched to the building on the south side of the street.',
'kings-hall-independence-ia':'The large hall at 330 First Street East, matched by its address and size.',
'illinois-central-depot-independence-ia':'On the depot, with the long platform roof and the engine beside it on the satellite picture.',
'capt-lee-mansion-independence-ia':'The street address, matched to the house beside the library.',
'munson-building-independence-ia':'The street address, matched to the red tile roof.',
'malek-theatre-independence-ia':'The street address and the position in the Register form, matched to the building.',
'weins-building-independence-ia':'The street address, matched to the building at the north end of the row.',
'st-james-episcopal-independence-ia':'The street address, matched to the small church with its long hall behind.',
'st-johns-catholic-independence-ia':'On the church with its two towers at the street corner.',
'seeland-house-brewery-independence-ia':'The street address, matched to the house. The brewery ruins were not seen.',
'plane-house-independence-ia':'The street address, matched to the house on the satellite picture.',
'purdy-house-independence-ia':'The street address, matched to the house on the satellite picture.',
'shellito-house-independence-ia':'The street address, matched to the red tile roof.',
'oakwood-cemetery-independence-ia':'In the middle of the cemetery.',
'rush-park-kite-track-independence-ia':'On the American Trotter Trail where it crosses the old racing ground. The line of the track was not found.',
'liberty-trail-bridges-independence-ia':'Where the old railroad bed crosses the creek. The bridges are hidden by trees and could not be picked out.',
'wapsipinicon-river-bridge-independence-ia':'On the middle of the highway bridge.',
'brandon-trail-bridge-ia':'On the trail bridge, plain on the satellite picture.',
'richardson-jakway-house-ia':'On the house, with the loop path around it.',
'fontana-mill-dam-hazleton-ia':'On the dam, with water going over it on the satellite picture.',
'state-savings-bank-quasqueton-ia':'The street address, matched to the flat roofed building on the west side of the street.',
'pleasant-grove-presbyterian-chatham-ia':'On the church at the corner, from the position in the Register form and the satellite picture.',
}
