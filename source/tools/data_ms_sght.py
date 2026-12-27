#!/usr/bin/env python3
# Warren County, Mississippi (Vicksburg and the country round it), batch ms_sght, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs), National Register forms, the National Park Service's pages for Vicksburg National Military Park, the
# Historical Marker Database, HistoricBridges.org and the pages of the places' own keepers where they could be read.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
UPT=L('National Register form, Uptown Vicksburg Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/128.pdf')
GRO=L('National Register form, Grove Street-Jackson Street Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/198.pdf')
PARK=L('National Park Service: tour road hours, walking and biking','https://www.nps.gov/vick/planyourvisit/walking-and-biking.htm')
FEES=L('National Park Service: entrance fees','https://www.nps.gov/vick/planyourvisit/fees.htm')

BATCH={'key':'ms_sght','label':'Mississippi: Warren County','added':'2026-12-27 09:21'}

PLACES=[
N('illinois-memorial-vicksburg','Illinois Memorial, Vicksburg battlefield','Vicksburg','ms','curio','standing',32.35970,-90.84144,'site','open','drive','','1906',
'A domed stone hall on the Vicksburg battlefield, modeled on the Pantheon in Rome and dedicated on October 26, 1906. It was '
'designed by W. L. B. Jenney of Chicago, who had served as a Union engineer officer in the siege.',
look='A long stairway of 47 steps, one for each day of the siege, up to Georgia white marble on a base of Stone Mountain '
'granite, with a bronze eagle on top. Inside, 60 bronze tablets name all 36,325 Illinois soldiers of the campaign.',
accn='Vicksburg National Military Park, Union Avenue, tour stop 2. The park charges an entrance fee (20 dollars for a private '
'car when this was written) and takes no cash. The tour road is open to cars 8:30 to 5 and to walkers sunrise to sunset.',
links=[L('National Park Service: Illinois Memorial','https://www.nps.gov/vick/learn/historyculture/illinois-memorial.htm'),MD(29375),PARK,FEES],
hours='Tour road: cars 8:30–5, walkers sunrise–sunset',brick='no',bcol='none',stars='4',
arch='William Le Baron Jenney',builder='Culver Construction Company',archw='National Park Service and the state inventory'),

N('shirley-house-vicksburg','Shirley House (Wexford Lodge), Vicksburg battlefield','Vicksburg','ms','house','standing',32.35965,-90.84056,'site','open','drive','','late 1830s',
'The only house of the war years still standing in the military park. Union soldiers called it the white house. It was built '
'in the late 1830s, and James and Adeline Shirley bought it in 1851. In May 1863 it was ordered burned, but the soldier sent '
'to do it was shot first. Mrs. Shirley and her son stayed inside for three days between the two armies.',
look='A story and a half, with a small upper balcony over the one-bay entry porch. The Park Service says the outside has been '
'restored to the way it looked in 1863; the state inventory dates that work to 1966.',
accn='Tour stop 2 of Vicksburg National Military Park, beside the Illinois Memorial. The park charges an entrance fee and the '
'tour road is open to cars 8:30 to 5. The park says the house itself is open only as staffing allows.',
links=[L('National Park Service: Shirley House','https://www.nps.gov/places/tour-stop-2-shirley-house.htm'),MD(29409),
L('National Park Service: superintendent\'s compendium (opening hours)','https://www.nps.gov/vick/learn/management/superintendents-compendium.htm'),FEES],
hours='House open as staffing allows; tour road 8:30–5',brick='no',stars='3'),

N('church-of-the-holy-trinity-vicksburg','Church of the Holy Trinity, Vicksburg','Vicksburg','ms','worship','standing',32.34758,-90.87983,'site','open','walk','','1870–1894',
'An Episcopal church of red brick in the Romanesque Revival style, 24 years in the building: begun in 1870, first used with the '
'inside unfinished in 1880, and consecrated on June 24, 1894. The National Register calls it the most outstanding example of '
'the style in Mississippi.',
look='A corner tower and spire that reach 170 feet, a slate roof striped and patterned in a lighter color, and much fancy brickwork. '
'Inside are 22 stained-glass windows, six of them from the Tiffany studios, one in memory of the dead of both armies, and the '
'original pews.',
accn='900 South Street, at Monroe Street. Sunday services at 8:00 and 10:15. The church gives docent tours if asked at least two '
'weeks ahead (601-636-0542).',
links=[NR(27135,'Church of the Holy Trinity'),L('Church of the Holy Trinity: tours','https://churchoftheholytrinity.org/docent-tours/'),
L('Church of the Holy Trinity: the Tiffany windows','https://churchoftheholytrinity.org/stained-glass/'),MD(27135),UPT],
hours='Sundays 8:00 and 10:15; tours on 2 weeks\' notice',brick='yes',bcol='red',stars='4',
arch='William A. Stanton and Son',archw='Uptown Vicksburg district form: designed by William A. Stanton and Son, Architects, of Vicksburg'),

N('christ-episcopal-church-vicksburg','Christ Episcopal Church, Vicksburg','Vicksburg','ms','worship','standing',32.35363,-90.87577,'site','view','walk','','1839–1845',
'Called the oldest public building in Vicksburg by the city marker. Bishop Leonidas Polk laid the cornerstone in 1839; fire and '
'yellow fever held up the work. The marker says it was finished in 1843, and the state inventory says it was built from 1839 '
'to 1845. Services went on with the doors open during the siege of 1863.',
look='A square Gothic tower with little pinnacles. The walls are brick, covered with stucco in 1905. Gunboat shelling broke every '
'window but one, and two were later replaced with Tiffany glass. A tornado did heavy damage in December 1953.',
accn='1115 Main Street, on the corner. View from the street; service times were not checked, because the church\'s own site '
'could not be opened when this was written.',
links=[MD(27057),L('Historical Marker Database: Christ Episcopal Church','https://www.hmdb.org/m.asp?m=115490')],
brick='no',bcol='maybe',stars='3'),

N('constitution-firehouse-vicksburg','Old Constitution Firehouse','Vicksburg','ms','fire','standing',32.35318,-90.87511,'site','view','walk','','1870',
'The second house of the Constitution company, the city\'s first volunteer fire company, organized in 1837. The state inventory '
'calls it one of the few late 19th-century firehouses left in Mississippi.',
look='Two stories of red brick with round-arched doors and a white cupola. The city marker says the cupola was made in 1837 for '
'the first firehouse and moved here when this one was built, at a cost of 3,600 dollars.',
accn='1204 Main Street. View from the sidewalk.',
links=[MD(27059),L('Historical Marker Database: Christ Episcopal Church and the firehouse','https://www.hmdb.org/m.asp?m=115490')],
brick='yes',bcol='red',stars='2'),

N('planters-hall-vicksburg','Planters Hall (old Planters Bank)','Vicksburg','ms','bank','standing',32.35368,-90.87945,'site','view','walk','','1834',
'A bank of 1834 with the banker\'s home upstairs. The Planters\' Bank failed in 1842. It later became a house, served the '
'Vicksburg Council of Garden Clubs from 1956, and was sold as a private home in 1997.',
look='A brick front shaped like a Greek temple, two doorways one above the other with paired columns, and an iron balcony in a '
'lyre and geometric pattern. The two-story brick kitchen and slave quarters still stand on the property.',
accn='822 Main Street, at Monroe Street. A private home: look from the sidewalk only.',
links=[MD(27037),NR(27037,'Planters Hall'),MD(35370,'State inventory: the kitchen and slave quarters')],
brick='yes',bcol='red',stars='3'),

N('biedenharn-coca-cola-museum-vicksburg','Biedenharn Candy Company (Coca-Cola Museum)','Vicksburg','ms','shop','standing',32.35173,-90.88167,'site','open','walk','','1890',
'A candy store and shoe shop of 1890. Here in 1894 Joseph A. Biedenharn became the first person to put Coca-Cola in bottles. '
'It is now a museum with a restored candy store.',
look='Red brick over a row of six double doors with cast-iron posts between them, six windows above, a paneled and toothed '
'cornice, and BIEDENHARN CANDY CO. painted across the top.',
accn='1107 Washington Street. The museum charges admission; call 601-638-6513 to check hours.',
links=[NR(27515,'Biedenharn Candy Company'),MD(27515),
L('Visit Mississippi: Biedenharn Coca-Cola Museum','https://visitmississippi.org/things-to-do/attractions/biedenharn-coca-cola-museum/')],
hours='Mon–Sat 9–5, Sun 1:30–4:30 (state tourism listing)',brick='yes',bcol='red',stars='3'),

N('old-depot-museum-vicksburg','Yazoo & Mississippi Valley Depot (Old Depot Museum)','Vicksburg','ms','rail','standing',32.35256,-90.88282,'site','open','walk','stations','1907',
'The railroad station of 1907 on the waterfront, designed by D. H. Burnham and Company of Chicago. Passenger trains stopped '
'in 1932, and the railroad kept offices here until 1977. It is now a museum.',
look='Georgian Revival red brick with dark glazed ends worked into the pattern, a steep roof with dormers, and a tall white '
'cupola with a dome. The frieze of the round porch on the south end has triglyphs and pegs. The trackside platform keeps its '
'iron columns. There were separate waiting rooms for white and Black passengers.',
accn='1010 Levee Street, at Grove Street. The museum charges admission; no one is let in after 3:30.',
links=[L('The Old Depot Museum','https://www.theolddepot.net/'),NR(27583,'Yazoo and Mississippi Valley Depot'),MD(27583)],
hours='Mon–Sat 10–4',brick='yes',bcol='red',stars='3',arch='D. H. Burnham and Company',
archw='State inventory and National Register form',lego='yes',trig='yes',
legow='National Register form: "The frieze of the portico entablature is enriched with triglyphs and guttae."'),

N('bb-club-vicksburg','B\'nai B\'rith Literary Club (B.B. Club)','Vicksburg','ms','lodge','standing',32.35030,-90.88120,'site','view','walk','','1917',
'The clubhouse of a Jewish social and fraternal society, built after the club of 1892 burned in 1915. It had a swimming pool in '
'the basement and a ballroom on the third floor with a stage that opened onto the roof. It was later the police department.',
look='Three stories of pale stone in an Italian Renaissance style: an arched half-round porch with a balustrade, a row of five '
'arched French doors above it, and a heavy carved cornice.',
accn='721 Clay Street. View from the sidewalk; its present use was not checked.',
links=[MD(26754),UPT],
brick='no',bcol='none',stars='3',arch='Leon C. Weiss',archw='State inventory: designed by architect Leon C. Weiss of New Orleans'),

N('old-post-office-customs-house-vicksburg','Old Post Office and Customs House (Mississippi River Commission)','Vicksburg','ms','gov','standing',32.34870,-90.88158,'site','view','walk','','1890–1894',
'A federal building designed in 1888 and begun in 1890, for the post office, customs and the federal courts. The courts left in '
'1937. It now holds the offices of the Mississippi River Commission.',
look='Red brick Romanesque and Queen Anne with an eight-sided tower, gables with raised terra cotta panels, round windows and a '
'slate roof. It was enlarged in 1914.',
accn='1400 Walnut Street, at Crawford Street. A working federal office: look from the street.',
links=[MD(27190),UPT],
brick='yes',bcol='red',stars='3',arch='Albert Goenner; William A. Freret',
archw='State inventory: designed by Albert Goenner under the direction of William A. Freret, Supervising Architect of the Treasury'),

N('old-warren-county-jail-vicksburg','Old Warren County Jail','Vicksburg','ms','jail','standing',32.35130,-90.87803,'site','view','walk','','1906',
'The county jail of 1906, built on the site of an earlier jail and with its bricks. The state inventory says it still has its '
'gallows and is one of the largest and most ambitious jails of its time left in Mississippi.',
look='Three stories of red brick with a five-story tower in the middle under a steep pyramid roof, pedimented gables, barred '
'windows with stone lintels and a small columned porch.',
accn='1111 Cherry Street, at Grove Street. View from the sidewalk. Its present use and whether anyone can see the gallows '
'were not checked.',
links=[MD(21388),GRO],
brick='yes',bcol='red',stars='3',arch='William A. Stanton',
archw='State inventory and the Grove Street-Jackson Street district form (William Stanton)'),

N('warren-county-courthouse-1940-vicksburg','Warren County Courthouse (1940)','Vicksburg','ms','gov','standing',32.35210,-90.87783,'site','view','walk','','1939–1940',
'The county\'s working courthouse, built in 1939 and 1940 under the Federal Works Agency. The state inventory ranks it with the '
'Hinds County Courthouse in Jackson as the finest of this style in the state.',
look='Art Deco in granite and marble with a stepped parapet, tall narrow windows, carved soapstone and aluminum panels with '
'flowers and geometric designs, and the original light fixtures.',
accn='1009 Cherry Street, across from the Old Court House Museum. View from the sidewalk; court office hours were not checked.',
links=[MD(21387),GRO],
brick='no',bcol='none',stars='2',apart='old-warren-county-courthouse-vicksburg: the 1940 courthouse is a separate building across the street from the old one',arch='Havis & Havis',builder='W.J. McGee & Son',archw='State inventory'),

N('vicksburg-city-hall-ms','Vicksburg City Hall','Vicksburg','ms','gov','standing',32.34866,-90.88104,'site','view','walk','','1902',
'City Hall of 1902 by James Riely Gordon, an architect known for his Texas courthouses. It was remodeled in 1940.',
look='A front that bulges out in a curve with tall columns, two square end towers with small domes, and round windows framed in '
'terra cotta. The walls are brick, painted cream. The cornerstone beside the door names the architect and the contractors.',
accn='1401 Walnut Street. A working city hall: the outside is free to see.',
links=[MD(27191),UPT],
brick='no',bcol='painted',stars='2',arch='James Riely Gordon',builder='The Davis-Larkin Company',
archw='State inventory and the cornerstone',
stone='CITY HALL A.D. 1902 ADVISORY BOARD H. C. McCABE J. H. PURNELL E. C. CARROLL H. H. BIEDENHARN S. SCHWARZ JAS. RIELY GORDON-ARCHITECT ARTHUR GIANNINI SUPT. THE DAVIS-LARKIN CO. CONTRACTORS',
stonew='Read from a state inventory photograph of the cornerstone, 2008'),

N('st-francis-xavier-convent-vicksburg','St. Francis Xavier Convent (Southern Cultural Heritage Center)','Vicksburg','ms','school','standing',32.34879,-90.87791,'site','open','walk','','1868',
'The Sisters of Mercy came to Vicksburg in 1860 and built this convent in 1868. With the school beside it, five buildings in '
'all, it ran until 1991. The city bought the complex, and the Southern Cultural Heritage Foundation manages it.',
look='Three stories of red brick in the Gothic Revival style with a slate roof, a gabled middle section with pointed windows, and '
'a porch on clustered posts with a niche on each side of the door. Inside are a chapel, parlors and a carved stair.',
accn='1021 Crawford Street, part of the block at Crawford and Adams streets. The center\'s office is at 1302 Adams Street '
'(601-631-2997); ask there about seeing inside. It closes for two weeks at Christmas.',
links=[NR(26793,'St. Francis Xavier Convent'),MD(26793),MD(26790,'State inventory: the whole complex'),
L('Visit Vicksburg: Southern Cultural Heritage Center','https://www.visitvicksburg.com/directory/southern-cultural-heritage-center/')],
hours='Office Mon–Fri 8–12, 1–5 (tourism listing)',brick='yes',bcol='red',stars='3',
arch='Jean Baptist Mouton',archw='National Register form: designed by Father Jean Baptist Mouton'),

N('first-presbyterian-church-vicksburg','First Presbyterian Church, Vicksburg','Vicksburg','ms','worship','standing',32.34746,-90.87860,'site','view','walk','','1906–1908',
'The state inventory calls this the only stone church in the Richardsonian Romanesque style in Mississippi. It gives 1904 to '
'1908 for its building, and says it was built in 1906 to 1908.',
look='Rough cut stone, a three-story corner tower with little round turrets and a steep roof, a second smaller tower, a large '
'rose window, and an arched porch on squat columns.',
accn='1501 Cherry Street. View from the sidewalk; service times were not checked.',
links=[MD(26708),UPT],
brick='no',bcol='none',stars='2',arch='R. H. Hunt',archw='State inventory: designed by Reuben Harrison Hunt of Chattanooga'),

N('fire-station-no-7-vicksburg','Fire Station No. 7','Vicksburg','ms','fire','standing',32.32845,-90.88971,'site','view','walk','','1910',
'Built in 1910. The state inventory calls it the oldest firehouse in Mississippi still in use.',
look='A two-story front with a peaked parapet, painted red with white trim, the number 7 at the top and the arched engine door '
'lettered below.',
accn='3217 Washington Street. A working fire station: look from the sidewalk and keep the doors clear.',
links=[MD(28276)],
brick='no',bcol='painted',stars='2'),

N('beulah-cemetery-vicksburg','Beulah Cemetery','Vicksburg','ms','burial','standing',32.35870,-90.84860,'site','view','walk','','1884',
'The main burial ground of Black Vicksburg from 1884 until the 1940s, started by a fraternal order, Vicksburg Tabernacle No. 19 '
'of the Independent Order of Brothers and Sisters of Love and Charity. More than 5,500 graves lie on 14.5 rolling acres beside '
'the military park.',
look='Headstones, obelisks, box and slab tombs, brick and stone copings, iron fences and some hand-carved stones. The soft loess '
'soil has slumped, and part of the ground is wooded with stones among the trees.',
accn='Off Martin Luther King Boulevard at the Openwood Street end; the main road goes in through a gate. No visiting hours were '
'found: go by daylight, only when the gate is open, and stay respectful and careful of uneven ground.',
links=[NR(29430,'Beulah Cemetery'),MD(29430)],
brick='no',stars='2'),

N('old-mississippi-river-bridge-vicksburg','Old Vicksburg Bridge (Old U.S. 80)','Vicksburg','ms','bridge','standing',32.31505,-90.90618,'site','view','drive','','1928–1930',
'A steel bridge built for trains and cars together, the first over the Mississippi below Memphis, carrying U.S. 80. It closed '
'to road traffic in 1998 and still carries the railroad.',
look='A long line of dark steel trusses on masonry piers, with the newer Interstate 20 bridge of 1973 beside it.',
accn='See it from the Mississippi Welcome Center at exit 1A of Interstate 20. The bridge is a working railroad: do not walk on it.',
th=[32.31170,-90.89995],thn='Mississippi Welcome Center',
links=[MD(29422),L('GribbleNation: Old Vicksburg Bridge','http://www.gribblenation.org/2024/03/old-vicksburg-bridge-vicksburg-ms.html')],
brick='no',bcol='none',stars='3'),

N('fairground-street-bridge-vicksburg','Fairground Street Bridge','Vicksburg','ms','bridge','standing',32.33784,-90.89047,'site','view','walk','','1895',
'A rusty iron bridge of two spans over the railroad, put up here in 1895. The state calls it the oldest road bridge left in '
'Mississippi. HistoricBridges.org says the spans are older: one, it says, came from the 1868 railroad bridge over the '
'Mississippi at Dubuque, Iowa.',
look='Two through trusses with round built-up columns that have flanges, a rare old type (the state calls them Phoenix columns, '
'HistoricBridges.org calls them Keystone columns), pin joints and a wooden deck. The maker was the Keystone Bridge Company of '
'Pittsburgh.',
accn='Look from the ends on Fairground Street. Do not go out on it: the 1986 state survey found many lower bars almost rusted '
'away, and its future was in doubt. Whether it is open to walkers now was not checked.',
links=[NR(29368,'Fairground Street Bridge'),L('HistoricBridges.org: Fairground Street Bridge','https://historicbridges.org/bridges/browser/?bridgebrowser=mississippi/vicksburgfairgroundstreet/'),MD(29368)],
brick='no',bcol='none',stars='3',builder='Keystone Bridge Company',archw='State bridge survey, from the builder\'s plaques'),

N('cherry-street-bridge-vicksburg','Cherry Street Bridge','Vicksburg','ms','bridge','standing',32.34309,-90.87934,'site','view','walk','','c.1910',
'An arched concrete bridge that carries Cherry Street over the old Alabama and Vicksburg Railroad. The state inventory gives '
'1910, and says it was built about 1911 and is one of the oldest and most elegant bridges of its type in Mississippi.',
look='A single arched deck with a cast concrete balustrade, a row of shaped posts and rail, along each side.',
accn='The 1800 block of Cherry Street. A city street: see it from the sidewalk, and stay off the railroad below.',
links=[MD(26724)],
brick='no',bcol='none',stars='2'),

N('margarets-grocery-vicksburg','Margaret\'s Grocery','Vicksburg','ms','shop','standing',32.41091,-90.84216,'site','view','drive','','early 1980s',
'A country grocery that the Reverend H. D. Dennis turned into a painted palace of towers, gates and signs for his wife Margaret, '
'starting in the early 1980s, and kept adding to until he died in 2012. It has been closed as a store for years.',
look='Block towers and gateways painted pink, red, yellow and white, hand-lettered religious signs and a painted bus. State '
'photographs of January 2025 show the old store under tarps behind orange netting, with the towers standing.',
accn='On Washington Street (old U.S. 61) north of the city. Look from the roadside and stay outside the netting.',
links=[MD(102937),L('Margaret\'s Grocery: about','https://sites.google.com/view/margarets-grocery/about'),
L('SPACES Archives: Margaret\'s Grocery and Market','https://spacesarchives.org/explore/collection/environment/margarets-grocery-and-market')],
brick='?',stars='3'),
]

