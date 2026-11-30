# November 30, 2026: a fifth Mississippi scatter (batch ms_hjzp), claimed with tools/choose.py --thinnest.
# Ground: National Register listings the Atlas lacked in Warren (Vicksburg), Montgomery (Winona) and Madison counties.
# Sources opened: Park Service Register records and forms (form.py), Wikipedia as raw text, the operators' pages for
# Cedar Grove and Duff Green Mansion, the parish page of the Chapel of the Cross as a search result quotes it.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'ms_hjzp','label':'Mississippi: Vicksburg, Winona and Madison County','added':'2026-11-30 20:39'}

PLACES=[
N('cedar-grove-vicksburg','Cedar Grove (Klein house)','Vicksburg','ms','landmark','standing',32.33968,-90.88602,'exact','open','drive','','1840–1858',
'A brick Greek Revival mansion on a terrace over the Mississippi, begun about 1840 by John Alexander Klein, a jeweler who made his money in sawmills and lumber. The Register form says it was probably finished by November 1842; the house\'s own page gives 1840. Klein added a south wing and, six years later, a north wing in the 1850s, and loved to build. '
'Federal gunboats shelled the town in the 1863 siege and the house was only lightly damaged. It is now an inn that also gives tours.',
look='The house\'s own page says cannon-fire holes can be seen and a cannonball is still lodged in the wall of the grand parlor. The Register form lists the original brick and iron fences, greenhouses in partial ruin on the south lawn, and an informal garden with terra-cotta urns and figures and an octagonal cast-iron gazebo, called the finest of its kind known in Mississippi. The form also notes a plaster-moulded arch between two rooms. Interior beyond that not checked.',
accn='A private inn at 2200 Oak Street, with tours. The page gives no tour days or times and says to ask (601-636-1000). Street parking not checked. Hours not checked.',
links=[L('Cedar Grove Mansion Inn','https://www.cedargrovemansion.com/'),L('National Register record 76001107','https://npgallery.nps.gov/AssetDetail/NRIS/76001107')],
conf='mixed',brick='?',hours='?'),

N('anchuca-vicksburg','Anchuca (Victor Wilson House)','Vicksburg','ms','landmark','standing',32.35440,-90.87721,'exact','open','drive','','1830–1847',
'A Greek Revival house built in 1830 in the Federal style by J. W. Mauldin, a local politician. The merchant Victor Wilson bought it in 1840 and added the two-story front portico in 1847. It stood through the 1863 siege and was used as a hospital afterwards. '
'Joseph Emory Davis, the elder brother of Jefferson Davis, lived here from 1868 until he died in 1870. The Register record gives 1835 and 1855 as its significant years, so the dates differ by source.',
look='The two-story portico and the front balcony, from which Jefferson Davis is said to have spoken in 1869. The Register form shows a brick, two-story servants\' building behind the frame rear section; the house now has suites in the main house, servants\' quarters and carriage house. Interior not checked.',
accn='A private inn and tour home at 1010 First East Street. A Visit Vicksburg listing gave tours 9 a.m. to 4 p.m.; no second source agreed or disagreed, so confirm by phone. Parking not checked.',
links=[W('Anchuca'),L('Visit Vicksburg listing','https://www.visitvicksburg.com/directory/anchuca-historic-mansion-tour-home/'),L('National Register record 82003113','https://npgallery.nps.gov/AssetDetail/NRIS/82003113')],
conf='mixed',brick='?',hours='Tours 9 a.m. to 4 p.m. (one listing; confirm by phone)'),

N('duff-green-mansion-vicksburg','Duff Green Mansion','Vicksburg','ms','landmark','standing',32.35412,-90.87573,'exact','open','drive','','1856',
'A Greek Revival mansion on a rise in downtown Vicksburg. The house\'s own page dates it 1856 from the plaque on the wall; the Register record gives 1861. The Park Service listed it in 1979. It is now an inn with eight historic guest rooms and a courtyard suite, and gives a morning tour.',
look='A cast-iron balustrade on the front gallery and a stair with a niche are shown in the Register photographs. The inn says it is lovingly restored. Which original features survive inside was not checked.',
accn='A private inn at 1114 First East Street (601-636-6968). The tour is given each morning to guests; the page links a separate tour page whose times could not be read. Hours not checked.',
links=[L('Duff Green Mansion','https://www.duffgreenmansion.com/'),L('National Register record 79001338','https://npgallery.nps.gov/AssetDetail/NRIS/79001338')],
conf='mixed',brick='?',hours='?'),

N('bethel-ame-church-vicksburg','Bethel African Methodist Episcopal Church','Vicksburg','ms','worship','standing',32.35437,-90.87865,'exact','view','drive','','1912',
'The congregation formed in 1864 and was the first African Methodist Episcopal church in Mississippi. Its first building, put up in 1828 and taken over by the congregation, was pulled down to make way for the present church, completed in 1912. It was listed on the National Register and named a Mississippi Landmark in 1992.',
look='A one-story brown brick Romanesque Revival church with a four-story square tower topped by a crenellated slate-covered pyramid roof, and a stained-glass rose window on each of three faces. Interior not checked.',
accn='A working church at 805 Monroe Street, on the corner with Grove Street. Look from the street; service times not checked.',
links=[W('Bethel African Methodist Episcopal Church (Vicksburg, Mississippi)'),L('National Register record 92000858','https://npgallery.nps.gov/AssetDetail/NRIS/92000858')],
brick='no',bcol='dark',hours='?'),

N('confederate-avenue-brick-arch-bridge-vicksburg','Confederate Avenue Brick Arch Bridge','Vicksburg','ms','landmark','standing',32.32903,-90.87630,'exact','public','drive','','1935',
'A single brick arch, 125 feet long and 45 feet wide, that carries Confederate Avenue over Hall\'s Ferry Road in Vicksburg. The state\'s 1988 bridge survey recorded it as built in 1935, builder not known, owned by the City of Vicksburg, and the only known surviving brick arch bridge in Mississippi.',
look='A long brick arch with brick abutments, seen best from Hall\'s Ferry Road underneath or from the roadside. The survey rated it in good condition. Its present condition was not checked.',
accn='A public road bridge owned by the City of Vicksburg (as of the survey). Parking is not mapped close by; look from the road with care for traffic.',
links=[L('National Register record 88002421','https://npgallery.nps.gov/AssetDetail/NRIS/88002421')],
brick='?',hours=''),

N('yokena-presbyterian-church-vicksburg','Yokena Presbyterian Church','Vicksburg','ms','worship','standing',32.17353,-90.94201,'exact','view','drive','','1885–1886',
'A small frame church south of Vicksburg on U.S. 61, designed by William Stanton and dedicated in 1886. Mrs. Patty Hyland Gould Hankinson gave part of her family plantation, Lucca Yokena, for the site and led its building. '
'The Register form calls it one of the few examples of the Stick Style in Mississippi. It was listed in 1984.',
look='Applied diagonal boards and Eastlake-style trim in the gable of the front. Inside, the form describes an exposed hammer-beam roof with semicircular collar braces that give a barrel-vaulted look, chevron-patterned diagonal wall boards and vertical board wainscoting. It stands on brick piers; a Sunday school was added at the rear in the mid-1950s.',
accn='Whether it is still in use and when it opens was not checked. Look from the highway; the roadside is unmapped for parking. Treat as view-only.',
links=[W('Yokena Presbyterian Church'),L('National Register record 84002442','https://npgallery.nps.gov/AssetDetail/NRIS/84002442')],
arch='William Stanton',archw='The Park Service form: "Designed by William Stanton".',
brick='?',hours='?'),

N('wisteria-hotel-winona','Wisteria Hotel','Winona','ms','hotel','standing',33.48241,-89.72688,'site','view','drive','','1910',
'A three-story railroad hotel built in 1910 across the tracks from the Illinois Central depot in Winona. The Register record names R. H. Hunt and Company of Chattanooga and R. Jesty and Company, and a search result from a blog about the architect says Jesty was the contractor. Travelling salesmen stayed here, some setting up sample rooms. It was listed in 1979.',
look='A tall double-gallery hotel; one blog describes it as frame, which would be unusual for Hunt, who mostly built in brick and stone. Its present condition was not checked, and sources disagree on its address (100 North Central Avenue, and the corner of Hampton and Central).',
accn='Private; a recent real-estate listing offers it for sale. Look from the street. Not checked whether any of it is open.',
links=[L('National Register record 79001332','https://npgallery.nps.gov/AssetDetail/NRIS/79001332'),L('SAH Archipedia: Old Wisteria Hotel','https://sah-archipedia.org/node/87111')],
arch='R. H. Hunt & Co.',builder='R. Jesty & Co.',archw='The Park Service record lists both firms; a blog on the architect, read as a search result, calls Jesty the contractor.',
conf='mixed',brick='?',hours=''),

N('immanuel-episcopal-church-winona','Immanuel Episcopal Church','Winona','ms','worship','standing',33.48268,-89.73415,'site','open','drive','','1909',
'A small Gothic Revival church built in 1909 on a lot given by Mrs. T. U. Sisson, as a gift to the parish from James C. Purnell and his wife. The congregation began in 1873 as a mission of All Saints in Grenada and built its first church in 1875. '
'The architect and builder are not named in the Register form. The diocese closed the parish in 1991 and the Friends of Immanuel bought the building in 1997, according to search results; it is on the Register since 2005.',
look='The Register form says the church keeps all of its original brick, windows and interior fittings, including woodwork, floors, pews, organ and altar furniture.',
accn='Owned by the Friends of Immanuel, at 416 Summit Street. A 2018 Winona Times item gave an interdenominational service on the second Sunday of each month at 9 a.m.; no current page was read, so call ahead.',
links=[W('Immanuel Episcopal Church (Winona, Mississippi)'),L('National Register record 05000740','https://npgallery.nps.gov/AssetDetail/NRIS/05000740'),L('Winona Times item','https://www.winonatimes.com/christmas-service-set-december-2-immanuel')],
brick='?',hours='Second Sunday of the month, 9 a.m. (a 2018 newspaper item)'),

N('stafford-wells-hotel-winona','Stafford\'s Wells Hotel (Stafford Mineral Springs)','Winona','ms','hotel','standing',33.44083,-89.72861,'site','ask','drive','','1890',
'A mineral springs resort hotel built in 1890 by Dr. Thomas Washborn, three miles south of Winona. Health seekers from across the South came for the water. Before 1916 the grounds also held well houses, bath houses, about 15 guest cottages, a dance pavilion and a gambling hall. The Register form calls it one of the few mineral springs resort hotels left in Mississippi. Listed 2000.',
look='A two-story frame hotel, 55 by 65 feet with a wraparound two-story porch, on brick piers among old elm and oak trees, with a herringbone brick walk to the front steps. The gable is trimmed in Stick/Eastlake style with faux half-timbering and sunbursts. The form was written in 2000; present condition not checked.',
accn='Land ownership not checked; treat as private and look from the road (Stafford Wells Road). Ask before going onto the grounds.',
links=[W('Stafford Mineral Springs'),L('National Register record 00001059','https://npgallery.nps.gov/AssetDetail/NRIS/00001059')],
brick='no',bcol='none',hours=''),

N('chapel-of-the-cross-mannsdale','Chapel of the Cross','Madison','ms','worship','standing',32.52084,-90.19051,'exact','open','drive','','1850–1852',
'A Gothic Revival brick chapel built about 1850 to 1852 for the Johnstone family of Annandale Plantation, which is gone. John Johnstone died in 1848 before it was begun and his widow Margaret had it built. Much of the work was done by people she held in slavery, who made all the bricks by hand on the site. The design draws on 14th-century English country churches. Listed 1972.',
look='The brick chapel with its Gothic windows, with a cemetery and rectory in the grounds (SAH Archipedia lists chapel, cemetery and rectory together). Interior not checked.',
accn='A working Episcopal parish at 674 Mannsdale Road on Highway 463. The parish site, as a search result quotes it, gives Sunday Holy Eucharist at 8 a.m. and 5 p.m. in the historic chapel and 10:30 a.m. in a newer chapel; an older page put the 10:30 service in the old chapel. Call 601-856-2593 to confirm.',
links=[W('Chapel of the Cross (Mannsdale, Mississippi)'),L('Chapel of the Cross parish','https://chapelofthecrossms.org/'),L('National Register record 72000698','https://npgallery.nps.gov/AssetDetail/NRIS/72000698')],
brick='?',hours='Sunday Holy Eucharist 8 a.m. and 5 p.m. in the chapel (10:30 a.m. in the newer chapel)'),

N('old-madison-county-jail-canton','Old Madison County Jail','Canton','ms','civic','standing',32.61055,-90.03159,'exact','open','drive','','1870–1969',
'Built in 1870 and 1871 by Valentine Warner under the supervision of an architect named Gates, at a cost of $25,000, and used until 1969. The Register form calls it one of the best preserved 19th-century jails in Mississippi. The front holds the jailer\'s quarters, in the domestic taste of the 1870s; behind is a cell block with solitary cells and machine-made steel cages added about 1920.',
look='A house-like front and a cell block at the rear. A search result says it now houses the Canton-Madison County Historical Society, with a log cabin and a cemetery on the grounds. Interior not checked.',
accn='At 234 East Fulton Street. A low-quality aggregator page gave tours on Wednesdays and the second Saturday of the month; nothing official could be read, so call the historical society (769-218-0666).',
links=[L('National Register record 79001330','https://npgallery.nps.gov/AssetDetail/NRIS/79001330'),L('SAH Archipedia: Madison County Jail','https://sah-archipedia.org/node/86601')],
builder='Valentine Warner',archw='The Park Service form: built 1870–71 by Valentine Warner under the supervision of an architect whose name the scan reads as Gates; the record lists "Oates, C. W.".',
conf='mixed',brick='?',hours='?'),

N('flora-railroad-depot-ms','Yazoo & Mississippi Valley Railroad Depot','Flora','ms','rail','standing',32.54342,-90.30945,'site','view','drive','','1883',
'A one-story frame depot built about 1883 at the east end of downtown Flora, beside the old Illinois Central line. It is also called the Illinois Central or Flora Railroad Depot. Records do not agree on which line owned the track here: a timetable of 1898 leaves the Jackson to Yazoo City line out. Listed 1995.',
look='A gable-on-hip roof with overhanging eaves, exposed rafters and knee braces. One gable is board-and-batten, the other has staggered decorative shingles and a round ornament. The 1995 form says it had two rooms, a freight and baggage room and a waiting room, with modern panelling inside. The town had a grant to restore it; the present state was not checked.',
accn='Not checked who owns it now or whether it opens. Look from Vernon Street. Parking not checked.',
links=[L('National Register record 95001195','https://npgallery.nps.gov/AssetDetail/NRIS/95001195')],
conf='mixed',brick='no',bcol='none',hours=''),
]

