# Southern Columbia County, New York: National Register listings the Atlas did not yet have, south of Hudson's latitude
# line 42.30: the mill villages of Philmont and Hillsdale, Hudson's last knitting mill and the Elisha Williams house,
# the Turtle House in Greenport, the Livingston family's Federal country houses in the town of Livingston (Teviotdale,
# Richmond Hill, Oak Hill and the site of The Hill), the Van Rensselaer and Conyn houses in Claverack, two Clermont brick
# houses, and the Methodist churches at North Hillsdale and Copake.
# Read from Wikipedia (raw text), the National Register records, Philmont's 2023 district nomination, the additional
# documentation for the Hillsdale district, the Town of Hillsdale's history, the Columbia County Historical Society's
# "Artifacts of Industry", the Governor's 2022 nominations release, the Historical Marker Database, American Aristocracy,
# Brownstoner, Rural Intelligence and Franklin Ellis's 1887 county history as transcribed online.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'colsouth_ntjl','label':'Southern Columbia County, New York','added':'2026-12-17 18:42'}

PHILHD=L('Philmont Historic District nomination (2023), Philmont Beautification Inc.','https://pb-inc.squarespace.com/storage/historic-district/1.%20NY_Columbia%20County_Philmont%20HD_form%20-%20final.pdf')
PBI=L('Philmont Beautification Inc.: the Village of Philmont Historic District','https://pb-inc.squarespace.com/historical-resources-survey')
HILLDOC=L('National Register additional documentation: Hillsdale Hamlet Historic District','https://www.parks.ny.gov/documents/shpo/national-register/HillsdaleHamletHistoricDistrictAddDocHillsdaleColumbiaCo.pdf')
HILLHIST=L('Town of Hillsdale: history of Hillsdale','https://hillsdaleny.com/wp-content/uploads/2019/12/HillsdaleHistory.cwk-WP.pdf')
CCHS=L('Columbia County Historical Society: Artifacts of Industry','https://cchsny.org/wp-content/uploads/2023/04/artifacts-of-industry_CCHS.pdf')
GOV22=L('Governor of New York: 11 nominations to the State and National Registers (December 12, 2022)','https://www.governor.ny.gov/news/governor-hochul-announces-11-nominations-state-and-national-registers-historic-places')
HPHARDER=L('HistoryPointer: Harder Knitting Mill','https://historypointer.com/nris/resource/100008575')
AAHILL=L('American Aristocracy: The Hill','https://americanaristocracy.com/houses/the-hill')
AAOAK=L('American Aristocracy: Oak Hill','https://americanaristocracy.com/houses/oak-hill-2')
HMHILL=L('HMdb: "The Hill" marker','https://www.hmdb.org/m.asp?m=165566')
BROWN=L('Brownstoner: the Old Turtle House (February 14, 2020)','https://www.brownstoner.com/upstate/old-turtle-house-greenport-hudson-joab-center-eastview-studentroth14-fabiano-boulevard-for-sale')
RURAL=L('Rural Intelligence: Richmond Hill (February 5, 2019)','https://www.ruralintelligence.com/richmond-hill/')
ELLIS=L('Ellis, History of Columbia County (1887): North Hillsdale Methodist Episcopal Church','https://www.usgennet.org/usa/ny/county/columbia/hill/nohillsmeth.htm')

