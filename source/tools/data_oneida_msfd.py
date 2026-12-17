# Oneida County, New York, outside the cities of Utica and Rome: National Register listings the Atlas did not yet have.
# Clinton (Hamilton College Chapel, the Elihu Root House), Clark Mills, Paris Hill, Oriskany Falls, Waterville and
# Sangerfield, Bridgewater, Deansboro, Vernon, Sylvan Beach, Barneveld, Holland Patent and Otter Lake.
# Read from Wikipedia, the National Register records (most forms of these listings are not digitized), the Elihu Root
# House nomination, the Historical Marker Database, the Pomeroy Foundation's marker pages, Hamilton College's chapel pages,
# the Village of Sylvan Beach's 2025 calendar, Clio, the United Methodists of Upper New York, the Route 20 Association,
# and the Heaps of History blog (a 1978 Clinton Courier column and a 2009 Waterville visitors' guide).
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'oneida_msfd','label':'Oneida County towns, New York','added':'2026-12-17 15:12'}

PLACES=[
N('hamilton-college-chapel-clinton','Hamilton College Chapel','Clinton','mohw','worship','standing',43.05198,-75.40571,'exact','view','walk','','1825–1827',
  'Hamilton College built its chapel in 1825 to 1827, stopping work on a dormitory to pay for it. Philip Hooker of Albany designed the tower-and-steeple front, and John H. Lothrop of Utica, a college trustee, the main body, which rises three full stories: the college says it is thought to be the last three-story church of its era left in the country. Besides the chapel proper it held classrooms and offices; the college library filled more and more of the top floor until 1872, and from 1830 to 1855 the chemistry laboratory was in the cellar.',
  look='Walls of orange-brown Oriskany stone, quarried and laid by Reuben Wilcox of Whitestown, with corner quoins of Trenton limestone; three bays on the east front, eight bays of windows down each side, and a white octagonal cupola topped by a quill weathervane. The three-faced clock was a gift of John Wanamaker in 1877; the 1,500-pound bell went up in 1902, hoisted by students in a snowstorm. It is still used for services, lectures, concerts and assemblies; interior not checked.',
  hook='A three-story church of orange stone, with a quill for a weathervane.',
  accn='Owned by Hamilton College, on the main quadrangle off College Hill Road above the village of Clinton. The chapel is used for college services and events; no public visiting hours were found, so look from the campus walks and park in a visitor space.',
  links=[W('Hamilton College Chapel'), NR('72000892','Hamilton College Chapel'), ['Hamilton College: chapel fun facts','https://www.hamilton.edu/about/chapel/fun-facts'], ['Hamilton Alumni Review: Thirteen ways of looking at the chapel','https://hamilton.edu/magazine/summer09/thirteen-ways-of-looking-at-the-chapel']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Philip Hooker; John H. Lothrop', builder='Reuben Wilcox', archw='National Register record (architects Hooker, Philip; Lothrop, John H.), Wikipedia and Hamilton College: Hooker the front, Lothrop the main body; Wikipedia: the stone quarried and laid by Reuben Wilcox of Whitestown'),

N('elihu-root-house-clinton','Elihu Root House','Clinton','mohw','landmark','standing',43.04975,-75.40458,'site','view','drive','','1817',
  'Built in 1817 for Theodore Strong, Hamilton College\'s first professor of mathematics, as the second "Mathematical House"; later in the century it was a college boardinghouse with a long frame dormitory wing behind. Elihu Root, born and raised close by and a Hamilton graduate, bought it in 1893 and kept it as his home until he died in 1937, through his years as Secretary of War, Secretary of State, Senator and winner of the 1912 Nobel Peace Prize. It became a National Historic Landmark in 1972, and Hamilton College acquired it in 1979.',
  look='A rambling two-story Federal house of narrow clapboards, nearly opposite the college\'s main entrance. Root swapped the Victorian porches for plainer ones and added the portico on the east side and servants\' quarters behind; the 1972 nomination says the side-hall plan, the fanlit front door and handsome Federal woodwork inside survive. Not open to visitors.',
  hook='Where a Nobel Peace Prize winner came home to, across from his old college.',
  accn='Owned by Hamilton College, on College Hill Road at the edge of the campus. No public visiting was found: look from the road or the campus walks.',
  links=[W('Elihu Root House'), NR('72000893','Elihu Root House'), ['National Register nomination (1972)','https://npgallery.nps.gov/GetAsset/ab7800c9-c2b5-4a16-813d-dd4c07692eaa']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('mappa-hall-barneveld','Mappa Hall','Barneveld','mohw','landmark','standing',43.27327,-75.18908,'site','view','drive','','1801–1809',
  'The home of Adam Gerard Mappa, a Dutch type-founder and Patriot militia colonel who fled the Netherlands, settled in New York in 1789 and is called New York City\'s first type-manufacturer. In 1794 he became the Holland Land Company\'s agent in the state, three years later supervisor in the new village of Barneveld, where he died in 1828. Wikipedia\'s article on the house dates it 1801 to 1809; its article on Mappa says it was built about 1810 and paid for by the company.',
  look='A two-story limestone house in the Federal style with a projecting three-bay center pavilion under a pediment with a modillion cornice, and a one-story portico. A private home; interior not checked.',
  hook='The stone house of the Holland Land Company\'s Dutch agent.',
  accn='A private home on Mappa Avenue in the village of Barneveld. Look from the street only.',
  links=[W('Mappa Hall'), W('Adam Gerard Mappa'), NR('82003388','Mappa Hall')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='Adam Gerard Mappa', archw='National Register record lists the architect as Mappa, Adam Gerard'),

N('bridgewater-station-bridgewater','Bridgewater railroad station','Bridgewater','cny','rail','standing',42.87918,-75.24626,'exact','view','drive','stations','1901',
  'A depot built in 1901 by the Unadilla Valley Railway, a short line, which also served the Delaware, Lackawanna and Western\'s branch to Richfield Springs. It closed about 1960, the year the Unadilla Valley was allowed to abandon its line to Bridgewater. The Bridgewater Historical Society acquired it in 2003.',
  look='A long one-story timber-frame building, 20 by 91 feet, restored by the historical society, which keeps displays of local artifacts in it. A Pomeroy marker stands beside it.',
  hook='A 91-foot depot that served two railroads and outlived both.',
  accn='The Bridgewater Historical Society\'s building at 9685 US Route 20 in the hamlet of Bridgewater. No opening hours were found on the pages read; the Route 20 Association lists the society\'s phone, 315-822-6652. Otherwise look from outside.',
  links=[W('Bridgewater station (New York)'), NR('06000264','Bridgewater Railroad Station'), ['Pomeroy Foundation: Bridgewater Depot marker','https://wgpfoundation.org/historic-markers/bridgewater-depot'], ['Route 20 Association: Bridgewater Historical Society','https://nyroute20.com/plan-your-visit/what-to-do/item/bridgewater-historical-society']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('deansboro-station-deansboro','Deansboro railroad station','Deansboro','cny','rail','standing',42.99367,-75.42680,'site','view','drive','stations','1867–1868',
  'Built in 1867 on the line that became the New York, Ontario and Western; regular service began in January 1868 (the Pomeroy marker says January 6, the foundation\'s page January 8 for the line\'s opening to Deansville). Its first agent was James Hanchett of Marshall. Regular passenger and freight service ended in the mid-1930s, the railroad sold it in 1957, and it was used for business until 2000, when the Brothertown Association bought it to restore as a community center.',
  look='A one-story rectangular wood-frame depot beside State Route 315, with the 2014 Pomeroy marker. Whether the restoration was finished was not found; interior not checked.',
  hook='An O&W depot from the year the line came through.',
  accn='Owned by the Brothertown Association (as of the Pomeroy Foundation\'s page), at about 2702 to 2707 State Route 315 in Deansboro. Look from the road.',
  links=[W('Deansboro station'), NR('02001327','Deansboro Railroad Station'), ['Pomeroy Foundation: Deansboro Depot marker','https://wgpfoundation.org/historic-markers/deansboro-depot'], ['Historical Marker Database: Deansboro Depot','https://www.hmdb.org/m.asp?m=133159']],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('holland-patent-station','Holland Patent railroad station','Holland Patent','mohw','rail','standing',43.24020,-75.25411,'exact','view','drive','stations','1890',
  'Built in 1890 by the Utica and Black River Railroad, which the New York Central later took over, and used as a station until 1960. A plaque on it says it was renovated in 2003. The track past it is now used by the Adirondack Scenic Railroad.',
  look='A one-story wood-frame depot sheathed in board-and-batten, at the end of Depot Street; a Pomeroy marker of 2024 notes its listing. Interior not checked.',
  hook='A board-and-batten depot on the line to the Adirondacks.',
  accn='At 7806 Park Avenue and Depot Street in the village of Holland Patent; the village received the marker grant. The track is in use: stay off it. The stone churches of the village square are a short walk away.',
  links=[W('Holland Patent station'), NR('00000089','Holland Patent Railroad Station'), ['Pomeroy Foundation: Holland Patent Railroad Station marker','https://www.wgpfoundation.org/historic-markers/holland-patent-railroad-station/']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('tower-masonic-temple-waterville','Masonic Temple tower and the Tower Homestead','Waterville','cny','landmark','standing',42.93080,-75.38360,'area','view','drive','','1800–1910',
  'Reuben Tower II built the Masonic Temple in 1896 as his residence and office; a Masonic lodge later bought it as its meeting hall. Its 103-foot tower holds a chime of nine bells cast by the Meneely company of Troy, which a 2009 guide says were still rung on Sundays and special days. Nearby on Tower Street is the Tower family homestead: a Federal wing of about 1800, a Greek Revival center of 1830 by Reuben Tower I, and a west wing of about 1910 by Charlemagne Tower, Jr.',
  look='The three-stage tower of the temple stands over Sanger Street. The homestead is 85 feet long in its three parts and has a small brick law office of Charlemagne Tower, later a schoolhouse, as well as barns, a gardener\'s house and a modern nursing home of 1973 on the grounds. The pin is the area of both; the aerial does not settle which building is which. Interior not checked.',
  hook='A banker\'s office with a 103-foot bell tower.',
  accn='The homestead is private (the Harding family in 2009) and the nursing home beside it is a care home: look from Tower Street. The temple is on Sanger Street; look from the street.',
  links=[W('Tower Homestead and Masonic Temple'), NR('77000968','Tower Homestead and Masonic Temple'), ['Heaps of History: Visitors\' guide to historic Waterville (2009)','https://heapsofhistory.blogspot.com/2009/02/visitors-guide-to-historic-waterville.html']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('waterville-triangle-waterville','Waterville Triangle Historic District','Waterville','cny','town','standing',42.93060,-75.37860,'area','public','walk','','1820–1900',
  'The heart of the village of Waterville, where three streets (Main Street, White Street and Stafford Avenue) meet in a triangle. The district, listed in 1978, takes in 59 buildings of a wide range of styles from 1820 to 1900.',
  look='A walkable village center of nineteenth-century commercial blocks, churches and houses. A 2009 visitors\' guide to the village points out the 1869 Woodman-Getman building with cast-iron Corinthian ornament, the 1873 Buell Block, an 1880 opera house and Grace Episcopal Church of 1854, which has two Tiffany windows; it does not say which of them fall inside the district\'s lines.',
  hook='A village center laid out round a triangle of streets.',
  accn='Public streets in the village of Waterville; park on the street. The Masonic Temple tower and the Tower Homestead are a few blocks west.',
  links=[W('Waterville Triangle Historic District'), NR('78001888','Waterville Triangle Historic District'), ['Heaps of History: Visitors\' guide to historic Waterville (2009)','https://heapsofhistory.blogspot.com/2009/02/visitors-guide-to-historic-waterville.html']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('pleasant-valley-grange-sangerfield','Pleasant Valley Grange Hall','Sangerfield','cny','civic','standing',42.91722,-75.43991,'exact','view','drive','','1830',
  'Built about 1830 as a farmhouse, it has been the hall of the Pleasant Valley Grange since 1922. The Register record places it on US Route 20 about two miles west of the hamlet of Pleasant Valley.',
  look='A two-and-a-half-story gabled limestone block with a one-story service wing and a one-story frame wing. Interior not checked; whether the grange still meets there was not found.',
  hook='A stone farmhouse turned grange hall on Route 20.',
  accn='Beside US Route 20 in the town of Sangerfield; the owner and any meeting days were not found. Look from the road and pull well off the highway.',
  links=[W('Pleasant Valley Grange Hall'), NR('99000058','Pleasant Valley Grange Hall')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('st-pauls-paris-hill','St. Paul\'s Church and Cemetery','Paris Hill','mohw','worship','standing',43.00102,-75.31561,'site','view','drive','cemeteries','1818',
  'An Episcopal church built in 1818 on the hilltop hamlet of Paris Hill, with the parish cemetery beside it, where burials run from the early nineteenth century to the present. The Register gives 1818 and 1868 as its significant years.',
  look='A rectangular timber-framed Federal church, 36 by 50 feet, with a one-stage belfry rising from the roof, and the churchyard next to it. Interior not checked.',
  hook='An 1818 Federal church on a hilltop green.',
  accn='At State Route 12 and Snowden Hill Road in Paris Hill. Service times were not found; look from the road and visit the cemetery respectfully.',
  links=[W('St. Paul\'s Church and Cemetery (Paris Hill, New York)'), NR('96000961','St. Paul\'s Church and Cemetery')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('st-marks-clark-mills','St. Mark\'s Church','Clark Mills','mohw','worship','standing',43.09037,-75.37914,'exact','view','drive','','1863',
  'Clark Mills had been served by clergy from Westmoreland until the villagers, the Clark Company of the village\'s mills and the clergy raised the money for a church of their own. The cornerstone was laid on June 6, 1863, and the parish was organized that November 17. A one-story parish house was added to the south transept in 1895.',
  look='A board-and-batten Carpenter Gothic church with its 1895 parish house. Interior not checked.',
  hook='A mill village\'s board-and-batten Gothic church of 1863.',
  accn='An Episcopal parish at 19 White Street, Clark Mills. Service times were not found; look from the street.',
  links=[W('St. Mark\'s Church (Clark Mills, New York)'), NR('96000957','St. Mark\'s Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('stone-church-oriskany-falls','First Congregational Free Church (the stone church)','Oriskany Falls','cny','worship','standing',42.94024,-75.45960,'exact','view','drive','','1833–1845',
  'The Congregational society was founded on January 31, 1833 and began its limestone church that year; it was closed in by 1834 but not finished until 1845. A 1978 newspaper column says the stone came from nearby quarries, that member Samuel Ferguson helped haul it, and that the mortar had no sand in it: crushed limestone mixed with cement and wood ashes. A windstorm about 1886 took part of the first steeple, and a new one was put up.',
  look='A limestone church with a low gable roof and a tower of belfry and slender spire. The 1978 column describes twenty memorial windows given by the charter members\' descendants, one with names set to be read from outside, and a back pew carved "Del Barker, 1865". Interior not checked.',
  hook='Limestone walls laid in mortar made with wood ashes.',
  accn='At 177 North Main Street in the village of Oriskany Falls. Its present congregation and service times were not found; look from the street.',
  links=[W('First Congregational Free Church'), NR('79001609','First Congregational Free Church'), ['Heaps of History: The old stone church in Oriskany Falls (1978 column)','https://heapsofhistory.blogspot.com/2012/05/old-stone-church-in-oriskany-falls.html']],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('vernon-methodist-church-vernon','Vernon Methodist Church','Vernon','cny','worship','standing',43.07860,-75.54140,'site','open','drive','','1892',
  'A Methodist church built in 1892 at the junction of Route 5 and Sconondoa Street in the village of Vernon, designed by the Utica architect Melvin H. Hubbard. It is still in use as Vernon United Methodist Church.',
  look='A square sanctuary, 54 by 54 feet, with gabled bays projecting on three sides, an attached parish hall, and a massive engaged entrance and bell tower whose open belfry has a balustrade under a big bell-cast roof of slate. Interior not checked.',
  hook='A Queen Anne church with a slate bell-cast roof on its tower.',
  accn='Vernon United Methodist Church, 5320 West Seneca Street (Route 5). The church is wheelchair accessible; service time from the United Methodists of Upper New York\'s page for the church.',
  links=[W('Vernon Methodist Church'), NR('98000547','Vernon Methodist Church'), ['United Methodists of Upper New York: Vernon UMC','https://www.unyumc.org/resources/church/vernon-umc']],
  conf=None, th=None, thn=None, brick='?', hours='Sunday worship 10:30 a.m.',
  arch='Melvin H. Hubbard', archw='National Register record lists the architect as Hubbard, Melvin H.'),

N('sylvan-beach-union-chapel','Sylvan Beach Union Chapel','Sylvan Beach','cny','worship','standing',43.19907,-75.72955,'exact','open','drive','','1887',
  'The Spencer family gave the land in May 1887, and the chapel opened on July 3, 1887, in the lakeside resort village. It has never belonged to one denomination, and services have been held there every summer since. Parts of the film The Sterile Cuckoo, with Liza Minnelli, were shot there.',
  look='A small Stick-style chapel on the lakefront, with a marker for its 2009 listing. Ministers from New York, Florida and Chicago have taken the summer services, and it is popular for weddings. Interior not checked.',
  hook='A summer-only chapel on the beach that has held services every season since 1887.',
  accn='On Park Avenue on the lakefront, 805 Park Avenue, in the village of Sylvan Beach; Park Avenue is one-way northbound. Service time from the Village of Sylvan Beach\'s 2025 calendar of events.',
  links=[W('Sylvan Beach Union Chapel'), NR('09000560','Sylvan Beach Union Chapel'), ['Clio: Sylvan Beach Union Chapel','https://theclio.com/entry/18377'], ['Village of Sylvan Beach: 2025 calendar of events','https://sylvanbeachny.com/wp-content/uploads/2025/05/2025-Sylvan-Beach-Calendar-of-Events.pdf'], ['Historical Marker Database: Sylvan Beach Union Chapel','https://www.hmdb.org/m.asp?m=308840']],
  conf=None, th=None, thn=None, brick='?', hours='Late June to early September: Sunday 10 a.m.'),

N('otter-lake-community-church','Otter Lake Community Church','Otter Lake','mohw','worship','standing',43.59323,-75.10992,'site','view','drive','','1861',
  'Built in 1859 to 1861 for a German Lutheran congregation in Hawkinsville, to a design inspired by Richard Upjohn\'s work. The Lutherans gave it up in 1891, and in 1921 it was bought and moved to Otter Lake to serve as a non-denominational summer chapel. Its trustees received an AARCH award in 2004 for long-term stewardship.',
  look='A Carpenter Gothic church of board-and-batten under a steep gable roof, with arched windows and door and a massive four-stage square tower set into the front. Wikipedia says the original pews, altar and balcony are inside; a pastor\'s lodge of 1924 stands to the south. Interior not checked.',
  hook='A Lutheran church that moved to the Adirondacks for the summer.',
  accn='On the east side of State Route 28 at Otter Lake, in the town of Forestport. It is a seasonal summer chapel; service times were not found. Look from the road.',
  links=[W('Otter Lake Community Church'), NR('04000704','Otter Lake Community Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),
]

PIN_NOTES={
 'hamilton-college-chapel-clinton':'OpenStreetMap\'s Hamilton College Chapel point.',
 'elihu-root-house-clinton':'OpenStreetMap\'s Elihu Root House building.',
 'mappa-hall-barneveld':'Moved 40 m from Wikipedia\'s point onto the large house set back in a wide lawn east of Mappa Avenue; the aerial cannot show the stone, so this is the likeliest house, not a certain one.',
 'bridgewater-station-bridgewater':'On the long narrow building north of US Route 20 lying along the old rail bed, 15 m from OpenStreetMap\'s Bridgewater Historical Society building point; the Pomeroy page gives 42.8787,-75.2462 for the marker by the road.',
 'deansboro-station-deansboro':'On the long one-story building beside the old O&W rail bed about 80 m south of where the bed crosses the road at the depot marker (Historical Marker Database 42.9944,-75.4265); no map names it, so this is the likeliest building, not a certain one.',
 'holland-patent-station':'OpenStreetMap\'s Holland Patent Depot building.',
 'tower-masonic-temple-waterville':'Wikipedia\'s point for the listing, in trees between Tower Street and the village center; the Harding Nursing Home on the homestead grounds is 290 m north-west. Neither building could be told apart on the aerial, so the pin is the area.',
 'waterville-triangle-waterville':'Wikipedia\'s point for the district, on the village\'s main streets.',
 'pleasant-valley-grange-sangerfield':'Moved 30 m east of Wikipedia\'s point onto the only building there, a light-roofed house with a wing just north of US Route 20.',
 'st-pauls-paris-hill':'Moved 75 m west of Wikipedia\'s point onto the small gabled building with a burying ground on its west side, just north-west of the Paris Hill fire station; the aerial shows no steeple, so it is the likeliest building, not a certain one.',
 'st-marks-clark-mills':'OpenStreetMap\'s St. Mark\'s Episcopal Church building.',
 'stone-church-oriskany-falls':'OpenStreetMap\'s Stone Church building (start date 1834).',
 'vernon-methodist-church-vernon':'Wikipedia\'s point, on a building at the south-east corner of the junction of Route 5 and the road south (Sconondoa Street, from the Register record); not named on any map read.',
 'sylvan-beach-union-chapel':'The Historical Marker Database\'s point for the chapel marker.',
 'otter-lake-community-church':'Wikipedia\'s point was in the lake; moved 270 m to the gabled building with a large parking lot on the east side of State Route 28, with a small building just south of it (the source puts the pastor\'s lodge on the south side). No map names it, so it is the likeliest building, not a certain one.',
}
