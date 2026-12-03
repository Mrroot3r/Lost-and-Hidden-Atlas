# December 3, 2026: Kentucky, a second scatter in the Bluegrass and Hart County (claimed as the thinnest state by
# tools/choose.py --thinnest). Facts from sources read in this session: the Park Service's records and forms (npgallery),
# Wikipedia through tools/wiki_raw.py, and the pages of the managing bodies named in each access note.
from data_b import N
from data_ma import W

BATCH={'key':'ky_rmqd','label':'Kentucky: Bluegrass and Hart County, a second scatter','added':'2026-12-03 06:40'}

NPG='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('old-taylor-distillery-millville','Old Taylor Distillery (Castle & Key)','Millville','ky','industry','standing',38.14608,-84.83224,'exact','open','drive','','1909–',
  'Colonel E. H. Taylor Jr. built a bourbon distillery here at Millville in the early 1900s as a showplace meant to draw visitors, and its stone Castle Still House of 1909 became the company\'s trademark. The Park Service form counts 46 resources, 27 built in Taylor\'s time (1885–1919) and 17 after National Distillers took over in 1935. The form says the distillery was being renovated for reuse as a distillery to be called Castle & Key.',
  'The Castle Still House, of white Tyrone limestone and close beside McCracken Pike; a sunken garden; a spring covered by a columned pergola (the Peristyle, about 1912 to 1920); the Taylorton railroad station of 1910 to 1912; Glenn\'s Creek with two dams that fed the works; bonded warehouses and a bottling house. Two brick warehouses that stood across the road were taken down between 2005 and 2008. The form was written while the site was being renovated, so what is open today has to be checked with the operator.',
  'A limestone castle built to sell bourbon.',
  'Run today as Castle & Key; the operator\'s page opens behind an age check and gave no hours, so hours not checked. The castle stands right beside McCracken Pike (the road the Register form names) in Woodford County. Parking not checked.',
  [['National Register record: Old Taylor Distillery',NPG+'100000747'],['Castle & Key (operator)','https://castleandkey.com']],
  conf='mixed',brick='some',bcol='red',hours='?'),

N('offutt-cole-tavern-woodford','Offutt-Cole Tavern','Versailles (Nugents Crossroads)','ky','hotel','standing',38.12330,-84.69999,'site','view','drive','','c.1791–1802',
  'A stagecoach stop on the old road between Lexington and Frankfort. A two-story log house that the Park Service form dates possibly to about 1791 or earlier is joined, flush, to a brick tavern built about 1802 by Horatio J. Offutt. Later the Versailles–Midway turnpike made it a tollgate house, and Major John Lee, one of the founders of Versailles, was among its owners.',
  'Log north section partly covered in beaded cherry siding, with a big outside brick chimney with two corbelled shoulders; the brick tavern beside it in Flemish bond with pegged window frames. Inside, according to the form, are walnut mantels, chair rail and a second-floor partition on weights and pulleys that could be raised to make a ballroom. Interior not checked since: the form dates from the 1970s.',
  'A log house and a brick inn, joined at a Bluegrass crossroads.',
  'On U.S. 62 at Nugents Crossroads, southwest corner of the crossing with Old Frankfort Pike. Ownership and whether it is open were not checked: look from the road and do not go onto the grounds. Parking not checked.',
  [['National Register record: Offutt-Cole Tavern',NPG+'77000664']],
  arch='Horatio J. Offutt',archw='National Register record and form (brick section, 1802)',brick='yes'),

N('ward-hall-georgetown','Ward Hall','Georgetown','ky','landmark','standing',38.20639,-84.58917,'exact','open','drive','','c.1857–',
  'Planter Junius Richard Ward and his wife Matilda had this Greek Revival mansion built about 1857 as a summer house, on a 500-acre plantation that grew tobacco and hemp and raised racehorses; they wintered on a cotton plantation in Mississippi. Wikipedia says it was built by Taylor Buffington with the help of James Bailey, a free man of color. The land was divided in 1869; the house and 150 acres have been kept together since 1904, and it is now the headquarters of the Ward Hall Preservation Foundation.',
  'A 12,000-square-foot house with 27-foot fluted Corinthian columns; Wikipedia says its plan follows one of Palladio\'s patterns. The plantation once had several brick dwellings for the enslaved and for managers, a brick greenhouse, horse barns and a large tobacco barn; which of these still stand is not checked. Self-guided tours are held on open-house dates and Christmas candlelight nights.',
  'A Corinthian-columned summer house built on plantation wealth.',
  'Run by the Ward Hall Preservation Foundation at 1782 Frankfort Road (U.S. 460 West). Its page lists open-house dates (see its calendar) and, for 2026, Christmas candlelight self-guided tours on December 10 to 13 and 17 to 20, 5:30 to 9 p.m.; admission $10 adults, $5 ages 6 to 15, free for 5 and under. Regular hours not given. Parking not checked.',
  [W('Ward Hall (Georgetown, Kentucky)'),['Ward Hall Preservation Foundation','https://wardhall.org']],
  brick='?',hours='Open-house dates only (see its calendar); Christmas candlelight tours December 10–13 and 17–20, 2026, 5:30–9 p.m.'),

