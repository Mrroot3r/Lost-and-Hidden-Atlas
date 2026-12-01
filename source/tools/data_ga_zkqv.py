# December 1, 2026: Georgia, a first scatter across the state's thinnest ground: Thomasville (Thomas County, south Georgia)
# and Cartersville, Cassville and Rydal (Bartow County, north Georgia). Facts come from the National Register records and
# forms (npgallery, read with tools/form.py), Wikipedia (tools/wiki_raw.py) and the search-result text of the museums'
# own pages for hours. Pages of the managing bodies themselves could not be opened here, so hours are marked as taken
# from search results.
from data_b import N
from data_ma import W

BATCH={'key':'ga_zkqv','label':'Georgia: Thomasville and Bartow County','added':'2026-12-01 22:33'}

NP='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('thomas-county-courthouse-thomasville','Thomas County Courthouse, Thomasville','Thomasville','ga','civic','standing',30.83922,-83.98182,'site','view','walk','','1858–1888',
  'The courthouse on North Broad Street was designed by the architect John Wind and built in 1858, and the Park Service gives 1888 as its second significant year. It is the county\'s working courthouse and was listed on the National Register in 1970. It is also part of the Thomasville Commercial Historic District.',
  'A clock-towered courthouse in the middle of the old business district. The nomination form describes porticos on the Broad Street and Jefferson Street fronts, with brick columns and walls scribed to look like stone blocks. What the later alterations changed was not checked, and the interior was not checked.',
  '',
  'Owned by Thomas County and in daily use; look from the street. Park in the downtown streets. Public hours of the offices not checked.',
  [W('Thomas County Courthouse (Georgia)'),['National Register record 70000224',NP+'70000224']],
  brick='?',arch='John Wind',archw='The Park Service record for the listing names John Wind as architect.'),

N('thomasville-depot','Thomasville Depot','Thomasville','ga','rail','standing',30.83398,-83.98398,'exact','view','walk','stations','1914–1979',
  'The two-storey depot was built in 1914 for the Atlantic Coast Line Railroad in a Mission and Spanish Revival style. It served the Atlantic Coast Line, its successor the Seaboard Coast Line, and Amtrak, and passenger service ended in 1979 when the Floridian stopped running. The listing covers the depot, a train-shed platform and a Railway Express Agency building.',
  'The Park Service photographs show the depot and train shed, a former restaurant end, the separate white waiting room and dining room of the segregation era, and offices upstairs. What the building is used for now, and whether it can be entered, were not checked.',
  '',
  'Reached from West Jackson Street (US 319). Current owner and use not checked, so treat it as look-from-outside.',
  [W('Thomasville station (Georgia)'),['National Register record 88000609',NP+'88000609']],
  brick='yes',bcol='red'),

N('bnai-israel-synagogue-thomasville','B\'nai Israel Synagogue, Thomasville','Thomasville','ga','worship','standing',30.83674,-83.97759,'exact','view','walk','','1909–1913',
  'A one-storey, gable-front brick synagogue built in 1913 in the Romanesque Revival style, with brick pilasters and round-arched windows. Behind the sanctuary is a hip-roofed brick social hall. The form calls it a plain building of the kind small Jewish congregations put up in Georgia, and says the sanctuary is Orthodox in its plan. It was listed on the National Register in 1997.',
  'Inside, according to the form, the sanctuary has wood floors, beaded wainscoting and ceiling, and the ark with the Torah at the south-west end. The congregation was still small and active at the time of one 2020 article. The cemetery that is part of the listing is separate from the building, on the edge of town, and was not located.',
  '',
  'A congregation\'s own building, so no regular visiting hours were found. Look from South Crawford Street, and write to the congregation before hoping to see inside.',
  [W('B\'nai Israel Synagogue and Cemetery'),['National Register record 97001193',NP+'97001193'],['National Register nomination text','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/97001193_text']],
  brick='yes',bcol='red',conf='mixed'),

