# Oldest buildings in Indiana, part 1: rows of Wikipedia's list that the Atlas did not have.
# Read from the National Register forms of Vevay, New Harmony, Rising Sun, Brookville, Madison, Little Cedar Grove church, the Vance-Tousey
# House, the Old Cathedral and Mont Clair, state and local markers, and the pages of the people who run the open ones.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/' + n + '.pdf']

OLDIN=['Wikipedia: oldest buildings in Indiana', 'https://en.wikipedia.org/wiki/List_of_the_oldest_buildings_in_Indiana']
VEVAY=NR('100004722','Vevay Historic District')
HARMONY=NR('66000006','New Harmony Historic District')

BATCH={'key':'lpold_ina','label':'Oldest buildings, Indiana, part 1','added':'2026-12-23 05:20'}

PLACES=[
N('mont-clair-vincennes','Mont Clair','Vincennes','in','mansion','standing',38.65927,-87.46951,'exact','ask','drive','','c. 1806–1808; enlarged c. 1860; remodeled 1911',
  'The brick farmhouse inside this mansion was made from the farm itself: its bricks were fired on the place, from clay dug there. Nathaniel Ewing built it between 1806 and 1808, when Indiana was still a territory. It grew about 1860, and in 1911 the architect John Burke Bayard turned it into a columned Neoclassical house.',
  look='Brick walls, mostly under stucco, with two-story wooden Corinthian columns, five chimneys, copper roofs and limestone balustrades. The farm keeps a carriage house, a hay barn of 1911 and silos of about 1920. The inside was not checked.',
  hook='A frontier farmhouse hidden inside a mansion.',
  accn='A private family farm southeast of Vincennes, not open. The house stands on a ridge a quarter mile up a drive from State Road 61, inside a 60-acre maple grove, so it is not likely to show from the road. Do not go up the drive without asking.',
  links=[['National Register form: Mont Clair','https://npgallery.nps.gov/GetAsset/1930dbb6-36af-4808-8422-786b1aee67ed'],OLDIN],brick='?',
  arch='John Burke Bayard',archw='The National Register form names John Burke Bayard as architect of the 1911 remodeling'),

N('kintner-mcgrain-house-corydon','Kintner-McGrain House (Cedar Glade)','Corydon','in','house','standing',38.21801,-86.12585,'exact','view','drive','','1808 by tradition',
  'Townspeople hid in this house when John Hunt Morgan\'s Confederate raiders came through Corydon in July 1863. Jacob Kintner is said to have built it in 1808 and to have piped spring water to the house, the barns and his tanyard. The state marker gives 1808 too, but the state\'s own historians later wrote that they could not verify the date: the county\'s deed records only begin in 1809. In 1849 it was traded for a business building in Louisville.',
  look='A rambling L-shaped brick house in the late Federal style, close to the road on the north side of town. It is named for the big red cedars Kintner planted in front. A state marker stands by the road. The inside was not checked.',
  hook='A refuge during Morgan\'s Raid, swapped for a store in Louisville.',
  accn='A private house at 772 North Capitol Avenue (the old State Road 135), not open as far as any page read says. Look from the road and the marker.',
  links=[W('Kintner-McGrain House'),['Indiana Historical Bureau: review of the Cedar Glade marker','https://secure.in.gov/history/files/31.1992.1_Cedar_Glade_Revised.pdf'],['Historical Marker Database: Cedar Glade 1808','https://www.hmdb.org/m.asp?m=126306'],NR('73000017','Corydon Historic District')],conf='mixed',brick='yes'),

N('she-coon-saloon-vevay','She-Coon Saloon (316 Ferry Street)','Vevay','in','hotel','standing',38.74823,-85.06748,'exact','view','drive','','c. 1810',
  'Flatboat crews going up and down the Ohio drank here. The narrow building is described as Vevay\'s first business and the first saloon in the area, and a local legend puts Daniel Boone among its overnight guests. Much later a tapestry artist, a banker\'s daughter named Tandy, lived in it and hung her work in the old barroom.',
  look='A small two-story brick building only two windows wide, covered in stucco, with a hipped roof and a stone foundation. It runs back along an alley to a one-story wooden addition. Look for the plain doorway with narrow side windows and a stone stoop. The inside was not checked.',
  hook='A flatboatmen\'s bar with a name nobody would pick today.',
  accn='Seen from the sidewalk on Ferry Street, in the middle of downtown Vevay. No page read says what is in it now or whether it opens.',
  links=[VEVAY,OLDIN],brick='no'),

N('john-work-house-tunnel-mill-charlestown','John Work House and Tunnel Mill','Charlestown','in','house','standing',38.48165,-85.62602,'exact','ask','drive','burned','c. 1811; mill tunnel 1810s; mill burned 1927',
  'Rather than build a longer millrace, John Work sent his water through a hill. Five men spent two and a half years and 650 pounds of gunpowder on a tunnel 314 feet long through a limestone bluff, and the gristmill it fed ran for a century. His own house, built about 1811, still stands above Fourteen Mile Creek. The mill burned on August 1, 1927, and the land became a Scout camp the next year.',
  look='The house with its long later addition, the tunnel, what is left of the mill, and the family cemetery where Work was buried in 1832. The state marker calls it a brick Federal house; Wikipedia says it was built of heavy poplar boards. The inside was not checked.',
  hook='A mill fed by a tunnel blasted through a hill.',
  accn='Owned by the Lincoln Heritage Council of Scouting America, as part of the Tunnel Mill camp at 3913 Tunnel Mill Road. Not open to the public. In 2026 the council said it would sell the 142 acres, and Indiana Landmarks put the camp on its list of most endangered places while a friends group tried to buy it. A state marker for the house stands on Tunnel Mill Road; ask before going past it.',
  links=[W('John Work House and Mill Site'),['Indiana Landmarks: 10 Most Endangered','https://www.indianalandmarks.org/?p=163215'],['Historical Marker Database: John Work Home and Mill','https://www.hmdb.org/m.asp?m=206815']],conf='mixed',brick='?'),

N('little-cedar-grove-baptist-church-brookville','Little Cedar Grove Baptist Church','Brookville','in','worship','standing',39.38731,-84.98155,'exact','open','drive','','1812',
  'The six small holes across the front are called rifle ports on the state marker. The church\'s National Register form says they only held the builders\' scaffolding. Another story says the New Madrid earthquake of December 1811 scared the congregation into building at last. It was first used on August 1, 1812, and the state marker calls it the oldest church in Indiana still on its original site.',
  look='A plain two-story brick meeting house with a roof of cedar shakes, its brick laid in Flemish bond and baked on the spot. Inside are a balcony on hewn log posts, a raised pulpit (a copy) with a "probationer\'s bench" before it, three original pews and a charcoal pit set in the floor for heat. Rough old gravestones stand behind.',
  hook='Rifle ports, or just holes for the scaffolding?',
  accn='At U.S. 52 and Little Cedar Road, three miles southeast of Brookville. The Brookville Historical Society bought the church in 1905 and restored it. The county calls it open as a historic site, but no page read gives any days or hours, so ask locally if you want to go in.',
  links=[W('Little Cedar Grove Baptist Church'),NR('90000366','Little Cedar Grove Baptist Church'),['Indiana Historical Bureau: the state marker','https://www.in.gov/history/state-historical-markers/find-a-marker/little-cedar-grove-baptist-church']],conf='mixed',brick='yes',hours='?',
  builder='Thomas Carter; Thomas Winscott',archw='The National Register form says the congregation hired Thomas Carter, a carpenter, and Thomas Winscott, a mason'),

N('detraz-house-roxy-vevay','Aunt Lucy Detraz House (Roxy House)','Vevay','in','house','standing',38.74433,-85.06990,'exact','view','drive','','1814',
  'A scene in a novel happens on this house\'s back porch. Edward Eggleston, who was born in Vevay, set part of his book Roxy here, on the two-story porch that looks over the river, and the house has been called the Roxy House since. The Register form thinks it the oldest house left from the town\'s Swiss Detraz family.',
  look='A long, plain wooden house of heavy timber framing under clapboard, with close eaves and almost no trim. The right side is the 1814 house. The left side was one story high until an addition in 2006 raised it to match. The inside was not checked.',
  hook='The house in Edward Eggleston\'s novel Roxy.',
  accn='A private house at 405 West Market Street, not open. Look from the street; the famous porch is at the back.',
  links=[VEVAY,OLDIN],brick='no'),

N('mccormick-tavern-vevay','David McCormick Tavern','Vevay','in','hotel','standing',38.74907,-85.06677,'exact','view','drive','','c. 1814',
  'David McCormick ran a tavern in this corner house at about the time Vevay was laid out by its Swiss winegrowers, when most of the town was still cabins. None of the cabins is left. The low one-story wing may be older than the two-story part.',
  look='A simple wooden house with its long side to the street, on the southeast corner of Walnut and Pike. The early one-story wing is still attached. The inside was not checked.',
  hook='A tavern that outlasted every cabin around it.',
  accn='At 306 Walnut Street. No page read says it is open; look from the sidewalk.',
  links=[VEVAY,OLDIN],brick='no'),

N('west-street-log-cabins-new-harmony','West Street Log Cabins (Weber Cabin, Potter\'s Barn and others)','New Harmony','in','house','standing',38.13114,-87.93690,'exact','open','walk','','1814–1819; moved here 1974',
  'New Harmony\'s first brick church, mansion and granary all came later: the German Harmonists began in log houses like these. The three cabins and two barns stood on a farm across the river in White County, Illinois, until 1974, when they were brought to West Street. The Weber Cabin was built in August 1814, the settlers\' first summer; the Eigner Cabin is from 1819.',
  look='A row of small buildings of squared logs, the kind the Harmonists called block houses: the Weber, Potter and Eigner cabins and the Potter and Eigner barns. They stand on the grass along West Street, just south of North Street.',
  hook='What a utopia looked like in its first summer.',
  accn='Kept by Historic New Harmony, part of the University of Southern Indiana. The outsides can be seen from the street. The Eigner Cabin is entered on guided tours, though not on every one, so ask. The Weber Cabin was closed for repairs when the page was read. Questions: 812-682-4488.',
  links=[['Historic New Harmony: West Street Log Cabins','https://www.usi.edu/hnh/visit/historic-places/west-street-log-cabins'],HARMONY],brick='no',hours='By guided tour; ask which cabins are included (Historic New Harmony)'),

N('blue-river-hicksite-meeting-house-salem','Blue River Friends Hicksite Meeting House','Salem','in','worship','standing',38.61985,-86.07143,'exact','open','drive','','1815–1816; repaired 1965',
  'Quakers who left slave-holding North Carolina settled here from 1808, and built this meeting house on two acres given by Matthew Coffin. Then they split. In 1829 the followers of Elias Hicks and the Orthodox Friends divided, and one tradition says the Hicksites, pacifists all, held the building with arms and kept the others out. Wikipedia\'s list calls it the oldest Quaker meeting house standing in Indiana.',
  look='One plain wooden room, about 36 feet by 30, on a foundation of uncut field stones. The walls are poplar boards painted white, and the inside is poplar planed by hand. Some accounts say the building was cut down in size in the 1870s. Rows of early gravestones fill the ground behind it.',
  hook='Pacifists who are said to have taken their church by force.',
  accn='At 1232 North Quaker Road, 1.7 miles east of Salem and just north of State Road 56. Blue River Friends Church looks after it and is raising money for new siding. The outside and the cemetery are beside the road. No regular opening times were found.',
  links=[W('Blue River Friends Hicksite Meeting House and Cemetery'),['Blue River Friends: the Hicksite meeting house project','https://www.blueriverfriends.org/index.php/hicksite-meeting-house-project']],brick='no',hours='Memorial meeting on the first Sunday in October; no other times given'),

N('armstrong-tavern-vevay','Armstrong Tavern','Vevay','in','hotel','standing',38.74596,-85.06737,'exact','view','drive','','1816',
  'The Freemasons call this the oldest known building in Indiana where a lodge met. Thomas Armstrong kept an inn here and gave rooms to Vevay Lodge No. 7, which was started in 1817 under a Kentucky charter because Indiana had no grand lodge yet. It served as a tavern for more than 40 years, and was once the home of the novelist Edward Eggleston\'s uncle.',
  look='A two-story wooden house with two front doors, clapboard walls and shutters, and a green metal roof that slopes down at the back like a saltbox. A two-story porch looks to the river. Two markers stand in front. The inside was not checked.',
  hook='An inn that gave the Freemasons a room.',
  accn='At 201 West Market Street, at the corner of Liberty Street. No page read says it is open; look from the sidewalk.',
  links=[VEVAY,['Historical Marker Database: Armstrong Tavern','https://www.hmdb.org/m.asp?m=223312']],brick='no'),

N('empire-house-rising-sun','Empire House','Rising Sun','in','hotel','standing',38.94712,-84.85175,'exact','view','drive','','c. 1816–1817',
  'The steamboat captain who built this place was rumored to print his own money. Daniel Brown was arrested for counterfeiting United States bank notes and died in prison in New Orleans before his trial. The Masons met upstairs from 1817 to 1844, and in 1840 so did a club working to elect William Henry Harrison president. It was the Commodore Perry Inn, then the Empire House hotel, then apartments.',
  look='Three stories of painted brick facing the Ohio River, with a big porch on each of the first two floors, a fan-shaped window over the front door and a metal roof. In the 1937 flood the water stood halfway up the first floor. The inside was not checked.',
  hook='Built by a riverboat captain accused of counterfeiting.',
  accn='At 114 South Front Street, across from the riverfront. No page read says what is in it now; look from the street. A marker by the door tells the story.',
  links=[NR('06000935','Rising Sun Historic District'),['Historical Marker Database: 114 S. Front Street','https://www.hmdb.org/m.asp?m=222418']],conf='mixed',brick='no',bcol='painted',
  builder='Daniel Brown',archw='The marker at the door says the steamboat captain Daniel Brown built it'),

N('israel-whitehead-house-vevay','Israel Whitehead House','Vevay','in','house','standing',38.74489,-85.06894,'exact','view','drive','','1817; rear additions 1830s',
  'There is a heavy masonry chamber in this house that seems to have been a bank vault. Vevay\'s first bank is believed to have opened here in 1817, a year after Indiana became a state, and it failed by 1820. The house did better.',
  look='A square brick house that plays a trick: it is one story high on the street and two at the back, where a full-width porch with square posts looks over the fields to the river. It has a hipped metal roof, tall chimneys and a dormer added about 1910. The inside was not checked.',
  hook='A failed bank left its vault in the house.',
  accn='A private house at 307 West Market Street, not open. Look from the street.',
  links=[VEVAY,OLDIN],brick='yes'),

N('james-tyner-house-brookville','James N. Tyner House','Brookville','in','house','standing',39.42430,-85.01292,'exact','view','drive','','c. 1818–1820',
  'The boy who grew up here became known as the father of the post card. James Noble Tyner went on to be postmaster general under President Grant. In the late 1800s and early 1900s two sisters, Kate and Molly Tappan, ran a hat shop in the house.',
  look='A two-story brick house of the plain, shallow kind called an I-house, on a corner of Main Street, with its front door off center. When it was listed in the 1970s aluminum siding had just been put over the brick; whether it is still there was not checked.',
  hook='Boyhood home of the father of the post card.',
  accn='At 900 Main Street. No page read says it is open; look from the sidewalk.',
  links=[NR('75000018','Brookville Historic District'),['Tour of Historic Brookville (Indiana highway department)','https://secure.in.gov/indot/files/Tour_of_Historic_Brookville_HR.pdf']],conf='mixed',brick='?'),

N('richard-talbott-inn-madison','Richard Talbott Inn','Madison','in','hotel','standing',38.73460,-85.37553,'exact','view','drive','','c. 1818 or 1820s',
  'River travelers slept here: the inn was put up mainly for people coming off the Ohio, two blocks away. It sits oddly high, on a foundation five feet tall, a habit of Madison\'s early builders. The Landmark papers cannot settle on a date. Their list says about 1818, their description the 1820s.',
  look='A tall three-story block right on the sidewalk with an alley along its south side, brick laid in Flemish bond over a plastered base. The double doors on the first floor hang above the street and probably once opened onto a porch; they have small iron balconies now. The inside was not checked.',
  hook='Front doors that open onto thin air.',
  accn='At 218 Walnut Street, in the Madison historic district. No page read says what is in it now or whether it opens. Look from the sidewalk.',
  links=[NR('73000020','Madison Historic District'),OLDIN],conf='mixed',brick='yes'),

N('vance-tousey-house-lawrenceburg','Vance-Tousey House','Lawrenceburg','in','mansion','standing',39.08878,-84.85201,'exact','open','drive','','c. 1818',
  'Samuel Vance founded Lawrenceburg, named it for his wife\'s family, and built a house to be admired from passing steamboats. Its best front faces the Ohio River, though a levee now stands in between. It was briefly an experimental farm college that also taught Greek, and later part of a flour mill and then of the Seagram distillery. One of the two ran a sprinkler system through the grand stair hall.',
  look='A brick and sandstone front with a wide fan-shaped doorway, a grand three-part window above it framed in fluted columns and triglyphs, and a low wing on each side. False windows with shutters balance the end walls. Inside, a spiral stair climbs three stories against a curved wall.',
  hook='A mansion that shows its best face to the river.',
  accn='Home of the Dearborn County Historical Society, 508 West High Street, which has exhibits, programs and rentals here. No opening hours could be read, so call first: 812-537-4075. The side you see from High Street is the back.',
  links=[W('Vance-Tousey House'),NR('00001547','Vance-Tousey House'),['Indiana Landmarks: the Vance-Tousey House','https://www.indianalandmarks.org/2019/08/maintaining-the-legacy-of-lawrenceburgs-vance-tousey-house/']],brick='yes',hours='?',
  trig='yes',legow='The National Register form says the window over the door has a full Roman Doric entablature with metopes, triglyphs'),

N('george-keppler-house-new-harmony','George Keppler House','New Harmony','in','house','standing',38.12912,-87.93386,'exact','view','walk','','c. 1819',
  'Every two-story house the Harmonists built is the same house inside. They used one three-room plan, a version of an old German house type, first in wood and then in brick. This is a good wooden one, and the Reichert House of 1822, a few steps east, shows the brick version.',
  look='A plain two-story wooden house with clapboard siding, a chimney inside the walls and small-paned windows, on the north side of Tavern Street. The inside was not checked.',
  hook='One plan for every family in town.',
  accn='At 522 Tavern Street, inside the New Harmony landmark district. No page read says whether it opens; look from the street.',
  links=[HARMONY,OLDIN],brick='no'),

N('510-church-street-new-harmony','Harmonist house, 510 Church Street','New Harmony','in','house','standing',38.12998,-87.93440,'exact','view','walk','','c. 1819',
  'Easy to walk past. Behind a modern addition is a house of the Harmonie Society, the German religious community that owned everything in common, built this town in ten years and then sold it whole to the reformer Robert Owen. Most of its neighbors on Church Street are much newer.',
  look='A two-story house of about 1819 with a modern addition on its north side, set in a yard among later shops. The inside was not checked.',
  hook='',
  accn='A house in the middle of downtown New Harmony; no page read says it is open. Look from the sidewalk.',
  links=[HARMONY,OLDIN],brick='?'),

N('porter-law-office-corydon','Porter Law Office','Corydon','in','civic','standing',38.21238,-86.12526,'site','open','walk','','1819',
  'More than a dozen lawyers learned their trade in this little office. Henry Coburn built it in 1819, when Corydon was the state capital and he was clerk of the Indiana Supreme Court. The capital moved to Indianapolis and he went with it in 1825. Judge William Porter, who lived next door in the old governor\'s headquarters, later bought it and trained his students here.',
  look='A very small building on Walnut Street beside the brick house where Governor Hendricks lived and worked, a short walk from the old limestone capitol.',
  hook='A law school in one tiny building.',
  accn='Part of the Corydon Capitol State Historic Site, run by the Indiana State Museum, whose guided tours of the square take it in. The museum\'s page asks you to register and gives start times of 10 a.m., noon, 2 p.m. and 4 p.m., but not the days.',
  links=[['This Is Indiana (Harrison County visitors bureau): Porter Law Office','https://www.thisisindiana.org/directory/porter-law-office/'],['Indiana State Museum: Corydon Capitol, things to do','https://www.indianamuseum.org/historic-sites/corydon-capitol-historic-site/things-to-do/'],NR('73000017','Corydon Historic District')],brick='?',hours='Guided tours at 10 a.m., noon, 2 p.m. and 4 p.m., registration required; days not given'),

N('st-francis-xavier-cathedral-vincennes','Basilica of St. Francis Xavier (Old Cathedral)','Vincennes','in','worship','standing',38.67893,-87.53420,'exact','open','drive','','1826; tower and apse c. 1840; altered 1908–1911',
  'The columns inside are tree trunks: poplar logs covered with lath and plaster. This is the third church of a French parish begun about 1734, the oldest Catholic parish in Indiana. A bell kept in its tower came from France in 1742 and is said to have rung in 1779, when George Rogers Clark took the British fort nearby. The first four bishops of Vincennes lie in the crypt.',
  look='A tall Greek Revival church of reddish orange brick, with three arched doors, statues in the niches above them and a steeple. Inside are a painted canvas ceiling, an octagonal pulpit and a Crucifixion painted by Wilhelm Lamprecht in 1870. The small brick library of 1840 and the old cemetery are beside it.',
  hook='Church columns made from whole tree trunks.',
  accn='At 205 Church Street, across from the George Rogers Clark park; it belongs to the Catholic Diocese of Evansville. The county visitors bureau lists self-guided visits daily from 9 a.m. to 5 p.m.; Mass times were not read. The library museum behind the church shows books going back to the 1200s; admission is by donation.',
  links=[W('St. Francis Xavier Cathedral and Library'),NR('76000025','Old Cathedral Complex'),['Diocese of Evansville: Old Cathedral Library and Museum','https://evdio.org/old-cathedral-library--museum.html'],['Vincennes/Knox County visitors bureau: Old Cathedral','https://visitvincennes.org/attractions/old-cathedral-basilica-of-st-francis-xavier/']],brick='yes',bcol='red',
  hours='Library museum: Memorial Day to September 1, Monday to Friday, 12:30 to 4 p.m.; church hours not on the pages of the diocese read'),
]

