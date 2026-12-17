# Niagara Falls, Lewiston, Youngstown and North Tonawanda, New York: National Register listings the Atlas did not yet have.
# Niagara Falls: the 1863 customhouse (Underground Railroad Heritage Center), the Whitney Mansion, Oakwood Cemetery, the
# castellated armory, the United Office Building, Holy Trinity, First Presbyterian and the Niagara Reservation itself.
# Lewiston: the Frontier House. Youngstown: the Fort Niagara lighthouse and St. John's. North Tonawanda: the Herschell
# carousel factory museum, the Herschell-Spillman works, the Riviera Theatre, Ascension church and the post office.
# Read from Wikipedia, the National Register records and forms, the museums' and the cemetery's own pages, the U.S. Coast
# Guard history office, the New York State Military Museum, the Niagara County business office and local news.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'buf_nfal_zgku','label':'Niagara Falls, Lewiston, Youngstown and North Tonawanda, New York','added':'2026-12-17 14:07'}

PLACES=[
N('us-customhouse-niagara-falls','U.S. Customhouse (Underground Railroad Heritage Center)','Niagara Falls','wny','civic','standing',43.10977,-79.05558,'exact','open','drive','','1863',
  'In 1863 the customs house for the Niagara crossings moved here from Lewiston, beside the Suspension Bridge, and its inspectors later served the cantilever, Whirlpool Rapids and Michigan Central bridges too. Fire partly destroyed it in 1911 and it was rebuilt; customs stayed until the 1960s, and after several commercial owners it stood empty from 1998. The city bought it in 2003, restored it over five years and built the new Amtrak station around it, opened in 2016.',
  look='A stone customhouse of 1863 at the heart of the 2016 station. The first floor holds the Niagara Falls Underground Railroad Heritage Center, opened in May 2018, with a recreation of the Cataract House, whose Black waiters helped freedom seekers across to Canada, and of the Suspension Bridge that stood close by; U.S. Customs and Border Protection uses the second floor.',
  hook='The old customs house at the bridge freedom seekers crossed to Canada.',
  accn='Owned by the City of Niagara Falls, at 825 Depot Avenue West (the station, off Whirlpool Street). The hours are the winter hours on the Heritage Center\'s own site; it lists guided tours at 11:30 a.m. and 2 p.m. on open days and sells tickets online. Station parking is on site.',
  links=[W('Niagara Falls station (New York)'), W('Niagara Falls Underground Railroad Heritage Center'), NR('73001227','U.S. Customhouse'), ['Niagara Falls Underground Railroad Heritage Center','https://www.niagarafallsundergroundrailroad.org/'], ['National Park Service: Heritage Center','https://www.nps.gov/places/niagara-falls-underground-railroad-heritage-center.htm']],
  conf=None, th=None, thn=None, brick='?', hours='Winter: Wednesday to Sunday 10 a.m. to 5 p.m. (last entry 4:30); other seasons not checked'),

N('whitney-mansion-niagara-falls','Whitney Mansion','Niagara Falls','wny','landmark','standing',43.08167,-79.05861,'site','view','drive','','1849',
  'A two-story Greek Revival stone house of 1849, built by a son of General Parkhurst Whitney, one of the founders of the village and owner of the Cataract House and the Eagle Tavern. It overlooks the Niagara River just above the American Falls.',
  look='A two-story pedimented porch on four heavy Ionic columns across the stone front. It holds law offices; interior not checked.',
  accn='Private law offices facing the upper river, a few minutes\' walk east of the state park: look from the street.',
  links=[W('Whitney Mansion (Niagara Falls, New York)'), NR('74001283','Whitney Mansion')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('oakwood-cemetery-niagara-falls','Oakwood Cemetery','Niagara Falls','wny','burial','standing',43.09737,-79.04740,'site','public','walk','cemeteries','1852',
  'Founded in 1852 on land given by Lavinia Porter, daughter of Judge Augustus Porter, and laid out by the civil engineer T. D. Judah, who was then building a railway down the gorge; the Register form says it is the only cemetery he is known to have designed. Drake Whitney redrew it in 1882. The Porters, Whitneys and Schoellkopfs lie here, and a section is set aside for the daredevils of the falls, among them Annie Edson Taylor, the first to survive going over in a barrel (1901), and Matthew Webb, the Channel swimmer who died in the rapids.',
  look='Gravel roads still on Judah\'s 1852 plan, old trees, obelisks and statuary. Stone gateway and gate house of 1922 on Portage Road, a Gothic Revival receiving vault of 1877 (later a crematory), the granite Brundage mausoleum of 1910, and the 1913 community mausoleum by Green and Wicks: concrete faced in gray Vermont marble, with a chapel behind bronze doors and a stained glass window by Louis Comfort Tiffany (Wikipedia).',
  hook='The daredevils\' graves, in a cemetery laid out by the man who later planned the Central Pacific.',
  accn='Oakwood Cemetery Association, 763 Portage Road. Grounds dawn to dusk and the office weekdays, from the cemetery\'s own visit page, which asks visitors to keep to 10 mph and not to be on the grounds after hours. A stop on the seasonal Discover Niagara Shuttle.',
  links=[W('Oakwood Cemetery (Niagara Falls, New York)'), NR('14000581','Oakwood Cemetery'), ['Oakwood Cemetery: visit','https://www.oakwoodniagara.org/visit']],
  conf=None, th=None, thn=None, brick='?', hours='Grounds dawn to dusk; office Monday to Friday 9 a.m. to 4 p.m.',
  arch='T. D. Judah; Green and Wicks', builder='Eastern Mausoleum Company', archw='National Register form: cemetery laid out by T. D. Judah (1852); 1913 mausoleum by Green and Wicks, built by the Eastern Mausoleum Company'),

N('niagara-falls-armory','Niagara Falls Armory','Niagara Falls','wny','civic','standing',43.09776,-79.05385,'exact','view','drive','','1895',
  'A castellated National Guard armory of 1895 by Isaac G. Perry, the state\'s armory architect, built after the 42nd Separate Company outgrew a frame armory on Walnut Avenue. Guard units used it for most of the 20th century, and it hosted the Prohibition Party\'s national convention in 1936. The state auctioned it; it is closed and privately owned, listed by the county\'s development office as vacant.',
  look='A hip-roofed administration building with a one-story drill hall behind, a four-and-a-half-story round tower at the southwest corner and a three-story one at the northwest. The tower\'s first conical roof was replaced early in the 20th century by the crenellated parapet. Interior not checked.',
  accn='Private and vacant, at 901 Main Street (Main at Pine Avenue): look from the sidewalk. The Carnegie library is a block away.',
  links=[W('Niagara Falls Armory'), NR('95000076','Niagara Falls Armory'), ['New York State Military Museum: Main Street Armory','https://museum.dmna.ny.gov/armories-arsenals/niagara-falls-armory-main-street'], ['Niagara County Center for Economic Development: the armory','https://www.niagaracountybusiness.com/featured-site-niagara-falls-armory']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Isaac G. Perry', archw='National Register record (Perry, Isaac), Wikipedia and the New York State Military Museum'),

N('united-office-building-niagara-falls','United Office Building (The Giacomo)','Niagara Falls','wny','civic','standing',43.08534,-79.06186,'exact','view','walk','','1929',
  'A 20-story office tower finished in 1929, on the eve of the Depression, for Frank A. Dudley of the United Hotels Company, to designs by James A. Johnson of the Buffalo firm Esenwein and Johnson. It was the tallest building in the city until 2005. Empty for over 25 years from the 1980s, it was bought by the state\'s USA Niagara agency for one dollar in 2004 and renovated by Ellicott Development; since 2010 it has been the Giacomo hotel with apartments and offices.',
  look='Steel and brick behind a terra cotta front, with Mayan Revival Art Deco sculpture and pressed terra cotta drawn from pre-Columbian Mesoamerican art, worth a look at the entrance. The setbacks at the top hold the old elevator machinery floors.',
  hook='A Mayan Art Deco skyscraper bought by the state for a dollar.',
  accn='A working hotel and apartment building on 1st Street at Old Falls Street, two blocks from the state park; look from the street. The hotel\'s public rooms and their hours were not checked.',
  links=[W('United Office Building'), NR('05001537','United Office Building')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Esenwein and Johnson', archw='Wikipedia: designed by James A. Johnson of Esenwein & Johnson'),

N('holy-trinity-church-niagara-falls','Holy Trinity Roman Catholic Church (Historic Holy Trinity)','Niagara Falls','wny','worship','standing',43.08658,-79.04362,'exact','open','drive','','1906–1914',
  'Polish families formed the Holy Trinity Society in 1901 to found a Polish-language parish; the big stone church was dedicated on May 26, 1907, and a rectory, convent and school followed by 1914. The parish closed, and in 2009 a nonprofit, Niagara Heritage of Hope and Service, bought the complex; it holds lectures, concerts and historic tours there.',
  look='Romanesque Revival, of random-coursed stone that the National Heritage Area says was quarried from the hydraulic canal, with a central tower and spire and a steep slate roof. Known for its stained glass and its bells. The school, rectory and convent stand with it.',
  accn='Owned by Niagara Heritage of Hope and Service, 1419 Falls Street. The Niagara Falls National Heritage Area\'s page says tours and programs are offered but gives no hours; ask the Heritage Area (716-286-8579) before going.',
  links=[W('Holy Trinity Roman Catholic Church Complex (Niagara Falls, New York)'), NR('10000334','Holy Trinity Roman Catholic Church Complex'), ['Discover Niagara: Historic Holy Trinity Church','https://discoverniagara.org/historic-holy-trinity-church']],
  conf=None, th=None, thn=None, brick='no', hours='?',
  arch='Schmill and Gould', archw='National Register record (architects Schmill & Gould; Zawadski)'),

N('first-presbyterian-church-niagara-falls','First Presbyterian Church','Niagara Falls','wny','worship','standing',43.08657,-79.06132,'exact','view','walk','','1849',
  'The congregation was founded in 1824, and its church was designed in 1849 by Calvin Fay and built of locally quarried stone by the Buffalo firm of Fay and Barger. It was enlarged in 1879, 1903-1904 and 1921; in 1914 the steeple, which had held the village clock, came down and the crenellated tower took its place. It is one of the oldest buildings left in downtown Niagara Falls and still a Presbyterian church.',
  look='An L-shaped church of rough-faced native stone, Gothic Revival with round-arched Romanesque windows, its front a three-story crenellated bell tower flanked by smaller crenellated corner towers; the bell came from an earlier building. Inside, walnut-framed windows, oak pews for 350 and a Tiffany-style opalescent glass window in the ceiling dome (Register form).',
  accn='An active church at 311 First Street, a block from the state park; look from the street. Service times were not checked.',
  links=[W('First Presbyterian Church (Niagara Falls, New York)'), NR('14000145','First Presbyterian Church')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Calvin Fay', builder='Fay and Barger', archw='National Register form: designed in 1849 by architect Calvin Fay and built by the Buffalo firm of Fay and Barger'),

N('niagara-reservation','Niagara Reservation (Niagara Falls State Park)','Niagara Falls','wny','inst','standing',43.08659,-79.06891,'area','public','walk','','1885',
  'Before 1885 private mills, raceways and sightseeing businesses lined the American shore and charged for a view of the falls. Frederick Law Olmsted and others campaigned for years; Governor Grover Cleveland signed the act in 1883, and the Niagara Reservation opened in 1885, the oldest state park in the country. The state cleared away about 150 buildings and every raceway, and Olmsted and Calvert Vaux laid out the grounds from 1887.',
  look='The American and Bridal Veil falls from Prospect Point, Goat Island with its bridges to the shore, to Luna Island and to the Three Sisters Islands, and the 1900 administration building east of Prospect Point (Register form). The Prospect Point observation tower, the Cave of the Winds and the Maid of the Mist dock are later.',
  hook='Where the falls were taken back from the mill owners.',
  accn='New York State Parks, open all year. Pay lots at Prospect Point and on Goat Island; the state park\'s page was not read here, so fees and hours are not given.',
  links=[W('Niagara Falls State Park'), W('Goat Island (New York)'), NR('66000555','Niagara Reservation')],
  conf=None, th=[43.08737,-79.06570], thn='State park Lot 1, Prospect Street', brick='no', bcol='none', hours='',
  arch='Frederick Law Olmsted; Calvert Vaux', archw='National Register form: Olmsted and his associate Calvert Vaux carried out the plan in 1887'),

N('frontier-house-lewiston','Frontier House','Lewiston','wny','hotel','standing',43.17307,-79.04237,'exact','open','drive','','1824',
  'Benjamin and Samuel Barton and Joshua Fairbanks built this stone hotel in 1824, and it opened in 1825, the year the Erie Canal began to draw trade from Lewiston to Buffalo; it was called the finest hotel west of Albany. In 1826 William Morgan, who had threatened to publish the Masons\' secrets, was brought here by his kidnappers on the way to Fort Niagara, where he vanished. Later a home, a restaurant and museum, and from 1977 to 2004 a McDonald\'s, it stood empty until Ellicott Development finished a six-year rehabilitation in 2025; the Fairbanks restaurant opened on the first floor that June, with apartments above.',
  look='Four stories of stone from the Bay of Quinte on Lake Ontario, laid in 30-inch walls, with twin chimneys at each end, oval windows, a full-width porch and a hipped roof, Federal style. Inside there were once fifteen fireplaces, a ballroom on the second floor and a Masonic meeting room on the fourth; the rehabilitated interior was not checked.',
  hook='The tavern where the Morgan affair passed through, saved from its McDonald\'s years.',
  accn='Privately owned, at 460 Center Street in the village. A restaurant and apartments: the restaurant opens in the evening, but no page of the restaurant\'s own was read, so check before going. Look from Center Street otherwise.',
  links=[W('Frontier House (Lewiston, New York)'), NR('74001278','Frontier House'), ['WKBW, June 2025: Frontier House set to open as restaurant and apartments','https://www.wkbw.com/news/local-news/niagara-orleans/dramatic-transition-lewiston-frontier-house-set-to-open-as-restaurant-and-apartments']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='?',
  builder='Benjamin Barton; Samuel Barton; Joshua Fairbanks', archw='Wikipedia: Benjamin and Samuel Barton with Joshua Fairbanks headed the building'),

N('fort-niagara-light','Fort Niagara Light','Youngstown','wny','light','standing',43.26177,-79.06060,'site','view','drive','','1872',
  'A light was kept on the roof of the fort\'s French Castle from 1781, the first, unofficial, lighthouse on the Great Lakes, and from 1823 in a wooden tower on top of it. Congress paid for a separate tower in 1871, and this octagonal limestone one was lit on June 10, 1872, just south of the fort; a brick watch room was set between the shaft and the lantern in 1900. The Coast Guard put it out in 1993 rather than cut about fifty trees that hid it, and leased it to the Old Fort Niagara Association, which has kept a small museum and shop in it at times.',
  look='An eight-sided limestone tower with a brick watch room and a black lantern, beside the road into Old Fort Niagara. Its height is given as 50 feet for the 1872 tower and 70 feet in the same Coast Guard history, and 61 feet on Wikipedia. The Fresnel lens, removed in 1995, is kept at the fort.',
  accn='In Fort Niagara State Park, managed by the Old Fort Niagara Association, which runs a webcam on it; neither its page nor the Coast Guard history says that it opens, so look from the grounds. The fort\'s own hours are on Old Fort Niagara\'s site.',
  links=[W('Fort Niagara Light'), NR('84002809','Fort Niagara Light'), ['U.S. Coast Guard History: Fort Niagara Light','https://www.history.uscg.mil/Browse-by-Topic/Assets/Land/All/Article/1926672/fort-niagara-light/'], ['Old Fort Niagara: the lighthouse','https://www.oldfortniagara.org/historiclighthouse']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  apart='old-fort-niagara: the fort and its French Castle are inside the walls; the 1872 lighthouse is a separate tower to the south'),

N('st-johns-episcopal-church-youngstown','St. John\'s Episcopal Church','Youngstown','wny','worship','standing',43.25379,-79.05017,'exact','view','drive','','1878',
  'A board-and-batten Gothic Revival church of 1878 on land given by Ordnance Sergeant Lewis Leffman and his wife Elizabeth. The diocese says many of its first members were soldiers of the Fort Niagara garrison who helped build it; it is the only building in the village on the National Register.',
  look='A wooden Carpenter Gothic church of vertical boards and battens. Interior not checked.',
  accn='An active Episcopal parish at 117 Main Street, just outside the entrance to Fort Niagara; look from the street. Service times were not checked.',
  links=[W("St. John's Episcopal Church (Youngstown, New York)"), NR('90000687',"St. John's Episcopal Church"), ['Episcopal Diocese of Western New York: Youngstown parish profile','https://episcopalwny.org/wp-content/uploads/2025/12/Youngstown-Profile.pdf']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('herschell-carrousel-factory-museum','Herschell Carrousel Factory Museum','North Tonawanda','wny','industry','standing',43.02991,-78.87307,'exact','open','drive','amusements','1910–1915',
  'Four carousel builders worked in North Tonawanda at one time, and the Allan Herschell Company, with its forerunner Herschell-Spillman, was the best known, from 1876 to 1959. This plant on Thompson Street was built about 1910 to 1915; it made wooden carousels into the 1930s, then kiddie rides and adult rides such as the Twister and the Sky Wheel. It has been a museum since 1983.',
  look='The mill building and the carving and pattern shop (about 1910), the paint shop, the roundhouse, the machine shop and the assembly building (1915). Inside are the carving floor, the paint shop and a 1916 Special Number One three-abreast carousel that still runs, with a second carousel, more than ten band organs and the only working Wurlitzer perforator, which still cuts organ rolls.',
  hook='The factory that carved America\'s carousels, with the horses still going round.',
  accn='Herschell Carrousel Factory Museum, 180 Thompson Street. Hours and admission (two ride tokens included) from the museum\'s own page; Kiddieland is open in summer only.',
  links=[W('Herschell Carrousel Factory Museum'), NR('85000856','Allan Herschell Carousel Factory'), ['Herschell Carrousel Factory Museum: hours and admission','https://carrouselmuseum.org/hours-admission--directions.html']],
  conf=None, th=None, thn=None, brick='?', hours='2026 season: Wednesday to Saturday 10 a.m. to 4 p.m., Sunday noon to 4 p.m.'),

N('herschell-spillman-motor-company-north-tonawanda','Herschell-Spillman Motor Company Complex (Remington Lofts)','North Tonawanda','wny','industry','standing',43.02320,-78.87392,'exact','view','drive','','1895–1921',
  'It began about 1895 as the power house of the Buffalo and Niagara Falls Electric Railway. Herschell-Spillman, the carousel and engine makers, added four-story concrete and brick daylight factories in about 1913, 1917 and 1920-1921 and built engines here until it sold the plant to Remington Rand in 1925; Remington Rand stayed until about 1965. It is now loft apartments.',
  look='The one-story red brick power house on Sweeney Street with a limestone panel in its gable reading "Power House Buffalo & Niagara Falls Electric Railway 1895", joined to the L of four-story reinforced concrete and brick factory wings with big bays of windows, and the base of an iron water tower at the back.',
  accn='Private apartments (Remington Lofts) at 184 Sweeney Street, beside the Erie Canal: look from the street.',
  links=[W('Herschell–Spillman Motor Company Complex'), NR('13000358','Herschell-Spillman Motor Company Complex')],
  conf=None, th=None, thn=None, brick='some', bcol='red', hours='',
  arch='Durolithic Co.', builder='J. W. Cowper Co.', archw='National Register form: plans by Durolithic Co. (1917 addition); J. W. Cowper Co., Buffalo contractor, for the 1920-21 addition',
  stone='POWER HOUSE BUFFALO & NIAGARA FALLS ELECTRIC RAILWAY 1895', stonew='National Register form (2013): a limestone inset panel in the gable reads "Power House Buffalo & Niagara Falls Electric Railway ~1895~"'),

N('riviera-theatre-north-tonawanda','Riviera Theatre','North Tonawanda','wny','civic','standing',43.02356,-78.87687,'exact','open','drive','','1926',
  'A movie and vaudeville house opened in 1926 as "The New Riviera", designed by Leon H. Lambert and Sons. Its Mighty Wurlitzer, Opus 1524, was shipped on November 19, 1926 from the Wurlitzer factory four miles away and is one of two original Wurlitzer demonstrator organs. An organ society bought the organ in the early 1970s and the theatre in 1988, and volunteers have run it since.',
  look='The restored marquee (2014) on Webster Street; inside, 1,140 seats, a balcony, a painted fire curtain, a ten-foot crystal chandelier from Buffalo\'s Genesee Theatre in the main dome, and the Wurlitzer console painted to match the house.',
  hook='A Wurlitzer demonstrator organ still playing four miles from where it was built.',
  accn='Owned and run by the Riviera Theatre and Organ Preservation Society, 67 Webster Street (the Register gives 27 Webster). Open for concerts, films and organ shows on scheduled dates; the theatre\'s own calendar was not read here.',
  links=[W('Riviera Theatre (North Tonawanda, New York)'), NR('80002731','Riviera Theatre')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Leon H. Lambert and Sons', archw='National Register record (Lambert, Leon H., & Sons)'),

N('ascension-church-north-tonawanda','Ascension Roman Catholic Church Complex','North Tonawanda','wny','worship','standing',43.03299,-78.87539,'site','view','drive','','1888–1922',
  'North Tonawanda\'s first Catholic parish, built for immigrant factory workers. Its wooden church of 1888 by William H. Archer burned on December 21, 1893, and Archer\'s brick and stone church took its place within a year, dedicated in December 1894; the school (1907), convent (1910) and rectory (1922) followed. The parish merged into St. Jude the Apostle in 2007, and the buildings were sold in 2011 for private and commercial use.',
  look='A cruciform Gothic Revival church of brick in running bond on a Medina sandstone foundation, perhaps partly from the 1888 church, with buttresses and a three-story crenellated tower whose wooden spire came down in 1913. The altars, pews and the windows behind the altar were taken out in 2007; the rest of the stained glass stayed, with the Ascension and the Assumption in the transepts (Register form, 2016). Present use not confirmed.',
  accn='Private, at Robinson and Vandervoort streets; the school, convent and rectory share the block. Look from the street.',
  links=[NR('16000592','Ascension Roman Catholic Church Complex')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William H. Archer', archw='National Register form: designed by English architect William H. Archer (1888 church and the 1894 church)'),

N('us-post-office-north-tonawanda','U.S. Post Office, North Tonawanda','North Tonawanda','wny','civic','standing',43.02496,-78.87308,'exact','open','drive','','1912–1914',
  'A Classical Revival post office designed in 1912 by Oscar Wenderoth of the Treasury\'s Office of the Supervising Architect and finished in 1914, one of the New York post offices of that office. It is still the city\'s post office.',
  look='Two stories, with a tall central portico of two pairs of coupled columns on granite pedestals and a domed cupola. The lobby is open in post office hours; its fittings were not checked.',
  accn='The working post office at 141 Goundry Street; its hours were not checked.',
  links=[W('United States Post Office (North Tonawanda, New York)'), NR('88002357','US Post Office, North Tonawanda')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Oscar Wenderoth', archw='National Register record (Wenderoth, Oscar; US Treasury Department) and Wikipedia'),
]

PIN_NOTES={
 'us-customhouse-niagara-falls':'OpenStreetMap\'s point for the Heritage Center at 2245 Whirlpool Street.',
 'whitney-mansion-niagara-falls':'Wikipedia\'s point; on the aerial it is on a large house above the riverside path; the sources give no street address, so the pin is kept at site level.',
 'oakwood-cemetery-niagara-falls':'The middle of the cemetery as OpenStreetMap maps it; the gate is on Portage Road.',
 'niagara-falls-armory':'Address point for 901 Main Street.',
 'united-office-building-niagara-falls':'OpenStreetMap\'s point for the Giacomo hotel, 222 1st Street; the Register list point is about 200 m north.',
 'holy-trinity-church-niagara-falls':'OpenStreetMap\'s place of worship for Holy Trinity.',
 'first-presbyterian-church-niagara-falls':'OpenStreetMap\'s place of worship at 311 1st Street.',
 'niagara-reservation':'Moved onto the park ground at Prospect Point beside the observation tower (OpenStreetMap\'s point fell on the rocks at the brink of the American Falls); the reservation covers the shore and the islands, so the pin is an area pin.',
 'frontier-house-lewiston':'Address point for 460 Center Street.',
 'fort-niagara-light':'OpenStreetMap\'s lighthouse on Scott Avenue, which agrees with the Register list; Wikipedia\'s point is 220 m west, inside the fort. On the aerial a tall shadow falls from that spot on the river bank south of the parking lot, but the tower itself cannot be told from the trees.',
 'st-johns-episcopal-church-youngstown':'Street-address point for 117 Main Street.',
 'herschell-carrousel-factory-museum':'OpenStreetMap\'s museum point at 180 Thompson Street.',
 'herschell-spillman-motor-company-north-tonawanda':'OpenStreetMap\'s Remington Lofts building, 184 Sweeney Street.',
 'riviera-theatre-north-tonawanda':'OpenStreetMap\'s theatre point on Webster Street.',
 'ascension-church-north-tonawanda':'Address point for 172 Robinson Street.',
 'us-post-office-north-tonawanda':'OpenStreetMap\'s post office at 141 Goundry Street.',
}
