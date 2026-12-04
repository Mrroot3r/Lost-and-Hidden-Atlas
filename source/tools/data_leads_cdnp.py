# December 4, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Sources opened: the National Register record and form for Wasatch Academy (78002690) and the Buffalo Zoo Entrance Court
# (13000305); Heritage NL's page for the Old RC Schoolhouse at Fogo and the Town of Fogo Island's attractions page; HMdb's
# Potter Hill panel and an architect's newspaper column on the Stone School House at Hoosick; Northern Public Radio,
# WGIL and the Asylum Projects wiki on Mayo General Hospital at Galesburg; Wikipedia (Adelphi University, Pratt Institute,
# Buffalo Zoo) and the restoration architects' pages for Higgins Hall in Brooklyn; the Buffalo Zoo's visit page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_cdnp','label':'Leads settled: Wasatch Academy, Galesburg, Fogo, Brooklyn, Hoosick, Buffalo','added':'2026-12-04 06:51'}

PLACES=[
N('wasatch-academy-mount-pleasant','Wasatch Academy campus','Mount Pleasant','ut','inst','standing',39.54444,-111.45833,'area','view','walk','','1890s–1930s',
  "A Presbyterian mission school that the Reverend Duncan McMillan opened in 1875 for families in Mount Pleasant who had left the Latter-day Saints church; it became a college-preparatory boarding school in 1912 and is still one. Its campus, two blocks round a large green on the south-west side of town, was listed on the National Register in 1978 as a historic district of buildings from the 1890s to the late 1930s. The 1891 administration hall burned in 1933, and the Craighead Administration Building of 1934 stands on its foundation.",
  look="The Register form lists brick Victorian houses taken over by the school (Lincoln Hall, about 1893, with Eastlake porch trim; Indiana Hall, about 1900, with rusticated stone arches and art-glass transoms; the President's House, about 1895, with a horseshoe arch of rough stone over the entry), Finks Dormitory (1913–14), Johns Gymnasium (1921) with three arches of darker brick, the brick and cast-stone Gothic First Presbyterian Church (1922) with a Norman tower, and the Craighead buildings of the 1930s, set round a green with old Lombardy poplars and firs. Interiors not checked.",
  accn="A working private boarding school owned by its board of trustees. Look from the town streets; whether visitors may walk the grounds was not checked.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78002690'),L('National Register nomination form (1978)','https://npgallery.nps.gov/GetAsset/6cd4b7fe-f1ec-4388-b797-029ef38b06d3'),W('Wasatch Academy')],
  brick='?'),

N('mayo-general-hospital-galesburg','Mayo General Hospital (Galesburg State Research Hospital)','Galesburg','il','inst','standing',40.97128,-90.36182,'area','view','drive','','1943–1985',
  "An Army hospital for wounded soldiers of the Second World War, begun in May 1943 on 155 acres on the edge of Galesburg; seventy-seven brick buildings were finished by that December, joined by long enclosed corridors. The Army gave it up to the state in September 1946. After a few years as a satellite campus of the University of Illinois it became the Galesburg State Research Hospital, a state mental hospital that took its first patients in 1950, held about 3,000 at its peak in the late 1950s and closed in 1985.",
  look="Many of the original brick buildings still stand and are used as an office and business park (Hawthorne Centre). Some stand empty: in November 2025 the city bought one of the old hospital buildings, 566 Hawthorne Court, empty since 2008, in order to pull it down.",
  accn="The buildings belong to private businesses and the city. Look from the public streets of the business park; do not go into empty buildings.",
  links=[L('Northern Public Radio: Army abandons massive hospital complex (2021)','https://www.northernpublicradio.org/wnij-news/2021-09-20/this-week-in-illinois-history-army-abandons-massive-hospital-complex-september-20-1946'),L('WGIL: Galesburg buys WWII-era outbuilding (2025)','https://www.wgil.com/?p=688626'),L('Asylum Projects: Galesburg State Research Hospital','https://asylumprojects.org/index.php/Galesburg_State_Research_Hospital')],
  brick='?'),

N('old-rc-schoolhouse-fogo','Old RC Schoolhouse','Fogo','nl','civic','standing',49.714799,-54.282524,'site','open','walk','','1888',
  "A one-room wooden schoolhouse built about 1888 beside Our Lady of the Snows Roman Catholic Church on Fogo's Main Street; Fogo's Catholic congregation ran the school from 1888 to 1969. A letter to the Twillingate Sun in January 1889 describes a Christmas fundraiser held in the new school room towards finishing it, opened by Father Walker. It is a Registered Heritage Structure and now a schoolhouse museum.",
  look="A steep-roofed, single-storey white and green building with long multi-paned wooden windows down each side, a small porch on the gable end with a panelled door on each side (said to be one for girls and one for boys), wooden shingles and a brick chimney at the front from the days of the woodstove. Inside it keeps its one-room layout as a museum.",
  accn="Owned and opened by the Town of Fogo Island as one of its heritage museums, at 4 Silver Street next to the Roman Catholic church. The town's page gives $5 a building or a museum pass for its ten heritage properties. Parking not checked.",
  links=[L('Heritage NL: Old RC Schoolhouse','https://heritagenl.ca/heritage-property/old-rc-school-house-registered-heritage-structure/'),L('Town of Fogo Island: museums','https://townoffogoisland.ca/home/attractions.htm'),L('Museums NL: Old School House Museum','https://museumsnl.ca/business/old-school-house-museum/')],
  hours='June to September, 10 a.m. to 6 p.m., seven days a week (the Town of Fogo Island\'s page)',brick='?'),

N('higgins-hall-pratt-brooklyn','Higgins Hall (old Adelphi Academy)','Brooklyn','nyc','civic','standing',40.68807,-73.96432,'site','view','walk','','',
  "Pratt Institute's School of Architecture, a Romanesque Revival landmark one block south of the main campus in Clinton Hill, counted as part of the Clinton Hill Historic District. Wikipedia's Adelphi University article says the Adelphi Academy, the preparatory school founded in 1863 from which Adelphi University grew, began at 412 Adelphi Street and later moved to Clinton Hill, and that the building that housed it is now Pratt's School of Architecture; which of the academy's buildings this is, and when it was built, was not confirmed. A four-alarm fire in 1996 destroyed the central wing and gutted the north wing to its masonry shell.",
  look="Two old masonry wings, north and south, with a glass centre section put in between them after the fire (Rogers Partners, with Steven Holl Architects). The fire laid bare the building's six earlier stages of construction; arched openings, timber lintels, cast-iron columns and the scars of an earlier fire about a century before were kept in the rebuilding, and the new courts are paved with red brick saved from the fire. Interior not checked.",
  accn="Owned by Pratt Institute and in daily use as a school. Look from St. James Place and Lafayette Avenue. The Clinton-Washington Avenues subway station is across the street.",
  links=[W('Adelphi University'),W('Pratt Institute'),L('Rogers Partners: Pratt Institute School of Architecture','https://www.rogersarchitects.com/pratt-institute-school-of-architecture/'),L('ArchDaily: Higgins Hall insertion','https://www.archdaily.com/920948/pratt-institute-higgins-hall-insertion-steven-holl-architects')],
  conf='mixed',brick='yes',bcol='red'),

N('stone-schoolhouse-hoosick','Stone School House','Hoosick','renss','civic','standing',42.85194,-73.34677,'site','view','drive','','1842',
  "A one-room stone school at the corner of NY 7 and NY 22, built by the Tibbits family for the children of their tenant farmers. A column by the architect Jane Griswold Radocchia gives 1842, and the builder as John Grant, an Irish stonemason hired by Sarah Bleeker Tibbits, whose family's country seat is now the Hoosac School and Tibbits State Park; it was used as a school until 1917.",
  look="Grey stone walls under a roof whose eaves sweep outward over the walls, small windows set high, and a wooden lintel over the door that has bent under the stone above it. Interior not checked.",
  accn="Stands at the corner of NY 7 and NY 22 beside a Stewart's shop. Who owns it was not checked: look from the roadside.",
  links=[L('HMdb: Potter Hill panel','https://www.hmdb.org/m.asp?m=290218'),L('Passing By: The Stone School House, Hoosick, NY (2014)','https://passingbyjgr.blogspot.com/2014/09/the-stone-school-house-hoosick-ny.html')],
  brick='no'),

N('buffalo-zoo-entrance-court','Buffalo Zoo Entrance Court','Buffalo','wny','inst','standing',42.94006,-78.85207,'site','public','walk','','1935–1938',
  "The formal entrance to the Buffalo Zoo, founded in 1875 in Delaware Park, laid out between 1935 and 1938 by the architect John Edmonston Brent with Works Progress Administration labour, in place of a plain entrance of about 1924. Brent, the son of the architect Calvin Brent, designed more than sixteen buildings and exhibits at the zoo up to 1957; most are gone, and the Register form calls the entrance court the one piece of his work there that survives whole. It was listed on the National Register in 2013.",
  look="Two drives from Amherst Street and Parkside Avenue curve round a grassy circle to the gates, behind a long fence of rough-cut stone piers and wrought-iron pickets that turns the corner onto Parkside Avenue, where it takes in an open stone bus shelter five bays wide. Cast stone, limestone and sandstone, with both classical and Art Deco touches.",
  accn="Run by the Buffalo Zoo at 300 Parkside Avenue, in Delaware Park; who owns the land was not checked. The court, fence and shelter can be seen from the sidewalks of Parkside Avenue and Amherst Street at any time; the zoo itself charges admission, and its own lot charges for parking.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/13000305'),L('National Register nomination form (2013)','https://npgallery.nps.gov/GetAsset/6e6c7940-fbd9-467c-8c1c-84fbe4595ee4'),L('The Cultural Landscape Foundation: Buffalo Zoo Entrance Court','https://tclf.org/buffalo-zoo-entrance-court'),W('Buffalo Zoo'),L('Buffalo Zoo: visit','https://buffalozoo.org/visit/')],
  hours='The zoo: daily 10 a.m. to 5 p.m., last entry 4 p.m. (the court is outside the gates)',
  brick='no',bcol='none',arch='John Edmonston Brent',builder='Works Progress Administration',archw='The National Register record names John Edmonston Brent and the WPA; the nomination form says Brent designed the court in 1935.'),
]

PIN_NOTES={
'wasatch-academy-mount-pleasant':"Wikipedia's coordinate for the school; the pin marks the campus as a whole.",
'mayo-general-hospital-galesburg':'Address lookup for the Hawthorne Business Center, in the old hospital grounds; the pin marks the complex as a whole.',
'old-rc-schoolhouse-fogo':'Position from the map link on the Heritage NL page for the schoolhouse.',
'higgins-hall-pratt-brooklyn':'Address lookup for 61 St. James Place.',
'stone-schoolhouse-hoosick':'Moved onto the small building in the corner between NY 7 and NY 22, beside the Stewart\'s shop, which is where the sources put the school; the building itself could not be told apart on the aerial as stone.',
'buffalo-zoo-entrance-court':'Moved from the corner of Parkside Avenue and Amherst Street onto the grassy circle of the entrance court seen on the aerial, about 115 m south-west.',
}
