# December 28, 2026: Desha County, Arkansas (Arkansas City, McGehee, Dumas, Rohwer and Watson). Sources: National
# Register nomination forms (tools/form.py), the state's "Walks through History" tour scripts for Arkansas City,
# McGehee and Dumas, the Arkansas Register, the Encyclopedia of Arkansas, Arkansas State Parks, Historical Marker
# Database pages and Wikimedia Commons photographs. Pins checked on July and August 2025 aerials. Nothing was checked
# on the ground.
from data_b import N

EOA='https://encyclopediaofarkansas.net/entries/'
NR='https://npgallery.nps.gov/AssetDetail/NRIS/'
HM='https://www.hmdb.org/m.asp?m='
TOUR='https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/'
TMCG=['State walking tour of McGehee (2014)',TOUR+'mcgehee_tour_script_201417d17f3f-b5be-40d2-8d38-10d0fb72e17e.pdf?sfvrsn=124f0866_5']
TAC=['State walking tour of Arkansas City (2011)',TOUR+'arkansas-city-tour-script-2011c8e61766-520d-45da-b0c2-7572e3055a81.pdf?sfvrsn=deb7409_5']
TDU=['State walking tour of Dumas (2017)',TOUR+'dumas-tour-scripte901a678-ece9-4b0c-9b25-59057b3e9df3.pdf?sfvrsn=bf593bbc_5']
TOWN=['Encyclopedia of Arkansas: Arkansas City',EOA+'arkansas-city-875/']

BATCH={'key':'ar_dshk','label':'Arkansas: Desha County','added':'2026-12-28 02:10'}

