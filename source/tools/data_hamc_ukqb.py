# Hamilton County, New York (the central Adirondacks): Great Camps and the Raquette Lake railway, Long Lake and Lake Pleasant.
# Camp Uncas, Echo Camp, Whelan Camp and Camp Taiga, Dollar Island Camp on Fourth Lake, The Hedges on Blue Mountain Lake;
# the Raquette Lake Railway's terminus and the Marion River Carry; the ruined Nehasane station at Lake Lila; the Adirondack
# Hotel and the wreck of the steamboat Buttercup in Long Lake; Raquette Lake's 1927 chapel; Colonel Peck's grave.
# Read from Wikipedia, the National Register records and forms, the William G. Pomeroy Foundation's marker pages, the
# Adirondack Explorer, the Open Space Institute, the Hamilton County tourism pages, the Hedges' own page and the NYGenWeb list.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'hamc_ukqb','label':'Hamilton County (Adirondacks), New York','added':'2026-12-17 15:49'}

PLACES=[
N('camp-uncas-raquette-lake','Camp Uncas (J. P. Morgan\'s Great Camp), Lake Mohegan','Raquette Lake','adk','inst','standing',43.74389,-74.64806,'area','ask','drive','','1893–1895',
  'The second Great Camp William West Durant built for his own use, after he had to sell Camp Pine Knot: built on 110-acre Lake Mohegan near Sagamore of logs felled on the property, with all the iron hardware forged on site. Durant sold it in 1896, with 1,100 acres, to J. Pierpont Morgan, whose family kept it until 1947, when it went to the widow of Alfred Gwynne Vanderbilt; General and Mrs. George Marshall entertained Madame Chiang Kai-shek there in 1949. After a foundation and the Rockland County Boy Scouts it went back to private use in 1975, and it was made a National Historic Landmark on October 7, 2008.',
  look='Wikipedia describes the main lodge and dining hall as built of logs not notched together in the usual way but pinned at bevelled corners, the dining hall with 12-foot walls, a cathedral ceiling 20 feet high and a huge fireplace, and floors, walls and ceilings of polished planks and peeled logs. Interior not checked. It is a private home on a private lake.',
  hook='J. P. Morgan\'s log camp, with every hinge forged on the spot.',
  accn='Privately owned; no tours or public visiting found, and no public view of the buildings was found in the sources read. The Mohegan Lake Road that leads in is a private way. Great Camp Sagamore, open for tours, is about 2.5 km north.',
  links=[W('Camp Uncas'), NR('86002937','Camp Uncas')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='William West Durant', archw='National Register record (architect Durant, William West) and Wikipedia'),

N('echo-camp-raquette-lake','Echo Camp (Governor Lounsbury\'s camp), Long Point','Raquette Lake','adk','inst','standing',43.82389,-74.63583,'site','boat','boat','','1883',
  'A Great Camp built in 1883 for Connecticut governor Phineas C. Lounsbury on the tip of Long Point, beside Camp Pine Knot, in the manner of William West Durant. Its main buildings were nearly the same as two camps of 1880 nearby, Camp Fairview on Osprey Island and The Cedars on Forked Lake, which are both gone. It was a girls\' summer camp from the mid-1940s to the mid-1980s, was sold in 1986 and is a private summer home.',
  look='Wikipedia: built of locally felled logs, a separate building for each use; the main lodge is a one-floor log hall between twin two-story log towers, which give it the look of a villa. Inside are polished planks and narrow wainscoting and big half-round clerestory windows, and twig work on the verandas and eaves; some buildings keep their applied cedar-bark sheathing. Interior not checked.',
  hook='A log villa with twin towers, the last of three look-alike camps of the 1880s.',
  accn='Private summer home on Long Point, which has no road; seen only from Raquette Lake by boat. Do not land. Camp Pine Knot and St. William\'s are on the same point.',
  links=[W('Echo Camp'), NR('86002939','Echo Camp')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Charles H. Blanchard', archw='National Register record (architect Blanchard, Charles H.)'),

N('camp-taiga-long-lake','Camp Taiga','Long Lake','adk','inst','standing',43.9936,-74.4099,'area','boat','boat','','1890s–1909',
  'A small log cabin on the west shore of Long Lake, built between 1890 and 1903, probably by a Long Lake guide to put up "sports" who came to hunt and fish. A New York City family bought it in 1903 and gave it the rustic dress of a much larger Great Camp before selling it in 1909, the year Suburban Life magazine pictured it. Elizabeth Havens, a Rockefeller relative who owned the neighbouring Camp Kee-o-nekh, had it from 1925 to 1957; it is privately owned and was listed on the National Register in 2017.',
  look='A 700-square-foot cabin of unpeeled split logs set upright, palisade-style, against a log frame, on a loose-stone foundation, with a full-width porch facing the lake about 100 feet from the shore. Inside, the Register form describes a big stone fireplace, birch-bark wallpaper above a log chair rail and rough cedar-bark panelling below. Interior not open.',
  hook='Great Camp style in 700 square feet: birch-bark wallpaper in a guide\'s cabin.',
  accn='Private; reached by a private lane off Kickerville Road, which is not a way in for visitors. Seen from Long Lake by boat, about a mile and a half north of the hamlet by water; do not land.',
  links=[W('Camp Taiga'), NR('100001068','Camp Taiga'), ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/d3ba32f4-65ae-4e44-add8-a514757f4c07']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('dollar-island-camp-inlet','Dollar Island Camp, Fourth Lake','Inlet','adk','inst','standing',43.76053,-74.80579,'site','boat','boat','','about 1885',
  'A log camp built about 1885 by the Fourth Lake guide Fred Hess for Dr. Edward S. Gaylord, a New Haven dentist, on a quarter-acre island little bigger than the building. It is believed to be among the oldest buildings in the town of Inlet, older than the hamlet, which was not settled until the 1890s, after William Seward Webb\'s railroad reached Old Forge in 1893. A flagpole on the island was once used to call the mail boat or the "pickle boat", Fourth Lake\'s floating store; the camp stayed in private hands and was listed on the National Register in 2017.',
  look='A two-story front-gabled main section of horizontal split logs 10 to 14 inches thick, the gaps stuffed with oakum, joined by a wrap-around porch on rustic log posts to a small log kitchen and a shed of upright logs; a tiny shingled pump house on the dock survives from the early 1900s. The Register form says pencil marks reading "Hess" are on the roof panelling inside. Private.',
  hook='A guide-built log camp that fills its own island.',
  accn='Private island and camp in the middle of the Hamilton County end of Fourth Lake, about half a mile from the hamlet of Inlet. Seen from the water only; do not land.',
  links=[NR('100000892','Dollar Island Camp'), ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/17ea7a9c-c7c6-4d95-af45-72688d898d3b']],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Fred Hess', archw='National Register record (Hess, Fred) and its nomination: built about 1885 by the guide Fred Hess'),

N('the-hedges-blue-mountain-lake','The Hedges (Duryea camp)','Blue Mountain Lake','adk','hotel','standing',43.85515,-74.45380,'site','open','drive','hotels','1882–1930s',
  'A Great Camp on Blue Mountain Lake, from about 1890 to 1920 the summer home of Hiram B. Duryea; the Main Lodge went up in 1882 and the gambrel-roofed Stone Lodge in 1900–03. Duryea was killed by one of his sons in 1914, and after the other son\'s suicide Richard J. Collins, the caretaker of Sagamore, bought it in 1920 and made it a resort, adding a rustic dining hall in 1925 and eight cottages on the shore in the 1930s; the Collins family ran it until 1972. In 2018 it was sold to a group of about sixty families, many of them old guests, and it is still a resort.',
  look='About 30 buildings and structures. The Main Lodge is a two-story wood-framed building with a mansard roof; the Stone Lodge is a two-story stone building with a gambrel roof; nine buildings survive from the Duryea years. Guests stay in them; the inside of the lodges was not checked for visitors who are not staying.',
  hook='A Great Camp with a murder in its past, still taking guests every summer.',
  accn='A working resort, 122 Hedges Road off Route 28. Its own page gives the season as early June to mid-October and takes reservations; it is a place to stay, not a museum, so ask at the office before walking the grounds.',
  links=[W('The Hedges'), NR('09000155','The Hedges'), ['The Hedges','https://thehedges.com/']],
  conf=None, th=None, thn=None, brick='?', hours='Resort season early June to mid-October (2027: June 9 to October 11)'),

N('raquette-lake-railway-terminus','Raquette Lake Railway terminus (station and hotel foundations)','Raquette Lake','adk','rail','traces',43.81377,-74.65673,'site','view','drive','stations,hotels,burned','1900–1934',
  'The Raquette Lake Railway ran about 18 miles from the New York Central at Clearwater (Carter) to this hamlet from 1900 to 1934, and Raquette Lake Steamboat Company boats took its passengers on to the camps and hotels. The station, built about 1900, came through the fire of February 20, 1927 that burned the Raquette Lake House hotel (built 1903, enlarged 1916), a casino, the general store and three steamers; the hotel was never rebuilt. The line was abandoned with the ICC\'s approval in the 1930s, the station became a restaurant, and it burned in 1972.',
  look='State historic markers placed in 2021 stand at the station site, the old rail bed and the hotel site. The marker pages say the station\'s foundation and the hotel\'s foundation could still be seen in 2021. Raquette Lake Supply beside them, rebuilt after the 1927 fire, is still the general store and keeps its old glass display cases.',
  hook='Where the train met the steamboats: the end of the line in the middle of the woods.',
  accn='In the hamlet of Raquette Lake, at Mick Road and Dillon Road by the general store. The markers are beside the road; the foundations are on private lots, so look from the road. The store is a working business.',
  links=[['Pomeroy Foundation marker: Train Station','https://www.wgpfoundation.org/historic-markers/train-station-4'],['Pomeroy Foundation marker: Former Railbed','https://www.wgpfoundation.org/historic-markers/former-railbed-3'],['Pomeroy Foundation marker: Former Hotel','https://wgpfoundation.org/historic-markers/former-hotel-2'],['Raquette Lake Supply history','https://adk.bar-z.com/node/1788']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('raquette-lake-chapel','Raquette Lake Chapel','Raquette Lake','adk','worship','standing',43.81414,-74.65558,'exact','view','drive','','1927–1928',
  'After the fire of February 1927 the Huntington heirs, of Camp Pine Knot, sold the site of a former railroad car shed to the Church of the Lakes of Inlet on September 10, 1927, and a chapel was built and dedicated in the winter of 1927–28. John Blanchard was the contractor and his son Paul Blanchard designed its unusually shaped windows; stone was hauled in for the foundation. It belonged to the Church of the Lakes until 1970 and has been an independent Protestant church since.',
  look='A small chapel with distinctive windows on a hauled-stone foundation. The sources read do not describe the walls or the inside. Service times not found.',
  hook='A church built on the railroad\'s car shed lot the year the village burned.',
  accn='224 Main Street in the hamlet. A working church; look from the street, and go in only for a service. No service times found on a page of the church.',
  links=[['Raquette Lake Chapel history','https://adk.bar-z.com/node/1766']],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='John Blanchard', archw='Raquette Lake history page (bar-z): John Blanchard contractor; his son Paul Blanchard designed the windows'),

N('marion-river-carry-railroad','Marion River Carry Railroad route','Raquette Lake','adk','rail','traces',43.83465,-74.54569,'area','public','boat','','1899–1929',
  'The carry round the rapids between the Marion River and Utowana Lake was the link in the steamboat route from Raquette Lake to Blue Mountain Lake. W. W. Durant dammed the river at the Utowana end in 1879, and in 1899–1900 a railroad was laid along the carry: 1,320 yards long, said to be the shortest standard-gauge railroad in the United States. It ran until 1929; the saving of one of its locomotives in 1947 started the Adirondack Museum, where the engine and short passenger cars are shown.',
  look='The canoe carry, a short, nearly level path, follows the railroad\'s route between the Marion River and Utowana Lake. The sources read do not say whether any rails, ties or platforms are left along it.',
  hook='The shortest standard-gauge railroad in America, now a canoe carry.',
  accn='The carry was bought by the Open Space Institute in 2013 to keep it open, and the state added it to the Forest Preserve in 2017; paddlers use it on the Raquette Lake to Blue Mountain Lake route. It is reached by canoe or kayak.',
  links=[W('Marion River'), ['Open Space Institute: Marion River carry preserved','https://www.openspaceinstitute.org/news/historic-adirondack-marion-river-canoe-trail-preserved'], ['Adirondack Explorer: Marion River carry added to Forest Preserve','https://adirondackexplorer.org/tag/utowana-lake']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('nehasane-station-lake-lila','Nehasane station (ruin), Lake Lila','Long Lake','adk','rail','ruins',44.00435,-74.77597,'site','public','boat','stations','1890s',
  'The station on William Seward Webb\'s railroad that served Nehasane, his 200,000-acre private preserve, and its lodge on Lake Lila. When the state bought the land round the lake in 1979 the lodge was razed and the station was left; the ground is now the William C. Whitney Wilderness. It is the only structure left from the centre of the estate.',
  look='A small depot and a telegraph operator\'s office beside the tracks of the Remsen–Lake Placid travel corridor, below Mount Frederica. A 2017 hiker saw its roof caving in, and a list of surviving stations says the station and the office have both caved in.',
  hook='The private station of a 200,000-acre preserve, falling in by the tracks.',
  accn='State Forest Preserve land. The Lake Lila parking area is at the end of a gravel road of about 5.5 miles off Sabattis Road, closed from about early December to mid-May; the station is across the lake, a paddle of about 2.9 miles. The tracks are a state rail corridor: keep off the rails. The sources read give no marked trail to the station.',
  apart='forest-lodge-lake-lila: the station by the tracks, a separate building from Webb\'s razed lodge on the lake shore',
  links=[['Center for Land Use Interpretation: Nehasane train station','https://clui.org/projects/adirondack/explore-adirondack_park/nehasane-train-station'], ['Adirondack Daily Enterprise: paddle and hike to Frederica\'s lookout','https://www.adirondackdailyenterprise.com/news/outdoors/2017/08/paddlehike-to-fredericas-lookout/'], ['Existing stations: Hamilton County','https://ny.existingstations.com/w//index.php/Hamilton']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('adirondack-hotel-long-lake','Adirondack Hotel','Long Lake','adk','hotel','standing',43.97396,-74.42242,'exact','open','drive','hotels','1899–1901',
  'A mid-sized wooden hotel of the kind once common in the Adirondacks, on Route 30 above Long Lake. Wikipedia says it was built in 1901 by Patrick Moynehan of Glens Falls to replace the Lake House of 1878–79, which burned that year; the Adirondack Explorer says it was built in 1899 by locals after a fire in 1898. It was sold to the Jennings family of Long Lake in 1914; Carol and Art Young bought it run-down in 1990 and kept it open, and her niece Colleen Coughlin and her husband bought it at the end of 2024.',
  look='The outside has been re-covered with live-edge siding; inside is a Victorian dining room and a bar. Still a hotel, restaurant and bar.',
  hook='The hotel that outlived the hotel age, with a bar full of regulars.',
  accn='1245 Lake Street (Route 30) in the hamlet. A working hotel, restaurant and bar: go in as a customer. The Adirondack Explorer said it was open seven days a week, year round, under the Youngs; hours not read from the hotel\'s own page.',
  links=[W('Adirondack Hotel'), ['Adirondack Explorer: the Adirondack Hotel','https://www.adirondackexplorer.org/?p=319346']],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  builder='Patrick Moynehan', archw='Wikipedia: erected by Patrick Moynehan, a businessman from Glens Falls'),

N('buttercup-steamboat-wreck-long-lake','Wreck of the steamboat Buttercup','Long Lake','adk','curio','standing',43.967253,-74.418043,'area','public','drive','','1880s; raised 1959',
  'Buttercup was one of W. W. Durant\'s steamboats, carrying guests from Long Lake to Raquette Falls. On the night of August 7, 1885 she disappeared; the Glens Falls Post-Star reported she was supposed to have been scuttled, and suspected local guides who were feuding with the steamboat company (a 1959 report gives the year as 1882). Amateur divers George Boudreau and Franklin McIntyre found the wreck about 500 feet from the Sagamore dock on September 12, 1959, and it was raised.',
  look='The recovered wreckage was put on show behind the Long Lake Town Offices, and a state historic marker of 2021 stands at 1130 Deerland Road. The marker page says it could be seen as of 2021; not checked since.',
  hook='A steamboat sunk by angry guides, found by divers 74 years later.',
  accn='On the grounds of the Town of Long Lake\'s offices, 1130 Deerland Road, which the town owns. Look from the town grounds during business; the pin is the marker\'s point.',
  links=[['Pomeroy Foundation marker: Buttercup','https://www.wgpfoundation.org/historic-markers/buttercup']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('colonel-peck-grave-lake-pleasant','Colonel Peck\'s Grave (Peck\'s Clearing)','Lake Pleasant','adk','burial','standing',43.47104,-74.34799,'site','public','hike','cemeteries','1825–1861',
  'A small family burying ground in the woods on what was Peck\'s Farm, which the Peck family bought in 1811 and farmed for decades. Colonel Loring Peck, Hamilton County\'s only Revolutionary War officer, died July 29, 1833 in his 90th year; his wife Jane (died 1825) and Loring Peck Jr. (died 1861) lie here too. Selah Satterlee, who died of smallpox, was buried here at night because Speculator\'s board of health would not let him into the village cemetery; at least five more are believed buried here unnamed.',
  look='Several old headstones inside a simple stone wall. The Peace Pipe Chapter of the Daughters of the American Revolution put a bronze plaque on the colonel\'s stone in 1935.',
  hook='A Revolutionary colonel\'s grave a short walk into the woods, and a smallpox burial at night.',
  accn='On state land. The trail leaves the left side of South Shore Road 1.9 miles from the corner of Route 30 and Downey Road, at a "Peck\'s Farm" sign; it is 1.3 miles round trip with about 125 feet of climb and crosses a board bridge. No parking area named in the sources read: pull off where it is safe.',
  links=[['Hamilton County tourism: Colonel Peck\'s Grave','https://www.experienceouradirondacks.com/hiking/colonel-pecks-grave'], ['Hamilton County NYGenWeb: small cemeteries of Lake Pleasant','https://www.hamilton.nygenweb.net/cemeteries/lakesmall.html']],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
'camp-uncas-raquette-lake':'Wikipedia\'s point by Lake Mohegan; the leaf-off aerial shows a clearing with a road and several buildings round it near the shore, but which is the lodge was not settled, so the pin is the area.',
'echo-camp-raquette-lake':'Wikipedia\'s point at the tip of Long Point; the aerial shows the camp\'s buildings round it in the trees and along the shore.',
'camp-taiga-long-lake':'Wikipedia\'s point on the west shore of Long Lake; the aerial shows woods with several small camps along the shore below it, and which is Taiga was not settled, so the pin is the area.',
'dollar-island-camp-inlet':'OpenStreetMap\'s point for Dollar Island in Fourth Lake; the camp fills the east end of the island.',
'the-hedges-blue-mountain-lake':'OpenStreetMap\'s building "Old Main" at The Hedges, the 1882 Main Lodge; the Stone House is 45 m south-west.',
'raquette-lake-railway-terminus':'The Pomeroy Foundation\'s point for its Train Station marker at 126 Mick Road; the LiDAR shows a rectangular foundation right at the pin between the road and the shore, and the hotel and rail-bed markers are 60 m away.',
'raquette-lake-chapel':'OpenStreetMap\'s building at 224 Main Street, the address the chapel\'s history gives.',
'marion-river-carry-railroad':'OpenStreetMap\'s "Canoe Carry" path between the Marion River and Utowana Lake; the LiDAR shows a long even grade through the pin, the line of the carry; area pin.',
'nehasane-station-lake-lila':'An OpenStreetMap building beside the rail corridor near the Nehasane point; the leaf-off aerial shows a small roofed building right against the cleared line of the tracks.',
'adirondack-hotel-long-lake':'OpenStreetMap\'s hotel at 1245 Lake Street, beside Wikipedia\'s point.',
'buttercup-steamboat-wreck-long-lake':'The Pomeroy Foundation\'s point for its Buttercup marker at the town offices; area pin.',
'colonel-peck-grave-lake-pleasant':'OpenStreetMap\'s cemetery "Col Peck\'s Grave", at the end of a mapped path, on state land; the aerial shows only woods, as expected for a small walled plot.',
}
