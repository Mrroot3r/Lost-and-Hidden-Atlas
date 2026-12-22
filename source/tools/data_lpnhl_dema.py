# National Historic Landmarks in Delaware and the first part of Maryland's list that the Atlas lacked.
# Delaware: Aspendale, the Jacob Broom House, Howard High School, Lombardy Hall, the New Castle historic district, the Read House, Stonum.
# Maryland: Mount Clare Station and its roundhouse, the Clara Barton House, the James Brice House, the Carrollton Viaduct.
# Read from Wikipedia, the National Register and Landmark forms, SAH Archipedia, and the pages of whoever runs each place.
from data_b import N
from data_ma import W

def NF(n, t): return ['National Historic Landmark form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NHLS/' + n + '_text']

BATCH={'key':'lpnhl_dema','label':'National Historic Landmarks, Delaware and Maryland','added':'2026-12-22 19:32'}

PLACES=[
N('aspendale-kenton','Aspendale','Kenton','de','house','standing',39.22095,-75.68678,'exact','view','drive','','1771–1773',
  'Charles Numbers got this land in 1770 and had the brick house up by 1773. When it was made a National Historic Landmark in 1970 his descendants still held it. It is a rare, well-kept example of what is called a Quaker plan: one long parlor running front to back on one side of the hall, and two smaller rooms on the other. A restoration in the 1960s took away a Victorian porch and the partitions that had cut up the parlor.',
  look='A modest brick house of two and a half stories, three windows wide, with chimneys at both ends and a low wooden wing. The front and back are laid in Flemish bond, the ends in plainer common bond. In the old Delaware way the shutters are paneled downstairs and louvered upstairs. Older farm buildings and a carriage house stand behind. The rooms are described as keeping their first woodwork.',
  hook='One family, one farm, one brick house since 1773.',
  accn='Private farm and home, not open. It stands on the north side of Delaware Route 300 about a mile west of Kenton, behind a line of trees, and is seen from the road in passing. No place to pull over was found, so do not stop on the bend or turn up the lane.',
  links=[W('Aspendale (Kenton)'),['National Register record: Aspendale','https://npgallery.nps.gov/AssetDetail/NRIS/70000170']],
  brick='yes'),

N('jacob-broom-house-montchanin','Jacob Broom House (Hagley)','Montchanin','de','house','standing',39.78019,-75.57830,'exact','ask','drive','','1795',
  'Jacob Broom, who signed the Constitution for Delaware, built this house in 1795 on a terrace above the cotton mill he had just put on the Brandywine. The mill burned within a few years. In 1802 he sold everything to E. I. du Pont, who used the house as an early home and office while he started the gunpowder works that grew into the DuPont company. It is the last building left with a real tie to Broom, and it has stayed with du Pont descendants.',
  look='Broom\'s part is the plain left-hand section with the front door: four windows wide, two and a half stories, with dormers. A 19th-century wing and the fancy trim that once smothered it were taken off, and a large matching wing was added on the other side. Interior not checked.',
  hook='The house where a signer of the Constitution sold out to the du Ponts.',
  accn='Private home, not open to the public. It sits well back on its own grounds between the two parts of the Hagley Museum, up a private drive, and no public spot with a view of it was found. Do not go up the drive. Hagley itself, next door, takes visitors.',
  links=[W('Jacob Broom House'),NF('74000602','Jacob Broom House')],
  brick='?'),

N('howard-high-school-wilmington','Howard High School (1927 building)','Wilmington','de','school','standing',39.74656,-75.54141,'exact','view','drive','','1927',
  'Howard, founded in 1867, was the first secondary school for Black students in Delaware. Pierre S. du Pont paid toward this building, which opened in 1927 and was dedicated on February 12, 1929. It cost $960,000 and had room for 1,200 students. In the early 1950s Black families near Claymont sued because their children were sent here, up to an hour each way, when a white high school stood within walking distance. Their case, Gebhart v. Belton, was joined with four others in Brown v. Board of Education, which ended legal school segregation in 1954.',
  look='A long front of red brick in Flemish bond with an entrance of Ionic columns, and the school\'s name cut above it. High on the two end sections are tablets of Abraham Lincoln and of General Oliver Otis Howard, for whom the school is named. The Landmark form says the lobby has walls of yellow glazed brick. A second-floor walkway joins it to the 1970s school next door.',
  hook='Lincoln on one wing, General Howard on the other.',
  accn='A working public school, Howard High School of Technology, at 13th and Poplar Streets. Look from the sidewalk on Poplar Street; do not go in without an arrangement with the school. Parking was not checked.',
  links=[W('Howard High School of Technology'),NF('85000309','Howard High School'),['SAH Archipedia: Howard High School','https://sah-archipedia.org/buildings/DE-01-WL4']],
  brick='yes',
  arch='Guilbert and Betelle', archw='National Historic Landmark form: James O. Betelle, of the firm of Guilbert and Betelle, Newark, New Jersey'),

N('lombardy-hall-wilmington','Lombardy Hall','Wilmington','de','house','standing',39.78157,-75.54449,'exact','view','drive','','about 1750; enlarged about 1793',
  'Gunning Bedford Jr. bought this farm in 1785 and renamed it Lombardy Hall. At the Constitutional Convention in 1787 he fought for the small states, warning that foreign powers might "take us by the hand"; James Madison called it the most intemperate speech of the meeting. The small states got their equal votes in the Senate. Bedford later served as a federal judge. He was also the first Grand Master of Delaware\'s Masons, and a Masonic group has owned the house since the late 1960s and restored it.',
  look='A plain stone house of two and a half stories with a slate roof and brick chimneys. The north part is the older house of about 1750. Bedford added the south part, with a ballroom below, to make an even five-window front, and the stone was matched so well that you have to look for the line of mortar where the old wall ended. The ballroom has a delicately carved mantel.',
  hook='Find the seam where a signer of the Constitution doubled his house.',
  accn='Owned by the Lombardy Hall Foundation, a Masonic group, at 1611 Concord Pike (US 202), beside a cemetery and behind a shopping center. An architectural guide says it is occasionally open to the public; the foundation\'s own page gave no days. Look from the drive entrance on the Pike and ask the foundation before going in.',
  links=[W('Lombardy Hall'),NF('72000292','Lombardy Hall'),['SAH Archipedia: Lombardy Hall','https://sah-archipedia.org/buildings/DE-01-BR28'],['Lombardy Hall Foundation','http://www.lomhallfdn.org/']],
  brick='some'),

N('new-castle-historic-district-de','New Castle historic district','New Castle','de','town','standing',39.66064,-75.56318,'site','public','walk','','1651; buildings mostly 1700s and early 1800s',
  'Peter Stuyvesant founded this river town for the Dutch in 1651. The Swedes, the Dutch again and the English all held it, and William Penn first stepped ashore in America here in 1682. It was the capital of the Delaware colony until the Revolution. Travelers between Washington and the north changed from river boats to stagecoaches here, and later to an early railroad. Then the main rail line went through Wilmington, the county seat moved there too, and the town was left much as it was.',
  look='Walk the Green, laid out in the Dutch years, with the court house and Immanuel Church on it. Then find the Old Dutch House on Third Street, built about 1700 with low eaves and one oversized chimney; the early Georgian Amstel House of brick; the brick town hall with an arch through its middle that once led to the market; and Packet Alley, off The Strand, where the boats came in. The Strand was dug down in 1803, which is why some houses there have extra steps.',
  hook='A colonial capital the railroad forgot.',
  accn='A lived-in town; the streets, the Green and the riverfront are open at any time. The New Castle Historical Society\'s page says street parking is free and names public lots, one at Second and Chestnut Streets. Its Amstel and Dutch houses are shown by tour on weekends, and that page listed them through December 27, 2026. The court house and the Read House have entries of their own here.',
  links=[W('New Castle Historic District (New Castle, Delaware)'),NF('67000003','New Castle'),['New Castle Historical Society: plan your visit','https://newcastlehistory.org/plan-your-visit']],
  th=[39.65789,-75.56162],thn='Lot at the foot of Delaware Street',brick='some'),

N('read-house-new-castle','Read House and Gardens','New Castle','de','mansion','standing',39.65968,-75.56152,'exact','open','walk','','about 1797–1804',
  'George Read Jr., a lawyer whose father signed the Declaration of Independence, built what was then the largest and finest house in Delaware. His father\'s house stood next door until a fire in 1824 took it and its neighbors. William Couper, who had made his money in the China trade, bought the big house and in the 1840s laid out a formal garden on the burned ground. The last private owners left it to the Delaware Historical Society in 1975.',
  look='A tall brick front facing the river, five windows wide, with a huge half-round window over the door, a three-part window above that and a balcony of thin ironwork. The roof has a flat top with a railing round it. With its two back wings the house covers more than 14,000 square feet. The garden beside it has brick paths winding among the beds and two small summerhouses.',
  hook='The garden is there because the father\'s house burned down.',
  accn='Run by the Delaware Historical Society, 42 The Strand. The house is seen by guided tour for a fee; the gardens are free. The hours come from the museum\'s own page, which says the house shuts for winter from December 28 to March 3. Street parking is free in New Castle. Sources give different dates for the house: 1793, 1797 to 1801, and 1797 to 1804.',
  links=[W('George Read II House'),['Read House and Gardens: visit','https://readhouseandgardens.org/visit/'],NF('67000003','New Castle')],
  conf='mixed',th=[39.65789,-75.56162],thn='Lot at the foot of Delaware Street',brick='yes',
  hours='Thursday to Sunday 11 a.m. to 4 p.m., tours on the hour, last at 3; house closed December 28 to March 3; gardens daily dawn to dusk'),

N('stonum-new-castle','Stonum','New Castle','de','house','standing',39.66038,-75.57655,'exact','view','drive','','about 1730 and about 1750',
  'This was the country house of George Read, who would not vote for the Declaration of Independence in 1776 but signed it once it had passed, and later helped to frame the Constitution. His house in town burned in 1824, so this is the only building left that was his. The back part, now the kitchen, dates from about 1730. The front was added before 1769, when Read sold the place. It once looked out over the Delaware River; streets and industry have since filled the view.',
  look='A two-and-a-half-story brick house, four windows wide, with very tall windows and chimneys in the end walls. The 1973 Landmark form found most of the brick stuccoed and painted yellow, a sheet-metal roof, and a wide block porch from the 1920s across the front. Inside it noted corner fireplaces, fine mantels, pine floors and an odd stair that climbs inside the wall between two rooms.',
  hook='He would not vote for independence, then signed the Declaration anyway.',
  accn='Private home at 900 Washington Street (Route 9), corner of Ninth Street; not open. It stands on a small wooded lot and is best looked at from the sidewalk. Street parking was not checked.',
  links=[W('Stonum'),NF('73000524','Stonum')],
  brick='?'),

N('mount-clare-station-baltimore','Mount Clare Station and Roundhouse (B&O Railroad Museum)','Baltimore','md','rail','standing',39.28542,-76.63256,'exact','open','drive','stations','1830–1891',
  'The first regular passenger railroad in the United States started here. On May 22, 1830, horses pulled the cars 13 miles from Mount Clare to Ellicott\'s Mills. The shops of the Baltimore and Ohio Railroad grew up around the spot, and the great roundhouse for passenger cars was begun in 1883 and finished in a year. The railroad opened its museum here in 1953. In February 2003 heavy snow brought down half the roundhouse roof onto the old engines; it reopened in November 2004. The museum took a new name in 2026.',
  look='The roundhouse is really a 22-sided building, 240 feet across, with 22 steel columns holding up a tall roof and cupola and 22 tracks fanning out from a wooden turntable. By the street corner is the small station of mellow red brick with white trim, and beside it a brick annex of 1891. Among the engines is a "Grasshopper" of 1832.',
  hook='Where American passenger trains began, pulled by horses.',
  accn='The National Museum of Railroad History and Innovation, still widely called the B&O Railroad Museum, 901 West Pratt Street. Admission is charged; parking on the site is free for visitors. Hours are from the museum\'s own page, which also notes early closing on some event days. A large renovation was under way in 2026. Sources differ on the station: the Landmark form dates it to 1830, Wikipedia says the present brick building went up in 1851.',
  links=[W('National Museum of Railroad History & Innovation'),['Museum: hours and admission','https://www.borail.org/visit-the-bo/plan-your-visit/admissions-hours/'],['Museum: directions and parking','https://www.borail.org/visit-the-bo/plan-your-visit/directions-parking/'],NF('66000906','Baltimore and Ohio Transportation Museum')],
  conf='mixed',th=[39.28563,-76.63155],thn='Museum parking lot, east of Poppleton Street',brick='yes',
  hours='Daily 10 a.m. to 4 p.m.; closed Thanksgiving, December 24 and 25, and January 1',
  arch='Ephraim Francis Baldwin', archw='National Historic Landmark form: the roundhouse and the annex of 1891 were designed by E. Francis Baldwin'),

N('clara-barton-house-glen-echo','Clara Barton House','Glen Echo','md','house','standing',38.96726,-77.14076,'exact','open','drive','','1891–1897',
  'After the Johnstown Flood of 1889 the Red Cross put up emergency buildings there. When they came down, Clara Barton had the lumber shipped here by canal and built into this long wooden house, begun in 1891. She moved in for good in 1897 and spent the last 15 years of her life here, and the house was an early headquarters of the American Red Cross as well as her home. In 1974 it became the first National Historic Site to honor a woman\'s achievements.',
  look='A tall, narrow wooden house with a stone tower on each side of the front; the towers are what is left of a stone front that was mostly pulled down in 1897. Inside, three levels of rooms open onto a long central gallery, like the decks of a river steamboat, lit from above by colored glass. The house is unfurnished now, and the second and third floors are shut because of structural worries.',
  hook='A house built from flood-relief lumber, laid out like a steamboat.',
  accn='National Park Service, 5801 Oxford Road, with parking lots at the end of the road. Free, by guided tour of the first floor only. Hours are from the Park Service\'s own pages; it is closed on federal holidays. Glen Echo Park is next door.',
  links=[W('Clara Barton National Historic Site'),['National Park Service: tours','https://www.nps.gov/clba/planyourvisit/things2do.htm'],['National Park Service: alerts and conditions','https://home.nps.gov/clba/planyourvisit/conditions.htm']],
  th=[38.96744,-77.13993],thn='Parking lots at the end of Oxford Road',brick='?',
  hours='Friday and Saturday, guided tours at 1, 2, 3 and 4 p.m.; closed on federal holidays',
  arch='Julian B. Hubbell', archw='Wikipedia: the house was designed by Dr. Julian B. Hubbell, the first field agent of the American Red Cross'),

N('james-brice-house-annapolis','James Brice House','Annapolis','md','mansion','standing',38.97933,-76.48719,'exact','view','walk','','1767–1774',
  'James Brice, a lawyer who was later mayor of Annapolis and acting governor, laid the first stone of this house on April 14, 1767, and finished it about seven years later for just over 4,014 pounds. The accounts count 326,000 bricks and 90,800 cypress shingles, and up to 28 enslaved people lived here or were made to work on it. Digging in 1998 turned up hidden bundles of charms left by enslaved house servants. The state bought the house in 2014, and Historic Annapolis has been restoring it since 2016 to the way it looked in 1774.',
  look='A brick house in five parts stretching 156 feet along East Street: a high center block with two very tall chimneys, low links, and a wing at each end. The street and garden walls are laid with only the short ends of the big bricks showing. Over the plain front door is a three-part window with small carved columns.',
  hook='Every brick on the front shows only its short end.',
  accn='Owned by the State of Maryland and run by Historic Annapolis, 42 East Street. Its page said in late 2026 that the house was closed for the restoration, which was nearly done, and would open for tours afterwards; check before going. The front is seen from the sidewalk at any time. Street parking was not checked. Sources give 1766, 1767, 1773 and 1774 for the start and the end; the dates here are from Historic Annapolis.',
  links=[W('Brice House (Annapolis, Maryland)'),['Historic Annapolis: James Brice House','https://www.annapolis.org/visit/properties/james-brice-house/'],NF('70000259','Brice House'),['SAH Archipedia: James Brice House','https://sah-archipedia.org/buildings/MD-01-003-0097']],
  conf='mixed',brick='yes',stone='The Beginning',stonew='Historic Annapolis: work began on April 14, 1767 with the laying of a cornerstone marked "The Beginning."'),

N('carrollton-viaduct-baltimore','Carrollton Viaduct','Baltimore','md','rail','standing',39.27559,-76.65488,'exact','public','walk','','1828–1829',
  'The first stone railroad bridge in the United States was built for the Baltimore and Ohio in 1828 and 1829, when trains were pulled by horses. It still carries freight trains, and Baltimore Heritage calls it the world\'s oldest railroad bridge in active use. It is named for Charles Carroll of Carrollton, the last living signer of the Declaration of Independence, who laid the cornerstone himself. Andrew Jackson crossed it in 1833, the first president to ride a train.',
  look='One round arch of dressed granite, 80 feet wide, over the Gwynns Falls stream, with long stone approaches about 300 feet from end to end. A second, smaller arch was built through the western approach for a wagon road, and the walking and cycling trail now goes through it. A white stone at one end is inscribed by its designer, James Lloyd.',
  hook='Built for horses, still carrying freight trains.',
  accn='The Gwynns Falls Trail uses the old wagon passage under the bridge, a walk of about half a mile from the trail parking at Carroll Park, off Washington Boulevard. The tracks belong to CSX and are in use: stay off them and off the bridge. The Historical Marker Database says little of the bridge can be seen from the trail. Whether the trail had any closures was not checked. Sources differ on the cornerstone: the Landmark form says May 1828, Wikipedia and Baltimore Heritage July 4, 1828.',
  links=[W('Carrollton Viaduct'),NF('71001032','Carrollton Viaduct'),['Baltimore Heritage: Carrollton Viaduct','https://explore.baltimoreheritage.org/items/show/76'],['SAH Archipedia: Carrollton Viaduct','https://sah-archipedia.org/buildings/MD-01-BC91'],['Historical Marker Database: Carrollton Viaduct','https://www.hmdb.org/m.asp?m=6391']],
  conf='mixed',th=[39.27180,-76.64760],thn='Trail parking at Carroll Park, off Washington Boulevard',brick='no',
  arch='James Lloyd', builder='Caspar Wever', archw='National Historic Landmark form: designed by James Lloyd and constructed by Caspar Wever',
  stone='James Lloyd of Maryland, Builder A.D. 1829.',stonew='Wikipedia: a white cornerstone at one end of the bridge bears this inscription'),
]

