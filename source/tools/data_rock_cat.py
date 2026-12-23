# December 2026: carved rocks, waterfalls, caves and odd boulders with a history to them, in the Catskills and on the
# Shawangunk ridge. Chosen for what people did there, not for the scenery.
from data_b import N
from data_ma import W

DEC=['NYSDEC: Kaaterskill Wild Forest','https://dec.ny.gov/places/kaaterskill-wild-forest']
NSL=['NYSDEC: North-South Lake Campground','https://dec.ny.gov/places/north-south-lake-campground-and-day-use-area']
SFT=["Scenes from the Trail: Bad Man's Cave loop (a hiker's account, 2018)",'https://scenesfromthetrail.com/2018/10/22/bad-mans-cave-loop-catskill-park/']
NJT=['New York-New Jersey Trail Conference: Escarpment Loop (North)','https://www.nynjtc.org/hike/print/7885']
CMN=['Catskill Mountaineer: Escarpment Trail, north','https://catskillmountaineer.com/NSL-newman.html']
CMS=['Catskill Mountaineer: Southern Escarpment Trail','https://catskillmountaineer.com/NSL-escarpment-southern.html']
CLOVE='Parking is banned in all the Route 23A pull-offs in Kaaterskill Clove from May through October, and cars left there are towed. '

BATCH={'key':'rock_cat','label':'Carved rocks, falls & caves: Catskills and Shawangunks','added':'2026-12-23 05:22'}