PIN_NOTES={
'cedar-grove-vicksburg':'Address lookup for 2200 Oak Street, within 25 m of the Register point.',
'anchuca-vicksburg':'Address lookup for 1010 First East Street, agreeing with the Wikipedia and Register points.',
'duff-green-mansion-vicksburg':'Address lookup for 1114 First East Street, near the Register point.',
'bethel-ame-church-vicksburg':'Address lookup for 805 Monroe Street, matching the Wikipedia point.',
'confederate-avenue-brick-arch-bridge-vicksburg':'Register list point; the pin marks the bridge.',
'yokena-presbyterian-church-vicksburg':'Register point, close to the Wikipedia point.',
'wisteria-hotel-winona':'Register list point; sources disagree on the address, so the pin marks the site.',
'immanuel-episcopal-church-winona':'Address lookup for 416 Summit Street; on the aerial the point falls on the street edge, so the pin marks the church\'s block.',
'stafford-wells-hotel-winona':'Register and Wikipedia point. On the aerial the point falls on open ground and a roofed building stands about 30 m to the north-northwest, so the pin marks the site only.',
'chapel-of-the-cross-mannsdale':'Address lookup for 674 Mannsdale Road.',
'old-madison-county-jail-canton':'The Register point, which agrees with the position of a Wikimedia Commons photograph of the jail; the address lookup for 234 East Fulton Street put it 500 m west, and the aerial shows a building on the Register point.',
'flora-railroad-depot-ms':'Register list point; the pin marks the depot.',
}
