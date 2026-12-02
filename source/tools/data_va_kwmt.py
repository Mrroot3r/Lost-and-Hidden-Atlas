# December 2, 2026: Virginia, King William County (Virginia had 104 places, the fewest of any state or province nobody else
# held; claimed with tools/choose.py --thinnest). Thirteen places between the Pamunkey and Mattaponi rivers: the oldest
# courthouse still in use, two brick churches of the 1730s, five colonial and Federal plantation houses, a Rosenwald school,
# a church of the 1870s and a state forest built round an old farmstead.
# Sources read in this session: Wikipedia articles (tools/wiki_raw.py), the Virginia Department of Historic Resources'
# register pages (dhr.virginia.gov/historic-registers/), the National Park Service's Register records, the Virginia
# Department of Forestry (Zoar State Forest) and the Virginia Association of Counties. Nothing was checked on the ground.
# Most of the houses are private homes: they are marked view-only and nothing about them was seen from inside.
from data_b import N
from data_ma import W
BATCH={'key':'va_kwmt','label':'Virginia: King William County','added':'2026-12-02 07:28'}

PLACES=[
N('king-william-courthouse','King William County Courthouse (1725)','King William','va','civic','standing',37.68764,-77.01317,'site','view','drive','','1725',
  'Built in 1725–26 and called the oldest courthouse in the United States still in use. It is a one-storey T-shaped building of brick laid in Flemish bond, with glazed headers and rubbed-brick corners and arches, and an arcaded front of five arches modelled on the arcade of the first Capitol in Williamsburg. In 1840 it was enlarged and a brick wall was built round the court green to keep out wandering livestock. A newer courthouse behind it now does most of the county\'s court work, but hearings are still held in the old building. The state register calls it the best preserved of Virginia\'s eleven colonial court buildings.',
  'The arcaded brick front and the 19th-century brick wall round the green, in a rural setting well away from any town. The 1840 enlargement is part of what stands. Interior not checked.',
  'The oldest courthouse still holding court.',
  'A county building at 227 Courthouse Lane (Horse Landing Road), King William. No visiting hours were found: the old courthouse is used for hearings, so go to look at the outside and the green, and ask at the county offices before expecting to enter.',
  [W('King William County Courthouse'),['Virginia Department of Historic Resources: King William County Court House','https://www.dhr.virginia.gov/historic-registers/050-0038'],['Virginia Association of Counties: the historic courthouse','https://www.vaco.org/county-connections/visit-king-william-county-and-the-king-william-county-historic-courthouse/']],
  brick='yes',bcol='red'),

N('st-johns-church-sweet-hall','St. John\'s Church (Sweet Hall)','Sweet Hall','va','worship','standing',37.61611,-76.92139,'site','view','drive','cemeteries','1734',
  'A one-storey, T-shaped brick church of 1734, about 50 by 20 feet with a wing 24 feet wide. It is the only colonial church in King William County still in Episcopal hands. Carter Braxton, who signed the Declaration of Independence, worshipped here regularly. It was recorded by the Historic American Buildings Survey and listed on the National Register in 1973.',
  'A small colonial brick church in the Colonial style on Route 30 north of Sweet Hall. The Wikipedia and Park Service entries give no detail of its interior or its brickwork; interior not checked.',
  '',
  'A working Episcopal church. No service times were found in this research, so the access is given as view from the road; call the parish before expecting to go in. Parking was not checked.',
  [W('St. John\'s Church (Sweet Hall, Virginia)'),['National Park Service: National Register record 73002214','https://npgallery.nps.gov/AssetDetail/NRIS/73002214']],
  brick='?'),

N('mangohick-church','Mangohick Church','Mangohick','va','worship','standing',37.80788,-77.27169,'site','view','drive','cemeteries','c. 1730–1732',
  'Built about 1730–32 as a chapel of ease for St. Margaret\'s Parish, and soon the upper church of St. David\'s Parish. William Byrd II rode past in 1732 and wrote of the "New Brick Church" in his journal. After the Revolution it stood open to any denomination, and General Grant pitched his tent near it on May 27, 1864 on the way to Cold Harbor. Since the late 19th century it has been the church of an African American Baptist congregation. A brick building about 61 by 21 feet, with a steep gable roof, English bond below the water table and Flemish above. Its bricks are said to have been shipped from England.',
  'The brick walls and steep roof of a plain colonial chapel, and inside the original gallery and a raised chancel with a single pulpit. The tongue-and-groove boards inside are of the late 19th century, the sash windows date from 1980 and the rear office wing is modern.',
  'A colonial chapel where Grant camped.',
  'Home of a working Baptist congregation. No service times were found in this research, so view from the road; ask the congregation before going in. Parking was not checked.',
  [W('Mangohick Church'),['Virginia Department of Historic Resources: Mangohick Church','https://www.dhr.virginia.gov/historic-registers/050-0041/']],
  brick='?'),

N('chelsea-king-william','Chelsea (Bernard Moore\'s house)','West Point','va','landmark','standing',37.59906,-76.82742,'area','view','drive','','1709 or after 1742',
  'A brick plantation house on the Mattaponi River with fully panelled principal rooms; its stair passage is one of the few rooms in Virginia panelled in walnut. Tradition says Augustine Moore built it in 1709; the state register thinks its style points to his son Bernard Moore after he inherited the land in 1742. Its gambrel-roofed wing was probably added before 1766. Governor Alexander Spotswood and his "Knights of the Golden Horseshoe" set out from here in 1716 to cross the Blue Ridge, Thomas Jefferson attended a friend\'s wedding here in 1764, and Lafayette used it as headquarters in 1781.',
  'A two-storey brick main block with a hipped roof and a one-and-a-half-storey gambrel-roofed rear wing, with outstanding brickwork and early outbuildings in an isolated setting. Interior not seen.',
  '',
  'Private home; the state register notes that listed houses are not open to the public. The pin is the Register\'s point and may not be exact; look from the public road only.',
  [W('Chelsea (West Point, Virginia)'),['Virginia Department of Historic Resources: Chelsea','https://www.dhr.virginia.gov/historic-registers/050-0012/']],
  brick='?'),

N('elsing-green','Elsing Green','Tunstall','va','landmark','standing',37.60222,-77.05111,'site','view','drive','','before 1690; house c. 1715–1758',
  'A National Historic Landmark on the Pamunkey River. The oldest part is a brick hunting lodge built before 1690 for Colonel John West, now the east wing. Colonel William Dandridge named the place after his home parish and built a house here between 1715 and 1720, and Carter Braxton, a signer of the Declaration of Independence, bought it about 1753 and probably built the great U-shaped house (a plaque gives 1758). The house burned in the early 19th century but its brick walls survived, and it was rebuilt within them. The architect Edward F. Sinnott restored the roof pitch and woodwork in the 1930s. The Lafferty family have farmed it as a wildlife preserve since 1949.',
  'A large U-shaped Flemish-bond brick house with a detached east building (the old lodge) and a west kitchen. The state register calls it one of the state\'s most impressive Tidewater plantations. Interior not seen.',
  '',
  'Private, owned by a family foundation, with preservation easements; not open to the public and no hunting is allowed on the grounds. No public view from a road was found, so do not go in. Pin is the Register\'s point.',
  [W('Elsing Green'),['Virginia Department of Historic Resources: Elsing Green','https://www.dhr.virginia.gov/historic-registers/050-0022/']],
  brick='?'),

N('windsor-shades','Windsor Shades (Ruffin\'s Ferry tavern)','Sweet Hall','va','landmark','standing',37.57075,-76.91058,'site','view','drive','','c. 1750–1794',
  'A planter\'s house with a gambrel roof, said to have been a ferry tavern: Captain Thomas Dansie started a ferry here in 1754, which ran until a bridge opened at West Point in 1927. George Washington used it on his road to Williamsburg, Lafayette crossed with 4,500 troops in August 1781, and Washington and Rochambeau crossed here on September 13, 1781 on their way to Yorktown. Because King William\'s early records burned, the date is uncertain: Wikipedia says built about 1750, the state register says the third quarter of the 18th century, the Park Service record gives 1785 and Wikipedia\'s category says 1794. Wikipedia says the estate was sold to the Pamunkey Indian Tribe in May 2026.',
  'A story-and-a-half frame house on a stone and brick basement, with a massive Flemish-bond brick chimney at the east end holding five fireplaces, one of the largest cooking hearths in Tidewater Virginia, in the basement tavern room. Inside, a Georgian stair and a panelled parlour. Two wings were added in 1999. The site may be that of the Pamunkey village Kupkipcok on John Smith\'s 1609 map.',
  '',
  'Private. Wikipedia reports a May 2026 sale to the Pamunkey Indian Tribe; nothing about visiting was found. Look from the road only if one is public.',
  [W('Windsor Shades'),['Virginia Department of Historic Resources: Windsor Shades','https://www.dhr.virginia.gov/historic-registers/050-0070/'],['National Park Service: National Register record 78003025','https://npgallery.nps.gov/AssetDetail/NRIS/78003025']],
  brick='some'),

N('seven-springs-king-william','Seven Springs','Enfield','va','landmark','standing',37.74654,-77.23143,'area','view','drive','','c. 1725–1740',
  'A small brick manor house built probably for Captain George Dabney, King William\'s first justice of the peace, who died in 1729, on land granted to the family in 1701. It stayed with the Dabneys until 1802, then passed to the Pullers and Atkinsons until 1940. After years of neglect it was bought in 1967 and restored with help from Colonial Williamsburg. The state register calls it one of the state\'s most fetching works of colonial architecture.',
  'An unusual square plan with a centre chimney, a jerkinhead roof, glazed-brick raking courses and gauged-brick arches; inside, a walnut stair, panelled doors and rare foliated hinges survive from the 1700s, though the house was remodelled in the early 19th century. A compound of offices, barns and carriage houses now joins it. Interior not seen.',
  '',
  'Private, with a state preservation easement; not open to the public. Pin is the Register\'s point.',
  [W('Seven Springs (Enfield, Virginia)'),['Virginia Department of Historic Resources: Seven Springs','https://www.dhr.virginia.gov/historic-registers/050-0064/']],
  brick='?'),

N('mount-columbia-king-william','Mount Columbia','Manquin','va','landmark','standing',37.71356,-77.18649,'site','view','drive','','c. 1790–1835',
  'A two-part brick house on one of the highest points in the county, on land that began as part of the William and Mary college\'s holdings. The back section, a single room built about 1790 for Gideon Bosher, is the sort of home a moderate inland planter had; his son William added the Federal front about 1835, perhaps with the Governor\'s Mansion in Richmond in mind, since the builders of that mansion were relatives and neighbours.',
  'A two-storey five-bay Federal brick front with a single-pile, central-hall plan, a separate brick kitchen, a family cemetery and the traces of a formal garden. Interior not seen.',
  '',
  'Private, with a state preservation easement; not open to the public. Pin is the Register\'s point.',
  [W('Mount Columbia (Manquin, Virginia)'),['Virginia Department of Historic Resources: Mount Columbia','https://www.dhr.virginia.gov/historic-registers/050-0049/']],
  brick='?'),

N('burlington-aylett','Burlington (the Gwathmey plantation)','Aylett','va','landmark','standing',37.84444,-77.14389,'site','view','drive','cemeteries','1842, with a colonial wing',
  'A 700-acre plantation on the Mattaponi River held by the Gwathmey family from the mid-18th century. Dr. William Gwathmey built the stuccoed brick Classical Revival house in 1842; its rear wing is part of a colonial frame house of the Burwell family, with its original Georgian stair and woodwork. The land was probably first used by the Mattaponi people.',
  'The stuccoed house on a small plateau with wide views, a 19th-century boxwood garden, an early smokehouse, the Gwathmey family cemetery inside a brick wall, and an early frame barn that was the first meetinghouse of Beulah Baptist Church. Interior not seen.',
  '',
  'Private, with a state preservation easement; not open to the public. Pin is the Register\'s point.',
  [W('Burlington (Aylett, Virginia)'),['Virginia Department of Historic Resources: Burlington','https://www.dhr.virginia.gov/historic-registers/050-0010/']],
  brick='no',bcol='painted'),

N('horn-quarter','Horn Quarter','Manquin','va','landmark','standing',37.77611,-77.31167,'site','view','drive','','1829–1830',
  'A Federal mansion built in 1829–30 for George Taylor, son of the agricultural reformer John Taylor of Caroline County. The state register says it has few equals among Virginia\'s Federal houses and ranks it with Hampstead, Magnolia Grange and Upper Brandon, which probably share craftsmen working from Asher Benjamin\'s pattern book of 1806.',
  'A two-storey brick house with a pedimented portico of paired stuccoed Roman Doric columns, and inside a spiral stair rising from the basement to the attic, plaster ceiling medallions and cornices. Formally arranged outbuildings and the remains of terraced gardens survive.',
  '',
  'Private; not open to the public. Pin is the Register\'s point.',
  [W('Horn Quarter'),['Virginia Department of Historic Resources: Horn Quarter','https://www.dhr.virginia.gov/historic-registers/050-0032/']],
  brick='?'),

N('lanesville-christadelphian-church','Lanesville Christadelphian Church','King William','va','worship','standing',37.61439,-76.97878,'site','ask','drive','','c. 1875',
  'A plain country church built about 1875 by followers of Dr. John Thomas, the Englishman who founded the Christadelphians in the 1840s; after the Civil War he stayed at their meetinghouse Zion, which grew to more than 60 members. The congregation had dissolved by 1964. The King William Historical Society took over the deed in 2016, stabilised the building, replaced some siding and added power and heating. Listed on the National Register in 2019.',
  'A rectangular frame building with large windows and a gently arched ceiling; inside, the original wood floor, wainscoting, window and door trim, light fittings and wood pews survive in one open room.',
  'A tiny 1870s meetinghouse of an English sect.',
  'Owned by the King William Historical Society, at 7442 Mount Olive Cohoke Road. No opening times were found on the society\'s page, so ask the society before visiting. Parking was not checked.',
  [W('Lanesville Christadelphian Church'),['Virginia Department of Historic Resources: Lanesville Christadelphian Church','https://www.dhr.virginia.gov/historic-registers/050-0150/'],['King William Historical Society','https://kingwilliamhistory.org/']],
  brick='no',bcol='none'),

N('king-william-training-school','King William Training School (Rosenwald school)','King William','va','civic','standing',37.69743,-77.03602,'area','view','drive','','1922–1923',
  'A school for Black children built with money from the Julius Rosenwald Fund, which gave a plan and $1,100; the Black community raised $7,900 and the county gave $100. It grew from a two-room school of 1902 that the Rev. Samuel B. Holmes persuaded the Pamunkey Baptist Association to build. It taught grades 1 to 9, then to grade 12 from 1946, and stopped teaching in 1962, when the association bought it as a recreation centre for older people. It is the county\'s largest Rosenwald school.',
  'The four-room school and a home economics building, plus two ruins: the shop building and the girls\' privy. Interior not seen.',
  'The county\'s biggest Rosenwald school, raised by its own community.',
  'The association\'s present use and opening times were not checked: view from the road and do not enter. Pin is the Register\'s point.',
  [W('King William Training School'),['Virginia Department of Historic Resources: King William Training School','https://www.dhr.virginia.gov/historic-registers/050-5010/']],
  brick='?'),

N('zoar-state-forest','Zoar State Forest (the Pollard farmstead)','Aylett','va','inst','standing',37.79541,-77.1147,'area','public','walk','','1782–1901',
  'The 378-acre forest was given to the Virginia Department of Forestry in 1987 in memory of the Pollard family, who lived here for 200 years from 1782, when Robert Pollard acquired "Mount Zoar"; he and his successors were clerks of the county court for 75 years. The farmstead, listed on the National Register in 2007, has a Queen Anne frame house of 1901 built after an earlier farmhouse burned, and its 19th-century outbuildings.',
  'The 1901 house (now the forestry office), a smokehouse, kitchen, dairy, corn crib and barn, and the Pollard family cemetery, 218 feet north of the house inside a brick wall with a wrought-iron gate. The northern unit has a nature trail and a canoe launch above the Mattaponi floodplain. Walking bridges and steps on the creek side need repair.',
  '',
  'Owned by the Virginia Department of Forestry. Open daily from dawn to dusk (the department\'s page, read December 2, 2026). Small parking areas at the forestry office, 4445 Upshaw Road, and 1.75 miles west of Aylett on Route 600 (River Road); no toilets. Herring Creek is the boundary: do not cross to private land.',
  [W('Zoar State Forest'),W('Zoar (Aylett, Virginia)'),['Virginia Department of Forestry: Zoar State Forest','https://dof.virginia.gov/education-and-recreation/state-forests/virginia-state-forests/zoar-state-forest']],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'king-william-courthouse':'Moved onto the walled court green and brick courthouse seen on the aerial; the Wikipedia coordinate was about 50 m north, in trees.',
 'st-johns-church-sweet-hall':'Wikipedia coordinate for the church; checked on the aerial.',
 'mangohick-church':'Moved onto the church building seen on the aerial, beside its car park and graveyard; the Wikipedia coordinate was on the car park.',
 'chelsea-king-william':'The National Register point falls in a ploughed field. The pin is on the group of farm buildings by the river on the aerial, about 290 m away, which could not be confirmed as Chelsea: treat it as the area.',
 'elsing-green':'National Register point, checked on the aerial.',
 'windsor-shades':'Moved about 100 m west onto the house seen on the aerial above the river bank; the Wikipedia coordinate was in trees.',
 'seven-springs-king-william':'The National Register point falls in trees. The pin is on a house with a drive and outbuildings in a clearing about 230 m west on the aerial, which fits the description of a house with a group of farm buildings but was not confirmed.',
 'mount-columbia-king-william':'Moved onto the house and brick outbuildings seen on the aerial; the National Register point was in a field about 90 m north.',
 'burlington-aylett':'National Register point, checked on the aerial.',
 'horn-quarter':'National Register point, checked on the aerial.',
 'lanesville-christadelphian-church':'National Register point, checked on the aerial.',
 'king-william-training-school':'National Register point, which falls in woods; the school buildings could not be told apart on the aerial, so the pin marks the area.',
 'zoar-state-forest':'National Register point, which falls in woods; the 1901 house (the forestry office on Upshaw Road) could not be told apart on the aerial, so the pin marks the area.',
}
