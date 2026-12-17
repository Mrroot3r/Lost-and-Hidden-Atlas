# Endicott, Johnson City and the rest of Broome County, New York, outside Binghamton: National Register listings the Atlas
# did not yet have. Johnson City: the Goodwill Theatre and the 1899 firehouse beside it, Your Home Library, the
# Endicott-Johnson Victory Factory (now Victory Lofts) and the Johnson City Historic District. Endicott: the 1936 post office,
# Riverside Cemetery and the West Endicott Hose Company. Vestal and Endwell: the Drovers Inn and Rounds house, and the
# Patterson-Hooper family cemetery. Conklin's "castle" town hall, the Cyrus Gates Farmstead in Maine, the Henry Whitney
# House and Grace Episcopal Church in Whitney Point, the Harpursville Methodist church, and in Windsor the Hotchkiss
# "Old Stone House" and the village district.
# Read from Wikipedia, the National Register records and two Register forms, the Goodwill Theatre's own page, Your Home
# Library's own pages, Clio, the Historical Marker Database, WICZ, the Central New York Business Journal, the Press &
# Sun-Bulletin (via AOL), Waymarking and a 2023 survey of Riverside Cemetery for the Union Presbyterian Church.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'ejvb_ymap','label':'Endicott, Johnson City and Broome County, New York','added':'2026-12-17 16:42'}