PIN_NOTES={
 'aspendale-kenton':"OpenStreetMap's outline for the named house, moved onto the roof; the satellite picture shows a red-roofed house near the bend of Route 300 with farm buildings to the north.",
 'jacob-broom-house-montchanin':"OpenStreetMap's outline for the named house, on its roof; the satellite picture shows a long house beside a circular drive, with lawns all round.",
 'howard-high-school-wilmington':"OpenStreetMap's outline for the named school, moved onto the roof of the front building on Poplar Street; the newer school joins it on the south.",
 'lombardy-hall-wilmington':"OpenStreetMap's outline for the named house, moved onto its roof; the satellite picture shows it between the cemetery and the shopping center's lot.",
 'new-castle-historic-district-de':'The pin stands on the Green, the middle of the district, read off the satellite picture; the parking point is a mapped lot at the foot of Delaware Street.',
 'read-house-new-castle':"OpenStreetMap's outline for the named house, moved onto its roof; the formal garden shows beside it on the satellite picture.",
 'stonum-new-castle':"OpenStreetMap's outline for the named house, moved onto its roof at the corner of Washington and Ninth Streets.",
 'mount-clare-station-baltimore':'On the middle of the round roof, which is plain on the satellite picture; the small station is by the street corner to the north-east.',
 'clara-barton-house-glen-echo':"OpenStreetMap's outline for the named house, moved onto its red roof beside the parking lots.",
 'james-brice-house-annapolis':'On the roof of the high middle block on East Street, read off the satellite picture; the two wings show on either side.',
 'carrollton-viaduct-baltimore':'On the railroad where it crosses the stream, read off the satellite picture; the parking point is a small lot beside the trail at Carroll Park.',
}
