#!/usr/bin/env python3
# Cleveland County, Oklahoma (Norman, Moore, Lexington, Stella), batch ok_ndqf, December 27, 2026, with one Texas lead
# (Galveston). Sources: National Register forms, the university's and the city's historical markers on the Historical
# Marker Database, SAH Archipedia, the state's 1987 survey of WPA buildings, the Living New Deal, the Moore-Lindsay
# museum, Great American Stations, Preservation Oklahoma, News 9, TravelOK, OU Daily and the state health department.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(u): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+u)
def HM(n,t='Historical marker'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)

BATCH={'key':'ok_ndqf','label':'Oklahoma: Cleveland County','added':'2026-12-27 12:51'}

PLACES=[
N('downtown-norman-ok','Downtown Norman historic district','Norman','ok','town','standing',35.2218,-97.4415,'site','public','walk','','1890–1920s',
'Norman was settled in the land run of April 22, 1889, and its Main Street was rebuilt in brick after two fires. The first, in the '
'summer of 1902, took nearly all the wooden buildings on the south side of the 100 block. The second, in the fall of 1923, gutted '
'much of the south side of the 200 block, where dynamite and shells in the store stock exploded. A marker says the first TG&Y '
'dime store in the country opened on this street in 1936.',
look='Two blocks of brick store fronts on East Main Street. Look for the old City National Bank of 1922, with six two-story Ionic '
'columns; the Seawell Opera House of 1890 at 111 to 113, which was the town\'s first three-story building; and the pressed-iron cornice '
'of the Central Block of 1891 at 217 to 225. A red brick interurban trolley station of 1913 stands apart, west of the tracks.',
accn='See it from the public sidewalks. The buildings are businesses. Markers on both sides of the street tell what stood in each block.',
links=[NR('8f849365-0962-4c61-bc71-b2daa181dfc6'),HM(279615,'Marker: 100 block, south side'),HM(279611,'Marker: 200 block, south side'),HM(279607,'Marker: the first TG&Y')],
brick='some',bcol='mixed',stars='3'),

N('sooner-theatre-norman','Sooner Theatre','Norman','ok','theatre','standing',35.22132,-97.4433,'exact','open','walk','','1928–1929',
'Harold Gimeno designed, built and owned this Spanish movie house, Norman\'s first for talking pictures. It opened on February 10, '
'1929, with "Alias Jimmy Valentine". His father Patricio, who taught art at the university, painted the ceiling beams and '
'wall panels with him. It closed in the 1970s, was bought by the city in 1976 or 1977, and reopened in 1982.',
look='A front of yellow-buff brick and many-colored glazed tile, with limestone trim; the rest is red brick. Inside is a high vaulted '
'ceiling with great painted beams, coats of arms and stained glass lights. The National Register form describes a stage curtain '
'still carrying local merchants\' ads with two-digit telephone numbers.',
accn='101 East Main Street, at Jones Avenue. City property run by a nonprofit theater company: the inside is seen by going to a show.',
links=[L('SAH Archipedia','https://sah-archipedia.org/node/16923'),HM(278179),L('City of Norman','https://normanok.gov/locations/sooner-theatre')],
hours='?',arch='Harold Gimeno',archw='The marker and SAH Archipedia name Harold Gimeno as architect.',
brick='some',bcol='mixed',stars='4'),

N('norman-santa-fe-depot','Norman Santa Fe Depot','Norman','ok','rail','standing',35.2199,-97.44289,'exact','open','walk','','1909',
'The railroad named this stop for Abner Norman, a young surveyor whose crew had camped here in the 1870s. The first depot was a boxcar '
'with a telegraph set and "Norman" painted on the outside, put on the siding on July 4, 1887. The present brick depot followed in '
'1909. Passenger trains stopped in 1979, citizens had the building restored, and trains returned in 1999.',
look='One story of brick under a flat tile roof, with straight-edged gables that carry the round Santa Fe emblem, big scroll brackets '
'and a covered drive on one side. A round-arched window with a limestone keystone faces the tracks, where the telegraph operator sat.',
accn='200 South Jones Avenue. City property and a working Amtrak station, with an art gallery in the north end.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/90002203'),HM(278187),L('Great American Stations','https://www.greatamericanstations.com/stations/NOR')],
hours='Waiting room daily 8:50 am to 9:11 pm',arch='Lungsren & Carlson',archw='The National Register form names Lungsren & Carlson.',
brick='?',stars='3'),