N('church-of-the-good-shepherd-thomasville','Church of the Good Shepherd, Thomasville','Thomasville','ga','worship','standing',30.83974,-83.98803,'exact','view','walk','','1894–1908',
  'An Episcopal church on Oak Street. The listing has three buildings: the church (1894), a parish hall of 1896 that was changed in 1907 to 1912 and again in 1923, and a vicarage of 1908. Together the church and hall form a U-shaped group. The Park Service gives its areas of significance as architecture, religion and Black education.',
  'The Park Service photographs show the church, the sanctuary and altar, the assembly hall on two floors, and the rectory. The listing calls the style Late Victorian. Services and visiting times were not checked.',
  '',
  'An active church; look from Oak Street. Hours and service times not checked.',
  [W('Church of the Good Shepherd (Thomasville, Georgia)'),['National Register record 86003581',NP+'86003581']],
  brick='?'),

N('bethany-congregational-church-thomasville','Bethany Congregational Church, Thomasville','Thomasville','ga','worship','standing',30.82049,-83.98618,'exact','view','walk','','1891–1914',
  'A small wood-framed church with a Latin-cross plan and simple Gothic touches, founded on February 1, 1891 by the American Missionary Association as the chapel of the Allen Normal and Industrial School for Black students. The school ran from 1885 to 1933 and its buildings were pulled down in 1935; the church stayed. The first church stood on brick piers and was enlarged and altered to its present look about 1914. Andrew Young took up its pastorate in 1955.',
  'The form describes a steep roof and Gothic window details. Whether the first church\'s portico survives was not checked, and the interior was not checked.',
  '',
  'An active United Church of Christ congregation at 112 Lester Street; look from the street. Service times not checked.',
  [W('Bethany Congregational Church (Thomasville, Georgia)'),['National Register record 85000453',NP+'85000453']],
  brick='?'),

N('martha-poe-dogtrot-house','Martha Poe Dogtrot House','Metcalf','ga','landmark','standing',30.69308,-83.84920,'area','ask','drive','','c. 1850–1876',
  'A dogtrot house of two hewn-log pens under one roof with an open breezeway between them, later closed in, built between about 1850 and 1876 and believed to have been a stage stop. In 1876 Martha Poe, a Black woman, bought it with four acres for 24 dollars. It was later taken into the Mayhaw Plantation hunting preserve, which added two brick chimneys, new flooring and a barn about 1946.',
  'A rare surviving log dogtrot. Seen only as a listing: no source opened says whether the public may go near it, and the spot is a Park Service point for a house on private hunting land.',
  '',
  'On private land that is part of a hunting and shooting preserve. Ask the owner first; do not enter.',
  [W('Martha Poe Dogtrot House'),['National Register record 98000569',NP+'98000569']],
  conf='mixed',brick='?'),

N('old-bartow-county-courthouse','Old Bartow County Courthouse (Bartow History Museum)','Cartersville','ga','civic','standing',34.16707,-84.79614,'exact','open','walk','','1869–1902',
  'A two-storey Italianate brick building of 1869, the county\'s second courthouse and its first in Cartersville. It was given up in 1902 for a new courthouse nearby, partly because court had to stop whenever trains passed on the railroad beside it. It was later a warehouse and furniture store, and since December 2010 it has been the Bartow History Museum.',
  'Load-bearing brick laid in English bond, divided by pilaster-like piers, with segmental-arched windows below and round-arched ones above, and paired wooden brackets under the cornice (from the Register survey, which also noted a modern storefront added at the front). Inside is a museum of the county.',
  '',
  'Museum at 4 East Church Street, downtown Cartersville; admission charged (search results quoted the museum\'s page as $9 for adults). Street parking downtown. Hours as quoted by the museum\'s page in a web search result, not opened directly.',
  [W('Old Bartow County Courthouse'),['National Register record 80000972',NP+'80000972'],['Bartow History Museum: visit','https://bartowhistorymuseum.org/visit/']],
  hours='Monday to Saturday 10 a.m. to 5 p.m.; closed New Year\'s Day, July 4 and Thanksgiving',brick='yes',bcol='red'),

N('grand-theatre-cartersville','Grand Theatre, Cartersville','Cartersville','ga','civic','standing',34.16643,-84.79540,'exact','view','walk','','1924–1929',
  'A Beaux Arts movie theatre built in 1924 and remodelled in 1929, with load-bearing brick walls and a front of off-white terra cotta. Parts of the walls of an earlier theatre on the site, which burned, were built into it. The Register form says it stands apart from the plainer brick buildings around it in downtown Cartersville.',
  'The terra-cotta front is the thing to see. Whether it still shows films or is used for something else now was not checked, and the interior was not checked.',
  '',
  'Downtown Cartersville; look from the sidewalk. Use and hours not checked.',
  [['National Register record 84000893',NP+'84000893']],
  brick='some',bcol='red'),

