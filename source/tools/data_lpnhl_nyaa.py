# National Historic Landmarks, New York State outside New York City, first half of the list (A to H and John Jay): the rows the Atlas
# lacked and that a second source could be read for.
# Read from Wikipedia, the National Register records, the National Historic Landmark forms, and the pages of the Jay Heritage Center,
# Westchester County Parks, New York State Parks, Friends of John Jay Homestead, the Holland Land Office Museum, the Somers
# Historical Society, the Hudson River Valley National Heritage Area and the Geneseo preservation group APOG.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n, t): return ['National Historic Landmark form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NHLS/' + n + '_text']

BATCH={'key':'lpnhl_nyaa','label':'National Historic Landmarks, New York, A to H','added':'2026-12-22 17:42'}

PLACES=[
N('jay-estate-boston-post-road-rye','Jay Estate and the Boston Post Road Historic District','Rye','midh','mansion','standing',40.95728,-73.70607,'exact','public','walk','','1838',
  'Three country houses of the mid-1800s and their grounds, side by side between the old Boston Post Road and Milton Harbor. The middle one stands where John Jay, the first Chief Justice, grew up: his son Peter Augustus Jay signed a contract with the builder Edwin Bishop on November 17, 1836 for a new house costing $14,500, reused timbers and doors of the old one, and moved in early in 1838. In 1987 a Park Service historian found it boarded up, broken into and littered with old campfires. The Jay Heritage Center has since taken it on.',
  look='The Jay mansion is a white clapboard Greek Revival house, nine windows wide, with four fluted columns 29 feet 9 inches high; the 1907 carriage house near it keeps its original tower clock. North of it are Lounsberry, a gray wooden house of 1838 with Ionic columns, private and not open, and Whitby, a gray stone Gothic castle by Alexander Jackson Davis finished in 1854, now the clubhouse of the city-owned Rye Golf Club. Behind them the Marshlands Conservancy has three miles of trails down to the salt marsh. The Jay family cemetery, where John Jay was buried in 1829, is private and closed.',
  hook='A Greek Revival mansion found wrecked in 1987, on the ground where John Jay grew up.',
  accn='Jay Heritage Center, 210 Boston Post Road; the park round the house belongs to New York State and Westchester County. Daily parking is free, and leashed dogs are allowed outside the gardens. The mansion is closed except for special programs and exhibits, and the carriage house was closed for rehabilitation when its page was read in December 2026. The gardens open on set days in the warm season. Marshlands Conservancy is a county park with its own entrance on Route 1; no dogs there.',
  links=[W('Boston Post Road Historic District (Rye, New York)'),W('Jay Estate'),['National Register form, Boston Post Road Historic District','https://npgallery.nps.gov/GetAsset/8a324418-7c48-462d-8b8f-ac32455002a8'],['Jay Heritage Center: plan your visit','https://jayheritagecenter.org/visit/plan-your-visit/'],['Westchester County Parks: Marshlands Conservancy','https://parks.westchestercountyny.gov/marshlandsconservancy']],
  conf=None, th=None, thn=None, brick='no', hours='Jay Estate grounds: dawn to dusk all year. Marshlands trails: every day, dawn to dusk',
  arch='Alexander Jackson Davis', builder='Edwin Bishop', archw='National Register form: Davis designed Whitby; Jay signed a contract with Edwin Bishop for the Jay house, which has no architect of record'),

N('riverby-study-west-park','Riverby (John Burroughs\'s bark study)','West Park','midh','house','standing',41.80028,-73.95828,'area','ask','drive','','1873; study 1881',
  'The naturalist John Burroughs bought a nine-acre farm on the bank of the Hudson in 1873 and built a stone house on it. In 1881 he added a one-room study on a terrace below, where he wrote Fresh Fields, Signs and Seasons and other books. The study alone is the National Historic Landmark. The house was damaged by fire in 1947.',
  look='The study is a small, nearly square wooden building covered in slabs of chestnut with the bark still on, looking east over the river. In 1975 it was still lined with books much as Burroughs left it; its inside today was not checked. The house above it is of stone, three stories. Neither is shown to visitors.',
  hook='A writer\'s hut that still wears its bark.',
  accn='Private property, still partly in the Burroughs family, and not open to the public. A 2013 newspaper notice called a one-day tour of the grounds a rare opportunity and said that the heirs discourage visits, so do not go up the drive without an invitation. Slabsides, Burroughs\'s cabin about a mile west, has trails open to all and is the place to go instead.',
  links=[W('Riverby'),NR('68000035','John Burroughs Riverby Study'),['Marist archives: John Burroughs in Esopus','https://exhibits.archives.marist.edu/s/marist-heritage-project/page/Esopus-Community-John-Burroughs'],['Hudson Valley One: 2013 tour of Riverby','https://hudsonvalleyone.com/?p=7446']],
  conf=None, th=None, thn=None, brick='?',
  arch='John Burroughs', archw='National Register record: architect Burroughs, John'),

N('dewint-house-tappan','DeWint House (George Washington Masonic Historic Site)','Tappan','midh','house','standing',41.01994,-73.94612,'exact','open','drive','','1700',
  'Daniel DeClark, who had come from Holland in 1676, built this house in 1700, and it is called the oldest building left in Rockland County. George Washington used it as his headquarters four times between 1780 and 1783. During the second stay, in the fall of 1780, he signed the order here for the execution of the British spy Major John Andre, who was hanged nearby. The Freemasons of New York State bought it, run down, in 1932.',
  look='A low Dutch house, one and a half stories, under a steep shake roof with wide eaves. The front is brick, with the date 1700 worked into it in brick numerals more than a foot high; the other walls are rubble stone up to the top of the first story and brick above on the ends. Inside is a fireplace faced with Delft tiles. A carriage house on the grounds shows finds dug up at the site, and a replica of the kitchen was finished in 1996.',
  hook='The date 1700, written a foot high in the brickwork.',
  accn='Owned and run by the Grand Lodge of Free and Accepted Masons of the State of New York, 20 Livingston Avenue. The Hudson River Valley National Heritage Area lists it as free and says to call for hours; Wikipedia says the house and grounds are open daily. The house\'s own page was not read, so check before you go. Parking is listed at the site.',
  links=[W('DeWint House'),LF('66000568','DeWint House'),['Hudson River Valley National Heritage Area: DeWint House','https://www.hudsonrivervalley.com/sites/DeWint-House-/details'],['The Liberty Trail: DeWint House','https://thelibertytrail.org/ny/trail-sites/historic-sites/dewint-house/visit']],
  conf=None, th=None, thn=None, brick='?', hours='?',
  builder='Daniel DeClark', archw='National Historic Landmark form: built by Daniel DeClark in 1700'),

N('elephant-hotel-somers','Elephant Hotel','Somers','midh','hotel','standing',41.32834,-73.68579,'exact','open','drive','hotels','1820–1825',
  'Hachaliah Bailey of Somers bought an African elephant he called Old Bet, found that crowds came to look at her, and toured her round the Northeast until she was shot dead at Alfred, Maine, on July 24, 1816. He built this hotel between 1820 and 1825. On January 14, 1835 nearly all the menagerie owners of the Northeast met in it to form one company, the Zoological Institute; Somers calls itself the cradle of the American circus. A bank, the Farmers and Drovers, worked in the building until 1905, and the town bought it in 1927.',
  look='A three-story block of molded red brick, with marble in the basement walls, sills and lintels, a limestone porch and a railed platform on the roof. In front is the monument put up to Old Bet in 1827: a carved wooden elephant, replaced in the 1920s, on a granite shaft about fifteen feet tall. The top floor holds the Museum of the Early American Circus, with the first elephant\'s trunk.',
  hook='A brick hotel named for a showman\'s elephant, with her statue still out front.',
  accn='The Town of Somers uses it as its town hall, 335 Route 202. The Somers Historical Society runs the museum on the third floor; its hours are from its own page, which also opens it on Memorial Day and Veterans Day and by appointment. The elephant can be seen at any time.',
  links=[W('Elephant Hotel'),LF('05000462','Elephant Hotel'),['Somers Historical Society: about us','https://somershistoricalsoc.org/AboutUs.html'],['Somers Historical Society: the Elephant Hotel','https://www.somershistoricalsoc.org/elephanthotel.html']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='Museum (third floor): Thursday 2 to 4 p.m., and by appointment'),

N('ge-building-37-schenectady','General Electric Research Laboratory (Building 37 and the GE sign)','Schenectady','sch','industry','standing',42.80999,-73.95391,'exact','view','drive','','1900; Building 37, 1925–1926',
  'General Electric set up a laboratory in Schenectady in 1900 to do nothing but research, the first of its kind in American industry, and it was made a National Historic Landmark in 1975. The Landmark form counts three buildings, two of them inside the main plant; a photograph with it names those two as Building 5, then the oldest laboratory left, and Building 37. Most of the plant came down between the early 1980s and 2001, and a 2024 survey counted about thirty-three buildings still there.',
  look='Building 37, six stories, was built in 1925–1926 to face the new Erie Boulevard. On its roof is the neon General Electric sign and a round GE monogram 36 feet across, seen over much of the city. Whether Building 5 still stands was not checked.',
  hook='The laboratory under the giant GE sign.',
  accn='Inside a working plant, private and closed to visitors. Look from Erie Boulevard.',
  links=[W('General Electric Research Laboratory'),LF('75001227','General Electric Research Laboratory'),['Landmark photograph form: Buildings 5 and 37','https://npgallery.nps.gov/GetAsset/45d571e6-f020-4494-a610-077a5ae5961a'],['National Register form, GE Building 32, 2024 (describes Building 37)','https://parks.ny.gov/documents/shpo/national-register/GEBuilding32SchenectadySchenectadyCounty.pdf']],
  conf=None, th=None, thn=None, brick='?'),

N('geneseo-historic-district','Geneseo village (Geneseo Historic District)','Geneseo','wny','town','standing',42.79623,-77.81679,'site','public','walk','','1790; Main Street rebuilt after 1864',
  'William and James Wadsworth settled here in 1790 as land agents for their uncle, and their family shaped the village for the next two centuries. Fire leveled much of the business district in 1864 and it was rebuilt soon after. The village center became a National Historic Landmark in 1991, with 288 buildings that count toward it.',
  look='Rows of attached brick stores with Italianate fronts along Main Street, among them the Young Block (75–77) and the Clancey Block (70–74). At Main and Center Streets a bronze bear holds up a lamp in the middle of a round fountain of about 1888, designed by Richard Morris Hunt in memory of Emmeline Austin Wadsworth. The county courthouse of 1898 closes the north end of the street. The brick Wadsworth Library is on Center Street, and Temple Hill Cemetery, laid out in 1807, is on the east side. A Wadsworth estate lies at each end: the Homestead, begun in 1804, to the south and Hartford House, about 1835, to the north.',
  hook='A bronze bear in the middle of Main Street, between two estates of one family.',
  accn='Public streets, and Temple Hill is a cemetery to walk round by day. The Homestead and Hartford House were private estates in the Landmark form; look from the road. The county historical museum is in a cobblestone school on Center Street. Main Street has meters, 8 a.m. to 5 p.m. Monday to Friday and free at other times; the village also has a municipal lot (its parking sheet, undated).',
  links=[W('Geneseo Historic District'),LF('77000948','Geneseo Historic District'),['Association for the Preservation of Geneseo: Main Street','https://geneseoapog.org/main-street-overview'],['Village of Geneseo: parking (PDF)','https://www.geneseony.org/site/assets/files/1931/villageparking.pdf']],
  conf=None, th=None, thn=None, brick='?',
  arch='Claude Bragdon; C. N. Otis; Richard Morris Hunt', archw='National Historic Landmark form: Bragdon the courthouse, Otis the Wadsworth Library, Hunt the bear fountain'),

N('hartford-hall-valhalla','Hartford Hall (John A. Hartford House)','Valhalla','midh','mansion','standing',41.0686,-73.79064,'exact','view','drive','','1930–1932',
  'John A. Hartford, who with his brother turned the A&P grocery company into the first national chain of food stores, bought more than 300 acres here about 1930 and had this house finished by 1932. The brothers shunned publicity and he liked how far it was from the city. He died in 1951. Yale used the estate for forestry studies for a time, and in 1957 his foundation sold it to Westchester County for about a quarter of its value, to become the campus of Westchester Community College.',
  look='A Tudor Revival mansion of about thirty rooms on the hill above the campus, built of brown fieldstone with timbers set into it and five tall chimneys of red brick with corbeled tops. A 1977 survey found the oak and walnut paneling, plaster ceilings, fireplaces and hidden cabinets inside still in place. A stone and glass greenhouse, the only other estate building left, stands just northeast of it. The sources differ on the roof: Wikipedia says slate, the Landmark form red tile.',
  hook='The grocery king\'s stone mansion, now a college president\'s office.',
  accn='On the campus of Westchester Community College, 75 Grasslands Road, owned by the county. The house holds the president\'s office and other college rooms, not a museum; look from outside. Whether visitors may go in, and visitor parking rules, were not checked.',
  links=[W('John Hartford House'),NR('77000987','John A. Hartford House'),['National Register form, John A. Hartford House','https://npgallery.nps.gov/GetAsset/3b4744b2-6021-4c72-94a5-495ac6c52a6d']],
  conf='mixed', th=None, thn=None, brick='some', bcol='red',
  arch='Mann and MacNeille', archw='Wikipedia: designed by Mann and MacNeille, an architecture firm from New York City'),

N('holland-land-office-batavia','Holland Land Office','Batavia','wny','bank','standing',42.99917,-78.19083,'exact','view','drive','','1815',
  'Six Dutch banking houses bought most of western New York in the 1790s and sold it off to settlers through an agent, the surveyor Joseph Ellicott. This was the third and last of his offices in Batavia, built in 1815 of stone so that the land records would not burn. The company closed its books in the 1850s. A local society formed in 1894 to restore it as a museum, and members of President Cleveland\'s cabinet came to its dedication that year.',
  look='A limestone building of a story and a half, 47 feet by 36, on the bank of Tonawanda Creek. Four round stone columns carry a wooden pediment over the door, which has a fan-shaped light over it, and there is another high in each gable. The rear wings are of the 1940s and 1970. Inside, when open, are things from Ellicott\'s survey and an original of his 1804 map.',
  hook='The stone office where western New York was sold off by the lot.',
  accn='Owned by Genesee County, 131 West Main Street. The museum closed on November 2, 2026 while the county restores the building; work is due to run into spring 2027 and no reopening date had been set when its page was read in December 2026. Before that it opened Tuesday to Saturday from 10 a.m. to 4 p.m., $5 for adults. Look from the street and check its page for the reopening.',
  links=[W('Holland Land Office'),NR('66000521','Holland Land Office'),['National Register form, Holland Land Office','https://npgallery.nps.gov/GetAsset/d5d1450f-e3eb-489a-82b5-374351843103'],['Holland Land Office Museum','https://www.hollandlandoffice.com/']],
  conf=None, th=None, thn=None, brick='?',
  arch='Joseph Ellicott', archw='National Register record: architect Ellicott, Joseph'),

N('john-jay-homestead-katonah','John Jay Homestead (Bedford House)','Katonah','midh','house','standing',41.25149,-73.66010,'exact','public','walk','','1787–1801',
  'John Jay, first Chief Justice of the United States and governor of New York from 1795 to 1801, had this farmhouse built from 1787 to 1790 and made it larger in 1800–1801 for his retirement. He lived here until he died in 1829. The Jays kept it until 1959, when it went to Westchester County and then to the state, which took away some of the later changes and opened it as a historic site.',
  look='A two-and-a-half-story house with a gambrel roof, a long porch and a low wing at each side, at the head of its farm. The estate papers list a sheep barn, a carriage barn of 1800, a main barn of 1832, a stone barn and a cobbled yard. There are several gardens. Everything is seen from outside for now.',
  hook='The farm where the first Chief Justice went to retire.',
  accn='John Jay Homestead State Historic Site, 400 Jay Street (Route 22). The grounds are free. The house and all the outbuildings are closed for restoration, by the state\'s page as read in December 2026; the house has been shut since 2020. The Friends of John Jay Homestead run programs and list no reopening date.',
  links=[W('John Jay Homestead State Historic Site'),NR('72000918','John Jay Homestead'),['National Register form, John Jay Homestead','https://npgallery.nps.gov/GetAsset/47241cfb-df52-49c3-a3c6-d0824d2f4616'],['NYS Parks: John Jay Homestead','https://parks.ny.gov/visit/historic-sites/john-jay-homestead-state-historic-site'],['Friends of John Jay Homestead: explore','https://johnjayhomestead.org/explore/']],
  conf=None, th=[41.25061,-73.65926], thn='Main parking lot', brick='?', hours='Grounds: sunrise to sunset. House closed for restoration',
  builder='John Cooley and Moses Winian', archw='National Register form: house carpenter John Cooley, mason Moses Winian (1787)'),
]

PIN_NOTES={
 'jay-estate-boston-post-road-rye':'OpenStreetMap point for the Jay Heritage Center; on the aerial it falls on the Jay mansion, with the walled gardens beside it.',
 'riverby-study-west-park':'OpenStreetMap point for Riverby Lane, off Route 9W. The aerial shows several houses among trees and the study could not be told from them, so this is the vicinity only.',
 'dewint-house-tappan':'OpenStreetMap building "DeWint House"; the aerial shows the small house there in open grounds, with the carriage house to the south.',
 'elephant-hotel-somers':'OpenStreetMap building "Elephant Hotel"; the aerial shows it at the road junction. Wikipedia\'s point is about 35 m off.',
 'ge-building-37-schenectady':'OpenStreetMap building "Building 37"; the aerial shows a large flat-roofed block there. Wikipedia\'s point is on a lawn 200 m to the northeast.',
 'geneseo-historic-district':'The bear fountain in the crossing of Main and Center Streets, seen on the aerial. Wikipedia\'s point is a few steps away.',
 'hartford-hall-valhalla':'OpenStreetMap building "Hartford Hall"; the aerial shows the many-gabled house on its circular drive.',
 'holland-land-office-batavia':'OpenStreetMap museum point; on the building between West Main Street and the creek on the aerial.',
 'john-jay-homestead-katonah':'Coordinate from the list of National Historic Landmarks in New York; the aerial shows the house there at the head of the circular drive. Wikipedia\'s article point is in woods 180 m southeast.',
}
