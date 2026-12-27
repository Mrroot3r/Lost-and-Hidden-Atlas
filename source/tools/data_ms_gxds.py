# December 27, 2026: Noxubee County, Mississippi (batch ms_gxds), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the Macon
# Historic District nomination, the National Register forms for Central Shuqualak and five houses, historical marker pages
# (HMdb), two posts about the Macon post office mural, and 2010 to 2025 aerial pictures. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def FORM(y,a): return L('Nomination form (Park Service, '+y+')','https://npgallery.nps.gov/GetAsset/'+a)
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(t,n): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
MACON=L('Macon Historic District nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/172.pdf')
BATCH={'key':'ms_gxds','label':'Noxubee County, Mississippi','added':'2026-12-27 00:52'}

PLACES=[
N('downtown-macon-ms-historic-district','Downtown Macon and Court Square','Macon','ms','town','standing',33.10700,-88.56080,'area','public','walk','','c.1835–1952',
'The heart of the Noxubee County seat, incorporated in 1833 and laid out in 1834. The town\'s historic district counts 300 buildings, from about 1835 to 1952. '
'State markers say Macon became the seat of Mississippi\'s government near the end of the Civil War; the girls\' school used as the capitol from 1864 is gone. '
'The business blocks along Jefferson Street are mostly one and two story brick stores of about 1880 to 1900, many with metal canopies over the sidewalk and many altered since.',
look='The A. Klaus store of about 1880 at 318 South Jefferson, with arched hoods over the upper windows and iron columns beside the door; the 1930 Bank of Macon at 315, '
'smooth stone with classical columns; the 1929 Masonic Temple at 107 South Jefferson, its arched brickwork over the upper windows; the small 1938–39 city hall on Pulaski Street; '
'the 1952 courthouse with its tall columns; and the Confederate monument of 1901 on the square. The two old county jails beside the square are separate places on this map.',
accn='City streets, open to walk at any time. Most buildings are private businesses: look from the sidewalk.',
links=[NR('02000207'),MACON,HM('First Court Term of Noxubee County','92658'),HM('Calhoun Institute','92656'),HRI('24290'),HRI('24291'),HRI('24333'),HRI('24334')],
brick='some',stars=2),

N('stennis-law-office-macon','Stennis Law Office','Macon','ms','civic','standing',33.105774,-88.561503,'site','view','walk','','c.1838',
'A tiny wooden office in the shape of a Greek temple, built about 1838 across Jefferson Street from the courthouse. The district nomination of 2002 calls it the oldest '
'commercial building in downtown Macon. It began as a law office, has housed many businesses, and went back to its first use in the 1950s. There were once two more '
'small buildings like it grouped with it.',
look='A one-room-wide frame front with a small porch under a triangular pediment, two square columns, and a door with a three-pane light over it between two windows '
'(as the nomination described it in 2002; no picture of it was found).',
accn='508 South Jefferson Street, facing the courthouse. A private office on a city street: look from the sidewalk.',
links=[HRI('24288'),MACON],
brick='no',bcol='none',stars=2),

N('first-united-methodist-church-macon','First United Methodist Church','Macon','ms','worship','standing',33.110915,-88.559669,'exact','view','walk','','1852',
'A brick church finished in 1852 as a plain Greek temple front and given its Gothic face in 1897, with two towers, buttresses and a triple arched entrance. The state '
'marker says it served as a hospital during the Civil War. The congregation dates from 1834.',
look='Two unequal towers at the corners, a small round rose window over a large pointed window, and stained glass set in tracery. The brick is painted white. A survey of '
'1981–1983 photographed its picture windows, among them the Annunciation, the Good Shepherd and an Easter scene.',
accn='104 North Jefferson Street. A church: see the outside from the sidewalk. No service times or visiting hours were read.',
links=[HRI('24296'),HM('First United Methodist Church','178999'),MACON],
brick='no',bcol='painted',stars=3),

N('church-of-the-nativity-macon','Church of the Nativity (Episcopal)','Macon','ms','worship','standing',33.113699,-88.559802,'exact','view','walk','','c.1908',
'A small Gothic Revival church of about 1908, brick and built in the shape of a cross, with a square tower topped like a castle wall.',
look='The buttressed, crenellated tower at the southwest corner, pointed windows with stained glass and tracery, three lancets and a small rose window in the front gable, '
'and a pointed-arch panelled door.',
accn='302 North Jefferson Street. A church: see it from the sidewalk. Service times were not read.',
links=[HRI('24295'),MACON],
brick='?',stars=2),

N('first-baptist-church-macon','First Baptist Church of Macon','Macon','ms','worship','standing',33.109159,-88.561989,'site','view','walk','','1909',
'The third church of a congregation organized in 1835, dedicated on December 19, 1909. The state marker says the basement of the church before it was a military hospital '
'during the Civil War. The inventory notes that the outside looks somewhat like R. H. Hunt\'s design for the First Baptist Church of Columbus.',
look='A red brick church under crossing gables on a corner lot, with a buttressed bell tower topped like a castle wall and the main doors at its corner.',
accn='Lawrence Street at West North Street. A church: see it from the sidewalk. Service times were not read.',
links=[HRI('24293'),HM('First Baptist Church','140686'),MACON],
brick='yes',bcol='red',stars=2),

N('macon-ms-post-office-mural','Macon Post Office and its treaty mural','Macon','ms','post','standing',33.108522,-88.560425,'exact','open','walk','','1940–1941',
'A New Deal era post office built in 1940 and 1941. Inside hangs a mural installed in 1944: Douglass Crockwell\'s dark, sweeping picture of the signing of the Treaty of '
'Dancing Rabbit Creek of 1830, by which the Choctaw gave up their Mississippi land; the treaty ground is in this county.',
look='A one-story reddish-brown brick building with a hipped roof, arched windows and a small porch of lacy ironwork over the door. The mural is in the lobby; a 2018 '
'note said it was still there.',
accn='201 South Jefferson Street. A working post office: go in during lobby hours, which were not read.',
hours='?',
links=[HRI('24326'),L('The mural, described (Suzassippi, 2014)','https://suzassippi.blogspot.com/2014/10/the-treaty-of-dancing-rabbit-creek.html'),MACON],
brick='yes',bcol='red',stars=3),

N('goodwin-harrison-house-macon','Goodwin-Harrison House','Macon','ms','house','standing',33.113529,-88.560571,'exact','view','walk','','c.1852',
'A square two-story wooden house of about 1852 with a front porch on six slender eight-sided columns, a mix of Greek Revival, Gothic and Italianate that the inventory '
'calls the Columbus style, after the town up the road. The nomination names A. M. O\'Connelly as its builder or architect. A cupola and crenellated chimneys shown in old '
'photographs are gone.',
look='Six octagonal columns the full height of the house, an upper gallery with interlaced jigsaw railing, arched upper windows, and a glassed conservatory on the south '
'side. The grounds step down to the street in terraces.',
accn='213 North Jefferson Street. A private home: look from the sidewalk.',
links=[NR('80002296'),FORM('1980','b241a115-39a2-464a-a218-95a7d494f935'),HRI('24305')],
arch='A. M. O\'Connelly',archw='National Register record and nomination form for the house.',
brick='no',bcol='none',stars=3),

N('maudwin-macon','Maudwin','Macon','ms','house','standing',33.109914,-88.559096,'site','view','walk','','c.1860',
'A picturesque cottage-style house with steep gables, built for Dr. Calvin Jarnigan. The nomination dates it about 1860; the state inventory says about 1870.',
look='Steep overhanging slate roof, slender chimneys, tall shuttered windows, and a porch and fence of cast iron with lacy capitals and brackets.',
accn='101 Washington Street, at Eighth Street. A private home: look from the sidewalk.',
conf='mixed',
links=[NR('85001929'),FORM('1985','ebf78958-9c95-4aae-840e-8b572609639c'),HRI('24308')],
brick='yes',bcol='red',stars=2),

N('yates-flora-house-macon','Yates-Flora House','Macon','ms','house','standing',33.11045,-88.55782,'exact','view','walk','','1868',
'A grand Greek Revival house with a two-story portico, unusually late for the style: it is believed to have been built in 1868 for John Lee Williams, though the '
'nomination found no document to prove it.',
look='Four tall Doric columns across the front, an iron balcony with a grape-leaf railing, and a small half-octagon entry with its own columns on the north side. An '
'eight-sided cupola once stood on the roof.',
accn='100 North Wayne Street. A private home: look from the sidewalk.',
links=[NR('82000578'),FORM('1982','4982eaaf-24c4-48b2-a51d-74b8c4980fd0'),HRI('24310')],
brick='no',bcol='none',stars=2),

N('william-scales-house-macon','William Henry Scales House','Macon','ms','house','standing',33.132964,-88.555562,'exact','view','drive','','1892',
'A Queen Anne house with a tower on a knoll about a mile north of Macon, built in 1892 by William Henry Scales, a retired merchant. The nomination calls it possibly a '
'design of George F. Barber of Knoxville; the Park Service record lists Barber as the architect.',
look='An eight-sided tower with a curved roof and finial, patterned shingles, jigsawn gable trim, brackets and hanging drops, and a wraparound porch.',
accn='608 Magnolia Drive (formerly 1108). A private home: look from the road.',
links=[NR('02000858'),FORM('2002','2ce9869e-4b36-409a-a7f1-d4155a763536'),HRI('24353')],
arch='George F. Barber',archw='National Register record lists Barber; the nomination form calls it a possible association.',
brick='no',bcol='none',stars=3),

N('mcgeehee-ames-house-noxubee','McGeehee-Ames House (Hardscrabble)','Macon','ms','house','standing',33.141646,-88.555111,'exact','view','drive','','c.1835',
'One of the earliest Greek Revival houses left in the county, a low galleried cottage. The Park Service record gives 1835 and the state inventory about 1850. Its '
'framing lumber keeps the curved marks of an early portable sawmill.',
look='A story-and-a-half white house with square columns across a recessed front porch, six-over-six windows and shutters.',
accn='East side of Magnolia Drive, north of Macon. A private home with a fenced yard: look from the road.',
conf='mixed',
links=[NR('92000853'),FORM('1992','64719887-12c0-47f5-83e4-9bc1c09469ea'),HRI('24349')],
brick='no',bcol='none',stars=2),

N('new-zion-church-noxubee','New Zion Church (abandoned)','Macon','ms','worship','ruins',33.072788,-88.590322,'site','ask','drive','','c.1900',
'A plain wooden country church of about 1900, left to the pine woods southwest of Macon. The state inventory, with photographs from November 2023, calls it heavily '
'deteriorated and in danger of collapsing; a back room had mostly fallen in.',
look='A gabled clapboard church among young trees, with original sanctuary doors and some old windows. Inside, the 2023 photographs show a bare sanctuary strewn with debris.',
accn='Near Perkins Road and Lisa Marie Road. The owner was not found. Ask before going onto the land, and do not go inside: it is in danger of falling.',
links=[HRI('2145913425')],
brick='no',bcol='none',stars=3),

N('mashulaville-baptist-church','Mashulaville (Elim) Baptist Church','Mashulaville','ms','worship','standing',33.078827,-88.74868,'exact','view','drive','','1855',
'A country church built in 1855 for a congregation organized in 1835 in a schoolhouse on Hashuqua Creek. The state marker says services have been held without a break since.',
look='A white wooden temple front: four square columns under a broad triangular gable and two front doors side by side (photographs of 1987).',
accn='Mississippi Highway 490 south of Highway 14. A church: see it from the road.',
links=[HRI('24356'),HM('Mashulaville (Elim) Baptist Church','140665')],
brick='no',bcol='none',stars=3),

N('mashulaville-dormitory-noxubee','Mashulaville Dormitory (Noxubee Agricultural High School)','Mashulaville','ms','school','standing',33.07646,-88.75467,'exact','view','drive','','c.1928',
'The girls\' dormitory of a boarding high school for farm children, built about 1928. Earlier buildings of the school were lost: the boys\' dormitory burned about 1938 and '
'the old administration building was gone about 1940.',
look='A two-story red brick building with a brick band between the floors, a hipped metal roof, two brick chimneys and a long front porch. A sign over the porch read '
'Mashulaville Dormitory in 2017.',
accn='North side of Mississippi Highway 490. Private property: look from the road.',
links=[HRI('36882'),HRI('36878')],
brick='yes',bcol='red',stars=2),

N('soule-chapel-noxubee','Soule Chapel and Cemetery','Macon','ms','worship','standing',33.175882,-88.627179,'exact','view','drive','','1835',
'A Methodist chapel and burying ground dating from 1835, first called Cockrell Church and renamed for Bishop Joshua Soule.',
look='A small one-story chapel at the edge of a cemetery in a clearing in the woods, reached by dirt road. No picture of the building was found, so its present fabric '
'was not checked.',
accn='Northwest of Macon. A church and cemetery: visit respectfully and stay outside the chapel.',
links=[HRI('24336'),HM('Soule Chapel','140687')],
brick='?',stars=2),

N('brooksville-baptist-church-ms','Brooksville Baptist Church','Brooksville','ms','worship','standing',33.23430,-88.58185,'exact','view','walk','','1869',
'A wooden Gothic church of 1869. It was proposed for the National Register in 1984 and turned down.',
look='A wooden church with a tall tower at the front corner, pointed like a spire. Newer brick-and-frame wings stand beside it.',
accn='In the middle of Brooksville. A church: see it from the street.',
links=[HRI('24265')],
brick='no',bcol='none',stars=2),

N('church-of-the-ascension-brooksville','Church of the Ascension (Episcopal)','Brooksville','ms','worship','standing',33.233839,-88.584917,'exact','view','walk','','1912',
'A small wooden Episcopal church, consecrated on May 17, 1912.',
look='A rectangular wooden church with pointed Gothic windows and a tower in the middle of the front.',
accn='In Brooksville. A church: see it from the street.',
links=[HRI('24264')],
brick='no',bcol='none',stars=2),

N('lynn-creek-presbyterian-church','Lynn Creek Presbyterian Church','Brooksville','ms','worship','standing',33.218524,-88.748134,'exact','view','drive','','c.1890',
'A little country church of about 1890 in the Lynn Creek community, west of Brooksville.',
look='A small single building in a mown clearing with graves round it, deep in pine woods beside a dirt road. No picture from the ground was found.',
accn='Lynn Creek community. Look from the road; ask before going onto the grounds.',
links=[HRI('24281')],
brick='?',stars=2),

N('central-shuqualak-historic-district','Shuqualak\'s old storefronts (Central Shuqualak Historic District)','Shuqualak','ms','town','standing',32.97945,-88.56960,'area','public','walk','','c.1870–1928',
'What is left of the brick business blocks of a railroad town that was rebuilt after a fire in 1885. The nomination of 1980 described stores of the 1870s, 1900s and '
'1920s, many built by the contractors Logan Kline and Henry Morton. Much has gone since: the two-story E. F. Nunn store of about 1870 was torn down between 2012 and '
'2016, and the depot and several other stores are gone.',
look='A short row of one-story brick stores on Pine Street, among them the old post office and Dick Flora\'s store of 1922, and more on Mulberry Street facing the tracks. '
'In 1980 the old Bank of Shuqualak had its teller windows, carved oak and pressed metal ceiling, and several stores kept their wooden interiors; none of that was checked.',
accn='Town streets, open to walk. The buildings are private: look from the sidewalk.',
links=[NR('80002297'),FORM('1980','fec5f17c-9915-420c-8b2a-6e4bf56d1504'),HRI('24380'),HRI('24369')],
builder='Logan Kline; Henry Morton',archw='National Register record and nomination form: the 1920s buildings.',
brick='?',stars=2),

N('noxubee-lookout-tower','Noxubee Lookout Tower','Macon','ms','tower','standing',33.099671,-88.658175,'exact','view','drive','','',
'A fire lookout tower west of Macon, listed in the state\'s building inventory. No date or history was found.',
look='A tall open tower with its cab on top, standing among trees behind a yard with sheds. It showed on aerial pictures taken in July 2025.',
accn='It stands beside private buildings: look from the road, and do not climb it.',
links=[HRI('35652')],
brick='no',bcol='none',stars=2),

N('shuqualak-grist-mill','Shuqualak Grist Mill','Shuqualak','ms','mill','standing',32.978659,-88.570084,'exact','view','walk','','c.1930',
'A small town grist mill of about 1930, at the corner of Line and Domingue streets.',
look='A small two-story building under a red roof. No picture from the ground and no description were found, so what survives of the machinery is not known.',
accn='Northeast corner of Line and Domingue streets. Private: look from the street.',
links=[HRI('36641')],
brick='?',stars=2),
]