N('moore-lindsay-house-norman','Moore-Lindsay House','Norman','ok','house','standing',35.22551,-97.44472,'exact','open','walk','','1899',
'William S. Moore, a banker and land investor, and his wife Agnes built this house ten years after the land run. They sold it in 1908 '
'to Harry Lindsay, who had a grain company and a lumberyard, and his wife Daisy, who was Agnes\'s niece. The city bought and restored it in the '
'1970s for the county\'s history museum.',
look='A yellow Queen Anne house in clapboard and shingles, with a turret under an iron finial, a saw-toothed iron crest along the '
'roof and a porthole window of red glass beside the door. Inside are oak woodwork and a curved stair.',
accn='508 North Peters Avenue, at Acres Street. Guided tours at 11 am, 1 and 3 pm; $5 for adults and teens, free for children 12 and '
'under and on the first Friday of the month. Park in the driveway off Acres Street or by Ruth Updegraff Park.',
links=[L('The museum: hours and tours','https://normanmuseum.org/hours-tours-and-location.html'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85002788'),HM(278261)],
hours='Tue to Sat 10 am to 5 pm',brick='no',bcol='none',stars='3'),

N('norman-old-post-office','Old Norman Post Office','Norman','ok','post','standing',35.22289,-97.44235,'exact','view','walk','','1932–1933',
'Norman waited twenty years for a federal building of its own. The Christy-Dolph Company of Dallas won the contract for $67,800 in 1932, and the post office '
'opened in February 1933. It served until 1965, and the next year it went to the city\'s school system.',
look='A small one-story building in blond brick on limestone, with a bright terra cotta cornice. Green marble columns and a black '
'marble beam frame the bronze doors. Behind the walls is a narrow catwalk with slots, from which inspectors could watch the clerks unseen.',
accn='207 East Gray Street. School district property: look from the street.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/00001573'),HM(278272)],
arch='James A. Wetmore',builder='Christy-Dolph Construction Co.',archw='The National Register form names James A. Wetmore, Acting Supervising Architect of the Treasury, and the contractor.',
stone='A.W. MELLON/SECRETARY OF THE TREASURY/James A. Wetmore/Acting Supervising Architect/1932',stonew='The cornerstone as the National Register form quotes it.',
brick='no',bcol='buff',stars='2'),

N('norman-old-library-ok','Old Norman Public Library','Norman','ok','library','standing',35.2191,-97.44007,'exact','view','walk','','1929',
'The town\'s library had lived over a store, in a photographer\'s studio, in the Episcopal church and in the Methodist church basement. In November '
'1928 voters approved $25,000 for a building of its own, by a margin of 83 votes. It opened on December 19, 1929, and served '
'until 1966. In 2000 it was the senior citizens\' center.',
look='A low blond brick building on a raised basement, with arched windows and a tall arched entry between columns in the center. '
'Flat-roofed wings of the 1970s and 1980 stand behind.',
accn='329 South Peters Avenue. City property: look from the street. Its present use and hours were not checked.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/00001581'),HM(278275)],
arch='Hawk and Parr',builder='Barbour and Short',archw='The marker and the National Register form name Hawk and Parr of Oklahoma City, and Barbour and Short as builders.',
brick='no',bcol='buff',stars='2'),

N('andrews-park-norman','Andrews Park amphitheater','Norman','ok','park','standing',35.22326,-97.44851,'exact','public','walk','','1934–1937',
'A park since the town was platted, it held a motor tourists\' camp and a small zoo in the 1920s. Between 1934 and 1937 '
'three New Deal agencies (the FERA, WPA and NYA) built its stonework. It was renamed in 1956 for Abe Andrews, the city\'s '
'park superintendent, who had overseen much of the work.',
look='A half circle of native stone seats, twenty rows deep with rose-colored concrete caps, facing a stage. Near it are stone gates, '
'a stone-lined ditch with two stone footbridges, and two stone bathhouses from a lost wading pool; one is now a roofless picnic area.',
accn='A city park at Daws Street and Webster Avenue, with a stone-curbed parking lot beside the amphitheater.',
th=[35.22355,-97.44914],thn='Andrews Park lot, North Webster Avenue',
links=[L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/509ddcf1-a357-4805-932d-b911cd6b2c6e'),HM(278193),L('Waymarking: the park\'s features','https://waymarking.com/waymarks/wmK2VT_Abe_Andrews_Park_Norman_City_Park_Norman_OK')],
brick='?',stars='3'),

