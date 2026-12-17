# Kingston and the town of Ulster, Ulster County, New York: National Register listings the Atlas did not yet have.
# Uptown churches (St. Joseph's, the old 1833 "Brick Church" of the Dutch Reformed congregation; the Fair Street Reformed
# Church of 1850; the A.M.E. Zion Church), three burying grounds (the Pine Street African Burial Ground, Mount Zion Cemetery,
# the Sharp Burial Ground), the Kirkland Hotel, the Old Dutch Church Parsonage, the Forsyth villa by Richard Upjohn, the
# Jacob Ten Broeck stone house, the Ulster Performing Arts Center, the Lace Mill; in Ponckhockie the Cordts mansion
# (Edgewood) and the Moses Yeomans House; the Cornell Steamboat shops on the Rondout; and in the town of Ulster the
# Benjamin Ten Broeck tenant house. Read from Wikipedia, the National Register records, the Register forms on NPGallery
# (Lace Curtain Mills) and the state's copies (St. Joseph's, Pine Street), the Historical Marker Database, Hutton
# Brickyards, the Bardavon (UPAC), Chronogram and Mid-Hudson News.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def L(t, u): return [t, u]

BATCH={'key':'kgs_isfx','label':'Kingston, New York','added':'2026-12-17 17:49'}

