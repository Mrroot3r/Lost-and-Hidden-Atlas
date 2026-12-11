# December 11, 2026: places taken from the leads queue, each checked in sources opened for this batch.
# Switzer School: the National Register record and Missouri's copy of the 2009 nomination, and Flatland KC on the 2016 loft
# conversion. Bethany Place: Wikipedia on the College of the Sisters of Bethany, the Episcopal Diocese of Kansas (2021), and
# Lost Womyn's Space. Temple Adath Israel: Wikipedia and the Register record (the scanned form has no readable text).
# Paul Smith's power company complex: Wikipedia, the Register record and Historic Saranac Lake's LocalWiki page. Hall of
# Graduate Studies: Wikipedia. Hopewell Junction Depot: the Town of East Fishkill's 2001 historic structures survey and
# Destination Dutchess. Eastern State Hospital Cemetery: Wikipedia, the Kentucky Archaeological Survey, WEKU (2013) and
# Kentucky Historic Institutions. Cushing Hotel: Wikipedia and the Afton House Inn's own pages. Three of the names came
# from videos; nothing here comes from a video.
from data_b import N
from data_ma import W

BATCH={'key':'leads_zgce','label':'Leads: eight places from Kansas City to Saranac Lake','added':'2026-12-11 00:52'}

NRIS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('switzer-school-kansas-city','Switzer School Buildings (Switzer Lofts)','Kansas City, Missouri','kcmo','civic','standing',39.08984,-94.59413,'site','view','walk','','1899–1958',
  'A public school complex on the West Side, five linked brick buildings from 1899 to 1958 between Madison Avenue and Summit Street. The oldest, Switzer School of 1899, is a two-and-a-half-story Italian Renaissance Revival building by the Kansas City architect Charles A. Smith; Smith also drew West Side Junior High (1926), and a PWA Art Deco addition followed in 1939. An earlier Switzer building on the site was razed in 1939. The school was vacant when it was listed on the National Register in 2009, and in 2016 the buildings opened as 114 apartments.',
  look='The 1899 building at 1829 Madison Avenue: projecting wings round a recessed centre, a rusticated base, a porch on paired Doric columns, tall arched windows between brick pilasters, and a bracketed sheet-metal cornice. The 1926 junior high on Summit Street is tan brick. The later buildings of 1956 to 1962 are plain modern blocks. The insides are now apartments; interior not checked.',
  accn='Privately owned apartments (Switzer Lofts). Seen from the public sidewalks of Madison Avenue, Summit Street and West 18th Street; no public access inside. Street parking.',
  links=[['National Register record 09001098',NRIS+'09001098'],['National Register form (Missouri State Parks)','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/switzer-school-buildings.pdf'],['Flatland KC: Switzer Lofts','https://flatlandkc.org/?p=182715']],
  brick='?', arch='Charles A. Smith',
  archw='National Register form (2009): Switzer School of 1899 and West Side Jr. High of 1926 designed by Charles A. Smith; later additions by others'),

N('bethany-place-topeka','Bethany Place (College of the Sisters of Bethany)','Topeka, Kansas','ks','civic','standing',39.0498,-95.6849,'area','view','walk','','1861–1928',
  'The Episcopal girls\' school of Kansas, chartered by the territorial legislature on February 2, 1861 as the Episcopal Female Seminary of Topeka and renamed the College of the Sisters of Bethany in 1872, when it moved to a 20-acre tract between Polk and Western, 8th and 10th. Grace Cathedral was built on the north-east corner of the grounds. The college closed in 1928. Its main hall, Wolfe Hall, was torn down in 1959; the diocese says two college buildings of 1875 remain, which became its offices and the bishop\'s house, later a conference centre called Upton Hall.',
  look='About three acres of the old college grounds between Topeka High School and Grace Cathedral, with the two 1875 buildings. Stone from Wolfe Hall went into a rock wall north of Topeka High School that runs north to S.W. 8th. Which of the buildings on the grounds are the 1875 pair was not checked on the ground; interior not checked.',
  hook='A girls\' college chartered in the territory\'s last act, and what is left of it beside the cathedral.',
  accn='Owned by the Episcopal Diocese of Kansas, which in January 2021 was planning gardens and a gathering space on the grounds. Seen from SW Polk Street and the streets round Grace Cathedral; whether the grounds are open to walk was not checked. Street parking.',
  links=[W('College of the Sisters of Bethany'),['Episcopal Diocese of Kansas: Old land, new ministry at Bethany Place (2021)','https://episcopal-ks.org/?p=1450'],['Lost Womyn\'s Space: College of the Sisters of Bethany','https://lostwomynsspace.blogspot.com/2011/03/college-of-sisters-of-bethany.html']],
  brick='?', apart='grace-cathedral-topeka: the cathedral is a separate church built on one corner of the college grounds'),

