# Montana: second scatter, Billings, Missoula, Kalispell and the high country, from National Register records, Wikipedia and managers' pages.
from data_b import N
from data_ma import W

BATCH={'key':'mt_bkdw','label':'Montana: Billings, Missoula, Kalispell and lookout country','added':'2026-11-29 18:37'}

PLACES=[
N('antelope-stage-station-broadview','Antelope Stage Station','Broadview','mt','rail','ruins',46.04386,-108.73220,'area','ask','drive','','1883–1908',
  'A hewn-log stage station of about 1883 between Acton and Broadview. It served the Billings to Lavina stage road until 1908, when the Great Northern branch line reached the area. The National Register record calls it the only station left on that route.',
  'When listed in 1983 it was a T-shaped log building, 36 by 18 feet with a 22 by 18 foot stem, with square-hewn logs, clay chinking and a corrugated iron roof. It had been used as a stock barn, the plank floor was gone, and one end needed stabilizing. Ruts of the old stage road were still visible in nearby fields. Whether it still stands was not checked.',
  'The last station left on an old Montana stage road.',
  'Private ranch land (the owner at listing was a private individual). No public access or parking is known; the pin marks the general area given in the Register record, not a surveyed spot. Look from public roads only and do not enter the pasture.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83001078'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/f1eeba41-12e6-4968-9c9c-20810f7a9185']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none'),

N('western-heritage-center-parmly-billings-library','Parmly Billings Memorial Library (Western Heritage Center)','Billings','mt','civic','standing',45.78063,-108.50569,'exact','open','drive','','1901–',
  'The city library given to Billings in memory of Parmly Billings, finished in 1901 to a design by C. S. Haire. It has a steep roof, two turrets and thick walls of rubble-faced sandstone in the Romanesque style; one turret has an open top storey ringed by seven Corinthian columns. The original roof was red Spanish tile. Wings were added in 1911 (paid for by Frederick Billings Jr.) and in 1936, the latter by a sister, Elizabeth Billings. The library moved out in 1969 and the building has housed the Western Heritage Center museum since 1971.',
  'A sandstone Romanesque building with two turrets, still in public use as a museum. Which interior fittings survive was not checked.',
  'A sandstone library of 1901 with a columned turret, now a museum.',
  'Managed as the Western Heritage Center. Days and times were not found on a page that could be read; check with the museum before going. City street parking.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/72000740'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/f13cb3d8-afce-49ea-9d79-41c1f41859b0'],W('Western Heritage Center')],
  conf='', th=None, thn=None, brick='no', bcol='none', arch='C. S. Haire', archw='National Register nomination form: "C.S. Haire kept the wings in accordance with the style of the building"', hours='?'),

N('fire-house-no-2-billings','Fire House No. 2 (South Side Fire Station)','Billings','mt','civic','standing',45.77754,-108.50402,'exact','view','drive','','1911–',
  'A two-storey red brick fire station of 1911 at 201 South 30th Street, in the Prairie School style with abstracted Greek Revival ornament. The upper floor held an apartment for the fire chief and rooms for the firemen. It was listed on the National Register in 1980 as the South Side Fire Station.',
  'Red brick walls with cast-stone bands and details, seen in the Register photographs. Current use and whether anyone may go inside were not checked.',
  'A Prairie School firehouse of red brick, built in 1911.',
  'Look at it from the street. Its present owner and use were not checked. Street parking.',
  [W('Fire House No. 2 (Billings, Montana)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/80002436']],
  conf='', th=None, thn=None, brick='yes', bcol='red'),

N('peter-yegen-house-billings','Peter Yegen House','Billings','mt','landmark','standing',45.77408,-108.51035,'exact','view','drive','','1911–',
  'A two-and-a-half-storey colonial revival house of buff brick, finished in 1911 for Peter Yegen, a Swiss-born baker turned merchant and banker who came to Billings in 1882 with his brother Christian. The brothers built two grand houses facing each other across the street; Christian\'s dates from 1904. The architect was named Eames.',
  'The nomination describes a 35 by 50 foot house with brick quoins, a cast-stone band above the basement, a Doric-columned porch and a leaded-glass transom said to be imported from Yugoslavia. Inside it lists seven kinds of wood, a mahogany stair and original brass fixtures. All of this is from the 1978 form; the present condition was not checked.',
  'A buff-brick merchant\'s mansion facing its twin across the street.',
  'A private house; the Register form gave the owner then as the Catholic Eastern Diocese. Look from the sidewalk only. Street parking.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/80002437'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/52eeb2fd-0fc1-4989-a3c0-a06581487345']],
  conf='', th=None, thn=None, brick='no', bcol='buff', arch='Eames', archw='National Register nomination form (builder/architect given as "Eames")', stone='', stonew=''),

N('milwaukee-depot-missoula','Milwaukee Depot','Missoula','mt','rail','standing',46.86748,-113.99832,'exact','view','drive','stations','1910–',
  'The Missoula station of the Chicago, Milwaukee, St. Paul and Pacific, built in 1910 when the Milwaukee Road finished its line across Montana, the last transcontinental railroad to reach the town. It was designed by J. A. Lindstrand of the railway\'s own bridge department. After the railroad failed in the 1980s the depot became a restaurant and bar, stood empty, and in the mid-1990s was bought by the Boone and Crockett Club.',
  'A two-storey buff-brick depot (as pictured on Wikimedia Commons) with two towers, tile roofs and Mission-style detail, 94 by 44 feet, with a separate one-storey baggage building (76 by 28 feet) later joined to it. The nomination notes cast-concrete trim and a concrete base, and a cast-concrete guardrail along the approach road. It is an office building now; no public hours were found.',
  'A castle-like Mission-style depot on the Clark Fork, from the last railroad into Missoula.',
  'Offices of the Boone and Crockett Club and the University of Montana, so look from outside. Parking at the site was not checked.',
  [W('Missoula station (Milwaukee Road)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/82003175'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/4f31e987-4bf7-4b63-974f-e9e2a62f5277']],
  conf='', th=None, thn=None, brick='no', bcol='buff', arch='J. A. Lindstrand', archw='National Register nomination form: designed by J. A. Lindstrand of the railway\'s Bridge and Building Department'),

N('northern-pacific-depot-missoula','Northern Pacific Depot','Missoula','mt','rail','standing',46.87526,-113.99179,'exact','view','drive','stations','1901–',
  'The third Northern Pacific depot in Missoula, finished in 1901 and designed by Reed and Stem of St. Paul, the firm that later shared Grand Central Terminal in New York. It is of beige Roman brick that the railroad had salvaged from its abandoned Olympian Hotel in Tacoma, bricks that also went into a depot at Wallace, Idaho. The railroad reached Missoula in 1883; an earlier replacement depot was burned by arsonists before it was done.',
  'A three-storey central block of six bays with one-storey wings, in simplified Renaissance Revival style. What it is used for now, and whether the public may go in, was not checked.',
  'A depot built with bricks saved from a failed hotel in another state.',
  'Look from the outside. Use and hours were not checked.',
  [W('Missoula station (Northern Pacific Railway)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85000644']],
  conf='', th=None, thn=None, brick='no', bcol='buff', arch='Reed and Stem', archw='Wikipedia, citing the depot\'s listing'),

N('st-francis-xavier-church-missoula','St. Francis Xavier Church','Missoula','mt','worship','standing',46.87469,-113.99767,'exact','open','drive','','1892–',
  'A Jesuit church at 420 West Pine Street, finished in 1892 as the largest church in Montana and still the tallest in Missoula County. It is a cruciform Romanesque Revival building with round arches, small buttresses and a bell tower. The first church on the parish site was built in 1881. The architect was a Mr. Blanchard of Portland and the contractor Patrick Walsh of Missoula.',
  'The Jesuit lay brother Joseph Carignano painted the interior, as he did the frescoes at St. Ignatius Mission. There are stained glass windows, a pipe organ and a 2,270-pound bell. Service times were not found on a page that could be read.',
  'A big Romanesque church with paintings by a Jesuit lay brother.',
  'An active parish church. Times of Mass were not read from the parish page; check before going. Street parking.',
  [W('St. Francis Xavier Church (Missoula, Montana)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/82003176']],
  conf='', th=None, thn=None, brick='?', hours='?', arch='Blanchard', builder='Patrick Walsh', archw='Wikipedia: architect "Mr. Blanchard" of Portland, contractor Patrick Walsh of Missoula'),

N('desmet-schoolhouse-missoula','DeSmet Schoolhouse','Missoula','mt','civic','standing',46.92957,-114.09745,'exact','view','drive','','1896–',
  'A one-room red brick school built in 1896 at the settlement of DeSmet, northwest of Missoula, after the first school burned in 1893. The trustees took the only bid for a brick building: J. A. Riddle, $635. Land was given by Henry Thibedeau and the bricks by Mr. Hollenbeck from a brickyard 1.8 miles east. It was listed for its place in local schooling and as a well-kept Folk Vernacular school.',
  'A symmetrical building with a steep wood-shingled gable roof, common-bond red brick of local make, a fieldstone foundation, a doorway under a segmental arch and three wide windows on each side. Its present use and whether it is open were not found.',
  'A one-room brick school built from the local brickyard.',
  'At 6105 Old Highway 10 West. No visiting hours or owner were found; look from the road.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/91000151'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/98c3ba33-77b1-4795-b95c-5dcdadd722b3']],
  conf='', th=None, thn=None, brick='yes', bcol='red', builder='J. A. Riddle', archw='National Register nomination form: Riddle, J. A., builder'),

N('ninemile-remount-depot-huson','Ninemile Remount Depot and Ranger Station','Huson','mt','fort','standing',47.06562,-114.39712,'site','open','drive','','1930–',
  'The Forest Service bought the old Allen Ranch in 1930 and made it the Ninemile Remount Depot, a base for packers and mules that supplied backcountry fire crews and work projects. Its buildings are in a Cape Cod style and were listed on the National Register in 1980. The Northern Region Pack Train still works from the compound.',
  'A visitor center and a self-guided tour of the historic buildings, set in pasture below the mountains. The Forest Service describes the buildings as Cape Cod in style; inside details were not checked.',
  'A packers\' depot from the early Forest Service.',
  'Lolo National Forest, 20325 Remount Road, Huson; no fee. The Forest Service page says the visitor center is open Memorial Day to Labor Day and the self-guided tour any time of year; call the Ninemile Ranger District at 406-626-5201 for current status.',
  [['Forest Service page','https://www.fs.usda.gov/r01/lolo/recreation/ninemile-remount-depot-and-historic-ranger-station'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/80002425']],
  conf='', th=None, thn=None, brick='?', hours='Visitor center Memorial Day to Labor Day; self-guided tour year-round'),

N('great-northern-depot-kalispell','Great Northern Railway Depot','Kalispell','mt','rail','standing',48.19938,-114.31306,'exact','open','drive','stations','1892–',
  'The depot from the years when Kalispell was a division point on the Great Northern main line, 1892 to 1904. The first train arrived on New Year\'s Day 1892. Fire gutted the depot in 1899 and it was rebuilt within the old walls; a 1929 remodel covered the brick in stucco and shortened the eaves. The railroad gave it to the city in 1964 and it now houses the Chamber of Commerce.',
  'A one- and two-storey building with a hipped wood-shingle roof, one-over-one windows and sills of rough native rock, as it looked after 1929. The water tank and other railroad buildings are gone; the park to the south goes with it. Interior not checked.',
  'A railroad depot that lost its main line in 1904.',
  'City-owned; the Chamber of Commerce office is inside. Days and hours not found. Parking at Depot Park.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/94000889'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/0767640a-9c15-405a-9fb9-8164ba44cc84']],
  conf='mixed', th=None, thn=None, brick='?', hours='?'),

N('hornet-lookout-flathead-forest','Hornet Lookout','Columbia Falls','mt','landmark','standing',48.87959,-114.51264,'site','permit','hike','','1922–1946',
  'A log fire lookout cabin of 1922 to 1923 on the summit of Hornet Mountain in the Flathead National Forest, put up by Forest Service seasonal workers for $719.38 after the great fire of 1910. It was staffed each summer from 1923 until about 1946 and is listed on the National Register.',
  'A 14 by 14 foot single-room cabin of 8 to 10 inch saddle-notched logs, with built-in storage, a wood stove, two bed frames and a handmade chair. Words "Hornet L.O." are spelled out in white rocks 75 feet to the east. It is reached on foot from a trailhead; the route and its length were not checked.',
  'A 1920s log lookout on a summit, rentable by the night.',
  'Flathead National Forest. Wikipedia says it can be rented from mid-June to October; the booking page was not read, so confirm with the forest. The pin is the Register\'s point for the summit.',
  [W('Hornet Lookout'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83001061']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none'),
]

PIN_NOTES={
'antelope-stage-station-broadview':'The National Register gives only a point east of Broadview, so the pin marks the general area.',
'western-heritage-center-parmly-billings-library':'The Register point for the library, on the site of the building.',
'fire-house-no-2-billings':'The Register point for 201 South 30th Street.',
'peter-yegen-house-billings':'The Register point for the house.',
'milwaukee-depot-missoula':'The Register point for the depot beside the Clark Fork.',
'northern-pacific-depot-missoula':'Moved about 60 m from the Register point onto the depot building seen on the aerial photograph.',
'st-francis-xavier-church-missoula':'The Register point for the church at 420 West Pine Street.',
'desmet-schoolhouse-missoula':'The Register point for the schoolhouse.',
'ninemile-remount-depot-huson':'Moved about 100 m from the Register point onto the cluster of ranch buildings seen on the aerial photograph.',
'great-northern-depot-kalispell':'The Register point for the depot.',
'hornet-lookout-flathead-forest':'The Register point for the summit lookout.',
}
