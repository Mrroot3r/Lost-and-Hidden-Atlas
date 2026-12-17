# Onondaga County towns, New York: National Register listings outside the city of Syracuse that the Atlas did not yet have
# (Lakeview Cemetery in Skaneateles with its Cass Gilbert mausoleum, the Camillus Cutlery headquarters, the Wilcox Octagon
# House, Martisco station, Drover's Tavern at Oran, the one-room schools of Cicero, Manlius, Pompey, Delphi Falls and Borodino,
# the Federal church at Delphi Falls, the old St. Mark's church at Jamesville, Borodino Hall, Whig Hill, the Kelsey-Davey farm
# and the Shepard Settlement cemetery).
# Read from Wikipedia, the National Register records and the forms for Lakeview Cemetery and the cutlery headquarters, the
# Central New York Chapter NRHS, the Cicero Historical Society, the Delphi Falls United Church, the Camillus history site,
# CNY 55 Plus, the Eagle News, 6sqft and the Historical Marker Database.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'onon_vmbh','label':'Onondaga County towns, New York','added':'2026-12-17 14:52'}

PLACES=[
N('lakeview-cemetery-skaneateles','Lakeview Cemetery and the Loney Mausoleum','Skaneateles','cny','burial','standing',42.94283,-76.44023,'site','public','walk','cemeteries','1802, 1871',
  "Skaneateles buried its dead here from the early 1800s: a settlement burial ground, God's Acre of the Skaneateles Religious Society (1812), a Quaker burial ground and a private plot laid out in 1846 were all on this high ground. By the 1840s God's Acre was so full that the sexton was said to find bones wherever he dug. The Lakeview Cemetery Association, formed in 1871, took the old grounds in and laid out a larger cemetery with a view of the lake; it is still in use, with about 9,350 known burials.",
  look="The 60-foot Soldiers and Sailors Monument of 1895 (by John D. Barrow), a steeple-shaped tower of about 240 tons of rough gray limestone, open on two sides under stone arches and topped by a Union soldier; inside are marble tablets with the town's Civil War enlistments. The Burrows Memorial Chapel of 1926 (Carl Haug & Sons) is Collegiate Gothic in Onondaga limestone with a slate roof. The Loney Mausoleum of 1900, by Cass Gilbert, is a small stone temple with Doric pilasters and a bronze door showing a woman drawing a veil over her face; it is empty. The Friends' plot at the west end of section 7 has few early markers, as was Quaker practice. Old white cast-iron water taps stand among the graves.",
  hook='A village cemetery where the architect of the Woolworth Building left an empty little temple.',
  accn='An active public cemetery owned by the Lakeview Cemetery Association (National Register form), on the south side of West Genesee Street, just west of Kane Avenue, with an entrance from West Avenue near the chapel. Visiting hours not checked; be respectful of burials in progress.',
  links=[NR('100000755','Lakeview Cemetery'), ['National Register nomination form: Lakeview Cemetery','https://npgallery.nps.gov/GetAsset/c6437039-82a1-46c3-ade3-befeb25482df']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Cass Gilbert; Carl Haug & Sons; John D. Barrow', archw='National Register form: Loney Mausoleum (1900) by Cass Gilbert; Burrows Memorial Chapel (1926) by Carl Haug & Sons; Soldiers and Sailors Monument (1895) by John D. Barrow'),

N('camillus-cutlery-headquarters-camillus','Camillus Cutlery Company Headquarters (Camillus Mills)','Camillus','cny','industry','standing',43.03955,-76.30892,'exact','view','drive','','1925–2007',
  "Adolph Kastor, a New York City knife importer, bought a penknife factory in Camillus in 1902 and brought skilled knife makers from Solingen in Germany to work it; in 1904 federal officers arrested nine of them for supposed immigration violations, and the company fought to keep them. Camillus Cutlery made pocket knives for the Navy and, from 1947, the Boy Scouts, and ran the village as a company town. This two-story daylight factory, designed by the Syracuse concrete engineers Thompson & Binger, was built in 1925 when the headquarters moved up from New York City, and was enlarged in 1940 and 1973. The company went bankrupt and shut in 2007, and the main factory across the old canal feeder burned in February 2013, leaving this building as the last of the works.",
  look="A reinforced-concrete frame with brick spandrel walls, bands of concrete lintels and sills and wide multi-light factory windows; the 1925 front had \"CAMILLUS CUTLERY CO.\" on its corners. The drive beside it is the filled-in Erie Canal feeder, and patches on the east wall mark where the bridge to the burned factory joined. Rebuilt in 2017 as 29 apartments and offices; the Register form describes a lobby display of Camillus knives and the old mushroom-capped concrete columns inside.",
  hook="The last building of a knife company that brought Solingen's blade makers to an Erie Canal village.",
  accn='Apartments and offices (Camillus Mills) at 54 West Genesee Street, Camillus; look from the street. Interior not checked beyond the Register form.',
  links=[NR('100002836','Camillus Cutlery Company Headquarters'), ['National Register nomination form: Camillus Cutlery Company Headquarters','https://npgallery.nps.gov/GetAsset/a6c5099e-b1bf-49b1-98ac-f10692e208e5']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Thompson & Binger', archw='National Register record and form: designed by Thompson & Binger (1917-1928), civil engineers of Syracuse and New York City'),

N('wilcox-octagon-house-camillus','Wilcox Octagon House','Camillus','cny','landmark','standing',43.04122,-76.27835,'site','open','drive','','1856',
  "Isaiah Wilcox, who came to Camillus from Connecticut in the 1840s, built this eight-sided farmhouse in 1856, in the shape the phrenologist Orson Fowler urged in his book on the octagon mode of building. The Wilcox family kept the 40-acre farm until Mary Wilcox died in 1899, and the Fox family until 1965; it was cut into two apartments in 1933 to 1935. The Town of Camillus bought it in 1967, and it has since been restored as a house museum. The Orchard Village houses now cover most of the old farm.",
  look="Rooms on three floors furnished to show how the Wilcoxes lived, an 1856 kitchen and a second-floor gallery; a central spiral staircase with eight-sided railings climbs 62 steps to the cupola. The Camillus history site says the building materials were taken from the farm itself.",
  hook='An eight-sided farmhouse with 62 steps to the cupola.',
  accn="Owned by the Town of Camillus, which keeps up the outside; the Wilcox Octagon House association runs the inside (CNY 55 Plus, May 2025). 5420 West Genesee Street. CNY 55 Plus says it opens for tours on Sundays from April to October, and the Camillus history site gives Sundays 1 to 5 p.m.; the house's own site showed only a 2019 event when read.",
  links=[W('Wilcox Octagon House'), NR('83001756','Wilcox Octagon House'), ['CNY 55 Plus: The Wilcox Octagon House (2025)','https://cny55.com/the-wilcox-octagon-house-an-historical-gem-in-camillus/'], ['Camillus history: Octagon House','https://www.camillushistory.org/landmarks/octagon-house']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('martisco-station-marcellus','Martisco Station','Martisco','cny','rail','standing',43.01722,-76.33583,'site','open','drive','stations','1870',
  "The Auburn and Syracuse Railroad, chartered in 1834, was for a time part of the main line between Albany and Buffalo, until the direct Syracuse to Rochester line opened in 1853 and the New York Central made this the secondary Auburn Road. The line bypassed Marcellus, so its station was built about two miles north, and this two-story brick station of 1870 replaced an earlier wooden one. Passenger service ended in 1958. The Central New York Chapter of the National Railway Historical Society leased it from the New York Central in 1965, bought it the next year and restored it as a museum.",
  look="An Italianate brick station whose roof overhang, held on decorative brackets, is unusually long. A Pennsylvania Railroad dining car beside it is part of the listing. Railroad exhibits inside on open days.",
  hook='A country station built two miles from the village it served.',
  accn="Owned and run by the Central New York Chapter, National Railway Historical Society, at the end of Martisco Road (5085 Martisco Road, Marcellus). Hours from the chapter's page.",
  links=[W('Martisco station'), NR('07000292','Martisco Station'), ['Central New York Chapter NRHS: Martisco Station','https://cnynrhs.org/web/museums/martisco/'], ['Camillus history: Martisco Station','https://www.camillushistory.org/landmarks/martisco-station']],
  conf=None, th=None, thn=None, brick='?', hours='Memorial Day to Columbus Day: Sundays noon to 3 p.m.'),

N('drovers-tavern-oran','Drover\'s Tavern (Travelers\' and Drovers\' Tavern)','Oran','cny','hotel','standing',42.9677,-75.91596,'site','view','drive','hotels','1820s',
  "A Federal-style brick tavern on the road through Pompey Hollow, where drovers driving livestock east to market could stop for the night. Wikipedia, citing the Historic American Buildings Survey, says Elisha Stanley built it in 1825; a roadside marker and a 2015 sale notice say 1820, and the Register record lists 1803, 1820 and 1850 as its significant years. The marker calls it the last remaining tavern for drovers. It later became a farmhouse; Melville Clark, maker of the Clark Irish harp, lived here (6sqft, 2015).",
  look="A brick main house with a stable end; Wikipedia says an original sign there reads \"ENTERTAINMENT FOR TRAVELERS AND DROVERS\". The marker says it was built of materials taken from the premises and that drawings of the main house are kept by the Library of Congress. A three-level carriage house and an old barn stand on the 114-acre property. A private home: interior not checked.",
  hook='The last tavern left for the drovers who walked cattle across New York.',
  accn='A private home at 4065 Pompey Hollow Road; look from the road only. The Oran Memorial Park Association\'s marker stands on NY 92 (Cazenovia Road) near East Pompey Hollow Road.',
  links=[W("Drover's Tavern"), NR('03000265',"Drover's Tavern"), ['Historical Marker Database: Drovers Tavern, 1820','https://www.hmdb.org/m.asp?m=143879'], ['6sqft: Drovers Tavern seeks a new owner (2015)','https://www.6sqft.com/drovers-tavern-an-upstate-property-with-many-past-lives-seeks-a-new-owner/']],
  conf='mixed', th=None, thn=None, brick='?', hours='', builder='Elisha Stanley', archw='Wikipedia, citing the Historic American Buildings Survey: built in 1825 by Elisha Stanley'),

N('stone-arabia-school-cicero','Stone Arabia School','Cicero','cny','civic','standing',43.17787,-76.0755,'site','open','drive','','1854–1951',
  "A one-room district school built in 1854 for grades one to eight; the upper grades later went to North Syracuse, and it closed in 1951 when the district was centralized. The Register calls it an outstanding example of a modest mid-nineteenth-century Greek Revival one-room schoolhouse. The Cicero Historical Society runs it as a museum.",
  look="The small Greek Revival schoolhouse, and beside it a log house: the second story of a tavern believed built between 1790 and 1810, found when the tavern on Lake Shore Road was torn down, taken apart in 1986 and put back up here by the society in 1989.",
  hook='A one-room school and the log upper floor of a tavern, rebuilt beside it.',
  accn="Cicero Historical Society complex at 6453 State Route 31, just east of South Bay Road. Hours from the society's page, which gives two different times; it also opens by appointment.",
  links=[W('Stone Arabia School'), NR('07000289','Stone Arabia School'), ['Cicero Historical Society: Facilities','https://www.ciceronyhistorical.org/facilities']],
  conf=None, th=None, thn=None, brick='?', hours='April to December: second Sunday of the month (third Sunday in May); the society gives both 11 a.m. to 4 p.m. and noon to 3 p.m.'),

N('saint-marks-church-jamesville','Saint Mark\'s Church (Jamesville Community Museum)','Jamesville','cny','worship','standing',42.99148,-76.0718,'site','open','drive','','1878',
  "A Gothic Revival church built in 1878 in the middle of the hamlet of Jamesville, at the corner of the East Seneca Turnpike, the first highway in the region, and Apulia Road. It no longer serves as a church and has become the Jamesville Community Museum, a volunteer-run museum.",
  look="The 1878 Gothic Revival church at a prominent corner; the Eagle News reported a new accessible entrance walk and a freshly painted exterior. Interior not checked.",
  hook='',
  accn="Jamesville Community Museum, 6492 East Seneca Turnpike. The Eagle News gave its hours as Sundays 1 to 4 p.m. from May through December and 2 to 4 p.m. in March and April, holidays excepted, and by appointment; no page of the museum's own was read.",
  links=[W("Saint Mark's Church (Jamesville, New York)"), NR('97000114',"Saint Mark's Church"), ['Eagle News: Jamesville Community Museum','https://eaglenewsonline.com/?p=150213']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('delphi-baptist-church-delphi-falls','Delphi Baptist Church (Delphi Falls United Church)','Delphi Falls','cny','worship','standing',42.87741,-75.91301,'site','open','drive','','1815',
  "Built in 1815, the Delphi Baptist Church is, in the words of its Register listing, the only nearly original church surviving in Onondaga County from the Federal period. It still holds services as the Delphi Falls United Church.",
  look="A large, old and well-lit meeting house with twenty-over-twenty sash windows, twenty panes in each sash. Stone steps with an iron railing lead over the wall into the cemetery beside it. Interior not checked.",
  hook='A Federal meeting house with windows of forty panes each.',
  accn='A working church at 2190 Oran Delphi Road; service time from the church\'s own page.',
  links=[W('Delphi Baptist Church'), NR('79001610','Delphi Baptist Church'), ['Delphi Falls United Church','https://www.delphiunitedchurch.org/?p=16706']],
  conf=None, th=None, thn=None, brick='?', hours='Sundays: worship 9 a.m.'),

N('delphi-village-school-delphi-falls','Delphi Village School (Delphi Falls Schoolhouse)','Delphi Falls','cny','civic','standing',42.8764,-75.9148,'site','view','drive','','1854–1960',
  "A one-room school built between 1854 and 1860 in the hamlet of Delphi Falls. It closed in 1960 and was made into a house.",
  look="A one-and-a-half-story frame building on a T plan in a plain Greek Revival manner, with a woodshed behind and an Italianate belfry over the entrance vestibule. A historic marker stands in front. A private home: look from the road.",
  hook='',
  accn='A private home on East Road at Delphi Falls, a short walk from the Delphi Baptist Church; look from the road only.',
  links=[W('Delphi Village School'), NR('86001152','Delphi Village School')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('mycenae-schoolhouse-manlius','Mycenae Schoolhouse','Mycenae','cny','civic','standing',43.04667,-75.93361,'site','view','drive','','1850–1936',
  "A one-room school built in 1850 in the hamlet of Mycenae in the town of Manlius, used as a school until 1936. It later became an antiques shop, and Wikipedia reported it vacant and for sale or rent in late 2009.",
  look="A one-story Greek Revival schoolhouse of locally quarried limestone with a low gabled roof and a small belfry, standing out on Route 5. Present use not checked.",
  hook='A stone schoolhouse with a Greek town\'s name.',
  accn='On NY 5 at Mycenae; look from the road. Owner and present use not checked.',
  links=[W('Mycenae Schoolhouse'), NR('83001754','Mycenae Schoolhouse')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('borodino-hall-spafford','Borodino Hall (Borodino Community Center)','Borodino','cny','civic','standing',42.85861,-76.33889,'area','view','drive','','1835',
  "The First Religious Society of Borodino built this as its church in 1835 and used it until 1868, when it was sold and given a stage; the Borodino Dramatic Society put on \"Uncle Tom's Cabin\" here in 1871. It was later the Spafford Town Hall until 1912, then the meeting hall of Grange No. 1272, which bought it in 1919. The Spafford Area Historical Society bought it in 1997 and has been repairing it since 2013.",
  look="A two-story Federal-style building of heavy timber frame with a gabled roof on a high stone basement. The historical society has repaired the foundation and given it a new metal roof, windows and siding, and in 2024 an oak plank floor upstairs. A historic marker stands at the hall.",
  hook='A church that became a theater, a town hall and a Grange in turn.',
  accn='Owned by the Spafford Area Historical Society, 1861 East Lake Road, Borodino; rented for gatherings, so look from the road unless an event is on.',
  links=[W('Borodino Hall'), NR('06000647','Borodino Hall')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('borodino-district-school-8-spafford','Borodino District School No. 8','Borodino','cny','civic','standing',42.86106,-76.33752,'site','view','drive','','1850s–1956',
  "A one-room school, once numbered District No. 11, probably built between 1853, when the lot was sold to the school trustees, and 1859, when it first appears on a map of Borodino. It closed in 1956, probably because it lacked the running water and proper toilets the law then required.",
  look="A clapboard Italianate schoolhouse under a square cupola with a gabled roof. Inside is a single room with a twelve-foot ceiling, beaded-board walls and ceiling and two chalkboards still in place. Wikipedia says it is used as a seasonal store, the Borodino Market.",
  hook='',
  accn='1845 Rose Hill Road, Borodino; Wikipedia says it operates as a seasonal store. Look from the road; store hours not checked.',
  links=[W('Borodino District School No. 8'), NR('06001206','Borodino District School #8')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('whig-hill-plainville','Whig Hill','Plainville','cny','landmark','standing',43.15917,-76.43361,'area','view','drive','','1833',
  "A Greek Revival brick farmhouse built in 1833 east of Plainville. It was listed in 1975 with its dependencies: two barn groups, a tenant house and other outbuildings. Wikipedia says the barn group north of Genesee Street was gone by 2009, while the south barn remains.",
  look="A two-and-a-half-story, five-bay brick house with a nearly flat roof, at the corner of West Genesee and Gates roads; the Historic American Buildings Survey photographed it as Whig Hall. A private farm: look from the road.",
  hook='',
  accn='Private property at West Genesee Road (Route 370) and Gates Road; look from the road only.',
  links=[W('Whig Hill'), NR('75001217','Whig Hill and Dependencies')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('kelsey-davey-farm-skaneateles','Kelsey-Davey Farm','Marcellus','cny','landmark','standing',42.98101,-76.37927,'site','view','drive','','1810',
  "A farm on the Old Seneca Turnpike just west of the village of Marcellus, dating from 1810, with a Federal farmhouse. Wikipedia said in 2012 that it was still owned by the Davey family and fully restored.",
  look="The farmhouse stands close to the road. The barns are gone, but the stone first floor of the big horse barn survives as a ruin due west of the house, built into the hillside so that the side facing the road is mostly underground; a three-seat outhouse stands behind the house (Wikipedia, 2012).",
  hook='',
  accn='A private farm at 1861 Old Seneca Turnpike; look from the road only.',
  links=[W('Kelsey–Davey Farm'), NR('80004277','Kelsey-Davey Farm')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('oran-district-22-schoolhouse-pompey','Oran District No. 22 Schoolhouse','Oran','cny','civic','standing',42.97861,-75.935,'site','view','drive','','1830s–1951',
  "Built in the 1830s as a store and post office for the hamlet of Oran, this building was made into a school some time before the 1860s and taught children until 1951. It is now a community center.",
  look="A one-story frame building on a stone foundation, 25 by 41 feet. The Oran Community Church of 1851, also on the Register, stands at the same crossroads.",
  hook='',
  accn='At NY 92 (Cazenovia Road) and Delphi Road, Oran; a community center, so look from the road unless it is open for an event.',
  links=[W('Oran District No. 22 Schoolhouse'), NR('98001002','Oran District No. 22 Schoolhouse'), W('Oran Community Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('pompey-centre-schoolhouse','Pompey Centre District No. 10 Schoolhouse','Pompey Center','cny','civic','standing',42.92361,-75.94944,'site','view','drive','','1857–1943',
  "A one-room school built in 1857 at Pompey Center and used until 1943. Wikipedia notes that another Pompey schoolhouse, of 1840, burned in January 2010.",
  look="A one-story frame schoolhouse on a stone foundation, 24 by 32 feet, with a small belfry on the roof. Present use not checked.",
  hook='',
  accn='8354 US 20, Pompey Center; look from the road.',
  links=[W('Pompey Centre District No. 10 Schoolhouse'), NR('98001007','Pompey Centre District No. 10 Schoolhouse')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('shepard-settlement-cemetery','Shepard Settlement Cemetery','Shepard Settlement','cny','burial','standing',42.9951,-76.39481,'site','view','drive','cemeteries','about 1823',
  "A country burial ground begun about 1823 at Shepard Settlement, still in use, with about 500 burials. It holds the graves of at least 30 veterans of every war from the Revolution to the Second World War.",
  look="Gravestones that show the ordinary funerary art of the mid-1800s.",
  hook='',
  accn='At Stump and Foster roads, Shepard Settlement; an active cemetery, seen from Stump Road. Who owns and keeps it, and whether visitors may walk in, not checked.',
  links=[W('Shepard Settlement Cemetery'), NR('10000938','Shepard Settlement Cemetery')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'lakeview-cemetery-skaneateles':'OpenStreetMap cemetery area for Lakeview Cemetery (tools/nom.py); the aerial shows rows of graves and the looping drives round the pin.',
 'camillus-cutlery-headquarters-camillus':'Moved 63 m from the Wikipedia list point (in West Genesee Street) onto the large flat-roofed L-shaped building on the north side of the street, on the west side of the filled feeder drive and Nine Mile Creek, as the Register form places it.',
 'wilcox-octagon-house-camillus':'The Wikipedia coordinate for 5420 West Genesee Street; the leaf-off aerial shows the pin on a small many-sided building with a cupola in a lawn north of the road.',
 'martisco-station-marcellus':'The Wikipedia (Register) coordinate at the end of Martisco Road; the aerial shows it on a building beside the railroad track.',
 'drovers-tavern-oran':'The Wikipedia coordinate for 4065 Pompey Hollow Road; on the aerial it is on a large house west of the highway with outbuildings round it.',
 'stone-arabia-school-cicero':'Moved 45 m from the Wikipedia point (on NY 31) onto the small building on the north side of the road, an OpenStreetMap building; the society complex is there, but which building is the school was not told apart on the aerial.',
 'saint-marks-church-jamesville':'OpenStreetMap museum point for the Jamesville Community Museum, 6492 East Seneca Turnpike (tools/nom.py); the Wikipedia point fell in trees about 60 m south-west, and the aerial shows a cross-shaped roof at the corner.',
 'delphi-baptist-church-delphi-falls':'OpenStreetMap place-of-worship point for Delphi Falls United Church, 2190 Oran Delphi Road (tools/nom.py).',
 'delphi-village-school-delphi-falls':'The Wikipedia coordinate on East Road; within 10 m of a small OpenStreetMap building among the hamlet houses.',
 'mycenae-schoolhouse-manlius':'The Wikipedia coordinate on NY 5 at Mycenae; on the aerial it is beside a small building on the south side of the highway.',
 'borodino-hall-spafford':'The Wikipedia coordinate for 1861 East Lake Road; on the aerial it falls on open grass with buildings round the crossroads, and the hall was not told apart, so the precision is area.',
 'borodino-district-school-8-spafford':'The Wikipedia coordinate for 1845 Rose Hill Road; on the aerial it is on a small building east of the road.',
 'whig-hill-plainville':'The Wikipedia coordinate (West Genesee and Gates roads); on the aerial it falls in a field beside the road with houses and barns 90 to 200 m off, and the 1833 house was not told apart, so the precision is area.',
 'kelsey-davey-farm-skaneateles':'The Wikipedia coordinate for 1861 Old Seneca Turnpike; on the aerial it is on a house with a reddish roof close to the north side of the road.',
 'oran-district-22-schoolhouse-pompey':'The Wikipedia coordinate at NY 92 and Delphi Road; it falls on a lawn among the crossroads buildings, within about 30 m of several small OpenStreetMap buildings and 56 m from the mapped Oran Community Church; the schoolhouse itself was not told apart.',
 'pompey-centre-schoolhouse':'The Wikipedia coordinate for 8354 US 20; on the aerial it is on a small building north of the highway.',
 'shepard-settlement-cemetery':'OpenStreetMap cemetery area for Shepard Settlement Cemetery (tools/nom.py); the aerial shows the walled rectangle of gravestones north of the road with a tree line round it.',
}
