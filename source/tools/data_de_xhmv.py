# December 2, 2026: Delaware, sixth pass, taken with tools/choose.py --thinnest. Facts come from the linked sources only,
# read in this session: Park Service Register records and forms, Wikipedia articles read as raw text, the Delaware Public
# Archives' houses-of-worship pages, the Town of Smyrna's museum page and a few congregations' own sites. Many Register
# forms for these places are only photograph sheets, so some entries rest on Wikipedia's summary of the listing.
from data_b import N
from data_ma import W

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'
DPA='https://archives.delaware.gov/'

BATCH={'key':'de_xhmv','label':'Delaware: oldest houses, churches, a mill, a camp ground and an offshore light','added':'2026-12-02 11:31'}

PLACES=[
N('town-point-dover','Town Point (Kingston-upon-Hull)','Dover','de','landmark','standing',39.08139,-75.42889,'site','view','drive','','1677-1857',
  'Wikipedia calls Town Point one of the oldest buildings in Delaware: the earliest part, a three-bay brick house of two rooms and a centre hall, is dated to about 1677. A brick kitchen was added early, and a five-bay frame second storey went on in the early 1800s, before 1857. It is also known as Kingston-upon-Hull and Logan\'s Lane. Wikipedia says it is in a state of disrepair.',
  'The Park Service form describes brickwork in Flemish bond on the front and one side, English bond on the back and foundation, a stepped water table and a frame second storey over the brick rooms. Interior not checked.',
  'A house begun in the 1670s near the Delaware Bay shore.',
  'Private property as far as the sources say; look from a public road only. Owner, parking and whether anyone may go in were not found.',
  [['National Register record: Town Point',NPS+'72000280'],W('Town Point (Dover, Delaware)')],
  conf='mixed',brick='some'),

N('fourteen-foot-bank-light','Fourteen Foot Bank Light','Bowers','de','light','standing',39.0482,-75.1836,'site','boat','boat','','1885-1886',
  'A lighthouse in the middle of Delaware Bay, about 11 to 12 miles off Bowers, built in 1885 and 1886 on Joe Flogger Shoal. Wikipedia says it was the first American lighthouse built with a pneumatic caisson: a caisson was sunk into the shoal and filled with concrete, and a cast-iron base and a house-like keeper\'s dwelling with a square tower were built on top. The Register form describes a cast-iron caisson 35 feet across, sunk more than 33 feet, under a white two-and-a-half-storey dwelling with an eight-sided lantern.',
  'The white dwelling and tower rising straight out of the water, seen from a boat. It is too far out to be seen from land.',
  'A lighthouse built on a sunken iron caisson, eleven miles out in the bay.',
  'Reached only by boat. A lighthouse directory lists it as not open to the public; it is still a navigation aid. Charter boats from Bowers Beach are said to take people out to see it; no operator or schedule was checked.',
  [['National Register record: Fourteen Foot Bank Light',NPS+'89000286'],W('Fourteen Foot Bank Light'),['Register form (text)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/89000286_text']],
  brick='no',bcol='none'),

N('duck-creek-village-smyrna','Duck Creek Village (Salisbury), the Lindens and the old mill','Smyrna','de','town','standing',39.30778,-75.62083,'area','view','drive','','mid-1700s',
  'Duck Creek Village, also called Salisbury, was a busy community in the first three quarters of the 1700s, with three churches, a mill, a miller\'s house and other dwellings. Smyrna, a mile to the south-east, grew up beside it and took its place. By the middle of the 1900s only the mill and the miller\'s house were left. The 1972 Register listing covers three buildings: the Lindens, a five-bay brick miller\'s house with a gambrel roof; a one-room plank house, moved in 1961 and again in 1998 and 1999 to the Smyrna Museum yard; and an 80 by 100 foot grist mill.',
  'The Lindens, laid in Flemish bond with good woodwork; the large grist mill at the foot of the mill pond. The 1972 form said the house was restored, furnished and open for exhibition; whether it opens now was not found. The plank house is at the Smyrna Museum.',
  'What is left of a village that Smyrna outgrew.',
  'Pin is the village area. Ownership of the Lindens and the mill was not found; look from the road. The Smyrna Museum at 11 South Main Street, run by the Duck Creek Historical Society, holds the moved plank house; the Town of Smyrna says it is open Saturdays 10 a.m. to 1 p.m., other days by calling (302) 653-1320, and admission is free.',
  [['National Register record: Duck Creek Village',NPS+'72000282'],W('Duck Creek Village (Smyrna, Delaware)'),['Town of Smyrna: Smyrna Museum','https://smyrna.delaware.gov/365/Smyrna-Museum']],
  conf='mixed',brick='some'),

N('shorts-landing-hotel-smyrna','Short\'s Landing Hotel Complex','Smyrna','de','hotel','standing',39.34696,-75.53664,'area','view','drive','hotels','c. 1780-1940s',
  'A hotel and farm group on the Smyrna River marshes, near the old landing. Wikipedia lists five buildings and one structure: a two-storey, five-bay brick hotel of about 1780, a frame Federal-style mansion house of about 1800, a small abandoned frame factory that made leadite (a lead-slag product) from the 1920s to the late 1940s, and many farm outbuildings.',
  'The brick hotel and the frame house, with stables, granaries and sheds. Condition today was not checked. Interior not checked.',
  'An old river landing hotel with a leadite factory beside it.',
  'The Register form places it on Road 317 in Duck Creek Hundred. Ownership and access were not found; treat it as private and look from the public road. The federal land map puts the pin inside the Woodland Beach Wildlife Area, which is state land.',
  [['National Register record: Short\'s Landing Hotel Complex',NPS+'83003506'],W('Short\'s Landing Hotel Complex')],
  conf='mixed',brick='some'),

N('thomas-sutton-house-woodland-beach','Thomas Sutton House (House on the Game Preserve)','Woodland Beach','de','landmark','standing',39.32528,-75.50611,'site','view','drive','','c. 1733',
  'A house of about 1733: a two-storey stuccoed brick building, one room deep, with a hall and parlour on each floor and a lower two-storey wing. The Register form says it stands on a state game preserve. Inside, the east room kept its original crown moulding and chair rail, and the upstairs kept its original flooring and panelled end walls. Wikipedia says it is used as a residence and office for the staff of the Woodland Beach Wildlife Area.',
  'The three-bay stuccoed north front with a belt course and box cornice; the back wall, not stuccoed, is plain brick in common bond. Inside there is panelling and original floor, but it is staff housing.',
  'A 1730s brick house inside a marsh wildlife area.',
  'In use as a residence and office, so look from the public road in the wildlife area. Public hours for the house and the exact parking were not found.',
  [['National Register record: Thomas Sutton House',NPS+'73000505'],W('Thomas Sutton House')],
  conf='mixed',brick='some'),

N('careys-camp-meeting-ground','Carey\'s Camp Meeting Ground','Millsboro','de','worship','standing',38.55904,-75.36695,'site','view','drive','','1888',
  'A Methodist camp meeting started in 1888 in an oak grove near Millsboro. About 47 wooden cabins, called tents, stand almost touching in an oval around a cross-shaped tabernacle. Each cabin has a front porch open at the back to the inside of the house, so the people could see and be seen from the centre. The camp is traditionally filled for 12 days from the last Wednesday of July. The first tabernacle was a temporary one of oak boughs lit by burning pine knots.',
  'The ring of gabled cabins and the open tabernacle at its centre, with hinged shutters that stand open during the camp. A boarding tent and a small shop stand outside the circle.',
  'A ring of wooden cabins round a tabernacle, filled for twelve days a year.',
  'The cabins are owned by families and the camp committee; the camp is private ground. Look from the road outside the July meeting and ask before going in. The pin is on the oval of cabins as seen on the aerial; Wikipedia\'s coordinate is a crossroads about 4 km away.',
  [['National Register record: Carey\'s Camp Meeting Ground',NPS+'73000557'],W('Carey\'s Camp Meeting Ground')],
  conf='mixed',brick='no',bcol='none'),

N('seaford-station-complex','Seaford Station Complex','Seaford','de','rail','standing',38.63833,-75.61472,'area','view','drive','stations','c. 1890-1905',
  'A railroad station group the Register calls an outstanding unaltered small-town railroad complex of about 1900. It has the brick Seaford Railroad Station of about 1905 with a large bracketed overhang, the freight station of about the same date with an arcaded porch, the iron through-truss movable bridge over the Nanticoke River built about 1890 by the Pencoyd Bridge and Construction Company, and the main-line track north of the depot, double-tracked just before World War I.',
  'The brick depot with its wide bracketed eaves, the arcaded freight station and the iron truss bridge over the river. Whether the station is open inside was not found.',
  'A turn-of-the-century depot, freight house and iron lift bridge on the Delaware Railroad.',
  'Active railroad: stay off the tracks and the bridge and look from public streets. Ownership of the buildings, parking and hours were not found.',
  [['National Register record: Seaford Station Complex',NPS+'78000930'],W('Seaford Station Complex')],
  conf='mixed',brick='?'),

N('welsh-tract-baptist-church','Welsh Tract Baptist Church (Welsh Tract Old School Baptist Church)','Newark','de','worship','standing',39.65028,-75.75194,'site','view','drive','cemeteries','1746',
  'A simple brick meeting house with a wood-shingled jerkinhead roof, built in 1746 by Welsh Baptist settlers at the foot of Iron Hill. The Register form says the iron date stone in the north front, inscribed 1746, was probably cast at Abingdon Furnace or another ironworks the Welsh settlers ran. The Delaware Public Archives says it is the oldest gable stone or corner stone on any Delaware church, and that the first church on the site was built in 1703. Patches in the brick are said to mark a cannonball from the fight at Cooch\'s Bridge.',
  'Flemish-bond brick with segmental arches, a wide box cornice and a beveled water table; the front is covered in stucco. Across the road stand frame carriage sheds and a stone caretaker\'s house. The graveyard has stones from the early 1700s, one dated 1707 in Welsh and Latin. Interior not checked.',
  'The oldest dated gable stone on a Delaware church.',
  'A small active congregation. The Public Archives says services are held monthly with a homecoming in the fall; Wikipedia says second Sundays, which was not confirmed on a page of the church\'s own. Look from the road and the graveyard edge unless a service is on. Parking not checked.',
  [['National Register record: Welsh Tract Baptist Church',NPS+'73000527'],['Delaware Public Archives: Welsh Tract Primitive Baptist Church',DPA+'historic-houses-of-worship/welsh-tract-primitive-baptist-church/'],W('Welsh Tract Baptist Church')],
  conf='mixed',brick='?',stone='1746',stonew='The Park Service Register form: an iron date stone in the north front, inscribed 1746.'),

N('white-clay-creek-presbyterian-church','White Clay Creek Presbyterian Church','Newark','de','worship','standing',39.69884,-75.70996,'site','open','drive','','1855',
  'A congregation of Scotch-Irish Presbyterians met at White Clay Creek as early as 1709. The present church, built in 1855, is a tall two-storey brick building almost as high as it is wide, with brick pilasters and tall stained-glass windows. Earlier churches stood here (1752) and a mile north (1721, by Wikipedia). A 1996 addition at the front holds an elevator and a steeple.',
  'The Register form describes brick pilasters at the corners and in bays between the tall upper windows, with a Sunday school room below and the sanctuary upstairs. The stained-glass windows are named by Wikipedia. Whether visitors can see the sanctuary outside services was not checked.',
  'A congregation since 1709 in an 1855 brick church on a hill.',
  'An active church; its own site invites visitors to Sunday worship. Parking not checked.',
  [['National Register record: White Clay Creek Presbyterian Church',NPS+'73000531'],W('White Clay Creek Presbyterian Church'),['White Clay Creek Presbyterian Church','https://wccpc.org']],
  brick='?',hours='Sunday worship 9:30 a.m.; classes 11 a.m. (church website, read December 2026)'),

N('mermaid-tavern-newark','Mermaid Tavern','Newark','de','hotel','standing',39.7428,-75.69448,'site','view','drive','hotels','c. 1725',
  'A colonial tavern near the middle of Mill Creek Hundred. A log house was rebuilt in stone about 1725; a frame addition of about 1750 and another early in the 1800s followed. It served as a tavern, a polling place and a post office. The Register form says the old liquor cabinet, money drawers, postal cabinet and ballot box were still in the house, along with early floors, woodwork and mantels.',
  'A two-storey stuccoed stone house with frame wings and six-over-six windows. Interior not checked now.',
  'A 1720s stone tavern that doubled as a polling place and post office.',
  'Owner and use today were not found; look from the road.',
  [['National Register record: Mermaid Tavern',NPS+'73000529'],W('Mermaid Tavern (Newark, Delaware)')],
  conf='mixed',brick='no',bcol='none'),

N('greenbank-mill-marshallton','Greenbank Mill and Philips Farm','Marshallton','de','industry','standing',39.74,-75.63306,'site','open','drive','','1790',
  'A grist mill of 1790 on Red Clay Creek, where Oliver Evans of nearby Newport installed his automatic mill machinery. The Register form says the frame mill stands on its original stone foundation and was rebuilt faithfully after a fire; some old machinery in the first storey survived the fire. Across the road is the stone Philips House with a datestone marked 1783 L. The site is run as a living-history museum with a textile factory, barn, sheep and herb garden.',
  'The restored mill on its stone base, the stone Philips House and the bank barn. Some old mill machinery is inside the mill.',
  'Oliver Evans\'s automatic mill machinery, in a mill rebuilt after a fire.',
  'Run by Greenbank Mill Associates. A directory listing says it opens to the public the second Saturday of April to October from 11 a.m. to 3 p.m. and on other days by reservation; its own website could not be opened, so the days are not confirmed. Telephone (302) 999-9001; 500 Greenbank Road.',
  [['National Register record: Greenbank Historic Area',NPS+'73000513'],W('Greenbank Historic Area'),['IN Wilmington listing','https://inwilmde.com/places/greenbank-mills-philips-farm']],
  conf='mixed',brick='?',hours='?'),

N('england-house-and-mill-newark','England House and Mill (Red Mill Farm)','Newark','de','landmark','standing',39.69222,-75.70806,'site','view','drive','','1747',
  'A brick house on a steep bank above White Clay Creek, built in two levels. The upper level carries the date 1747 on its north chimney; family tradition says that is the older part and the lower level was added for the miller, though the Register form says other writers disagree. Upper walls are in Flemish bond with large bricks and black glazed headers; the lower walls use smaller bricks without glazed headers. Pent eaves run along the front.',
  'Two levels of brick with different brick and bond, pent eaves and a molded water table. The portico is recent. Whether the mill itself survives was not checked.',
  'A miller\'s house on White Clay Creek with two ages of brick.',
  'Described as an owner\'s home in the form; look from a public road only. Parking not checked.',
  [['National Register record: England House and Mill',NPS+'72001597'],W('England House and Mill')],
  conf='mixed',brick='yes'),

N('mill-creek-friends-meetinghouse','Mill Creek Friends Meetinghouse','Newark','de','worship','standing',39.76444,-75.74167,'site','view','drive','cemeteries','1840-1841',
  'A one-storey stone Quaker meeting house put up for 33 Friends who in 1838 got leave to meet apart from New Garden Meeting. It was in use by February 1841 and faces south as meeting houses do. There is an undated date stone in the west gable and an upping block outside. Meetings dwindled after 1901 to one a year before Labor Day; Wikipedia says weekly worship has been held again since 1954, while the Public Archives page, older, speaks only of an annual meeting.',
  'The plain stone building, a date stone without a date, the upping block and an iron-fenced burying ground to the east. Interior not checked.',
  'A plain stone meeting house used once a year for most of a century.',
  'Meeting times were not found on a page of the meeting\'s own; look from the road and ask the meeting before going in.',
  [['National Register record: Mill Creek Friends Meetinghouse',NPS+'73000530'],['Delaware Public Archives: Mill Creek Friend\'s Meeting House',DPA+'historic-houses-of-worship/mill-creek-friends-meeting-house/'],W('Mill Creek Friends Meetinghouse')],
  conf='mixed',brick='no',bcol='none'),
]

