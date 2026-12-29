#!/usr/bin/env python3
# Custer County, Oklahoma (Clinton, Weatherford, Arapaho, Custer City, Thomas, Butler), batch ok_xhbx, December 27, 2026,
# with two waiting leads from elsewhere in the state (Langston, Sapulpa). Sources: National Register forms (Park Service),
# the state's survey of WPA buildings (1987) and its calaboose survey (2023), the Oklahoma Historical Society's encyclopedia,
# Jim Ross's Route 66 bridge database (2021), the Living New Deal, theroute-66.com, waymark pages and local news.
# Every pin was looked at on Esri satellite pictures; no Oklahoma state flight is wired in.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def WM(s,t='Waymark page with pictures'): return L(t,'https://www.waymarking.com/waymarks/'+s)
def LND(s): return L('Living New Deal','https://livingnewdeal.org/'+s)
def ENC(s,t): return L('Oklahoma Historical Society: '+t,'https://www.okhistory.org/publications/enc/entry?entry='+s)
WPA=L('State survey of WPA buildings, Custer County (PDF)','https://www.okhistory.org/shpo/archive/wpa7custer.pdf')
ROSS=L('Route 66 bridge database, Jim Ross, 2021 (PDF)','https://static1.squarespace.com/static/61eab759d024030af9e9a3a2/t/61f05594a9adff10af5a6d1c/1643140512281/Route%2B66%2BBridge%2BDatabase_Oklahoma_Jim%2BRoss_2021-compressed.pdf')
R66C=L('theroute-66.com: Clinton','https://www.theroute-66.com/clinton.html')
R66W=L('theroute-66.com: Weatherford','https://www.theroute-66.com/weatherford.html')
KCF=L('Kansas City Fed: Route 66 and historic Clinton (2026)','https://www.kansascityfed.org/community/the-byways-report/new-generations-use-route-66-to-revitalize-historic-clinton-oklahoma/')

BATCH={'key':'ok_xhbx','label':'Oklahoma: Custer County','added':'2026-12-27 11:51'}

