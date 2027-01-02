# December 27, 2026: Franklin County, Mississippi (batch ms_fkwn), claimed by name with tools/choose.py --claim.
# Sources opened in this session: National Register nomination forms (Park Service), the state historic resources inventory
# (MDAH) map layer for names and positions, Mississippi Rails' history of the Homochitto Lumber Company, the state aid road
# office's bridge list, two photo blogs of Bude (2013), a blog of Hamburg (2012), Recreation.gov, and aerial pictures for
# what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(u): return L('National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/'+u)
HRI=L('State historic resources inventory map (MDAH)','https://gisserver.mdah.ms.gov/arcgis/rest/services/Hosted/Architecture/FeatureServer/0')
RAILS=L('Mississippi Rails: Homochitto Lumber Co.','https://msrailroads.com/Homochitto.htm')
TRACK=L('The Trackside Photographer: Railroad Town, Bude','https://thetracksidephotographer.com/2016/07/21/railroad-town-bude-mississippi/')
PIP=L('Photography in Place: The Town of Bude (2013)','http://photography-in-place.blogspot.com/2013/08/the-town-of-bude.html')
BR=L('State aid road office: county bridge list (Franklin)','https://www.osarc.ms.gov/Docs/data/BR-19.HTM')
RAILACC='An active railroad bridge: a 2016 article says the Natchez Railway runs trains on this line between Natchez and Brookhaven. Look from a public road only. Do not walk on the tracks or the bridge. Where to stop and how much can be seen from the road were not checked.'
BATCH={'key':'ms_fkwn','label':'Franklin County, Mississippi','added':'2026-12-27 15:45'}