N('corra-harris-house-rydal','Corra Harris House, Study and Chapel','Rydal','ga','landmark','standing',34.37122,-84.75749,'area','ask','drive','','1913–1935',
  'The hilltop home of the writer Corra White Harris, who bought it in 1913 and wrote there. The group has a mid-19th-century log house, a log study and library of about 1915, a stone chapel built in 1935 of local stone, and a barn and outbuilding. She is best known for A Circuit Rider\'s Wife (1910) and wrote fourteen novels.',
  'Two log buildings and a small stone chapel on a hill above rolling country. Present owner and whether it opens to visitors were not checked.',
  '',
  'Ownership and visiting not checked; treat as private and ask first.',
  [['National Register record 97000249',NP+'97000249']],
  conf='mixed',brick='?'),

N('noble-hill-school-cassville','Noble Hill School (Noble Hill-Wheeler Memorial Center)','Cassville','ga','civic','standing',34.24330,-84.85447,'exact','open','drive','','1923',
  'A school for Black children in Cassville dated 1923 by the Park Service, listed on the National Register in 1987. Its photographs show a front facade and two classrooms, east and west. Search results name it a Rosenwald school and today it is a museum, the Noble Hill-Wheeler Memorial Center.',
  'A small schoolhouse with two classrooms, kept as a museum of the school and the community.',
  '',
  'Museum at 2361 Joe Frank Harris Parkway; admission free according to a search result. Hours as quoted by two listing pages in a web search, not from the museum\'s own page; call ahead.',
  [['National Register record 87001103',NP+'87001103'],['Noble Hill-Wheeler Memorial Center (Explore Georgia)','https://exploregeorgia.org/cartersville/arts-culture/museums/noble-hill-wheeler-memorial-center']],
  hours='Tuesday to Saturday 9 a.m. to 4 p.m. (from a listing; call ahead)',conf='mixed',brick='?'),

N('pine-log-methodist-campground','Pine Log Methodist Church and Campground','Rydal','ga','worship','standing',34.34891,-84.72546,'area','view','drive','','1842–1888',
  'A Methodist church, campground and cemetery near Rydal. The Park Service gives 1842 to 1888 as its years. Its photographs show a tabernacle in the centre of a ring of wooden tents, a meeting bell hanging in the tabernacle rafters, the church and the burying ground beside a railroad underpass.',
  'The tabernacle with the tents round it is the sight: the form\'s photographs show rows of small tents on the south-west and north sides. Only the photographs of the form could be read, so the buildings\' dates and use today were not checked.',
  '',
  'A church campground; ownership and visiting times not checked. Look from the public road and ask first about the camp itself.',
  [['National Register record 86002176',NP+'86002176']],
  conf='mixed',brick='?'),
]

PIN_NOTES={
 'thomas-county-courthouse-thomasville':'Park Service coordinate; the aerial shows several large buildings near it, so the pin marks the courthouse square only.',
 'thomasville-depot':'Park Service coordinate; checked on the aerial.',
 'bnai-israel-synagogue-thomasville':'Park Service coordinate; checked on the aerial.',
 'church-of-the-good-shepherd-thomasville':'Park Service coordinate; checked on the aerial.',
 'bethany-congregational-church-thomasville':'Park Service coordinate; checked on the aerial.',
 'martha-poe-dogtrot-house':'Park Service coordinate for a house on private land; the aerial shows only woodland, so the pin marks the vicinity.',
 'old-bartow-county-courthouse':'Park Service coordinate; checked on the aerial.',
 'grand-theatre-cartersville':'Park Service coordinate; checked on the aerial.',
 'corra-harris-house-rydal':'Park Service coordinate; the aerial shows only woodland, so the pin marks the vicinity.',
 'noble-hill-school-cassville':'Park Service coordinate; checked on the aerial.',
 'pine-log-methodist-campground':'Park Service coordinate; the aerial shows the burying ground, tabernacle and tents close by, so the pin marks the area.',
}