PIN_NOTES={
 'downtown-macon-ms-historic-district':"Set on South Jefferson Street among the store blocks by the courthouse.",
 'stennis-law-office-macon':"On the small building across Jefferson Street from the courthouse walk, seen on the 2025 aerial, 13 m west of the state inventory's point. Identified by its place and address, not by a picture.",
 'first-united-methodist-church-macon':"The state inventory's point, on the church roof on the aerial.",
 'church-of-the-nativity-macon':"The state inventory's point, at the church's red cross-shaped roof on the aerial.",
 'first-baptist-church-macon':"The state inventory's point for the church.",
 'macon-ms-post-office-mural':"The state inventory's point, on the post office roof on the aerial.",
 'goodwin-harrison-house-macon':"The state inventory's point, on the house's red roof on the aerial.",
 'maudwin-macon':"The state inventory's point, at the house on the corner lot on the aerial.",
 'yates-flora-house-macon':"On the house's roof on the aerial, about 17 m from the state inventory's point.",
 'william-scales-house-macon':"The state inventory's point, on the house and its tower on the aerial.",
 'mcgeehee-ames-house-noxubee':"The state inventory's point, on the house beside Magnolia Drive on the aerial.",
 'new-zion-church-noxubee':"On the roof seen in a winter satellite picture of December 2010, about 70 m south of the state inventory's point. Trees hide it in later pictures; photographs of November 2023 show it still standing.",
 'mashulaville-baptist-church':"The state inventory's point, on the church roof on the aerial.",
 'mashulaville-dormitory-noxubee':"On the dormitory's metal roof on the aerial, by the state inventory's point.",
 'soule-chapel-noxubee':"The state inventory's point, on the chapel beside the cemetery on the aerial.",
 'brooksville-baptist-church-ms':"On the old church and its tower on the aerial, 33 m north of the state inventory's point, which falls on a newer wing.",
 'church-of-the-ascension-brooksville':"The state inventory's point, on the church roof on the aerial.",
 'lynn-creek-presbyterian-church':"The state inventory's point, on the small building seen on the aerial.",
 'central-shuqualak-historic-district':"Set on the row of stores at Pine and Mulberry streets, seen on the 2025 aerial.",
 'noxubee-lookout-tower':"The state inventory's point, at the tower seen on the 2025 aerial.",
 'shuqualak-grist-mill':"The state inventory's point, on the small red-roofed building on the aerial.",
}