PIN_NOTES={
 'town-point-dover':'Register and Wikipedia coordinate, to be compared with the aerial.',
 'fourteen-foot-bank-light':'Wikipedia and Register coordinate for the light in the bay; no aerial picture could be fetched for open water, so it was not seen on one.',
 'duck-creek-village-smyrna':'Wikipedia coordinate for the village area.',
 'shorts-landing-hotel-smyrna':'Wikipedia coordinate for the complex.',
 'thomas-sutton-house-woodland-beach':'Wikipedia coordinate.',
 'careys-camp-meeting-ground':'Moved from Wikipedia\'s coordinate (a farm crossroads) to the Register list point, where the aerial shows the oval of cabins and the tabernacle.',
 'seaford-station-complex':'Wikipedia coordinate; on the aerial the pin falls on the tracks beside the river, so it marks the station area, not one building.',
 'welsh-tract-baptist-church':'Wikipedia coordinate.',
 'white-clay-creek-presbyterian-church':'Wikipedia coordinate.',
 'mermaid-tavern-newark':'Wikipedia coordinate.',
 'greenbank-mill-marshallton':'Wikipedia coordinate.',
 'england-house-and-mill-newark':'Wikipedia coordinate.',
 'mill-creek-friends-meetinghouse':'Wikipedia coordinate.',
}
