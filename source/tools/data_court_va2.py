# Virginia courthouses the Atlas did not have, second part: Warren, Warwick and Wise counties, then those met through their own articles (Williamsburg,
# Portsmouth, Manchester, Petersburg, Leesburg and the village courthouses of the Piedmont). Read from the Virginia Department of Historic Resources'
# pages and nominations, the National Register records, Wikipedia, Courthouses.co and the pages of the museums that keep the buildings.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def DH(n): return ['Virginia Department of Historic Resources', 'https://www.dhr.virginia.gov/historic-registers/' + n + '/']
def PF(n): return ['National Register form', 'https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/' + n + '_Final_Nomination.pdf']
def PU(n): return ['National Register form', 'https://www.dhr.virginia.gov/wp-content/uploads/2018/04/' + n + '.pdf']
def CO(s): return ['Courthouses.co', 'https://courthouses.co/us-states/v-z/virginia/' + s + '/']
def ACC(a): return 'A working county courthouse at ' + a + '; the grounds are public. Visiting hours were not checked.'

BATCH={'key':'court_va2','label':'County courthouses, Virginia (part 2)','added':'2026-12-22 20:52'}

PLACES=[
N('warren-county-courthouse-front-royal','Warren County Courthouse','Front Royal','va','gov','standing',38.91759,-78.19319,'exact','view','drive','','1935–1936',
  'Voters had to be asked twice before they would borrow $50,000 for this courthouse. A judge\'s letter in the Warren Sentinel in July 1935 helped to carry it by about three to one. It was dedicated on August 7, 1936, the county\'s hundredth birthday. The courthouse of 1836 that it replaced had been a Confederate hospital in the Civil War.',
  look='Rough local fieldstone laid without rows, with white wooden trim and an arcade at the door, and a three-stage white cupola with clocks, an open belfry and a copper dome. The courtroom upstairs has stained oak and oak pews. A small brick clerk\'s office of about 1836 is at the corner of the lot.',
  hook='Field stones outside, a copper dome on top.',
  accn=ACC('1 East Main Street'),
  links=[W('Warren County Courthouse (Virginia)'), DH('112-0005'), PF('112-0005_Warren_County_Courthouse_2000'), CO('warren-county'), NR('00000028')],
  brick='no', arch='Alan J. Saville', builder='Peters Construction Company', archw='National Register form for the architect; Courthouses.co for the builder'),

N('warwick-county-courthouses-newport-news','Warwick County Courthouses','Newport News','va','gov','standing',37.13016,-76.54218,'exact','view','drive','','1810–1884',
  'These two courthouses outlived their county. Warwick County was folded into the city of Newport News in 1958. The small one was built in 1810, and Union soldiers looted its records in April 1862, when an army balloon was moored here too. The big one replaced it in 1884, just as the railroad reached Newport News.',
  look='The 1810 courthouse is one story of red brick with a slate roof, end chimneys and a later porch of four Doric columns: look under its cornice for the pegs. A stone plaque gives the date and the masons\' names. The 1884 courthouse beside it is two stories of red brick with a square wooden bell cupola. Its courtroom upstairs was still largely whole in 1988.',
  hook='Two courthouses for a county that no longer exists.',
  accn='At 14421 Old Courthouse Way, in the Denbigh part of the city. They were divided into offices when last described; seen from the street. Whether visitors can go in was not checked.',
  links=[W('Warwick County Courthouses'), DH('121-0001'), PF('121-0001_Warwick_County_Courthouses_1988'), CO('newport-news'), NR('88002186')],
  brick='yes', bcol='red', arch='George Moser', builder='Thomas R. Dunn; T. Sandy; R. Ratcliff', archw='Courthouses.co for the architect of 1884; National Register form for the builders of 1810',
  lego='yes', trig='yes', legow='National Register form, on the porch of the 1810 courthouse: "detailed with a pair of pilasters, triglyphs, and square modillions of guttae under the cornice"'),

N('wise-county-courthouse-wise','Wise County Courthouse','Wise','va','gov','standing',36.97700,-82.57938,'exact','view','drive','','1895–1896',
  'Coal and railroad money paid for this. Union troops burned the county\'s log courthouse in 1864, and a brick one of 1876 was soon too small. Frank P. Milburn designed the third and local men, Gilliam and Flanary, built it. Other towns tried several times to take the county seat, until a road-building bond in 1911 made Wise easy to reach.',
  look='Buff brick on rough limestone, with two towers that do not match: a clock tower on the east and a taller, open bell tower on the west. The date 1896 is cut in the stone porch. The hall inside has an open cast-iron stair and a pressed tin ceiling. The plainer wing on the west is of 1920.',
  hook='Two towers, one for the clock and one for the bell.',
  accn=ACC('206 East Main Street'),
  links=[W('Wise County Courthouse (Virginia)'), DH('329-0001'), PF('329-0001_Wise_County_Courthouse_1981'), CO('wise-county'), NR('81000649')],
  brick='no', bcol='buff', arch='Frank P. Milburn', builder='Gilliam & Flanary', archw='National Register form',
  stone='1896', stonew='National Register form: the date is carved in the frieze of the limestone portico'),

N('courthouse-of-1770-williamsburg-va','Courthouse of 1770, Colonial Williamsburg','Williamsburg','va','gov','standing',37.27149,-76.70023,'exact','open','drive','','1770–1771',
  'Benjamin Waller read the Declaration of Independence aloud from here on July 25, 1776, when the text arrived from Philadelphia. Two courts shared the building, one for the city and one for James City County. It also held trials of enslaved people, who had no jury and were judged by slave owners. After the Battle of Williamsburg it was a Confederate hospital.',
  look='A real building of the time, not one of the town\'s reconstructions. Red brick with tall arched windows and white shutters, a porch that juts out over the door, and an eight-sided cupola with a dome and spire between two chimneys. The courtroom and three small rooms inside are set out as they were in the 1770s.',
  hook='The Declaration was read here in July 1776.',
  accn='A Colonial Williamsburg site on Market Square, Duke of Gloucester Street; an admission ticket is needed inside. The page read gives no hours, so look at the day\'s calendar.',
  links=[W('Courthouse (Colonial Williamsburg)'), ['Colonial Williamsburg','https://colonialwilliamsburg.org/locations/courthouse'], ['Google Arts & Culture, by Colonial Williamsburg','https://artsandculture.google.com/incognito/story/pAXRFoT6Xz644w']],
  brick='yes', bcol='red', hours='?'),

N('old-norfolk-county-courthouse-portsmouth-va','Portsmouth Courthouse (old Norfolk County Courthouse)','Portsmouth','va','gov','standing',36.83563,-76.30137,'exact','open','drive','','1846',
  'Norfolk County kept its court in the city of Portsmouth until 1960, when the county was about to become the city of Chesapeake and moved out. William B. Singleton, a Portsmouth man, designed the courthouse and Willoughby G. Butler built it. The front door was moved around 1867 from Court Street to High Street, where the big porch is. It is an art and cultural center now.',
  look='A Greek temple front on High Street, four Doric columns raised on arches, and flat pilasters round the other sides. The cupola is a copy of the lost one. The brick was painted gray in 1970; another source calls it red.',
  hook='A courthouse that is now an art center.',
  accn='Portsmouth Art & Cultural Center, 400 High Street. In 2021 it was free and open Wednesday to Sunday; a later notice had it closed until November 2025. Call before you go.',
  links=[W('Portsmouth Courthouse'), DH('124-0006'), PF('124-0006_Norfolk_County_Courthouse_1970'), CO('portsmouth'), NR('70000876')],
  conf='mixed', brick='?', hours='?', arch='William B. Singleton', builder='Willoughby G. Butler', archw='National Register form',
  trig='no', legow='National Register form: a Doric cornice described as "without triglyphs"'),

N('manchester-courthouse-richmond','Manchester Courthouse','Richmond','va','gov','standing',37.52182,-77.44185,'exact','view','drive','','1871',
  'Manchester was a city of its own across the river until Richmond took it in, and this is the only public building left from those days. It was built as the Chesterfield County courthouse, in the few years when the county seat was here, and the Masons laid the cornerstone on March 31, 1871. When the cities joined in 1910 the agreement said that a courthouse must be kept south of the river, and it still is.',
  look='One story of red brick with a small temple front on Hull Street: four Doric columns, a pediment and curly brackets over the windows. Look up for the grooved blocks and pegs. The west side copies the old front and is of 1923; there are more additions of 1940 and 1969.',
  hook='The last public building of a city that Richmond swallowed.',
  accn='A working city courthouse at 920 Hull Street; seen from the street. Visiting hours were not checked.',
  links=[DH('127-5010'), PF('127-5010_Manchester_Courthouse_1998'), CO('richmond'), NR('98000450')],
  brick='yes', bcol='red', arch='Albert L. West', builder='V. J. Cutter', archw='National Register form, which spells the builder Clutter; the form for the Manchester historic district has Cutter',
  lego='yes', trig='yes', legow='National Register form, on the 1871 front: "decorative elements such as triglyphs and accompanying guttae"'),

N('buckingham-county-courthouse-buckingham','Buckingham County Courthouse','Buckingham','va','gov','standing',37.55078,-78.55657,'exact','view','drive','','1873',
  'Thomas Jefferson drew the courthouse that stood here first, after one of the county\'s building committee wrote and asked him for a plan. It was the first in Virginia to look like a temple with a porch. An arsonist burned it on February 25, 1869, and every court record with it. The county put up this one on the same spot in 1873, about the same size and much the same in style.',
  look='Two stories of red brick with green shutters and a porch of four white Doric columns. The village around it still looks much as it did in the 1800s, with an old tavern, an inn and a Presbyterian church of about 1830. Interior not checked.',
  hook='Built in the likeness of a burned Jefferson courthouse.',
  accn=ACC('13061 West James Anderson Highway (U.S. 60)'),
  links=[W('Buckingham Courthouse Historic District'), DH('014-0111'), PU('014-0111_Buckingham_Court_House_HD_1969_Final_Nomination-1'), CO('buckingham-county'), NR('69000225')],
  brick='yes', bcol='red'),

N('goochland-county-courthouse-goochland','Goochland County Courthouse','Goochland','va','gov','standing',37.68255,-77.88403,'exact','view','drive','','1826',
  'The brick wall round the green was there to keep cattle off it. Dabney Cosby, who built the courthouse with Valentine Parrish in 1826, had laid brick for Thomas Jefferson at the University of Virginia, and the building shows it.',
  look='A two-story red brick temple with four white Tuscan columns and dark green shutters, the back wall rounded into an apse. The gallery inside, on its own columns, is original. A stone jail and a small brick clerk\'s office share the green. Sources date the jail 1833 or 1848.',
  hook='By one of Jefferson\'s own brick masons.',
  accn=ACC('2938 River Road West'),
  links=[W('Goochland County Court Square'), DH('037-0136'), PU('037-0136_Goochland_County_Court_Square_1970_Final_Nomination'), CO('goochland-county'), NR('70000797')],
  brick='yes', bcol='red', arch='Dabney Cosby', builder='Dabney Cosby; Valentine Parrish', archw='National Register form'),

N('lunenburg-county-courthouse-lunenburg','Lunenburg County Courthouse','Lunenburg','va','gov','standing',36.96164,-78.26608,'exact','view','drive','','1824–1827',
  'The county told its builders to copy the courthouse in Charlotte County, which Thomas Jefferson had designed. William A. Howard and Dabney Cosby finished it in 1827. Around 1850 the tall courtroom was cut into two floors, and a double flight of stairs was put up under the porch to reach the new upper one.',
  look='A big red brick temple at a crossroads with farmland all round it. Four white Roman Doric columns carry the porch, with a band of grooved blocks above. The back was lengthened in 1939. A large frame house to the east was once the inn.',
  hook='A Jefferson copy at a country crossroads.',
  accn=ACC('11435 Courthouse Road'),
  links=[W('Lunenburg Courthouse Historic District'), DH('055-0105'), PF('055-0105_Lunenburg_Court_House_HD_1972'), CO('lunenburg-county'), NR('72001509')],
  brick='yes', bcol='red', builder='William A. Howard; Dabney Cosby', archw='Virginia Department of Historic Resources; the National Register form says no builder is recorded',
  trig='yes', legow='National Register form: "Roman Revival-style Lunenburg County Courthouse with a triglyph frieze"'),

N('brentsville-courthouse-and-jail-brentsville','Brentsville Courthouse and Jail','Brentsville','va','gov','standing',38.68970,-77.49997,'exact','open','drive','','1820–1822',
  'Union soldiers pulled bricks out of this courthouse in October 1863, starting at the chimneys and working down. They left the county\'s records all over the floor, and most were lost. It was mended and used until the county seat went to Manassas in 1893, then was a teachers\' college, a grade school and a community hall. Agnes, an enslaved woman, was hanged here in 1850 for killing the man who owned her.',
  look='A plain two-story brick courthouse on red sandstone, with a fan window in a brick arch over the door and a small eight-sided cupola. A plaque in the gable names William Claytor and the year 1822. The jail, 30 yards away, has walls two feet thick and six cells, and is a museum.',
  hook='Soldiers carried off its bricks from the chimneys down.',
  accn='Brentsville Courthouse Historic Centre, a Prince William County museum, 12229 Bristow Road. Tours were $5, free under age six. The grounds are open dawn to dusk.',
  links=[W('Brentsville Courthouse and Jail'), ['Prince William County','https://pwcva.gov/department/historic-preservation/brentsville-courthouse-historic-centre'], DH('076-0021'), PU('076-0021_Brentsville_CHJail_1989_Final_Nomination-1'), NR('89001060')],
  brick='?', hours='Fri to Mon 10 am to 4 pm; guided tours 11 am and 2 pm', arch='William Claytor', builder='William Claytor; James Driscoe Masson', archw='National Register form: Claytor for the courthouse, Masson for the jail'),

N('petersburg-courthouse-petersburg-va','Petersburg Courthouse','Petersburg','va','gov','standing',37.23099,-77.40383,'exact','view','drive','','1838–1840',
  'Through the long siege of 1864 and 1865 the Union gunners used this tower to aim by, so they never shelled it, and soldiers on both sides told the time from its clock. Calvin Pollard of New York designed it, with Daniel Lyon and Beverley Drinhard as the builders. It is still called the Hustings Courthouse, after the old city court.',
  look='Yellow-colored brick on granite, with a high porch of six white columns whose tops are copied from the Tower of the Winds in Athens. Above is a double-decked tower with four clock faces and a figure of Justice. The courtroom has a domed ceiling. It was restored in 2018.',
  hook='Both armies set their watches by it.',
  accn='The old city courthouse at 1 Courthouse Avenue; seen from the street. Visiting hours were not checked.',
  links=[W('Petersburg Courthouse'), DH('123-0045'), PF('123-0045_Petersburg_Courthouse_1973'), CO('petersburg'), NR('73002218')],
  brick='no', arch='Calvin Pollard', builder='Daniel Lyon; Beverley Drinhard', archw='National Register form for the architect; Courthouses.co for the builders'),

N('tazewell-county-courthouse-tazewell-va','Tazewell County Courthouse','Tazewell','va','gov','standing',37.11561,-81.52058,'exact','view','drive','','1874–1875',
  'The first courthouse here was built of buckeye logs for ten dollars. This is the fourth. W. G. Bottimore designed it in the 1870s with a mansard roof, and in 1913 or 1914 Andrew J. Bryan gave it a new classical front. A jail of about 1832 also survives in the town.',
  look='Buff-colored brick with four white Doric columns on the front and the old mansard roof still above them. A court addition of 2000 to 2002 is joined on. Interior not checked.',
  hook='From a ten-dollar log courthouse to this.',
  accn=ACC('101 East Main Street'),
  links=[W('Tazewell Historic District'), DH('158-0005'), CO('tazewell-county'), NR('02000519')],
  brick='no', bcol='buff', arch='W. G. Bottimore; Andrew J. Bryan', builder='H. L. Branson; W. W. Peery; Falls City Construction Company', archw='Courthouses.co; the National Register record also names Bryan'),

N('powhatan-county-courthouse-powhatan-va','Powhatan County Courthouse','Powhatan','va','gov','standing',37.54178,-77.91845,'exact','view','drive','','1848–1849',
  'The county got a design by a leading New York architect for $30. Philip St. George Cocke, who sat on the courthouse committee, already knew Alexander Jackson Davis, who had designed his house, and wrote to him for it. K. Lewis Johnson of Hanover County was the builder.',
  look='A small temple covered in cream-colored stucco: two fluted Doric columns stand between the side walls of the porch. On the same green are a brick clerk\'s office of the late 1700s, a brick jail of the early 1800s and, to the west, a big tavern with two stories of porches.',
  hook='A famous architect\'s design, bought for $30.',
  accn=ACC('3880 Old Buckingham Road'),
  links=[W('Powhatan Courthouse Historic District'), DH('072-0079'), PF('072-0079_Powhatan_Court_House_Historic_District_1970'), CO('powhatan-county'), NR('70000821')],
  brick='no', arch='Alexander Jackson Davis', builder='K. Lewis Johnson', archw='Virginia Department of Historic Resources',
  trig='no', legow='National Register form: "crowned by a full Doric entablature but with no triglyphs"'),

N('spotsylvania-county-courthouse-spotsylvania','Spotsylvania County Courthouse','Spotsylvania','va','gov','standing',38.20125,-77.58851,'exact','view','drive','','1840–1901',
  'After the battle of May 1864 the county clerk wrote that the walls had holes a horse could pass through. The courthouse had been finished in 1840 by Malcolm F. Crawford, one of Jefferson\'s builders at the University of Virginia. It was patched, and in 1900 and 1901 a Washington company refaced it in yellow "fireproof" brick for $6,700.',
  look='A buff brick building behind four white columns, which are the ones of 1840 and stood here through the battle. The old jail nearby, built about 1781, was taken down and moved here brick by brick in 1839; it is covered in stucco.',
  hook='The columns stood through the battle of 1864.',
  accn=ACC('9111 Courthouse Road'),
  links=[W('Spotsylvania Court House Historic District'), DH('088-0142'), PF('088-0142_Spotsylvania_Court_House_Historic_District_1983'), CO('spotsylvania-county'), NR('83003317')],
  brick='no', bcol='buff', builder='Malcolm F. Crawford; William Phillips; B. F. Smith Fireproof Construction Company', archw='National Register form; Courthouses.co for Phillips'),

N('old-courthouse-buena-vista-va','Old Courthouse (Buena Vista Company building)','Buena Vista','va','civic','standing',37.73461,-79.35396,'exact','open','drive','','1890',
  'A land company put this up in 1890 as its head office, to sell lots in a town that had hardly begun. The boom was over within two years, and the city bought the building and made it the courthouse and city hall. When the offices moved out around 1970 it was nearly pulled down; people of the town saved it for the public library. One floor once had the telephone exchange, and the top was the Odd Fellows lodge.',
  look='Brick, two and a half stories, under a mansard roof that still has its patterned slates, with a tower in the middle and dormers on either side. The iron cresting along the top is gone. Inside is a central stair made from factory parts.',
  hook='A land-boom office that became the courthouse.',
  accn='Buena Vista\'s public library, 2110 Magnolia Avenue. It moved out for repairs for a while and only part of it had come back when last reported, so ask before you go.',
  links=[W('Old Courthouse (Buena Vista, Virginia)'), DH('103-0003'), PF('103-0003_Old_Courthouse_1979'), ['Historical Marker Database','https://www.hmdb.org/m.asp?m=151269'], ['The News-Gazette, on the library','https://thenews-gazette.com/article/1272,bv-library-s-back-partly'], NR('79003297')],
  conf='mixed', brick='?', hours='?'),

N('loudoun-county-courthouse-leesburg-va','Loudoun County Courthouse','Leesburg','va','gov','standing',39.11563,-77.56380,'exact','view','drive','','1894–1895',
  'In 1933 a black chauffeur, George Crawford, was tried here for the murder of two white women, and an all-black team of lawyers defended him, the first in any Southern court. Charles Hamilton Houston led them. Crawford was found guilty but was spared the death sentence that everyone expected. The courthouse was made a National Historic Landmark for that in 2024 and carries Houston\'s name.',
  look='Red brick with a porch of four white columns and a wooden clock tower with a small copper dome; the first cupola blew off in a storm in 1950. The courtroom has galleries at the back. The iron fence dates from before and during the Civil War, and bits of columns from the courthouse of 1811 are on the lawn.',
  hook='Where Charles Hamilton Houston argued in 1933.',
  accn='A working courthouse at 18 East Market Street, part of a larger court complex; the grounds are public. Visiting hours were not checked.',
  links=[W('Loudoun County Courthouse'), CO('loudon-county'), NR('100011372')],
  brick='yes', bcol='red', arch='William C. West; Albert D. Lueders', builder='Norris Brothers', archw='Wikipedia, from the National Historic Landmark nomination'),
]

