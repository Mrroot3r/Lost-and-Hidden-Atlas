# December 4, 2026: a second scatter across Alabama, the thinnest ground on the map. Eleven places in six counties
# (Marshall, Walker, Hale, Perry, Colbert, Madison), taken from National Register listings the Atlas did not have.
# Sources read in this session: the National Register record and nomination form of each listing (tools/form.py);
# Wikipedia articles (tools/wiki_raw.py). No page of an owner or manager was read, so no hours are given anywhere and
# every house is treated as private unless a source says otherwise. Interiors were not visited by any source.
# Red brick: 'yes' only where a form or article says red brick (Julia Street church, Saratoga Victory Mill, Kenworthy Hall);
# 'no' where the form says wood or board and batten (Boshell's Mill, Stephenson House) or a photograph shows wood siding (Albertville Depot); '?' for the rest.
from data_b import N
from data_ma import W
BATCH={'key':'al_wvdq','label':'Alabama: a second scatter (Marshall, Walker, Hale, Perry, Colbert and Madison counties)','added':'2026-12-04 00:31'}

def NR(n,label):
    return ['National Register of Historic Places record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
NOPARK=' Parking was not checked on the ground.'

PLACES=[
N('boshells-mill-townley','Boshell\'s Mill','Townley','al','industry','ruins',33.85472,-87.4475,'site','view','drive','burned','1885–1986',
  'W. R. Boshell brought a steam sawmill to Lost Creek in 1885, mostly to cut railroad trestle timbers for the Frisco line. He added a stone dam in 1901 to 1902, which turned the sawmill to water power, and a gristmill across the creek in 1903. The Boshell family ran the mills until 1963. The National Register form of 1975 called them the only known saw and grist mill pair in northern Alabama and said both buildings stood empty and in disrepair; fires destroyed the sawmill in 1976 and the gristmill in 1986.',
  'The 1975 form describes a sandstone dam about 20 feet high, taken from the creek bed, with both mill buildings standing on stone piers. Wikipedia says the stone piers and the dam still remain. Whether anything else is left was not checked.',
  'A saw and grist mill pair on one creek: the buildings burned, the dam and piers did not.',
  'Alabama Highway 124, in the Cedron community north-east of Townley. The 1975 form lists the owner as the Boshell Estate; the present owner and any public access were not checked, so treat it as private and look only from a public road.'+NOPARK,
  [W('Boshell\'s Mill'),NR('75000329','Boshell\'s Mill')],brick='no',hours='?',builder='W. R. Boshell',archw='National Register record (builder W. R. Boshell)'),
N('albertville-depot-al','Albertville Depot','Albertville','al','rail','standing',34.26655,-86.20606,'exact','view','walk','stations','1892',
  'The Nashville, Chattanooga and St. Louis Railroad finished its line from Guntersville to Gadsden in 1892, and the first official run, on October 3 of that year, stopped in Albertville. The depot was put up that year. Fires in 1905 and a tornado in 1908 left it the only business building of the 1890s still standing in the town. The 1975 Register form says it was threatened with demolition and that local people wanted to restore it.',
  'A long freight depot, 112 by 40 feet, with yellow wooden siding and bracketed eaves (a Commons photograph), divided into two offices and a large warehouse room (Wikipedia). It was renovated in the mid-1990s as a senior center, and an old L&N caboose beside it holds the Albertville Museum. The form says the changes to the building had been minor: paint and electricity. Interior not checked.',
  'The one building in town that a tornado and two fires left standing.',
  'Owned by the City of Albertville in 1975 and now used as a senior center (Wikipedia); hours of the center and the caboose museum were not checked, so go in only if you find it open.'+NOPARK,
  [W('Albertville station (Alabama)'),NR('75000320','Albertville Depot')],brick='no',bcol='none',hours='?'),
N('saratoga-victory-mill-guntersville','Saratoga Victory Mill (Guntersville Mill)','Guntersville','al','industry','standing',34.33986,-86.30919,'exact','view','walk','','1928',
  'A New York cotton firm, Saratoga Victory Mills of Victory, Saratoga County, moved its work to Guntersville in 1928, part of the shift of northern textile mills to the South in the 1920s. The firm Robert and Company designed the mill, which made cotton linings. It has also been called the Guntersville Mill and the Standard-Coosa-Thatcher Mill. Listed on the National Register in 1984.',
  'A two-story solid red brick mill with the mortar tinted to match, brick pilasters between big multi-paned windows, a square brick elevator tower and a projecting brick stair tower at the front, with a row of single-story cotton warehouses behind. The form says the windows were blocked from the inside, not bricked up, so the facade is whole. The north end wall was rebuilt in concrete block before 1968. What the mill is used for now was not checked.',
  'A New York mill moved south, in brick, with its windows blocked from inside.',
  'A private industrial property on Gunter Avenue; its present owner and use were not checked, so look from the public street.'+NOPARK,
  [W('Saratoga Victory Mill'),NR('84000659','Saratoga Victory Mill')],brick='yes',bcol='red',arch='Robert and Company',archw='National Register record (listed architect Robert & Co.)'),
N('julia-street-umc-boaz','Julia Street Memorial United Methodist Church','Boaz','al','worship','standing',34.20147,-86.16144,'site','view','walk','','1917',
  'A Neoclassical Revival church of 1917 at 302 Thomas Avenue, built by E. W. Clotfelter. The 1999 Register form lists it for its architecture and notes that it is still used for worship.',
  'A two-story red brick church on a basement, with a pedimented front portico on squared brick columns, brick pilasters on the side bays, a Roman thermal window over the door, stained glass in the windows and limestone sills. A low brick wall edges the front yard. Interior beyond the stained glass was not checked.',
  '',
  'A working church. Service times were not checked on a page of the congregation\'s, so go by the street unless you find a service listed.'+NOPARK,
  [W('Julia Street Memorial United Methodist Church'),NR('99000855','Julia Street Memorial United Methodist Church')],brick='yes',bcol='red',builder='E. W. Clotfelter',archw='National Register form (Architect/Builder: Clotfelter, E. W., Builder)'),
N('stephenson-house-oakman','Stephenson House','Oakman','al','landmark','standing',33.71502,-87.38767,'area','view','walk','','1887',
  'Dr. Hugh Watson Stephenson, a physician who served three generations of patients in south Walker County, built the house in 1887 when he came to Oakman, then called Day\'s Gap, in the years the railroad and the nearby Coal Valley mine started the town. He bought the plan from a New Orleans architect while studying at Tulane; neither the architect\'s nor the builder\'s name is known and the plan was lost in a fire. It stayed in his family and was listed in 1978.',
  'A one-and-a-half-story Queen Anne and Eastlake wood house with a steep gabled and hipped roof, a polygonal turret, shingled dormers, scrollwork on the gables and porch, and a bay window with stained glass. The form says the house was virtually unaltered since 1887 and that postcards of it were sold around 1900. What condition it is in now, and who owns it, were not checked.',
  '',
  'A private house on Cobb Street; the 1978 form lists it as unoccupied and under work. Present owner and access not checked: look only from the street.'+NOPARK,
  [W('Stephenson House (Oakman, Alabama)'),NR('78000510','Stephenson House')],brick='no',bcol='none'),
N('waldwic-gallion','Waldwic','Gallion','al','landmark','standing',32.48469,-87.71455,'site','view','drive','','1840–1852',
  'Robert Gracey began the house in 1840 as a plain galleried farmhouse on a plantation worked by enslaved people. In 1852 it was enlarged in the Gothic Revival style, apparently from a design in William Ranlett\'s book of cottage designs, with carpentry by Peter Lee and Joe Glasgow, skilled men enslaved by a neighbouring planter who also built St. Andrew\'s Church at Prairieville. Wikipedia calls it one of about 20 Gothic Revival houses left in Alabama. The house and its outbuildings were listed on the National Register in 1994.',
  'A Carpenter Gothic house on the west side of Alabama Highway 69, south of Gallion, with its plantation outbuildings. The rooms inside were not described by any source read.',
  'A farmhouse turned Gothic cottage in 1852, from a pattern book.',
  'A private property on the west side of Alabama Highway 69; no source read gives its owner or says it is open, so look only from the highway.'+NOPARK,
  [W('Waldwic'),NR('94000684','Waldwic')],brick='?',builder='Peter Lee; Joe Glasgow',archw='Wikipedia: the carpentry was done by Peter Lee and Joe Glasgow'),
N('tanglewood-akron-al','Tanglewood','Akron','al','landmark','standing',32.85316,-87.67251,'site','ask','drive','','1859',
  'Page Harris built this Greek Revival cottage in 1859 on land he had bought in 1824. In 1949 it was given to the University of Alabama as a memorial to Nicholene Bishop, and the 480-acre grounds became the J. Nicholene Bishop Biological Station, used for research on biodiversity. Listed on the National Register in 1973, and recorded by the Historic American Buildings Survey.',
  'A Greek Revival cottage inside a 480-acre nature reserve. The nomination form and the interior were not read in detail.',
  '',
  'Owned and run by the University of Alabama as a research station; no page of the university\'s was read, so whether visitors are allowed was not checked. Ask the university first.'+NOPARK,
  [W('Tanglewood (Akron, Alabama)'),NR('73000346','Tanglewood')],brick='?',builder='Page Harris',archw='Wikipedia: built by Page Harris'),
N('kenworthy-hall-marion','Kenworthy Hall','Marion','al','landmark','standing',32.63528,-87.35222,'exact','view','drive','','1858–1860',
  'Edward Kenworthy Carlisle, a planter and cotton factor, built this house from 1858 to 1860 on a 440-acre estate west of Marion. Wikipedia calls it one of the best preserved examples of Richard Upjohn\'s asymmetrical Italian villa style, and the only surviving house of that style that Upjohn designed for the South\'s climate and plantation life. Carlisle\'s fortunes fell after the war. Karen Klassen of Birmingham bought the house and 19 acres in 1957 and began restoring it; the Martin family bought it in 1967 and spent thirty years on the work. A National Historic Landmark since 2004.',
  'A brick villa with a massive four-story tower, windows of different sizes with brownstone trim, and original porches of arched bays on small Corinthian columns. Wikipedia says the walls are a dull red local brick, laid in stretcher bond with brownstone belt courses. Outbuildings that count toward the landmark include a two-room brick kitchen, a brick smokehouse, a buried brick cistern, a well house and the brick and brownstone platform of a gas plant. Interior not checked.',
  'A famous architect\'s Italian villa, built for a Southern cotton planter.',
  'On the north side of Alabama Highway 14, two miles west of the Marion courthouse square. It has been a private home since its restoration; no source read says it is open, so look only from the highway.'+NOPARK,
  [W('Kenworthy Hall')],brick='yes',bcol='red',arch='Richard Upjohn',archw='Wikipedia: one of Richard Upjohn\'s Italian villas'),
N('pitts-folly-uniontown','Pitts\' Folly','Uniontown','al','landmark','standing',32.44506,-87.5083,'exact','view','drive','','1852–1853',
  'Philip Henry Pitts, a planter, began his house on February 27, 1852 and finished it in April 1853, to a design by the architect B. F. Parsons, who also designed the Perry County courthouse in Marion. Local stories say it got its name because Uniontown thought so large a house was foolish. The 1860 census gives Pitts 75 enslaved people, and his children another 68. The Historic American Buildings Survey drew it in 1935 and 1936, and it was listed on the National Register in 1984.',
  'A Greek Revival house with a two-story portico of fourteen masonry Doric columns, nine across the front and five on the east side, and a central hall on each floor. Several rooms have decorative plasterwork. Interior as it is now was not checked.',
  '',
  'A private house in Uniontown; no source read gives its owner or says it is open, so look only from the street.'+NOPARK,
  [W('Pitts\' Folly'),NR('84000717','Pitts\' Folly')],brick='?',arch='B. F. Parsons',archw='Wikipedia: designed by B. F. Parsons'),
N('old-brick-presbyterian-leighton','Old Brick Presbyterian Church','Leighton','al','worship','standing',34.77056,-87.52444,'exact','view','drive','','1828',
  'A Federal-style brick church in a grove of century-old cedars, one mile north of Leighton. Church tradition dates it to 1828; the Register form says the building may be from the 1830s or 1840s and that a frame church stood before it, and it is among the state\'s oldest church buildings. The congregation began in 1820, and part of it split off in the early 1900s and kept this building. Listed on the National Register in 1989.',
  'A one-story, three-bay brick building with a gabled roof and a brick foundation; the facade has three recessed bays and double-arched windows. The form says the outside brick was kiln-fired and the inside brick sun-dried. Wikipedia says the plaster was stripped from the inside walls and a large cross, an entrance roof and a steeple were added in rebuilding from 2014 to 2016. The colour of the brick was not given.',
  'One of the state\'s oldest church buildings, with its date still argued.',
  'Old Brick Road, north of Leighton. Whether services are held and the building opens was not checked.'+NOPARK,
  [W('Old Brick Presbyterian Church'),NR('88003078','Old Brick Presbyterian Church')],brick='?'),
N('butlers-store-new-hope','Butlers\' Store','New Hope','al','civic','standing',34.53694,-86.39444,'exact','view','walk','','1909–1939',
  'The Butler family began a dry goods and hardware business in New Hope in the 1850s and in 1909 built two two-story buildings on the main street; a one-story furniture store was added in 1939. The business sold farm equipment, fertilizer and building materials and bought cotton and cottonseed, did best from the 1930s to the 1950s, and closed in the mid-1970s. The three buildings were listed on the National Register in 1992.',
  'A five-bay front with cast-iron columns between large glass panes over wood panel bulkheads, tall transom windows, 18-foot ceilings and a rear mezzanine, with brick corbelling and slightly arched second-floor windows on the two older buildings. The buildings are owned by the city and hold a police station, city hall and public library (Wikipedia). Hours of those offices were not checked.',
  '',
  'City-owned; the city offices and library were not checked for hours, so go in only when they are open.'+NOPARK,
  [W('Butlers\' Store'),NR('92001089','Butlers\' Store')],brick='?',hours='?'),
]

PIN_NOTES={
 'boshells-mill-townley':'Wikipedia and National Register list coordinate, on the creek.',
 'albertville-depot-al':'National Register list coordinate.',
 'saratoga-victory-mill-guntersville':'National Register list coordinate.',
 'julia-street-umc-boaz':'Moved about 80 m north-east from the National Register list coordinate onto the large church building seen on the aerial; the listed point fell on a small building beside the street.',
 'stephenson-house-oakman':'National Register list coordinate. The aerial shows tree cover at the point and no house that could be picked out, so the pin marks the neighbourhood only.',
 'waldwic-gallion':'Moved about 70 m west from the Wikipedia coordinate onto the white house seen on the aerial, beside the Highway 69 side of the farm.',
 'tanglewood-akron-al':'Wikipedia coordinate.',
 'kenworthy-hall-marion':'Wikipedia coordinate.',
 'pitts-folly-uniontown':'Wikipedia coordinate.',
 'old-brick-presbyterian-leighton':'Wikipedia coordinate.',
 'butlers-store-new-hope':'Wikipedia coordinate.',
}