PLACES=[
N('st-josephs-church-kingston','St. Joseph\'s Church (the 1833 "Brick Church")','Kingston','hud','worship','standing',41.93196,-74.01890,'exact','view','walk','','1832–1833',
  'Kingston\'s Dutch Reformed congregation built this church in 1832 and 1833 to the Albany architect Henry Rector\'s Greek Revival design, and dedicated it in August 1833; it was known as the "Brick Church". When the congregation moved across the street to its new stone church in 1852, the old one became an assembly hall and then, during the Civil War, a state armory and drill hall. The Catholic archdiocese of New York bought it in March 1868 for the new parish of St. Joseph, which said its first Mass here that September; J. A. Wood remodelled it in 1868 and 1869, and William J. Beardsley gave it a new brick Gothic front in 1898.',
  look='The 1898 front on Wall Street keeps the pediment shape of the old temple front, in red brick with terra cotta string courses. Down the sides and back the 1833 church shows through: Doric pilasters at the corners and a wooden cornice with triglyphs and guttae, the Register nomination says. Inside, the stained glass survives; the side galleries, frescoes and side altars were taken out in 1972. Beside it are the 1874 rectory and, across Wall Street, the 1913 school and convent and the 1963 school (now the parish center).',
  hook='A Catholic church that began as the Dutch Reformed "Brick Church" and was a Civil War drill hall in between.',
  accn='An active Catholic parish church at 242 Wall Street, a block from the Old Dutch Church. Mass times were not read from the parish\'s own page. Street and municipal parking uptown. The 1913 school and convent were sold by the parish and are private.',
  links=[L('National Register nomination (New York State copy)','https://www.parks.ny.gov/documents/shpo/national-register/StJosephsParishComplexKingstonUlsterCo.pdf')],
  conf=None, th=None, thn=None, brick='some', bcol='red', hours='',
  arch='Henry Rector; J. A. Wood; William J. Beardsley', builder='Ambrose V. Brown',
  archw='National Register nomination (state copy): Henry Rector designed the 1832-33 church, Ambrose V. Brown held the building contract, J. A. Wood the 1868-69 renovation, William J. Beardsley the 1898 facade',
  trig='yes', legow='National Register nomination (state copy): "the wood cornice with triglyphs and guttae" on the side and rear walls of the 1833 church'),

N('fair-street-reformed-church-kingston','Fair Street Reformed Church (Second Reformed Dutch Church)','Kingston','hud','worship','standing',41.93140,-74.01782,'exact','view','walk','','1850',
  'Twenty-seven people founded the Second Reformed Church of Kingston at the county courthouse in January 1849, and began this church in 1850, of dolomite limestone from a quarry on upper Pearl Street; the historical marker calls it the oldest public worship building in Kingston. Its steeple was said to be the tallest of its day outside New York City until a gale blew it over on Good Friday, March 17, 1854. Nobody was hurt, and the congregation took it as a sign of God\'s displeasure with their pride and vowed never to put it back.',
  look='A meeting-house-shaped Gothic Revival church of native limestone blocks, with a monumental buttressed entry tower in the middle of the front, rising several stories to a pyramidal roof (Wikipedia). Interior not checked.',
  hook='The steeple blew down in 1854 and the congregation swore never to rebuild it.',
  accn='An active congregation (Fair Street Reformed Church) at 209 Fair Street, between Pearl Street and Maiden Lane; the historical marker stands on Fair Street. Service times not checked. Street parking uptown.',
  links=[W('Second Reformed Dutch Church of Kingston'), NR('01001393','Second Reformed Dutch Church of Kingston'), L('Historical Marker Database: Fair Street Church','https://www.hmdb.org/m.asp?m=57762')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Thomas Thomas Jr.', archw='National Register record (architect Thomas, Thomas Jr.)'),

N('ame-zion-church-kingston','A.M.E. Zion Church of Kingston (Franklin Street)','Kingston','hud','worship','standing',41.93012,-74.00874,'exact','view','walk','','1927–1929',
  'The oldest continuous African-American congregation in Kingston and Ulster County, founded in 1848 on land given by Sarah-Ann and Alexander Hasbrouck. Its first wooden church stood at what is now Broadway and Franklin Street; the second, built here in 1863, burned in 1926, and Black and white Kingstonians together rebuilt it from 1927, finishing in 1929 to the Kingston architect Thomas P. Rice\'s design. Rev. Jeremiah R. B. Smith, pastor 1882 to 1887, was the first African-American chaplain of the Grand Army of the Republic; the church was listed on the National Register with its cemetery in 2021.',
  look='A front-gabled neo-Gothic brick church three bays wide, with a square central bell tower topped by brick crenellation that gives it a castle look. The windows either side of the door have Gothic tracery and yellow stained glass; a cornerstone of about 1927 sits at the front northwest corner, and a stone panel over the entrance reads "A.M.E. Zion Church Est. 1848." Interior not checked.',
  hook='A castle-towered church of Kingston\'s oldest Black congregation, rebuilt by Black and white neighbours after a fire in 1926.',
  accn='An active church at 26 Franklin Street, in the Fourth Ward between Uptown and Midtown. Service times not checked. Street parking. Its Mount Zion Cemetery is a separate place, on South Wall Street.',
  links=[W('A.M.E. Zion Church of Kingston')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Thomas P. Rice', archw='Wikipedia: designed by Kingston architect Thomas P. Rice',
  stone='A.M.E. Zion Church Est. 1848.', stonew='Wikipedia: a stone inlay panel above the entrance inscribed with the words "A.M.E. Zion Church Est. 1848."'),

N('mount-zion-cemetery-kingston','Mount Zion Cemetery (A.M.E. Zion burial ground)','Kingston','hud','burial','standing',41.91917,-74.01167,'area','view','drive','cemeteries','1856–1967',
  'The burying ground of the A.M.E. Zion Church, on 2.4 acres in the Fifth Ward less than a mile south of the church. The first known burial was Samuel Tappan in 1856 and the last Beatrice Fitzgerald in 1967. Among those buried here are 26 Union soldiers of the 11th, 20th, 27th and 39th United States Colored Infantry, veterans of both World Wars, and the pastor Jeremiah R. B. Smith; many of the surnames are the Dutch, Huguenot and English names of the families who had enslaved their forebears.',
  look='104 grave markers, about 13 of them for people born before New York ended slavery in 1827 (Wikipedia). The city named it a landmark in 1983, and it went on the National Register with the church in 2021.',
  accn='Owned by the A.M.E. Zion Church of Kingston, at 190 South Wall Street. Whether it is gated or open was not checked: look from South Wall Street and ask the church before going in.',
  links=[W('Mount Zion Cemetery (Kingston, New York)'), W('A.M.E. Zion Church of Kingston')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('pine-street-african-burial-ground-kingston','Pine Street African Burial Ground','Kingston','hud','burial','traces',41.92998,-74.01500,'site','view','walk','cemeteries','1750–about 1870',
  'In 1750 the Trustees of Kingston set this ground aside as a "burying ground for colored people", and until about 1870 it was the main burial ground of Kingston\'s enslaved Africans and free Black people; it may hold as many as 575 people. About 1870 it was sold and became a lumberyard, and a house was built over part of it about 1910. When the lot faced a foreclosure sale in 2019 the Kingston Land Trust helped raise the money, and in February 2021 it was conveyed to Harambee, a Kingston African-American community group, as stewards in perpetuity.',
  look='A house and lawn: no gravestones stand above ground. Small marble markers outline the excavated sections of the lawn, where archaeologists recorded 27 burials, and the house is used as a cultural center and small museum with an exhibit on the burial ground (the Register nomination).',
  hook='Kingston\'s colonial burying ground for the enslaved, lost under a lumberyard and bought back in 2021.',
  accn='Owned by Harambee Kingston NY at 157 Pine Street; the burial ground runs under neighbouring private lots on Pine, St. James and Fair streets. Opening times for the house were not found: look from the sidewalk, and do not walk on the lawn, which is a grave site.',
  links=[L('National Register nomination (New York State copy)','https://www.parks.ny.gov/documents/shpo/national-register/PineStreetAfricanBurialGroundKingstonUlsterCo.pdf')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('sharp-burial-ground-kingston','Sharp Burial Ground (Albany Avenue Cemetery)','Kingston','hud','burial','standing',41.93266,-74.00839,'site','view','walk','cemeteries','1832–1870s',
  'Edward O\'Neil laid this cemetery out in 1832 with a plan for 210 graves, the larger lots at the back and front plots kept for each denomination; some graves may go back to 1810. It filled the gap between full churchyards and the rural cemeteries, and when Montrepose and Wiltwyck opened, many families moved their dead there; the last burials were in the 1870s. It sank into neglect until Friends of Historic Kingston cleaned it and restored the stones in 1995; it is the only cemetery in Ulster County on the National Register in its own right.',
  look='A level 1.6-acre plot of irregularly grouped stones behind a modern iron fence: the tall vase-shaped monument to O\'Neil (1856) with a carved laurel wreath, an obelisk for the congressman Abraham J. Hasbrouck, and willow-and-urn carvings on several stones. The congressmen Jacob H. DeWitt and John Van Buren and the state senator John Sudam are buried here.',
  accn='Kept by Friends of Historic Kingston, on the east side of Albany Avenue near its junction with Interstate 587; an iron fence with a gate runs along the sidewalk. Whether the gate is open was not checked: look through the fence if it is shut. Street parking.',
  links=[W('Sharp Burial Ground'), NR('02001320','Sharp Burial Ground')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('kirkland-hotel-kingston','Kirkland Hotel','Kingston','hud','hotel','standing',41.93314,-74.01669,'exact','view','walk','','1899',
  'Margaret Conklin built this four-storey wooden hotel in 1899, in the new Tudor style, for people doing business at the county courthouse nearby; a rare survivor among wood-frame city hotels. The Saulpaughs gave it its name in the 1920s, and from the 1950s it held the Dutch Rathskeller in the basement; the hotel closed in 1968 and the restaurant in 1972, and the porch and cupola were stripped off. It came to the city in 1996 and was at one point to be torn down for a county parking garage, until the Rural Ulster Preservation Company bought and restored it in 2002, porch and cupola included.',
  look='Steep intersecting gables, a corner tower with cupola and finial over the entrance, and a porch wrapped round the ground floor, on a stone and brick foundation. Inside, the original plan, lath-and-plaster walls and a stair with metal newels survive (Wikipedia). Now offices and apartments.',
  hook='A Tudor-style wooden hotel that was once slated to make way for a parking garage.',
  accn='Offices and apartments of RUPCO at the corner of Main Street and Clinton Avenue, uptown. Look from the street. Municipal parking uptown.',
  links=[W('Kirkland Hotel'), NR('02001323','Kirkland Hotel')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('old-dutch-church-parsonage-kingston','Old Dutch Church Parsonage (Cornelius Masten Stone House)','Kingston','hud','landmark','standing',41.93083,-74.02067,'exact','view','walk','','1725',
  'A rubblestone house built in 1725, listed on the National Register in 2001 as the Old Dutch Church Parsonage and also known as the Cornelius Masten Stone House and the Julia Dillon House. Frame wings were added in 1919, in the Colonial and Dutch Colonial Revival styles (Wikipedia); the Register record names the architect Myron Teller and gives the years 1725, 1893 and 1919.',
  look='A one-and-a-half-storey rubblestone house with frame wings of 1919, at 109 Pearl Street. Interior not checked.',
  accn='A private house at 109 Pearl Street, a block south of the Old Dutch Church. Look from the sidewalk.',
  links=[W('Old Dutch Church Parsonage'), NR('01000845','Old Dutch Church Parsonage')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='old-dutch-church-kingston: the church on Wall Street and this stone house on Pearl Street are separate buildings a block apart',
  arch='Myron Teller', archw='National Register record (architect Teller, Myron; significant years 1725, 1893, 1919)'),

N('cordts-mansion-edgewood-kingston','Cordts Mansion (Edgewood)','Kingston','hud','landmark','standing',41.92958,-73.97235,'exact','open','drive','','1873',
  'The brick maker John Cordts, who started the Cordts and Hutton brickworks below it with William Hutton in 1865, built this three-storey Second Empire house on the hill above the Hudson in 1873; the family called it Edgewood. Its architect has never been identified (Hutton Brickyards). The artist Hunt Slonem owned it from 2001, and in 2021 it was bought by the owner of Hutton Brickyards, who turned it into a restaurant with 12 guest rooms. Sources give his middle initial as both A. and H.',
  look='A centre tower, a concave slate mansard roof with hooded dormers, iron cresting topped with fleur-de-lis finials, paired brackets, a columned verandah and a two-storey bay on the south, all over brick painted yellow. Inside, the drawing rooms are the restaurant; one orange salon keeps Slonem\'s colours (Chronogram).',
  hook='The brick baron\'s mansard mansion above his brickyard, now a hotel you can eat in.',
  accn='Edgewood at Hutton Brickyards, 132 Lindsley Avenue: a restaurant (Aster) and 12 guest rooms, open to the public with free parking and dinner by reservation (its own page). The brickyard below is a separate place.',
  links=[W('Cordts Mansion'), NR('07001039','Cordts Mansion'), L('Hutton Brickyards: Inside Edgewood','https://www.huttonbrickyards.com/articles-and-guides/edgewood-restaurant-bar-reopening'), L('Chronogram: Edgewood now open (2022)','https://www.chronogram.com/food-drink/cordts-mansion-aka-edgewood-now-open-for-dining-and-overnight-stays-17049438/')],
  conf=None, th=None, thn=None, brick='no', bcol='painted', hours='Restaurant Thursday to Saturday 5 to 9 p.m., Sunday brunch 11 a.m. to 3 p.m.; reservations required'),

N('moses-yeomans-house-kingston','Moses Yeomans House','Kingston','hud','landmark','standing',41.92818,-73.97308,'site','view','drive','','before 1776',
  'A one-and-a-half-storey Dutch Colonial stone house from before the Revolution, altered in the late 19th and early 20th centuries, in Ponckhockie across Lindsley Avenue from the Cordts mansion; the Register record gives the years 1742, 1777 and 1786. Wikipedia says it had ties to the Newark Lime and Cement Manufacturing Company, whose wood lot was beside it. It was listed in 2009.',
  look='The stone house with a 19th-century barn and shed. Wikipedia lists an early patent marker stone, a fieldstone marker, a stone slab and the ruins of a mill on the property, once part of the Cordts estate. Interior not checked.',
  accn='A private house at 252-278 Delaware Avenue, Ponckhockie. Look from the street; the mill ruins and marker stones are on private land.',
  links=[W('Moses Yeomans House'), NR('09000041','Moses Yeomans House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('benjamin-ten-broeck-house-ulster','Benjamin Ten Broeck House (Felten-Ten Broeck-Chmura House)','Town of Ulster','hud','landmark','standing',41.97588,-73.97002,'exact','view','drive','','1751–about 1770',
  'Benjamin Ten Broeck, great-grandson of Wessel Ten Broeck, built this stone house for his tenant farmers in three stages: 1751, 1765 and about 1770. The first tenants were a family named Felten, and a stove arrangement in the 1765 room, called a Stube and typical of German houses, points to Palatine German occupants in a Dutch-built house. British ships fired on Ten Broeck\'s own house in 1777 during the burning of Kingston, and the family sheltered here; the manor house was pulled down in 1904, leaving this as the only remnant of the estate.',
  look='A long one-and-a-half-storey house of limewashed limestone rubble, set back 200 feet behind trees, with red and green shutters, two brick chimneys and a shed-roofed porch. Inside are three open rooms with exposed beams, a Georgian mantel and a battened door with strap hinges; vandalism and theft have taken some original finishes (Wikipedia). It was photographed for the Historic American Buildings Survey in 1936.',
  hook='A Dutch-built tenant house where a German family cooked on a Stube, the last of the Ten Broeck estate.',
  accn='A private house on the east side of Flatbush Road (Route 32), just south of the Route 199 ramps to the Kingston-Rhinecliff Bridge; trees screen it from the road. Look from the road only.',
  links=[W('Benjamin Ten Broeck House'), NR('05001395','Benjamin Ten Broeck House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('jacob-ten-broeck-stone-house-kingston','Jacob Ten Broeck Stone House','Kingston','hud','landmark','standing',41.93359,-74.00859,'site','view','walk','','1803',
  'One of the rare high-style Federal houses in Kingston, built in 1803, the year Jacob Ten Broeck married Margrit Watson at the Old Dutch Church. Its stone kitchen wing may stand on the site of a house burned by the British in 1777. Greek Revival details came a few decades later and frame wings late in the 19th century; it has been a private home for over two centuries.',
  look='A two-storey, seven-bay house of limestone in rough courses with a wooden modillion cornice, a small porch over the front door, and a Federal round-arched doorway with a fan on the rear; a central hall runs to a curved back wall. It sits on an 8-acre lot with a pond behind, across Albany Avenue from the Sharp Burial Ground.',
  accn='A private house on the north side of Albany Avenue (Route 32). Look from the sidewalk.',
  links=[W('Jacob Ten Broeck Stone House'), NR('02001312','Jacob Ten Broeck Stone House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('forsyth-house-kingston','James and Mary Forsyth House','Kingston','hud','landmark','standing',41.93284,-74.01416,'exact','view','walk','','1849–1850',
  'An Italian villa of 1849 and 1850 by Richard Upjohn, celebrated in its day for its lavish decor; with Lafever\'s Old Dutch Church, it is the only pre-Civil War building in Kingston by a nationally known architect. James Forsyth, and a later owner after him, left the house after being accused of financial wrongdoing. In the 20th century it was a Masonic lodge, and since 1986 it has been the offices of a local construction company.',
  look='Two and a half storeys of load-bearing brick on a tooled limestone base, under a hipped roof with big bracketed eaves and a modillioned centre gable, with Ionic porches and cantilevered balconies with pierced railings. Inside, Wikipedia describes parquet floors, marble Italianate mantels, stained glass doors and a cantilevered stair; offices, so the interior is not open.',
  hook='Richard Upjohn\'s only house in Kingston, twice left by owners accused of fraud.',
  accn='Offices on the north side of Albany Avenue facing Academy Green Park, beside the old Governor Clinton Hotel. Look from the park or sidewalk.',
  links=[W('James and Mary Forsyth House'), NR('03000603','James and Mary Forsyth House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Richard Upjohn', archw='National Register record (architect Upjohn, Richard) and Wikipedia'),

N('lace-mill-kingston','United States Lace Curtain Mills (the Lace Mill)','Kingston','hud','industry','standing',41.93471,-73.99831,'exact','view','walk','','about 1902–1951',
  'The Kingston Board of Trade lured the United States Lace Curtain Mills to Midtown beside the West Shore Railroad, and the mill was built in one campaign about 1902 to 1903; its nine Jacquard looms used some four tons of cotton thread a week to make about 35,000 yards of lace. It became part of the Scranton Lace Company in 1946, the country\'s largest maker of Nottingham lace, which moved the work to Scranton in 1951. Long empty, it was turned by RUPCO into 55 affordable apartments for artists, opened in August 2015.',
  look='Three parallel brick buildings joined by a hyphen with the entrance and stair tower, with bluestone lintels and sills, full-height piers, corbelled cornices and peaked parapets. "UNITED STATES LACE CURTAIN MILLS" was still painted in faded white letters on the southern block when it was listed in 2013.',
  hook='A Nottingham lace mill turned into homes for artists.',
  accn='The Lace Mill apartments (RUPCO) at 165 Cornell Street, corner of South Manor Avenue: private homes, with common gallery and studio space for residents. Look from the street.',
  links=[W('United States Lace Curtain Mills'), NR('13000100','United States Lace Curtain Mills'), L('National Register form (NPGallery)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/13000100_text'), L('Mid-Hudson News: Lace Mill ready for occupancy (2015)','https://midhudsonnews.com/2015/08/15/kingston-lace-mill-factory-artist-housing-ready-for-occupancy/')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('ulster-performing-arts-center-kingston','Ulster Performing Arts Center (Broadway Theatre, 1927)','Kingston','hud','civic','standing',41.92904,-74.00454,'exact','open','walk','','1926–1927',
  'Built from October 1926 to designs by the New York architect Douglas P. Hall, and opened in June 1927 as the Broadway Theatre with five vaudeville acts and a Howard Hawks comedy before 1,703 people; the largest derrick in the state lifted its steel. The Walter Reade organization renamed it the Community Theatre in 1947 and added the portico in 1953, and closed it in 1977. A nonprofit bought it to save it from demolition; it is the only unaltered pre-war theatre left in the city and the largest proscenium theatre between Manhattan and Albany, run since 2006 by the Bardavon.',
  look='A brick front with a granite parapet carved with Aztec designs and a portico of four Corinthian columns. Inside, the 1,500-seat auditorium keeps its 40-foot proscenium arch with lions\' heads, steer skulls and candelabra and a coffered shallow dome; the lobbies mix the classical and Aztec themes (Wikipedia). Open for shows.',
  hook='A 1927 movie palace with Aztec trim that a town bought to keep.',
  accn='Bardavon\'s UPAC, 601 Broadway. Inside for performances with a ticket. Parking: a public lot a block away on Cornell Street and metered street parking (its own page).',
  links=[W('Ulster Performing Arts Center'), NR('79001639','Community Theatre'), L('Bardavon: UPAC information','https://www.bardavon.org/box-office/upac-information/')],
  conf=None, th=None, thn=None, brick='?', hours='Box office Tuesday to Friday 10 a.m. to 4 p.m.; inside for performances',
  arch='Douglas P. Hall', archw='Wikipedia (New York City architect Douglas P. Hall) and the National Register record (Hall, Douglas P.)'),

N('cornell-steamboat-shops-kingston','Cornell Steamboat Company shops (Cornell Shops Building)','Kingston','hud','industry','standing',41.92008,-73.97893,'exact','view','walk','','about 1875–1961',
  'Thomas Cornell came to Rondout in 1837 with a sloop and built the Cornell Steamboat Company, which dominated towing on the Hudson for over a century and by 1900 ran 60 tugs. These were its machine shops, where whole boats, engines and boilers were rebuilt: a brick centre section of about 1875, a main brick building of 1901 and a concrete-block addition of 1961. The company sold its boats in 1958; this building and the old boiler shop (now the Steel House Restaurant) are all that remain of its waterfront complex.',
  look='The long brick shop buildings on the Rondout Creek waterfront, with a historical marker. Wikipedia says Fleet Obsolete, a collection of navy patrol torpedo boats under restoration, has used the 1875 building since 2005; interior not checked.',
  hook='The shops that kept the Hudson\'s biggest tugboat fleet running.',
  accn='Privately owned (Historic Kingston Waterfront LLC, the marker says) at 108 East Strand, on the Rondout waterfront east of Broadway. Look from East Strand and the waterfront walk; the Trolley Museum is a short walk west.',
  links=[W('Cornell Steamboat Company'), L('Historical Marker Database: The Cornell Shops Building','https://www.hmdb.org/m.asp?m=204679')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'st-josephs-church-kingston':'OpenStreetMap building tagged Saint Joseph\'s Church, 242 Wall Street.',
 'fair-street-reformed-church-kingston':'OpenStreetMap place of worship, Fair Street Reformed Church, 209 Fair Street.',
 'ame-zion-church-kingston':'OpenStreetMap place of worship, A.M.E. Zion Church, 26 Franklin Street.',
 'mount-zion-cemetery-kingston':'Wikipedia article coordinate, 185 m north of the address point for 190 South Wall Street; both fall in leafless woods west of the road, inside the mapped Lawton Park, and no stones can be made out on the aerial, so it is marked area.',
 'pine-street-african-burial-ground-kingston':'OpenStreetMap building at 157 Pine Street.',
 'sharp-burial-ground-kingston':'OpenStreetMap cemetery area named Sharp Burial Ground on Albany Avenue; the Register list point is 600 m off.',
 'kirkland-hotel-kingston':'OpenStreetMap address point for 2 Main Street, beside Wikipedia\'s point.',
 'old-dutch-church-parsonage-kingston':'OpenStreetMap building at 109 Pearl Street.',
 'cordts-mansion-edgewood-kingston':'OpenStreetMap building at 132 Lindsley Avenue.',
 'moses-yeomans-house-kingston':'OpenStreetMap address point for 252 Delaware Avenue, at the Lindsley Avenue corner; the aerial shows trees and outbuildings on the lot and the stone house could not be picked out, so it is marked site.',
 'benjamin-ten-broeck-house-ulster':'OpenStreetMap building at 1019 Flatbush Road, at Wikipedia\'s point.',
 'jacob-ten-broeck-stone-house-kingston':'Moved 22 m from Wikipedia\'s point onto the long red metal-roofed house on the north-west side of Albany Avenue, with the pond behind it and a smaller building to its south, as Wikipedia describes the lot.',
 'forsyth-house-kingston':'OpenStreetMap house on Albany Avenue at Wikipedia\'s point, facing Academy Green.',
 'lace-mill-kingston':'OpenStreetMap building at 165 Cornell Street.',
 'ulster-performing-arts-center-kingston':'OpenStreetMap theatre, Ulster Performing Arts Center, 601 Broadway.',
 'cornell-steamboat-shops-kingston':'OpenStreetMap industrial building at 108 East Strand Street.',
}
