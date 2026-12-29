#!/usr/bin/env python3
# Calhoun County, Mississippi (Pittsboro, Calhoun City, Bruce, Vardaman, Big Creek, Slate Springs), batch ms_qdtv, December 27,
# 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages), the National
# Register form for the New Liberty School, the MSGenWeb pages for Calhoun County (town histories, newspaper reprints and cemetery
# directions), a history of Bruce printed by HottyToddy.com, two WCBI news reports and Wikipedia's Old Town article. Every pin was
# looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def GW(p,t): return L(t,'https://www.msgw.org/calhoun/'+p)

BATCH={'key':'ms_qdtv','label':'Mississippi: Calhoun County','added':'2026-12-27 13:55'}

PLACES=[
N('new-liberty-school','New Liberty School','Vardaman','ms','school','standing',33.86823,-89.22358,'exact','view','drive','','1908',
'A two-room wooden schoolhouse that taught the New Liberty community from 1908 until consolidation closed it in 1952. It has served as '
'the community center since. The National Register form (1997) calls it the only school building left in Calhoun County from before '
'the public schools were consolidated. The community had earlier schools, the first put up with New Liberty Church in 1845.',
look='One story of lap siding on brick piers under a hipped roof, with an angled, recessed entrance holding two doors, one for each '
'of the old classrooms. The windows are replacements and some have been closed with siding. Inside, the form says, the original '
'tongue-and-groove board walls survive behind later panelling.',
accn='At County Road 427 and County Road 428, about 2.7 miles west of Vardaman. The 1997 form gives the Calhoun County Board of '
'Supervisors as owner. Look from the road; whether and when anyone can go in was not checked.',
links=[MD(3291),L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/3291.pdf')],
brick='?',stars='3'),

N('bruce-company-store','E. L. Bruce Company store','Bruce','ms','shop','standing',33.99088,-89.34620,'exact','open','walk','','c.1920–1927',
'The general store of the lumber company that made the town. E. L. Bruce bought the timber land in late 1924, started building its '
'sawmill in 1927 and laid out houses for its workers, and the store sold groceries, furniture and dry goods. The state inventory '
'dates the building to about 1920, earlier than the company\'s arrival as the town\'s own history tells it. It was made a Mississippi '
'Landmark in 2006 and later opened as a museum of the logging days.',
look='A two-story brick store on the courthouse-style public square. The town history says many of the company\'s houses still stand '
'nearby. Also on the square are a 1935 hardware store that still says Mercantile across its front and an old movie theater that was '
'being restored.',
accn='On the Public Square in downtown Bruce. The square is public. The store has been run as the Bruce Museum; its days and hours, '
'and whether it is open now, could not be checked, so ask in town.',
links=[MD(101676),L('Hometown: Bruce, Mississippi (HottyToddy.com)','https://www.hottytoddy.com/2014/01/14/hottytoddy-hometown-bruce-ms/'),
L('WCBI: the old Mercantile building reopens','https://www.wcbi.com/locals-revitalize-historic-building-in-downtown-bruce/'),
L('WCBI: the Square Theater','https://www.wcbi.com/historic-building-in-bruce-looks-to-bring-more-people-into-town/')],
brick='?',stars='3',hours='?'),

N('calhoun-county-bank','Old Calhoun County Bank','Calhoun City','ms','bank','standing',33.85551,-89.31224,'exact','view','walk','','1907 or 1921',
'The first bank in Calhoun City. It began as the Bank of Pittsboro, was bought by the Grenada banking system in 1906 and became the '
'Calhoun County Bank, first in a small frame building on the south side of the square. It came through the bank failures of 1930 and '
'1931 that closed two others in the county. The state inventory dates the building at 135 Public Square to 1921; a resident '
'recalled in the local newspaper that the old bank was built in 1907.',
look='A two-story building on the west side of the square. In November 1908 the town ruled that anything new on this side had to be '
'brick or stone. The square itself was laid out when the town began in 1905, to wait for a courthouse that never moved here.',
accn='135 Public Square. Look from the sidewalk; its present use was not checked.',
links=[MD(3279),GW('resources/newspapers/1997monitorherald.html','Calhoun City history from the Monitor-Herald (MSGenWeb)'),
GW('resources/calhouncityhistory.html','Calhoun City history, written 1935–36 (MSGenWeb)')],
brick='?',stars='2'),

N('mallory-house-calhoun-city','Mallory House','Calhoun City','ms','house','standing',33.85866,-89.31370,'exact','view','walk','','1905',
'A house of 1905, the year Calhoun City was surveyed and the railroad reached it, which makes it one of the first houses in the town. '
'The town\'s newspaper history names L. Y. Mallory among its pioneer citizens; whether this was his family\'s house could not be '
'checked.',
look='A house on North Jackson Street, a few blocks north of the square. What original work survives was not checked.',
accn='400 North Jackson Street. A private home: look from the street.',
links=[MD(37717),GW('resources/newspapers/1997monitorherald.html','Calhoun City history from the Monitor-Herald (MSGenWeb)')],
brick='?',stars='2'),

N('pullen-house-big-creek','Pullen House','Big Creek','ms','house','standing',33.83402,-89.42439,'exact','view','drive','','1855',
'A small farmhouse the state inventory dates to 1855, only three years after Calhoun County was formed. Settlers had been coming to '
'the Big Creek country since the early 1840s.',
look='A small house standing by itself among trees between two fields, at the end of a farm track, as seen in an aerial picture of '
'2025. It has not been seen from the ground for this entry.',
accn='South of Big Creek. Private farm land: look only from the public road, and do not use the farm track without the owner\'s '
'permission. How well it shows from the road was not checked.',
links=[MD(3269),L('Hometown Calhoun: the county\'s early communities','https://jesseyancy.com/hometown-calhoun/')],
brick='?',stars='2'),

N('old-bethel-church-dentontown','Old Bethel Church and cemetery','Slate Springs','ms','worship','standing',33.76004,-89.41773,'exact','view','drive','','c.1850',
'A country Baptist church in the woods north of the Dentontown community, with its cemetery on both sides of the road. The state '
'inventory dates the church to about 1850. Whether the building standing now is that one could not be checked.',
look='A white church with a gable roof and a later wing, with graves round it.',
accn='At the meeting of County Road 369 and County Road 395, reached from Highway 8 west by turning south on County Road 369; the '
'pavement ends on the way. Look from the road. Services and whether the church is still used were not checked.',
links=[MD(3290),GW('cemeteries/index.html','Calhoun County cemetery directions (MSGenWeb)')],
brick='?',stars='2'),

N('slate-springs-school','Slate Springs School','Slate Springs','ms','school','standing',33.74218,-89.37606,'exact','view','walk','','c.1930',
'The old consolidated school of Slate Springs. The village was proud of its schools: its 1857 schoolhouse had a Masonic hall '
'upstairs, and by the 1920s the consolidated high school had 225 pupils. The state inventory dates this one-story building to about '
'1930.',
look='A long one-story building with two wings under a weathered metal roof.',
accn='In the middle of Slate Springs. Look from the road; who owns it and how it is used now were not checked.',
links=[MD(3288),GW('towns/slatesprings.html','Historic Slate Springs (MSGenWeb)')],
brick='?',stars='2'),

N('old-town-hartford','Old Town (Hartford), the first county seat','Bruce','ms','town','traces',33.98332,-89.29203,'site','view','drive','','1830s–1852',
'A river town on the Skuna that was Calhoun County\'s first county seat. Cotton left it on keel boats for Greenwood and New Orleans. '
'The county\'s first officers met here in 1852, with court in a log building, until Pittsboro was chosen that July. There had been a '
'post office, stores, a pottery that made plates, bowls and churns, a camp ground and a Methodist church. The town was gone by 1886, '
'one county history says.',
look='The Old Town cemetery, a clearing full of headstones in the woods beside County Road 105. A church still stands close by, in '
'buildings that look modern from the air. Nothing of the stores or the pottery was found.',
accn='North-east of Pittsboro: the cemetery is on the west side of County Road 105, a gravel road. Who owns it was not checked. Stay '
'out of the fields and private drives around it, and treat the graves with respect.',
links=[W('Old Town, Calhoun County, Mississippi'),GW('cemeteries/index.html','Calhoun County cemetery directions (MSGenWeb)'),
GW('towns/index.html','Calhoun County towns (MSGenWeb)'),L('Hometown Calhoun: the county\'s early communities','https://jesseyancy.com/hometown-calhoun/')],
brick='?',stars='2'),

N('pleasant-grove-church-shepherd','Pleasant Grove Missionary Baptist Church','Bruce','ms','worship','standing',33.96717,-89.40147,'exact','view','drive','','1940',
'A small country church of the Shepherd community, west of Bruce and Pittsboro, which the state inventory dates to 1940.',
look='A small church with a red metal roof, set back from a country road with woods behind it.',
accn='Shepherd community. Look from the road; service times were not checked.',
links=[MD(35665)],
brick='?',stars='2'),
]

PIN_NOTES={
'new-liberty-school':'The state inventory\'s point, on the schoolhouse roof in an aerial picture.',
'bruce-company-store':'The state inventory\'s point, on the building at the square in an aerial picture.',
'calhoun-county-bank':'The street address, 135 Public Square.',
'mallory-house-calhoun-city':'The street address, 400 North Jackson Street.',
'pullen-house-big-creek':'The state inventory\'s point, on the house in an aerial picture.',
'old-bethel-church-dentontown':'The state inventory\'s point, on the church in an aerial picture.',
'slate-springs-school':'The state inventory\'s point, on the school in an aerial picture.',
'old-town-hartford':'The Old Town cemetery, as OpenStreetMap maps it and as seen in an aerial picture.',
'pleasant-grove-church-shepherd':'The state inventory\'s point, on the church in an aerial picture.',
}
