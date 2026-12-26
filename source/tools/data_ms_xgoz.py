# December 26, 2026: Holmes County, Mississippi (batch ms_xgoz), claimed by name with tools/choose.py.
# Sources opened: National Register records and forms (Park Service), the Mississippi Historic Resources Inventory of the state
# archives (MDAH), historical markers as HMdb gives them, the county's tour page, The Forward, two Mississippi architecture blogs.
from data_b import N
def L(t,u): return [t,u]
def H(i): return L('State inventory record (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%s&view=facts&y=900'%i)
BATCH={'key':'ms_xgoz','label':'Holmes County, Mississippi: Lexington, Durant, Tchula, West and the country between','added':'2026-12-26 16:20'}

PLACES=[
N('durant-depot-ms','Durant depot (Illinois Central)','Durant','ms','rail','standing',33.07382,-89.85320,'exact','public','drive','stations','1909',
'The Illinois Central built this brick depot in 1909 to replace a two-story wooden one that burned. It is two long buildings joined by a covered breezeway, one for passengers and offices and one for freight. '
'The rail yard\'s shop and roundhouse were taken down in the 1960s. The City of Durant bought the depot in 2009, and its historic preservation commission has worked to restore it.',
look='Red Spanish tile roofs, curved brick gables and the old freight doors. The 2016 National Register form says most windows are original and the wooden floors, walls and doors survive inside. State photographs from 2012 show some windows boarded.',
accn='In the middle of town where Mulberry Street (Highway 12) crosses the tracks; look from the street. Owned by the City of Durant (2016 form). Whether it is open inside now was not checked. Do not walk on the tracks.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/15000988'),H(14326),L('Help Save the Durant Depot (2013)','https://misspreservation.com/2013/02/14/help-save-the-durant-depot/')],
brick='yes',bcol='red',arch='Frank D. Chase',archw='National Register form: planned by Illinois Central architect Frank Davis Chase',stars='3'),

N('castalian-springs-hotel-durant-ms','Castalian Springs hotel','Durant','ms','hotel','standing',33.07207,-89.90457,'exact','view','drive','hotels','c. 1900',
'Mineral springs made this a health resort before the Civil War. A girls\' boarding school was organised here in 1854, and wounded soldiers from Shiloh were treated here in 1862. '
'The long two-story hotel that stands now dates from about 1900. A state marker calls the grounds a Y.M.C.A. camp; a 2023 report says they are now Castalian Springs Retreat, a Christian retreat and campground.',
look='A very long white wooden hotel with porches on both floors running round it, set on a wide lawn (state photographs, 2009). The interior was not checked.',
accn='Private grounds on Castalian Springs Road, about three miles west of Durant. Ask at the retreat before going in; do not walk the grounds without leave. Whether the hotel can be seen from the road was not checked.',
links=[H(14332),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=140831')],
brick='no',stars='4'),

N('acona-church-school-ms','Acona Church and school','Acona','ms','worship','standing',33.26860,-90.01970,'exact','view','drive','cemeteries','c. 1874; 1903',
'Acona Church was put up after land was bought for it in 1874, with lumber shipped by rail from Tennessee. It has two floors: the church below, and above it the hall of the local Grange, a farmers\' society. '
'The National Register form calls a church and lodge hall in one building a type once common in rural Mississippi and now rare. A two-room school was built behind it in 1903 and later served as a community centre.',
look='A two-story white wooden church with porches on both floors and an outside stair to the upper hall; colored glass in the upper sashes of the church windows; the L-shaped school; and the cemetery behind. The school was run down when listed in 2002; state photographs from June 2025 show it painted white and well roofed.',
accn='On the south side of Highway 17 at Acona, about 12 miles north of Lexington. Church property with a cemetery still in use: look from the road, and ask the church before going closer. Service times not found.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/02000210'),H(33816),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=219764')],
brick='no',builder='John Hamilton',archw='Historical marker: the church was erected by John Hamilton',stars='3'),

N('franklin-presbyterian-church-ms','Franklin Presbyterian Church','Franklin','ms','worship','standing',33.03330,-89.99490,'exact','view','drive','cemeteries','c. 1850',
'A small Greek Revival country church of about 1850. In the Civil War, on January 2, 1865, a Confederate brigade attacked the rear guard of a Union raiding column here; the Union troops included the 2nd U.S. Colored Cavalry, recruited in Mississippi. '
'The Confederates could not break them and gave up the chase.',
look='A plain one-story wooden church with a gabled front and two front doors, with its cemetery near by. State photographs from 2009 show the siding stripped to bare boards. Its present state and the interior were not checked.',
accn='At Franklin, near Highway 17 and State Park Road, south of Lexington; the battle marker stands at that junction. Church or private property: look from the road.',
links=[H(14416),L('Battle marker (HMdb)','https://www.hmdb.org/m.asp?m=140860')],
brick='no',stars='2'),