N('temple-adath-israel-cleveland-ms','Temple Adath Israel','Cleveland, Mississippi','ms','worship','standing',33.743,-90.72344,'site','view','walk','','1927',
  'A Reform synagogue for the Jews of Bolivar County. The congregation was organized in 1923, a year after a Hebrew school began; members raised the money in 1926 and 1927, and the Byzantine Revival temple was dedicated on February 6, 1927. An annex by the Greenville architect Harold Kaplan was added in 1949 and 1950. It was listed on the National Register in 2002.',
  look='The small domed Byzantine Revival temple at 201 South Bolivar Avenue, with the 1950 annex. Interior not checked.',
  accn='Owned by the congregation. Seen from South Bolivar Avenue; whether services are still held, and when, was not checked. Street parking.',
  links=[W('Temple Adath Israel (Cleveland, Mississippi)'),['National Register record 02001499',NRIS+'02001499']],
  brick='?'),

N('paul-smiths-electric-company-saranac-lake','Paul Smith\'s Electric Light and Power and Railroad Company Complex','Saranac Lake, New York','adk','industry','standing',44.32466,-74.13204,'exact','view','walk','','1908–1938',
  'The headquarters of Paul Smith\'s power company, at the falls of the Saranac River where Pliny Miller had a dam and sawmill by 1827 and the Saranac Lake Electric Company made power from 1894. Smith bought that company in 1907 and rebuilt its plant: the brick powerhouse of 1908 to 1909. His son Phelps Smith built the three-story terra cotta office building over the old flume in 1927, and the Lake Flower dam and power flume were rebuilt in 1936 to 1938 with WPA help. The generating equipment was scrapped in the Second World War; Niagara Mohawk used the office until 1986, when the village of Saranac Lake bought the property.',
  look='The 1927 office building on Main Street, steel framed and faced in terra cotta, with the one-room brick powerhouse of 1908 to 1909 behind it on a stone foundation, the concrete Main Street bridge and the Lake Flower dam. Present use of the buildings not checked; interior not checked.',
  hook='A hotel keeper\'s power company, with show windows for electric appliances.',
  accn='The village of Saranac Lake bought the property in 1986 (Historic Saranac Lake). Seen from Main Street, the bridge and the shore of Lake Flower. Street and village parking downtown.',
  links=[W('Paul Smith\'s Electric Light and Power and Railroad Company Complex'),['National Register record 87001898',NRIS+'87001898'],['Historic Saranac Lake LocalWiki','https://localwiki.org/hsl/Paul_Smith\'s_Electric_Light_and_Power_and_Railroad_Company_Complex']],
  brick='?'),

N('hall-of-graduate-studies-yale','Hall of Graduate Studies (Humanities Quadrangle), Yale','New Haven, Connecticut','ctsw','inst','standing',41.31221,-72.92923,'exact','view','walk','','1930–1932',
  'Yale\'s graduate school quadrangle, designed in the Collegiate Gothic manner by James Gamble Rogers and paid for from the estate of John Sterling. Work began in 1930 and it opened on September 29, 1932, with offices, classrooms, dormitories for 225 students and a tower of about 200 feet. A stone carver on the job cut an unapproved line from Rafael Sabatini\'s Scaramouche over the entrance arch. It was renovated from 2018 and reopened in February 2021 as the Humanities Quadrangle.',
  look='The 14-story tower over York Street, the entrance arch with its 12 carved stone heads of draftsmen who worked on the building and the Scaramouche inscription, and carved bricks in the lobby. Interior not checked for public access.',
  hook='The carver who slipped a line from a swashbuckler novel over Yale\'s door.',
  accn='Owned by Yale University. Seen from York Street; inside is university space. Street and garage parking downtown.',
  links=[W('Humanities Quadrangle')],
  brick='?', arch='James Gamble Rogers', archw='Wikipedia: designed as a Collegiate Gothic structure by architect James Gamble Rogers'),

N('hopewell-junction-depot','Hopewell Junction Depot (Hopewell Depot Museum)','Hopewell Junction, East Fishkill','midh','rail','standing',41.585,-73.8067,'exact','open','walk','','1873',
  'A wooden Gothic Revival railroad station built in 1873, on its original site, at the crossing of the Newburgh, Dutchess and Connecticut Railroad and the line later run by the New York, New Haven and Hartford, which made Hopewell Junction a railroad hamlet. When the town of East Fishkill surveyed it in 2001 it belonged to Metro-North, was boarded up and was in a deteriorated state. It has since been restored and opened as a museum, with a signal tower and a caboose, and was listed on the National Register.',
  look='The board-and-batten station with a jerkinhead roof, wide eaves on curved brackets, an end chimney with decorative pots and round-arched windows, as the 2001 survey describes it, at the southern trailhead of the Dutchess County Rail Trail. Interior not checked.',
  hook='A boarded-up 1873 junction station brought back as a museum on a rail trail.',
  accn='Run as the Hopewell Depot Museum, 36 Railroad Avenue (Destination Dutchess, the county tourism office, which says it is open seasonally). The museum\'s own website did not answer when this was written, so hours not checked. The outside can be seen from Railroad Avenue and the rail trail; parking lot on Railroad Avenue about 100 m south-west.',
  hours='?',
  links=[['Destination Dutchess: Hopewell Depot Museum','https://destinationdutchess.com/listingsv/hopewell-depot-museum'],['Town of East Fishkill historic structures report (2001 survey), site 131H','https://eastfishkillny.gov/wp-content/uploads/2023/04/HistoricReportStructures.pdf'],['Hopewell Depot Museum','http://hopewelldepotmuseum.org/']],
  th=[41.58454,-73.80773], thn='Railroad Avenue parking', brick='?'),

