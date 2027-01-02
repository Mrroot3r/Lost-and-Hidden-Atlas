# January 2, 2027: Jessamine County, Kentucky (Nicholasville, Wilmore, Keene and the roads between), batch ky_zwnq. Sources:
# the Park Service's National Register records; the county's 1977 and 1982 survey forms and the district, house, church and
# bridge nominations, read as page pictures or text (Park Service and Kentucky Heritage Council copies); the Kentucky survey's
# points, used only to find buildings; and an article on the Glass Mill by the author of its Register listing. Pins were looked
# at on Kentucky's leaf-off state imagery and on dated satellite pictures.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(r,t='County survey form filed with the National Register (PDF)'): return L(t,F[r])
F={'84001657':'https://npgallery.nps.gov/GetAsset/bddfbd1a-1106-4c62-aafa-b958d1f3feaf','84001674': 'https://npgallery.nps.gov/GetAsset/3a3398bb-dc74-4b27-8b8b-fd05327411f2', '85001532': 'https://npgallery.nps.gov/GetAsset/df960425-4e2f-4ddf-bd9d-f46deca7613b', '85001539': 'https://npgallery.nps.gov/GetAsset/b421938b-8fc2-4076-ae69-df823f5f3599', '83002797': 'https://npgallery.nps.gov/GetAsset/11b1da78-97b7-45d4-902d-c1d615f00dae', '84001682': 'https://npgallery.nps.gov/GetAsset/d0a5ed62-18bb-42b6-8674-5e0e4d6058b0', '84001659': 'https://npgallery.nps.gov/GetAsset/00621047-0393-4784-bd7d-0d830baf805f', '84001686': 'https://npgallery.nps.gov/GetAsset/1099e2e6-353b-4388-bc7e-899f112ac85d', '84001636': 'https://npgallery.nps.gov/GetAsset/24d575ed-257f-4dd3-83bd-71fec69b4a0d', '84001608': 'https://npgallery.nps.gov/GetAsset/50dee46a-38a3-4a8a-9675-cb782619f742', '84001678': 'https://npgallery.nps.gov/GetAsset/61d10b2b-27e9-4390-b4c4-1223ef96feff', '84001697': 'https://npgallery.nps.gov/GetAsset/62473502-50ff-488e-a677-7366bd426a64', '75000780': 'https://npgallery.nps.gov/GetAsset/e7976bac-e496-4425-84ba-7221b8789c20', '83002803': 'https://npgallery.nps.gov/GetAsset/61b818d4-b695-4d1c-be9a-1a712b7af72c', '83002799': 'https://npgallery.nps.gov/GetAsset/ba4aeb7d-6786-4d93-804f-74861fd1a861', '83002801': 'https://npgallery.nps.gov/GetAsset/7b0b0940-45a4-484d-8dcc-c2a98eb7478a', '85001540': 'https://npgallery.nps.gov/GetAsset/a62c88cc-9413-4e84-b30c-23df04bec739', '84001626': 'https://npgallery.nps.gov/GetAsset/62fe64b4-5e4a-49d3-8683-1fabf0784c0f'}
BATCH={'key':'ky_zwnq','label':'Kentucky: Jessamine County','added':'2027-01-02 15:33'}
NPG='https://npgallery.nps.gov/AssetDetail/NRIS/'
BR=L('National Register form, Glass Mill Road Four Arch Bridge (PDF)','https://heritage.ky.gov/historic-places/national-register/Documents/Jessamine%20County_Glass%20Mill%20Road%20Four%20Arch%20Bridge.pdf')
SL=L('National Register form, St. Luke Catholic Church (PDF)','https://heritage.ky.gov/historic-places/national-register/Documents/Jessamine%20County_%20St%20Luke%20Church.pdf')
GM=L('Gardens to Gables: John H. Glass and his mill','https://www.gardenstogables.com/john-h-glass-and-his-mill-jessamine-county-kentucky/')
NHD=L('National Register form, Nicholasville Historic District (PDF)',F['84001674'])