N('lexington-square-ms','Lexington courthouse square','Lexington','ms','town','standing',33.11212,-90.05310,'area','public','drive','','1890s–1920s',
'Lexington was laid out to be the seat of Holmes County, with the courthouse on high ground in the middle of a square. Most of the brick stores round it went up in a boom from the mid-1890s to the late 1920s. '
'The preacher Charles H. Mason began preaching on the courthouse steps in 1897, the start of what became the Church of God in Christ.',
look='One and two story storefronts in brick and stucco on all sides of the courthouse, many with parapets and cast-iron posts, and the three-story Rayner Building with its name and 1915 above the top windows. The courthouse and the Masonic Temple have their own pins.',
accn='Public streets and sidewalks. Street parking round the square was not checked.',
links=[L('National Register district record','https://npgallery.nps.gov/AssetDetail/NRIS/01000754'),L('Preservation in Mississippi: Lexington','https://misspreservation.com/2009/08/04/to-lexington-miss-and-back/'),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=140839')],
brick='some',stars='3'),

N('temple-beth-el-lexington-ms','Temple Beth El','Lexington','ms','worship','standing',33.11232,-90.05808,'exact','view','drive','','1905',
'Lexington was the smallest town in Mississippi to keep up a synagogue for generations. The congregation organised in 1904 and built this white wooden temple the next year. '
'As members moved away it dwindled, and it held its last scheduled service in September 2009.',
look='A one-story wooden building with a gabled front, an arched porch lined with pressed metal, a round window with a six-pointed star above, and stained glass windows down the sides. In 2001 the pews, the ark and the stained glass doors were all inside; what is there now was not checked.',
accn='At 301 Spring Street; look from the sidewalk. No opening times were found.',
links=[L('National Register district record','https://npgallery.nps.gov/AssetDetail/NRIS/01000754'),H(14378),L('The Forward (2009): the last Yom Kippur','https://forward.com/news/114913/a-final-yom-kippur-in-the-delta-for-mississippi-co/')],
brick='no',stars='3'),

N('holmes-county-old-jail-lexington-ms','Old Holmes County Jail','Lexington','ms','jail','standing',33.11210,-90.05480,'exact','view','drive','','1936',
'The county jail of 1936, built with Public Works Administration money and designed by N. W. Overstreet and A. H. Town of Jackson. It cost $24,528, of which the federal agency paid $10,000. '
'The county put up a new jail in 1999 and 2000.',
look='A plain pale Art Moderne block with barred windows, and a rounded entrance with two round columns under the words COUNTY JAIL (state photographs, 2009).',
accn='At 113 West China Street; look from the street. Present use was not checked, and nothing says it can be entered.',
links=[H(34558),L('Suzassippi: Holmes County Jail (2014)','https://suzassippi.blogspot.com/2014/08/holmes-county-jail.html')],
brick='no',arch='N. W. Overstreet; A. Hays Town',archw='State inventory: designed by architects N.W. Overstreet and A.H. Town',stone='COUNTY JAIL',stonew='A state inventory photograph of 2009 shows the words over the entrance',stars='3'),

N('st-marys-episcopal-lexington-ms',"St. Mary's Episcopal Church",'Lexington','ms','worship','standing',33.11710,-90.05360,'exact','view','drive','','1897–1899',
'The parish grew out of Calvary Church, organised in 1851 at a planter\'s house and built in 1852 and 1853. That property was sold in 1878 to build St. Mary\'s, which burned on Christmas Eve, 1894. '
'The members saved the bell and used it in the present wooden church, finished in 1899 (a state marker; the district form dates it 1900). The first rector and his family are buried under the chancel.',
look='A white Carpenter Gothic church with a red roof and an eight-sided corner tower with a steep spire and pointed windows. Inside, photographs and the district form show stained glass, the old pews, wooden columns and a pressed metal barrel ceiling.',
accn='At 400 Tchula Street, at the corner of Church Street; look from the street. Service times not found.',
links=[L('National Register district record','https://npgallery.nps.gov/AssetDetail/NRIS/01000754'),H(14388),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=219762')],
brick='no',stars='3'),

N('old-stagecoach-inn-lexington-ms','Old Stagecoach Inn (Lundy House)','Lexington','ms','tavern','standing',33.11290,-90.05120,'exact','view','drive','','c. 1860',
'A two-story wooden house of about 1860 a block off the courthouse square. The National Register district form says it served as a stagecoach stop before the railroad came. '
'It was enlarged and altered about 1905 and has many later additions.',
look='A two-story porch on turned posts with sawn brackets and fretwork, floor-length windows and a bay window upstairs. State photographs from 2020 show it looking empty, with shrubs grown up against it.',
accn='Private, at 106 Depot Street; look from the street.',
links=[L('National Register district record','https://npgallery.nps.gov/AssetDetail/NRIS/01000754'),H(33947)],
brick='no',stars='2'),

N('durant-old-city-hall-ms','Old Durant City Hall and Masonic Hall','Durant','ms','gov','standing',33.07515,-89.85418,'exact','view','drive','','1898; 1903',
'Built in 1898 to hold both the city hall and the hall of Castalian Masonic Lodge No. 139. Its cornerstone says it was rebuilt in 1903.',
look='A two-story red brick front with a row of arched windows, pedimented doorways at the ends, and MASONIC HALL and CITY HALL set into the brickwork. State photographs from 2017 show rooms inside stripped to bare brick and studs.',
accn='At the northeast corner of Jackson and Mulberry Streets; look from the street. Present use and owner were not checked.',
links=[H(14321)],
brick='yes',bcol='red',stone='Rebuilt 1903.',stonew='The state inventory quotes the cornerstone',stars='2'),

N('durant-methodist-church-ms','Durant First United Methodist Church','Durant','ms','worship','standing',33.07720,-89.85600,'exact','view','drive','','1871; 1915',
'The state inventory dates the church to 1871, with a remodelling in 1915.',
look='A red brick church that looks like a small castle: two towers with battlements, stepped gables edged in white, and a half-round window in the front (state photographs, 2015). The interior was not checked.',
accn='At 201 West Madison Street; look from the street. Service times not found.',
links=[H(14324)],
brick='yes',bcol='red',stars='3'),

N('tchula-methodist-church-ms','Tchula Methodist Church','Tchula','ms','worship','standing',33.18050,-90.21880,'exact','view','drive','','c. 1930',
'A brick church of about 1930 on Main Street, in what the state inventory calls a Mission and Spanish Colonial Revival style.',
look='A tall front with a curved, scalloped gable outlined in white, over a porch reached by two flights of steps that climb from either side (state photographs, 2008). The interior was not checked.',
accn='On Main Street; look from the street. Whether services are still held here was not checked.',
links=[H(14441)],
brick='yes',stars='3'),

N('west-town-ms','West, old railroad town','West','ms','town','standing',33.19637,-89.77831,'area','public','drive','','1871; 1880s–1930s',
'West Station began in 1859 as a stop on the railroad and was incorporated in 1871. It supplied the farms round about until the paving of Highway 51 in 1935 let people shop farther off. '
'The National Register listed its old stores, churches and houses as a district in 1993.',
look='Two blocks of one-story brick stores facing the tracks on Front Street, among them the 1911 Alexander Brock Store with its name on the parapet. Up the hill are the white wooden Methodist church of 1885, with pointed windows and bracketed eaves, and the two-story brick Masonic Hall of about 1925. Which stores still stand was not checked one by one.',
accn='Public streets; the buildings are private or church property. Look from the street.',
links=[L('National Register district record','https://npgallery.nps.gov/AssetDetail/NRIS/93000646'),H(14476),H(14469)],
brick='some',stars='2'),

N('goodman-rosenwald-school-ms','Goodman School (Rosenwald school)','Goodman','ms','school','standing',32.96592,-89.91838,'exact','view','drive','','1921 or c. 1940',
'A school for Black children in the Goodman and Pickens area. A state marker says it was built in 1921 with help from the Rosenwald Fund, with most of the $4,000 cost raised by local Black residents; the state inventory dates the building to about 1940. '
'It closed as a school in 1965, housed Head Start from 1967 to the early 1980s, and has since been a community centre.',
look='A one-story sided building with a gabled roof, raised on brick piers (state photographs, 2023).',
accn='On Church Street, west of Highway 51; the marker stands at the corner of the highway and Church Street. Community property: look from the street.',
links=[H(39211),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=219758')],
brick='no',stars='2'),
]
PIN_NOTES={
'durant-depot-ms':'The pin is on the long tiled roof beside the tracks.',
'castalian-springs-hotel-durant-ms':'The pin is on the long hotel roof, seen on the satellite picture.',
'acona-church-school-ms':'The pin is on the church; the L-shaped school is to the southwest.',
'franklin-presbyterian-church-ms':'The pin is on a metal-roofed building at the state inventory point, taken to be the church.',
'lexington-square-ms':'The pin marks the south side of the square.',
'temple-beth-el-lexington-ms':'The pin is at the address on Spring Street, on the roof there.',
'holmes-county-old-jail-lexington-ms':'The pin is the state inventory point, on a building on West China Street.',
'st-marys-episcopal-lexington-ms':'The pin is on the red roof.',
'old-stagecoach-inn-lexington-ms':'The pin is on the house at the state inventory point.',
'durant-old-city-hall-ms':'The pin is on the building at the northeast corner of Jackson and Mulberry Streets.',
'durant-methodist-church-ms':'The pin is on the church roof.',
'tchula-methodist-church-ms':'The pin is on the red roof at the state inventory point.',
'west-town-ms':'The pin marks the row of stores on Front Street.',
'goodman-rosenwald-school-ms':'The pin is on the school roof at the state inventory point.',
}