PLACES=[
N('goodwill-theatre-johnson-city','Goodwill Theatre and the 1899 firehouse','Johnson City','cny','civic','standing',42.11394,-75.95511,'exact','open','walk','','1899–1920',
  'George F. Johnson of the Endicott-Johnson shoe company paid for this theatre in 1920 as a gift to the shoe workers and the people of the village: a vaudeville house that held company minstrel shows, boxing matches, travelling shows and concerts, then films until 1960. It fell derelict and passed to Goodwill Theatre, Inc. in 2002 (the group\'s page says it was donated; Visit Binghamton says it came through a tax sale), and has been stabilized and cleaned out since, with an 850-seat hall the goal. Next door at 48 Willow Street stands the Romanesque village hall and central fire station of 1899, partly paid for by the Lestershire Boot Company, E-J\'s forerunner; it held fire engines, a firemen\'s club with a gym and bowling lanes, and village offices until 1979, then became apartments, and the theatre group bought it in 2006.',
  look='A three-story steel-framed theatre faced with red brick, cut limestone and marble in the Neoclassical style (Wikipedia; the theatre\'s own page calls it Renaissance Revival); the theatre group says many windows were bricked in during the stabilization and the inside still shows plaster damage. The 1899 firehouse beside it opened in October 2007 as the 150-seat Schorr Family Firehouse Stage, with new roof, sills and upper windows.',
  hook='George F. Johnson\'s gift theatre for his shoe workers, coming back to life beside the old village firehouse.',
  accn='Owned by Goodwill Theatre, Inc., 36 and 48 Willow Street, a block south of Main Street. Shows are held in the Firehouse Stage; the theatre\'s page says the big hall is open for public tours, but gives no times. On-street parking.',
  links=[W('Goodwill Theatre'), NR('99001655','Goodwill Theatre'), ['Goodwill Theatre: the project','https://goodwilltheatre.org/?p=453']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='?',
  arch='Lacey, Schenck & Cummings', builder='William H. Lane',
  archw='National Register record (architects Lacey, Schenck & Cummings); the Goodwill Theatre\'s own page: architect Sanford O. Lacey, builder William H. Lane; the 1899 firehouse by Sullivan and Badgley Builders'),

N('your-home-library-johnson-city','Your Home Library (the Brigham homestead)','Johnson City','cny','civic','standing',42.11328,-75.94924,'exact','open','walk','','1885–1920',
  'Elijah Brigham built a farmhouse here in 1850; in 1885 it was replaced by a finer house of brick, which the library says came from the nearby Brigham Brick Yard. Harry L. Johnson, brother of George F. Johnson of Endicott-Johnson, made it the village library in March 1917, and a large wing was added in 1920 for a children\'s room, dining rooms and kitchen.',
  look='A two-and-a-half-story Late Victorian house of brick on a stone foundation, with concrete and cast stone water tables, sills, lintels and bands, projecting and recessed pavilions, a many-gabled roof, and a turret with a conical roof and a tall weathervane; the 1920 wing is at one side. Still a public library, so the inside can be seen in opening hours.',
  hook='A Victorian brickyard owner\'s house, given to Johnson City as its library by the shoe company\'s family.',
  accn='Your Home Public Library, 107 Main Street, Johnson City. Hours from the library\'s own website.',
  links=[W('Your Home Library'), NR('05001138','Your Home Library'), ['Your Home Public Library: history','https://www.yhpl.org/about/history/']],
  conf=None, th=None, thn=None, brick='?', hours='Monday to Thursday 9 a.m. to 7 p.m.; Friday 9 a.m. to 5 p.m.; Saturday 10 a.m. to 2 p.m.; closed Sunday',
  arch='Truman I. Lacey', archw='National Register record: architect Lacey, T.I.'),

N('ej-victory-factory-johnson-city','Endicott-Johnson Victory Factory (Victory Lofts)','Johnson City','cny','industry','standing',42.11561,-75.95163,'exact','view','walk','','1919–1920',
  'The Endicott-Johnson Shoe Company built this 275,000-square-foot factory in two stages in 1919 and 1920 and named it for the victory of the First World War; E-J made nearly all the U.S. Army\'s footwear in both world wars, and by the 1920s about 20,000 people worked in its factories. The factory closed and stood empty for more than 40 years; Broome County owned it and many expected it to be pulled down. Paulus Development bought it in 2020, and it reopened as Victory Lofts, 156 apartments with shops, with a ribbon cutting on November 30, 2023.',
  look='A massive white factory building a block off Main Street, now apartments, with a wall sign inside its public area telling the building\'s history (Press & Sun-Bulletin, 2023). Several other E-J buildings stand nearby in the Johnson City Historic District.',
  hook='The shoe factory named for 1918, empty for forty years and saved from the wrecking ball.',
  accn='Privately owned apartments at 59 Lester Avenue. Look from the street; the commercial space is open only to its tenants\' customers.',
  links=[W('Endicott Johnson Corporation'), ['Central New York Business Journal: work begins on the Victory factory','https://cnybj.com/work-begins-to-renovate-the-former-endicott-johnson-victory-shoe-factory'], ['Press & Sun-Bulletin via AOL: Victory Lofts (2023)','https://www.aol.com/victory-lofts-broome-county-jewel-103339914.html']],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Thompson & Binger', archw='Central New York Business Journal: built by Thompson & Binger, Inc., of Syracuse and New York City'),

N('johnson-city-historic-district','Johnson City Historic District','Johnson City','cny','town','standing',42.11417,-75.95389,'area','public','walk','','about 1888–1966',
  'The core of the shoe town once called Lestershire, where the Lester Brothers moved their boot works in 1890 and Endicott-Johnson grew; the district holds 183 contributing buildings put up between about 1888 and 1966. Besides the Goodwill Theatre, the post office and Your Home Library, it takes in E-J\'s Victory Factory (1919–1920), the Pioneer Annex (1916), the Jigger Factory (1926), the Sunrise Building (1929), the New Toe Box Factory (1914), the company firehouse (1916) and medical building (1918), the Eagle Felt Mill (1898), the Ansco factory and gate house (1947), the village hall and fire station (1899), St. James Catholic Church, the Sarah Jane Johnson Methodist Church (1927) and commercial blocks such as the Tacoma (1892) and Dawson (1898–1899) blocks.',
  look='Romanesque, Gothic, Colonial Revival and Streamline Moderne buildings along Main Street, Willow Street and Lester Avenue, with the old shoe factories to the north of Main; the 1950 Red Robin Diner is in the district too. The 1934 post office at 307 Main Street has a mural by Frederic Charles Knight inside. The pin stands for the district as a whole.',
  hook='Walk the streets the shoe company built.',
  accn='Public streets and sidewalks of the Village of Johnson City (the pin is on a private building and stands for the district); generally Corless Avenue, Arch Street, Main Street, Lester Avenue and Helen Drive (Register record). Most buildings are private: look from the sidewalk.',
  links=[W('Johnson City Historic District'), NR('11000593','Johnson City Historic District'), W('United States Post Office (Johnson City, New York)')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart=['goodwill-theatre-johnson-city: one building inside the district, listed on its own','your-home-library-johnson-city: one building inside the district, listed on its own','ej-victory-factory-johnson-city: one factory inside the district','square-deal-arch-johnson-city: the arch over Main Street at the east end, listed on its own']),

N('endicott-post-office','U.S. Post Office, Endicott','Endicott','cny','civic','standing',42.10037,-76.04833,'exact','open','walk','','1936–1938',
  'Built in 1936 to designs by Walter Whitlack, a consulting architect for the Treasury\'s Office of the Supervising Architect. Inside hangs Douglass Crockwell\'s 1938 mural "Excavating for the Ideal Factory", a scene from the shoe town\'s own beginnings: E-J\'s first Endicott factory of 1901 was the Ideal.',
  look='A one-story, nine-bay Colonial Revival building with a steel frame, faced with cream-colored brick on a raised granite-clad foundation. The mural is in the public lobby; still a working post office.',
  hook='A New Deal mural of the digging of the shoe company\'s first Endicott factory.',
  accn='A working U.S. Postal Service office at 200 Washington Avenue. The lobby is open in post office hours, which were not checked.',
  links=[W('United States Post Office (Endicott, New York)'), NR('88002498','US Post Office--Endicott')],
  conf=None, th=None, thn=None, brick='no', bcol='buff', hours='?',
  arch='Walter Whitlack', archw='National Register record (Whitlack, Walter) and Wikipedia'),

N('riverside-cemetery-endicott','Riverside Cemetery (Old Union burying ground)','Endicott','cny','burial','standing',42.09363,-76.05871,'site','public','walk','cemeteries','1791',
  'Laid out in 1791 beside the log meeting house of a Dutch Reformed congregation in the old village of Union; the first burial was Mary J. Fitch, who died on June 13, 1792, and the ground passed in 1819 to the Presbyterian church of Union, which still owns it. The Revolutionary brothers Joshua and John Mersereau lie here; Joshua, born on Staten Island in 1728, was part of the Mersereau spy ring during the Revolution and later a judge in Tioga County. About 6,000 people are buried on its nine acres.',
  look='About 250 gravestones in the old section: slate, limestone and fieldstone markers, many cut by Jonas W. Stewart of New Hampshire, the "coffin man", whose stones carry a carved coffin and willow, and later marble and granite obelisks and pedestal tombs. A 2023 survey counted 118 broken stones. The marker at Vestal Avenue and South Street gives the founding as 1792.',
  hook='The "coffin man" stones over a Revolutionary spy.',
  accn='Owned and operated by Union Presbyterian Church (Wikipedia), a private cemetery at 400 Vestal Avenue, between Vestal Avenue, River Terrace and Mersereau Avenue. Visiting hours were not found; walk the drives with respect and park on the street.',
  links=[W('Riverside Cemetery (Endicott, New York)'), NR('04000824','Riverside Cemetery'), ['Union Presbyterian Church: Riverside Cemetery survey (2023)','https://upcendicott.org/s/Riverside-Cemetery_report.pdf'], ['Historical Marker Database: Riverside Cemetery','https://www.hmdb.org/m.asp?m=141694']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('west-endicott-hose-company-1','West Endicott Hose Company No. 1','West Endicott','cny','civic','standing',42.09897,-76.07382,'exact','view','walk','','1926–1927',
  'When Endicott-Johnson laid out West Endicott for its workers from 1919, George F. Johnson put homes before factories, and a volunteer fire company was formed on March 2, 1921. E-J built it this firehouse from January 1926 as part of the Square Deal: fire trucks and firemen\'s quarters, and for the neighbourhood a bowling alley, a pool and billiard room, a dance hall and a gymnasium, given on condition that it be used by the community.',
  look='A three-story steel-framed building, five bays by twelve, faced with darker red brick with raked joints and cast stone; porches on the second and third floors on brick piers, and a patterned band of dark red brick and cast stone between the floors. The windows are vinyl and the truck doors new; the four bowling alleys in the basement were taken out in 1988.',
  hook='A fire station with a dance hall upstairs, built by a shoe company.',
  accn='A working volunteer fire station at 113 North Page Avenue, about 100 m north of the West Endicott Park carousel. Look from the street and keep the apron clear.',
  links=[W('West Endicott Hose Company No. 1'), NR('13000625','West Endicott Hose Company No. 1'), ['National Register form: West Endicott Hose Company No. 1','https://npgallery.nps.gov/GetAsset/8d20b9ba-9dcd-4816-8a00-87321f975e69']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  builder='Booth and Detrick', archw='Register form: Architect/Builder "Booth and Detrick, builders"'),

N('drovers-inn-vestal','Drovers Inn and the Rounds house','Vestal','cny','hotel','standing',42.0895,-76.05416,'exact','view','drive','','1844–1912',
  'John and Jacob Rounds had Ransom Baty Sr. build this inn in 1844 to replace their father\'s Rounds Turnpike Tavern (WICZ says the tavern opened in 1821); it opened in March 1845 with a ball in the second-floor ballroom for President Polk\'s inauguration. Drovers driving livestock from Pennsylvania stopped here before the Rounds family ferried them over the Susquehanna to Union. From 1855 it was Jacob Rounds\'s home, and the family kept it until 1931; it has since been a funeral home, apartments, two restaurants and a portrait studio. Across the corner, Fayette L. Rounds, first stationmaster of the 1881 Lackawanna depot, built a Queen Anne house in 1895 to designs by T. I. Lacey & Sons, and added its tower in 1912.',
  look='The inn: a two-and-a-half-story Greek Revival frame building with elaborate Victorian trim added about 1880. The Rounds house at 301 North Main Street, facing Pumphouse Road, has an engaged tower with a bell-cast roof. Both are businesses (a portrait studio and an orthodontist\'s office in the sources read); interiors not checked.',
  hook='A drovers\' tavern that opened with a ball for President Polk.',
  accn='Private businesses at 2 Pumphouse Road and 301 North Main Street, by the Vestal end of the river bridge to Endicott. A Pomeroy Foundation marker stands at the inn. Look from the road.',
  links=[W('Drovers Inn and Round Family Residence'), NR('10000222','Drovers Inn and Round Family Residence'), ['Clio: Drovers Inn','https://www.theclio.com/entry/15139'], ['Clio: Rounds House','https://www.theclio.com/entry/15143'], ['WICZ: Drovers Inn, a snapshot of Vestal\'s past','https://wicz.com/story/37067259/drovers-inn-a-snapshot-of-vestals-past']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Truman I. Lacey', builder='Ransom Baty Sr.', archw='National Register record (Baty, Ransome, Sr.; Lacey, Truman I.); Clio: the inn built by Ransom Baty Sr., the Rounds house designed by T.I. Lacey & Sons'),

N('patterson-hooper-cemetery-endwell','Patterson-Hooper Family Cemetery','Endwell','cny','burial','standing',42.10895,-76.00692,'site','view','drive','cemeteries','1800–1910',
  'The burying ground of the Amos Patterson farm, whose house, Washingtonian Hall, stands nearby. The first burials were in 1800 and 1804, and the last in 1910, most of them before 1850.',
  look='A single large obelisk in the middle of the plot remembers members of the Patterson family, among the older stones round it. What can be seen from the road was not checked.',
  hook='',
  accn='On River Road, Endwell (Register record). Who owns it and whether visitors may walk in was not found: look from the road.',
  links=[W('Patterson-Hooper Family Cemetery'), NR('08000447','Patterson--Hooper Family Cemetery')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='washingtonian-hall-endwell-ny: the Patterson family\'s house, listed on its own; this is the family burying ground'),

N('conklin-town-hall','Conklin Town Hall (the Corby castle)','Conklin','cny','civic','standing',42.04943,-75.80558,'exact','view','drive','','1900s–1944',
  'Alpheus Corby, a farmer and artist, built this castle as a house for his wife Anna after a trip to England (Wikipedia and the Register give 1908; WICZ says 1900). Both had died by 1918; in the 1920s Carol McKinstry made it the Valentino Memorial Church of Psychic Fellowship, and George F. Johnson later ran it for two years as a children\'s home. Johnson gave it to the town in 1944, on condition that it stay in community use, and it has been the town hall since.',
  look='A white house of concrete block cast and painted to look like stone, with a three-story square tower. Floods in 2006 and 2011 damaged it, and the town has sought grants to restore it (WICZ). Interior not checked.',
  hook='A homemade concrete castle where a medium took dictation from Rudolph Valentino.',
  accn='Town of Conklin offices, 1271 Conklin Road. Look from the road; the hall is open on town business, hours not checked.',
  links=[W('Conklin Town Hall'), NR('06001146','Conklin Town Hall'), ['WICZ: The Conklin Castle','https://wicz.com/story/37515465/the-conklin-castle-home-to-a-cast-of-characters']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Alpheus Corby', archw='National Register record: architect Corby, Alpheus'),

N('cyrus-gates-farmstead-maine','Cyrus Gates Farmstead','Maine','cny','landmark','standing',42.24777,-76.04563,'site','view','drive','','1848',
  'The farm of Cyrus Gates, a mapmaker for New York State, and his wife Arabella, outspoken abolitionists. Family tradition, set down by their great-granddaughter Louise Gates-Gunsalus, says the house was a station on the Underground Railroad from 1848 to 1865; Margaret "Marge" Cruiser, a 16-year-old who had escaped slavery, stayed with the family for the rest of her life and is buried beside the house.',
  look='A Greek Revival farmhouse of 1848 with farm buildings and a small cemetery next to the house. Wikipedia, after the historian Milton Sernett, describes a hiding space about 20 by 10 feet in the attic of the south wing, reached by a panel in a bedroom closet whose leather thong survives. A private home: interior not open.',
  hook='An Underground Railroad farm where one freedom seeker stayed for good.',
  accn='A private single-family home at 10-17 Old Nanticoke Road, Maine (Register record, Waymarking). Look from the road only.',
  links=[W('Cyrus Gates Farmstead'), NR('98001549','Gates, Cyrus, Farmstead'), ['Waymarking: Cyrus Gates Farmstead','https://www.waymarking.com/waymarks/WMNJWW_Gates_Cyrus_Farmstead_Maine_NY']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('henry-whitney-house-whitney-point','Henry Whitney House','Whitney Point','cny','landmark','standing',42.32568,-75.9563,'exact','view','drive','','1855',
  'Henry Whitney, of the family the village is named for, built this Italianate farmhouse in 1855 on a farm of up to 220 acres that stayed in use until 1968. The fields have since been sold and built over, leaving the house as the last of the farm.',
  look='A two-story clapboard house of two hipped-roof blocks with deep eaves and a round-arched front doorway; the veranda was replaced on its old footprint, but the front steps keep a pair of carved stone posts showing farm scenes, which the Register form calls extremely unusual. Inside are Greek Revival eared window mouldings.',
  hook='Farm scenes carved in stone at the foot of the front steps.',
  accn='A private house at 2835 Hickory Street (County Route 79). Look from the street.',
  links=[NR('100000752','Whitney, Henry, House'), ['National Register form: Henry Whitney House','https://npgallery.nps.gov/GetAsset/ca8a4c7d-00e5-4949-8949-c10dc29a6bfb']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('grace-episcopal-whitney-point','Grace Episcopal Church, Whitney Point','Whitney Point','cny','worship','standing',42.32959,-75.96997,'area','view','drive','','1871',
  'A small wood-framed church built in 1871 in the High Victorian Gothic style, to designs credited to J. I. Greene & Son. A final service was held on April 6, 2013 (Wikipedia); what has become of it since was not found.',
  look='A three-stage entrance tower topped by a spire and a small wooden cross. Interior not checked.',
  hook='',
  accn='At 2624 Main Street (Register record). Its present owner and use were not found: look from the street.',
  links=[W('Grace Episcopal Church (Whitney Point, New York)'), NR('98001113','Grace Episcopal Church')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='J. I. Greene & Son', archw='National Register record: architect Greene, J.I. & Son'),

N('harpursville-methodist-church','Harpursville United Methodist Church','Harpursville','scho','worship','standing',42.17814,-75.62401,'site','view','drive','','1920',
  'A small T-shaped Gothic Revival church built in 1920, listed on the National Register in 2006.',
  look='Foundation, lower walls and entrance tower of stone, with the upper walls of wood framing covered in stucco. Interior not checked.',
  hook='',
  accn='On NY 79 in Harpursville (Register record). Service times were not found; look from the road.',
  links=[W('Harpursville United Methodist Church'), NR('05001532','Harpursville United Methodist Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('hotchkiss-house-windsor','Jedediah Hotchkiss House (Old Stone House)','Windsor','scho','landmark','standing',42.07032,-75.63206,'site','view','drive','','about 1823',
  'A two-story house of roughly squared creek stone and fieldstone built about 1823, the birthplace of Jedediah Hotchkiss (1828–1899), teacher and Civil War mapmaker and topographer.',
  look='Stone walls under a gable roof, in the Federal style. Interior not checked.',
  hook='The fieldstone birthplace of a Civil War mapmaker.',
  accn='At 10 Chestnut Street, Windsor (Register record). No source read says it is open to visitors: look from the street.',
  links=[W('Jedediah Hotchkiss House'), NR('82003348','Hotchkiss, Jedediah, House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('windsor-village-historic-district','Windsor Village Historic District','Windsor','scho','town','standing',42.0775,-75.64417,'area','public','walk','','about 1810–1920',
  'The core of Windsor\'s business district and its older residential streets: 70 contributing buildings, the oldest from about 1810, with the village green, the village cemetery and a bandstand.',
  look='Main Street\'s shops and the houses of College Avenue and Academy, Chapel, Church, Dewey and Elm streets, round the green with its bandstand. The pin stands for the district as a whole.',
  hook='',
  accn='Public streets of the Village of Windsor and its village green (Wikipedia); the pin stands for the district, not for one owner\'s land. Houses are private: look from the street.',
  links=[W('Windsor Village Historic District (Windsor, New York)'), NR('80002593','Windsor Village Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'goodwill-theatre-johnson-city':'OpenStreetMap building for Goodwill Theatre Inc, 36 Willow Street; the leaf-off aerial shows it on a large white-roofed building on Willow Street with a parking lot to the west.',
 'your-home-library-johnson-city':'OpenStreetMap library point, 107 Main Street (an OpenStreetMap building tagged heritage lies 11 m away); the aerial shows it on a mid-sized building on the north side of Main Street beside a parking lot.',
 'ej-victory-factory-johnson-city':'OpenStreetMap building mapped as Victory Factory, 59 Lester Avenue; the aerial shows it on the long white-roofed factory beside the railroad.',
 'johnson-city-historic-district':'Wikipedia coordinate for the district; the aerial shows it on a white-roofed commercial building in the downtown blocks, and it stands for the district as a whole.',
 'endicott-post-office':'OpenStreetMap post office point, 200 Washington Avenue; the aerial shows it on a flat-roofed building at a downtown corner.',
 'riverside-cemetery-endicott':'OpenStreetMap cemetery area named Riverside Cemetery; the aerial shows it in the middle of the burial ground, among rows of stones and drives.',
 'west-endicott-hose-company-1':'OpenStreetMap fire station, 113 North Page Avenue; the aerial shows it on a large flat-roofed building on the block north of the park.',
 'drovers-inn-vestal':'Address lookup of 2 Pumphouse Road (Clio gives a point about 30 m away); the aerial shows it on a large house with a parking lot, and a second large house just to the south, the Rounds house.',
 'patterson-hooper-cemetery-endwell':'OpenStreetMap cemetery mapped as Patterson-Hooper Family Cemetery, close to the Wikipedia point; the aerial shows woods above the river beside a small building, and the graves cannot be picked out.',
 'conklin-town-hall':'OpenStreetMap town hall, 1271 Conklin Road; the aerial shows it on a large white building with a parking lot east of the road.',
 'cyrus-gates-farmstead-maine':'Waymarking coordinate for the farmstead (the Wikipedia point is about 600 m east); the aerial shows it on a house beside a pond off Old Nanticoke Road. Which building is the 1848 house was not settled.',
 'henry-whitney-house-whitney-point':'Address lookup of 2835 Hickory Street, matching the Register list point; the aerial shows it on a house on the north-east side of the road.',
 'grace-episcopal-whitney-point':'Address lookup of 2624 Main Street; the aerial shows a row of small buildings below the river levee, and the Wikipedia point is 110 m east; the church itself was not picked out, so the pin is for the area.',
 'harpursville-methodist-church':'Moved 37 m from the Wikipedia point, which fell on the road, onto the gabled building just east of it at the crossroads; that this is the church was judged from the aerial alone.',
 'hotchkiss-house-windsor':'Address lookup of 10 Chestnut Street (the Wikipedia point is about 80 m away); the aerial shows it on a small house on the east side of the road at the edge of woods.',
 'windsor-village-historic-district':'Wikipedia coordinate for the district; the aerial shows a tree-shaded green with a ball field beside the village streets, and it stands for the district as a whole.',
}