PLACES=[
N('jessamine-county-courthouse-nicholasville','Jessamine County Courthouse','Nicholasville','ky','gov','standing',37.88080,-84.57332,'exact',
  'view','drive','','1875–1878',
  'Thomas Boyd designed this courthouse, the second on the same spot, and it went up from 1875 to 1878. Boyd also designed the much '
  'like Scott County Courthouse in Georgetown. The county survey calls it the only real example of the Second Empire style in Jessamine County.',
  'Two stories on a cross-shaped plan, with smaller blocks set in the angles, tall towers of several stages over the east and west '
  'entrances, many shapes of roof and window, and a portico with unusual capitals on the Main Street side. Interior not checked.',
  'Towers front and back over the middle of town.',
  'County building at the northwest corner of Main and Maple Streets. Look from the sidewalk and lawn; inside hours were not checked. Street parking.',
  [REC('84001674'),NHD],
  arch='Thomas Boyd',archw='The 1977 survey form in the Register district nomination',brick='yes',stars=4),

N('presbyterian-church-nicholasville','Nicholasville Presbyterian Church','Nicholasville','ky','worship','standing',37.88100,-84.57376,'exact',
  'open','drive','','1916',
  'The congregation was founded in 1820 by Alex McPheeters, Sam Rice and James Ewing. Its second church was put up in 1850, and this one, '
  'the third, was finished in 1916.',
  'Brick, with a two-story middle block and one-story wings in a strong, balanced three-part front; Ionic columns are set in the entrance '
  'and window bays push out on the front and ends.',
  'A columned Greek Revival church a few steps from the courthouse.',
  'An active church at 101 North First Street. Look from the street; service times were not checked. Street parking.',
  [REC('84001674'),NHD],brick='yes',stars=2,hours='?'),

N('st-luke-catholic-church-nicholasville','St. Luke Catholic Church','Nicholasville','ky','worship','standing',37.87724,-84.57381,'exact',
  'open','drive','','1921–1923',
  'The parish built this limestone church on the site of its first one. Ground was broken for the basement in June 1921, a hard winter '
  'held up the work, and the church was dedicated on September 9, 1923. John Combs was the architect, John Harris supervised and '
  'M. O. Flynn was the masonry contractor, using local craftsmen.',
  'Late Gothic Revival in rough limestone blocks with buttresses, a three-story front bell tower with a crenelated top, and a Celtic '
  'cross carved from one piece of Kentucky marble. The art glass windows, dated 1937, are by the G. C. Riordan studio of Cincinnati. '
  'The cornerstone carries the year 1921 in Roman numerals.',
  'A stone church with a castle-like tower.',
  'An active parish church on South Main Street. Look from the sidewalk; service times were not checked. Parking lot and street.',
  [REC('100010244'),SL],arch='John Combs',builder='M. O. Flynn',archw='The 2024 Register nomination: John Combs architect, M. O. Flynn masonry contractor',
  brick='no',stars=3,hours='?'),

N('asbury-college-administration-building-wilmore','Asbury College Administration Building','Wilmore','ky','school','standing',37.86327,-84.66197,'exact',
  'view','walk','','1910',
  'A Methodist holiness college opened here in September 1890 and took the name Asbury the next year. Edward Stamler, a Lexington '
  'architect, designed this main building, which cost $106,000 in 1910. A 1977 survey called it the oldest building then on the campus '
  'and the heart of the college.',
  'Brick, two and a half stories on a raised basement, with a tall portico of six Ionic columns under a pediment with a squat Palladian '
  'window, a balcony over the recessed door, and a bell tower with a dome on the roof. Interior not checked.',
  'Six tall columns and a domed tower in the middle of a small college town.',
  'On the campus of Asbury University, on the west side of KY 29 (North Lexington Avenue). Look from the campus walks; ask before going inside.',
  [REC('85001532'),FORM('85001532')],arch='Edward Stamler',archw='The county survey form, 1977',brick='yes',stars=3),

N('morrison-kenyon-library-wilmore','Morrison-Kenyon Library','Wilmore','ky','library','standing',37.86341,-84.66274,'exact',
  'view','walk','','1927',
  'Asbury College built this library in 1927 to a design by Churchill & Gillig, Lexington architects who also designed the Lexington '
  'post office and several buildings at Transylvania University. It cost $54,000.',
  'A five-bay, two-story brick building in the Georgian Revival manner, with a three-bay flat-roofed portico, tall round-arched windows '
  'cut up through the floor line and stone trim. Interior not checked.',
  'A grand little brick library with arched windows two floors high.',
  'A college library on the campus of Asbury University. Look from the campus walks; ask before going inside.',
  [REC('85001539'),FORM('85001539')],arch='Churchill & Gillig',archw='The county survey form, 1977',brick='yes',stars=3),

N('ebenezer-presbyterian-church-keene','Ebenezer Presbyterian Church','Keene','ky','worship','standing',37.93048,-84.68520,'exact',
  'ask','drive','','1803–1804',
  'The congregation was organized between 1785 and 1790, with Adam Rankin from Virginia as its first pastor, on land given by Ephraim '
  'January. This church of dry-laid stone was built in 1803 and 1804. A 1982 survey called it the only stone church left in the county '
  'and the county\'s oldest religious building.',
  'A small one-story stone church, three bays, with a doorway in the middle and a small chimney in the northeast corner; the windows '
  'have been made smaller at some time. The old cemetery lies beside it. Condition inside not checked.',
  'A frontier church of stacked stone among its graves.',
  'The 1982 survey gives the owner as the Ebenezer Cemetery Association and says it was open to the public once a year. Reached from '
  'Ebenezer Road near the Woodford County line. Ask before walking in, and treat the graves with care.',
  [REC('83002797'),FORM('83002797')],brick='no',stars=3),

N('providence-church-nicholasville','Providence Church','Nicholasville','ky','worship','standing',37.95767,-84.53750,'exact',
  'view','drive','','1849',
  'A brick church of 1849 that mixes the Greek and Gothic revival styles. It served as a school after the congregation replaced it in '
  'the 1900s, and in 1977 it was an antiques shop.',
  'The gable end has a three-bay front divided by brick pilasters spaced in an unusual way, with doors and door frames in elaborately '
  'carved stone. Windows on the north side were changed in the school years. Present use not checked.',
  'Carved stone doorways on a plain brick church beside a busy highway.',
  'Private property on the east side of US 27, just south of the Fayette County line. Look from the parking area nearby; do not try the doors.',
  [REC('84001682'),FORM('84001682')],brick='yes',stars=2),

N('mt-pleasant-baptist-church-keene','Mt. Pleasant Baptist Church','Keene','ky','worship','standing',37.94729,-84.62983,'exact',
  'view','drive','','1877',
  'The congregation dates from 1801. The church was rebuilt in 1877 by A. M. Young, a local builder, and the survey found his name and '
  'the year on a plaque on the front. There was a school at or near the church in 1853.',
  'Five bays across the gable end and four down each side, with pilasters topped by brackets between them and brick hoods over '
  'round-headed windows. A later addition is at the back.',
  'A local builder\'s Romanesque church on a country road.',
  'An active church about half a mile north of Keene on the Keene–Troy Road. Look from the road or the lot.',
  [REC('84001659'),FORM('84001659')],arch='A. M. Young',builder='A. M. Young',archw='The county survey form, 1977, names Young as architect and builder',
  stone='Rebuilt 1877 A. M. Young',stonew='Quoted by the 1977 survey form from a plaque on the main face',brick='?',stars=2),

N('roberts-chapel-nicholasville','Roberts Chapel','Nicholasville','ky','worship','standing',37.81868,-84.59623,'exact',
  'view','drive','','1840s',
  'A Greek Revival church of the 1840s that was made Gothic later in the 1800s by adding pointed arches and brackets to the cornice. In '
  '1977 it was a Methodist church.',
  'Brick, painted red, with a three-bay front in Flemish bond, pointed openings under brick hood molds and a bracketed cornice. There is a later '
  'addition. Interior not checked.',
  'One of very few Gothic Revival churches in the county.',
  'On the east side of US 27, about 4.5 miles south of Nicholasville. Look from the road or the lot.',
  [REC('84001686'),FORM('84001686')],brick='no',bcol='painted',stars=2),

N('keene-springs-hotel-keene','Keene Springs Hotel','Keene','ky','hotel','standing',37.94396,-84.63832,'exact',
  'view','drive','','1843',
  'The white sulphur spring at Keene drew people from Lexington, especially in the cholera years of 1833 and 1849, and this resort hotel '
  'took them in through the 1860s. In 1843 a two-story house was moved here and the hotel built to link it to log houses at the other end. '
  'The survey called it the only spa in the county.',
  'A long two-story front with a decorative iron balcony across the middle. The dining hall was downstairs; the ballroom above it is '
  'gone. A dairy, smokehouse and other small buildings stood behind it in 1977.',
  'A country spa hotel from before the Civil War, still standing in a tiny village.',
  'Private property on KY 1267 in Keene. Look from the road; do not go onto the porches.',
  [REC('84001636'),FORM('84001636')],brick='?',stars=2),

N('butlers-tavern-nicholasville','Butler\'s Tavern','Nicholasville','ky','tavern','standing',37.84495,-84.58764,'exact',
  'view','drive','','c. 1800',
  'The oldest part, a log ell of about 1800, was John Butler\'s tavern on the main north–south road through the county. The brick front '
  'with its portico came in the second quarter of the 1800s. A 1977 survey found it used as a house.',
  'A three-bay, two-story brick front with a two-story portico on tall square piers, now painted white, and wide three-part windows. Recent '
  'pictures from the air show large newer wings and parking beside it; their use was not checked.',
  'A log tavern behind a brick portico on the old road south.',
  'Private property on the west side of US 27 over Town Fork. Look from the road.',
  [REC('84001608'),FORM('84001608')],brick='yes',stars=3),

N('pleasant-grove-keene','Pleasant Grove','Keene','ky','house','standing',37.95651,-84.62725,'exact',
  'view','drive','','1846',
  'Whitfield Hayden\'s house, built in 1846 by Ephraim J. Young and Andrew Young. A signed and dated plan was still with the owner in '
  '1977. The 1877 county atlas shows it with 350 acres.',
  'A five-bay, two-story brick house with a two-story brick ell, a two-story porch one bay wide with matching doorways on both floors, '
  'and Gothic moldings inside.',
  'A Greek Revival house whose builders\' plan survived with it.',
  'Private home on the west side of the Keene–Troy Road, about a mile and a quarter north of Keene. Seen only from the road.',
  [REC('84001678'),FORM('84001678')],builder='Ephraim J. Young; Andrew Young',archw='The county survey form, 1977',brick='yes',stars=2),

N('thornwood-nicholasville','Thornwood','Nicholasville','ky','house','standing',37.92171,-84.58046,'exact',
  'ask','drive','','1847',
  'Otha Robards designed and built this house in 1847 in a style like Waveland, the Bryan mansion across the county line, and is '
  'said to have promised to build a house big enough to put Waveland in. Brick slave quarters were built with it.',
  'Two stories of brick with a tall portico over the middle three bays on square brick piers, a carved frieze over the door and a '
  'long brick ell. The quarters were in poor condition in 1977.',
  'Built to outdo Waveland.',
  'Private home well back on Baker Lane, west of US 27; the survey found it cannot be seen from the road. Ask before going in.',
  [REC('84001697'),FORM('84001697')],builder='Otha Robards',archw='The county survey form, 1977',brick='yes',stars=2),

N('chaumiere-des-prairies-nicholasville','Chaumière des Prairies','Nicholasville','ky','house','standing',37.94355,-84.58407,'exact',
  'ask','drive','','1796–',
  'Colonel David Meade, a Virginian, began a rambling house here in 1796 and laid out gardens, lakes and parks that drew visitors from '
  'far off. He died in 1832, his heirs sold at auction, and the new owner turned stock into the gardens and pulled down most of the house. '
  'Only an octagonal ballroom was left, which tradition dates to 1823 and a hoped-for visit from Lafayette. Captain Carter joined a brick '
  'house to it about 1840.',
  'The one-and-a-half-story octagon beside the two-story brick Greek Revival house of about 1840. Nothing else of Meade\'s house stands '
  'above ground.',
  'The last room of a frontier pleasure garden; the story is what lifts it.',
  'Private home off Catnip Hill Road. Ask before going in.',
  [REC('75000780'),FORM('75000780','National Register form (PDF)')],builder='David Meade',archw='The Register form names Meade and, for the 1840 wing, Captain Carter',
  brick='yes',stars=3),

N('stone-house-west-hickman-nicholasville','Stone house on West Hickman','Nicholasville','ky','house','standing',37.94010,-84.50881,'exact',
  'view','drive','','1796',
  'A two-story house of dry-laid stone above West Hickman Creek, with 1796 written into the cellar plaster. It is said to be the work of '
  'the mason Thomas Metcalfe; the surveyor thought John Metcalfe more likely. In 1982 it was one of two two-story stone houses left in '
  'the county.',
  'Three bays and two stories of well-laid stone with shaped and tooled stone arches over the openings. A large frame addition was '
  'put across the west side in 1925, and the original porch and door have been changed.',
  'A very early stone house by, perhaps, a Metcalfe.',
  'Private home about two miles east of US 27. Look from the road only.',
  [REC('83002803'),FORM('83002803')],brick='no',stars=2),

N('john-lancaster-house-keene','John Lancaster House','Keene','ky','house','standing',37.95386,-84.65215,'exact',
  'view','drive','','1790s',
  'A small stone house from the 1790s, built for John Lancaster. A 1982 survey called it a very good early stone house that had not been '
  'changed.',
  'One story and three bays of quarried stone laid dry and well bonded, with a raised cellar with barred windows, keystoned arches and '
  'chimneys with corbelled shoulders. A dairy stood in the back yard and a rock fence ran along the road.',
  'A frontier stone house that kept its shape.',
  'Private home on KY 169 about a mile west of Keene. Look from the road only.',
  [REC('83002799'),FORM('83002799')],brick='no',stars=2),

N('robert-steele-house-keene','Robert Steele House (Whitehall)','Keene','ky','house','standing',37.90017,-84.69001,'exact',
  'view','drive','','before 1800',
  'The main house of Robert Steele\'s large land grant, built before 1800 of dry stone and remodeled about 1812 by Samuel Campbell Steele '
  'with rich classical woodwork. A 1982 survey knew of only two dry-stone houses in Kentucky with such fine Federal detail.',
  'A story and a half, five bays and two rooms deep, now stuccoed, with fan-shaped doorways front and back and a Palladian window over '
  'the porch. The rooftop lantern and its walk are gone. Old rock fences surround the grounds.',
  'Fine carved doorways on a frontier stone house.',
  'Private home facing the East Fork of Clear Creek on Troy Road, southeast of Troy. Look from the road only.',
  [REC('83002801'),FORM('83002801')],brick='no',stars=2),

N('john-hunter-house-nicholasville','John Hunter House (old county poor farm)','Nicholasville','ky','house','standing',37.84138,-84.49147,'exact',
  'ask','drive','','1792',
  'Built for John Jacob Hunter, one of the first two settlers of the county, with 1792 on a brick at the top of a chimney. In the late '
  '1800s and early 1900s the house and farm served as Jessamine County\'s poor farm.',
  'A two-story, three-bay brick house in Flemish bond with jack arches, a carved cornice and fine woodwork; the porches are later '
  'replacements.',
  'A 1792 brick house that became the county poorhouse.',
  'Private home on Chrisman Mill Road; the survey found it cannot be seen from the road. Ask before going in.',
  [REC('85001540'),FORM('85001540')],brick='yes',stars=2),

N('a-grubb-house-spears','A. Grubb House','Spears','ky','house','standing',37.87122,-84.43789,'exact',
  'view','drive','','1875–1899',
  'A one-story frame cottage of the late 1800s with sawn wooden ornament of an odd, homemade sort. The county survey called it the best '
  'example in Jessamine County of this eccentric kind of decorated cottage.',
  'A long one-story house with scroll-sawn trim; a board shed with a tin roof carries the same trim. Whether the trim survives was not '
  'checked.',
  'A cottage with its own style of fretwork.',
  'Private home on KY 169 at Spears. Look from the road only.',
  [REC('84001626'),FORM('84001626')],brick='no',stars=2),

N('silver-hill-mcconnell-house-nicholasville','Silver Hill (McConnell-Woodson-Phillips House)','Nicholasville','ky','house','standing',37.87715,-84.57447,'exact',
  'view','walk','','c. 1850',
  'William B. McConnell was the first owner, and Samuel Hughes Woodson, the first county clerk and later a member of Congress, bought '
  'the place in 1812. The brick house seen now dates from about 1850, with a columned porch added about 1908. Lena Madesin Phillips, '
  'founder of the National Federation of Business and Professional Women\'s Clubs, was born here in 1881.',
  'A two-story brick middle block, painted white, in Flemish bond with one-story wings, a tall columned portico and roof balustrades. A Gothic frame '
  'house with board-and-batten walls and pointed windows stands beside it.',
  'A columned house and a Gothic one side by side on Main Street.',
  'Private property at 303 South Main Street. Look from the sidewalk.',
  [REC('84001657'),FORM('84001657')],brick='no',bcol='painted',stars=3),

N('glass-mill-road-four-arch-bridge-wilmore','Glass Mill Road Four Arch Bridge','Wilmore','ky','bridge','standing',37.84231,-84.64520,'exact',
  'public','drive','','early 1870s',
  'A limestone bridge over Jessamine Creek, apparently put up in the early 1870s by the Mount Freedom and Jessamine County Turnpike '
  'Road Company, incorporated in 1870, with stone quarried nearby. The county bought the turnpike in 1898. The bridge still carries the road.',
  'Four arches, each about 14 feet wide, on rectangular piers; 125 feet long and 17 feet wide, with ashlar arch stones and low stone '
  'parapets about two feet high.',
  'A hand-laid four-arch stone bridge still in daily use.',
  'The public road KY 1268 (Glass Mill Road) crosses it, about a mile south of Wilmore. It is a narrow working road with no walkway: pull well off and watch for traffic.',
  [BR],brick='no',stars=3),

N('glass-mill-complex-wilmore','Glass Mill Complex','Wilmore','ky','mill','ruins',37.84096,-84.64577,'exact',
  'view','drive','','1820s–1900s',
  'A mill was laid out on Jessamine Creek early, and in the 1820s the Bryan family made paper here from rags; a stone rag house and mill '
  'office survive from that time. John H. Glass bought the place in 1874, added a frame house in front of the stone office, and in 1887 put '
  'in the county\'s first steam roller mill. The business moved into Wilmore in 1907.',
  'The stone rag house, the old office now forming the back wing of the Glass house, and foundations of the five-story mill along the '
  'creek. The remains are on private ground.',
  'A paper mill turned flour mill, with its rag house still standing.',
  'Private property at 1995 Glass Mill Road beside the four arch bridge. Look from the road only.',
  [REC('100011310'),GM],brick='no',stars=2),
]
PIN_NOTES={'jessamine-county-courthouse-nicholasville': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'presbyterian-church-nicholasville': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'st-luke-catholic-church-nicholasville': 'Register point, checked on Kentucky leaf-off imagery: on the church roof.', 'asbury-college-administration-building-wilmore': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'morrison-kenyon-library-wilmore': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'ebenezer-presbyterian-church-keene': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'providence-church-nicholasville': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'mt-pleasant-baptist-church-keene': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'roberts-chapel-nicholasville': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'keene-springs-hotel-keene': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'butlers-tavern-nicholasville': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there. Which part of the long roofline is the tavern was not settled.', 'pleasant-grove-keene': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'thornwood-nicholasville': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'chaumiere-des-prairies-nicholasville': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'stone-house-west-hickman-nicholasville': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'john-lancaster-house-keene': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'robert-steele-house-keene': 'Set from the Kentucky survey point and checked on Kentucky leaf-off imagery: a building sits there.', 'john-hunter-house-nicholasville': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'a-grubb-house-spears': 'Moved onto the building seen on Kentucky leaf-off imagery near the survey or Register point.', 'glass-mill-road-four-arch-bridge-wilmore': 'Coordinates from the Register nomination; the bridge shows there on leaf-off imagery.', 'silver-hill-mcconnell-house-nicholasville':'Moved onto the house seen on Kentucky leaf-off imagery just south of the survey point.','glass-mill-complex-wilmore': 'On the Glass house, whose back wing is the old mill office, from the survey point and leaf-off imagery.'}