PLACES=[
N('kaaterskill-falls','Kaaterskill Falls and the epitaph of a dog','Haines Falls','cat','rock','standing',42.19340,-74.06350,'site','public','walk','','1819–',
  'One of the oldest tourist sights in America. Washington Irving put the falls into "Rip Van Winkle" in 1819, Thomas Cole came to paint them in 1825, and other painters and hotel guests followed him. The owners of the Laurel House, the hotel at the top, dammed the creek in the season and charged people below a fee to see the water let go. Cut into the rock beside the falls is an epitaph to a spaniel: "To the Memory of VITE, the Bayard of Dogs", killed on June 19, 1868, by leaping from the platform above the falls to the rocks beneath. The story goes that his barking is heard every June 19.',
  look='Two drops, 260 feet together, into a natural amphitheatre. The dog\'s tablet is worn; Wikipedia puts it on the left side of the falls, halfway between the middle and the top. Whether it can be seen from a marked trail was not checked. Where the footbridge of 2016 crosses the creek above the falls, the state\'s 2013 plan describes older bridge remains: long stone piers reaching into the water, partly fallen, and a stone and mortar abutment at the end of the old Laurel House Road.',
  hook='A dog\'s epitaph from 1868, cut in the rock of a waterfall that a hotel used to switch on for a fee.',
  accn='State land (Kaaterskill Wild Forest, New York State Department of Environmental Conservation). From the Laurel House Road lot an easy gravel path runs 0.3 mile to a viewing platform at the top; a further 0.7 mile, moderately steep, goes down to the pools at the bottom. People have died here in falls, nine between 1988 and 2021. The state\'s rules: stay on marked trails and at least 6 feet back from cliff edges, keep out of the water for 150 feet above the top of the falls, and keep out of the areas signed closed. '+CLOVE+'Use the Laurel House Road, Scutt Road or South Lake lots.',
  links=[DEC,W('Kaaterskill Falls'),['Atlas Obscura: Kaaterskill Falls','https://www.atlasobscura.com/places/kaaterskill-falls'],['Lite 98.7: the words of the epitaph','https://lite987.com/weird-ny-the-haunting-loyalty-of-the-ghost-dog-of-kaaterskill-falls/'],['NYSDEC: 2013 plan for the trail and bridge (PDF)','https://extapps.dec.ny.gov/docs/lands_forests_pdf/kaaterskill.pdf']],
  brick='no',th=[42.19579,-74.06333],thn='Laurel House Road Parking Area',
  apart='laurel-house: the hotel that stood at the top of the falls; this entry is the waterfall and the carving beside it'),

N('inspiration-point-carved-ledges','Inspiration Point and Sunset Rock: the carved ledges','Haines Falls','cat','rock','standing',42.18491,-74.05896,'site','public','hike','','19th century',
  'Two cliff-top ledges above Kaaterskill Clove, a short walk apart on the trail beyond Layman\'s Monument, where visitors to the mountain hotels cut their names. A local campground\'s trail guide says the rock at Inspiration Point is carved with names, initials and dates left by 19th-century visitors, and that one date reads clearly 1816, eight years before the Catskill Mountain House opened. A hiker who came in 2018 found many old initials cut in the ledge at Sunset Rock.',
  look='Names, initials and dates in the bare rock underfoot, some worn soft. The guide asks people not to add to them and to keep off the carved parts. The view is straight down into the clove and across to Kaaterskill High Peak. No source read lists the names, and the 1816 was not checked against a second account.',
  hook='A guest book in stone at the edge of a cliff, with one date read as 1816.',
  accn='State land (Kaaterskill Wild Forest). From the Scutt Road lot, which the state\'s directions spell Schutt Road, cross the road and follow the blue markers of the Escarpment Trail: Layman\'s Monument is at mile 1.2, Sunset Rock at 1.75 and Inspiration Point (the state calls it Inspiration Rock) at 1.9. The ledges are cliff tops with a long drop. This is not the Sunset Rock above North Lake, which has the same name.',
  links=[['Camp Catskill: Inspiration Point','https://campcatskill.co/pages/inspiration-point'],["Mountain Wandering: Escarpment Trail (a hiker's account, 2018)",'https://mountainwandering.blogspot.com/2018/04/catskills-escarpment-trail-42218.html'],DEC,CMS],
  conf='mixed',brick='no',th=[42.20099,-74.05847],thn='Scutt Road Parking Area'),

N('mountain-house-carved-ledge','Carved names on the Mountain House ledge','Haines Falls','cat','rock','standing',42.19470,-74.03445,'site','public','walk','','1824–1940s',
  'For more than a century this shelf of red sandstone was the edge of the world for guests of the Catskill Mountain House, and many of them cut their names in it. The hotel opened in 1824, closed at the start of the 1940s, and was burned by the state in 1963. One writer who came to look for it in 2021 thought the names and initials in the rock were perhaps the only real sign left of its long good years.',
  look='Names and initials all along the flat rock along the cliff, beside the open field where the hotel stood. Three separate accounts describe them (a then-and-now photographer in 2021, the Trail Conference and a hiker in 2018); none lists the names or says which date is the oldest.',
  hook='The hotel is gone to the last board, but its guests signed the rock.',
  accn='State land inside North-South Lake Campground, whose season in the state\'s listing runs from May 14 to October 24; a day-use fee is charged in season. A walk of about 0.2 mile uphill from the North Lake parking. The ledge is the edge of a high cliff.',
  links=[['Lost New England: Catskill Mountain House, then and now','https://lostnewengland.com/2022/06/catskill-mountain-house-catskill-new-york/'],NJT,SFT,NSL],
  brick='no',th=[42.1980,-74.0350],thn='North Lake beach parking',
  apart='catskill-mountain-house: the site of the hotel; this entry is the carved rock ledge in front of it'),

N('boulder-rock-catskill','Boulder Rock','Haines Falls','cat','rock','standing',42.18934,-74.03749,'site','public','hike','','19th century',
  'A huge boulder that the ice left sitting on the brink of the cliff some 14,000 years ago. Guests of the Catskill Mountain House and the Hotel Kaaterskill walked out to it, and some of them left their marks. A photograph of about 1902 shows graffiti on it, with a name painted on it that ended in "RICK" and the initials "BK" cut beside it.',
  look='The painted names have all worn away, but the cut "BK" was still there in 2021, by a photographer who went back to the same spot; he says it is barely visible from where the old picture was taken. Split Rock, a long slab parting from the cliff, is a little further along the trail.',
  hook='"BK" was already cut in this boulder in a photograph of about 1902, and it is still there.',
  accn='State land. By the state\'s mile points the rock is half a mile along the blue-marked Escarpment Trail from the Mountain House site and three quarters of a mile from the campground parking; a red-marked path goes round it. A day-use fee is charged at the campground in season. It stands on an open cliff edge.',
  links=[['Lost New England: Boulder Rock (2)','https://lostnewengland.com/2022/04/boulder-rock-catskill-new-york-2/'],['Lost New England: Boulder Rock','https://lostnewengland.com/2022/04/boulder-rock-catskill-new-york/'],DEC,CMS],
  brick='no',th=[42.1980,-74.0350],thn='North Lake beach parking'),

N('alligator-rock-north-lake','Alligator Rock','Haines Falls','cat','rock','standing',42.19753,-74.04015,'site','public','walk','','19th century',
  'Two boulders lie here like an open jaw, a favourite sight when the Catskill Mountain House was full of guests in the 1800s. Over the years people have given it teeth. The glacier that buried North Lake about 15,000 years ago left the rock here, and another big one near by that goes by Dinosaur Rock.',
  look='A boulder 25 feet or more across and perhaps 8 feet high, with a gaping mouth and the teeth that visitors have added; who began it, and when, no source read says. The state counts it among the historic sights of its campground.',
  hook='Walkers have been giving this rock its teeth for years.',
  accn='State land inside North-South Lake Campground, whose season in the state\'s listing runs from May 14 to October 24; a day-use fee is charged in season. From the North Lake lot follow the shore south, round the rocky point between the two lakes, and go on about a quarter of a mile.',
  links=[['The Catskill Geologist: Alligator Rock','https://thecatskillgeologist.com/2019/10/24/erratic-behavior-alligator-rock-10-24-9/'],SFT,CMN,NSL],
  brick='no',th=[42.1980,-74.0350],thn='North Lake beach parking'),

N('badmans-cave-north-mountain',"Badman's Cave (Bad Man's Cave)",'Haines Falls','cat','rock','standing',42.21400,-74.03484,'exact','public','hike','','18th century (by legend)',
  'An overhanging ledge high on North Mountain with a reputation. The story goes that in the 1700s outlaws plundered the valley and hid up here afterwards. The Trail Conference puts it with a "supposedly", and no source read names one of the gang or gives a date.',
  look='More a rock shelter than a cave: a deep overhang beside the trail, big enough for a band of men, where hikers now stop to rest. It is just above the junction with the yellow-marked Rock Shelter Trail. On the way up is Newman\'s Ledge, which juts out over a drop put at some 500 feet.',
  hook='A bandits\' den by reputation, now a place to eat your lunch.',
  accn='State land. On the blue-marked Escarpment Trail beyond Artists Rock and Newman\'s Ledge, from the North Lake end of North-South Lake Campground (day-use fee in season). A loop back by the Rock Shelter Trail to the Scutt Road end is about 6 miles round. The drops from the ledges on the way are sheer.',
  links=[NJT,SFT,CMN,DEC],
  brick='no',th=[42.1980,-74.0350],thn='North Lake beach parking'),

N('fawns-leap-kaaterskill-clove',"Fawn's Leap (the Dog Hole)",'Palenville','cat','rock','standing',42.17735,-74.05766,'site','view','drive','','1849',
  'A short waterfall in a slot of rock with several stories to explain its name. In the best known, a doe and her fawn tried to cross the creek at the top; some tellers let the fawn live and some do not. In another it was a dog that went over and died in the pool, and the older names Dog Hole and Dog\'s Leap go with that one. Asher Durand\'s painting "Kindred Spirits" (1849) stands Thomas Cole and the poet William Cullen Bryant on a ledge here, in a view of the clove partly made up. It was reported sold in 2005 for 35 million dollars.',
  look='A drop of about 24 feet beside Route 23A, just upstream of Moore\'s Bridge.',
  hook='One small waterfall, a fawn, a dog and a 35-million-dollar painting.',
  accn='State land beside Route 23A in Kaaterskill Clove. The state closes the ground within 15 feet of the cliff edges above the fall, marked by signs, and closes the whole clove to visitors at night. '+CLOVE+'The road is narrow, steep and busy.',
  links=[["Catskill Mountaineer: Fawn's Leap",'https://catskillmountaineer.com/WF-KC-FL.html'],DEC,W('Kaaterskill Falls')],
  brick='no'),

N('devils-kitchen-platte-clove',"Devil's Kitchen, Platte Clove",'Elka Park, Town of Hunter','cat','rock','standing',42.13197,-74.08287,'site','view','drive','','19th century',
  'The upper end of Platte Clove, where the creek falls away between cliffs under an old stone arch bridge. Its other names are of a kind, Hell\'s Hole among them. The painters Thomas Cole and Asher Durand were drawn to the clove. In our own time ice climbers used an unmarked path over private land beside the bridge, and when that land came up for sale one of them and his wife bought the 2.1 acres, in June 2014 for $30,000, and by the next year had given it to the state to keep the way in open.',
  look='A gorge with sheer walls and, in winter, ice, seen from the head of the clove. The stone arch bridge carries the Platte Clove road. How well the bridge can be seen from the road was not checked.',
  hook='An ice climber bought the Devil\'s front path and gave it away.',
  accn='State land and the road; the turnaround beyond the bridge is private and has no parking. The Steenburgh Road lot is the state\'s parking near by. This is a dangerous place: people have been badly hurt and killed in falls here, the path into the gorge is unmarked, and it is one for equipped and experienced climbers. The steep road down to West Saugerties is closed to traffic from November 1 to April 15.',
  links=[["Watershed Post: Trail to Devil's Kitchen now legal (2016)",'https://mail.watershedpost.com/node/81932'],['Hudson River School Art Trail: Platte Clove','https://hudsonriverschoolarttrail.squarespace.com/platte-clove'],W('Platte Clove'),DEC],
  brick='no',th=[42.13389,-74.08195],thn='Steenburgh Road Parking Area'),

N('devils-tombstone-stony-clove',"The Devil's Tombstone and Stony Clove Notch",'Hunter','cat','rock','standing',42.15537,-74.20431,'area','public','drive','','1840s',
  'A slab of rock like a gravestone, in a pass that scared people. Charles Lanman, who came through in the 1840s, when people could pass only on foot and in single file, called it the loneliest and most awful corner of the world, and local lore had the Devil a regular visitor. A tanner, Charles Edwards, had the gap widened enough for one wagon. A turnpike company followed in 1873, and later a narrow-gauge railroad was squeezed in beside it that ran until 1940.',
  look='A boulder about seven feet by five in the state campground of the same name, on Route 214. A landslide or the ice brought it down the mountain. The notch is just to the north, with the pond once called Lake Stygian, and the old railroad bed can be made out in the woods on the east side.',
  hook='The Devil has a headstone in the Catskills, and it is a campground.',
  accn='Devil\'s Tombstone Campground, New York State Department of Environmental Conservation, Route 214, Hunter. The state\'s page gives the season as May 15 to September 7. Day-use fees and parking for a short look were not given there: telephone (845) 688-7160. The pin marks the campground, not the rock itself, so ask there or look along the road.',
  links=[["NYSDEC: Devil's Tombstone Campground",'https://dec.ny.gov/places/devils-tombstone-campground-and-day-use-area'],W('Stony Clove Notch'),W('Devils Tombstone')],
  brick='no'),

N('pratt-rock-prattsville','Pratt Rock','Prattsville','cat','rock','standing',42.31204,-74.42398,'site','public','hike','','1843–1871',
  'A rich tanner had his life carved on a cliff. Zadock Pratt, who tanned a million sides of sole leather here, gave the park to the public in 1843, and over some thirty years travelling stonecutters worked on the rock face above it. The story goes that the first was a passing man who asked for a meal and was told to earn it by carving a horse. One panel is for Pratt\'s son George, a colonel wounded at the second battle of Manassas, who died on September 11, 1862. Pratt meant to be buried in the cliff too, but water leaked into the chamber and it was left unfinished.',
  look='Whitewashed carvings about 300 feet above the road: Pratt\'s bust with "ZADOCK PRATT, BORN OCT. 30TH, 1790", his son\'s bust, a horse twelve feet long, a hemlock tree, the tannery, an arm with a hammer, a scroll reading "BUREAU OF STATISTICS, 1844", and the coat of arms with "Do well and doubt not". The unfinished chamber is there, and stone seats cut from boulders on the way up. By the start is a monument over Pratt\'s favourite horses and dogs, with their names and ages: Bob, Bogue and Prince; Carlo, Rough and Mingo.',
  hook='A tanner\'s autobiography, carved on a cliff and whitewashed to show from the path below.',
  accn='Pratt Rock Park, on Route 23 just south of the village (14234 Route 23). Open all year, no charge, by a 2021 account. A small lot takes about eight cars. The path is unmarked but easy to follow: right at the fork for the carvings, a short steep climb, or left for the cliff top, about 1.5 miles there and back. A map of public land marks the ground as the Town of Prattsville\'s; its rules were not checked. The top is an open cliff edge.',
  links=[['American Catskills: Pratt Rock, a study','https://www.americancatskills.com/blog/2021/5/pratt-rock-a-study'],["Scenes from the Trail: Pratt Rock (a hiker's account, 2017)",'https://scenesfromthetrail.com/2017/09/03/pratt-rock-catskill-park/'],W('Pratt Rock'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/92001645']],
  conf='mixed',brick='no',th=[42.30966,-74.42230],thn='Small lot by the start, Route 23',
  apart='tannery-prattsville: the tannery works in the valley; this entry is the carved cliff and its park'),

N('burroughs-ledge-slide-mountain','Burroughs Ledge, Slide Mountain','Big Indian, Town of Shandaken','cat','rock','standing',41.99900,-74.38520,'area','public','hike','','1922',
  'The ledge on the highest mountain in the Catskills that belongs to the naturalist John Burroughs. He could see Slide from the hill above his boyhood farm, failed several times with friends before they got up it from Woodland Valley, and then wrote the essay that made it famous. He spent nights in a small stone shelter at the foot of the summit rock. The Winnisook Club fixed a tablet to the rock in 1922, the year after he died, with his line about the view: "Here the works of man dwindle".',
  look='The tablet is on the face of the rock just past the summit; a side path drops below the ledge to reach it. The great view he wrote about has mostly grown over. On the summit are the concrete footings of the old fire tower.',
  hook='A tablet that says the works of man dwindle, fixed to a mountain by men.',
  accn='State land (Slide Mountain Wilderness), open all year. From the Slide Mountain trailhead on Oliverea Road, 9.4 miles south of Route 28, the yellow Phoenicia East Branch Trail goes 0.7 mile to the red Burroughs Range Trail, which climbs 2.0 miles to the summit: 2.7 miles one way and about 1,780 feet up. The ledge is a few minutes beyond. The pin is only near the tablet.',
  links=[['NYSDEC: Slide Mountain Wilderness','https://www.dec.ny.gov/places/slide-mountain-wilderness'],['Catskill Mountaineer: Slide Mountain','https://catskillmountaineer.com/SMW-slide.html'],W('Slide Mountain (Ulster County, New York)')],
  brick='no',th=[42.00849,-74.42772],thn='Slide Mountain Trailhead Parking Area, Oliverea Road'),

N('ice-caves-mountain-sams-point',"Ice Caves Mountain, Sam's Point",'Cragsmoor','midh','rock','standing',41.67395,-74.34555,'site','public','hike','','1960s–1990s',
  'Deep cracks in the Shawangunk Ridge that hold ice into the spring, and that were once a drive-in attraction. From the late 1960s to the early 1990s a private operator leased the ground from the village of Ellenville, paved a road to the caves, hung doors over them to hold the ice in all year and lit it with coloured floodlights. Visitors drove right up with a taped commentary telling them what they were passing, and there was miniature golf. The caves became a National Natural Landmark in 1967; the Open Space Institute bought the land in 1997. Sam\'s Point, the cliff by the entrance, has its own tale: a settler named Samuel Gunsalus, running from Native pursuers about the time of the French and Indian War, is said to have jumped off it, landed in the trees and lived.',
  look='A trail down among the crevices, where ice usually stands from November into April or early May. The doors have been taken away so that it comes and goes by itself. The stone wall along the edge at Sam\'s Point is from the show-cave days.',
  hook='A drive-in ice cave with coloured lights, doors to keep the cold in and a tour on cassette.',
  accn='Minnewaska State Park Preserve, Sam\'s Point Area (New York State Parks). $10 a car; parking must be booked for weekends and holidays from April 15 to November 15. The Ice Caves Trail shuts for the winter: a notice of December 17, 2026 says it will reopen in spring 2027. You can no longer drive in; walk from the visitor centre by the Loop Road.',
  links=[['New York State Parks: the Ellenville Fault Ice Caves','https://nystateparks.blog/2018/07/31/the-ellenville-fault-ice-caves-a-national-natural-landmark/'],["New York State Parks: Sam's Point Area",'https://parks.ny.gov/visit/state-parks/minnewaska-state-park-preserve-sams-point-area'],["Hudson Valley One: Exploring Sam's Point (2018)",'https://hudsonvalleyone.com/2018/09/11/exploring-sams-point'],W("Sam's Point Preserve")],
  brick='no',hours='9 a.m. to 5 p.m.; closing time changes with the season. Ice Caves Trail closed in winter',th=[41.66989,-74.36175],thn="Sam's Point visitor centre lot"),

N('labyrinth-lemon-squeeze-mohonk','The Labyrinth and the Lemon Squeeze, Mohonk','New Paltz','midh','rock','standing',41.76514,-74.15600,'site','open','hike','','1872–',
  'A scramble through a maze of broken rock across the lake from the Mohonk Mountain House, ending in a long crack in the cliff that people squeeze up. Climbing "the crevice" was already the thing to do in 1872, three years after the hotel opened, when a Vassar freshman, Lucy Sellars Barnes, wrote: "I climbed up the crevice although Prof ordered us not to." Students from the college were exploring the crevice again in 1898. The accounts do not name it, and it is taken here to be this one.',
  look='Wooden ladders between the rocks, narrow gaps to crawl and squeeze through, and a tall thin ladder up into the last crevice, the Lemon Squeeze, where packs have to come off. The way back down is by Sky Top Road.',
  hook='"I climbed up the crevice although Prof ordered us not to": a student in 1872.',
  accn='Private grounds of Mohonk Mountain House, open to its guests and to people who buy a pass ahead of time. The Hiking Pass covers the trails and parking at the Gatehouse, not the hotel. The resort rates the scramble strenuous, 1.1 miles from the lake porch, for ages 7 and up; a hiking site says it is closed in winter and that no pets are allowed. Not for anyone who minds tight places.',
  links=[['Mohonk Mountain House: hiking','https://www.mohonk.com/things-to-do/hiking/'],['Mohonk Mountain House: day passes','https://www.mohonk.com/whats-included/day-experience'],['Vassar Encyclopedia: Lake Mohonk','https://vcencyclopedia.vassar.edu/?p=320'],["NJ Hiking: Labyrinth and Lemon Squeeze (a hiker's account)",'https://www.njhiking.com/?p=16207']],
  conf='mixed',brick='no',hours='?',th=[41.77899,-74.13591],thn='Mohonk Gatehouse parking'),
]

PIN_NOTES={
 'kaaterskill-falls':'The falls as OpenStreetMap has them; the aerial and the bare-ground LiDAR show the pin in the bowl of rock at the foot of the upper drop.',
 'inspiration-point-carved-ledges':'Inspiration Point from the hiking map and OpenStreetMap; bare rock at the cliff edge shows at the pin. Sunset Rock is a short way back along the trail.',
 'mountain-house-carved-ledge':'Set on the bare rock at the cliff edge in front of the hotel site, seen on the aerial.',
 'boulder-rock-catskill':'Position from the named point on the map, at the cliff edge; trees hide much of the rock on the aerial.',
 'alligator-rock-north-lake':'Position from a hiking site; the pin falls beside the lake trail, and evergreens hide the rock itself on the aerial.',
 'badmans-cave-north-mountain':'OpenStreetMap and a hiking site put it at the same trail junction, and the LiDAR shows the ledge there.',
 'fawns-leap-kaaterskill-clove':'Position from the named point on the map; the aerial shows the creek in its slot beside Route 23A.',
 'devils-kitchen-platte-clove':'In the gorge just below the road bridge, seen on the aerial.',
 'devils-tombstone-stony-clove':'The named point on the map is in the woods of the campground; the boulder could not be told apart on the aerial, so the pin is approximate.',
 'pratt-rock-prattsville':'Moved from the map point by the road to the rock face at the head of the cleared slope, where a footpath ends, seen on the aerial. The cliff-top view is on a second ledge about 90 metres to the east.',
 'burroughs-ledge-slide-mountain':'Summit area from the map; the aerial shows a small clearing with bare rock, and the tablet itself cannot be seen.',
 'ice-caves-mountain-sams-point':'On the open cracks in the rock, which show plainly on the aerial and the LiDAR.',
 'labyrinth-lemon-squeeze-mohonk':'In the fallen rock under Sky Top across the lake from the hotel, seen on the aerial.',
}
