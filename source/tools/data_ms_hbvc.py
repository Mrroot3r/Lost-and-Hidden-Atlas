# November 29, 2026: six places in Mississippi, claimed with choose.py --thinnest (Mississippi had 81 places). Adams County
# (Natchez area) and Clarke County (Quitman, Shubuta). Sources opened in this session: National Register
# records and forms (tools/form.py), Wikipedia as raw text, and web search results that quote other pages (marked where used).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'ms_hbvc','label':'Mississippi: Natchez area and Clarke County','added':'2026-11-29 15:30'}

def NR(n,t): return L('National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def FORM(n,t): return L('National Register form: '+t,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%n)

PLACES=[
N('kingston-methodist-church','Kingston Methodist Church','Natchez','ms','worship','standing',31.38944,-91.27859,'area','view','drive','','1856–1857',
  'A small brick Greek Revival church in the Jersey Settlement, in the south of Adams County. Alexander Farrar deeded the land to the church trustees shortly after February 13, 1856, and the church was dedicated on May 3, 1857 (Register form, 1982). Wikipedia says it replaced a brick church destroyed by the 1840 Natchez tornado; the form does not say so.',
  'The walls are stuccoed and scored to look like stone, under a hipped roof, with a pedimented portico of Greek Doric columns over the center entrance. The form describes an ornate plaster ceiling centerpiece, a Greek Revival frontispiece behind the raised pulpit, paneled pews with pew doors, and a slave gallery at the north end reached by an enclosed stair. Carriage-mounting steps stand in front. In 1982 it still held regular services; whether it does now was not checked.',
  'A small-scale Greek Revival temple that served a plantation settlement.',
  'Owned in 1982 by the Mississippi Conference of the United Methodist Church. It stands on the south side of the Kingston-Hutchins Landing Road, about 300 feet southwest of Old U.S. 61 South, roughly fifteen miles southeast of Natchez. Look from the road; service times were not found, so it is shown as view only.',
  [NR('82003093','Kingston Methodist Church'),FORM('82003093','Kingston Methodist Church'),W('Kingston Methodist Church')],brick='?',conf='mixed',
  archw='Register form: builder and architect unknown'),
N('pine-ridge-presbyterian-church','Pine Ridge Presbyterian Church and Session House','Natchez','ms','worship','standing',31.63087,-91.34933,'site','view','drive','','1808–1909',
  'Called the oldest active Presbyterian church in Mississippi and the Old Southwest. It began as Salem Church, organized in 1807 at Washington by the missionary James Smylie, and moved to Pine Ridge in 1808, where a log church was built. A brick church of 1828 was destroyed by a tornado in 1908. The brick Federal-style Session House of 1829 survives; the present sanctuary dates from 1909 (Register form, 1979).',
  'A brick sanctuary of 1909 with round-arched stained glass, a barrel-vaulted ceiling and paneled box pews, and beside it the three-bay brick Session House with a fanlight over its double door and an Adamesque mantel inside. A churchyard cemetery lies along the sanctuary. The form lists a 1964 hall and a 1976 classroom addition. Whether the interior can be visited was not checked.',
  'The oldest working Presbyterian congregation in the state, with a Federal-style session house of 1829.',
  'Owned by the church trustees (1979 form). It stands at the corner of Pine Ridge Road and Highway 554, about seven miles north of Natchez, on a 22-acre tract. No service schedule was found (a search result gave only anniversary services at 11 a.m.), so it is shown as view only; the church telephone number turned up in a directory listing, not on a page of the church.',
  [NR('79001296','Pine Ridge Church'),FORM('79001296','Pine Ridge Church'),W('Pine Ridge Presbyterian Church')],brick='?',conf='mixed',
  archw='Register form: architect not named'),
N('washington-methodist-church-ms','Washington Methodist Church','Washington','ms','worship','standing',31.57820,-91.30226,'site','view','drive','','1828',
  'A brick Federal-style church built in 1828, in the old territorial capital of Washington. The Register form (1986) calls it one of fewer than half a dozen Mississippi churches built in the Federal style before the Greek Revival came to the state. The congregation was organized in 1799 by Rev. Tobias Gibson (Wikipedia). Jefferson College used the building for its own gatherings.',
  'A three-bay Flemish-bond brick front with a half-round gable opening and three doorways with fine molded Federal panels. A remodeling in 1902 changed the arches and windows and removed the galleries; a concrete-block rear addition of 1946 holds classrooms. Inside the form describes a single room with wide-board floors, a turned-baluster rail and a pulpit frontispiece. Whether the church is open to visitors was not checked.',
  'One of the few Federal-style churches in the state, from the days when Washington was the territorial capital.',
  'Owned by the Mississippi Conference of the United Methodist Church (1986 form). It sits at Main and Church Streets in Washington, on a lawn with cedars and live oaks, beside the four-lane U.S. 61. Look from the grounds edge; service times were not found.',
  [NR('86002168','Washington Methodist Church'),FORM('86002168','Washington Methodist Church'),W('Washington Methodist Church')],brick='?',conf='mixed',
  archw='Register form: builder and architect unknown'),
N('saragossa-natchez','Saragossa','Natchez','ms','landmark','standing',31.49171,-91.40173,'site','view','drive','','c. 1810–1855',
  'A one-story brick house on a raised basement, wrapped in double galleries, in the West Indian tradition of the Natchez region. The Register form (1980) dates it to the early 19th century, with remodelings in the 1830s and again after the Smith family bought it in 1855. Wikipedia says the plantation was established in 1823 by Stephen Duncan and stayed in the Smith family until the 1970s; the form gives no founding date.',
  'The galleries rest on brick piers, and at the back the basement galleries form moat-like channels with steps up to the yard. Inside, the form lists double parlors with sliding doors and marble mantels, a basement dining room with built-in china cabinets, and one deteriorated frame slave quarters behind the house. Walls are scored stucco. Interior not open as far as any source says.',
  'A West Indian style plantation house with a basement dining room and moat-like gallery channels.',
  'Private, reached by a gravel drive from the end of Saragossa Road, about five miles south of Natchez. The 1980 form named a Smith family owner; who owns it now was not checked. Do not enter the drive; look only from the public road.',
  [NR('80002196','Saragossa'),FORM('80002196','Saragossa'),W('Saragossa (Natchez, Mississippi)')],brick='?',conf='mixed',
  archw='Register form: builder and architect unknown'),
N('quitman-depot','Quitman Depot','Quitman','ms','rail','standing',32.03987,-88.73029,'exact','view','walk','stations','c. 1910–1999',
  'A one-story frame railroad depot of about 1910 on the old Mobile and Ohio line (later the Gulf, Mobile and Ohio), at 100 South Railroad Avenue. Railroad use had stopped by 1970 and the building was in bad repair by 1990. Historic Clarke County, Inc. bought it and finished a restoration in 1999 (Wikipedia). It was listed in 1994 and made a Mississippi Landmark in 1996.',
  'The Register form calls it a typical small-town station: a long low hip roof with wide overhanging eaves held by struts, an agent\'s bay on the track side, a carriage porch, a loading dock, board-and-batten wainscot with asbestos shingles above, and beaded-board interior walls. A search result says it now holds the Clarke County Chamber of Commerce; its hours were not found.',
  'A restored railroad depot with its agent\'s bay and wide eaves.',
  'The form (1993) says Historic Clarke County, Inc. owns the depot and the railroad company the land under it. It stands on the east side of the tracks near Main Street and Railroad Avenue and can be seen from the street. Hours not checked.',
  [NR('94000505','Quitman Depot'),FORM('94000505','Quitman Depot'),W('Quitman Depot (Mississippi)')],brick='no',bcol='none',conf='mixed',
  archw='Register form: builder unknown'),
N('shubuta-methodist-church','Shubuta Methodist Episcopal Church, South','Shubuta','ms','worship','standing',31.85925,-88.69969,'site','view','drive','','1891',
  'A wooden Carpenter Gothic church built in 1891 on High Street, the old state highway through Shubuta. The form says it is now four bays wide because of an addition of 1931, with towers on both front corners, the north one taller and more ornate.',
  'Weatherboard walls on brick piers with concrete-block infill, mostly stained-glass windows and a pair of corner towers. Interior not checked. The form lists it as a working church of the Shubuta United Methodist congregation.',
  'A Victorian Carpenter Gothic village church with twin corner towers.',
  'Owned by the Shubuta United Methodist Church (1993 form), on High Street (State Highway 45) on the east edge of a residential area. Look from the street; service times were not found.',
  [NR('94000504','Shubuta Methodist Episcopal Church, South'),FORM('94000504','Shubuta Methodist Episcopal Church, South'),W('Shubuta Methodist Episcopal Church, South')],brick='no',bcol='none',conf='mixed',
  archw='Register form: builder and architect unknown'),
]
PIN_NOTES={
'kingston-methodist-church':'Register coordinate; the aerial under the trees does not show the roof plainly, so the pin marks the general spot beside the road.',
'pine-ridge-presbyterian-church':'Register coordinate; a building shows on the aerial at the pin.',
'washington-methodist-church-ms':'Register coordinate; a building shows on the aerial at the pin.',
'saragossa-natchez':'Register coordinate; a building shows on the aerial at the pin.',
'quitman-depot':'Register coordinate; a building shows on the aerial at the pin.',
'shubuta-methodist-church':'Register coordinate; a building shows on the aerial at the pin.',
}