N('casa-blanca-norman','Casa Blanca (Alpha Chi Omega house)','Norman','ok','house','standing',35.21139,-97.44156,'exact','view','walk','','1925',
'A sorority, Alpha Chi Omega, finished this Mission style house across from the campus in September 1925. It was restored as offices in 1988.',
look='Two stucco wings meet at a slant behind a curved gable cut through by an arch, like a mission bell wall. Blue twisted wooden columns '
'divide the arched windows, and the roofs are red Spanish tile.',
accn='103 West Boyd Street, at Jenkins Avenue. Private offices: look from the sidewalk.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/90000123'),HM(278765)],
brick='no',bcol='none',stars='2'),

N('beta-theta-pi-house-norman','Beta Theta Pi house','Norman','ok','house','standing',35.20717,-97.45061,'exact','view','walk','','1927–1929',
'Harold Gimeno was a young architect at the start of his career when a fraternity gave him this commission. The National Register form '
'says that of all the elegant houses that student societies built in the 1920s, "the Beta\'s at OU outdid all the others".',
look='Three stories of limestone under a tile roof, a hundred feet long, with a half-round portico rising the full height of the front. '
'It stands well back behind a wide lawn.',
accn='800 Chautauqua Avenue, at Brooks Street. Private, and people live there: look from the sidewalk.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/82003675')],
arch='Harold Gimeno',archw='The National Register form names Harold Gimeno.',brick='no',bcol='none',stars='2'),

N('patricio-gimeno-house-norman','Patricio Gimeno House','Norman','ok','house','standing',35.20551,-97.44825,'exact','view','walk','','1927',
'Harold Gimeno, the architect of the Sooner Theatre, designed this house for his father Patricio, who taught in the university\'s School of Art. '
'The next house is by him too, in the same Spanish manner.',
look='An off-white stucco house over concrete walls more than a foot thick, under a many-colored tile roof. The limestone doorway is a burst of palm leaves, '
'shields and torches with stained glass lanterns, and the chimney ends in a tiny bell tower with arched openings.',
accn='800 Elm Avenue, at Parsons Street, on the west edge of the campus. A private house: look from the sidewalk.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/91001902')],
arch='Harold Gimeno',archw='The National Register form names Harold Gimeno.',brick='no',bcol='none',stars='3'),

N('jacobson-house-norman','Jacobson House','Norman','ok','house','standing',35.21078,-97.44989,'exact','open','walk','','1918',
'Oscar Jacobson, who ran the university\'s School of Art, designed this house for himself. In the late 1920s he brought a group of young Kiowa '
'painters to study at the university, sent their work touring the country, and in 1928 sent it to Prague, where it was praised at once. '
'The university later planned to clear the house for parking. Citizens saved it, and it is now a Native American art center. The National Register form says it was '
'finished in 1918; other accounts say 1916 or 1917.',
look='A low stucco house in a style he called Pompeian: one story, flat roofed, with porches on plain Doric columns, a row of urns and '
'a round relief on the front wall. A tall tile-capped wall hides the courtyard.',
accn='609 Chautauqua Avenue. Run by volunteers: check the center\'s site for gallery days, or ask for an appointment about a week ahead.',
links=[L('Jacobson House: visits','https://www.jacobsonhouse.art/appointment'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86003466')],
hours='?',conf='mixed',arch='Oscar B. Jacobson',archw='The National Register form says Jacobson designed the house himself.',brick='no',bcol='none',stars='3'),

N('boyd-house-norman','Boyd House','Norman','ok','house','standing',35.21158,-97.44621,'exact','view','walk','','1906',
'David Ross Boyd, the university\'s first president, built it as his own plain two-story house. The state bought it in 1914 for the '
'presidents, and Stratton Brooks gave it its wings and columns. He paid for the columns himself, and the story '
'goes that the university let his children study free in return. The marker gives 1906 for the house, the National Register form about 1903.',
look='A white house with a balcony behind four massive Ionic columns, facing the north end of the campus.',
accn='West Boyd Street, on the campus edge. The university president\'s home: look from the sidewalk.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76001558'),HM(278633)],
conf='mixed',brick='no',bcol='none',stars='2'),

