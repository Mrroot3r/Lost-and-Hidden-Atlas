# The oldest buildings of North Carolina that still stand, taken from Wikipedia's list and checked one by one.
# Read from Wikipedia, the state's copies of the National Register nominations, the State Historic Preservation Office's survey
# points, North Carolina Historic Sites, NCpedia, America 250 NC, SAH Archipedia, the Charlotte-Mecklenburg landmarks page, WWAY,
# the Historical Marker Database, John Allcott's "Colonial Homes in North Carolina", and the museums' own pages.
from data_b import N
from data_ma import W

def NF(t, f): return ['National Register nomination: ' + t, 'https://files.nc.gov/ncdcr/nr/' + f + '.pdf']
OLD=W('List of the oldest buildings in North Carolina')
WWAY=['WWAY: Wilmington\'s surviving buildings from the 1700s','https://www.wwaytv3.com/?p=1766612']
ALLC=['John Allcott, Colonial Homes in North Carolina','https://gutenberg.org/cache/epub/52239/pg52239-images.html']

BATCH={'key':'lpold_nca','label':'Oldest buildings, North Carolina','added':'2026-12-23 04:33'}

PLACES=[
# ---- the Albemarle ----
N('lane-house-edenton','Lane House','Edenton','nc','house','standing',36.05884,-76.60397,'exact','view','drive','','1718–19',
  'Everyone took it for a 19th-century mill village house until electricians opened the walls in 2012 and somebody rang the state to report "medieval" framing. Tree rings showed that the timbers had been cut in 1718, and the state\'s preservation office now calls it the "Newest Oldest House", older than any other tree-ring dated house in North Carolina. The earliest part went up in 1718 or 1719 and may have been moved here from close by.',
  look='A house of one and a half stories on East Queen Street. Nothing outside gives away its age: the old hand-hewn frame is inside. A state history page says the inside was left open as a "study" building so that the carpentry can be examined.',
  hook='An electrical job uncovered the oldest dated house in North Carolina.',
  accn='Private, 304 East Queen Street; look from the sidewalk. The state\'s page says the owner has given it to the Penelope Barker Foundation, a nonprofit. No page read says it is open to visitors.',
  links=[W('Lane House (Edenton, North Carolina)'),['America 250 NC: the newest oldest house','https://www.america250.nc.gov/blog/2026/05/14/250-worth-knowing-newest-oldest-house'],OLD],brick='?'),

N('st-pauls-church-edenton','St. Paul\'s Church','Edenton','nc','worship','standing',36.06146,-76.60871,'exact','open','drive','','begun 1736, in use 1760',
  'This parish took a generation to put a roof and a floor on its church. Work began in 1736, the roof was on in 1748, and the vestry minutes have it ready for use on April 10, 1760. By the 1790s it was falling apart, and the English architect William Nichols restored it and gave it a spire in 1806 to 1809. On June 1, 1949, fire took the roof, the galleries and the spire; the brick walls stood, and the church was rebuilt inside them.',
  look='Brick walls in Flemish bond, except the rounded east end, which is laid all in headers; a square tower half sunk into the west front, with an eight-sided spire. Inside are a barrel-vaulted nave and side galleries copied after the fire. The churchyard has the tombs of the governors Charles Eden, Thomas Pollock and Gabriel Johnston; the oldest marked grave is of 1753.',
  hook='Walls of 1736 that outlived the fire of 1949.',
  accn='An active Episcopal parish at 100 West Church Street, at Broad Street. The Wikipedia article gives two services on Sunday mornings; the parish\'s own times were not read, so check before you go.',
  links=[W("St. Paul's Church, Edenton"),NF('St. Paul\'s Episcopal Church and Churchyard','CO0008'),OLD],brick='yes',hours='?',
  arch='William Nichols',archw='The National Register nomination says the committee hired "William Nichols, a young English architect then living in New Bern" for the restoration of 1806 to 1809; no architect is named for the walls of 1736'),

N('myers-white-house-hertford','Myers-White House (Sycamore Grove)','Hertford','nc','house','standing',36.12013,-76.44949,'exact','ask','drive','','c. 1730',
  'Wooden in front and brick at both ends, under a double-sloped gambrel roof: the National Register nomination knew of only one other house in the state built this way. It says Thomas Long or his son put it up before 1730 on land bought in 1694. The state\'s survey is more careful and says the middle of the 1700s. One family has had it since 1897.',
  look='One and a half stories, with weatherboards on the long sides and brick gable walls, each carrying a massive outside chimney laid in English bond. A rear wing was added in the 1940s and rebuilt in 2008. Interior not checked.',
  hook='A wooden house with brick ends and a gambrel roof.',
  accn='Private and lived in, in open fields at the end of a private lane in the Bethel township, south of Hertford. No public road was found close enough for a good look: do not drive up the lane without asking.',
  links=[W('Myers-White House'),NF('Myers-White House','PQ0004'),OLD],conf='mixed',brick='some',
  builder='Thomas Long or his son',archw='The National Register nomination: "built before 1730 by Thomas Long or his son on land purchased in 1694"'),

N('old-brick-house-elizabeth-city','Old Brick House','Elizabeth City','nc','house','standing',36.33448,-76.21966,'exact','ask','drive','','c. 1750',
  'The pirate Blackbeard is supposed to have built this house on the Pasquotank River, though he had been dead for about thirty years when the first brick was laid. The National Register nomination gives it instead to Robert Murden, an early settler, about the middle of the 1700s. Its finest rooms are no longer in it: the carved parlor woodwork was sold and went to a private home in Wilmington, Delaware.',
  look='Despite the name, only the gable ends and the raised basement are brick, laid in Flemish bond with glazed headers; the front and back are beaded weatherboards. The basement has a big fireplace with a Dutch oven. It stands in a clearing among cypress trees at the edge of the river. Interior not checked.',
  hook='Blackbeard\'s house, built thirty years after he died.',
  accn='Private, 182 Brick House Lane, in a riverside clearing north of the city, behind trees and about 250 yards past the end of the public road. Do not go in without asking. The clearing opens on the Pasquotank River, so it may show from a boat.',
  links=[W('Old Brick House'),NF('Old Brick House','PK0002'),ALLC,OLD],brick='some'),

N('milford-camden-nc','Milford (Relfe-Grice-Sawyer House)','Camden','nc','house','standing',36.35799,-76.21745,'exact','ask','drive','','1746',
  'Somebody carved 1746 into a brick on the inside of the north chimney, and Wikipedia says that a tree-ring test in the 1990s bore the date out. Its list of the state\'s old buildings calls this the oldest two-story brick house in North Carolina. The bricks along the slope of the south gable are "tumbled", set at an angle to the wall in a way the architect Thomas Waterman had found in only one other house, in Accomack County, Virginia.',
  look='Two stories of brick in Flemish bond with glazed headers, a gable roof and a chimney inside each end. The north end is hidden under stucco, and the front door has changed sides, from west to east. Under the eaves is a deep curved plaster cornice that Waterman thought unique south of Maryland. The trim inside is of the 20th century, says the nomination.',
  hook='The date is carved on a brick inside the chimney.',
  accn='Private and lived in, on a grassy site under old trees, about 170 yards back from Shipyard Road behind a belt of pines. Do not go up the drive without asking. No parking was found.',
  links=[W('Milford (Camden, North Carolina)'),NF('Milford','CM0002'),OLD],brick='yes',
  builder='John Ivey',archw='The National Register nomination says the house "was built by John Ivey", from the dated bricks and his will of 1771'),

N('duke-lawrence-house-rich-square','Duke-Lawrence House','Rich Square','nc','house','standing',36.26782,-77.25217,'exact','ask','drive','','c. 1747, enlarged 1787–1796',
  'Seen from the east this is a full two-story house, and from the west only a single story, because the floors inside are split and the roof slides down over the back. John Duke built the wooden wing soon after 1747, says the National Register nomination, which doubts an older tradition of 1716; the brick front was added between 1787 and 1796. In the 1930s all its woodwork was taken out and put into a house called Willow Oaks in Richmond, Virginia.',
  look='A T-shaped house: a brick block in Flemish bond, and behind it a wing of beaded weatherboards with a brick end that holds the chimney. In 1980 it was being repaired after years of neglect; its state now and its interior were not checked.',
  hook='Two stories in front, one behind.',
  accn='Private, in a grove at the end of a lane about 750 feet south of NC 305 and 561, east of Rich Square. It stands among trees, and nothing read says that it shows from the highway. Do not go up the lane without asking.',
  links=[W('Duke-Lawrence House'),NF('Duke-Lawrence House','NP0005'),OLD],brick='yes'),

N('owens-house-halifax-nc','The Owens House','Halifax','nc','house','standing',36.33076,-77.59061,'exact','open','drive','','c. 1760',
  'A merchant named George Owens gave this small gambrel-roofed house its name, but it is a newcomer to its lot: the marker outside says it was built somewhere else about 1760 and moved here by 1880. People lived in it until 1957, when a local restoration society bought it, and the state has had it since 1969.',
  look='A wooden house of the 1700s under a double-sloped roof, restored to the look of that century, on the north side of St. David Street. The visitor center is a short walk away.',
  hook='The oldest house at Historic Halifax came from somewhere else.',
  accn='Part of Historic Halifax State Historic Site, 25 St. David Street, free. The hours are those of the site, from its own page; guided tours go into several furnished buildings, and the page does not say whether this is one of them.',
  links=[['Historic marker: The Owens House','https://www.hmdb.org/m.asp?m=60698'],['NC Historic Sites: Historic Halifax','https://historicsites.nc.gov/all-sites/historic-halifax'],OLD],brick='?',hours='Tuesday to Saturday 9 a.m. to 5 p.m.; closed on state holidays'),

# ---- the coast ----
N('palmer-marsh-house-bath','Palmer-Marsh House','Bath','nc','house','standing',35.47693,-76.8137,'exact','open','drive','','c. 1744–1751',
  'The chimney is the thing to see: two stacks at the east end, together 16 feet wide and 4 feet deep, joined by a brick wall two stories high with little windows in it, because there are closets between them. Michael Coutanche, a merchant from the island of Jersey, built the house; Wikipedia\'s article says 1751, the state\'s survey 1750 and John Allcott\'s book on colonial homes 1744. The colony\'s legislature is said to have met in the big west room.',
  look='A clapboarded wooden house seven windows wide, with its gable end to the street and a separate door there that once led to the large front room. Wide pine floors and bare framing timbers remain inside. It is a National Historic Landmark, restored in 1960 to 1962.',
  hook='A colonial chimney with windows and closets in it.',
  accn='Part of Historic Bath State Historic Site, on the east side of South Main Street; start at the visitor center, 100 South Harding Street. The site is free and there is a fee for house tours ($5 for adults). The hours are from the site\'s own page, which does not name this house: call ahead to be sure it is on the tour.',
  links=[W('Palmer-Marsh House'),['NC Historic Sites: Historic Bath','https://historicsites.nc.gov/all-sites/historic-bath'],ALLC,OLD],conf='mixed',brick='some',hours='Tuesday to Saturday 9 a.m. to 5 p.m.; closed on state holidays'),

N('patrick-gordon-house-new-bern','Patrick Gordon House (York-Gordon House)','New Bern','nc','house','standing',35.10598,-77.04193,'exact','view','drive','','1771',
  'A letter settles the date of this one: in 1771 Patrick Gordon wrote that he was "busy in building a house". It was once thought older and called after Susan York, who had a house on the lot before the great storm of 1769. The National Register nomination counts it as one of only two gambrel-roofed houses in the New Bern area from before the Revolution.',
  look='A wooden house of one and a half stories under a double-sloped roof, five openings wide, on a high brick foundation over ballast stone. Brick fills the walls behind the siding. The porch across the front was added in 1786. Interior not checked.',
  hook='Dated by its builder\'s own complaint that he was busy building it.',
  accn='Private, 213 Hancock Street. Look from the sidewalk.',
  links=[W('York-Gordon House'),NF('York-Gordon House','CV0041'),OLD],brick='some'),

N('hammock-house-beaufort-nc','Hammock House','Beaufort','nc','house','standing',34.71364,-76.65525,'exact','view','drive','','c. 1800',
  'Town tradition makes this Blackbeard\'s lodging and the oldest house in Beaufort, built about 1700 and marked as the "White House" on early sea charts. A local historian has taken that apart: in October 1800 Samuel Leffers, who owned the land from 1795 to 1811, wrote that "my new house is calculated to my fancy and pleasantly situated", and the architectural historians she asked put the building in the late 1700s or early 1800s. Union troops used it in the Civil War.',
  look='A house with a deep porch that John Allcott\'s book on colonial homes traces to the West Indies, among later houses on a lane at the east end of the old town, with tall trees round it. Interior not checked.',
  hook='Blackbeard\'s house, or a new house of 1800?',
  accn='Private, on Hammock Lane. Look from the lane; no parking was found.',
  links=[W('Hammock House (Beaufort, North Carolina)'),['Beaufort history notes: Hammock House was built in 1800','https://beaufortartist.blogspot.com/2015/07/hammock-house-was-built-in-1800.html'],ALLC,OLD],conf='mixed',brick='?'),

N('sloop-point-plantation-hampstead','Sloop Point Plantation','Hampstead','nc','house','standing',34.41567,-77.59893,'exact','ask','drive','','c. 1729',
  'Until a house in Edenton was tested in 2012, this was held to be the oldest house in North Carolina. John Baptista Ashe had it built on his land beside the sound: the National Register nomination says between 1726 and 1731, NCpedia about 1726, and Wikipedia gives a tree-ring date of 1729. One long roof covers both the rooms and a deep porch in the West Indian manner, made for the heat.',
  look='A small wooden house between two large outside brick chimneys, on a basement of stuccoed stone, with very heavy square posts along the porch. Two doors side by side open onto the porch. One chimney has an arch at its foot over a way into the basement. It was restored in 1989. Interior not checked.',
  hook='Held the title of oldest house in the state until 2012.',
  accn='Private, off Sloop Point Road near the Intracoastal Waterway, among trees and later houses about 90 yards from the nearest street. Nothing read says that it can be seen from there or visited; do not go in without asking.',
  links=[W('Sloop Point'),NF('Sloop Point','PD0005'),['NCpedia: Sloop Point Plantation','https://ncpedia.org/sloop-point-plantation'],ALLC,OLD],conf='mixed',brick='some'),

N('mitchell-anderson-house-wilmington','Mitchell-Anderson House (Smith-Anderson House)','Wilmington','nc','house','standing',34.23271,-77.94822,'exact','view','drive','','c. 1738–1740',
  'At the corner of Orange and South Front streets since 1738, says the local television station WWAY, which calls it the oldest surviving building in Wilmington. Wikipedia\'s list says about 1740. The station counts only six buildings of the 1700s left in the city.',
  look='A town house on the corner, close to the river, in the Wilmington historic district. Interior not checked.',
  hook='The corner of Orange and Front since 1738.',
  accn='102 Orange Street, at South Front Street; not a museum. Look from the sidewalk. The state\'s survey lists it as the Smith-Anderson House.',
  links=[WWAY,OLD],conf='mixed',brick='?'),

N('dubois-boatwright-house-wilmington','DuBois-Boatwright House','Wilmington','nc','house','standing',34.23478,-77.94621,'exact','view','drive','','c. 1760–1765',
  'Second oldest in Wilmington, says the television station WWAY, which dates it to 1760; Wikipedia\'s list has 1765. It stands a few steps down South Third Street from the Burgwin-Wright House, so two of the city\'s six buildings of the 1700s can be seen from one spot.',
  look='An 18th-century house on South Third Street, seen from the sidewalk. Interior not checked.',
  hook='Wilmington\'s second oldest, almost next door to its third.',
  accn='14 South Third Street; not a museum. Look from the sidewalk.',
  links=[WWAY,OLD],conf='mixed',brick='?'),

N('burgwin-wright-house-wilmington','Burgwin-Wright House','Wilmington','nc','house','standing',34.23521,-77.9463,'exact','open','drive','','1770, on jail walls of c. 1744',
  'The town jail is still underneath. John Burgwin, treasurer of the colony, bought the corner after the jail was given up in 1769 and set his fine new town house on its ballast-stone walls. Cells remain in the yard and under the floor, some with their old iron, and one outbuilding with two arches held debtors.',
  look='A Georgian house enlarged about 1845, furnished with things of the 1700s and 1800s, with a separate kitchen house that has a huge hearth, the jail cells, and an acre of garden in seven parts, with pomegranate and fig trees.',
  hook='A gentleman\'s town house standing on the city jail.',
  accn='A museum at 224 Market Street, at Third Street, owned by the Colonial Dames of North Carolina. $22 for adults, $11 for ages 6 to 17; tours start on the hour and the last is at 3 p.m. Closed December 21 to 26, 2026, and on public holidays. Hours from the museum\'s own page.',
  links=[W('Burgwin-Wright House and Gardens'),['Burgwin-Wright House: tour hours','https://www.burgwinwrighthouse.com/tour-hours'],WWAY,OLD],brick='?',hours='Monday to Saturday 10 a.m. to 4 p.m. (last tour 3 p.m.)'),

N('temple-of-israel-wilmington-nc','Temple of Israel','Wilmington','nc','worship','standing',34.23546,-77.94446,'exact','view','drive','','1875–76',
  'Two square towers with golden onion domes rise at Fourth and Market, over horseshoe arches. This is the oldest synagogue building in North Carolina, begun in 1875 by a congregation of German Jews that had formed in 1872 and dedicated on May 12, 1876. Its architect was Samuel Sloan of Philadelphia.',
  look='Brick walls under light stucco with dark brown trim, half Greek temple and half Moorish palace. The outside was restored in 1982, 2000 and 2013. Interior not checked.',
  hook='Golden onion domes from 1876 on a Southern street corner.',
  accn='An active Reform congregation at 1 South Fourth Street. Look from the sidewalk; no visiting hours were read.',
  links=[W('Temple of Israel (Wilmington, North Carolina)'),['SAH Archipedia: Temple of Israel','https://sah-archipedia.org/buildings/NC-01-129-0033'],OLD],brick='no',
  arch='Samuel Sloan',archw='SAH Archipedia: "designed by Philadelphia architect Samuel Sloan"'),

N('st-philips-church-brunswick-town','St. Philip\'s Church Ruins','Winnabow','nc','worship','ruins',34.03935,-77.94686,'exact','public','walk','burned','1754–1768, burned 1776',
  'Fourteen years in the building and eight in use: this brick church was begun in 1754, finished in 1768, and burned by British troops in 1776 along with most of Brunswick Town. The walls, three feet thick, never fell. Confederate engineers raised the earth banks of Fort Anderson around it in 1862, and Union ships\' cannonballs left marks in 1865 that can still be made out.',
  look='Four roofless brick walls 24 feet high, about 76 by 53 feet, with great empty window and door openings, and graves inside and out. You can walk through it. The governor Arthur Dobbs is among those named as buried here.',
  hook='Burned in one war, shelled in another, and still four walls high.',
  accn='Inside Brunswick Town/Fort Anderson State Historic Site, 8884 St. Philips Road SE, free; park at the visitor center and walk. Hours from the site\'s own page.',
  links=[W("St. Philip's Church, Brunswick Town"),['NC Historic Sites: Brunswick Town/Fort Anderson','https://historicsites.nc.gov/all-sites/brunswick-town-fort-anderson'],OLD],brick='yes',hours='Tuesday to Saturday 9 a.m. to 5 p.m.; closed on state holidays',
  th=[34.04015,-77.94666],thn='Visitor center lot',
  apart='brunswick-town-nc: that entry is the whole colonial town and the Civil War fort; this is its one building with standing walls'),

N('orton-plantation-winnabow','Orton Plantation','Winnabow','nc','mansion','standing',34.06044,-77.94699,'exact','ask','drive','','c. 1735, enlarged 1840 and 1904–1910',
  'White columns, oaks hung with moss and rice fields down to the Cape Fear River have put Orton in 23 films, by Wikipedia\'s count, Firestarter among them. The first part was built for Roger Moore and worked by hundreds of enslaved people; Wikipedia says 1735, the state\'s survey 1730 in one entry and 1751 in another. The columns came in 1840 and the wings in the early 1900s. Used as a Union hospital in the Civil War, it was spared the torch, then stood empty for 19 years.',
  look='A white, stuccoed brick house with four fluted Doric columns, two wings and a corbelled chimney on each side of the old part, and a small columned chapel of 1915 in the gardens. None of it can be visited now.',
  hook='Twenty-three films and a closed gate.',
  accn='Private and closed. The gardens and chapel were open to the public until the plantation was sold in 2010. The house is far down a private drive off Orton Road; do not go past the gates.',
  links=[W('Orton Plantation'),ALLC,OLD],conf='mixed',brick='no'),

N('cool-spring-place-fayetteville','Cool Spring Place (Cool Spring Tavern)','Fayetteville','nc','hotel','standing',35.05211,-78.87408,'exact','view','drive','','1788',
  'The great fire of 1831 burned most of early Fayetteville and missed this tavern, which is why it is believed to be the oldest building in the city. Dolphin Davis and two partners put it up in 1788, named it for a well-known spring close by, and were advertising it as a public house in 1789. It was an inn for only a few years, until about 1795, and then a home.',
  look='A two-story wooden building under a low hipped roof, five openings wide, with a porch on both floors across the east front. The side wing was once a porch too. Interior not checked.',
  hook='A tavern of 1788 that the fire of 1831 passed by.',
  accn='Private, 119 North Cool Spring Street. Look from the sidewalk.',
  links=[W('Cool Spring Place'),NF('Cool Spring Place','CD0008'),OLD],brick='some'),

# ---- the Piedmont and the mountains ----
N('joel-lane-house-raleigh','Joel Lane House (Wakefield)','Raleigh','nc','house','standing',35.77883,-78.65083,'exact','open','drive','','c. 1769–1770',
  'Raleigh was laid out on this man\'s farm. Joel Lane sold the state 1,000 acres in 1792 for its new capital, and his own house was left just outside the town\'s western line. The first Wake County court is thought to have met here in 1771 and the state\'s legislature in 1781. In 2019 workers took off 26 layers of paint and found that it had been garnet red.',
  look='A wooden house of one and a half stories under a gambrel roof, painted its first dark red again, with another small house of about 1790 and an herb garden beside it. The house was moved a short distance in 1911.',
  hook='Under 26 coats of paint the oldest house in Raleigh was red.',
  accn='A museum of the Colonial Dames of North Carolina at 728 West Hargett Street; its visitor center is at 160 South Saint Mary\'s Street. Its own page says the house is closed through 2026 while lead paint is removed, with a reopening date to be announced in 2027. It can be seen from the street.',
  links=[W('Joel Lane House'),['Joel Lane Museum House: closure notice','https://www.joellane.org/news/disruptions-possible-the-jlmh-paint-project-will-impact-tours'],NF('Joel Lane House','WA0026'),OLD],conf='mixed',brick='?',hours='Closed through 2026 for paint work; a reopening date is to be announced in 2027'),

N('michael-braun-house-granite-quarry','Michael Braun House (Old Stone House)','Granite Quarry','nc','house','standing',35.6207,-80.44096,'exact','open','drive','','1766',
  'A stone beside the front door carries the names of Michael Braun and his wife, the year 1766 and a string of clipped German syllables that the National Register nomination reads as "My undertaking completed with thanks to Christ". Braun, a German settler, had bought the 274 acres in 1760. After standing empty for about fifty years it was bought by the Rowan Museum in 1959.',
  look='Two stories of granite, laid in even courses on the front and rough on the other sides, with orange-hued walls two feet thick. Inside are four rooms of odd sizes, an enclosed spiral stair, and a rebuilt wooden kitchen wing with a fireplace eight feet wide. Part of the upper floor seems never to have been finished.',
  hook='A German prayer in shorthand, cut in stone by the door.',
  accn='Run by the Rowan Museum at 770 Old Stone House Road. Hours from the museum\'s own page, which gives no price.',
  links=[W('Michael Braun House'),NF('Michael Braun House','RW0001'),['Rowan Museum','https://www.rowanmuseum.org/'],ALLC,OLD],brick='?',hours='Saturday and Sunday 1 to 4 p.m., April to October'),

N('alexander-long-house-spencer','Alexander Long House','Spencer','nc','house','standing',35.7106,-80.42063,'exact','ask','drive','','c. 1783–1786',
  'Two hearts are worked into the big brick chimneys in dark glazed bricks, with the builder\'s initials inside them. Alexander Long ran the ferry over the Yadkin River a mile to the east. Wikipedia dates his house to about 1783 and the state\'s survey to 1786; Wikipedia\'s list of old buildings calls it the oldest house in Rowan County that people still live in.',
  look='A two-story wooden house on a wide stone foundation, on the crest of a hill, with a double-shouldered chimney in Flemish bond at each end. Interior not checked.',
  hook='Brick hearts on the chimneys of a ferryman\'s house.',
  accn='Private, on Sowers Ferry Road north of Spencer, behind trees about 100 yards from the road and near the river. Do not go up the drive without asking. No parking was found.',
  links=[W('Alexander Long House'),NF('Alexander Long House','RW0006'),OLD],conf='mixed',brick='some'),

N('hugh-torance-house-and-store-huntersville','Hugh Torance House and Store','Huntersville','nc','house','standing',35.40726,-80.88628,'exact','open','drive','','c. 1779, enlarged 1796 and 1805',
  'A one-room log cabin is buried in the north end of this house. Hugh Torance, who came from Ireland in 1763, built it: in 1779 by the sign outside, or some time between 1780 and the early 1800s by the county landmarks page. A two-story wooden house was joined on in 1796, and in 1805 a store opened here, run by his son James, who lived upstairs in the newer part. The people who keep it call it the oldest standing store in North Carolina. Torance held 33 people in slavery when he died in 1816.',
  look='An L-shaped wooden house with the log room in one arm, restored between 1977 and 1989 and set out as a store again. Signs outside tell of the family and of the people enslaved here.',
  hook='A log cabin that became a house and then a shop.',
  accn='Run by a private nonprofit, HEARTS, at 8231 Gilead Road. Its sign says the store is open on Sundays for guided tours; it gives no times, so check before you go.',
  links=[['Charlotte-Mecklenburg landmarks: Hugh Torance House and Store','https://hl.mecknc.gov/Properties/Designated-Historic-Landmarks/huntersville/hugh-torrance-house-and-store'],['Historic marker: Hugh Torance House & Store','https://www.hmdb.org/m.asp?m=307354'],['Historic marker: Visit the Store','https://www.hmdb.org/m.asp?m=307363'],OLD],conf='mixed',brick='?',hours='Sundays, by guided tour (no times given)'),

N('hezekiah-alexander-house-charlotte','Hezekiah Alexander House (Alexander Rock House)','Charlotte','nc','house','standing',35.2322,-80.76646,'exact','open','drive','','1774',
  'A blacksmith\'s house has outlasted every other in Mecklenburg County from its time. Hezekiah Alexander, who farmed 600 acres here as well, finished it in 1774 and later sat in the congress that wrote North Carolina\'s first constitution. It later went through a mortgage, an auction and a church that wanted the land for a retirement home.',
  look='Two stories of stone, in a Georgian form that German and Dutch settlers brought down from Pennsylvania and the Hudson valley, behind the Charlotte Museum of History. The interior is shown on tours.',
  hook='The oldest house in Charlotte, built by a blacksmith.',
  accn='On the grounds of the Charlotte Museum of History, 3500 Shamrock Drive. The museum\'s page showed 11 a.m. to 5 p.m. on the day it was read and regular opening again on Tuesday, December 29, 2026; it did not list the week\'s days or the tour times.',
  links=[W('1774 Alexander Rock House'),['Charlotte Museum of History','https://charlottemuseum.org/'],OLD],brick='?',hours='?'),

N('robert-cleveland-log-house-wilkesboro','Robert Cleveland Log House','Wilkesboro','nc','house','standing',36.14953,-81.1526,'exact','open','drive','','c. 1779–1780',
  'Two big log rooms were built side by side about 1780 for Captain Robert Cleveland, who fought in his brother Benjamin\'s regiment in the Revolution. The logs are squared and dovetailed, and the walls carry on four feet above the upstairs floor to make a usable loft. It stood on Lewis Fork, west of town, until 1986, when it was moved here to stand by the old jail.',
  look='A long log house with an immense fieldstone chimney at each end. The kitchen has an unusually large fireplace, and the parlor one with an arched opening.',
  hook='A Revolutionary captain\'s two-room log house, moved to town in 1986.',
  accn='Behind the Wilkes Heritage Museum, 100 East Main Street, on North Bridge Street. The hours and price ($7) are the museum\'s, from its own page, which does not say how the log house is shown; it closes in some bad weather.',
  links=[W('Robert Cleveland Log House'),NF('Robert Cleveland Log House','WK0001'),['Wilkes Heritage Museum','http://www.wilkesheritagemuseum.com/'],OLD],brick='no',hours='Wednesday to Saturday 10 a.m. to 4 p.m.',
  builder='Captain Robert Cleveland',archw='Wikipedia: "It was built by Revolutionary War veteran Captain Robert Cleveland"; the National Register nomination names him too'),
]

