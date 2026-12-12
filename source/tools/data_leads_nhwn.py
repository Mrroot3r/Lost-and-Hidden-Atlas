# Leads settled from the queue on December 12, 2026 (tools/leadq.py): six places that stood up.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_nhwn','label':'Leads: a Fort Wayne waterworks, a ranger cabin and four more','added':'2026-12-12 05:05'}

PLACES=[
N('three-rivers-filtration-plant-fort-wayne','Three Rivers Water Filtration Plant','Fort Wayne','in','water','standing',41.08521,-85.13278,'site','view','walk','','1931–1933',
  "Fort Wayne's water filtration plant, built where the city's three rivers meet to give the growing city a safe supply of drinking water. Ground was broken in 1931 and the plant was dedicated in 1933, a $2.5 million public work of the Depression (the History Center in Fort Wayne). It was designed by Hoad, Decker, Shoecraft and Drury of Ann Arbor, Michigan, in the Collegiate Gothic style, and was enlarged in 1955 and again in 1981; City Utilities still runs it as a water plant.",
  'Indiana limestone walls under red tile roofs, round a central tower whose parapets carry blind Gothic lancet arches; visitors entered through a deep stone arch at the foot of the tower, and carved stone panels show scenes from the history of water supply (City Utilities page). It is a working plant: whether the public can go in was not checked. A historical marker stands beside the Rivergreenway trail east of Spy Run Avenue.',
  '',
  'Owned and run by Fort Wayne City Utilities, at 1100 Griswold Drive (the marker listing). See it from the street and from the Rivergreenway, the riverside trail; the marker is on the trail east of Spy Run Avenue (U.S. 27). Tours were not checked.',
  [L('Fort Wayne City Utilities: Three Rivers Water Filtration Plant','https://utilities.cityoffortwayne.org/about/facilities/three-rivers-water-filtration-plant'),
   L("The History Center, Fort Wayne: Mayor Hosey's Three Rivers water plant",'https://historycenterfw.blogspot.com/2014/07/mayor-hoseys-three-rivers-water-plant.html'),
   L('Historical Marker Database: Three Rivers Water Filtration Plant','https://www.hmdb.org/m.asp?m=239135')],
  conf='', brick='no', arch='Hoad, Decker, Shoecraft and Drury',
  archw='Fort Wayne City Utilities page: "Designed by Hoad, Decker, Shoecraft and Drury of Ann Arbor, Michigan"'),

N('morrisville-engine-house','Morrisville Engine House','Morrisville','cny','civic','standing',42.89882,-75.64204,'site','view','walk','','1850s',
  "A small fire engine house on Main Street in Morrisville, built in the mid-1850s and the village fire department's home for more than 80 years (picture captions on the Historical Marker Database). A marker in front of it tells how in 1864 the Loomis Gang cut the fire hoses kept here before they burned the Madison County Courthouse to stop their trial. It is listed on the National Register of Historic Places (reference 100005481); its nomination could not be read when this was written, so the building date rests on the marker listing alone.",
  'A white clapboard engine house of two storeys with a square open belfry on the ridge and red doors at the front (a 2024 photograph on Wikimedia Commons), with the Loomis Gang marker in front. The old Madison County Courthouse (Madison Hall) stands a short walk away. Interior not checked.',
  '',
  'At 93 Main Street (U.S. 20) at Chenango Street, by the marker listing. Who owns it and what it is used for today were not checked: see it from the street. Park on the village streets.',
  [L('Historical Marker Database: The Loomis Gang (at the Morrisville Engine House)','https://www.hmdb.org/m.asp?m=145681')],
  conf='mixed', brick='no', bcol='none',
  apart='old-madison-county-courthouse-morrisville: the courthouse is a separate building about 80 m away'),

N('interrorem-cabin-duckabush','Interrorem Cabin (Interrorem Guard Station)','Duckabush','wa','landmark','standing',47.6786,-122.9927,'area','public','drive','','1907–1908',
  'A one-storey peeled-log cabin built in 1907 as the first administrative site of the Olympic National Forest, which then took in what is now Olympic National Park. Ranger Emery J. Finch built it for his bride, Mabel, and they moved in on April 22, 1908 (Forest Service page). From 1933 to 1942 it hosted the ERA, the WPA and the CCC, and from 1942 to 1986 it was a fire guard station. It is on the National Register of Historic Places as the Interrorem Guard Station.',
  'A square log cabin with an open porch across the front and a pyramidal cedar-shake roof. It is rented as a recreation cabin, so the inside is for renters only. The Interrorem Nature Trail starts beside it, and interpretive signs on the trail just south of the cabin tell its story (Historical Marker Database).',
  '',
  'Olympic National Forest (U.S. Forest Service), Quilcene area. From U.S. 101 at the Duckabush Recreation Area take the Duckabush River Road (Forest Road 2510) west about 4 miles to the end of the pavement; the cabin is on the left. It is rented year-round through Recreation.gov and is closed Thursdays for cleaning: when it is rented, look from the road and the nature trail and leave the renters their space. Parking pass rules were not checked.',
  [L('U.S. Forest Service: Interrorem Cabin','https://fs.usda.gov/r06/olympic/recreation/interrorem-cabin'),
   L('Historical Marker Database: Interrorem Guard Station signs','https://www.hmdb.org/m.asp?m=116137'),
   L('National Register record 13000506','https://npgallery.nps.gov/AssetDetail/NRIS/13000506')],
  conf='', brick='no', builder='Emery J. Finch',
  archw='U.S. Forest Service page: "Emery J. Finch, Ranger and Hoodsport pioneer, built the cabin for his new bride, Mabel"'),

N('balloon-farm-frankfort','Balloon Farm (Gates mansion)','Frankfort','mohw','landmark','standing',43.04056,-75.07917,'site','view','walk','','1878',
  "A three-storey Late Victorian house built in 1878 for Fred Gates, owner of a match company, and sold in 1889 to the aeronautical engineer Carl Edgar Myers, who turned the house and the land round it into a balloon works he called the Balloon Farm. His wife Mary, 'Carlotta, the Lady Aeronaut', made many ascents in his balloons for his experiments (Wikipedia, from the Register listing). It was listed on the National Register of Historic Places in 1998.",
  'The big, nearly square house, of sawn lumber on a cut-stone foundation, on the hill at the south edge of the village. Two markers stand at the corner of Cemetery and Elizabeth Streets: one for the Balloon Farm and one for Mary Myers. A private house: interior not checked.',
  '',
  'A private house: see it from Cemetery Street. The two markers are at the corner of Cemetery and Elizabeth Streets (Historical Marker Database). Park on the street.',
  [W('Balloon Farm (Frankfort, New York)'),
   L('Historical Marker Database: Balloon Farm','https://www.hmdb.org/m.asp?m=137291'),
   L('Historical Marker Database: Mary Myers','https://www.hmdb.org/m.asp?m=137289')],
  conf='', brick='no'),

N('wardman-tower-dc','Wardman Tower (Wardman Park Hotel annex)','Washington','dc','hotel','standing',38.92501,-77.05321,'exact','view','walk','','1928',
  "An eight-storey wing added in 1928 to Harry Wardman's Wardman Park Hotel, designed by the architect Mihran Mesrobian: four wings radiating from a central octagonal tower (Register nomination). NBC's Meet the Press was first televised from here in 1947. The rest of the hotel was torn down, the 1918 original wing from 1979 and the 1980 wing in 2022 and 2023, and the tower alone survives; its upper floors became condominiums in 2015 (Wikipedia).",
  'Red brick with English Colonial Revival trim in white wood and stone, brick quoins at the corners, rusticated brickwork up through six storeys and a bracketed mansard roof on each wing (Register nomination). Private condominiums: see it from Woodley Road; interior not checked.',
  '',
  'A private residential building at 2660 Woodley Road NW, in Woodley Park. View from the street. Street parking is scarce.',
  [W('Washington Marriott Wardman Park'),
   L('National Register nomination 84000869','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84000869_text')],
  conf='', brick='yes', bcol='red', arch='Mihran Mesrobian',
  archw='Wikipedia: "an eight-story, 350-room residential-hotel annex designed by architect Mihran Mesrobian"'),

N('first-church-christ-scientist-denver','First Church of Christ, Scientist','Denver','co','worship','standing',39.73870,-104.98250,'exact','view','walk','','1904',
  "A Christian Science church of 1904 at Logan and 14th Streets on Capitol Hill, designed by Ernest Phillip Varian of Varian and Sterner and built to replace the congregation's first church of 1891, three blocks north. Its sanctuary held 1,800 people, then the largest open auditorium in the city, and it was the largest Christian Science church west of the Mississippi (Denver Architecture Foundation). It is a Denver Landmark.",
  'Gray stone in a pure Greek Revival manner: a portico of six Ionic columns under a pediment on Logan Street, and a segmented copper-clad dome. The walls are lava stone from the Kerr Quarry near Salida, the first large building on Capitol Hill in that stone, and the cornerstone is granite from New Hampshire. The trim inside was quarter-sawn Russian oak; whether it is still a church and when it is open were not checked.',
  '',
  'At 1401 Logan Street, a block east of the State Capitol grounds. Owner and use today not checked: see it from the street. Street parking.',
  [L('Denver Architecture Foundation: First Church of Christ, Scientist','https://denverarchitecture.org/site/first-church-of-christ-scientist/'),
   L('Denver Architecture Foundation: fact sheet (PDF)','https://denverarchitecture.org/wp-content/uploads/2019/09/First-Church-of-Christ-Scientist.pdf')],
  conf='', brick='no', arch='Varian and Sterner',
  archw='Denver Architecture Foundation: "designed by Ernest Phillip Varian of Varian and Sterner in 1904"'),

]

PIN_NOTES={
 'three-rivers-filtration-plant-fort-wayne':'The address point for 1100 Griswold Drive, the postal address the marker listing gives; on the aerial it falls inside the plant, near its central tower.',
 'morrisville-engine-house':'The position of the Loomis Gang marker, which stands at the engine house; it agrees with the Register list point (42.8987, -75.6420).',
 'interrorem-cabin-duckabush':'The Register list point for the guard station. On the aerial it falls in trees; a building in a clearing about 120 m to the east may be the cabin, but it could not be told apart from the picnic-site buildings, so the pin marks the area only.',
 'balloon-farm-frankfort':"Wikipedia's coordinate, which agrees with the two markers on Cemetery Street about 40 m away; the Register list's point (43.0003, -75.1267) is some 5 km off and was not used.",
 'wardman-tower-dc':'Moved onto the building with four wings radiating from an octagonal centre, the plan the Register nomination describes, about 140 m north-east of the address point for 2660 Woodley Road NW.',
 'first-church-christ-scientist-denver':'The address point for 1401 Logan Street; checked on the aerial.',
}