N('scott-county-courthouse-georgetown','Scott County Courthouse','Georgetown','ky','civic','standing',38.21001,-84.55972,'site','view','walk','','1877–',
  'Georgetown\'s fourth courthouse. The first was built in 1792 on an acre sold to the county by Elijah Craig; fire destroyed the second, and one in 1876 destroyed the third. The present one, designed by Pittsburgh architect Thomas W. Boyd in the Second Empire style at a cost of $34,600, no longer holds trials but is used for other county business.',
  'A Second Empire courthouse at Broadway and Main, in the middle of downtown Georgetown. Exterior only; interior not checked.',
  'A mansard-roofed courthouse after three fires.',
  'Public streets in the centre of Georgetown, where U.S. 25 (Broadway) crosses U.S. 460 (Main Street); county offices inside. Parking and hours not checked.',
  [W('Scott County Courthouse (Kentucky)'),['National Register record: Scott County Courthouse',NPG+'72000542']],
  arch='Thomas W. Boyd',archw='Wikipedia: designed by Pittsburgh architect Thomas W. Boyd',brick='?'),

N('holy-trinity-episcopal-georgetown','Holy Trinity Episcopal Church','Georgetown','ky','worship','standing',38.20778,-84.56056,'site','view','walk','','1864–1870',
  'The parish was organized in 1847; the present church was built in 1864 to 1868 by John and Henry Clarke, churchmen and craftsmen whose wood carvings decorate the inside, and was consecrated on June 23, 1870. Its stone was quarried on the site, and much of the building was done by lamplight. It is a Kentucky Landmark.',
  'A Gothic stone church with carved woodwork by the Clarke brothers inside (from Wikipedia; the interior was not checked). Services and visiting times were not checked: the parish site could not be reached from here.',
  'A stone church quarried on its own lot, carved by two brothers.',
  'A parish church in central Georgetown; services and visiting times not checked. Parking not checked.',
  [W('Holy Trinity Episcopal Church (Georgetown, Kentucky)'),['National Register record: Holy Trinity Episcopal Church',NPG+'73000837']],
  builder='John and Henry Clarke',archw='Wikipedia: built 1864 to 1868 by John and Henry Clarke, who carved the interior woodwork',brick='no'),

N('first-african-baptist-georgetown','First African Baptist Church, Georgetown','Georgetown','ky','worship','standing',38.21250,-84.56111,'exact','view','walk','','1870–',
  'When First Baptist moved nearer Georgetown College in 1842, it leased its West Jefferson Avenue building (put up as its first meeting house in 1815) to local Black Baptists, who formed their own congregation; G. W. Dupee, a slave, was its first official pastor. The present Gothic Revival church was built in 1870 while Reuben Lee was pastor, and it and its parsonage were listed on the National Register in 1984.',
  'The original pair of front doors, one for women and one for men, has been closed and replaced by a single centered entrance with three lancet arches (Wikipedia). Exterior only; interior and service times not checked.',
  'A congregation formed in a leased meeting house in 1842.',
  'On West Jefferson Avenue in Georgetown; services and visiting times not checked. Parking not checked.',
  [W('First African Baptist Church and Parsonage (Scott County, Kentucky)'),['National Register record: First African Baptist Church and Parsonage',NPG+'84001985']],
  brick='?'),

N('labrot-graham-distillery-woodford','Woodford Reserve (Labrot & Graham) Distillery','Versailles','ky','industry','standing',38.11278,-84.81194,'site','open','drive','','1838–',
  'Distilling began on this site in 1812 under Elijah Pepper, and the main building, of 1838, is one of the oldest distilleries in Kentucky. It was the Oscar Pepper Distillery, then Labrot and Graham from 1878 (except during Prohibition) until Brown-Forman bought it in 1941. It is a National Historic Landmark for its well-kept distillery architecture and its part in the story of bourbon.',
  'Wikipedia says the main structure of 1838 stands; the interior, what is shown to visitors and the tour times were not checked.',
  'One of the oldest bourbon distilleries still working.',
  'Operated by Brown-Forman as Woodford Reserve Distillery, about eight miles from Versailles off U.S. 60. Visitor hours not checked: the operator\'s page could not be read.',
  [W('Woodford Reserve'),['National Register record: Labrot & Graham Distillery',NPG+'95001272']],
  brick='?',hours='?'),