PIN_NOTES={
 'mont-clair-vincennes':'The address point for 3890 East Johnson Farm Road; the aerial shows one large dark roof there in a clearing in the woods, at the end of a long drive.',
 'kintner-mcgrain-house-corydon':'The address point agrees with Wikipedia\'s position; the aerial shows a rambling dark-roofed house with several chimneys beside the road.',
 'she-coon-saloon-vevay':'The address point for 316 Ferry Street; the aerial shows a narrow roof along an alley beside the larger store at 314.',
 'john-work-house-tunnel-mill-charlestown':'The address point agrees with Wikipedia\'s position; the aerial shows a gray-roofed house in two parts in a clearing just north of the road.',
 'little-cedar-grove-baptist-church-brookville':'Moved about 14 m west of Wikipedia\'s point, onto the one roof in the clearing at U.S. 52 and Little Cedar Road.',
 'detraz-house-roxy-vevay':'The address point for 405 West Market Street, moved a few meters onto the dark roof among the trees there.',
 'mccormick-tavern-vevay':'The address point for 306 Walnut Street; the building fills the southeast corner of Walnut and Pike, as the Register form says. Trees shade the roof on the aerial.',
 'west-street-log-cabins-new-harmony':'The middle one of three small roofs in a row on the west side of West Street, south of North Street, where the Register form puts the log buildings.',
 'blue-river-hicksite-meeting-house-salem':'The roof beside the cemetery on the west side of the road; on the aerial it measures about 34 by 39 feet, close to the 30 by 36 the Friends give.',
 'armstrong-tavern-vevay':'The address point for 201 West Market Street, moved onto the green metal roof the Register form describes.',
 'empire-house-rising-sun':'The address point for 114 South Front Street, moved onto the green-roofed main block that faces the river.',
 'israel-whitehead-house-vevay':'The address point for 307 West Market Street, moved a few meters onto the pale hipped roof showing between the trees.',
 'james-tyner-house-brookville':'The address point for 900 Main Street; the aerial shows a dark-roofed house with a rear wing on the corner there.',
 'richard-talbott-inn-madison':'The address point for 218 Walnut Street; the building touches the sidewalk with an alley to the south, as the Register form says.',
 'vance-tousey-house-lawrenceburg':'The building mapped at 508 West High Street as the Dearborn County Historical Society; the aerial shows the main block with two wings toward the street.',
 'george-keppler-house-new-harmony':'The house just west of the corner house on the north side of Tavern Street. The address point for 522 falls on the lawn beside it, and the Register form puts the brick Reichert House at 532 next to the east.',
 '510-church-street-new-harmony':'The address point for 510 Church Street falls on this house, the only one between the shops there.',
 'porter-law-office-corydon':'The small roof just west of the governor\'s headquarters, matched to the order of buildings in the Register list; no map names it, so it could be the small red-roofed building just east instead.',
 'st-francis-xavier-cathedral-vincennes':'The middle of the church\'s roof on the aerial, moved from Wikipedia\'s point.',
}