PLACES=[
N('mclain-rogers-park-clinton-ok','McLain Rogers Park','Clinton','ok','park','standing',35.5057,-98.9740,'exact','public','walk','','1934–1937',
'A twelve acre town park built by relief workers in the Depression, first under the Federal Emergency Relief Administration and the '
'Civil Works Administration, then under the Works Progress Administration (WPA). It was named for the mayor. The '
'National Register form (2004) says its look has not changed much since the 1930s.',
look='The east gate on 10th Street: stepped Art Deco piers of light brick with green painted concrete caps, joined by a beam with the '
'park\'s name in neon. Inside, an outdoor theater of 1936 has curved benches of native sandstone for about 400 people, with grass '
'between the rows and a white concrete half dome over the stage. A shield beside the stage reads "USA WPA 1936". Look too for the '
'little red sandstone bridge, the stone-lined ditch that drained the pool, the concrete picnic tables, the 1936 baseball grandstand, '
'and the bathhouse of 1934 with an "Islamic arch" worked in brick over its door.',
hook='The neon name on the 1930s gate still lights.',
accn='South 10th Street at Bess Rogers Drive. A city park, open ground with a drive through it. The sources read give no hours.',
links=[FORM('459051c7-ba48-4fd1-b4af-1c62054190ac'),L('National Park Service page','https://www.nps.gov/places/mclain-rogers-park.htm'),R66C],
builder='E. M. Rich; Works Progress Administration',
archw='The National Register form names E. M. Rich and the relief agencies as builders and gives no architect.',
brick='no',bcol='buff',stars='4'),

N('clinton-armory-ok','Clinton Armory','Clinton','ok','gov','standing',35.50697,-98.97578,'exact','view','walk','','1935–1937',
'A National Guard armory built by local men on work relief under the WPA, for a unit of the 45th Infantry Division that had no proper '
'home before. The bricks were made at the state penitentiary in McAlester. The National Register form says the job put $50,000 into '
'the town.',
look='A fortress front of red brick with a notched parapet and cast concrete trim, and a drill hall behind under a rounded roof. The '
'form points out that the front has smooth face brick, while the sides were laid in rough common brick with broken pieces here and there, '
'the work of men learning the trade.',
accn='723 South 13th Street at Opal, across from McLain Rogers Park. Look from the street.',
links=[FORM('0ae054fe-4e4b-431c-bfbe-cfec12fc33fd')],
arch='Bryan W. Nolen',builder='Works Progress Administration',
archw='The National Register form names Bryan W. Nolen as supervising architect and the WPA as builder.',
brick='yes',bcol='red',stars='2'),

N('crawford-house-clinton-ok','Crawford House','Clinton','ok','house','standing',35.51971,-98.97634,'exact','view','walk','','1906',
'A plain frame cottage tied to Isabel Crawford, a Baptist missionary who ran the Saddle Mountain mission among the Kiowa from 1893 to '
'1906. A brother, Hugh Crawford, had the house from 1908. The missionary bought it in 1916, kept it until 1941 and wrote '
'three books about the mission years.',
look='One story of white clapboard with a deep porch on bracketed posts round the east and south sides, and a roof that flattens at the top round a brick chimney. The '
'outside was restored in 1982.',
accn='600 North 13th Street. A private home: look from the sidewalk only.',
links=[FORM('a667145d-0430-44ff-9887-667221fb7923')],
brick='no',bcol='none',stars='2'),

N('y-service-station-cafe-clinton-ok','Y Service Station and Cafe','Clinton','ok','shop','standing',35.48256,-98.98012,'exact','view','drive','','1937',
'A filling station and cafe put up for Ralph Kobel in the fork where Route 66 split south of town. It served the highway until the road '
'was moved in 1956. The cabins that stood by it are gone. The National Register form gives 1937 but says the record is not '
'conclusive about the year.',
look='White stucco in the Mission Revival style, with a make-believe red tile roof and a two-story point at the north end, shaped to fit the '
'narrow tip of the Y. Streamlined touches mix in with the Spanish ones.',
accn='1733 Neptune Drive (the Park Service lists 1752 to 1782). It has been a car dealership: look from the road.',
links=[L('National Park Service page','https://www.nps.gov/places/y-service-station-and-cafe.htm'),L('Marker page','https://www.hmdb.org/m.asp?m=188049'),R66C],
conf='mixed',brick='no',bcol='none',stars='3'),

N('clinton-firehouse-66-ok','Clinton fire station (Firehouse 66)','Clinton','ok','fire','standing',35.51564,-98.96708,'exact','view','walk','','1939',
'The town\'s fire station on Route 66, a WPA job of 1939. The city moved its firefighters to a new station in 2014 and this one stood '
'empty. In May 2026 Clinton won a state Route 66 grant of $656,928 to restore it as a visitor center.',
look='Two stories of rough native sandstone right on the main road through town.',
accn='523 West Gary Boulevard. Owned by the city. Work was planned when last reported, so look from the sidewalk.',
links=[WPA,L('Route 66 News (2025)','https://www.route66news.com/?p=49001'),KCF],
builder='Works Progress Administration',archw='The state survey of WPA buildings and Route 66 News both call it a WPA project.',
brick='no',bcol='none',stars='3'),

N('southwest-playhouse-exhibit-building-clinton-ok','Exhibit and Auction Building (Southwest Playhouse)','Clinton','ok','civic','standing',35.5200,-98.96692,'exact','open','walk','','1940–1941',
'The WPA built these two halls for the Clinton fairgrounds. Since 1976 the stone one has been the Southwest Playhouse, a community '
'theater, and the stage is the old floor where livestock was auctioned, with the seats still rising on both sides.',
look='Two stories of irregular native sandstone with a flat roof. The low entry at the south end carries a band that reads '
'"19 EXHIBIT & AUCTION BUILDING 41", and there is a bronze WPA shield by the doors. The building behind it to the north is the '
'Livestock Exhibit Building of 1940: brick above, sandstone for the lowest 30 inches, and big raw sandstone rocks set into its '
'corners. Its 15 windows a side are boarded, and the theater keeps props and costumes there.',
hook='A theater whose stage was a pig auction ring.',
accn='North 6th Street at Nowahy Avenue, with a paved lot along the east side. The outside can be seen any time. Inside is for shows.',
links=[LND('projects/clinton-fairgrounds-exhibit-auction-building-clinton-ok/'),LND('sites/clinton-fairgrounds-livestock-exhibit-building-clinton-ok/'),
WM('WM10A24_1941_Exhibit_Auction_Building_Clinton_OK'),WPA],
builder='Works Progress Administration',archw='The Living New Deal and the state survey name the WPA.',
stone='19 EXHIBIT & AUCTION BUILDING 41',stonew='The Living New Deal and a waymark page quote the frieze over the south entry.',
hours='?',brick='some',bcol='mixed',stars='3'),

N('first-presbyterian-church-the-social-clinton-ok','First Presbyterian Church (The Social)','Clinton','ok','worship','standing',35.51513,-98.96867,'exact','view','walk','','1926',
'A Presbyterian church with a 1926 cornerstone. The members voted to close it in June 2018. After standing empty it was bought, turned '
'into a wedding hall and given a garden, and it opened under the name The Social.',
look='Every window is stained glass. Over the entrance three arched windows have milky blue glass with shields and a cross, and the long '
'sanctuary windows on the sides repeat the pattern. The cornerstone is set high on the northeast corner.',
accn='700 West Gary Boulevard. A private event venue. The garden was reported open Thursday and Friday evenings, with a bar: check before you go. '
'The outside is easy to see from the sidewalk.',
links=[WM('WM10AVC_First_Presbyterian_Church_Clinton_OK'),KCF,L('Oklahoma Historical Society calendar (address)','https://www.okhistory.org/calendar/location/the-social-event-center/')],
brick='?',stars='2'),

N('redland-rialto-theater-clinton-ok','Redland Theater (Rialto)','Clinton','ok','theatre','standing',35.51411,-98.96766,'exact','view','walk','','1920 or 1922',
'A Route 66 town\'s movie house, opened as the Rialto. Cinema Treasures cites a newspaper advertisement for a grand opening on April 20, 1922, '
'with Gloria Swanson and Buster Keaton on the screen. Others give 1920. It became the Redland after a renovation, in September 1950 by '
'that account and in 1957 by others. It had 703 seats.',
look='A stucco front with black tile at street level, a marquee and the name REDLAND in neon.',
accn='608 Frisco Avenue (one guide says 600). It has been a shop in recent years: see the front from the sidewalk.',
links=[L('Cinema Treasures','https://cinematreasures.org/theaters/12245'),WM('wm10B55_Redland_Theater_Clinton_OK'),L('Marker page','https://www.hmdb.org/m.asp?m=188057'),R66C],
conf='mixed',brick='?',bcol='painted',stars='2'),

N('frisco-avenue-downtown-clinton-ok','Frisco Avenue, downtown Clinton','Clinton','ok','town','standing',35.51447,-98.96730,'site','public','walk','','1910–1925',
'The old business street of a railroad town founded in the first years of the 1900s, one block off Route 66. The owners of the brick '
'blocks put their names and years up on the parapets, so the street can be read like a list.',
look='The Mississippi Building (509 to 513) has a stone gable cut "1910" over a panel with its name. Farther west, on the same side, are '
'"E. J. HALLIFAX / 1915" in tan brick (617 to 619) and "A. J. WELCH / 1925" (613 to 615). A ghost sign for the Medford Furniture '
'Company survives on a side wall. The Redland Theater is on the south side.',
accn='Frisco Avenue between 5th and 7th Streets. Public sidewalks and street parking. The buildings are private businesses.',
links=[WM('WM10BBJ_1910_Mississippi_Building_Clinton_OK','Waymark: Mississippi Building'),WM('WM10B5N_1915_E_J_Hallifax_Building_Clinton_OK','Waymark: E. J. Hallifax Building'),
WM('WM10B5E_1925_AJ_Welch_Building_Clinton_OK','Waymark: A. J. Welch Building'),R66C],
brick='?',stars='2'),

N('clinton-oklahoma-western-depot-clinton-ok','Clinton & Oklahoma Western depot','Clinton','ok','rail','ruins',35.51373,-98.96147,'exact','view','walk','','1900s–1910s',
'The small wooden station of the Clinton & Oklahoma Western, a local railroad whose line reached Butler in 1910 and later belonged to '
'the Santa Fe. The page read gives no year for the depot itself. A visitor in 2019 found it "in complete disrepair".',
look='A long one-story frame building with a gabled shingle roof. In 2019 the windows were boarded and the boards were coming off. '
'The satellite picture still shows the long roof, among trees and brush south of Frisco Avenue.',
accn='Southwest corner of East Frisco Avenue and South 1st Street. Look from the street and stay out: it is falling apart and no owner\'s permission is known.',
links=[WM('WM11DMM_C_OW_Depot_Clinton_OK'),ENC('BU018','Butler (the railroad)')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('mohawk-lodge-indian-store-clinton-ok','Mohawk Lodge Indian Store','Clinton','ok','shop','standing',35.51358,-98.94001,'exact','view','drive','','opened 1892; here since 1940',
'The Dutch Reformed Church of New York opened this trading post at Colony in 1892 to help Native American people there earn money from '
'their craft work, which the church sent east to sell (another guide says 1893). It closed at Colony in 1939 and came to this spot by Route 66 in 1940. It is named '
'for a lake in New York.',
look='An unassuming little red house of a store beside the old road, with a faded hand-painted sign for pottery, baskets and blankets. The counters and back bar inside are said to be the ones of 1892.',
accn='22702 Route 66, east of Clinton. ROUTE Magazine reported it closed as of February 2023, while one Route 66 guide and the state tourism site still describe it as open. '
'Call first, or look from the road.',
links=[L('ROUTE Magazine','https://www.routemagazine.us/stories/mohawk-indian-store'),L('Oklahoma tourism site','https://www.travelok.com/at/discover-oklahoma/story/mohawk-lodge-indian-store'),R66C],
conf='mixed',brick='?',stars='2'),

N('route-66-railroad-underpass-clinton-ok','Route 66 railroad underpass','Clinton','ok','rail','standing',35.47974,-98.99447,'exact','public','drive','','1931',
'When Route 66 was paved west of Clinton in 1931, the road was put under the railroad here. The rail bridge is the original one. The old road on both sides is narrow, '
'and between the Y station and this spot part of it is still concrete of 1931.',
look='A skewed railroad bridge crossing low over a tight two-lane road hemmed in by trees.',
accn='On the old road (West Commerce Road and the frontage road), about 0.9 mile west of the Y Service Station. A public road with no shoulder: do not stop under the bridge. Stay off the tracks.',
links=[R66C],
brick='?',stars='2'),

N('dry-creek-bridge-route-66-clinton-ok','Dry Creek bridge and the 1929 Route 66 bridges','Clinton','ok','bridge','standing',35.479657,-99.046106,'exact','public','drive','','1929',
'Three short bridges of 1929 still carry the old road west of Clinton, built just before this stretch was paved. Jim Ross, who '
'surveyed every Route 66 bridge in Oklahoma, lists all three as open in 2021.',
look='Dry Creek is the longest, three spans on steel beams between cast concrete railings. The one near 35.47964, -99.01995 still '
'has a small brass federal aid project marker at each end. The third, near 35.47970, -99.07441, is a single 40 foot span.',
accn='On the old road beside Interstate 40, near Exit 61. A public road: pull well off to look.',
links=[ROSS],
brick='no',bcol='none',stars='2'),

N('bear-creek-bridge-route-66-ok','Bear Creek pony truss, Route 66','Weatherford','ok','bridge','standing',35.51585,-98.84596,'exact','public','drive','','1930',
'A steel truss bridge of 1930 on the first paved line of Route 66 between Weatherford and Clinton. The state highway department '
'counts it as eligible for the National Register. The twin of its kind near Hydro was taken out about 2006, which leaves '
'this as the last pony truss on the old road in the county that the 2021 survey lists as open.',
look='One low steel truss span with a short beam span at each end, about 145 feet in all. The roadway either side is concrete from 1931 with '
'its drains cast in.',
accn='South frontage road of Interstate 40, about 1.5 miles east of Exit 71. A public road with little traffic. Sources disagree on the truss type (Pratt or Warren).',
links=[ROSS,L('Oklahoma highway department, Route 66 site 85','https://www.odot.org/memorial/route66/custer/historical/town-range/site85.htm'),L('Bridge inspection record','https://bridgelookup.com/bridge/420480')],
brick='no',bcol='none',stars='3'),

N('swosu-science-building-weatherford-ok','Science Building, Southwestern Oklahoma State University','Weatherford','ok','school','standing',35.53532,-98.70638,'exact','view','walk','','1909',
'The old heart of the campus, begun as a normal school to train teachers. When word came that the legislature had voted $100,000 '
'for it, townspeople lit a bonfire, rang every bell in town and shot off skyrockets. The first college building, of 1903, burned in 1941, so '
'this is the early survivor.',
look='A wide pressed brick block behind a porch of six Ionic columns about 50 feet tall. The windows are modern aluminum, and the rear '
'wing is from 1965.',
accn='On the campus, north of downtown. Grounds are open to walk. It is a working classroom building, so look from outside.',
links=[FORM('3c7aeac3-6702-4b44-84c5-f15c99904e8a')],
arch='Charles H. Sudhoelter',archw='The National Register form gives Charles H. Sudhoelter as builder or architect.',
brick='?',stars='3'),

N('swosu-chapel-weatherford-ok','SWOSU Chapel','Weatherford','ok','worship','standing',35.53438,-98.70606,'exact','view','walk','','1941',
'A very small stone chapel put up on the campus by the WPA in 1941 at a listed cost of $3,889. It was later the college health '
'center and then an office.',
look='Rough native sandstone and a big stone chimney, like a cottage dropped among the classroom blocks. A shield on the wall reads '
'"U S A 1941 W P A Oklahoma".',
accn='On the campus, just south of the Science Building. Walk up to it on the campus paths. It is not kept open as a chapel.',
links=[WM('WM10870_SWOSU_Chapel_Weatherford_OK'),WPA],
builder='Works Progress Administration',archw='The shield on the wall and the state survey name the WPA.',
stone='U S A 1941 W P A Oklahoma',stonew='Quoted on a waymark page with pictures.',
brick='no',bcol='none',stars='3'),

N('milam-stadium-field-house-weatherford-ok','Milam Stadium field house','Weatherford','ok','civic','standing',35.53529,-98.71033,'exact','view','walk','','1941–1942',
'A one-story stone field house by the southeast gate of the college stadium, one of the last WPA jobs in town. It was begun in 1941 and '
'finished in 1942.',
look='Native sandstone with stone window sills and a belt of three stone rows running above them, a WPA plaque, and a small later brick '
'piece on the east side.',
accn='By the stadium at the north end of Broadway. Look from the lot outside the gate.',
links=[LND('sites/swosu-milam-stadium-field-house-weatherford-ok/')],
builder='Works Progress Administration',archw='The Living New Deal names the WPA and shows its plaque.',
brick='some',bcol='mixed',stars='2'),

N('wpa-shops-recreation-building-weatherford-ok','WPA Shops and Recreation Building','Weatherford','ok','school','standing',35.53030,-98.70984,'site','view','drive','','1938–1939',
'A stone building put up by the WPA for the college and now used by the Weatherford public schools. Records describe two of them '
'on North Broadway: a Recreation Building of 1938, now an art studio, and a Shops and Recreation Building of 1939, now the '
'schools\' maintenance shop.',
look='Native sandstone, one story on Broadway and two at the back where the ground drops, with a hipped shingle roof and boarded '
'openings below. The satellite picture shows one building of that sort here, so the two records may be of the same one.',
accn='West side of North Broadway, across from the public school. School property: look from the street.',
links=[LND('sites/swosu-shops-and-recreation-building-weatherford-ok/'),LND('sites/swosu-recreation-building-weatherford-ok/'),WM('WM1091C_SW_College_Recreation_Building_Weatherford_OK'),WPA],
conf='mixed',builder='Works Progress Administration',archw='The Living New Deal and the state survey name the WPA.',
brick='no',bcol='none',stars='2'),

N('weatherford-armory-ok','Weatherford Armory','Weatherford','ok','gov','standing',35.52527,-98.71013,'exact','view','walk','','1935–1937',
'A National Guard armory for an artillery unit, built by local men on relief under the WPA. Like the one in Clinton it is made of brick '
'from the state penitentiary at McAlester. The job brought $45,000 into the town.',
look='Red brick with a stepped, notched parapet and a grand doorway cast in concrete. Over each window is an upright panel of '
'herringbone brick, and the west wall of the drill hall has a five-part panel of patterns. A gasoline pump was still standing by the garage when '
'the form was written.',
accn='123 West Rainey Avenue at 8th Street, a block off Main. Look from the street.',
links=[FORM('8b1206e5-522e-4813-abd5-c7316ef74b7b'),R66W],
arch='Bryan W. Nolen',builder='Works Progress Administration',
archw='The National Register form names Bryan W. Nolen as supervising architect and the WPA as builder.',
brick='yes',bcol='red',stars='2'),

N('weatherford-post-office-ok','Weatherford Post Office and its mural','Weatherford','ok','post','standing',35.52733,-98.70744,'exact','open','walk','','1937–1938',
'A small New Deal post office with its mural still on the lobby wall: "Terminus of the Railroad", painted in 1939 by Oscar E. '
'Berninghaus.',
look='High over the postmaster\'s door, oil on canvas: a small depot, a locomotive pulling in, and covered wagons and horses waiting beside '
'the track. Outside, one story of brick, with an addition of the 1980s on the east side made to match.',
accn='107 East Franklin Avenue. A working post office: go in during lobby hours.',
links=[WM('WM107C4_Terminus_of_the_Railroad_post_office_Weatherford_OK','Waymark: the mural'),WM('WM107C0_Post_Office_Weatherford_OK','Waymark: the building'),LND('projects/post-office-weatherford-ok/')],
arch='Louis A. Simon',builder='Upchurch Construction Co.',
archw='The cornerstone names Louis A. Simon as Supervising Architect of the Treasury. The Living New Deal names Upchurch Construction Co. as contractor.',
stone='Henry Morgenthau Jr. Secretary of the Treasury James A. Farley Postmaster General Louis A. Simon Supervising Architect Neal A. Melick Supervising Engineer 1937',
stonew='Quoted on a waymark page.',
hours='?',brick='?',stars='3'),

N('blair-cabin-weatherford-ok','Blair Cabin','Weatherford','ok','house','standing',35.52693,-98.70742,'exact','public','walk','','before 1892',
'A one-room log cabin about 10 by 12 feet that William Blair found empty on a canyon bank in April 1892, when this land was opened to '
'settlers. Blair thought trappers had built it ten or fifteen years before. It was moved into town in 1999, and its marker calls it the oldest building in Weatherford.',
look='Hand-hewn logs under a small gabled roof, standing alone on a lawn across from the post office.',
hook='Older than the town and older than the opening of the land.',
accn='Southeast corner of East Franklin Avenue and Custer Street. Open lawn beside the sidewalk. Moved here from its first site.',
links=[WM('WM10785_Blair_Cabin_Weatherford_OK'),L('Marker page','https://www.hmdb.org/m.asp?m=266704'),R66W],
brick='no',bcol='none',stars='3'),

N('german-national-bank-weatherford-ok','German National Bank','Weatherford','ok','bank','standing',35.52640,-98.70880,'site','view','walk','','1909',
'A bank founded by the town\'s many German settlers, whose name became a problem in the First World War. The sign was covered and it became the '
'Liberty National Bank. After the building was bought in 1980 for a clothing store, a painter was asked to look behind the '
'black slate over the old sign, and the German name came back into view.',
look='A front of white stone with two Doric columns, "German National Bank" across it and "1909" above. The corner building '
'next to it was the Cain Hotel. The vault was used to store clothes.',
hook='The name was hidden under black slate for more than sixty years.',
accn='North side of West Main Street, near the Broadway corner. A shop: look from the sidewalk.',
links=[L('News 9 (2011)','https://www.news9.com/story/14973766/road-trip-oklahoma-the-german-national-bank&c=4075701247105711747&mkt=en-us'),R66W],
brick='?',stars='3'),

N('lyles-conoco-weatherford-ok','Lyle\'s Conoco','Weatherford','ok','shop','standing',35.52629,-98.71037,'exact','view','walk','','about 1940',
'One of three survivors of the four filling stations that once faced each other where Main Street, then Route 66, meets 8th Street. '
'Conoco liked its stations of the 1930s and 1940s to look like cottages.',
look='A small steep-gabled building with a brick gable end, at the corner. Across the way are the old Wright\'s Mobil, opened in the '
'1930s as a Magnolia station, and a former Skelly.',
accn='233 West Main Street at 8th. A private business: look from the sidewalk.',
links=[R66W],
brick='?',stars='2'),

N('owl-blacksmith-shop-weatherford-ok','Owl Blacksmith Shop and schoolhouse, Heartland of America Museum','Weatherford','ok','shop','standing',35.52957,-98.68552,'site','open','walk','','about 1909',
'A row of small old buildings gathered behind the Heartland of America Museum. A Route 66 guide says the blacksmith shop is the Owl, a '
'National Register building that the Cotter family ran for some seventy years at 208 West Rainey, moved here. A 2021 visitor\'s page calls the shop at the museum '
'Barthel\'s and dates it to about the 1930s, so it is not settled whose it was.',
look='A plain gabled wooden smithy, a one-room schoolhouse, a pioneer jail and a restored Valentine diner, a prefabricated roadside cafe that '
'stood on Main Street and is said to have fed Elvis Presley. A small wind turbine stands over the shop.',
accn='1600 South Frontage Road, east of town. Museum admission (it was $6 in 2021).',
links=[R66W,WM('WM1462H_Barthels_Blacksmith_Shop_Weatherford_OK'),FORM('62912570-23e3-4b4d-a859-7711b169d28a','National Register file, Owl Blacksmith Shop'),L('The museum','https://www.oklahomaheartlandmuseum.com/about')],
hours='Tue to Sat 9 to 5 in fall and winter',
conf='mixed',brick='no',bcol='none',stars='3'),

N('custer-county-courthouse-arapaho-ok','Custer County Courthouse','Arapaho','ok','gov','standing',35.57921,-98.95994,'exact','view','walk','','1935–1936',
'The first courthouse, of 1894, burned in 1896, and the county was run from various buildings and the Coleman Hotel until the Public Works Administration paid for this one, at about $100,000. '
'Clinton and Custer City tried to take the county seat away in elections in 1908, 1909 and 1921, and lost.',
look='A Depression-era Neoclassical block of red brick and concrete, half hidden by shade trees on its south lawn. Wings of 1985 '
'and other additions spread to either side.',
accn='Broadway and B Street. A working courthouse, open on business days: look round the outside freely.',
links=[ENC('AR001','Arapaho'),L('courthouses.co','https://courthouses.co/?p=26011'),L('uscountycourthouses.org','https://www.uscountycourthouses.org/?p=24658')],
arch='Forrest Butler',builder='Sam S. Laughlin',
archw='courthouses.co names Forrest Butler as architect and Sam S. Laughlin as contractor, both of Oklahoma City.',
brick='yes',bcol='red',stars='2'),

N('first-national-bank-custer-city-ok','First National Bank of Custer City','Custer City','ok','bank','standing',35.66430,-98.88379,'exact','view','walk','','1903',
'A two-story brick bank put up when Custer City was a brand new town. Doctors, dentists and lodges had the rooms upstairs. It stayed a '
'bank until 1976, and a church group\'s second-hand clothing store followed.',
look='A corner parapet that rises to a point, with "1903" and "First National Bank" in white concrete letters. Red '
'brick all round, with arched window heads along the Broadway side.',
accn='Southwest corner of Main Street and Broadway. Look from the sidewalk.',
links=[FORM('531e12e4-f4a6-4368-a802-242660bb3dbd'),FORM('fec2235e-16f1-49b1-940c-11d999793703','Pictures of 1984 (PDF)'),ENC('CU009','Custer City')],
brick='yes',bcol='red',stars='2'),

N('butler-jail-ok','Butler Jail','Butler','ok','jail','standing',35.63641,-99.18742,'exact','view','walk','','1930',
'A town lockup, or calaboose, poured in concrete in 1930 with about $400 that the citizens raised. Two local men, Henry Cox and Bert '
'Glenn, did much of the work. The state\'s survey of old calabooses (2023) counts it as eligible for the National Register.',
look='A bare concrete box 12 by 14 feet with walls 8 inches thick and two cells inside. Through the window, a visitor found the inside '
'nearly as it was left.',
accn='In the middle of Butler, in a small paved plot beside the former Theo Barker building. See it from outside.',
links=[L('Abandoned Oklahoma','https://abandonedok.com/butler-jail'),L('State survey of calabooses, 2023 (PDF)','https://www.okhistory.org/shpo/archive/calaboosesinOK.pdf')],
builder='Henry Cox; Bert Glenn',archw='Abandoned Oklahoma says the two did much of the building.',
brick='no',bcol='none',stars='3'),

N('jabbok-orphanage-site-thomas-ok','Jabbok Orphanage and Bible School site','Thomas','ok','inst','marker',35.742977,-98.7563,'site','public','drive','','1901–1955',
'Abe Eisenhower, an uncle of President Dwight D. Eisenhower, and Anna Eisenhower opened an orphanage on their homestead near here in '
'1901. The Brethren in Christ church took it on in 1909. Children lived there until 1923 or 1924, and a Bible school used the '
'place from 1925 to 1955. The buildings are gone.',
look='A roadside marker where the two highways meet, and a memorial stone at the south edge of the Thomas cemetery, near '
'35.73815, -98.75666, that remembers the school\'s students (205 by the stone, 305 by one article).',
accn='Highways 33 and 47, at the west side of Thomas. Pull off clear of the junction.',
links=[L('BlogOklahoma: the marker','https://blogoklahoma.us/places/county/custer/jabbok-orphanage-school-marker-207'),L('BlogOklahoma: the memorial stone','https://blogoklahoma.us/places/county/custer/jabbok-orphanage-school-memorial-461'),L('Brethren in Christ Historical Society','https://bic-history.org/photo-friday-remembering-jabbok/'),ENC('TH006','Thomas')],
conf='mixed',brick='?',stars='1'),

N('langston-jail-ok','Langston Jail','Langston','ok','jail','standing',35.94329,-97.25064,'site','view','walk','','1935',
'A one-room stone jail built in 1935 with Federal Emergency Relief Administration money. It is the only jail known to have been built by '
'that agency in one of the nation\'s historic All-Black towns. Its listing on the National Register was announced in March 2025.',
look='A tiny square building of native stone under trees, on a side street of the old town.',
accn='205 Drexel Street. Look from the street. The satellite picture shows a very small old roof on East Drexel at that number, with a path to the road, but no '
'source read says east or west, so check on the ground.',
links=[L('Guthrie News Page (2025)','https://guthrienewspage.com/langston-jail-added-to-national-register-of-historic-places')],
conf='mixed',brick='no',bcol='none',stars='3'),

N('sapulpa-masonic-temple-collins-building-ok','Sapulpa Masonic Temple (Collins Building)','Sapulpa','ok','lodge','standing',35.99791,-96.10914,'exact','view','walk','','1925',
'A lodge hall whose cornerstone was laid in April 1925. The Masons sold it in the early 1940s to a glass company, and it became the Collins Building. Creek County '
'has had offices in it since the early 1990s.',
look='Three stories of blond brick over a tall stone base, with four stone Doric columns at the front and a clay tile roof. The windows '
'are replacements.',
accn='312 East Lee Avenue, downtown. County offices: look from the street.',
links=[WM('WMH37Z_1925_Masonic_Lodge_Sapulpa_OK')],
stone='Sapulpa Lodge / 170 A.F. & A.M. / Laid by / G.B. Bristow / Grand Master / April 20, 1925 / A.L. 5925',
stonew='Quoted on a waymark page with a picture.',
brick='no',bcol='buff',stars='2'),
]

PIN_NOTES={
'mclain-rogers-park-clinton-ok':'On the north part of the park, between the stone theater and the drive; the fan of benches and the white dome show on the satellite picture.',
'clinton-armory-ok':'On the building with the rounded drill hall roof at 13th and Opal.',
'crawford-house-clinton-ok':'On the corner house at the street address.',
'y-service-station-cafe-clinton-ok':'On the narrow building in the fork, with its pointed north end.',
'clinton-firehouse-66-ok':'On the flat roof at the street address, on the corner lot.',
'southwest-playhouse-exhibit-building-clinton-ok':'On the south hall of the two that stand in line on 6th Street.',
'first-presbyterian-church-the-social-clinton-ok':'On the gabled sanctuary roof beside the garden with its shade sails.',
'redland-rialto-theater-clinton-ok':'On the roof behind the address on the south side of Frisco; the front could not be told from above.',
'frisco-avenue-downtown-clinton-ok':'In the street, in the middle of the old blocks.',
'clinton-oklahoma-western-depot-clinton-ok':'On the long narrow roof half under trees at the corner the source gives.',
'mohawk-lodge-indian-store-clinton-ok':'On the store building by the old road.',
'route-66-railroad-underpass-clinton-ok':'Where the railroad crosses over the old road.',
'dry-creek-bridge-route-66-clinton-ok':'On the deck, at the position the bridge survey gives.',
'bear-creek-bridge-route-66-ok':'On the truss, whose steel shows on the satellite picture.',
'swosu-science-building-weatherford-ok':'On the T-shaped building with the columned porch facing south.',
'swosu-chapel-weatherford-ok':'On the tiny roof between the paths south of the Science Building.',
'milam-stadium-field-house-weatherford-ok':'On the small flat-roofed building by the southeast corner of the field.',
'wpa-shops-recreation-building-weatherford-ok':'On the dark hipped roof west of Broadway, the only building there that fits the description.',
'weatherford-armory-ok':'On the building with the rounded drill hall roof at 8th and Rainey.',
'weatherford-post-office-ok':'On the building north of Franklin, east of Custer Street.',
'blair-cabin-weatherford-ok':'On the small dark roof alone on the lawn.',
'german-national-bank-weatherford-ok':'On the north side of the block beside the Broadway corner building; which roof is the bank could not be told from above.',
'lyles-conoco-weatherford-ok':'On the building at the northeast corner of Main and 8th.',
'owl-blacksmith-shop-weatherford-ok':'On the row of three small buildings behind the museum; which is the smithy could not be told from above.',
'custer-county-courthouse-arapaho-ok':'On the long flat-roofed courthouse, near the middle of its south front.',
'first-national-bank-custer-city-ok':'On the building at the southwest corner of the crossing, which casts a tall shadow.',
'butler-jail-ok':'On the tiny roof under a tree in the paved plot.',
'jabbok-orphanage-site-thomas-ok':'At the highway junction the marker page gives; the marker itself is too small to see.',
'langston-jail-ok':'On a very small roof with a path to the road at 205 East Drexel; a likely match, not a certain one.',
'sapulpa-masonic-temple-collins-building-ok':'On the long building with the reddish roof on the north side of Lee.',
}
