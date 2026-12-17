# Dutchess County, New York: the Hudson River towns north of Poughkeepsie (Hyde Park, Red Hook, Barrytown) and the
# inland towns (Pawling's Quaker Hill, Poughquag, LaGrangeville, Schultzville, East Park). National Register listings
# the Atlas did not yet have: the Roosevelt homes (Springwood, Val-Kill, Top Cottage), the Hyde Park station, Quaker
# meeting houses (Oblong, Crum Elbow, the Beekman ruin), the Akin Free Library, the Murphy Grist Mill, Rokeby, the
# Hendrick Martin stone house, St. Paul's in Red Hook, St. James' Chapel, the Bergh-Stoutenburgh house, the New Guinea
# community site and Warren Lodge's "Moon Lodge" hall.
# Read from Wikipedia, the National Register records and forms (Top Cottage, the Murphy Grist Mill), the National Park
# Service's pages, Recreation.gov, the Hudson Valley Railroad Society, the Historical Society of Quaker Hill and
# Pawling and the Dutchess County Historical Society.
from data_b import N
from data_ma import W

def L(t, u): return [t, u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'dut_boto','label':'Dutchess County, New York','added':'2026-12-17 17:49'}

NPSHOURS = 'Grounds and trails daily except New Year\'s Day, Thanksgiving and Christmas; the house by guided tour only, times change by season'