PIN_NOTES={
'illinois-memorial-vicksburg':'The state inventory point, checked on the aerial.',
'shirley-house-vicksburg':'The state inventory point, checked on the aerial.',
'church-of-the-holy-trinity-vicksburg':'The state inventory point, checked on the aerial.',
'christ-episcopal-church-vicksburg':'The state inventory point, checked on the aerial.',
'constitution-firehouse-vicksburg':'The state inventory point, checked on the aerial.',
'planters-hall-vicksburg':'The state inventory point, checked on the aerial.',
'biedenharn-coca-cola-museum-vicksburg':'The state inventory point, checked on the aerial.',
'old-depot-museum-vicksburg':'The state inventory point, checked on the aerial.',
'bb-club-vicksburg':'The state inventory point, checked on the aerial.',
'old-post-office-customs-house-vicksburg':'The state inventory point, checked on the aerial.',
'old-warren-county-jail-vicksburg':'The state inventory point, checked on the aerial.',
'warren-county-courthouse-1940-vicksburg':'The state inventory point, checked on the aerial.',
'vicksburg-city-hall-ms':'The state inventory point, checked on the aerial.',
'st-francis-xavier-convent-vicksburg':'The state inventory point, checked on the aerial.',
'first-presbyterian-church-vicksburg':'The state inventory point, checked on the aerial.',
'fire-station-no-7-vicksburg':'The state inventory point, checked on the aerial.',
'beulah-cemetery-vicksburg':'Moved to the open part of the cemetery, where headstones show on the aerial. The state inventory point falls in the trees.',
'old-mississippi-river-bridge-vicksburg':'The state inventory point, checked on the aerial.',
'fairground-street-bridge-vicksburg':'The state inventory point, checked on the aerial.',
'cherry-street-bridge-vicksburg':'The state inventory point, checked on the aerial.',
'margarets-grocery-vicksburg':'The state inventory point, checked on the aerial.',
}
