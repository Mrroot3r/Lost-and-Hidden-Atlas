#!/usr/bin/env python3
# Pearl River County, Mississippi (Poplarville, Picayune and the country around), batch ms_wutt, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages, survey
# photographs and the National Register nomination for the Shaw Homestead), the Picayune Item, the Mississippi Gulf
# Coast National Heritage Area, the Historical Marker Database and Preservation in Mississippi. Every pin was looked
# at on an aerial picture (Esri).
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)

BATCH={'key':'ms_wutt','label':'Mississippi: Pearl River County','added':'2026-12-27 12:11'}

PLACES=[
N('shaw-homestead-poplarville','Shaw Homestead','Poplarville','ms','farm','standing',30.69745,-89.35021,'exact','ask','drive','','1880s',
'A Piney Woods farm that stopped in 1969. Bernard Dedeaux built the log house in the 1880s as two cabins, Jules Ladner '
'made it into a dogtrot, and Ladner’s daughter Melvina and her husband Gilbert Shaw raised sheep and worked timber here. '
'Melvina Shaw left ahead of Hurricane Camille in August 1969 and did not come back. The Land Trust for the Mississippi '
'Coastal Plain now owns it and has restored it. It is on the National Register of Historic Places.',
look='A dogtrot house of pine logs with a brick chimney, porches front and back and a metal roof, a detached kitchen '
'behind it, a smoke house, a jar house and a corn crib. The tractor shed with a grist mill was rebuilt in 2017. A 2019 '
'newspaper visit found the kitchen table still set as it was left in 1969.',
accn='1214 Barth Road, in the Barth community. Owned by the Land Trust for the Mississippi Coastal Plain. You need an '
'appointment with the Land Trust to visit; it also holds open days. Do not go in without one.',
links=[MD(38645),L('National Register nomination form','https://www.apps.mdah.ms.gov/nom/prop/38645.pdf'),
L('Mississippi Gulf Coast National Heritage Area: The Shaw Homestead','https://msgulfcoastheritage.ms.gov/historic/historic-homes/the-shaw-homestead/'),
L('Picayune Item: visitors learn about life on a Mississippi farm (2019)','https://picayuneitem.com/2019/05/shaw-homestead-visitors-learn-about-life-on-a-mississippi-farm/')],
brick='some',bcol='red',stars='4'),

N('pearl-river-county-courthouse','Pearl River County Courthouse','Poplarville','ms','gov','standing',30.84332,-89.53592,'exact','view','walk','','1918–1920',
'The county’s courthouse, designed by the Meridian architect Penn Jeffries Krouse and built by Dabbs and Wetmore. Work '
'began in 1918 and was finished in 1920, at a cost of about $130,000. It replaced a courthouse of 1891–92 that stood '
'across the street. A monument to Confederate and First World War soldiers went up on the lawn in 1926.',
look='Three stories of buff brick under a red tile roof, with a portico of Ionic columns, a frieze with dentils, '
'medallions and swags, and wall plaques with oversized guttae (the small pegs of the Doric order). A state heritage page '
'describes marble interiors and specially designed light fixtures.',
accn='200 South Main Street. A working county courthouse: see it from the sidewalk; visiting hours not checked.',
links=[MD(24964),L('Mississippi Gulf Coast National Heritage Area: Pearl River Courthouse','https://msgulfcoastheritage.ms.gov/historic/sites/pearl-river-courthouse'),
L('Historical marker: The Old Courthouse','https://www.hmdb.org/m.asp?m=118386')],
arch='Penn Jeffries Krouse',builder='Dabbs & Wetmore',archw='The state inventory record.',
lego='yes',legow='The state inventory record: "wall plaques with over sized guttae".',
brick='no',bcol='buff',stars='3'),

N('old-chancery-office-poplarville','Old Chancery Clerk’s and Sheriff’s Office','Poplarville','ms','gov','standing',30.84305,-89.53627,'exact','view','walk','','1903',
'A small county building of 1903. A plaque on it names I. V. Enochs, a Poplarville farmer and carpenter, as the builder. '
'It was the chancery clerk’s office by 1915, a nurses’ home by 1925, and in 2014 held the district attorney’s office.',
look='A two-story, nearly square block of painted brick under a hipped roof, its doorway framed by tall square columns, '
'with an outside stair to the upper floor.',
accn='206 Julia Street, behind the courthouse. A county office: see it from the street.',
links=[MD(24966)],
builder='I. V. Enochs',archw='The state inventory record: a plaque on the building lists him.',
brick='no',bcol='painted',stars='2'),

N('old-pearl-river-county-hospital','Old Pearl River County Hospital','Poplarville','ms','inst','standing',30.84329,-89.53657,'exact','view','walk','','c. 1941',
'The county’s first hospital building, with a puzzle in it. A marker says the first courthouse of 1891–92 stood on '
'this block, and local histories say the Works Progress Administration remade that courthouse into the hospital. A state '
'surveyor found that the building looks like one of about 1941, with none of the marks such a remake would leave. '
'"WPA 1941" is written in the sidewalk at the door. It has been the county’s justice court since the 1990s.',
look='A long one-story building with gabled wings, a porch on square columns, a fan window over the double doors and '
'round windows in the gables. The low walls round the block look to date from the same time.',
accn='204 Julia Street. A working court building: see it from the street.',
links=[MD(24967),L('Historical marker: The Old Courthouse','https://www.hmdb.org/m.asp?m=118386')],
brick='no',bcol='maybe',stars='2'),

N('poplarville-post-office','Poplarville Post Office','Poplarville','ms','post','standing',30.84295,-89.53509,'exact','open','walk','','1941',
'Built in 1941 under the Federal Works Agency, with Louis A. Simon as supervising architect. Most small-town post '
'offices of those years are low, even-fronted one-story buildings; this one is narrow, two stories high and lopsided on '
'purpose.',
look='Red brick with its name lettered across the front, a belt course between the floors, brick lintels over the upper '
'windows and half-round vents at the roof.',
accn='301 South Main Street. A post office; lobby hours not checked.',
links=[MD(24965)],
arch='Louis A. Simon',archw='The state inventory record: designed and built under his direction.',
hours='?',brick='yes',bcol='red',stars='2'),

N('first-baptist-church-poplarville','First Baptist Church of Poplarville','Poplarville','ms','worship','standing',30.84351,-89.53492,'exact','view','walk','','1930–1931',
'The congregation dates from 1881. Its first church burned on January 26, 1930, and the members met in the courthouse '
'until this one opened on September 13, 1931. Penn Jeffries Krouse of Meridian was the architect and Louna Ernie Breland '
'and Willie Fitzhugh Breland were the builders.',
look='Gothic Revival in red brick: a tall gable over a pointed entrance up a flight of steps, pointed windows outlined '
'in concrete, brick buttresses with concrete caps and diamond patterns worked in the brick.',
accn='203 South Main Street. See it from the street; service times not checked.',
links=[MD(24972),L('Picayune Item: Old Baptist church sees changes (2015)','https://www.picayuneitem.com/?p=77603')],
arch='Penn Jeffries Krouse',builder='Louna Ernie Breland and Willie Fitzhugh Breland',archw='The state inventory record.',
brick='yes',bcol='red',stars='3'),

N('poplarville-united-methodist-church','Poplarville United Methodist Church','Poplarville','ms','worship','standing',30.83973,-89.53578,'exact','view','walk','','1906 or 1926',
'The state inventory dates this church to 1906 and says it was apparently built from plan 285 in the mail-order church '
'catalog of the architect Benjamin D. Price, with a different top to the tower. A 2015 newspaper account says instead '
'that the present building went up in 1926, after the first one burned.',
look='A Gothic church of tan brick with white gables, pointed windows with stained glass, and a corner tower with a tall '
'white spire. The newspaper says it is built of heart pine, cypress and oak.',
accn='202 Church Street. See it from the street; service times not checked.',
links=[MD(24971),L('Picayune Item: Historic church continues to inspire service (2015)','https://picayuneitem.com/?p=78024')],
arch='Benjamin D. Price',archw='The state inventory record: apparently built from his mail-order plan 285.',
brick='no',bcol='buff',stars='3'),

N('huff-hall-poplarville','Huff Hall, Pearl River Community College','Poplarville','ms','school','standing',30.84510,-89.54362,'exact','view','walk','','1919',
'One of the buildings of the Pearl River County Agricultural High School, which opened in 1909 and grew into the '
'community college. It was named a Mississippi Landmark in 1999.',
look='Three stories of red brick under a high hipped red roof, a portico of four Ionic columns, a little pedimented dormer above '
'it and brick quoins at the corners. The end stair towers are later.',
accn='On the Pearl River Community College campus. See it from the campus walks; go inside only with the college’s leave.',
links=[MD(24976),L('Mississippi Gulf Coast National Heritage Area: Poplarville','https://msgulfcoastheritage.ms.gov/downtowns/poplarville/')],
brick='yes',bcol='red',stars='2'),

N('moody-hall-poplarville','Moody Hall, Pearl River Community College','Poplarville','ms','school','standing',30.84551,-89.54313,'exact','view','walk','','1926',
'A classroom building of the old agricultural high school, first called College Hall. Hurricane Katrina badly damaged '
'its auditorium wing, which was pulled down in December 2006.',
look='Three stories of light red brick with a pedimented middle bay, a round-arched doorway up a flight of steps, a half-round '
'window in the pediment and diamond lace patterns in the brick of the end walls.',
accn='On the Pearl River Community College campus. See it from the campus walks.',
links=[MD(24977)],
brick='yes',bcol='red',stars='2'),

N('prcc-presidents-house-poplarville','Old President’s House (Alumni House)','Poplarville','ms','house','standing',30.84350,-89.54420,'exact','view','walk','','1924',
'A brick bungalow of 1924 that was for many years the home of the college president and is now the alumni house. It was '
'named a Mississippi Landmark in 1988.',
look='A low brick bungalow with a red hipped roof and a porch on brick piers that turns the corner.',
accn='On the Pearl River Community College campus. See it from the street or the campus walks.',
links=[MD(24978)],
brick='yes',bcol='red',stars='2'),

N('julia-street-boarding-house-poplarville','Old Boarding House, 608 Julia Street','Poplarville','ms','house','standing',30.84071,-89.53582,'exact','view','walk','','c. 1910',
'A two-story house that fire insurance maps of 1915 and 1925 show as a boarding house, once joined to the house next '
'door by a covered walk.',
look='Colonial Revival, with a porch across the whole front on paired round columns on brick pedestals, and a row of four '
'stained glass windows on the front.',
accn='608 Julia Street. Private property: see it from the street.',
links=[MD(36315)],
brick='?',stars='2'),

N('steep-hollow-school','Old Steep Hollow School','Poplarville','ms','school','standing',30.66703,-89.42922,'exact','view','drive','','1914–1924',
'A country school for white children in the years of segregation, in the Steep Hollow community, built between 1914 and '
'1924.',
look='A long one-story school veneered in tan brick, with an arched entrance under its own parapet, double doors with a '
'sixteen-pane transom, stained glass, arched transoms over some windows and bare rafter ends under the eaves.',
accn='East side of Highway 53 at Steep Hollow. Present owner and use not checked: see it from the road.',
links=[MD(2145891469)],
brick='no',bcol='buff',stars='3'),

N('juniper-grove-baptist-church','Juniper Grove Baptist Church','Poplarville','ms','worship','standing',30.76962,-89.50106,'exact','view','drive','','1938',
'A country church of 1938 south of Poplarville, with its cemetery beside it. The monument of Theodore G. Bilbo '
'(1877–1947), twice governor of Mississippi and then a United States senator, is in the cemetery.',
look='Two stories of brick with a porch on tall Roman Doric columns under a wide frieze, a dentilled cornice, quoins, '
'stained glass, some of it round-topped, and a pressed metal roof.',
accn='289 Juniper Grove Church Road, off Highway 53. A working church: see it from outside; service times not checked.',
links=[MD(24982),MD(103089,'Inventory record: the Bilbo monument')],
brick='?',stars='2'),

N('byrds-chapel-methodist-church','Byrd’s Chapel Methodist Church','Poplarville','ms','worship','standing',30.73499,-89.77612,'exact','view','drive','','c. 1935',
'The Reverend John Ira Ellis Byrd founded this congregation in 1820, and it is likely the oldest in the county. This is '
'its fourth church: the first was of logs, the second burned in the 1870s and a tornado damaged the third in 1934. '
'Timbers from the 1870s church are said to have gone into this one.',
look='A one-story country church with a front tower, a pyramid steeple and a stained glass window, 15-pane double doors '
'and tall 12-over-1 windows. The cemetery lies beside it.',
accn='26 Byrds Chapel Road, near the Crossroads community. A church and cemetery: visit by daylight and stay out when '
'services are on.',
links=[MD(24987),MD(2117042882,'Inventory record: the cemetery')],
brick='no',bcol='none',stars='2'),

N('ruth-memorial-presbyterian-church','Ruth Memorial Presbyterian Church','Poplarville','ms','worship','standing',30.83845,-89.53531,'exact','view','walk','','c. 1885 or c. 1926',
'Organized in 1896 as the First Presbyterian Church and renamed for Ruth McCantz, who died at one year old and whose '
'family paid for a new building. A member told the local paper in 2015 that the first church burned in the early 1900s '
'and this one was built around 1926; the state inventory dates it to about 1885.',
look='A small white wooden church. Pine floors found under the carpet were restored after Hurricane Katrina.',
accn='809 Julia Street. See it from the street; service times not checked.',
links=[MD(2145882278),L('Picayune Item: Church still going strong after 119 years (2015)','https://picayuneitem.com/?p=77270')],
brick='no',bcol='none',stars='2'),

N('old-picayune-city-hall','Old Picayune City Hall','Picayune','ms','gov','standing',30.52761,-89.68234,'exact','open','walk','','1938–1939',
'Picayune’s city hall of 1939 was designed by Wilfred Lockyer, an English-born architect living in the town who had '
'designed parts of the interior of the Titanic. He based it on a manor house he admired in Bournemouth. It stands where '
'the first city hall of 1904 stood, has since been given a new annex, and is a Mississippi Landmark.',
look='Three stories of brick behind six massive columns under a gable, a fan window over the door in an arched brick '
'frame with a small balcony above, and tall windows with arched heads.',
accn='203 Goodyear Boulevard. A city building; office hours not checked.',
links=[MD(24954),L('Picayune Item: Picayune’s old City Hall, part 1 (2011)','https://picayuneitem.com/2011/11/picayunes-old-city-hall-is-crowning-achievement-of-world-famous-architect-part-1-of-3/')],
arch='Wilfred Lockyer',archw='The state inventory record.',
hours='?',brick='?',stars='3'),

N('picayune-post-office-1938','Picayune’s 1938 Post Office','Picayune','ms','post','standing',30.52649,-89.67950,'exact','view','walk','','1938',
'A post office of the New Deal years, designed under Louis A. Simon, Supervising Architect of the Treasury, and built by '
'the Henry I. Flynn Construction Company. Donald H. Robertson painted a mural for it, "Lumber Region of Mississippi", '
'which one account says has since been covered over.',
look='One story of brick laid in English bond, with a hipped metal roof and tall windows with arched heads.',
accn='120 U.S. Highway 11 North. Its present use was not checked: see it from the street.',
links=[MD(34294),L('Wikipedia: Picayune, Mississippi','https://en.wikipedia.org/wiki/Picayune,_Mississippi')],
arch='Louis A. Simon',builder='Henry I. Flynn Construction Company',archw='The state inventory record.',
brick='?',stars='2'),

N('east-side-school-picayune','East Side School (Bertie Rouse arts center)','Picayune','ms','school','standing',30.52943,-89.67630,'exact','view','walk','','1928',
'Built in 1928, when Picayune was growing fast, to a design by the Jackson architect N. W. Overstreet, and later named '
'for Bertie Rouse, who taught there. It was a school into the 1990s. The Greater Picayune Arts Council leased the empty '
'building in 2009 and has owned it since 2011.',
look='A long one-story brick school with arched entrances, "EAST SIDE SCHOOL" carved above, round plaster medallions, '
'diamond patterns in the brick and tall banks of windows. The West Side Elementary School on Kirkwood Street, also of '
'1928, is a close twin of it.',
accn='500 Haugh Avenue North. See it from the street; the arts council’s opening hours were not checked.',
links=[MD(101731),L('Picayune Item: Arts Council leases Bertie Rouse School building (2009)','https://picayuneitem.com/2009/12/arts-council-leases-bertie-rouse-school-building-to-use-as-cultural-and-arts-center/')],
arch='N. W. Overstreet',archw='The state inventory record.',
stone='EAST SIDE SCHOOL',stonew='A state survey photograph of January 2010 shows the words over an entrance.',
brick='yes',bcol='red',stars='3'),

N('st-pauls-church-picayune','Old St. Paul’s Church (Saint Barnabas Anglican)','Picayune','ms','worship','standing',30.52860,-89.68617,'exact','view','walk','','1928',
'The first Episcopal church in Picayune, designed by the English architect Lockyer, who came from Bournemouth, and said '
'to be identical to chapels found all over that town. It was sold when the congregation moved in 1985, served as a '
'bookstore, a store room and a home, and in 2003 was bought by Anglicans, restored and made a church again.',
look='A small Gothic church of brick veneer with a pointed doorway, lancet windows of stained glass, a round rose window '
'in the gable and stepped, capped parapets at the roof ends.',
accn='201 Norwood Street. See it from the street; service times not checked.',
links=[MD(38121)],
arch='Wilfred Lockyer',archw='The state inventory record for this church calls him William S. Lockyer; its city hall record, of the same Bournemouth-born Picayune architect, calls him Wilfred Lockyer.',
brick='?',stars='3'),

N('picayune-shay-locomotive','Shay logging locomotive','Picayune','ms','rail','standing',30.52747,-89.67973,'area','public','walk','','1925',
'A geared steam locomotive made by the Lima Locomotive Works in 1925. It hauled logs out of the virgin pine forest for '
'the Batson-Megehee Lumber Company at Millard, went to Crosby Forest Products’ creosote plant in 1946, later worked on '
'the Pearl River Valley line, and was given to the city in the early 1960s.',
look='A wood-burning Shay with its gears out in the open on one side and a smokestack shaped like an upturned coffee '
'pot, built to stop sparks.',
accn='On U.S. Highway 11 in the middle of Picayune, next to the Greater Picayune Area Chamber of Commerce. Outdoors.',
links=[MD(24957),L('Mississippi Gulf Coast National Heritage Area: The Shay Engine','https://msgulfcoastheritage.ms.gov/historic/sites/the-shay-engine/')],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
'shaw-homestead-poplarville':'State inventory point, on the house as seen from the air.',
'pearl-river-county-courthouse':'On the courthouse roof, moved a few meters from the state inventory point.',
'old-chancery-office-poplarville':'On the building’s roof on the aerial.',
'old-pearl-river-county-hospital':'State inventory point, on the building.',
'poplarville-post-office':'State inventory point, on the post office.',
'first-baptist-church-poplarville':'On the church roof, moved a few meters from the state inventory point.',
'poplarville-united-methodist-church':'On the church, moved a few meters from the state inventory point.',
'huff-hall-poplarville':'State inventory point, on the hall.',
'moody-hall-poplarville':'State inventory point, on the hall.',
'prcc-presidents-house-poplarville':'State inventory point, on the house.',
'julia-street-boarding-house-poplarville':'State inventory point, on the house.',
'steep-hollow-school':'State inventory point, at the school buildings.',
'juniper-grove-baptist-church':'State inventory point, on the church.',
'byrds-chapel-methodist-church':'State inventory point, on the church.',
'ruth-memorial-presbyterian-church':'State inventory point, on the church.',
'old-picayune-city-hall':'OpenStreetMap’s point for the city hall building.',
'picayune-post-office-1938':'State inventory point, on the building.',
'east-side-school-picayune':'State inventory point, on the school.',
'st-pauls-church-picayune':'State inventory point, on the church.',
'picayune-shay-locomotive':'State inventory point. The engine could not be made out under the trees from the air, so the pin marks the spot, not the engine itself.',
}