PIN_NOTES={
'lane-house-edenton':"The street address, 304 East Queen Street, matched to a small house on the aerial; Wikipedia's own point agrees.",
'st-pauls-church-edenton':"On the church roof in its churchyard, with the west tower and the rounded east end plain on the aerial; the state survey's point agrees.",
'myers-white-house-hertford':"The state survey's point, on the only house among open fields; Wikipedia's point is about 2 km to the west.",
'old-brick-house-elizabeth-city':"The state survey's point and the street address agree, on a roof in a clearing at the river's edge.",
'milford-camden-nc':"The state survey's point, moved a few yards onto the long east block of the house; later wings stand west of it.",
'duke-lawrence-house-rich-square':"The state survey's point, on a T-shaped roof in a clearing at the end of a lane.",
'owens-house-halifax-nc':"The state survey's point, on a small roof north of St. David Street that the open map also names The Owens House.",
'palmer-marsh-house-bath':"On the long roof east of South Main Street, with the great chimney showing at its east end; the state survey's point and the open map agree.",
'patrick-gordon-house-new-bern':"The street address and the state survey's point agree, on the roof at 213 Hancock Street.",
'hammock-house-beaufort-nc':"The state survey's point, moved a few yards onto the roof, which stands among tall trees; Wikipedia's point agrees.",
'sloop-point-plantation-hampstead':"The state survey's point, on a roof with a deep single slope among trees; Wikipedia's point is about 60 yards off.",
'mitchell-anderson-house-wilmington':"The street address and the state survey's point agree, on the roof at the southeast corner of Orange and South Front streets.",
'dubois-boatwright-house-wilmington':"The street address and the state survey's point agree, on the roof south of the Burgwin-Wright garden.",
'burgwin-wright-house-wilmington':"The street address and the state survey's point agree, on the L-shaped roof at Market and South Third streets.",
'temple-of-israel-wilmington-nc':'On the roof at Fourth and Market, with both gold domes showing on the aerial.',
'st-philips-church-brunswick-town':"The state survey's point; the four roofless walls show plainly on the aerial. The parking point is the lot by the visitor center.",
'orton-plantation-winnabow':"The state survey's point, on the roof of the big house, which the open map also names.",
'cool-spring-place-fayetteville':"The street address and the state survey's point agree, on the roof beside North Cool Spring Street.",
'joel-lane-house-raleigh':"The street address and the state survey's point agree, on the house behind its garden at West Hargett Street.",
'michael-braun-house-granite-quarry':"The state survey's point, on the house in its clearing beside Old Stone House Road.",
'alexander-long-house-spencer':"The state survey's point, on a roof with a chimney at each end; Wikipedia's point is about 900 m to the south.",
'hugh-torance-house-and-store-huntersville':"The state survey's point and the open map agree, on the roof north of Gilead Road.",
'hezekiah-alexander-house-charlotte':"The state survey's point, on the house in the trees north of the museum building.",
'robert-cleveland-log-house-wilkesboro':"The state survey's point for the house's present site, on a long roof with a chimney at each end, beside the old jail.",
}