N('munford-inn-munfordville','Munford Inn','Munfordville','ky','hotel','standing',37.27028,-85.88986,'exact','view','walk','','c.1810–',
  'A saddlebag log house at 109 Washington Street, the only surviving nineteenth-century inn in Hart County, according to the Park Service form. Thomas Bolin Munford, an early settler from Virginia, ran an inn here after building one in 1801 to 1802; the form dates this house to about 1810 and tells of a log house he built in 1822, both on local tradition. It was a residence until 1953, when the Munfordville Woman\'s Club bought it to restore.',
  'Two log pens set against each other (unlike most saddlebag houses), the older east pen V-notched, and a large, finely laid stone chimney with segmentally arched fireplace openings. The club removed a front shed porch, rechinked the logs with cement and roofed it with hand-split oak shakes. Interior not checked since the form was written.',
  'A log inn on the Green River road, kept by a women\'s club.',
  'Owned by the Munfordville Woman\'s Club (form, 1977 to 1980: used for community purposes) and not confirmed open: look from Washington Street. Parking not checked.',
  [['National Register record: Munford Inn',NPG+'84001615']],
  builder='Thomas Munford',archw='National Register form (builder as named by local tradition)',brick='no'),

N('munfordville-presbyterian-church-lodge','Munfordville Presbyterian Church and Green River Lodge No. 88','Munfordville','ky','worship','standing',37.27139,-85.89167,'exact','view','walk','','1830s–',
  'Organized on April 10, 1829, the Presbyterians had the first church in Munfordville, and other denominations worshipped in it until they could build their own. The brick building dates from the 1830s; the second floor was made the meeting room of Green River Lodge No. 88 (Masons), which still used it when the form was written. From 1862 to the end of the Civil War the Union Army used it chiefly as a hospital.',
  'A large brick church with its front in Flemish bond and the sides in common bond, a three-story central tower topped with wooden pinnacles and imitation battlements, and three original doors with bull\'s-eye corner blocks. About 1900 the square-headed windows were changed to Gothic lancets. Interior not checked.',
  'A church that was also a Union hospital and a Masonic hall.',
  'On Third and Washington streets in Munfordville. Whether it is open was not checked; services were not looked up. Look from the street. Parking not checked.',
  [['National Register record: Munfordville Presbyterian Church and Green River Lodge No. 88',NPG+'80001545']],
  brick='yes',bcol='red'),

N('rosel-hotel-junction-city','Rosel Hotel','Junction City','ky','hotel','standing',37.58750,-84.79750,'site','view','walk','','c.1911–',
  'A two-story frame hotel put up about 1911 for travelers by the Louisville and Nashville and the Cincinnati Southern railroads, the last of three historic hotels in Junction City. It began as the Gore Hotel, owned in the late 1800s by William Gore; the Park Service form says the rear ell may be a piece saved from the old Gore Hotel when the Cincinnati Southern was laid through Goresburg in the 1870s. It stayed a hotel until the mid-twentieth century.',
  'The L&N tracks behind it were taken up in the 1980s, but the Cincinnati Southern track still runs east of the building. The foundation is covered with metal skirting and the rear ell with vinyl siding. No outbuildings survive. Now a private-looking building at White Oak Road and Shelby Street: whether it is lived in or open was not checked.',
  'The last of Junction City\'s railroad hotels.',
  'At the southeast corner of White Oak Road and Shelby Street (SR 34); look from the street. Owner and use not checked. Parking not checked.',
  [['National Register record: Rosel Hotel',NPG+'97001371']],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'old-taylor-distillery-millville':'The Park Service point for the distillery district; the castle is beside McCracken Pike.',
 'offutt-cole-tavern-woodford':'The Park Service point at Nugents Crossroads; on the aerial the pin sits at the crossing and the tavern is one of the buildings beside it.',
 'ward-hall-georgetown':'The Park Service point for the house.',
 'scott-county-courthouse-georgetown':'The Park Service point, which falls on the crossing of Broadway and Main; the courthouse is beside it.',
 'holy-trinity-episcopal-georgetown':'The Park Service point for the church.',
 'first-african-baptist-georgetown':'The Park Service point for the church and parsonage.',
 'labrot-graham-distillery-woodford':'The Park Service point for the distillery; it falls on the visitor car park, with the old buildings round it.',
 'munford-inn-munfordville':'The Park Service point for the inn on Washington Street.',
 'munfordville-presbyterian-church-lodge':'The Park Service point for the church.',
 'rosel-hotel-junction-city':'The Park Service point for the hotel.',
}
