# Jamestown and Chautauqua County, New York: places the Atlas did not yet have in downtown Jamestown (the Palace Theater,
# the Wellman Building, Allen's Opera House, the Broadhead and Empire worsted mills, St. Luke's, the Prendergast Library,
# First Presbyterian, the Porter Avenue armory, Lake View Cemetery), Lakewood's village hall, Fredonia's opera house and
# post office, the Mayville courthouse and the McClurg mansion in Westfield.
# Read from Wikipedia, the National Register records, the 2014 Jamestown Downtown Historic District nomination (NPGallery),
# the 2025 First Presbyterian Church nomination (New York SHPO), the State Military Museum's armory page, HMdb, WRFA and the
# Post-Journal, and the pages of the Reg Lenna Center, the Fredonia Opera House, Lake View Cemetery, the Prendergast Library
# and the McClurg Museum.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
DTHD = ['Jamestown Downtown Historic District nomination (2014)', 'https://npgallery.nps.gov/GetAsset/0202c196-a430-4199-99e2-e4edc152a4c3']

BATCH={'key':'chq_zabg','label':'Jamestown and Chautauqua County, New York','added':'2026-12-17 16:25'}

PLACES=[
N('palace-theater-reg-lenna-jamestown','Palace Theater (Reg Lenna Center for the Arts)','Jamestown','wny','civic','standing',42.09669,-79.23927,'exact','open','walk','','1923',
  'The Palace Theater opened on February 5, 1923, on East Third Street, with vaudeville and films; Nikitas Dipson bought it in 1926 and Warner Brothers leased it from 1930 to 1950. Live shows stopped after 1956 and films carried on while the building ran down until it closed as a cinema in 1981. Citizens, the city\'s urban renewal agency and the Gebbie Foundation cleaned and repaired it, it was renamed in 1990 for the donors Reginald and Elizabeth Lenna, and it is now the Reg Lenna Center for the Arts, a performing-arts hall with seven connected buildings after the 2019 renovation.',
  look='A Renaissance Revival front of smooth ashlar limestone with a lighted marquee of about 1950 and the original multi-paned wood windows in a great stone arch with a keystone. Inside, the 2014 Register nomination describes a foyer with twin stairs and palmette plasterwork, a 1,270-seat auditorium with a curved tiered balcony with brass rails, plaster dancing muses, side boxes under arches with grillwork, and a large oval dome of plasterwork and brass grilles with a sunburst medallion. The hall is open for performances and events.',
  hook='A 1923 movie palace under an oval plaster dome, saved by its town.',
  accn='Owned and run by the Reg Lenna Center for the Arts, 116 East Third Street, in the Jamestown Downtown Historic District. Its history page gives no visiting hours: the hall opens for shows and events, and the box office is the place to ask. Street and city parking downtown.',
  links=[W('Reg Lenna Center for the Arts'), ['Reg Lenna Center: history','https://reglenna.com/history'], DTHD],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('wellman-building-jamestown','The Wellman Building','Jamestown','wny','civic','standing',42.09615,-79.24254,'exact','view','walk','','1897–1910',
  'A five-story Renaissance Revival block built in 1897 for the Wellman Brothers, a Jamestown dry goods firm, at West Third and Cherry streets, with a six-story steel-framed addition on Cherry Street in 1910. It held a druggist and stationery store on the ground floor and offices above. It was listed on the National Register in 2009 and stands in the heart of the downtown historic district.',
  look='The 1897 block is faced with buff brick and sandstone trim: brick pilasters, an egg-and-dart molding above the fourth story, round-arched windows on the fifth, a metal cornice with modillions and dentils, and a pediment reading "Wellman" on brackets with finials. A plaque between the second- and third-story windows reads "Wellman Bros. AD 1897." The ground floor has rusticated pilasters and replacement show windows. Interior not checked.',
  accn='A privately owned commercial building at 101-103 West Third Street and 215-217 Cherry Street; look from the sidewalk. Street parking downtown.',
  links=[W('The Wellman Building'), NR('09000629','The Wellman Building'), DTHD],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Aaron Hall & Son', archw='National Register record (architects Aaron Hall & Son)',
  stone='Wellman Bros. AD 1897', stonew='The 2014 Jamestown Downtown Historic District nomination quotes a plaque in the central spandrel between the second and third stories'),

N('allens-opera-house-little-theatre-jamestown','Allen\'s Opera House (Lucille Ball Little Theatre)','Jamestown','wny','civic','standing',42.09556,-79.24011,'exact','open','walk','','1875 or 1881',
  'Abner E. Allen\'s opera house on East Second Street; the 2014 Register nomination dates it 1875, Wikipedia says it began in 1881. Allen sold it to Charles Samuels in 1898, the Shea company bought it in 1919, and Wikipedia says it was refurbished in a Spanish style in 1925 and ran as vaudeville house and then cinema until it closed in the early 1960s and stood derelict. The Little Theatre of Jamestown, the community theatre where Lucille Ball got her start as a member of its forerunner, the Players Club, bought it in 1968, built a new 402-seat theatre inside the old shell, opened it in 1969, and took her name in 1991.',
  look='A four-story brick front divided into five bays by brick pilasters, with deep Gothic-arched windows on the second story, compound-arched windows above and an elaborate corbelled brick cornice whose central pediment is gone; the ground story has been refaced. The nomination calls the front High Victorian Gothic, while Wikipedia says the 1925 Spanish-style refurbishing can still be seen on it. The inside was rebuilt in 1968-69. Open for the company\'s performances.',
  hook='Lucille Ball\'s home theatre company plays inside an 1870s opera house.',
  accn='Owned by the Lucille Ball Little Theatre of Jamestown, a community theatre company, at 18-24 East Second Street. No page of the company was read for times: it opens for its own shows. Street parking downtown.',
  links=[W('Lucille Ball Little Theatre'), DTHD],
  conf='mixed', th=None, thn=None, brick='?', hours='?'),

N('broadhead-worsted-mills-jamestown','Broadhead Worsted Mills complex','Jamestown','wny','industry','standing',42.09502,-79.23883,'site','view','walk','','1876–1888',
  'The worsted mills of the Broadhead family stood on East First Street beside the Chadakoin River and the Erie Railroad viaduct, where the river had powered mills since the early 1800s. The 2014 Register nomination counts seven surviving buildings of about 1870 to 1888, all brick: a four-story office, storage and packing building of 1876, a four-story weaving building of 1888 and a three-story finishing and tentering building of about 1888, among others. A weave shed next to the 1888 building, nearly its twin, was destroyed by fire in 2003.',
  look='Plain four- and three-story brick mill buildings with segmental-arched windows on stone sills, jack arches and corbelled brick cornices; many six-over-six sash remain and some openings are blocked or boarded. A plaque above the third story of the 1876 building reads "1876 Broadhead Worsted Mills." The west wall of the 1888 weaving building is the bare fire wall left by the 2003 fire. In 2014 the buildings held offices and an interior decorating firm.',
  hook='Jamestown\'s worsted trade in brick by the river, with the fire wall to prove it.',
  accn='Private commercial buildings on both sides of East First Street at the south edge of downtown; look from the street. The pin is on the 1876 building (106 East First Street).',
  links=[DTHD],
  conf=None, th=None, thn=None, brick='?', hours='',
  stone='1876 Broadhead Worsted Mills', stonew='The 2014 Jamestown Downtown Historic District nomination quotes a plaque above the third story of the 1876 building'),

N('empire-worsted-mills-jamestown','Empire Worsted Mills (Gateway Center)','Jamestown','wny','industry','standing',42.09302,-79.23121,'site','view','walk','','1896–1955',
  'The Empire Worsted Mills ran on Water Street from 1896 to 1955, spinning raw wool into cloth for men\'s suits and women\'s clothing; it was Jamestown\'s third-largest worsted firm and employed hundreds of people, mostly English immigrants, on five to six acres along the Chadakoin River. After it closed the building became the Chautauqua Hardware Corporation factory until the mid-2000s. It is now the Gateway Center, home to the Mental Health Association, the St. Susan Center and Community Helping Hands; it was listed on the National Register in January 2020, and a plan to turn the upper floors into apartments (Gateway Lofts) has been put forward.',
  look='A large brick and masonry mill building of about 1900. The City of Jamestown unveiled its 77th historic marker here in 2021. Interior not checked; the tenants are social-service agencies.',
  accn='31 Water Street. The building is used by social-service agencies: look from the street and do not wander the lots.',
  links=[['WRFA: 77th historic marker honoring Empire Worsted Mills unveiled','https://wrfalp.com/77th-historic-marker-honoring-empire-worsted-mills-unveiled'],
         ['WRFA: Gateway Center nominated to the registers','https://www.wrfalp.com/gateway-center-building-in-jamestown-nominated-to-state-and-national-registers-of-historic-places'],
         ['Post-Journal: building nominated as historic place in city (2019)','https://www.post-journal.com/news/local-news/2019/12/building-nominated-as-historic-place-in-city/']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('st-lukes-episcopal-church-jamestown','St. Luke\'s Episcopal Church','Jamestown','wny','worship','standing',42.09771,-79.24142,'exact','view','walk','','1892–1894',
  'St. Luke\'s first church on this corner of Main and Fourth, designed by Richard Upjohn, was consecrated in 1856 and burned the Sunday before Christmas 1862, when the village had no water system; it was rebuilt on the same foundation. In 1890 Mary Prendergast left $125,000 for a fireproof stone church in memory of her daughter Catherine, and the cornerstone of the present church was laid on November 29, 1892. Designed by William P. Wentworth of Boston, it was finished in 1894; Supreme Court Justice Robert H. Jackson was confirmed here and played its organ as a boy, and in 1954 all eight of his fellow justices came to Jamestown for his funeral in it.',
  look='A cruciform church of rock-faced Medina sandstone, Gothic arches on Romanesque massing, with a square bell tower at the northeast corner carrying a clock on each face and conical pinnacles, an arcaded front porch and a rose window with stone tracery. The interior is intact, with J. & R. Lamb stained glass and 2017 windows by Beyer Studio in the undercroft. The parish house of 1895 next door has a sandstone ground floor and half-timbered gables. The tower and porches were restored with state grants in 2018 and 2024.',
  hook='A Medina sandstone memorial church where the whole Supreme Court once came to a funeral.',
  accn='An active Episcopal parish of the Diocese of Western New York at 410 North Main Street. No current page of the parish was read for service times (the diocese\'s archived 2019 listing was the only one found), so check before going in. Street parking.',
  links=[W("St. Luke's Episcopal Church (Jamestown, New York)"), DTHD],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='William P. Wentworth', archw='Wikipedia and the 2014 Jamestown Downtown Historic District nomination (designed by Boston architect W. P. Wentworth)'),

N('prendergast-library-jamestown','James Prendergast Library','Jamestown','wny','civic','standing',42.09831,-79.24361,'exact','open','walk','','1880–1891',
  'James Prendergast, a young lawyer and grandson of Jamestown\'s founder, died in 1879 leaving a note that the income of his Prendergast block should found a free library; his parents carried it out, the association was chartered by the Legislature in 1880, and the library opened on December 1, 1891, at a cost of $60,000 for the building and $45,000 for a furnished art gallery. Wikipedia names A. J. Warner of Rochester as its architect; the 2014 downtown Register nomination says William P. Wentworth of Boston designed it with Warner\'s help. An addition of 1961 to 1968 holds today\'s entrance; most of the old painting collection was sold between 2017 and 2019.',
  look='A Richardsonian Romanesque building of Medina sandstone with round arches and an octagonal turret on the southeast corner, where the first children\'s room opened in 1897. Mary Prendergast asked that the south steps be cut from a single stone and that a rock wall surround the library on three sides. The south side was kept unchanged when the addition went on. The library is open to the public.',
  hook='A free library founded on a dead man\'s note, in Medina sandstone.',
  accn='An association library at 509 Cherry Street, open to all. Hours from the library\'s own page, read December 2026. Street parking.',
  links=[W('James Prendergast Library'), ['James Prendergast Library','http://www.prendergastlibrary.org/'], DTHD],
  conf='mixed', th=None, thn=None, brick='?', hours='Monday to Friday 9 a.m. to 7 p.m., Saturday 10 a.m. to 4 p.m., closed Sunday',
  arch='Andrew Jackson Warner; William P. Wentworth', archw='Wikipedia (constructed by architect A. J. Warner of Rochester); the 2014 Jamestown Downtown Historic District nomination (Wentworth designed it with assistance from Warner)'),

N('first-presbyterian-church-jamestown','First Presbyterian Church','Jamestown','wny','worship','standing',42.09902,-79.23868,'exact','view','walk','','1925–1927',
  'Ralph Adams Cram\'s Boston firm, Cram & Ferguson, designed this sanctuary on Prendergast Avenue in a Byzantine-Romanesque manner taken from early Italian basilicas, which the 2025 Register nomination calls a significant departure from the Gothic Cram was known for; Jamestown architects Beck and Tinkham were associated with it and later designed the chapel and education building. Ground was broken on May 18, 1925, the cornerstone laid on August 2, 1925, and the church dedicated on January 2, 1927; Warren Construction Company built it. The chapel and education building were dedicated in 1963 and a cloister added in 1992; it was listed on the National Register in 2025.',
  look='Buff brick walls with limestone trim and bands and cast stone. Inside, the nomination describes stenciled and painted timber roof trusses, carved wood narthex and organ screens, a marble and wood choir screen, apse windows by Harry Wright Goodhue including "Christ in Benediction", side-aisle windows by Heinigke and Smith (1953), eleven clerestory windows and the wheel window by Gabriel Loire (1966), and twelve thick slab-glass windows by Loire in the chapel, whose altar and reredos are white Carrara marble. The church is often used for concerts.',
  hook='Ralph Adams Cram goes Byzantine in buff brick, with French slab glass by Gabriel Loire.',
  accn='An active Presbyterian congregation at 509 Prendergast Avenue. No service times were read; the church opens for worship and concerts. Street parking.',
  links=[['National Register nomination: First Presbyterian Church (2025)','https://www.parks.ny.gov/documents/shpo/national-register/FirstPresbyterianChurchJamestownChautauquaCo.pdf']],
  conf=None, th=None, thn=None, brick='no', bcol='buff', hours='',
  arch='Cram & Ferguson; Beck & Tinkham', builder='Warren Construction Company', archw='The 2025 National Register nomination: sanctuary by Ralph Adams Cram and Frank W. Ferguson of Boston, Ellis W. Beck and Norman M. Tinkham of Jamestown associated architects, Warren Construction Company contractor'),

N('jamestown-armory-porter-avenue','Jamestown Armory (Porter Avenue)','Jamestown','wny','civic','standing',42.09285,-79.25453,'exact','view','drive','','1932',
  'A National Guard armory built in 1932 for Company E, 174th Infantry, which moved here from the older South Main Street armory: a Tudor Revival administration building with a drill shed behind it, one of twelve surviving armories by the state architect William Haugaard. Cavalry, artillery and reconnaissance companies followed it, and the State Military Museum lists Troop B, 2nd Squadron, 101st Cavalry as its unit today. It was listed on the National Register in 1995.',
  look='The Tudor Revival head house on Porter Avenue fronting a large drill shed on a 3.3-acre lot. It is a working military building: look from the street. Interior not checked.',
  accn='New York Army National Guard, 34 Porter Avenue. Not open to visitors; look from the street.',
  links=[W('Jamestown Armory'), NR('94001542','Jamestown Armory'), ['New York State Military Museum: Porter Avenue Armory','https://museum.dmna.ny.gov/armories-arsenals/jamestown-armory-porter-avenue']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='William Haugaard', archw='National Register record (architect Haugaard, William) and Wikipedia'),

N('lake-view-cemetery-jamestown','Lake View Cemetery','Jamestown','wny','burial','standing',42.11161,-79.23766,'site','public','walk','cemeteries','1859',
  'Jamestown\'s rural cemetery: residents formed an association and bought about 37.5 acres on the north side of town, dedicated on October 5, 1859, and it has grown to more than 150 acres and over 46,000 burials. Lucille Ball\'s ashes and her mother\'s were moved here from Los Angeles in 2002 to the Hunt family plot, as she had wished. Governor Reuben Fenton, the town\'s founder James Prendergast, Benjamin Goodrich of the B.F. Goodrich Company and three Medal of Honor soldiers are also buried here.',
  look='Rolling landscaped grounds of the rural cemetery movement. The office has a free map and staff can help find a grave. The Fenton History Center gives "Saints and Sinners" cemetery tours here each year.',
  hook='Lucy came home: the grave the whole of Jamestown gets asked about.',
  accn='Lake View Cemetery Association, 907 Lakeview Avenue. Grounds and office hours from the cemetery\'s own page, read December 2026; the office (716-665-3206) helps find graves.',
  links=[W('Lake View Cemetery (Jamestown, New York)'), ['Lake View Cemetery','https://lakeviewcemeteryny.com/'], W('Lucille Ball')],
  conf=None, th=[42.11097,-79.23688], thn='Main entrance and office, 907 Lakeview Avenue', brick='?', hours='Grounds daily dawn to dusk; office weekdays 8 a.m. to 5 p.m., Saturdays by appointment'),

N('lakewood-village-hall','Lakewood Village Hall (old Lakewood Hose Company)','Lakewood','wny','civic','standing',42.10359,-79.32839,'exact','view','walk','','1915',
  'Built in 1915 for the Lakewood Hose Company, founded in 1895, on land given by the automaker J. Ward Packard, who lived in the village and also gave $1,500 of the $7,500 cost and a 1915 Ford Model T chemical truck, which the village marker calls the first motorized fire engine in the Jamestown area. A west wing for a bigger fire department was added in the mid-1900s, and the firemen moved to a new station in 1995. It holds the village government and the Lakewood-Busti Police Department, and was listed on the National Register in 2023.',
  look='A Dutch Colonial building with its 70-foot hose drying tower; arched windows on the front replace the original hinged double doors. The early fire truck and first alarm bell are at the George V. Blackstone Fire Museum. A Lakewood History Committee marker (2010) stands at West Summit Street and Owana Way.',
  accn='Village of Lakewood offices and police station, 20 West Summit Street. A working public building; look from the street or go in on village business.',
  links=[['HMdb: Lakewood Village Hall marker','https://www.hmdb.org/m.asp?m=105937']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('fredonia-opera-house-village-hall','Fredonia Village Hall and Opera House','Fredonia','wny','civic','standing',42.44089,-79.33242,'exact','open','walk','','1891',
  'Fredonia\'s village hall, designed by Enoch A. Curtis in a Queen Anne eclectic style, was planned from the start with an opera house inside; it opened in April 1891 with "Josephine, Empress of the French", and after 1926 films took over. By 1981 it had decayed so badly that it closed, and a 1983 plan to demolish it led to the Fredonia Preservation Society, which with the village, state grants and over 30,000 volunteer hours restored it for more than $1 million. It reopened in November 1994 and runs year-round as a performing-arts center and cinema.',
  look='The village hall faces Barker Commons. Inside the opera house are the curved horseshoe balcony, wood-turned decoration on the boxes and balcony front, a large ornate pressed-metal proscenium, the 1903 tin ceiling that replaced a water-damaged fresco, and many of the 1926 Heywood-Wakefield seats.',
  hook='A village hall with an 1891 horseshoe-balcony theatre upstairs, saved from the wrecking ball.',
  accn='Village of Fredonia building at 9-11 Church Street on the Commons; the theatre is run by the Fredonia Opera House. Box office hours from its own page, read December 2026; performances at other times. Street parking around the Commons.',
  links=[W('Fredonia Opera House'), ['Fredonia Opera House: the history','https://www.fredopera.org/the-history/'], NR('78001843','Fredonia Commons Historic District')],
  conf=None, th=None, thn=None, brick='?', hours='Box office Tuesday to Friday noon to 4:30 p.m.',
  arch='Enoch A. Curtis', archw='Wikipedia (the architect of the Village Hall was Enoch A. Curtis)'),

N('us-post-office-fredonia','United States Post Office, Fredonia','Fredonia','wny','civic','standing',42.44111,-79.33250,'exact','open','walk','','1935–1936',
  'A Colonial Revival post office built in 1935 and 1936 as a Works Progress Administration project, to designs from the Office of the Supervising Architect of the Treasury under Louis A. Simon, in the Fredonia Commons Historic District. It was listed on the National Register in 1989 and is still the village post office.',
  look='A one-story, five-bay brick building on a brick foundation; the middle section has three tall round-arched openings with cast-stone keystones. Inside hangs "The Harvest", a 1937 mural by Arnold Blanch.',
  accn='A working post office on the Fredonia Commons; the lobby is open in post office hours (not read).',
  links=[W('United States Post Office (Fredonia, New York)')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Louis A. Simon', archw='Wikipedia (designed by the Office of the Supervising Architect of the Treasury Department, Louis A. Simon)'),

N('chautauqua-county-courthouse-mayville','Chautauqua County Courthouse','Mayville','wny','civic','standing',42.25480,-79.50477,'site','view','walk','','1907–1909',
  'Mayville has been the county seat since the first courthouse, a two-story wooden building of 1811 to 1815; Benjamin Rathbun of Buffalo built the second in 1834 to 1837. The present domed Classical Revival courthouse was designed by the Poughkeepsie architect William J. Beardsley and built by Shellberg, Lindquist and Bailey from 1907 to 1909. A large annex by the local firm Naetzker, Thorsell & Dove was added in 1968.',
  look='A domed masonry courthouse with columns, on Erie Street (NY 394) at Chautauqua Street, across from the village and town offices. The Holland Land Company vault stands nearby. Interior not checked; it is a working court building with security at the door.',
  accn='Chautauqua County, Erie Street at Chautauqua Street. A working court and county building: look from the street, or go in on business through security.',
  links=[['Mayville, New York (Wikipedia): the courthouses','https://en.wikipedia.org/wiki/Mayville,_New_York'], ['US County Courthouses: Chautauqua County','https://uscountycourthouses.org/?p=21843']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='William J. Beardsley', builder='Shellberg, Lindquist and Bailey', archw='Wikipedia, Mayville, New York (designed by the Poughkeepsie architect William J. Beardsley and built by Shellberg, Lindquist, and Bailey from 1907-1909); uscountycourthouses.org also names Beardsley'),

N('mcclurg-mansion-westfield','McClurg Mansion (McClurg Museum)','Westfield','wny','landmark','standing',42.32140,-79.57690,'site','open','walk','','1818',
  'James McClurg, son of a Pittsburgh industrialist, built this 14-room Federal mansion in 1818; the story goes that he baked the bricks and brought bricklayers from Pittsburgh, and neighbours in their log cabins called it "McClurg\'s Folly". William H. Seward, later governor and Lincoln\'s Secretary of State, lived here from 1836 to 1838 as land agent of the Chautauqua Land Company after the settlers\' revolt of 1836. The Chautauqua County Historical Society, founded in 1883, has kept its museum and research library here since 1951 on a lease from the village, and furnished it in nineteenth-century style.',
  look='The Federal mansion in Moore Park, restored and furnished as a house museum, with the society\'s exhibits, library and photograph collection; guided tours are given. The museum\'s own page gives 1818 in its text and "1820s" in its summary.',
  hook='"McClurg\'s Folly", where Seward ran the land office.',
  accn='Chautauqua County Historical Society, in the village-owned Moore Park at NY 394 and US 20 in Westfield. The museum\'s pages read gave no regular opening hours; it holds open houses and events.',
  links=[W('McClurg Museum'), ['McClurg Museum','http://mcclurgmuseum.org/museum.html']],
  conf=None, th=None, thn=None, brick='?', hours='?'),
]

PIN_NOTES={
 'palace-theater-reg-lenna-jamestown':'Wikipedia\'s point for the Reg Lenna Center, 116 East Third Street.',
 'wellman-building-jamestown':'The Register list point for the Wellman Building, at West Third and Cherry streets.',
 'allens-opera-house-little-theatre-jamestown':'Wikipedia\'s point for the Lucille Ball Little Theatre, 18 East Second Street.',
 'broadhead-worsted-mills-jamestown':'Address lookup of 106 East First Street (the 1876 building of the complex), a point address.',
 'empire-worsted-mills-jamestown':'Address lookup of 31 Water Street, a point address; the Register list point was 50 m north.',
 'st-lukes-episcopal-church-jamestown':'Address lookup of 410 North Main Street, a point address.',
 'prendergast-library-jamestown':'Address lookup of 509 Cherry Street, a point address, beside Wikipedia\'s point.',
 'first-presbyterian-church-jamestown':'Address lookup of 509 Prendergast Avenue, a point address.',
 'jamestown-armory-porter-avenue':'Address lookup of 34 Porter Avenue (a street-range match) fell at the street corner; moved on the aerial onto the large armory building with its drill shed just northwest, 40 m from the Register list point.',
 'lake-view-cemetery-jamestown':'Wikipedia\'s point (42.10965, -79.23814) fell on a street of houses south of the cemetery; moved on the aerial onto the wooded grounds with their curving drives, just inside the south end by the office. The trailhead point is the address lookup of the office at 907 Lakeview Avenue.',
 'lakewood-village-hall':'Address lookup of 20 West Summit Street, a point address, 20 m from the HMdb marker point.',
 'fredonia-opera-house-village-hall':'Address lookup of 9 Church Street, a point address, beside Wikipedia\'s point.',
 'us-post-office-fredonia':'The Register list and Wikipedia point for the post office.',
 'chautauqua-county-courthouse-mayville':'Address lookup of 1 North Erie Street (the County Clerk\'s address in the courthouse complex), a point address.',
 'mcclurg-mansion-westfield':'Wikipedia\'s point for the McClurg Museum.',
}