N('evans-hall-ou-norman','Evans Hall','Norman','ok','school','standing',35.2085,-97.44569,'exact','view','walk','','1912',
'The university\'s first main building burned in 1903 and the second on December 20, 1907. Vernon Parrington, a professor of English, '
'argued that the third should be Gothic, and President Grant Evans had it built that way. Frank Lloyd Wright later called the '
'style "Cherokee Gothic", and the name stuck. Evans lost his post in 1911 and never worked in the hall that bears his name.',
look='Dark and pale brick with light gray stone buttresses and carved figures, at the south end of the Parrington Oval. The great library '
'behind it carries on the style.',
accn='On the Parrington Oval, a public university campus. A working office building: look from the lawns and walks.',
links=[HM(278492),W('Cherokee Gothic')],
brick='?',stars='3'),

N('old-science-hall-ou-norman','Old Science Hall','Norman','ok','school','standing',35.20889,-97.44627,'exact','view','walk','','1904',
'The oldest building left on the campus. It replaced the university\'s first building, which burned on the night of January 6, 1903; work on this one '
'began at once, and it opened in 1904. The first three professors that President Boyd hired all taught in it. '
'It has been the Beatrice Carr Wallace Old Science Hall since 2006.',
look='A small early building on the west side of the Parrington Oval, older than the Gothic halls around it.',
accn='On the Parrington Oval, a public university campus. In use by the university: look from the walks.',
links=[HM(278502)],brick='?',stars='2'),

N('monnet-hall-ou-norman','Monnet Hall (the Law Barn)','Norman','ok','school','standing',35.20941,-97.44515,'exact','view','walk','','1913',
'Built for the law school, which had been living in the library basement, and long called the Law Barn. At the dedication on March '
'4, 1914, it was named for the school\'s first dean, Julien Monnet, at the unanimous request of his students. The university\'s '
'Western History Collections were read here from the 1970s until the reading room closed in May 2026.',
look='A university hall of 1913 on the east side of the Parrington Oval, next to the old Carnegie library.',
accn='On the Parrington Oval, a public university campus. Used for storage of collections in 2026, with no reading room: look from the walks.',
links=[HM(278755),L('OU Daily on the move, 2026','https://www.oudaily.com/news/ou-western-history-collections-monnet-hall-bizzell-memorial-library/article_2e4fd909-0e73-45ec-babc-a02238400a55.html')],
brick='?',stars='2'),

N('oklahoma-memorial-union-norman','Oklahoma Memorial Union','Norman','ok','school','standing',35.20936,-97.44436,'exact','open','walk','','1928, 1936',
'Built with the football stadium as a memorial to the students who died in World War I, and finished in November 1928. In 1931 a state '
'senator had it investigated for gambling; the only evidence was a student who had heard another bet a dime on a game of pool. The '
'clock tower was added by the WPA in 1936.',
look='A big student union with a WPA clock tower. The state\'s 1987 survey describes the tower as brick. Wings of 1951 and later additions '
'surround the first building.',
accn='900 Asp Avenue. The student union, open to visitors, with a parking garage beside it.',
links=[HM(278452),L('Living New Deal: the tower','https://livingnewdeal.org/projects/ou-memorial-union-tower-norman-ok/'),L('Oklahoma WPA survey (PDF)','https://okhistory.org/shpo/archive/wpa6cleveland.pdf')],
hours='?',brick='?',stars='2'),

N('holmberg-hall-ou-norman','Holmberg Hall','Norman','ok','theatre','standing',35.21018,-97.44663,'site','open','walk','','1918',
'The university\'s auditorium, renamed in 1938 for Fredrik Holmberg, the Swedish-born dean who built up its fine arts school and founded the Oklahoma '
'City Symphony. In 2005 it became part of the Reynolds Performing Arts Center, with a gift that paid for its restoration.',
look='The old auditorium is the front part of the larger arts center, with a new dance wing beside it.',
accn='On the campus, at 560 Parrington Oval. Go to a performance to see the inside.',
links=[HM(278639)],hours='?',brick='?',stars='2'),