PLACES=[
N('homochitto-lumber-mill-ruins-bude','Homochitto Lumber Company mill ruins','Bude','ms','mill','ruins',31.46154,-90.83979,'exact','ask','drive','','1912–1936',
'This was the big pine mill that made the town of Bude. The company was formed at Brookhaven in 1912 by lumbermen mostly from Pennsylvania, laid the foundation on June 12, 1912, and had the mill running on February 1, 1913. '
'The sawmill was concrete and steel, could cut 150,000 to 200,000 feet of lumber a day, and employed more than 800 people. It cut out and closed in October 1936, and the plant and timberland were sold in 1943 to another lumber company.',
look='On the 2025 aerial: a wide spread of old concrete slabs and footings, a building with a rusty metal roof, roofless concrete shells with trees growing inside, and a pond to the west. Which of these belong to the first mill was not checked.',
hook='The concrete remains of the mill that built a town in nine months.',
accn='The ruins sit south of the railroad on ground beside a working lumber yard. The owner was not checked. Ask before going in; whether they can be seen from a public road was not checked.',
links=[RAILS,TRACK],
brick='?',stars=3),

N('bude-depot-ms','Bude Railroad Depot','Bude','ms','rail','standing',31.46216,-90.84423,'exact','view','walk','','c. 1908',
'The Mississippi Central depot of a mill town. Bude was surveyed in June 1912 for the Homochitto Lumber Company\'s new mill, and a depot was among the buildings put up in the town\'s first nine months; whether this is that same building was not checked. The state\'s historic inventory estimates that the depot was built in 1908, which is earlier than that survey. '
'A photograph from the air in the 1920s shows the depot between the town and the mill.',
look='A one-story tan and brown wooden depot with wide eaves, "BUDE" lettered on it, an old semaphore signal pole and an old baggage cart in photographs from 2013. It still has its roof on the 2025 aerial.',
accn='Beside the tracks near Main Street. Trains still use this line: look from the street and stay off the rails. Whether you can go in was not checked.',
links=[RAILS,TRACK,PIP,L('MDAH old postcard: Depot, Bude','https://da.mdah.ms.gov/series/cooper/detail/19063'),L('State historic resources inventory: Bude Depot','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=8082&view=architectural'),HRI],
brick='no',stars=3,conf='mixed'),

N('bude-main-street-ms','Old stores on Main Street, Bude','Bude','ms','town','standing',31.46279,-90.84321,'area','view','walk','','',
'Bude went from nothing to more than 1,200 people within about a year of 1912, with a depot, a 40-room hotel and twelve stores, and later drug stores, a theatre, car dealers and a bowling alley. The mill closed in 1936. A few old store buildings are left on Main Street, just north of the tracks.',
look='A two-story red brick store with an outside stair on the side facing the tracks, photographed in 2013 as a hardware store, and a former Ford dealership with a curved concrete front, empty that year. What is open or standing today was checked only from the air, which shows the row still roofed.',
accn='Main Street, seen from the sidewalk. The buildings are private.',
links=[PIP,TRACK,RAILS],
brick='yes',bcol='red',stars=2),

N('hamburg-old-store-ms','Old country store at Hamburg','Hamburg','ms','shop','standing',31.57912,-91.06755,'exact','view','drive','','',
'An abandoned concrete block store with a stepped front, across the road from where Hamburg\'s railroad depot stood. Hamburg was a town on the Yazoo and Mississippi Valley line, whose first passenger train came through on August 10, 1884. '
'The depot, still there in a visitor\'s photographs of May 2012, is gone on aerials from 2014 on.',
look='In May 2012: white painted blocks, a stepped parapet, a porch roof on thin iron posts, an old wooden bench by the door, a feed sign, and the concrete island where gas pumps stood. The roof still shows on a July 2025 aerial; the front has not been checked since 2012.',
accn='At the crossing of Hamburg Road and Railroad Avenue. It is private: look from the road.',
links=[L('Southern Lagniappe: Hamburg (2012, with pictures)','https://southernlagniappe.blogspot.com/2012/05/hamburg-ms-depot.html'),L('MSGenWeb: The Story of Hamburg','https://msgw.org/franklin/hamburg.htm')],
brick='no',stars=2),

N('eddiceton-bridge-ms','Eddiceton Bridge','Eddiceton','ms','bridge','standing',31.493144,-90.789403,'exact','view','drive','','1909',
'A 337-foot steel bridge of 1909 over the Homochitto River, south of Eddiceton. It has two different trusses side by side, a Pratt span of 151 feet and a camelback span of 186 feet, joined with pins and set on metal piers filled with concrete. Franklin County owns it. It is on the National Register.',
look='Two tall spans, one with a flat top and one with a humped top, over a wide bed of pale sand.',
hook='Two kinds of 1909 truss over a river of white sand.',
accn='On the county road south of Eddiceton. Whether it is open to cars or people was not checked, so do not count on crossing it.',
links=[NR('88002404'),NF('89008873-2120-42ee-a990-3fa2b75ebe0e')],
brick='no',stars=3),

N('lucien-bridge-ms','Lucien Bridge','McCall Creek','ms','bridge','standing',31.511539,-90.666525,'exact','view','drive','','1938',
'A one-lane steel bridge of 1938 over McCall Creek at the old mill community of Lucien, two matching Pratt trusses of 151 feet each with a wooden deck. When it was listed on the National Register in 2005 it was one of the most intact one-lane bridges of its kind left in Mississippi.',
look='Two identical rusty truss spans end to end over a sandy creek.',
accn='On the old Stewart Road at Lucien. The state bridge list marks it closed: do not walk or drive on it.',
links=[NR('05000611'),NF('38834576-c1e4-4e7a-8309-58952a606503'),BR],
brick='no',stars=2),

N('wright-road-bridge-ms','Wright Road Bridge','McCall Creek','ms','bridge','standing',31.59488,-90.73675,'exact','view','drive','','1903',
'A closed steel truss bridge over the Homochitto River near the north edge of the county. The state bridge list gives 1903, two spans and about 460 feet of bridge, owned by the county.',
look='A long, narrow, rusty truss crossing sandbars and river, with trees crowding both ends.',
hook='An old closed truss bridge far out on a county road.',
accn='Wright Road. The state list marks the bridge closed: do not go on it. The condition of the road to it was not checked.',
links=[BR,HRI],
brick='?',stars=3),

N('middle-fork-railroad-bridge-ms','Middle Fork railroad bridge','Meadville','ms','bridge','standing',31.482998,-90.914527,'exact','view','drive','','',
'A steel truss bridge carrying the railroad over the Middle Fork of the Homochitto, west of Meadville. The line across the county was built in the early 1900s, but the date of this bridge was not found.',
look='A rusty through truss just north of the road bridge, over a sandy stream bed.',
accn=RAILACC,
links=[HRI,RAILS],
brick='?',stars=2),

N('morgan-fork-railroad-bridge-ms','Morgan Fork railroad bridge','Roxie','ms','bridge','standing',31.511721,-90.982002,'exact','view','drive','','',
'A steel truss bridge carrying the railroad over Morgan\'s Fork, between Roxie and Meadville. Its date was not found.',
look='A rusty through truss over a creek in deep woods.',
accn=RAILACC,
links=[HRI,RAILS],
brick='?',stars=2),

N('homochitto-railroad-bridge-ms','Homochitto River railroad bridge at Eddiceton','Eddiceton','ms','bridge','standing',31.502694,-90.7779,'exact','view','drive','','',
'A long steel truss bridge carrying the railroad across the Homochitto River near Eddiceton. Its date was not found.',
look='A long rusty truss reaching across a wide river bed of white sand.',
accn=RAILACC,
links=[HRI,RAILS],
brick='?',stars=2),

N('charles-walton-beam-house-ms','Charles Walton Beam House','McCall Creek','ms','house','standing',31.419521,-90.682278,'exact','view','drive','','late 1850s',
'A Greek Revival farmhouse of the late 1850s. Charles W. Beam, born in Massachusetts in 1819, came to Mississippi about 1838 and served in the state constitutional convention of 1868. The house keeps its old log smoke house and a frame barn, and a family cemetery lies across the road. It is on the National Register.',
look='A story-and-a-half weatherboard house with a front porch, brick chimneys on the ends (one rebuilt, the other still with its buttressed base and molded cap), windows of nine panes over six and wavy-topped window heads.',
accn='Private home on the south side of Bogue Chitto Road: look from the road only.',
links=[NR('90000437'),NF('a6ba0c07-2dc8-49a6-bc3f-70d5e5d03f41')],
brick='some',stars=3),

N('clear-springs-recreation-area-ms','Clear Springs Recreation Area','Meadville','ms','park','standing',31.425176,-90.986219,'area','open','walk','','1935–1937',
'A lake and picnic ground built by the Civilian Conservation Corps from 1935 to 1937 in what is now the Homochitto National Forest. Its picnic pavilion and gazebo are among the few rustic CCC buildings left in the national forests of Mississippi, and are on the National Register.',
look='A T-shaped pavilion of peeled logs with a brick fireplace and open log roof trusses, and a gazebo by the lake that the CCC dug at the same time. A one-mile trail goes round the lake.',
hook='Log pavilion and gazebo the CCC built by their own lake.',
accn='3888 Clear Springs Road, Meadville, in the national forest. There is a day-use area and 22 campsites; the pavilion can be reserved. Recreation.gov says it is generally open all year, but weather and road conditions can close it.',
links=[NR('99001282'),NF('62101ff3-2549-4dae-9bdd-408b5804d99a'),L('Recreation.gov: Clear Springs','https://www.recreation.gov/camping/campgrounds/10158683')],
brick='some',stars=3,hours='Generally open all year, first come, first served'),
]

PIN_NOTES={
'homochitto-lumber-mill-ruins-bude':'Pin is on the ruins seen on the 2025 aerial.',
'bude-depot-ms':'Pin is on the depot roof on the 2025 aerial.',
'bude-main-street-ms':'Pin is on the brick store at the south end of the old row.',
'hamburg-old-store-ms':'Pin is on the store roof, placed by matching the 2012 photographs to the aerial.',
'eddiceton-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'lucien-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'wright-road-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'middle-fork-railroad-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'morgan-fork-railroad-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'homochitto-railroad-bridge-ms':'Pin is on the bridge on the 2025 aerial.',
'charles-walton-beam-house-ms':'Pin is on the house seen on the 2025 aerial.',
'clear-springs-recreation-area-ms':'Pin is on the pavilion under the trees; the lake is beside it.',
}