N('eastern-state-hospital-cemetery-lexington','Eastern State Hospital Cemetery','Lexington, Kentucky','ky','burial','standing',38.06179,-84.49467,'site','view','walk','','1824–1954',
  'The burying ground of Kentucky\'s first asylum. Patients who were unknown, unclaimed or whose families could not pay to take them home were buried on the hospital grounds from 1824 to 1954; the graves were moved at least twice before coming to the present spot, behind the Hope Center, in 1984. The state counts about 4,400 burials and the true number may be higher. In 2011 archaeologists excavated an older cemetery of 1839 to 1861 on the campus ahead of college building work, and in May 2013 the remains of 178 people were reburied here.',
  look='The cemetery on the old hospital campus, with the memorial grave markers that once stood across the hospital grounds gathered outside its new entry, and a state memorial. Most graves are unmarked.',
  hook='Thousands of asylum patients, moved twice, and a new memorial that names them.',
  accn='On the state-owned old Eastern State Hospital campus off Newtown Pike, now shared with Bluegrass Community and Technical College. No source read says whether the cemetery is open to walk in, so see it from the campus drives and ask the college before going in. Campus parking rules not checked.',
  links=[W('Eastern State Hospital (Kentucky)'),['Kentucky Archaeological Survey: Eastern State Hospital Cemetery','https://archaeology.ky.gov/Find-a-Site/Pages/Eastern-State-Hospital-Cemetery.aspx'],['WEKU: Re-interment for exhumed remains at Eastern State Hospital (2013)','https://www.weku.org/lexington-richmond/2013-05-14/re-interment-for-exhumed-remains-at-eastern-state-hospital'],['Kentucky Historic Institutions: ESH Cemetery Preservation Project','https://kyhi.org/esh-cemetery-preservation-project/']],
  brick='?', apart='eastern-state-hospital-lexington-ky: the hospital\'s old administration building, a separate place on the same campus'),
N('cushing-hotel-afton-mn','Cushing Hotel (Afton House Inn)','Afton, Minnesota','mn','hotel','standing',44.90092,-92.78292,'exact','open','drive','','1867',
  'A river-town hotel put up in 1867 by Charles C. Cushing for railroad workers, lumbermen and travellers on the St. Croix, on the limestone foundation of the Paterson Hotel of 1856, whose footprint it kept. It began as a two-story wood-frame building of locally milled white pine with a hipped roof; a rear wing, a front porch of about 1907, a brick chimney, a side vestibule and bar and restaurant wings were added over the years. Later owners ran it as a restaurant, and it was restored in the 1980s and listed on the National Register in 1985. It is still in business as the Afton House Inn.',
  look='The plain clapboarded front of the 1867 hotel on St. Croix Trail, its screened porch taken off in the 1980s restoration, with the later wings behind and to the north. The inn\'s restaurant and bar are inside.',
  hook='An 1867 St. Croix river hotel, still taking guests.',
  accn='Privately owned and run as the Afton House Inn, 3291 St. Croix Trail South, a hotel with a restaurant and bar. The inn\'s own site lists rooms and dining events but gave no regular opening hours when this was written; call 651-436-8883. Guest and diner parking at the inn.',
  hours='?',
  links=[W('Cushing Hotel'),['Afton House Inn: history','https://aftonhouseinn.com/qr_menu/history-of-afton-house-inn'],['Afton House Inn','https://aftonhouseinn.com/']],
  brick='?'),

]

PIN_NOTES={
 'cushing-hotel-afton-mn':'Wikipedia coordinate for the Cushing Hotel.',
 'eastern-state-hospital-cemetery-lexington':'OpenStreetMap cemetery area named Eastern State Hospital Cemetery.',
 'hopewell-junction-depot':'National Register list coordinate for the Hopewell Junction Depot.',
 'switzer-school-kansas-city':'Address point for 1829 Madison Avenue (the 1899 building).',
 'bethany-place-topeka':'On the old college grounds south of Grace Cathedral, from the diocese\'s address on SW Polk Street; the pin marks the area, not one building.',
 'temple-adath-israel-cleveland-ms':'Address point for 201 South Bolivar Avenue; on the satellite picture trees hide most of the ground there, so the pin marks the lot.',
 'paul-smiths-electric-company-saranac-lake':'The address point for 2 Main Street fell on the road by the bridge; moved about 60 m north onto the buildings on the Lake Flower dam between the road and the river, seen on the satellite picture.',
 'hall-of-graduate-studies-yale':'Address point for 320 York Street.',
}