PLACES=[
N('yancopin-bridge','Yancopin Bridge','Watson','ar','rail','standing',33.95536,-91.20587,'exact','open','hike','','1903–1906',
  'A great abandoned railroad bridge across the Arkansas River, deep in the woods. It was built for the Memphis, Helena and Louisiana Railway: work began in 1903 and trains first crossed on March 1, 1906. It has a lift span for boats, and a swing span added after the Second World War when the river channel moved. Union Pacific took it out of service in 1992 and gave it to the state for the Delta Heritage Trail.',
  'Rust-brown steel trusses on tall piers over water and sandbars, with the lift towers and the swing span. The state parks call it about half a mile long.',
  '',
  'Delta Heritage Trail State Park (Arkansas State Parks, 870-572-2352). Park guides lead a hike to the bridge from the Yancopin trailhead, 9871 Great River Road, Watson, about 3 miles there and back; February 6, 2027 was a listed date. The trail does not yet cross the river. Do not go out on the bridge or climb it on your own.',
  [['Arkansas State Parks: Discover the Yancopin Bridge hike','https://www.arkansas.com/state-parks/experiences/park-events/discover-the-yancopin-bridge-hike'],['Wikipedia: Yancopin Bridge','https://en.wikipedia.org/wiki/Yancopin_Bridge'],['Encyclopedia of Arkansas: Yancopin',EOA+'yancopin-desha-county-6584/']],
  brick='no',th=[33.94036,-91.21921],thn='Yancopin trailhead lot, 9871 Great River Road',hours='Guided park hikes on some dates',stars=4),

N('arkansas-city-commercial-district','Cotham Drug Store and the old Desoto Avenue stores','Arkansas City','ar','shop','standing',33.60557,-91.20369,'exact','view','walk','','1900–1910',
  'Three storefronts, the oldest left in what was a busy river town until the 1927 flood moved the Mississippi away. The Cotham Drug Store (about 1900) and the Red Star Grocery (1900) stand side by side facing the levee. John George Reitzammer, a German immigrant, built the grocery, which was a bakery and grocery until 1979. The Ramus Brothers Market (1910), of poured concrete, faces Sprague Street just north.',
  'A two-story brick drug store with a double porch and cast-iron storefront columns made by G. L. Mesker of Evansville, and a lower brick store beside it.',
  '',
  'Private buildings on Desoto Avenue at Sprague Street. Look from the street; do not go in.',
  [['National Register of Historic Places: Arkansas City Commercial District',NR+'99000227'],TAC,['Historical Marker Database: Arkansas City',HM+'299917']],
  brick='yes',bcol='red',stars=3),

N('arkansas-city-high-school','Arkansas City High School (1910)','Arkansas City','ar','school','standing',33.61020,-91.20122,'exact','view','walk','','1910',
  'The town high school of 1910, two stories of red brick with a three-story square tower over an arched door, by the Arkansas architect Clyde A. Ferrell. It cost $20,000. Empty for at least 20 years and nearly condemned in 2003, it was restored by the county and is now the Desha County Courthouse Annex.',
  'The school name over the second-floor level of the tower, brick corners worked like stonework, stone diamonds between tall windows and a low hipped roof.',
  '',
  'Desha County government building. Look from outside; go in only on county business.',
  [['National Register of Historic Places: Arkansas City High School',NR+'84000005'],TAC],
  brick='yes',bcol='red',arch='Clyde A. Ferrell',archw='The state walking tour',stone='ARKANSAS CITY HIGH SCHOOL.',stonew='a 2014 photograph on Wikimedia Commons shows the words on the tower',stars=3),

N('pindall-law-office','X. O. Pindall Law Office','Arkansas City','ar','shop','standing',33.60695,-91.20291,'exact','view','walk','','c. 1882',
  'A small red brick law office built about 1882 (the state tour says about 1888), of brick said to be made from local clay. X. O. Pindall, who practiced here, was acting governor of Arkansas from 1907 to 1909. The building later served the levee board and for many years held the town museum.',
  'One story of red brick with arched windows and patterned brick along the roofline, and a high front porch up a flight of steps on turned posts.',
  '',
  'At Capitol Street and Kate Adams Avenue. The marker says it was given to the University of Arkansas at Monticello in 2013. Look from the street.',
  [['National Register of Historic Places: X. O. Pindall Law Office',NR+'98000832'],['Historical Marker Database: X. O. Pindall Law Office',HM+'299918'],TAC],
  brick='yes',bcol='red',conf='mixed',stars=3),

N('st-clements-church-arkansas-city','St. Clement’s Episcopal Church','Arkansas City','ar','worship','standing',33.60928,-91.20337,'exact','view','walk','','1901',
  'A small Gothic Revival church of 1901. The wing on its side is a barracks moved from the Rohwer camp, where Japanese Americans were held during the Second World War. By 2011 no regular congregation had met for decades, though a candlelight service was held at Christmas, and the Arkansas City Museum was inside.',
  'A steep roof and pointed windows, with the long barracks wing attached.',
  '',
  'At 700 Morning Star Avenue. It has held the town museum; no opening days were found. Look from the street.',
  [TAC,TOWN],
  brick='?',stars=3),

N('st-john-missionary-baptist-arkansas-city','St. John Missionary Baptist Church','Arkansas City','ar','worship','standing',33.60920,-91.20479,'site','view','walk','','1930',
  'A congregation founded in 1877 by the Reverend John Smith, long one of the largest Black churches in the town. The flood of 1927 forced it off Kate Adams Street, and in 1930 Parrish Frazier built this Craftsman-style church. John H. Johnson, who later founded Ebony and Jet magazines, attended it as a boy.',
  'A gabled church at the corner of Morning Star and Capitol, with a cornerstone of 1930.',
  '',
  'An active congregation when the state listed it in 2003, at 709 Morning Star Street. Look from the street; service times were not checked.',
  [['Arkansas Register: St. John Missionary Baptist Church','https://www.arkansasheritage.com/arkansas-register/st-john-missionary-baptist-church'],TAC],
  brick='?',builder='Parrish Frazier',archw='Arkansas Register summary',stars=2),

N('arkansas-city-methodist-church','Arkansas City United Methodist Church','Arkansas City','ar','worship','standing',33.60702,-91.20360,'site','view','walk','','c. 1880',
  'Built about 1880 to face Kate Adams Avenue. About 1888 a tornado knocked it off its piers, and it was repaired and turned to face Capitol Street as it does now. Some accounts say instead that the storm destroyed the first church and this one was built in 1888.',
  'A small church in a plain country form of the Gothic Revival, facing Capitol Street.',
  '',
  'Arkansas City United Methodist Church, on Capitol Street. Look from the street; service times were not checked.',
  [TAC],
  brick='?',conf='mixed',stars=2),

N('desha-county-old-jail','Old Desha County Jail','Arkansas City','ar','jail','standing',33.60952,-91.20201,'site','view','walk','','c. 1900',
  'The county’s small brick jail, probably built about 1900 with the present courthouse to replace one of the early 1880s. The front held the jailer’s office and the back the prisoners. A gallows stood beside it, gone by 1917.',
  'The small building just east of the courthouse.',
  '',
  'County ground beside the Desha County Courthouse, Robert S. Moore Avenue. Look from outside; no opening days were found.',
  [TAC],
  brick='?',stars=2),

N('furr-house-arkansas-city','Hubert and Ionia Furr House (the “gray stone”)','Arkansas City','ar','house','standing',33.60692,-91.20141,'exact','view','walk','','1910',
  'Built in 1910 by the timber man Hubert Furr and Ionia Furr. The ground floor of this Dutch Colonial house is concrete block cast to look like rough stone, so townspeople called it the gray stone. It is the only house of that block left in Arkansas City.',
  'Rock-faced block below, wood shingles in the side gables and two long dormers, and a full porch on four fluted columns.',
  '',
  'Private home at 702 Desoto Avenue. Look from the street.',
  [['National Register of Historic Places: Hubert and Ionia Furr House',NR+'10001197'],TAC],
  brick='no',stars=2),

N('dickinson-moore-house','Dickinson–Moore House','Arkansas City','ar','house','standing',33.60793,-91.20355,'exact','view','walk','','c. 1915',
  'A Craftsman house set on a five-foot brick foundation against floods, built by the family of Col. J. W. Dickinson, a planter and lawyer who gave the land for the courthouse. In the 1927 flood only its tip showed above the water, and it survived. A town tour brochure dates it to 1911.',
  'A white weatherboard house raised high off the ground, with a porch on square brick pillars, open rafter ends and knee braces.',
  '',
  'Private home at 707 Robert S. Moore Avenue. Look from the street.',
  [['National Register of Historic Places: Dickinson-Moore House',NR+'10001192'],TAC],
  brick='no',bcol='painted',conf='mixed',stars=2),

N('thane-house-arkansas-city','Thane House (1919)','Arkansas City','ar','house','standing',33.60734,-91.20002,'exact','view','walk','','1919',
  'Henry Thane, born in Germany, was a lawyer, mayor, state senator and sawmill owner who did much to build up Arkansas City. In 1919 he had this brick Craftsman house built where an earlier Thane home stood, designed by the Little Rock firm of Thompson and Harding.',
  'A long, low brick house under a tile gable roof, green in a 2015 photograph, with a bay by the door and a screened porch at one end.',
  '',
  'Private home. Look from the street.',
  [['National Register of Historic Places: Thane House',NR+'82000810'],TAC],
  brick='yes',bcol='red',arch='Thompson and Harding',archw='National Register record; the state walking tour names Charles L. Thompson',stars=2),

N('mcgehee-missouri-pacific-depot','McGehee Missouri Pacific Depot (1910)','McGehee','ar','rail','standing',33.62855,-91.39536,'exact','view','drive','','1910',
  'The depot of 1910 that replaced a wooden one, built by the Iron Mountain line. At one time nine passenger trains a day stopped here; regular passenger service ended about 1965. It became a local history museum.',
  'Red brick with cast-stone sills and belt course, a red tile roof on wide eaves with triangular braces, and a shaped gable in the Spanish manner.',
  '',
  'On Railroad Street beside the Union Pacific tracks. Stay off the tracks. Museum days were not found.',
  [['National Register of Historic Places: Missouri Pacific Depot, McGehee',NR+'92000616'],TMCG],
  brick='yes',bcol='red',stars=2),

N('van-noy-eating-house-mcgehee','Van Noy Eating House (WWII Japanese American Internment Museum)','McGehee','ar','rail','standing',33.62822,-91.39510,'exact','open','drive','','1906',
  'Railroaders called it the beanery: a place for passengers to eat in the days before dining cars, run for the railroad by the Van Noy company of Kansas City. The state tour dates it to 1906, the National Register to about 1910. Since April 2013 it has been a museum about the Japanese Americans held at the Rohwer and Jerome camps.',
  'A long, low brick building under a red tile hipped roof with wide eaves, south of the depot.',
  '',
  'World War II Japanese American Internment Museum, 100 South Railroad Street. Its own days and times were not confirmed; check before you go.',
  [['National Register of Historic Places: Van Noy Eating House',NR+'10001154'],['Encyclopedia of Arkansas: the museum',EOA+'World-War-II-Japanese-American-Internment-Museum-11962'],TMCG],
  brick='yes',bcol='red',hours='?',conf='mixed',stars=3),

N('mcgehee-city-jail','McGehee City Jail (1908)','McGehee','ar','jail','standing',33.62694,-91.39570,'exact','view','walk','','1908–1936',
  'A tiny brick jail of three cells with a poured concrete roof, built in 1908 beside a city hall and fire station that are gone. It served until a new city building opened in 1936, mostly for people picked up for drunkenness, theft or disturbing the peace. Prisoners more than once attacked its brick walls, and at least one got out through them.',
  'Three doors of flat iron straps in a whitewashed brick front under a brick cornice. Boards on the middle door carry the jail’s name and years. Vines covered much of it in a 2015 photograph.',
  '',
  'At the southwest corner of South 1st and Pine streets, beside the sidewalk. Look from the street.',
  [['National Register of Historic Places: McGehee City Jail',NR+'10001149'],['Encyclopedia of Arkansas: McGehee City Jail',EOA+'mcgehee-city-jail-19164/'],TMCG],
  brick='no',bcol='painted',stars=3),

N('mcgehee-post-office-1937','Old McGehee Post Office (1937)','McGehee','ar','post','standing',33.62892,-91.39750,'exact','view','walk','','1937',
  'A Colonial Revival post office of 1937, designed under Louis A. Simon, the Treasury’s supervising architect, on the corner where McGehee’s first school had stood. It was the post office until 1999.',
  'A one-story red brick building with a cupola, toothed trim under the eaves, big small-paned windows and a rounded hood over the door. A 1963 addition is on the north side.',
  '',
  'At 2nd and Oak streets. Look from the street.',
  [['National Register of Historic Places: McGehee Post Office',NR+'09001245'],TMCG],
  brick='yes',bcol='red',arch='Louis A. Simon',archw='National Register form and the state walking tour',stars=2),

N('temple-meir-chayim','Temple Meir Chayim','McGehee','ar','synagogue','standing',33.62906,-91.39950,'exact','view','walk','','1947',
  'The synagogue built for the Jewish families of McGehee, Dermott, Eudora and the country round, who had long met in homes. No architect was hired: the merchant Sam Wolchansky drew the plans after visiting other temples and churches. It was completed in 1947 and dedicated on May 1, 1949.',
  'Buff brick in a restrained Romanesque Revival, with arched stained glass and a Mission-style parapet. Over the door is a tablet of the Ten Commandments from the 1872 temple at Camden.',
  '',
  'At 4th and Holly streets. Look from the street; whether it still holds services was not checked.',
  [['National Register of Historic Places: Temple Meir Chayim',NR+'99000470'],TMCG],
  brick='no',bcol='buff',arch='Sam Wolchansky',archw='The state walking tour: no architect was hired, and the McGehee merchant drew the plans',stars=3),

N('parnell-sharpe-house','Parnell–Sharpe House','McGehee','ar','house','standing',33.63083,-91.39803,'exact','view','walk','','1936',
  'A French-style house of 1936, built for Buren F. Sharpe and Mildred Parnell Sharpe; the National Register form names Buren Sharpe as its architect or builder.',
  'A round tower with a cone roof, dark red textured brick with stone corner blocks and a steep slate roof. It was partly covered in vines in a 2016 photograph.',
  '',
  'Private home at the southeast corner of North 2nd and Lynn streets. Look from the street.',
  [['National Register of Historic Places: Parnell-Sharpe House',NR+'89001594']],
  brick='yes',bcol='red',builder='Buren Sharpe',archw='National Register form lists Buren Sharpe as architect or builder',stars=3),

N('dumas-commercial-historic-district','Old Main Street, Dumas','Dumas','ar','town','standing',33.88716,-91.49179,'site','public','walk','','1905–1938',
  'The old business street beside the railroad. The Porter Building of about 1905 is the oldest; David Oscar Porter built five buildings on the east side of Main Street between 1905 and 1938. The Merchants and Farmers Bank of 1913, by the architect Charles L. Thompson, is the grandest front. Dante’s Department Store, of about 1925, still had its painted slogan, “You furnish the girl, we furnish the home,” in 2017.',
  'Brick storefronts around Main and Waterman streets, the bank with its two Ionic columns, and painted wall signs.',
  '',
  'Public streets and sidewalks; the buildings are private businesses.',
  [['National Register of Historic Places: Dumas Commercial Historic District',NR+'07000446'],['Encyclopedia of Arkansas: Dumas Commercial Historic District',EOA+'dumas-commercial-historic-district-19161/'],TDU],
  brick='yes',bcol='red',stars=3),

N('kemp-cotton-gin-rohwer','Kemp Cotton Gin','Rohwer','ar','industry','standing',33.76150,-91.27651,'exact','view','drive','','c. 1950–1975',
  'A small cotton gin of the middle of the last century, built about 1950 by O. O. Kemp. It ran until 1975, when, like many small gins, it closed. The gin house, the bookkeeper’s office, the scale house and the pump house were still together when it was listed in 2005.',
  'A long corrugated metal gin house with a low brick office in front of it.',
  '',
  'Private property on County Road 227, west of Highway 1. Look from the road; do not go onto the property.',
  [['National Register of Historic Places: Kemp Cotton Gin Historic District',NR+'05000491']],
  brick='some',stars=2),
]