N('whitehand-hall-ou-norman','Whitehand Hall (Albert Pike Hall)','Norman','ok','lodge','standing',35.21171,-97.44533,'site','view','walk','','1921',
'The Masons of McAlester opened this as Albert Pike Hall, a dormitory for men at the university. The university bought it in 1946 and '
'named it for Robert Whitehand, a playwright on its drama faculty who was killed when his plane went down over France in March 1945.',
look='A former dormitory on the north edge of the campus, facing the Boyd Street shops. It holds university offices.',
accn='339 West Boyd Street. University offices: look from the sidewalk.',
links=[HM(278637)],brick='?',stars='2'),

N('university-of-oklahoma-armory','University of Oklahoma Armory','Norman','ok','fort','standing',35.20688,-97.44381,'exact','view','walk','','1919',
'The university\'s first cadets drilled for a year with wooden rifles that two professors had carved. Their armory was '
'finished in 1919 for $65,000, and it housed sixty horses, nine guns, tractors and trucks as well as the students\' rifles. In 1927 the '
'potter John Frank built the university\'s first kiln in it, before he went on to found Frankoma Pottery.',
look='A brick hall got up as a Gothic castle, with four crenellated corner towers, rows of buttresses and a pointed arch in the gable. '
'The football stadium now stands right behind it.',
accn='103 West Brooks Street, on the campus. Still used by the Army and Navy cadet programs: look from the street.',
links=[NR('ea546795-12f0-4c04-a780-a35593b2fb96'),HM(277198),HM(276687,'Marker: John Frank\'s studio')],
arch='Jewell Hicks',archw='The National Register form names Jewell Hicks.',brick='?',stars='3'),

N('norman-ioof-cemetery','Norman IOOF Cemetery and the hospital fire memorial','Norman','ok','burial','standing',35.24455,-97.43874,'site','public','drive','','1891',
'The town\'s Odd Fellows cemetery, opened in 1891. On April 13, 1918, a fire at the state mental hospital killed about forty patients, most of them boys and young '
'men. Only one, Ona Havill, was claimed by a family. The rest went into a mass grave that nobody marked. In 2015 ground imaging '
'found disturbed soil here, and a stone with 39 names was unveiled on the fire\'s 97th anniversary.',
look='A large old cemetery with the 2015 memorial stone, family mausoleums, and several carved stone tree trunks put up by the '
'Woodmen of the World, among them that of Thomas Wall, 1900. A Catholic cemetery adjoins it.',
accn='1913 North Porter Avenue, at Rock Creek Road. An active cemetery with drives through it: visit by day.',
links=[L('A visit, with the story of the fire','https://adventuresincemeteryhopping.com/2022/12/02/okie-road-trip-2019-the-sooner-the-better-at-norman-okla-s-independent-order-of-odd-fellows-cemetery-part-ii/'),L('State health department, 2022','https://oklahoma.gov/odmhsas/about/public-information/press-releases-and-other-news/2022/gmh-staff-place-flags-to-remember-former-residents.html'),L('Oklahoma Cemeteries','https://okcemeteries.net/cleveland/normanioof/normanioof.htm')],
conf='mixed',brick='?',stars='3'),

N('rock-creek-road-hospital-cemetery','Central State Hospital cemetery','Norman','ok','burial','standing',35.24671,-97.42417,'site','view','drive','','1933',
'The state mental hospital opened this burial ground in 1933 for patients nobody claimed. The state counts about 500 graves. '
'Where the hospital buried its dead before 1933 is not clear. In 2022 its staff put a flag on every grave for the Fourth of July.',
look='Rows of small, plain concrete blocks with a name and dates cut in each and no ornament, some with the birth date missing.',
accn='At 12th Avenue NE and Rock Creek Road. State property: whether the gate is open to visitors was not found, so look from the road unless it is.',
links=[L('State health department, 2022','https://oklahoma.gov/odmhsas/about/public-information/press-releases-and-other-news/2022/gmh-staff-place-flags-to-remember-former-residents.html'),L('Explorersweb: the cemetery and the fire','https://explorersweb.com/urbex-sanitarium-rock-creek-road-cemetery-ioof-cemetery-and-the-fire-of-1918-2015-10-22-37995/')],
brick='no',bcol='none',stars='3'),