PLACES=[
N('springwood-fdr-home-hyde-park','Springwood (Home of Franklin D. Roosevelt)','Hyde Park','hud','landmark','standing',41.76722,-73.93556,'site','open','drive','','c1800–1945',
  'Franklin D. Roosevelt was born here in 1882, lived here all his life and is buried in its rose garden. The core is a Federal farmhouse of about 1800, made Italianate by Josiah Wheeler in 1845; James Roosevelt bought the estate in 1866, and in 1915 Franklin and his mother Sara had it more than doubled, with two fieldstone wings, a third floor and stucco over the clapboards. As president he came here almost 200 times, received King George VI and Queen Elizabeth in 1939 and gave his election-night speeches from the terrace; Dutchess County voted against him all four times. He gave the estate to the nation in 1943, and the National Park Service has run it since 1945.',
  look='The stuccoed house with its fieldstone wings and balustraded terrace; the tour shows about fifteen rooms on two floors, kept as the family left them, with Roosevelt\'s books, paintings and collections (some rooms may be closed for preservation work, NPS). The graves of Franklin and Eleanor Roosevelt, and of the dogs Fala and Chief, are in the rose garden; the presidential library of 1941 stands beside it.',
  hook='The president\'s lifelong home, where his own county never voted for him.',
  accn='National Park Service, Home of Franklin D. Roosevelt National Historic Site, 4097 Albany Post Road (US 9). Tickets for the house ($15, under 16 free, card only) are sold first come, first served at the Henry A. Wallace Visitor Center and can sell out in summer and October; the tour starts a 5 to 10 minute walk away. Hours from the NPS basic information and tour pages; the seasonal times themselves were not given there.',
  links=[W('Home of Franklin D. Roosevelt National Historic Site'), NR('66000056','Home of Franklin D. Roosevelt National Historic Site'), L('NPS: tour the home','https://home.nps.gov/thingstodo/tour-fdr-home.htm'), L('NPS: basic information','https://home.nps.gov/hofr/planyourvisit/basicinfo.htm')],
  conf=None, th=[41.77008,-73.93474], thn='National Historic Site parking lot, north of the house', brick='no', bcol='none', hours=NPSHOURS,
  arch='Hoppin & Koen', archw='National Register record (architects Hoppin & Koen) and Wikipedia (Sara Roosevelt commissioned the 1915 design from Hoppin & Koen of New York)'),

N('val-kill-hyde-park','Val-Kill (Eleanor Roosevelt National Historic Site)','Hyde Park','hud','landmark','standing',41.76306,-73.89889,'site','open','drive','','1924–1962',
  'Eleanor Roosevelt\'s own place, two miles east of Springwood on the Fall Kill. She built the Stone Cottage here in 1924 with her friends Nancy Cook and Marion Dickerman, and beside it a two-story building for Val-Kill Industries, which gave local farm families winter work in the old handcrafts. After 1945 the factory building became her home, the only house she ever owned, where she received family, politicians and world leaders. After her death in 1962 it was cut into rental flats and sold to developers; a public campaign saved it, and Congress made it a National Historic Site in 1977.',
  look='The stuccoed former factory, Val-Kill Cottage, beside the pond and creek, and the fieldstone Stone Cottage, now a visitor center. A 30-minute guided tour shows three first-floor rooms of the cottage (NPS); the grounds and trails can be walked.',
  hook='The furniture factory that became the only house Eleanor Roosevelt ever owned.',
  accn='National Park Service, off NY 9G (Violet Avenue), Hyde Park. The cottage is seen only by guided tour; free tickets are given out on the day at the Stone Cottage Visitor Center, with no reservations for individuals or families (NPS tour page). Hours from the NPS basic information page; the seasonal times were not given there.',
  links=[W('Eleanor Roosevelt National Historic Site'), NR('80000357','Eleanor Roosevelt National Historic Site'), L('NPS: tour Val-Kill Cottage','https://www.nps.gov/thingstodo/tour-val-kill-cottage.htm'), L('NPS: basic information','https://home.nps.gov/elro/planyourvisit/basicinfo.htm')],
  conf=None, th=None, thn=None, brick='no', bcol='maybe', hours='Grounds and trails daily except New Year\'s Day, Thanksgiving and Christmas; the cottage by guided tour only, times change by season',
  arch='Henry Toombs', archw='National Register record (architect Toombs, Henry) and the Top Cottage Register form (Toombs designed Val-Kill, 1924)'),

N('top-cottage-hyde-park','Top Cottage (Hill-Top Cottage)','Hyde Park','hud','landmark','standing',41.765,-73.88861,'site','open','drive','','1938–1945',
  'A fieldstone retreat on Dutchess Hill that Franklin D. Roosevelt designed for himself in 1938, with the architect Henry Toombs, as a place "to escape the mob" and perhaps to live in after the presidency. It was planned for his wheelchair: one level, low thresholds, everything within reach of a seated man, making it one of the earliest such buildings in the country and the first of note designed by a disabled person. He told a radio audience in his fireside chat of November 4, 1938, that his "simple cottage" was nearly done and that "once you build a house you always have it"; he received guests here too, King George VI and Queen Elizabeth among them. After fifty years in private hands it was restored and given to the National Park Service.',
  look='A one-story Dutch Colonial Revival cottage of rough fieldstone laid in wide joints, using stones from old walls on his land, with steep gable roofs and a long west porch (now enclosed) that once looked over the Hudson to the Catskills; trees now hide the view (Register form, Wikipedia). Seen on a guided tour.',
  hook='The only house a president designed for himself in a wheelchair.',
  accn='National Park Service, at the end of Potters Bend Road. Do not drive there: there is no public parking and cars risk a ticket. Tours leave from the Henry A. Wallace Visitor Center, 4079 Albany Post Road, with transport by the Park Service; times are shown when booking on Recreation.gov (its Top Cottage page). The season was not given there.',
  links=[W('Top Cottage'), NR('97001679','Top Cottage'), L('Recreation.gov: Top Cottage tour','https://www.recreation.gov/ticket/300000/ticket/321')],
  conf=None, th=[41.77008,-73.93474], thn='Tours leave from the Wallace Visitor Center at the Springwood lot (not by car)', brick='no', bcol='none', hours='Guided tours only, leaving from the Wallace Visitor Center; book on Recreation.gov, where the times are shown',
  arch='Franklin D. Roosevelt; Henry Toombs', archw='National Register record (Toombs, Henry; Roosevelt, Franklin Delano), the Register form (designed by Roosevelt with professional help from Toombs) and Wikipedia'),

N('hyde-park-railroad-station','Hyde Park Railroad Station','Hyde Park','hud','rail','standing',41.78735,-73.94654,'exact','open','drive','','1914',
  'The Hudson River Railroad opened a one-story wooden station at Hyde Park in 1851; this one dates from 1914. It was where Franklin D. Roosevelt received King George VI and Queen Elizabeth in 1939. The Hudson Valley Railroad Society restored it and keeps it as a railroad museum; it has also been in the films North by Northwest and Tootsie.',
  look='A Mission Revival station on the riverbank (style from the Register record), in a 2.5-acre town park by the Hudson. Interior not checked.',
  hook='The riverside depot where the King and Queen stepped off the train.',
  accn='Hudson Valley Railroad Society museum, 34 River Road, Hyde Park, on a town park. Visits are by appointment, by e-mail to the society (hydeparkstation.org). The main line beside it is an active railroad: keep off the tracks.',
  links=[NR('81000403','Hyde Park Railroad Station'), L('Hudson Valley Railroad Society: Hyde Park station','https://hydeparkstation.org/')],
  conf=None, th=None, thn=None, brick='?', hours='By appointment (e-mail the society)',
  arch='Warren and Wetmore', builder='Walsh Construction Co.', archw='National Register record (architects Warren & Wetmore, Walsh Construction Co.)'),

N('st-james-chapel-hyde-park','St. James\' Chapel and Bard Infant School','Hyde Park','hud','worship','standing',41.79111,-73.935,'site','view','drive','','1832–1856',
  'Two small buildings joined as one. The Greek Revival schoolhouse was built in 1832 by St. James\' rector, Samuel Roosevelt Johnson, and was the first school in Hyde Park; given to the parish, it was named the Bard Infant School after the church\'s founder, Samuel Bard, and later served as the village library, still called the Reading Room. The Carpenter Gothic chapel, begun in 1856 to patterns like Richard Upjohn\'s, held the parish\'s daily services, and its Sunday services in winter, because it could be heated and the main church could not, until heat came to the church in 1955.',
  look='A clapboard schoolhouse with a pedimented portico on square pillars (the Doric columns were replaced in the early 1900s) and a 1913 Arts and Crafts stone fireplace, joined to a board-and-batten chapel with scalloped battens, an open belfry and a triple Gothic stained glass window; inside, carved tracery divides the nave (Wikipedia). Not known to open to visitors.',
  hook='A Greek Revival schoolhouse and a heated winter chapel stuck together.',
  accn='Part of the Episcopal parish of St. James, on East Market Street (County Route 41) just east of US 9, behind the post office. Look from the street. Service times not checked.',
  links=[W('St. James Chapel (Hyde Park, New York)'), NR('93000848','Bard Infant School and St. James Chapel')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('bergh-stoutenburgh-house-hyde-park','Bergh-Stoutenburgh House','Hyde Park','hud','landmark','standing',41.78194,-73.93194,'area','view','drive','','1771–1780',
  'One of only two Dutch colonial stone houses left in Hyde Park. John Bergh built it on land inherited from his father between 1771 and 1780: it is on the map of the Albany Post Road that Robert Erskine, the Continental Army\'s surveyor-general, drew in 1778 to 1780. Jacobus Stoutenburgh II bought a hundred acres from Bergh in 1788, and it was a house until late in the 20th century, the first building in Hyde Park put on the Register on its own (1972). Since then it has been a Japanese restaurant and then a state senator\'s district office (Wikipedia).',
  look='A one-story house of uncoursed fieldstone, five bays by two, with a slate gambrel roof, brick chimneys at both ends, clapboard gables, a flat-roofed wooden porch at the door and an arched cellar door on the south (Wikipedia).',
  hook='A Revolutionary-era Dutch stone house on the Post Road.',
  accn='On US 9 opposite Mansion Drive, Hyde Park. Look from the road; its present use was not checked.',
  links=[W('Bergh–Stoutenburgh House'), NR('72000829','Bergh-Stoutenburgh House')],
  conf=None, th=None, thn=None, brick='some', hours=''),

N('new-guinea-community-site-hyde-park','New Guinea community site','Hyde Park','hud','town','traces',41.7883,-73.9269,'area','public','walk','','c1810–1865',
  'A settlement of free Black families along the Crum Elbow Creek, from before the Civil War until soon after it. Freed people settled here after New York ended slavery in 1827, and after the Fugitive Slave Law of 1850 it was a home, or a stop on the way to Canada, for people who had freed themselves; it offered owned land and safety in numbers at a time when free Black New Yorkers could be kidnapped and sold south. Primus and Elizabeth Martin were among its leaders, and digs at their home site found pottery from communal meals and tea. It faded after the war, when John Hackett bought land here for his Crum Elbow Farm.',
  look='An archaeological site: the Register list says foundations and walls survive. A William G. Pomeroy Foundation marker in the town\'s Hackett Hill Park marks the part of the site inside the park; the Dutchess County Historical Society has an online trail and video about it. What can be seen on the ground was not checked.',
  hook='The free Black settlement on the Crum Elbow, now a park and a dig.',
  accn='Partly in Hackett Hill Park, a Town of Hyde Park park off East Market Street; part of the site lies outside the park. Keep to the park, and do not dig or collect. Park hours not checked.',
  links=[W('New Guinea Community Site'), L('Dutchess County Historical Society: Bright Spark in Freedom\'s Pursuit','https://dchsny.org/newguinea/')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('crum-elbow-meeting-house-east-park','Crum Elbow Meeting House and Cemetery','East Park','hud','worship','standing',41.80505,-73.86618,'site','view','drive','','1797',
  'A Quaker meeting house built in 1797 and enlarged about 1810, among the farms east of Hyde Park. The Friends\' burying ground around it has plain markers from about 1797 to 1890. The Dutchess County Historical Society counts it among the neighbours of the New Guinea settlement of free Black families nearby.',
  look='A two-story frame meeting house, painted white, with weatherboard siding and a gently pitched gable roof, in its rural graveyard of plain Quaker stones (Wikipedia). Interior not checked.',
  hook='A plain 1797 Quaker meeting house and its plain stones.',
  accn='On Quaker Lane, East Park, in the town of Hyde Park. Look from the lane; whether it opens for meetings or visitors was not checked.',
  links=[W('Crum Elbow Meeting House and Cemetery'), NR('89000302','Crum Elbow Meeting House and Cemetery')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('oblong-friends-meeting-house-pawling','Oblong Friends Meeting House','Quaker Hill, Pawling','midh','worship','standing',41.57944,-73.54222,'site','open','drive','','1764',
  'Quakers settled Quaker Hill in the 1730s and built their first meeting house across the road in 1742; this larger one, "a framed house of timber" 45 by 40 feet, followed in 1764, built by Benjamin Sherman, a Quaker Hill carpenter. In 1767 the meeting asked whether holding a person in slavery was "consistent with the Christian spirit", and in 1776 it resolved to take no money or service from members who held slaves, the first American Quaker group to do so (Register list). In 1778 and 1779, with part of the Continental Army camped in the hills, Washington\'s officers used it as a military hospital. The meeting was laid down in 1885, and the Historical Society of Quaker Hill and Pawling has kept it since 1936.',
  look='A two-story shingled meeting house, five bays by two, with two front doors, one for men and one for women, and sliding panels inside to divide them (Wikipedia). The Orthodox Friends\' meeting house of 1831, 200 feet to the northwest, is now a private house.',
  hook='Where Quakers refused slaveholders\' money in 1776, and Washington\'s army nursed its sick.',
  accn='Historical Society of Quaker Hill and Pawling, on the north side of Meeting House Road about 100 m from Quaker Hill Road. Open by appointment only, with a donation for admission; ask through the society\'s page.',
  links=[W('Oblong Friends Meeting House'), NR('73001182','Oblong Friends Meetinghouse'), L('Historical Society of Quaker Hill and Pawling: Oblong Friends Meeting House','https://www.pawlinghistory.org/oblong-friends-meeting-house.html')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='By appointment only (Historical Society of Quaker Hill and Pawling)',
  builder='Benjamin Sherman', archw='Wikipedia: Benjamin Sherman, carpenter of Quaker Hill, is credited with building the 1764 meeting house'),

N('akin-free-library-pawling','Akin Free Library','Quaker Hill, Pawling','midh','civic','standing',41.55889,-73.54917,'site','open','drive','','1898–1908',
  'A gift to Quaker Hill from Albert J. Akin (1803–1903), a Quaker who founded the Bank of Pawling and the Mizzentop Hotel on the hill. John A. Wood designed it, and it was built between 1898 and 1908. It is still the hamlet\'s library, with the historical society\'s museum upstairs and the Olive Gunnison Natural History Museum in the basement.',
  look='An eclectic Victorian stone building, T-shaped on a raised basement, with a three-story clock tower in the middle, an entrance portico, a bracketed copper cornice and a standing-seam copper roof. Inside: the library on the main floor; upstairs Quaker clothing, tools, art, bowling pins from the Mizzentop Hotel and the old Quaker Hill post office window; downstairs some 200 mounted birds, rocks and minerals, and a shrunken human head (Wikipedia).',
  hook='A Quaker banker\'s stone library with a shrunken head in the basement.',
  accn='97 Quaker Hill Road, Pawling. Library and museum hours were not read on a page of their own; a tourism listing says the historical society\'s museum is seen by appointment.',
  links=[W('Akin Free Library'), NR('91001726','Akin Free Library')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='?',
  arch='John A. Wood', archw='National Register record (architect Wood, John A.) and Wikipedia'),

N('murphy-grist-mill-poughquag','Murphy Grist Mill (the Old Mill)','Poughquag, Beekman','midh','industry','standing',41.61083,-73.7025,'area','view','drive','','1889–c1940',
  'Robert Livingston built a grist mill on this creek (Whaley Creek, once Bush Creek) in 1749, and a mill stood here for nearly two hundred years. The old Doughty Mill burned in August 1887, locals said by arson, and Theodore Mowatt built this one on its foundations by December 1889. William A. Murphy, Beekman\'s Republican town clerk, bought it in 1898; in 1909 Franklin D. Roosevelt, running for the State Senate, gave a speech from its porch. It ground until about 1940, belonged to Franklin D. Roosevelt Jr. from 1949, and was given to the Town of Beekman in the 1980s, which has been restoring it as a community space and small museum.',
  look='A two-story front-gabled frame mill with drop siding, a slate roof, a hayloft door and a hipped porch, on a stone and concrete foundation; the milling machinery is gone. Beside it on the creek: a modern wheel and display, sections of the old stone dam on both banks, and a bridge on old stone abutments (Register form, 2015).',
  hook='The mill porch where Roosevelt made one of his first campaign speeches.',
  accn='Town of Beekman, 138 Beekman Poughquag Road at Mill Road, Poughquag. Look from the roads; open days were not checked.',
  links=[W('Murphy Grist Mill'), NR('15000230','Murphy Grist Mill'), L('National Register form: Murphy Grist Mill','https://npgallery.nps.gov/GetAsset/6802b93d-80c3-4a57-b329-0733b5aee991')],
  conf=None, th=None, thn=None, brick='some', hours=''),

N('beekman-meeting-house-ruin-lagrangeville','Beekman Meeting House ruin and Friends\' Cemetery','LaGrangeville','midh','worship','ruins',41.63361,-73.76639,'site','view','drive','','1809',
  'Quakers of the Oswego meeting who lived in the town of Beekman formed their own meeting just before 1800 and built this meeting house in 1809, a long building with a full porch and a sliding partition inside. After the split of 1828 it was one of only two meetings in the county to go Orthodox. When the meeting died out in the early 20th century it was a Grange hall for a time, and then stood empty for decades and fell in.',
  look='Wikipedia describes only the north service wing still standing, a small clapboard shed-roofed frame with its kitchen doorways open to the air, and scattered timbers where the rest stood; whether that wing still stands was not checked. The small Quaker graveyard, with stones from the mid-1800s, is 600 feet southeast on the other side of Pulling Road, reached by a path between two houses.',
  hook='A collapsed Orthodox Quaker meeting house in the woods.',
  accn='On an overgrown lot at Emans Road and Pulling Road, LaGrangeville, among houses; owner not checked. Look from the road and do not go into the ruin.',
  links=[W('Beekman Meeting House and Friends\' Cemetery'), NR('89000303','Beekman Meeting House and Friends\' Cemetery')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('rokeby-barrytown','Rokeby (La Bergerie)','Barrytown, Red Hook','hud','inst','standing',41.98778,-73.92444,'area','view','drive','','1811–1895',
  'General John Armstrong Jr., later Madison\'s Secretary of War, began the house in 1811 and called it La Bergerie, "the sheepfold", for the Merino sheep Napoleon had given him; blamed for the burning of Washington in 1814, he retired here to finish it. His daughter married William Backhouse Astor, who bought it in 1836, enlarged it to 48 rooms with a tower and mansard roof, and renamed it Rokeby after Walter Scott\'s poem. It then raised the "Astor orphans", the ten Chanler children, and still belongs to their descendants, the Aldrich family; Alexandra Aldrich\'s memoir The Astor Orphan is set here.',
  look='A Federal house of 1811 to 1815 grown in the 1850s into a brick-and-brownstone mansion with a half-octagon tower, a Gothic Revival library, a Palladian window, a columned veranda, and a drawing room enlarged by Stanford White in 1895; barns, a brick stable by McKim, Mead and White, a gatehouse and a private dock stand on the grounds (Wikipedia). Private.',
  hook='Napoleon\'s sheep, the Astor orphans and a family that never left.',
  accn='A private estate of the Aldrich family, between River Road and the Hudson south of Barrytown, home to artists and an organic farm. Not open: look only from River Road, from which little of the house can be seen.',
  links=[W('Rokeby (Barrytown, New York)'), NR('75001181','Rokeby')],
  conf=None, th=None, thn=None, brick='?', hours='',
  ),

N('hendrick-martin-house-red-hook','Hendrick Martin House','Red Hook','hud','landmark','standing',42.00472,-73.87417,'site','view','drive','','c1750–c1810',
  'A stone house built in two phases in the middle and late 1700s just north of Red Hook village, named for Hendrick Martin, a second-generation Palatine German who settled here, though he may not have been its first owner; its owners claim it is the oldest house in the town. Its older parts follow German building ways, rarer among the Hudson Valley\'s stone houses than Dutch ones. It left the Martins\' hands in the 19th century, and recent owners have restored it.',
  look='A one-and-a-half-story house of local rubblestone with two-foot walls and big quoins, five bays long, built into a slope so the basement shows at the back, with a clapboarded front addition, three dormers, two brick chimneys and a south gable of brick in Flemish bond; a seam in the stone shows where the first house ended (Wikipedia). A Dutch barn stands at the end of the lane.',
  hook='A Palatine German stone house, maybe the oldest in Red Hook.',
  accn='A private home at 65 Willowbrook Lane, an unpaved lane off North Broadway (US 9). The house stands back behind trees; look from the lane and do not go onto the property.',
  links=[W('Hendrick Martin House'), NR('07000776','Martin, Hendrick, House')],
  conf=None, th=None, thn=None, brick='some', hours=''),

N('st-pauls-lutheran-red-hook','St. Paul\'s (Zion\'s) Evangelical Lutheran Church','Red Hook','hud','worship','standing',41.99167,-73.87806,'site','view','drive','','1890',
  'The congregation began as the Zion German Reformed Church of Palatine settlers, came to this lot in 1802, lost its frame church in a storm in 1834, rebuilt in stone, and turned Lutheran in 1846 when it could not find a Reformed pastor. The stone church was taken down in 1889 and the present one, by the New York City architect Lawrence B. Valk, opened in 1890 at a cost of $18,650. The congregation still holds weekly services, now as part of the Lutheran Parish of Northern Dutchess.',
  look='A Romanesque Revival brick church with a big rose window of quatrefoil tracery, sandstone arches, a bell tower with a broach top and a copper-roofed stair turret. Inside: sail vaults on corbels and pews in a semicircle on a sloping floor, on the Akron plan. Beside it a Queen Anne parsonage, a Victorian Gothic parish hall and the old saltbox caretaker\'s house; the cemetery behind has stones from 1813, and one zinc marker (Wikipedia).',
  hook='A city architect\'s Romanesque church on a Palatine village street.',
  accn='57 South Broadway (US 9), Red Hook, just south of the village centre. Look from the street and the cemetery lanes. Service times not checked.',
  links=[W('St. Paul\'s (Zion\'s) Evangelical Lutheran Church'), NR('98001065','St. Paul\'s (Zion\'s) Evangelical Lutheran Church')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Lawrence B. Valk and Son', archw='National Register record (Valk, Lawrence B., and Son) and Wikipedia (designed by New York City architect Lawrence B. Valk)'),

N('warren-lodge-32-schultzville','Warren Lodge No. 32 (Masonic hall)','Schultzville, Clinton','midh','civic','standing',41.88361,-73.80417,'area','view','drive','','1865',
  'The oldest Masonic lodge in Dutchess County, chartered in 1807 by DeWitt Clinton as Grand Master and first meeting at Millerton. Theodore Schultz left it land and $2,000 for a hall when he died in 1862, and this one went up in 1865. It is New York\'s last "Moon Lodge", meeting on the Thursday before each full moon instead of on a set date. The lodge sold the hall to the Town of Clinton Historical Society in 1999; the town took it in 2011 and moved it down Centre Road, and the lodge still meets there.',
  look='A two-story Italianate frame hall with a hexagonal cupola; social hall downstairs, lodge room upstairs (Wikipedia). Its early 1900s rear addition was taken off in the move.',
  hook='The last lodge in New York that meets by the moon.',
  accn='Town of Clinton property at 1215 Centre Road, Schultzville. Look from the road; the lodge room is used for meetings.',
  links=[W('Warren Lodge No. 32'), NR('07000491','Warren Masonic Lodge #32')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),
]

PIN_NOTES={
 'springwood-fdr-home-hyde-park':'Wikipedia infobox coordinate; it falls on the house on the aerial. Parking is the mapped lot on park land north of the house.',
 'val-kill-hyde-park':'Wikipedia infobox coordinate; it falls on the lawn among the Val-Kill buildings by the pond, which cottage is which was not told apart.',
 'top-cottage-hyde-park':'Wikipedia infobox coordinate, in woods near the end of a lane with a building about 120 m north; kept as site.',
 'hyde-park-railroad-station':'The Wikipedia list coordinate fell on the tracks; moved about 30 m onto the red-roofed station building beside them seen on the aerial.',
 'st-james-chapel-hyde-park':'Wikipedia infobox coordinate, on a small building behind the post office block east of US 9.',
 'bergh-stoutenburgh-house-hyde-park':'Wikipedia infobox coordinate, which falls in a shopping-plaza parking lot east of US 9; the house is said to be on US 9 opposite Mansion Drive and could not be picked out, so the pin is an area.',
 'new-guinea-community-site-hyde-park':'Coordinate from Wikipedia, in the woods of Hackett Hill Park; the site is spread out and only partly in the park, so the pin is an area.',
 'crum-elbow-meeting-house-east-park':'The Wikipedia coordinate fell on Quaker Lane; moved about 40 m east onto the building beside the lane, with a graveyard of small stones south of it on the aerial.',
 'oblong-friends-meeting-house-pawling':'Wikipedia infobox coordinate, on a building north of Meeting House Road.',
 'akin-free-library-pawling':'Wikipedia infobox coordinate, on the large building on Quaker Hill Road.',
 'murphy-grist-mill-poughquag':'Wikipedia infobox coordinate, which falls on a townhouse group west of Whaley Creek; the mill at Beekman Poughquag Road and Mill Road could not be picked out, so the pin is an area.',
 'beekman-meeting-house-ruin-lagrangeville':'Wikipedia infobox coordinate, in woods at the corner of two roads; no ruin can be seen on the leaf-off aerial.',
 'rokeby-barrytown':'Wikipedia infobox coordinate, on a lawn west of a group of estate buildings; which is the house was not told apart, so the pin is an area.',
 'hendrick-martin-house-red-hook':'Wikipedia infobox coordinate, at a bend of the lane beside a house among trees.',
 'st-pauls-lutheran-red-hook':'Wikipedia infobox coordinate, at the front of the cemetery behind the church row on South Broadway.',
 'warren-lodge-32-schultzville':'Wikipedia infobox coordinate, on a loop drive with small buildings off Centre Road; it may be the hall\'s spot before its 2011 move, so the pin is an area.',
}
