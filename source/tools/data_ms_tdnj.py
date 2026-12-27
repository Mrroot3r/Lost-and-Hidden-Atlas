# December 27, 2026: Choctaw County, Mississippi (batch ms_tdnj), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and photographs, the National Register
# nomination forms for the Colonel John Weir House, the Choctaw Lake Ranger Residence and the Old Natchez Trace segment,
# historical marker pages and their photographs (HMdb), SAH Archipedia, the 10 Most Endangered Historic Places list, an
# MSGenWeb page, and aerial pictures for every pin. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def SAH(n,t): return L('SAH Archipedia: '+t,'https://sah-archipedia.org/buildings/'+n)
BATCH={'key':'ms_tdnj','label':'Choctaw County, Mississippi','added':'2026-12-27 19:06'}

PLACES=[
N('south-union-campground-ms','South Union Church and Camp Ground','Ackerman','ms','worship','standing',33.32652,-89.22952,'site','view','drive','','1872–1914',
'A Methodist camp meeting in the woods northwest of Ackerman. The church was organized in 1865 and the camp meeting in 1872, on land given by William Parham Pollard. '
'Families stayed in wooden cabins called tents around an open-sided preaching shed called the tabernacle. Fire burned the tabernacle and nearly all the tents on '
'July 18, 1914, and members and neighbors built new ones that same year. A tornado had already wrecked the church and the camp in 1883.',
look='The tabernacle has a broad hip roof on a frame of unpeeled and roughly hewn posts. The tents around it are mostly dogtrots, two rooms with an open passage between, '
'some with porches, under wide clapboards or board and batten. A white frame church stands with them, and a cemetery dating to 1840.',
accn='South Union Road, just west of Lebannon Road, about 2.6 miles northwest of Ackerman; the marker gives 2441 South Union Road. This is church ground in use: '
'look from the road, and do not go into the cabins. The marker says the camp meeting is held each year beginning the Friday before the fourth Sunday of July.',
links=[HRI('3515'),SAH('MS-02-CH9','South Union Methodist Campground'),HM('244506','South Union Church and Camp Meeting'),HM('244505','South Union Church Campmeeting'),
       L('MSGenWeb: South Union Methodist Church','https://msgw.org/choctaw/SoUnionChurch.html')],
brick='no',stars=4),

N('old-lebanon-campground-ms','Old Lebanon Presbyterian Church and Camp Ground','Ackerman','ms','worship','standing',33.32965,-89.22420,'exact','view','drive','','1840–1887',
'A Presbyterian church and camp meeting ground begun in 1840 by the Rev. William A. Gray. A tornado destroyed the first church in 1883, and it was rebuilt on the same '
'spot in 1887. The state marker, put up in 1969, says camp meetings had been held here every year since before the Civil War.',
look='A white frame church with a gable porch, ringed by wooden camp cabins with metal roofs, some newer than others, and a cemetery beside them.',
accn='Lebannon Road, a quarter mile north of South Union Road (the marker gives 2442 Lebannon Road). Church ground: look from the road and do not go into the cabins. '
'Meeting dates were not checked.',
links=[HM('244510','Old Lebanon Presbyterian Church and Campground')],
brick='no',stars=3),

N('bethsalem-presbyterian-church-ms','Bethsalem Presbyterian Church','Weir','ms','worship','standing',33.19891,-89.17739,'exact','view','drive','','early 1840s',
'The Rev. James Martin began this congregation about 1839. The state marker says the present building, of virgin pine, was put up in the early 1840s, and that the '
'church was known as a mother of churches, with a session house, a school and a yearly camp meeting.',
look='A white clapboard church under a metal gable roof, with a porch across the front sheltering two doors. An old cemetery lies across the road.',
accn='139 Concord-Bethsalem Road, a tenth of a mile north of Highpoint-Weir Road, southeast of Weir. Church property: look from the road. Whether services are still '
'held, and the inside, were not checked.',
links=[HRI('3519'),HM('244513','Bethsalem Presbyterian Church'),
       L('Cemeteries of Dancing Rabbit Creek: Bethsalem Cemetery','https://cemeteriesofdancingrabbitcreek.blogspot.com/2009/02/bethsalem-cemetery-choctaw-county-ms.html')],
brick='no',stars=3),

N('cochran-pinnix-hotel-ackerman','Cochran-Pinnix Hotel','Ackerman','ms','hotel','standing',33.30936,-89.17216,'exact','view','walk','','about 1908',
'A two-story brick railroad hotel, built about 1908 where an earlier wooden hotel had burned. It faced the Illinois Central depot, which is gone. It was called the '
'Cochran Hotel and later the Pinnix. In 2017 it was listed among the state\'s most endangered places: the owner had applied to take it down, and it was then sold to '
'a buyer who planned to restore it.',
look='Red brick with gables in the hip roof, arched window heads, and a deep porch on wooden columns wrapping around it. State photographs from September 2026 show it '
'empty and in poor repair, with rooms inside stripped to the studs; the staircase and its paneling were still there.',
accn='East Quinn Street, a block from the courthouse. Private and empty: look from the street and do not go onto the porch or inside.',
links=[HRI('3508'),L('10 Most Endangered Historic Places in Mississippi, 2017','https://www.10mostms.com/listings-entry/2017')],
brick='yes',bcol='red',stars=3),

N('choctaw-county-courthouse-ackerman','Choctaw County Courthouse','Ackerman','ms','gov','standing',33.30911,-89.17275,'exact','open','walk','','1941',
'The county seat moved toward the railroad in the 1880s, and this courthouse replaced one of 1887. The Jackson architect N. W. Overstreet designed it, and it was put '
'up in 1941 with help from the Work Projects Administration, in poured concrete.',
look='A white Art Moderne front: a tall five-window middle with lower wings, fluted corners, a small scalloped edge along the top, the name in square letters and a '
'stylized eagle over the door. A bronze plaque inside names the builders of 1941.',
accn='22 East Quinn Street, a working courthouse. Office hours were not found on a page run by the county.',
hours='?',
links=[HRI('3500'),SAH('MS-02-CH8','Choctaw County Courthouse')],
brick='no',bcol='none',stars=2,
arch='N. W. Overstreet',archw='State inventory, SAH Archipedia and the plaque inside the courthouse.',
builder='Works Progress Administration',
stone='CHOCTAW COUNTY COURT HOUSE ERECTED A.D. 1941 WITH THE ASSISTANCE OF THE WORK PROJECTS ADMINISTRATION',
stonew='The top lines of the bronze plaque inside the courthouse, read in a state inventory photograph of 2026.'),

N('old-choctaw-county-jail-ackerman','Old Choctaw County Jail','Ackerman','ms','jail','standing',33.30870,-89.17320,'exact','view','walk','','',
'The old county jail beside the courthouse. The state inventory lists it and photographed it in 2014 but gives no date of building.',
look='A plain two-story brick block under a hip roof, painted white, with tall narrow windows and a stepped brick cornice. A lower one-story wing was built against it.',
accn='On the courthouse grounds, southwest of the courthouse. Look from outside.',
links=[HRI('2145892915')],
brick='no',bcol='painted',stars=2),

N('ackerman-methodist-church','Ackerman United Methodist Church','Ackerman','ms','worship','standing',33.31100,-89.17136,'exact','view','walk','','1912',
'The Methodist church of Ackerman, at 118 Church Street. The state inventory dates the building to 1912.',
look='A large church with crossing roofs, just north of the downtown store blocks. Its front, windows and walls were not checked from the ground.',
accn='118 Church Street. Look from the street; service times were not checked.',
links=[HRI('3503')],
brick='?',stars=2),

N('ackerman-presbyterian-church','Ackerman Presbyterian Church','Ackerman','ms','worship','standing',33.31236,-89.17325,'exact','view','walk','','about 1900',
'The Presbyterian church of Ackerman, which the state inventory dates to about 1900.',
look='A small church with a red roof among trees. Its walls and windows were not checked from the ground.',
accn='In town, north of the courthouse. Look from the street; service times were not checked.',
links=[HRI('3504')],
brick='?',stars=2),

N('col-john-weir-house','Colonel John Weir House','Weir','ms','house','standing',33.26696,-89.28826,'exact','view','walk','','1878',
'Col. John Weir, for whom the town is named, built this house in 1878, probably with lumber from his own sawmill, and it was enlarged about 1890 and 1910. His mill '
'on the Yockanookany ground wheat and corn, ginned cotton and sawed timber. Descendants lived in the house until 1985. The National Register listed it in 1997.',
look='A one-story white weatherboard Greek Revival house with a small gabled portico, corner pilasters and tall six-over-six windows with old glass. The state marker '
'stands in front.',
accn='On Ann Street in Weir, just south of the middle of town. The Weir Historical Society owned it in 1997; who does now, and whether it opens, were not checked. '
'Look from the street.',
links=[NR('97001378'),NF('3583'),HM('205434','Col. John Weir House')],
brick='no',stars=2),

N('choctaw-lake-ranger-residence','Choctaw Lake Ranger Residence','Ackerman','ms','house','standing',33.27237,-89.14377,'exact','view','drive','','1936–1938',
'The manager\'s house of a recreation ground that the Works Progress Administration built for the Soil Conservation Service between 1936 and 1938. The dance pavilion, '
'lodge, bath house and cabins that went with it have all been taken down. The land passed to the Forest Service.',
look='As the 1998 nomination describes it: rough cypress siding, roof rafters and porch posts of peeled logs, a native stone foundation and a three-story water tower '
'with a hip roof. A federal aerial picture of September 2025 shows the roof standing in a small clearing in the woods; its condition up close was not checked.',
accn='At Choctaw Lake Recreation Area in the Tombigbee National Forest, southeast of Ackerman. It was a residence: look from the road and do not approach it.',
links=[NR('01000753'),HRI('3556'),NF('3556')],
brick='no',stars=2),

N('old-natchez-trace-mathiston-stop','Old Natchez Trace, the stop south of Mathiston','Mathiston','ms','landmark','traces',33.47523,-89.20515,'site','public','walk','','1801–1807',
'A surviving stretch of the Natchez Trace, the post road between Nashville and Natchez that the government had improved between 1801 and 1807. The National Register '
'listed this segment in 1976.',
look='The old roadbed runs down a small hill. When it was nominated about 600 feet of it was kept mowed, with a sign; beyond that it was grown over with young pines.',
accn='A Natchez Trace Parkway stop with a parking area and a historical marker, near Burdine Road south of Mathiston. Parkway land, open to the public.',
links=[NR('76000159'),HM('87483','The Old Natchez Trace')],
brick='no',stars=2),
]

PIN_NOTES={
'south-union-campground-ms':'The state inventory point, among the camp buildings seen from the air. The tabernacle itself could not be told apart from above.',
'old-lebanon-campground-ms':'On the church, seen from the air among the camp cabins.',
'bethsalem-presbyterian-church-ms':'On the church, seen from the air.',
'cochran-pinnix-hotel-ackerman':'On the hotel roof, seen from the air.',
'choctaw-county-courthouse-ackerman':'On the courthouse, seen from the air.',
'old-choctaw-county-jail-ackerman':'On the old jail, seen from the air.',
'ackerman-methodist-church':'On the church, seen from the air.',
'ackerman-presbyterian-church':'On the church, seen from the air.',
'col-john-weir-house':'On the house behind the state marker, seen from the air. The nomination gives the address as 102 Ann Street; the marker page gives 815.',
'choctaw-lake-ranger-residence':'On the roof seen in a federal aerial picture of September 2025.',
'old-natchez-trace-mathiston-stop':'At the position HMdb gives for the Old Natchez Trace marker at the stop. Trees hide the roadbed from the air.',
}