PIN_NOTES={
 'warren-county-courthouse-front-royal':'On the courthouse, checked on the satellite picture.',
 'warwick-county-courthouses-newport-news':'On the courthouse of 1810; that of 1884 is about 50 m to the south.',
 'wise-county-courthouse-wise':'On the part of 1896 with the two towers; the plainer wing is just west.',
 'courthouse-of-1770-williamsburg-va':'On the courthouse, checked on the satellite picture.',
 'old-norfolk-county-courthouse-portsmouth-va':'On the courthouse, checked on the satellite picture.',
 'manchester-courthouse-richmond':'On the courthouse, checked on the satellite picture.',
 'buckingham-county-courthouse-buckingham':'On the temple-shaped block nearest the road; the wings behind are later.',
 'goochland-county-courthouse-goochland':'On the courthouse, checked on the satellite picture.',
 'lunenburg-county-courthouse-lunenburg':'On the courthouse, checked on the satellite picture.',
 'brentsville-courthouse-and-jail-brentsville':'On the courthouse, the building with the cupola; the jail is the next building.',
 'petersburg-courthouse-petersburg-va':'On the courthouse, checked on the satellite picture.',
 'tazewell-county-courthouse-tazewell-va':'On the building with the mansard roof and portico, set back behind a lawn; checked on the satellite picture.',
 'powhatan-county-courthouse-powhatan-va':'On the small temple at the west of the group; the larger roofs behind it are newer.',
 'spotsylvania-county-courthouse-spotsylvania':'On the small gabled building on its lawn at the corner, which OpenStreetMap names the Old Spotsylvania Courthouse (9103 Courthouse Road). Moved there on December 27, 2026: the pin had been about 120 m north-east, on the roof of the modern court buildings.',
 'old-courthouse-buena-vista-va':'On the courthouse, checked on the satellite picture.',
 'loudoun-county-courthouse-leesburg-va':'On the building with the clock tower in the middle of the green.',
}