PLACES=[
N('philmont-historic-district','Philmont: the mill village on Agawamuck Creek','Philmont','hud','town','standing',42.24838,-73.65378,'area','public','walk','','early 1800s–1950s',
  'Philmont grew up beside the falls of Agawamuck Creek. By 1850 a power canal about 2,000 feet long, dug in the late 1840s and fed from Summit Lake above the High Falls dam, ran past a string of mill seats, and the New York and Harlem Railroad arrived in 1852. Straw paper and hosiery makers used the water and the trains for decades; Nelson Akin opened his first mill on the lowest seat in the early 1860s, and the village was at its busiest in the late 1880s. Nearly every mill had shut by the 1950s; Akin\'s two four-story brick mills were pulled down, and the High Rock mill burned in 1977. Most of the village became a Register district in 2024, with 352 contributing buildings, sites and objects.',
  look='Main Street is lined with two-story frame shops with Italianate and Queen Anne trim. The district form singles out the three-story brick Summit Mill on Summit Street beside the High Falls dam, whose powerhouse is the only stone building in the village; the old Empire House, a three-story brick hotel at the east end of Main Street that became a mill by the 1920s; ten joined brick tenements Akin built on Prospect Street; Factory Row (Cedar Row), eight matching Gothic Revival houses he built on lower Main Street in the early 1860s; the brick Harder mansion of the 1850s at 40 Main Street; two brick High Victorian Gothic churches; and the Georgian Revival Bank of Philmont. Summit Lake, 36 acres behind the dam, is part of the district. The old mill ponds are now open ground, among them Memorial Park and the ballfield.',
  hook='A knitting-mill village where the mill ponds became the parks.',
  accn='A village whose streets and sidewalks are public roads: walk Main Street, Summit Street and Prospect Street on the sidewalks. The houses, tenements and mills are private; look from the street. The High Falls Conservation Area, with its own lot, is at the west end of the village.',
  links=[PHILHD,PBI,NR('100010025','Philmont Historic District (additional documentation)')],
  conf=None, th=None, thn=None, brick='some', hours=''),

N('hillsdale-hamlet-historic-district','Hillsdale hamlet','Hillsdale','hud','town','standing',42.17988,-73.52164,'area','public','walk','','c. 1790–1945',
  'The hamlet at the crossing of Routes 22 and 23 was called Nobletown before the town took the name Hillsdale; the Great Road from Albany to Boston ran through it, and the Register district is described as a Federal-period turnpike town that turned into a railroad town. The New York and Harlem Railroad reached Hillsdale in 1852 and the place grew round its station; the Slawson Brothers\' milk depot of the early 1890s, which shipped milk to New York City, was the biggest employer until it was sold to Sheffield Farms after the First World War. Passenger trains stopped on March 20, 1972, and freight about four years later. The district was listed in 2010 with 128 contributing buildings.',
  look='Federal and mid-19th-century houses, churches and stores along Routes 22 and 23, Anthony Street and Cold Water Street. The town\'s history says the station is gone, the milk depot has become an apartment house, and the old foundry stands empty, rust-coloured. One small curiosity added to the district later: the Hillsdale High House at 2573 Route 23, a 1933 bungalow built by the local architect Roy Van Deusen from materials taken out of the closed Hillsdale High School.',
  hook='A turnpike hamlet that the Harlem Railroad and the milk trains made.',
  accn='A hamlet on two state highways, which with the village streets are public roads: walk the sidewalks and look from the street; nearly every building is private. Parking along the hamlet\'s streets was not checked.',
  links=[W('Hillsdale Hamlet Historic District'),HILLDOC,HILLHIST,NR('09001283','Hillsdale Hamlet Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('harder-knitting-mill-hudson','Harder Knitting Mill (Empire Knitting Mill)','Hudson','hud','industry','standing',42.25052,-73.78149,'exact','view','drive','','1880s',
  'William A. Harder, an inventor with at least five patents, learned the trade in his father\'s mill in Philmont and from 1882 opened knitting mills across the Hudson Valley. This four-story brick mill on Washington Street, built in the 1880s and one of the largest in Hudson, made knit goods a floor at a time: spinning on the third floor, carding and knitting on the second, washing, drying, seaming and finishing on the first. It is the last knitting mill left in Hudson and the only building left of the eight factories that made up Union Mills. The county historical society wrote in 2023 that it had stood empty since its last tenant left in 1960; it was listed on the Register in January 2023.',
  look='A four-story brick mill block; the listing counts two contributing buildings. The Register listing gives its address as 549 Washington Street and the county historical society as 561. Interior not checked; present use not checked.',
  hook='Hudson\'s last knitting mill, empty since 1960.',
  accn='Private property on Washington Street; look from the street. Not open to visitors.',
  links=[CCHS,GOV22,HPHARDER],
  conf='mixed', th=None, thn=None, brick='?', hours='', builder='William A. Harder', archw='Governor\'s 2022 nominations release: builder William A. Harder'),

N('jacob-rutsen-van-rensselaer-house-claverack','Jacob Rutsen Van Rensselaer House and Mill Complex','Claverack','hud','landmark','standing',42.22101,-73.71174,'site','view','drive','','1768–1884',
  'Jacob Rutsen Van Rensselaer built this brick house on an English basement to replace the home of his father, General Robert Van Rensselaer; Wikipedia gives the design to the French architect Pierre Pharoux, while the Register record lists the architect as unknown and gives the years 1768, 1805 and 1840. The Millers, who owned it from the late 19th century, added a two-story rear wing in 1929 and laid out gardens and fish ponds; in the late 1950s it was cut into seven apartments, and in the 1960s most of the land was sold for building lots. In 1975 the film director James Ivory bought the house and 12 acres and restored it; he, Ismail Merchant and Ruth Prawer Jhabvala wrote films there and edited some in the apple barn.',
  look='Fourteen buildings in all: the two-story brick house with a pair of octagonal rooms and 12-foot ceilings, given a white balustrade and a pillared porch in the Gilded Age; an office and two big barns behind it; an 18th-century mill with 19th- and early 20th-century additions; the remains of early waterworks; a store or cooperage; a frame house of about 1830 and two more dwellings; and an Italianate house of about 1884 with its carriage house, ice house, shop and animal barn. A private home; interior not open.',
  hook='A Van Rensselaer mill seat where Merchant Ivory wrote its films.',
  accn='Private home on NY 23 east of Claverack; look from the road only and do not use the drive.',
  links=[W('Jacob Rutsen Van Rensselaer House and Mill Complex'),NR('82003352','Van Rensselaer, Jacob Rutsen, House and Mill Complex')],
  conf='mixed', th=None, thn=None, brick='?', hours='', arch='Pierre Pharoux', archw='Wikipedia; the National Register record gives the architect as unknown'),

N('teviotdale-linlithgo','Teviotdale (Walter Livingston House)','Linlithgo, Livingston','hud','landmark','standing',42.15361,-73.84056,'area','view','drive','','1773–1774',
  'When Robert Livingston, the third and last lord of Livingston Manor, died in 1790, he split the land east of the Post Road among four sons, about 28,000 acres each. His son Walter built Teviotdale as a country house on a rise between the Klein Kill and the Roeloff Jansen Kill, about 1773 by Wikipedia and in 1774 by the Register record. Walter\'s daughter Harriet married Robert Fulton in 1806 and the couple used it as their country home; Christian Cooper, once a servant of the family and a War of 1812 veteran, later came to own it and died in 1895 aged 110. Empty by the 1920s, it was restored in the 1970s by the designer Harrison Cultra and Richard Barker.',
  look='A two-and-a-half-story Georgian and Federal house of stone and brick; Robert and Harriet Fulton added the piazza, the Palladian window in the centre of the front and the stucco coat in the early 1800s. A private house; interior not open.',
  hook='Robert Fulton\'s country house on the Livingston manor.',
  accn='Private home on Wire Road; look from the road only.',
  links=[W('Teviotdale (Linlithgo, New York)'),NR('79003794','Teviotdale')],
  conf='mixed', th=None, thn=None, brick='?', hours='', arch='Walter Livingston; George Sperling', archw='National Register record, which names Walter Livingston and George Sperling in its architect and builder field'),

N('richmond-hill-livingston','Richmond Hill (Walter Tryon Livingston farm)','Livingston','hud','landmark','standing',42.12667,-73.81972,'area','view','drive','','1807–1814',
  'A Livingston country seat and working farm on the old manor lands: Wikipedia and the Register record date the Federal house to 1813–1814 and name Walter Tryon Livingston, while a 2019 sale listing written up by Rural Intelligence says it was built in 1807 for Walter Livingston. The listing counts ten old outbuildings, and the farm was listed in 1988 for its architecture and its farming. In 2019 the house was for sale on 58 acres surrounded by protected land.',
  look='A two-story brick house with a gable roof and a slightly projecting three-bay centre, carved mantels, a wide hall and a staircase with two landings. Beside it a big Dutch barn, two smaller barns, a dairy barn with a high loft, a carriage house, privy, shop, shed and well. A private home; interior not open.',
  hook='A Livingston farm that still has its Dutch barn.',
  accn='Private property on County Route 31; look from the road only.',
  links=[W('Richmond Hill (Livingston, New York)'),NR('88000917','Richmond Hill'),RURAL],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('the-hill-henry-w-livingston-site','The Hill (Henry W. Livingston House) site and marker','Livingston','hud','landmark','marker',42.17290,-73.75025,'site','view','drive','burned','1799–1972',
  'Congressman Henry Walter Livingston, who grew up at Teviotdale, built The Hill near Bell\'s Pond on 271 acres of the old manor. Its date is given three ways: about 1799 (American Aristocracy), 1802 (the 1932 state marker) and 1803 (Wikipedia and the Register record). It was a stuccoed brick house with a two-story portico of four Ionic columns, curved bays holding oval rooms, and wings ending in octagons joined by curved porches. It passed through Livingstons, LeRoys, Foxes and the Bell family and was listed on the Register in 1971; in 1972, American Aristocracy says, a developer set it on fire and it burned to the ground.',
  look='The New York State Education Department\'s roadside marker of 1932, "The Hill", on Bells Pond Road. The house is gone; whether any foundations are left on the private ground was not checked.',
  hook='A Livingston mansion burned by a developer the year after it was listed.',
  accn='The marker stands on the north side of Bells Pond Road (County Route 12), half a mile east of Route 82. The ground beyond it is private.',
  links=[W('Henry W. Livingston House'),NR('71000536','Livingston, Henry W., House'),AAHILL,HMHILL],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('oak-hill-linlithgo','Oak Hill (John Livingston House)','Linlithgo, Livingston','hud','landmark','standing',42.2,-73.84444,'area','ask','drive','','1793–c. 1900',
  'John Livingston, a son of the third lord of Livingston Manor, built Oak Hill in 1793 on the northwest corner of the manor, where, the story goes, he chose the spot after climbing an oak tree to see the view; the Register record gives 1795. He had first lived a little south of Johnstown, the place now called Livingston and named after him. He died at Oak Hill in 1822 and is buried at the Linlithgo Reformed Church. The house has never left the family.',
  look='A two-and-a-half-story Federal brick block, given a mansard roof and cornice, front porch and kitchen wing in the late 19th century. On the estate are a Colonial Revival gatehouse of 1900, a carriage house, a corncrib, a barn of 1801, and older houses: the Caperus Cole house of 1778 and the Studley house of 1780. Interior not open.',
  hook='The Livingston house that has stayed with the Livingstons.',
  accn='A private family estate off Oak Hill Road near the Rip Van Winkle Bridge; American Aristocracy says the family still lives there and that the front lawn can be hired for weddings. It is not open to visitors.',
  links=[W('Oak Hill (Linlithgo, New York)'),NR('79001573','Oak Hill'),AAOAK],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('elisha-williams-house-hudson','Elisha Williams House (Hawthorne House)','Hudson','hud','landmark','standing',42.24716,-73.77170,'exact','view','drive','','c. 1810',
  'Elisha Williams, a Connecticut-born lawyer famous as an orator, moved to Hudson in 1799 and served nine terms in the State Assembly as a Federalist; at the 1821 constitutional convention he argued against giving the vote to men without property, and lost. He built or bought this house about 1810, when it stood on his estate outside the city facing the Union Turnpike, and sold it in 1832, a year before he died. It was called the Hawthorne House after the word on its cornerstone; Aitken Avenue, built beside it in 1913, is named for a later owner.',
  look='A two-and-a-half-story, five-bay brick house in common bond on a stone foundation, set at an angle to the street, with two dormers carrying bargeboards and a two-story kitchen wing. Unlike Hudson\'s other Federal houses it has no fanlight or sidelights at the door. A limestone cornerstone at the southwest corner reads "Hawthorne". Inside, the cherry staircase and the parlour mantel are original; a private home.',
  hook='The Federalist orator\'s house, angled off the street grid.',
  accn='Private home at 7 Aitken Avenue, two houses north of Green Street; look from the sidewalk.',
  links=[W('Elisha Williams House'),NR('99001483','Williams, Elisha, House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  stone='Hawthorne', stonew='Wikipedia: a limestone cornerstone with "Hawthorne" on it at the southwest corner; it may have come from Hawthorne Valley near Spencertown'),

N('turtle-house-greenport','Turtle House (Joab Center House)','Greenport','hud','landmark','standing',42.26080,-73.76726,'exact','view','drive','','1812–1820',
  'Captain Joab Center and his wife Eunice Jenkins Center built this Federal house between 1812 and 1820 (Brownstoner; Wikipedia says about 1820). Its lozenge-shaped main block, with a giant portico at front and back and a swooping roof line, gave it its names. The Centers left in 1836; the McGiffert family held it for about 67 years, a New York police captain made it his country retreat in 1903, Country Life ran it in 1923 as "An Oval House Near Hudson", and the Historic American Buildings Survey drew it in the 1930s. In 2020, after the death of the antiquarian who had owned it since the late 1990s, it was for sale.',
  look='A brick core with a brick wing on each side, the wings raised from one story in the 1830s, and two semicircular porticoes of giant wooden columns with Ionic capitals; the local story that they are ships\' masts is doubted. Inside are double parlours with marble mantels of the 1830s and the original cellar kitchen with a cooking hearth and bake oven. A private home.',
  hook='An oval Federal house that looks like a turtle, or a ship.',
  accn='Private home at 14 Fabiano Boulevard; look from the street.',
  links=[W('Turtle House'),NR('01000309','Turtle House'),BROWN],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('north-hillsdale-methodist-church','North Hillsdale Methodist Church (Wesleyan Chapel)','North Hillsdale, Hillsdale','hud','worship','standing',42.23736,-73.50806,'site','view','drive','','1837–1859',
  'A Methodist class met here from about 1810; its first church was shared with the Baptists. In 1837 the society chose to build its own near the North Hillsdale cemetery, and Philip Becker built it for about $3,500; it was dedicated late in 1838, the society having been incorporated that January as the Wesleyan Chapel of North Hillsdale. In 1859 the building was repaired and given its portico and steeple for about $1,500, the year a revival brought in more than eighty members.',
  look='A one-story timber-frame Greek Revival meeting house with a monumental portico of four Doric columns and a steeple, both of 1859, and a rear addition of 1959. Interior not checked.',
  hook='A country chapel that grew a temple front in 1859.',
  accn='On the road through North Hillsdale beside the cemetery. Look from the road; whether services are still held was not checked.',
  links=[W('North Hillsdale Methodist Church'),NR('10000811','North Hillsdale Methodist Church'),ELLIS],
  conf=None, th=None, thn=None, brick='no', hours='?', builder='Philip Becker', archw='Ellis, History of Columbia County (1887): the church was built by Philip Becker'),

N('copake-united-methodist-church','Copake United Methodist Church and Copake Cemetery','Copake','hud','worship','standing',42.10403,-73.55090,'exact','view','drive','cemeteries','1757–1854',
  'A Methodist meeting house of about 1854 set inside the older Copake Cemetery, whose earliest burial is dated 1757; most of the stones are from the first decades of the 19th century. The Register record names Jude Snyder as the builder. Church and cemetery were listed together in 2007.',
  look='A one-story timber-frame meeting house in the Greek Revival manner with a stout portico of four Ionic columns and a two-stage belfry, among the gravestones. Interior not checked.',
  hook='A Greek Revival chapel standing in a graveyard begun in 1757.',
  accn='On Church Street in Copake hamlet, near the Grange hall and the memorial clock. Look from the street; the cemetery can be walked in daylight with respect. Who keeps the cemetery and the church\'s service times were not checked.',
  links=[W('Copake United Methodist Church and Copake Cemetery'),NR('07000624','Copake United Methodist Church and Copake Cemetery')],
  conf=None, th=None, thn=None, brick='no', hours='?', builder='Jude Snyder', archw='National Register record: Snyder, Jude (builder)'),

N('bouwerie-clermont','Bouwerie','Clermont','hud','landmark','standing',42.08944,-73.81278,'area','view','drive','','1762',
  'A Georgian farmhouse of 1762 on Buckwheat Bridge Road, among the oldest houses in Clermont, listed on the Register in 1983 with the town\'s other old houses.',
  look='A large two-story house of patterned brick under a gambrel roof, with frame wings at the back; three joined barns stand on the property. A private farm; interior not open.',
  hook='A 1762 patterned-brick gambrel house.',
  accn='Private property on Buckwheat Bridge Road; look from the road only.',
  links=[W('Bouwerie'),NR('83003918','Bouwerie')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('conyn-van-rensselaer-house-claverack','Conyn–Van Rensselaer House','Claverack','hud','landmark','standing',42.19750,-73.75236,'site','view','drive','','1766–1860',
  'Kasparus Conyn, of the Palatine German families who settled round Germantown, was a captain in a provincial regiment and took the American side in the Revolution; Wikipedia says he put up this house in 1776, while the Register record gives 1766 among its years, with 1800 and 1860. After Conyn\'s death the Van Rensselaers, the neighbouring family, took the farm and have kept it since. It was listed in 2009.',
  look='A two-and-a-half-story brick house under a gambrel roof, with barns and outbuildings; Wikipedia says it has been thoroughly restored. A private farm; interior not open.',
  hook='A Revolutionary captain\'s gambrel brick house.',
  accn='Private property at 644 Spook Rock Road (Wikipedia places it on Stone Mill Road); look from the road only.',
  links=[W('Conyn Van Rensselaer House'),NR('09000861','Van Rensselaer, Conyn, House')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('thomas-brodhead-house-clermont','Thomas Brodhead House (The Brick House)','Clermont','hud','landmark','standing',42.09,-73.8225,'site','view','drive','','c. 1795',
  'A Federal brick farmhouse of about 1795 on US 9, known as The Brick House. It was listed on the Register in 1983 with the other old houses of Clermont.',
  look='A two-story, three-bay brick house with a hipped roof, and a brick smokehouse beside it. A private home; interior not open.',
  hook='',
  accn='Private home on US 9 in Clermont; look from the road. US 9 is busy here: do not stop on the travel lanes.',
  links=[W('Thomas Brodhead House'),NR('83003919','Brodhead, Thomas, House')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'philmont-historic-district':'ArcGIS address point for 40 Main Street (the Harder mansion named in the district form), in the middle of the village.',
 'hillsdale-hamlet-historic-district':'Wikipedia coordinate for the district, at the crossing of Routes 22 and 23.',
 'harder-knitting-mill-hudson':'ArcGIS address point for 549 Washington Street, the Register address; it lands on a long, large industrial building, the mill.',
 'jacob-rutsen-van-rensselaer-house-claverack':'Moved from the Register point, which fell in the millpond, onto the long red building beside the dam that OpenStreetMap names Red Mills Dam (the mill); the house itself was not picked out on the aerial.',
 'teviotdale-linlithgo':'Wikipedia and Register list coordinate; on the aerial it falls in woods a little west of two houses near Wire Road, and which building is Teviotdale was not settled, so the pin is the vicinity only.',
 'richmond-hill-livingston':'Wikipedia and Register list coordinate; on the aerial it falls in a field east of County Route 31, with farm buildings and barns along the road to the south and west; which is the house was not settled, so the pin is the vicinity only.',
 'the-hill-henry-w-livingston-site':'HMdb position of the 1932 state marker "The Hill"; the aerial shows it at a drive mouth on Bells Pond Road east of Bell\'s Pond; the marker itself is too small to see.',
 'oak-hill-linlithgo':'Wikipedia coordinate, rounded to 42.2, -73.84444: it falls in woods between the river and Oak Hill Road, and the house was not picked out on the aerial, so the pin is the vicinity only.',
 'elisha-williams-house-hudson':'ArcGIS address point for 7 Aitken Avenue, on the house.',
 'turtle-house-greenport':'ArcGIS address point for 14 Fabiano Boulevard (address from Brownstoner), on the house among later suburban houses.',
 'north-hillsdale-methodist-church':'Wikipedia and Register list coordinate, beside a small building just west of County Road 21; the aerial did not show plainly that it is the church, nor where the cemetery is.',
 'copake-united-methodist-church':'Moved 43 m from the Wikipedia point, which was on the road, onto the white-roofed building at the south edge of the cemetery north of County Route 7A.',
 'bouwerie-clermont':'Wikipedia coordinate; on the aerial it falls in a marsh beside a pond, with houses 200 to 300 m to the east and northeast; the house was not picked out, so the pin is the vicinity only.',
 'conyn-van-rensselaer-house-claverack':'ArcGIS address point for 644 Spook Rock Road, the Register address; it lands on a house with barns west of the road.',
 'thomas-brodhead-house-clermont':'Wikipedia and Register list coordinate, on the east side of US 9 beside a house; that this house is the Brodhead house was not confirmed on the aerial.',
}