PIN_NOTES={
 'yancopin-bridge':'On the bridge deck over the river, seen on the August 2025 aerial.',
 'arkansas-city-commercial-district':'On the corner drug store, matched to the August 2025 aerial and the marker position.',
 'arkansas-city-high-school':'On the roof of the school building.',
 'pindall-law-office':'On the small white-roofed building at Capitol and Kate Adams, matched to the marker position and photographs.',
 'st-clements-church-arkansas-city':'On the steep-roofed church with its side wing.',
 'st-john-missionary-baptist-arkansas-city':'On the gabled building at the street corner; no photograph was found to confirm it.',
 'arkansas-city-methodist-church':'On the church-shaped building facing Capitol Street; no photograph was found to confirm it.',
 'desha-county-old-jail':'On the building just east of the courthouse; no photograph was found to confirm it.',
 'furr-house-arkansas-city':'On the house at 702 Desoto Avenue.',
 'dickinson-moore-house':'On the house under the trees.',
 'thane-house-arkansas-city':'On the large house in its grounds.',
 'mcgehee-missouri-pacific-depot':'On the northern red-roofed building beside the tracks.',
 'van-noy-eating-house-mcgehee':'On the southern red-roofed building beside the tracks.',
 'mcgehee-city-jail':'At the small building by the sidewalk, matched to the position recorded with a photograph. It is partly under a tree on the aerial.',
 'mcgehee-post-office-1937':'On the old post office at 2nd and Oak.',
 'temple-meir-chayim':'On the gabled building at 4th and Holly.',
 'parnell-sharpe-house':'On the house with the many-angled roof.',
 'dumas-commercial-historic-district':'At Main and Waterman streets, the middle of the district.',
 'kemp-cotton-gin-rohwer':'On the long metal gin house.',
}
