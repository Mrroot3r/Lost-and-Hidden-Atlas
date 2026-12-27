# December 3, 2026: a scatter across northern and central Mississippi (batch ms_qdrb), claimed with
# tools/choose.py --thinnest when Mississippi had 113 places. Ten places in six counties: Lee (Tupelo), Tate
# (Senatobia), Yazoo (Yazoo City), Monroe (Aberdeen, Athens), Noxubee (Macon) and Attala (Kosciusko).
# Sources opened in this session: the National Register records and nomination forms (Park Service), Wikipedia,
# the Tate County government's courthouse page, Clio's entry for the Ricks library, WCBI television reports on the
# Athens jail, and a web search for each building's present state. Where no page of the owner's gave hours, hours
# are '?'.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
BATCH={'key':'ms_qdrb','label':'Mississippi: Tupelo, Senatobia, Yazoo City, Aberdeen, Macon and Kosciusko','added':'2026-12-03 18:30'}

PLACES=[
N('lee-county-courthouse-tupelo','Lee County Courthouse','Tupelo','ms','civic','standing',34.25871,-88.70487,'exact','open','drive','','1904',
'The county courthouse of Lee County, built in 1904 to designs of Patrick Henry Weathers in the Classical Revival style, '
'on a small rise in the middle of Tupelo\'s town square. The National Register nomination calls it the only notable Classical '
'Revival building left in Tupelo and the main architectural landmark of the county. It was renovated in 1966 and 1977 '
'and keeps its original outline.',
look='A two-story stone-faced block of coursed ashlar with pedimented porticoes on the north and south fronts (two Ionic columns '
'between piers) and an octagonal cupola with paired Doric columns, four clock faces and a copper dome. On the square stand an '
'angel on a tall base, set up by the Women\'s Christian Temperance Union to mark statewide prohibition in 1908, and a '
'veterans\' memorial. Inside, the original staircase leads to the courtrooms (nomination, 1992). Interior not otherwise checked.',
accn='County government building on Court Square, open to the public on county business; no page giving its hours was read, so hours are not checked. '
'Street parking round the square.',
links=[NR('92000161'),L('Nomination form (Park Service, 1992)','https://npgallery.nps.gov/GetAsset/85b305db-e9f9-4293-8a8e-d22561aea843')],
arch='Patrick Henry Weathers',archw='National Register record for the courthouse lists Patrick Henry Weathers as the architect.',
brick='no',bcol='none',hours='?'),

N('fish-hatchery-superintendent-house-tupelo','Old Superintendent\'s House, Tupelo Fish Hatchery','Tupelo','ms','landmark','standing',34.24861,-88.70196,'site','view','drive','','1904',
'A Queen Anne house of 1904 built for the first superintendent of the federal fish hatchery at Tupelo, which the nomination calls '
'the oldest of its kind in the United States. The hatchery came to Tupelo after Congressman John M. Allen, known as "Private John", '
'argued for it in the House in 1901. The place later became the privately held John M. Allen Fish Hatchery.',
look='A two-story wooden house with a brick foundation, intersecting gables, an octagonal corner turret under a finial, jigsawn scrollwork '
'in the front gable and a veranda carried on six Doric columns on the west and south sides. Two brick chimneys rise from the roof, '
'one with four chimney pots and corbelled brickwork. Seen from the street; interior not checked.',
accn='111 Elizabeth Street. Described in the nomination (1992) as part of a private hatchery site; whether the house can be visited was not checked. Look from the public street only.',
links=[NR('92000837'),L('Nomination form (Park Service, 1992)','https://npgallery.nps.gov/GetAsset/51eca7b1-8684-45d7-90c8-e485ca783db8')],
arch='A. E. Hindsman',archw='National Register record for the house lists A. E. Hindsman as architect.',
brick='some',bcol='red',hours=''),

N('tate-county-courthouse-senatobia','Tate County Courthouse (Tate County Heritage Museum)','Senatobia','ms','civic','standing',34.61679,-89.96589,'exact','open','drive','','1875–1876',
'A Romanesque courthouse designed by James B. Cook in 1873 and built in 1875 and 1876 by J. H. Cocke. It is a Mississippi Landmark (1984) '
'and was listed on the National Register in 1994. The county calls it the oldest working courthouse in Mississippi; it also holds the '
'Tate County Heritage Museum, whose displays include the story of how the town of Coldwater was moved to make room for Arkabutla Lake. '
'An annex was added in 1999.',
look='A Romanesque Revival courthouse on the square in Senatobia, in use as courthouse and museum together. The Park Service form for it is a '
'poor scan, so the walls and fittings were not checked; the museum displays and the courtroom are the things to ask about.',
accn='201 South Ward Street, county property. The county says the courthouse is open Monday to Friday 8 a.m. to 5 p.m. and that access to some displays and the courtroom may be limited at times. Street parking.',
links=[NR('94000200'),W('Tate County Courthouse'),L('Tate County: courthouse history on display','https://tatecountyms.gov/tate-county-courthouse-history-on-display/')],
arch='James B. Cook',builder='J. H. Cocke',archw='Wikipedia and the Park Service record name James B. Cook as the architect and J. H. Cocke as the builder.',
brick='?',hours='Monday to Friday 8 a.m. to 5 p.m. (county offices; some displays and the courtroom may be closed at times)'),

N('ricks-memorial-library-yazoo-city','B. S. Ricks Memorial Library','Yazoo City','ms','civic','standing',32.84929,-90.41213,'exact','open','drive','','1900–1902',
'A Beaux-Arts library built in 1900 and 1901 with money from Fannie Ricks, named for her late husband, General B. S. Ricks, '
'and dedicated on January 1, 1902. It stands for a library association founded in 1838 as a membership library, and the '
'building is still a library.',
look='A classical library building with the Ricks name; its architect, Alfred Zucker, is named in the Park Service record. The nomination photographs are '
'all that was read of its fabric, so what survives inside was not checked. It is also a literary landmark linked with the writer Willie Morris, who grew up in Yazoo City (American Library Association).',
accn='310 North Main Street, run by the Yazoo Library Association. A 2017 entry on Clio gives Monday to Friday 8 to 5 and Saturday 8:30 to noon, but the library\'s own page was not read, so hours are not checked. Street parking.',
links=[NR('75001062'),W('Ricks Memorial Library'),L('Clio: B. S. Ricks Memorial Library','https://www.theclio.com/entry/45313')],
arch='Alfred Zucker',archw='National Register record for the library lists Alfred Zucker as the architect.',
brick='?',hours='?'),

N('afro-american-sons-daughters-hospital-yazoo-city','Afro-American Sons and Daughters Hospital','Yazoo City','ms','inst','traces',32.85634,-90.40105,'site','view','drive','','1928',
'A hospital built in 1928 by the Afro-American Sons and Daughters, a Black fraternal society founded in 1924 by Thomas J. Huddleston Sr. '
'that had some 35,000 members by the 1930s. It gave members low-cost care, including surgery, and ran a nurses\' training programme. '
'The nomination says it was enlarged in 1935 and worked as a hospital until 1972; Wikipedia says the society ceased running it in 1966. Both are given as the sources have them.',
look='A one-story brick-veneered building with a hipped roof, built on a U-shaped plan round a courtyard that opens north toward 8th Street, '
'and made E-shaped by the east wing of 1935. A small house that served as the nurses\' residence stood beside it. A 2012 Mississippi Preservation post called it long abandoned and overgrown with vines; the recent aerial shows what looks like a cleared lot with foundation lines at the pin, so the building may now be gone. Not confirmed.',
accn='Corner of 8th Street and Webster Avenue. Ownership and whether anyone may enter were not checked: treat it as look-from-the-street only.',
conf='mixed',
links=[NR('05001558'),L('Mississippi Preservation: Abandoned Mississippi, 2012','https://misspreservation.com/2012/07/19/abandoned-mississippi-afro-american-sons-and-daughters-hospital/'),W('Afro-American Sons and Daughters Hospital'),L('Nomination form (Park Service, 2006)','https://npgallery.nps.gov/GetAsset/33daa81a-6295-4ee1-9d49-e7068dc50fcb')],
brick='?'),

N('mobile-ohio-depot-aberdeen','Mobile and Ohio Railroad Depot','Aberdeen','ms','rail','standing',33.8261,-88.55145,'exact','view','drive','stations','1869',
'The Park Service calls this the oldest known surviving train depot in Mississippi. The first Mobile and Ohio trains reached Aberdeen on '
'October 14, 1869 and the nomination thinks the depot was built then, on land the New Orleans, Jackson and Great Northern Railroad had bought in 1853. '
'The branch was given up about 1940, yet the depot was still there in 1994 (msrailroads.com).',
look='A vernacular Italianate building with a gable roof, a three-flue chimney, clapboard and, on the upper storey of the main block, vertical beaded boards, '
'with Stick-style brackets and an engaged truss in the gable. The ground floor was once split into separate waiting rooms for Black and white passengers and the '
'clerk\'s space; later users, a farm-implement dealer among them, took out the partitions. Its present condition and use were not checked.',
accn='612 West Commerce Street, at the corner of Matubba Street, owned by the City of Aberdeen at the time of the 1983 nomination. Whether it is open was not checked: look from the street.',
links=[NR('83003966'),L('Nomination form (Park Service, 1983)','https://npgallery.nps.gov/GetAsset/15da7deb-a658-464e-9a80-5bffe7804b2a'),L('Mid-South Rails: Aberdeen','https://www.msrailroads.com/Towns/Aberdeen.htm')],
brick='no',bcol='none'),

N('athens-jail-monroe-county','Athens Jail (old Monroe County Jail)','Athens','ms','civic','standing',33.87156,-88.44248,'exact','view','drive','','1845',
'The county jail of the old seat of Monroe County, finished in October 1845 for $4,690 by the contractor Joshua Toomer. Athens was the county seat '
'from 1830 until 1857, when Aberdeen took over; the jail stayed in use until 1872 and was then sold and made into a house. The nomination calls it the oldest '
'public building left in the county and the only structure that shows the town was ever the seat.',
look='A two-story masonry building with walls 32 inches thick, standing in a fenced pasture. Its upper storey was rebuilt in wood covered with pressed tin '
'stamped in a brick pattern in the early 1900s, the porches are later, and the iron fittings were sold. Inside, two rooms of 12 by 20 feet flank an 8-foot hall, with a '
'wood mantel and graining that imitates oak. A local television report says the Monroe County Historical Society now owns it and is working to restore it.',
accn='Off Mississippi Highway 8 on private pasture land, owned by the Monroe County Historical Society (WCBI). No visiting hours were found: look from the road and ask the society first.',
links=[NR('78001624'),L('Nomination form (Park Service, 1978)','https://npgallery.nps.gov/GetAsset/051fa5cf-d0d3-4cb4-96e0-d9b6d0426be4'),L('WCBI: locals seek to preserve oldest Monroe County structure','https://wcbi.com/?p=25966')],
builder='Joshua Toomer',archw='The 1978 nomination form says Joshua Toomer was the low bidder and built it.',
conf='mixed',brick='?'),

N('old-noxubee-county-jail-1870-macon','Old Noxubee County Jail of 1870','Macon','ms','civic','standing',33.1058,-88.5597,'site','view','drive','','1870',
'A two-story brick jail of 1870 with walls 24 inches thick, put up by John D. Barr. It was lined with iron in 1874 and gave way to a newer jail in 1906, '
'after which it was a county storehouse. It was altered again in 1960 and then held the county welfare office and the Chamber of Commerce.',
look='The nomination (1991) says the 1870 form, a brick block 44 by 30 feet with a gable roof and a central passage between two chambers, survives only in outline: '
'the inside was gutted in 1960, the window bars removed and a porch added. Its use today is uncertain (one marker site says a church owns it), so look from the street. '
'A second, 1906 jail nearby is a different building.',
accn='503 South Washington Street, east of the Noxubee County Courthouse. Present owner and use not confirmed; do not go in.',
links=[NR('90002102'),L('Nomination form (Park Service, 1991)','https://npgallery.nps.gov/GetAsset/7af830b6-e186-4861-b013-7a6649952f3d')],
arch='John D. Barr',archw='National Register record for the 1870 jail lists John D. Barr as architect.',
conf='mixed',brick='yes',bcol='red'),

N('old-salem-school-noxubee','Old Salem School','Macon','ms','civic','standing',33.09507,-88.61412,'exact','view','drive','','1914',
'A consolidated country school of 1914, which the nomination calls the largest and most sophisticated county school building left in Noxubee County. '
'It came out of the school consolidation Mississippi began by law in 1910. It closed in 1939 (a local history blog) and a historical society is now restoring it, according to local news.',
look='A brick building 52 by 42 feet in common bond with one-foot walls and a hipped roof, five bays by four. The bricks are a mixture of bluish-gray and dark red below the '
'first-floor window heads and brownish-red above. Inside are a central stair hall, pressed-metal ceilings and cornices, beaded-board wainscot and an upstairs room with a stage '
'across its full depth, behind an operable counterweighted panel in the wall. The teacher\'s house to the west is much altered.',
accn='On Mississippi Highway 14 west of Macon (sources give 3.4 to about 5 miles); the Park Service record puts it 3.4 miles west. Local historical society project: no open hours found. Look from the highway shoulder only.',
links=[NR('89002323'),L('Nomination form (Park Service, 1990)','https://npgallery.nps.gov/GetAsset/077c3727-d0a2-4095-b945-4c11ddc2c05a'),L('SAH Archipedia: Old Salem School','https://sah-archipedia.org/node/86672')],
conf='mixed',brick='some',bcol='mixed'),

N('old-first-presbyterian-church-kosciusko','Old First Presbyterian Church','Kosciusko','ms','worship','standing',33.05892,-89.58756,'exact','view','drive','','1899–1900',
'A red-brick Romanesque Revival church built in 1899 and 1900 (cornerstone laid November 29, 1899) at the busiest crossing in downtown Kosciusko, '
'with an educational annex added in 1927 and 1928. Its congregation was founded in 1844. The nomination calls it a locally significant example of the auditorium-plan Romanesque church.',
look='Two towers with crenelation, intricate brickwork and pyramidal spires, and two large gabled bays holding round-arched stained-glass windows (covered with plexiglass for protection when it was listed). '
'Inside, a lofty vaulted sanctuary with an exposed wooden roof structure, a sloping floor with curved wooden pews and a pipe organ. The roof was in poor repair at listing in 1992; '
'its use and condition now were not checked.',
accn='Corner of Huntington and Washington Streets, opposite the post office. No page giving services or opening times was read: look from the street.',
links=[NR('92000846'),W('Old First Presbyterian Church (Kosciusko, Mississippi)'),L('Nomination form (Park Service, 1992)','https://npgallery.nps.gov/GetAsset/db54dc61-bf0e-4784-8f8e-1566aaf08d18')],
brick='yes',bcol='red'),

]

PIN_NOTES={
'lee-county-courthouse-tupelo':'The Park Service point lies on the courthouse square.',
'fish-hatchery-superintendent-house-tupelo':'The Park Service point at 111 Elizabeth Street.',
'tate-county-courthouse-senatobia':'The Park Service and Wikipedia points agree on the courthouse square.',
'ricks-memorial-library-yazoo-city':'State inventory position, on the library seen on a July 2025 aerial; the earlier pin was on the church across the street.',
'afro-american-sons-daughters-hospital-yazoo-city':'The Park Service point at 8th Street and Webster Avenue.',
'mobile-ohio-depot-aberdeen':'The Park Service point at Commerce and Matubba Streets.',
'athens-jail-monroe-county':'The Park Service point; the jail stands alone in a pasture.',
'old-noxubee-county-jail-1870-macon':'The Register point lay in woods south of town; the pin is moved to the block at 503 South Washington Street, east of the courthouse, and marks that block.',
'old-salem-school-noxubee':'The Park Service point on Mississippi Highway 14.',
'old-first-presbyterian-church-kosciusko':'The Park Service point at Huntington and Washington Streets.',
}
