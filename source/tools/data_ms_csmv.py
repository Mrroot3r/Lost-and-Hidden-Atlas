#!/usr/bin/env python3
# Marion County, Mississippi (Columbia, Sandy Hook), batch ms_csmv, December 27, 2026. Sources: the Mississippi Department of
# Archives and History's historic resources inventory (record pages and survey photographs), the National Register forms
# (Ford House, U.S. Post Office, Lampton/Thompson/Bourne House, the Downtown Columbia and Broad Street-Church Street
# districts), the City of Columbia's pages, the Columbian-Progress, WLOX, the Historical Marker Database, a county tourism
# page, the First United Methodist Church's own page and USDA aerial pictures of August 2025.
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
CITY=L('City of Columbia: visit','https://www.cityofcolumbiams.com/visit/')
MUS=L('City of Columbia: Marion County Museum and Archives','https://www.cityofcolumbiams.com/museum/')
DT=DIST(144,'Downtown Columbia Historic District')
BC=DIST(209,'Broad Street-Church Street Historic District')

BATCH={'key':'ms_csmv','label':'Mississippi: Marion County','added':'2026-12-27 08:31'}

PLACES=[
N('john-ford-house-sandy-hook','John Ford House','Sandy Hook','ms','house','standing',31.01281,-89.78508,'exact','open','drive','','c.1805–1813',
'A raised frontier house near the Pearl River, built by John Ford, a Methodist preacher from South Carolina. Its date is given '
'as about 1805 (a historical marker), 1809 (the City of Columbia), about 1810 (the National Register form) and about 1812 to '
'1813 (the state inventory). A Methodist conference met here in November 1814, Andrew Jackson stayed the night of November 27, '
'1814 on his way to New Orleans, and in October 1816 the Pearl River Convention met here to argue against dividing the '
'Mississippi Territory. The family\'s account is that a Choctaw man friendly to the Fords once hid in the attic while members of his tribe searched for him.',
look='Two and a half stories: a ground floor of brick walls about two feet thick under a story and a half of heart pine, porches '
'on both long sides reached by outside stairs, tall brick chimneys and pine boards put on with wrought nails and wooden pegs. '
'The form of 1971 says the studs are each marked with a Roman numeral and describes a heart pine barn nearby; whether the '
'barn still stands was not checked. In 2026 an 1831 log cabin was being rebuilt on the grounds.',
accn='150 John Ford Home Road, Sandy Hook, about 20 miles south of Columbia. Owned by the Marion County Historical Society. No '
'regular opening hours: the City of Columbia says it opens for events, among them a reenactment each September, and a county '
'tourism page says tours are booked through the society at 601-731-3999 (it gives 8 dollars for adults and 4 for children).',
hours='No regular hours. Tours by arrangement, 601-731-3999; open for events, among them a September reenactment.',
links=[MUS,CITY,NR(21654),MD(21654),L('Historical Marker Database: Ford House','https://www.hmdb.org/m.asp?m=115452'),
L('WLOX: log cabin being rebuilt at the Ford Home (2026)','https://www.wlox.com/2026/05/15/190-year-old-log-cabin-being-rebuilt-220-year-old-ford-home-property/')],
brick='some',bcol='red',stars=4),

N('paynes-chapel-sandy-hook','Paynes Chapel','Sandy Hook','ms','worship','standing',31.01326,-89.78608,'exact','ask','drive','','',
'A small white country church that used to stand in the Spring Cottage community, across the Pearl River, at Old Gainesville '
'Road and Clear Creek Church Road. When its congregation died out, the Methodist Conference gave the building to the Marion '
'County Historical Society in 1994, and in 1997 the society moved it to the John Ford House grounds. When it was built was not found.',
look='A plain gabled church of white weatherboards on low piers: one double door with a row of lights over it and three tall '
'sash windows down each side. The state survey photographs of 2015 show board walls and ceiling and rows of wooden pews.',
accn='On the John Ford House property, 150 John Ford Home Road, Sandy Hook. Ask the Marion County Historical Society, '
'601-731-3999, about seeing inside.',
links=[MD(21656),MUS],
brick='no',bcol='none',stars=2),

N('columbia-training-school-power-plant','Columbia Training School power plant','Columbia','ms','industry','standing',31.26533,-89.79838,'exact','ask','walk','','1920',
'The old brick power house of the Mississippi Industrial and Training School, the state reform school that opened in 1918 on '
'land Marion County gave. The school closed in 2008 and the county took over the campus. When the state inventory photographed '
'this building in 2014 it was empty and going over to vines. Two neighbours it photographed the same day, the tile-roofed '
'laundry and the superintendent\'s house of 1918, are gone from the August 2025 aerial picture; this roof was still on.',
look='A long low building of red-brown brick, blackened in places, with a stepped and curved parapet over wide sliding doors, '
'blocked-up windows down the side and a rusty metal roof on open timber trusses. All of that is as photographed in 2014.',
accn='At the back of the old school campus, 1730 Highway 44, east of Columbia, beside a square concrete pond. The county owns it '
'and runs the campus as the Marion County BusinessPlex, with ball teams and businesses on it. No page read says visitors may '
'go to this building: ask the county first, and do not go inside.',
links=[MD(21640),L('Columbian-Progress: the training school','https://www.columbianprogress.com/opinion-columns/history-lesson-training-school')],
brick='yes',bcol='red',stars=3),

N('downtown-columbia-ms','Downtown Columbia','Columbia','ms','town','standing',31.25230,-89.83527,'area','public','walk','','1899–1947',
'The business streets north of the Marion County Courthouse. Columbia was briefly the state capital in 1821, but no shop or '
'office here is older than about 1900: the Gulf and Ship Island Railroad arrived in 1899 and a small steamboat landing became '
'a sawmill boom town. Main and Second Streets were paved with brick in 1929, and the district form of 1997 says the bricks '
'still lie under the asphalt and show on the west side of the courthouse square and in some gutters.',
look='Unusually wide streets and narrow alleys. On Main Street: the Rankin Company store of 1913 at 619, with brick arches over '
'its upper windows; the old Citizens Bank of 1913 at 624, with a pressed tin cornice; the old Quin\'s Drug Store at 718, its '
'front clad in green and white mosaic tile with DRUGS spelled out on the posts; and the White Building at 723-725, with stars '
'and diamonds across the top. Lampton\'s store and the Masonic hall have their own entries. These details are from 1997.',
accn='Main and Second Streets are city streets open to anyone: see the fronts from the sidewalks. The buildings are in private use, so go in only where a business is open.',
links=[DT,CITY],
brick='some',bcol='mixed',stars=3),

N('columbia-depot-museum-ms','Columbia Depot (Marion County Museum)','Columbia','ms','rail','standing',31.25181,-89.83761,'exact','open','walk','stations','c.1907–1908',
'The passenger depot of the Gulf and Ship Island Railroad, dated 1907 by the city and 1908 by the state inventory, later used by '
'the Illinois Central. It is now the Marion County Museum and Archives, with Native American, pioneer, railroad and local '
'sports collections.',
look='A long one-story station of red brick under a wide hipped roof, with a run of tall round-arched windows and doors.',
accn='200 Second Street. Free. The city\'s page says the hours on the door win if they differ from these; telephone 601-731-3999.',
hours='Thursday and Friday 9 a.m. to 2 p.m., Saturday 9 a.m. to 5 p.m.',
links=[MUS,MD(21605),L('Mississippi Rails: Columbia','https://msrailroads.com/Towns/Columbia.htm')],
brick='yes',bcol='red',stars=3),

N('lampton-thompson-bourne-house','Lampton-Thompson-Bourne House','Columbia','ms','house','standing',31.25377,-89.83079,'exact','view','walk','','1907–1908',
'A house of 1907 and 1908 from the plans of George F. Barber and Co. of Knoxville, a firm that sold house designs by mail. The '
'state inventory says it is apparently a close copy of Barber\'s own house. It is on the National Register.',
look='A broad wrap-around porch with grouped columns at the entry, a carved frieze of laurel wreaths and swags under the eaves, and in the '
'front gable a three-part window with a round arch, set back inside a horseshoe-shaped recess faced with saw-tooth shingles.',
accn='423 Church Street. A private home: look from the sidewalk only.',
links=[NR(-949021630),MD(-949021630),L('Historical Marker Database','https://www.hmdb.org/m.asp?m=243149')],
arch='George F. Barber & Co.',archw='The National Register form names George F. Barber & Co. as architect.',
brick='some',bcol='red',stars=3),

N('lampton-company-store-columbia','The Lampton Company store','Columbia','ms','shop','standing',31.25218,-89.83559,'exact','view','walk','','1901, front of 1935',
'The store of the company five Lampton brothers started on Main Street in 1880. The present building went up in 1901 in the '
'Romanesque manner, was added to in 1923 and was given an Art Deco face in 1935.',
look='A two-story corner block of scored concrete with no upper windows on Main Street, decorated with colored geometric designs, '
'and shopfronts framed in black ceramic tile. In 1997 LAMPTONS was worked in metal over the doors and the sidewalk on Main Street still had mosaic '
'lettering for the departments: Dry Goods, Shoes, Men\'s Dept and Furniture. Whether that survives was not checked.',
accn='701 Main Street, at Second Street. See it from the sidewalk; whether it is still trading was not checked.',
links=[DT,MD(21559)],
brick='no',bcol='maybe',stars=3),

N('saint-albans-masonic-hall-columbia','Hill Hardware and St. Albans Masonic Hall','Columbia','ms','lodge','standing',31.25272,-89.83560,'exact','view','walk','','1903',
'A two-story brick block of 1903 that held the Hill Hardware Company below and St. Albans Lodge No. 60 of the Masons above. '
'The state inventory calls it Italianate with some Romanesque details.',
look='A rounded hood over each upstairs window, a row of little brick arches along the top and, at street level, an arched '
'entrance of rough-textured concrete between short Ionic pilasters. In 1997 the inside still had its wood floors and a balcony.',
accn='717 Main Street. See it from the sidewalk; interior not checked.',
links=[DT,MD(21571)],
brick='no',bcol='painted',stars=2),

N('columbia-ms-post-office-1931','1931 Post Office, Columbia','Columbia','ms','post','standing',31.25439,-89.83560,'exact','view','walk','','1931',
'The first federal building in Marion County, put up in 1931. Shourds and Bean, a private firm of Gulfport, designed it, which '
'was unusual for a small town post office then, and the Dye-Mullins Construction Company of Columbia built it.',
look='A formal Beaux Arts front of pale brick and limestone: a portico with Doric columns and pilasters behind them, a deep '
'stone cornice and a balustrade on the roof line, raised on a limestone basement.',
accn='815 Main Street. See it from the sidewalk; whether it still handles mail, and its hours, were not checked.',
links=[NR(21632),MD(21632)],
arch='Shourds & Bean',builder='Dye-Mullins Construction Company',archw='The National Register form names Shourds and Bean as architects and Dye-Mullins of Columbia as builders.',
brick='no',bcol='buff',stars=2),

N('coca-cola-building-columbia-ms','Old Coca-Cola bottling plant','Columbia','ms','industry','standing',31.25022,-89.83240,'exact','view','walk','','c.1940',
'The town\'s Coca-Cola bottling plant, built about 1940 and later turned into offices.',
look='A two-story front of red brick under a low hipped roof, with rows of small-paned windows and, over the door, a '
'framed panel with the Coca-Cola name in its script. Photographed for the state survey; how it looks today was not checked.',
accn='518 High School Avenue. See it from the sidewalk; present use and interior not checked.',
links=[BC,MD(1212609453)],
brick='yes',bcol='red',stars=2),

N('first-united-methodist-church-columbia-ms','First United Methodist Church, Columbia','Columbia','ms','worship','standing',31.25360,-89.83200,'exact','open','walk','','1914',
'A Gothic Revival church of 1914, one of the two important church buildings named in the district\'s National Register form.',
look='A brick front with two buttressed towers capped in cast stone, each with battlements and a door with a '
'four-lobed light over it; the left tower is taller and carries a shingled spire and cross. A large arched window with a Gothic '
'pattern fills the space between them.',
accn='411 Church Street. The church lists its services for anyone to attend; telephone 601-736-7121.',
hours='Sunday worship 11 a.m.; Wednesday nights, August to May, 5 p.m.',
links=[L('First United Methodist Church of Columbia','https://fumccolumbia.org/'),BC,MD(-602686561)],
brick='?',stars=2),

N('old-holy-trinity-catholic-church-columbia-ms','Old Holy Trinity Catholic Church','Columbia','ms','worship','standing',31.25365,-89.82598,'exact','view','walk','','c.1910',
'The little frame church Columbia\'s Catholics used, built about 1910. By 2008 it had become a shop.',
look='A wooden church with a tower in the middle of the front under a small hipped roof, pointed-arch louvres and windows, '
'and rafter ends showing under the eaves.',
accn='705 Church Street. In private use: look from the sidewalk. Present use not checked.',
links=[BC,MD(1650038728)],
brick='no',bcol='none',stars=2),

N('columbia-waterworks-ms','Columbia Waterworks','Columbia','ms','water','standing',31.24896,-89.82206,'exact','view','walk','','1947–1949',
'The city\'s streamlined water works building, dated 1947 to 1949 by the district form and said to be completed in 1947 by the '
'state inventory, to a design by Mallett and Associates. It is a Mississippi Landmark.',
look='A concrete Art Moderne front with a tall rounded middle block, a diamond-patterned band, curved walls of glass block '
'beside a door with a round porthole, and COLUMBIA WATERWORKS in raised letters.',
accn='902 Park Street, by the city park. It stands in a working city yard: see the front from the public side. Present use of '
'the inside not checked.',
links=[BC,MD(1333994810)],
arch='Mallett and Associates',archw='The state inventory record says it was designed by Mallett and Associates.',
stone='COLUMBIA WATERWORKS',stonew='The district form quotes the raised letters, and the state survey photographs show them.',
brick='no',bcol='none',stars=3),
]

PIN_NOTES={
'john-ford-house-sandy-hook':'The state inventory point, on the house roof on the August 2025 aerial picture.',
'paynes-chapel-sandy-hook':'The state inventory point; trees partly cover the roof.',
'columbia-training-school-power-plant':'On the long roof beside the concrete pond, at the state inventory point.',
'downtown-columbia-ms':'The pin marks Main Street in the middle of the old business blocks.',
'columbia-depot-museum-ms':'The state inventory point, on the depot roof.',
'lampton-thompson-bourne-house':'Set on the house roof on the aerial picture, a few metres north of the state inventory point.',
'lampton-company-store-columbia':'The state inventory point, on the store roof.',
'saint-albans-masonic-hall-columbia':'The state inventory point, on the building.',
'columbia-ms-post-office-1931':'The state inventory point, on the roof.',
'coca-cola-building-columbia-ms':'Set on the front building on the aerial picture, about 15 metres from the state inventory point.',
'first-united-methodist-church-columbia-ms':'The state inventory point, on the church roof.',
'old-holy-trinity-catholic-church-columbia-ms':'Set on the roof on the aerial picture, a few metres from the state inventory point.',
'columbia-waterworks-ms':'Set on the middle of the building on the aerial picture.',
}