N('hollywood-corners-norman','Hollywood Corners','Norman','ok','shop','standing',35.27578,-97.4416,'exact','open','drive','','1925',
'A crossroads store north of town since 1925, with a dance hall and cabins behind it. Bob Wills played here. Local stories have Bonnie and Clyde '
'staying in the cabins, and the actor James Garner, who grew up in Norman, pumping gas out front.',
look='An old roadside store and dance hall at a country crossroads, with outdoor seating and a stage for music.',
accn='4712 North Porter Avenue, at Franklin Road. A food and music place in recent years, under changing owners: check that it is open before driving out.',
links=[L('News 9: Norman\'s hidden treasure','https://news9.com/story/14360083/hollywood-corners-normans-hidden-treasure'),L('TravelOK','https://www.travelok.com/listings/view.profile/id.24049')],
hours='?',brick='?',stars='3'),

N('moore-public-school-ok','Old Moore School','Moore','ok','school','standing',35.33998,-97.48718,'exact','view','drive','','1928',
'Until 1958 this was the only school in Moore, with all twelve grades under one roof. It stopped being a school in 1983 and passed to '
'developers in 1999; the school district later bought it back for $965,000 to use again. A stone on the lawn tells '
'that Washington Irving, touring the prairies in 1832, camped nearby.',
look='Two stories of brick with a pointed stone entrance, and wings of 1938 and 1941 matched so closely that they are hard to pick out. '
'The basketball court was once the stage of the auditorium. On the lawn are columns given by the classes of 1930, 1944 and 1945.',
accn='At NW 1st Street and Broadway. School district property: look from the street. Whether it has reopened was not found.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84000379'),L('The Oklahoman: the school comes back','https://www.aol.com/iconic-100-old-moore-high-120203017.html')],
builder='Norman Builders Lumber Company',archw='The National Register form names the lumber company as builder.',brick='?',stars='2'),

N('union-school-stella-ok','Union School','Stella','ok','school','standing',35.31815,-97.19521,'exact','view','drive','','c.1936',
'The two-room school for Black children of the Stella country. In August 1955 all of Stella\'s children were to be taught together in it. '
'On the first day eleven Black and two white children came. White parents went to court and kept theirs away, the whole school board resigned, and the mixed '
'school was moved to the white school at the crossroads, a building of much the same size and kind. The Register form dates the building to about 1936; Preservation Oklahoma says it was a Rosenwald school of 1927 or 1928.',
look='A long frame building with boarded windows, deep eaves and a red brick chimney, on a rise behind a rough stone wall. The wall is '
'the WPA\'s work, and "WPA 1940" stamps are pressed into the concrete steps.',
accn='At the corner of SE 149th Street (Stella Road) and South Luther Road, a mile east of the Stella crossroads. Empty and closed when last described: look from the road.',
links=[NR('de3824c3-68f2-40bb-a8d6-3873da85c0c5'),L('Preservation Oklahoma: endangered places','https://endangered.preservationok.org/union-community-center-of-stella/')],
conf='mixed',brick='some',bcol='mixed',stars='3'),

N('lexington-city-park-ok','Lexington City Park','Lexington','ok','park','standing',35.01453,-97.33371,'site','public','walk','','1935',
'A long narrow park along a creek in the middle of Lexington, laid out by the WPA in 1935 for $10,908. A pool and bathhouse went in '
'the same year; the pool has since been filled in.',
look='A low wall of native sandstone runs round the north end. The gazebo and the little covered footbridge at the south end are wood.',
accn='On SE 1st Street, between Broadway and Catalpa. A city park.',
links=[L('Living New Deal','https://livingnewdeal.org/projects/city-park-lexington-ok/'),L('Oklahoma WPA survey, 1987 (PDF)','https://okhistory.org/shpo/archive/wpa6cleveland.pdf')],
brick='?',stars='1'),

