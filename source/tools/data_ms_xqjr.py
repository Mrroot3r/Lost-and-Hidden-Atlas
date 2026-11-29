# November 29, 2026: seven places in Mississippi, claimed with choose.py --thinnest (Mississippi had 74 places). Claiborne County
# (Port Gibson and Alcorn) and Leflore County (Greenwood, in the Delta). Sources opened in this session: National
# Register records and forms (tools/form.py), Wikipedia as raw text, the Greenwood Commonwealth, Delta Daily News and Visit
# Greenwood pages, and web search results that quote other pages (marked where used).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'ms_xqjr','label':'Mississippi: Port Gibson, Alcorn and Greenwood','added':'2026-11-29 00:40'}

def NR(n,t): return L('National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def FORM(n,t): return L('National Register form: '+t,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%n)

PLACES=[
N('canemount-alcorn','Canemount','Alcorn','ms','landmark','standing',31.89460,-91.12616,'site','view','drive','','1850s',
  'Canemount is a brick Italianate plantation house of the mid-1850s, built for the Murdock family on a rise above State Highway 552, north of Alcorn State University. The Register form of 1982 calls it the finest Italianate house in Claiborne County and one of the most unusual in the state. A historical marker dates the house to about 1855 and says an earlier house of about 1826 stood on the site (read in a search result; the marker page was not opened).',
  'A story-and-a-half painted brick house with a wide gallery on all four sides, paired wooden columns on the front, and a railing of spindle panels radiating from diamonds. Inside, the form describes a central hall with double parlors, marble mantels, plaster ceiling medallions, odd door surrounds with an oval dent in the side pieces, and a stair along the hall wall. Several 19th-century outbuildings (an office building, a dairy, tenant houses, a carriage house) were listed in 1982. Whether they all stand now was not checked. Interior not open as far as any source says.',
  'The finest Italianate house in the county, with its outbuildings, on 1,100 acres.',
  'Private; the federal land map also shows the pin inside a state wildlife management area named Canemount, which was not checked. The form (1982) names a Louisiana owner who had just bought it from a hunting club and begun a restoration; who owns it now was not checked. The house can be seen from State Highway 552 about a mile and a half north of Alcorn State University. Stay on the highway; the drive is private.',
  [NR('82000572','Canemount'),FORM('82000572','Canemount'),W('Canemount')],brick='no',bcol='painted',
  arch='',archw=''),
N('port-gibson-oil-works','Port Gibson Oil Works mill building','Port Gibson','ms','industry','standing',31.96521,-90.99047,'site','view','drive','','1882–2002',
  'The Port Gibson Oil Works began crushing cottonseed in 1882 and is counted among the first cottonseed oil mills in the country. Its two-story brick mill was still working when the Register listed it in 1979, after machinery upgrades in 1930 and 1955. The plant closed in 2002, after about 120 years (a search result quoting a 2002 newspaper). Port Gibson Brick and Manufacturing, the brickyard company, was started about 1880 by men who also founded the Oil Works.',
  'A two-story brick mill on Anthony Street among other plant buildings and tanks, closed for more than twenty years; the aerial used for this entry still shows the mill buildings and the tanks. A 2022 photo blog (read as a search result) describes it overgrown, with the gates locked; in 2012 a crew was taking out the machines. Whether the building still stands in 2026 was not checked, and nothing says the public may go in.',
  'A cottonseed mill from the 1880s, shut since 2002.',
  'Private, closed industrial property. Look from Anthony Street only; do not enter the grounds. Owner not found.',
  [NR('79003422','Port Gibson Oil Works Mill Building'),W('Port Gibson Oil Works Mill Building'),L('Port Gibson Brick and Manufacturing Company, Register form for the Old Brickyard Place','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/79003423_text'),L('World of Decay: oil mill, Anthony Street (search result)','https://worldofdecay.blogspot.ca/search/label/Oil%20mill')],brick='?',conf='mixed'),
N('old-depot-port-gibson','Old Depot (Yazoo and Mississippi Valley Railroad depot), Port Gibson','Port Gibson','ms','rail','standing',31.95562,-90.98765,'exact','view','drive','stations','1882–1893',
  'The one-story frame depot was built in 1882, when the Yazoo and Mississippi Valley Railroad was incorporated and its line was rebuilt through Port Gibson, then renovated and enlarged in 1892–93, when the railroad was joined to the Louisville, New Orleans and Texas as part of what became the Illinois Central. The state survey of 1979 found it turned into a restaurant and lounge in 1977.',
  'A hip-roofed frame building with tongue-and-groove boards inside and out, a warehouse alongside, a waiting room on the south and a ticket office on the north. In 1979 a round cage of iron pipes still divided the room, with seating on the east for white passengers and on the west for Black passengers. What is inside now, and whether it is still a restaurant, was not checked.',
  'A railroad depot that still has its segregated waiting room (as of 1979).',
  'Standing at 1202 Market Street (1979 address). Look from the street. Current use, owner and hours were not found, so it is shown as view only.',
  [NR('79003421','Old Depot Restaurant and Lounge'),FORM('79003421','Old Depot Restaurant and Lounge')],brick='no',bcol='none',conf='mixed'),
N('valley-of-the-moon-bridge','Valley of the Moon Bridge','Port Gibson','ms','landmark','standing',32.01777,-90.87705,'site','public','drive','','c. 1925–1930',
  'A single-lane steel Parker through-truss bridge, 147.6 feet long and 19.5 feet wide with a wooden deck, over Bayou Pierre on Willows Road, a county road northeast of Port Gibson. It is named for a nearby plantation. Its date is not recorded; the Register form puts it about 1925–1930. A 1986 survey found ten of its type left in the state, and by 2002 six of those had been lost or abandoned.',
  'The truss with its wooden deck, on a quiet county road. Whether it is still open to traffic was not checked.',
  '',
  'On Willows Road, a county road (the Register form lists county ownership for the bridges of this survey; this one was not named). Park well off the road and look from either end; the bridge is one lane wide.',
  [NR('05000561','Valley of the Moon Bridge'),FORM('05000561','Valley of the Moon Bridge')],brick='no',bcol='none',conf='mixed'),
N('chamberlain-hunt-academy-port-gibson','Chamberlain-Hunt Academy','Port Gibson','ms','civic','standing',31.94583,-90.98611,'site','view','drive','','1879–2014',
  'A boarding school founded in 1830 as Oakland College at Lorman. When the state bought the Oakland campus for Alcorn A&M, the school started again in Port Gibson in 1879 and took the names of its founder Jeremiah Chamberlain and the planter David Hunt. It closed in 2014, was sold to a private buyer, and did not open for the next school year (Wikipedia).',
  'A campus of brick Georgian Revival buildings listed as a district for work of 1900–1924, among them Guthrie Hall and McComb Hall. One account says McComb Hall had serious deferred maintenance before the school closed. What the campus is used for now was not checked.',
  '',
  'Private campus on the south side of Port Gibson between US 61 and State Road 547. Look from the public streets.',
  [NR('79003411','Chamberlain-Hunt Academy Historic District'),FORM('79003411','Chamberlain-Hunt Academy Historic District'),W('Chamberlain-Hunt Academy')],brick='?',conf='mixed'),
N('keesler-bridge-greenwood','Keesler Bridge','Greenwood','ms','landmark','standing',33.52175,-90.18421,'exact','public','walk','','1925',
  'A 290-foot steel swing-span truss bridge of 1925 across the Yazoo River at Fulton Street, beside Greenwood\'s Cotton Row. It replaced a one-lane iron draw bridge of 1894, whose iron was carried 40 river miles south to build the Silent Shade Bridge (which later fell into the river). It was named a Mississippi Landmark in 1987 and listed on the Register in 1988; the city held a centennial ceremony on June 5, 2025. Sources differ on the truss type (Howe, Pratt) and on the date of its restoration (2000, or 2002–03 at $1.6 million).',
  'The swing span on its concrete pier, still carrying traffic. A bridge plaque names the builder as the Riley-Bailey Construction Company of St. Louis.',
  '',
  'Owned by the City of Greenwood (Register bridge form); open to the public on foot or by car; Cotton Row on the south bank has parking along the street.',
  [NR('88002489','Keesler Bridge'),FORM('88002489','Keesler Bridge'),L('Delta Daily News: Keesler Bridge centennial (2025)','https://www.deltadailynews.com/?p=1482537'),L('Greenwood Commonwealth: a century-old recycling tale of two bridges','https://www.gwcommonwealth.com/century-old-recycling-tale-two-bridges'),L('Visit Greenwood: 100 years of the Keesler Bridge','https://www.visitgreenwood.com/?p=5318')],brick='no',bcol='none',
  builder='Riley-Bailey Construction Co.',archw='Register bridge survey form, from the bridge plaque'),
N('wesley-memorial-methodist-greenwood','Wesley Memorial Methodist Church','Greenwood','ms','worship','standing',33.51392,-90.18113,'exact','view','walk','','1921',
  'A brick Gothic Revival church of 1921, designed by the Greenwood architect Frank R. McGeoy for a Black Methodist congregation. A brick gymnasium joined to the church by a short hyphen was part of the complex; before integration the church hall was a venue for school basketball games and graduations.',
  'A photograph on Wikimedia Commons shows red brick walls with pointed-arch windows. The Register form (1985) describes a gabled east front with a corner tower, a projecting center bay with double-leaf doors, and a seven-bay side wall with buttresses. Interior not checked.',
  '',
  'An active church at 800 Howard Street. Look from the street; service times and visiting were not checked.',
  [NR('85003461','Wesley Memorial Methodist Episcopal'),FORM('85003461','Wesley Memorial Methodist Episcopal'),L('Wikimedia Commons: Wesley Memorial Methodist Episcopal (3).jpg','https://commons.wikimedia.org/wiki/File:Wesley_Memorial_Methodist_Episcopal_(3).jpg')],brick='yes',bcol='red',
  arch='Frank R. McGeoy',archw='Register form, 1985'),
]

PIN_NOTES={
 'canemount-alcorn':'Register point and Wikipedia agree. On the aerial the house stands about 45 m south-west of the pin, so the pin marks the site.',
 'port-gibson-oil-works':'Wikipedia coordinate, checked on the aerial.',
 'old-depot-port-gibson':'Register point; checked on the aerial.',
 'valley-of-the-moon-bridge':'Register point; on the aerial the bridge lies about 40 m west of the pin, so the pin marks the site.',
 'chamberlain-hunt-academy-port-gibson':'Wikipedia point at the campus; checked on the aerial.',
 'keesler-bridge-greenwood':'Register point on the bridge; checked on the aerial.',
 'wesley-memorial-methodist-greenwood':'Register point; checked on the aerial.',
}