N('camp-holmes-treaty-marker-lexington','Camp Holmes treaty marker','Lexington','ok','landmark','marker',35.02061,-97.33622,'exact','public','drive','','1835',
'In August 1835 thousands of Comanche, Wichita and other Plains people camped for six weeks near here to make their first '
'treaty with the United States and with the Cherokee, Creek, Choctaw, Osage and Quapaw. Jesse Chisholm later kept a store at the same ground.',
look='A carved stone put up by the Colonial Dames. It says the camp was one mile to the northwest; nothing of the camp shows.',
accn='In \'89er Park, 815 North Main Street, where US 77 meets Main Street.',
links=[HM(144841),L('Lexington history','https://theheartofok.com/lexington-ok')],
brick='no',bcol='none',stars='1'),

N('galveston-state-psychopathic-hospital','Marvin Graves Building (State Psychopathic Hospital)','Galveston','tx','inst','standing',29.31135,-94.77977,'site','view','walk','','1931',
'Texas opened this mental hospital in 1931 and enlarged it in 1936. The hurricane of 1943 damaged it so badly that the state moved out, and '
'it stood empty until 1945, when the medical school took it over. It is named for Dr. Marvin Graves, who taught there.',
look='A hospital building of 1931, remodeled in 1959 and 1979, on the medical campus. It holds classrooms and offices.',
accn='On the University of Texas Medical Branch campus, off The Strand. A working university building: look from the sidewalk.',
links=[L('Asylum Projects','https://www.asylumprojects.org/index.php/Galveston_State_Psychopathic_Hospital'),L('Living New Deal','https://livingnewdeal.org/sites/galveston-state-psychopathic-hospital-improvements-galveston-tx/')],
brick='?',stars='1'),
]

PIN_NOTES={
'downtown-norman-ok':'Set on East Main Street near Peters Avenue, in the middle of the two blocks of East Main Street that the National Register form describes.',
'sooner-theatre-norman':'The mapped outline of the theater on OpenStreetMap.',
'norman-santa-fe-depot':'The mapped outline of the station on OpenStreetMap.',
'moore-lindsay-house-norman':'The museum as mapped on OpenStreetMap, which agrees with its street address.',
'norman-old-post-office':'Set on the roof of the building at the street address, 207 East Gray Street, from the aerial.',
'norman-old-library-ok':'The mapped outline of the building at 329 South Peters Avenue on OpenStreetMap.',
'andrews-park-norman':'Set on the half circle of seats, which shows plainly on the aerial.',
'casa-blanca-norman':'The mapped outline of the building at the corner given in the National Register form.',
'beta-theta-pi-house-norman':'The mapped outline of the building at 800 Chautauqua Avenue.',
'patricio-gimeno-house-norman':'The street address of 800 Elm Avenue.',
'jacobson-house-norman':'The mapped outline of the house on OpenStreetMap.',
'boyd-house-norman':'The mapped outline of the house on OpenStreetMap.',
'evans-hall-ou-norman':'The mapped outline of the hall on OpenStreetMap.',
'old-science-hall-ou-norman':'The mapped outline of the hall on OpenStreetMap.',
'monnet-hall-ou-norman':'The mapped outline of the hall on OpenStreetMap.',
'oklahoma-memorial-union-norman':'The mapped outline of the union on OpenStreetMap.',
'holmberg-hall-ou-norman':'The mapped outline of the arts center on OpenStreetMap, with the marker at its front.',
'whitehand-hall-ou-norman':'The mapped outline of the building at 339 West Boyd Street, beside its marker.',
'university-of-oklahoma-armory':'Set on the long hall beside the stadium on the aerial, which OpenStreetMap names as the armory.',
'norman-ioof-cemetery':'The middle of the cemetery as mapped on OpenStreetMap.',
'rock-creek-road-hospital-cemetery':'The middle of the cemetery as mapped on OpenStreetMap.',
'hollywood-corners-norman':'The restaurant as mapped on OpenStreetMap, which agrees with its street address.',
'moore-public-school-ok':'Set on the T-shaped building at the corner, from the aerial; the National Register point falls in the street beside it.',
'union-school-stella-ok':'Set on the one building on the corner lot the National Register form names, from the aerial.',
'lexington-city-park-ok':'The position the Living New Deal gives for the park.',
'camp-holmes-treaty-marker-lexington':'The position the Historical Marker Database gives for the stone.',
'galveston-state-psychopathic-hospital':'The building as mapped by name on OpenStreetMap.',
}
