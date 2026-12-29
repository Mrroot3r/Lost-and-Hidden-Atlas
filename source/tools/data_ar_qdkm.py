#!/usr/bin/env python3
# Crittenden County, Arkansas (Marion, Sunset, Earle, Crawfordsville, West Memphis, Gilmore to Turrell), batch ar_qdkm, December 27, 2026.
# Sources: National Register forms, the Arkansas Register, the Encyclopedia of Arkansas, City of Marion historical markers,
# the Diocese of Little Rock, Big River Crossing and Delta tourism pages, and photographs on Wikimedia Commons. Pins were
# looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)

BATCH={'key':'ar_qdkm','label':'Arkansas: Crittenden County','added':'2026-12-27 23:22'}

PLACES=[
N('crittenden-county-bank-marion','Crittenden County Bank and Trust Company','Marion','ar','bank','standing',35.21425,-90.19586,'exact','view','walk','','1919',
'The county\'s oldest bank moved into this new building in 1919 and failed by 1924. Banks kept coming and going in it: the National '
'Register form counts five, the last being Citizens Bank, which stayed until it built new quarters in 1956.',
look='A small temple of a bank: a white-painted limestone front with two fluted Doric columns under a balustrade, and plain red brick '
'sides with stone sills. A city marker says the marble lobby floor, the bronze tellers\' cages and two safes are still inside; the '
'interior has not been checked.',
accn='On the south side of Military Road near the courthouse. Look from the sidewalk.',
links=[NR('84000662'),FORM('cb70cff9-094a-4b3d-8bf5-d4fd2ee3f369','Crittenden County Bank and Trust Company'),HM(116727,'Crittenden Bank and Trust Company')],
brick='some',bcol='red',conf='mixed',stars='3'),

N('marion-hotel-marion-ar','Marion Hotel','Marion','ar','hotel','standing',35.21428,-90.19538,'exact','view','walk','','1911',
'A city marker says a Major Moore designed and built this hotel for Thomas Koser and finished it in December 1911, of native hardwoods, '
'brick and concrete. It began with 31 rooms, three of them with private baths, its own water system and gas lamps, and the Marion post '
'office was in it from 1925 to 1961.',
look='A long brick building with arched upper windows, two dormers with their own little gables, and a white columned porch along the '
'front. The marker says it is U-shaped, to draw air through the second floor, and had pressed tin ceilings.',
accn='107 Military Road. Look from the street; what it is used for today, and whether you can go in, has not been checked.',
links=[HM(116726,'Marion Hotel')],
brick='yes',bcol='red',arch='Major Moore',archw='The City of Marion marker: "Designed and built by Major Moore for Thomas Koser"',stars='3'),

N('rhodes-storefronts-marion','Rhodes Storefronts','Marion','ar','shop','standing',35.21465,-90.19662,'exact','view','walk','','c.1925',
'A fire in the early 1900s destroyed a row of frame businesses on the east side of Court Street; volunteers brought water from Harvard '
'by train and could not save any of them. Josie Rhodes and her daughter Lucy rebuilt with these one-story brick units, each cut off '
'from the next by a fireproof wall.',
look='A low row of one-story shopfronts with a raised sidewalk, some in bare dark brick and some painted.',
accn='Court Street, just north of Military Road, by the courthouse square. Businesses use the units: look from the street.',
links=[HM(116545,'Rhodes Storefronts')],
brick='some',bcol='mixed',stars='2'),

N('marion-colored-high-school-sunset','Marion Colored High School','Sunset','ar','school','standing',35.22132,-90.20200,'exact','view','walk','','1924',
'Built in 1924 with money from the Julius Rosenwald Fund as the first school in Sunset for Black children, and later renamed for '
'James S. Phelix, a leading man of the town. In 1937 the school board said it had no money for another teacher, so principal Walter McMillan offered to raise the salary and '
'charge tuition; with the community\'s money a high school was begun. Students came from as far as Tennessee, Mississippi and Missouri. The school served '
'until integration in 1970.',
look='A long one-story brick school under a hipped roof, with wings added before 1940. A photograph on Wikimedia Commons shows its '
'windows partly boarded and a doorway standing open.',
accn='On Highway 77 in Sunset, just north of Marion. Look from the road; do not go onto the grounds or into the building without '
'permission. The owner today has not been checked.',
name2='Phelix School',
links=[EOA('marion-colored-high-school-4728','Marion Colored High School'),NR('95000349'),FORM('ed2e05f6-64ec-4d4f-a308-a2eee07acacf','Marion Colored High School')],
brick='yes',bcol='red',stars='3'),

N('sacred-heart-church-crawfordsville','Sacred Heart of Jesus Church','Crawfordsville','ar','worship','standing',35.22516,-90.32690,'exact','open','walk','','',
'The Catholic church of Crawfordsville, now served from St. Michael Church in West Memphis. When it was built has not been found.',
look='A small brick church with a round window high in the gable, a white pediment over an arched doorway, a cross on the peak and a '
'statue of Mary out front.',
accn='216 South Main Street. The Diocese of Little Rock lists Mass on Sundays at 8:30 a.m.; otherwise look from the street.',
hours='Sunday Mass 8:30 a.m.',
links=[L('Diocese of Little Rock: Sacred Heart of Jesus Church','https://dolr.org/parishes/sacred-heart-jesus-church-crawfordsville')],
brick='yes',bcol='red',stars='2'),

N('bethel-methodist-church-crawfordsville','Bethel Methodist Episcopal Church','Crawfordsville','ar','worship','standing',35.22785,-90.32443,'exact','view','walk','','1917',
'The congregation was organised in 1850 in a log schoolhouse on Alligator Bayou. This is its third building: Bishop Hiram A. Boaz laid '
'the cornerstone of the brick church on November 11, 1917. The Arkansas Register nomination says John Parks Almand, a well-known '
'Arkansas architect, may have designed it.',
look='A Tudor Revival church with a steep roof clipped at the gable ends, arched entrances, several gables and stained glass. A large '
'education wing was added later.',
accn='1384 Old Highway 64. Look from the road. Service times have not been checked.',
name2='Crawfordsville United Methodist Church',
links=[L('Arkansas Register: Bethel Methodist Episcopal Church','https://www.arkansasheritage.com/arkansas-register/bethel-methodist-episcopal-church')],
brick='?',stars='2'),

N('crawfordsville-main-street','Crawfordsville Main Street','Crawfordsville','ar','town','standing',35.22660,-90.32640,'site','public','walk','','',
'Crawford, who gave the town its name, opened the first store here and became its first postmaster in 1870. What is left of the '
'business street is a short run of old brick stores, some in use and some empty.',
look='Photographs from 2013 show two-story brick commercial blocks, a row of one-story stores with a metal awning, and one front '
'standing with nothing behind it: a frame of red and white brick in a checkerboard pattern around an open gap.',
accn='Walk the sidewalks of Main Street. The buildings are private. The photographs are from 2013, so some may have changed.',
links=[EOA('crawfordsville-crittenden-county-6095','Crawfordsville'),L('Wikimedia Commons: photographs of Crawfordsville','https://commons.wikimedia.org/w/index.php?search=intitle%3A%22Crawfordsville+AR%22&ns6=1')],
brick='some',bcol='mixed',stars='3'),

N('earle-main-street','Downtown Earle','Earle','ar','town','standing',35.27025,-90.46570,'site','public','walk','','',
'Earle grew up beside the railroad built through in 1888, when the widow of Josiah Earle put up a small depot to get trains to stop and '
'named it for her late husband. Timber mills, gins and stores followed, and the brick business blocks are what remains of that town.',
look='Photographs from 2012 show one and two story brick stores along the street, painted signs and bare brick side walls.',
accn='Walk the public sidewalks. The buildings are private. The photographs are from 2012, so some may have changed.',
links=[EOA('earle-crittenden-county','Earle'),L('Wikimedia Commons: photographs of Earle','https://commons.wikimedia.org/w/index.php?search=intitle%3A%22Earle+AR%22&ns6=1')],
brick='some',bcol='mixed',stars='2'),

N('missouri-pacific-depot-earle','Missouri Pacific Depot (Crittenden County Museum)','Earle','ar','rail','standing',35.26967,-90.46540,'exact','open','walk','','1922',
'The last of Earle\'s railroad depots, built in 1922. Passenger and freight stops ended in the 1960s, and the depot now houses the '
'Crittenden County Museum, with exhibits on country doctors, the railroad and Earle-born painter Carroll Cloar.',
look='A long brick and stucco station under a wide hipped roof on L-shaped brackets, with a telegraph operator\'s bay facing the tracks '
'and arched windows. The roof first carried clay tiles.',
accn='1112 Main Street at Commerce Street; the museum\'s phone is 870-792-7374. A sign photographed in 2010 gave Wednesday and Saturday '
'10 to 3 and Sunday 1 to 4. Call before you go.',
hours='?',
links=[NR('86000383'),FORM('19bcc3b9-8c6e-4feb-84f7-47e7265b4516','Missouri Pacific Depot'),EOA('earle-crittenden-county','Earle'),L('Arkansas Delta Byways: Crittenden County Museum','https://deltabyways.com/things-to-do/crittenden-county-museum/')],
brick='some',bcol='red',stars='3'),

N('old-earle-high-school','Old Earle High School','Earle','ar','school','standing',35.27113,-90.47149,'exact','view','walk','','1919',
'Earle\'s high school from 1919 until 1978. A tornado damaged the auditorium in 1939, and the Works Progress Administration built a new '
'one in 1940.',
look='A three-story red brick school in Mission style, with stone trim, shaped parapets and a row of three arches at the door. The '
'sidewalks have the names of graduates written into them.',
accn='Ruth Street and Second Street (US 64B), beside the newer school buildings. Look from the street; it is school ground.',
links=[NR('03000956'),FORM('9406eb9a-b37b-4a5f-8f40-eb7a260ff931','Old Earle High School')],
brick='yes',bcol='red',stars='3'),

N('george-berry-washington-memorial','George Berry Washington Memorial','Earle','ar','burial','standing',35.29729,-90.46702,'exact','view','drive','','1928',
'George Berry Washington, born on Christmas Day 1864, to parents who were very likely enslaved, began buying land in 1893 and became '
'one of the biggest landowners in the county, and a preacher. This was the heart of the plantation. When Washington died in '
'1928 the grave got an angel, the only sculpture of its kind in the county; the Earle painter Carroll Cloar made it the subject of '
'"Angel in a Thorn Patch".',
look='A white angel about five feet tall holding a flower, on a tall marble base cut with a Masonic emblem and the words "Hallelujah! '
'Tis done", with two short columns at the steps. It stands on a low mound in the middle of open farm fields.',
accn='North of Earle beside Highway 149, near where Gibson Bayou meets the Tyronza River. The grave is on private farmland: look from '
'the road, and ask the landowner before walking in.',
links=[NR('94000824'),FORM('7f6ba263-dfaf-435c-b6ab-d122928e43df','George Berry Washington Memorial'),EOA('earle-crittenden-county','Earle')],
brick='no',bcol='none',stars='4'),

N('gibson-bayou-cemetery','Gibson Bayou Cemetery','Earle','ar','burial','standing',35.30572,-90.45949,'site','public','drive','','1865',
'Begun in 1865 and still in use, one of the oldest cemeteries in the county. It is said that workers killed while the railroad was built '
'lie here without stones. Carroll Cloar, who wandered here as a child, painted its dead standing beside their markers. The small white '
'church among the graves is not the old one: that had decayed past repair and was rebuilt between 2004 and 2006.',
look='Old stones under big trees, some broken or mossed over, a tall monument carved as a tree trunk, and a grave inside a rusty iron '
'fence.',
accn='1420 Barton Street (Highway 149). A tourism page says it can be visited at any time, free. A reunion is held on the third Sunday '
'in August.',
links=[L('Great River Road: Gibson Bayou Church and Cemetery','https://greatriverroad.com/ud-attractions/gibson-bayou-church'),L('Arkansas Delta Byways: Gibson Bayou Cemetery','https://deltabyways.com/things-to-do/gibson-bayou-cemetery/')],
brick='no',bcol='none',stars='2'),

N('highway-a7-gilmore-to-turrell','Old Highway A-7 concrete road','Turrell','ar','landmark','standing',35.39688,-90.26843,'site','public','drive','','c.1922',
'About two miles of the main road of the 1920s, still paved with the concrete it was built with. It carried the traffic until the '
'present US 63 was laid to the southwest in 1952.',
look='A narrow, flat, dead straight concrete road, 17 feet for both lanes, poured as one full width with no seam down the middle, '
'running beside the railroad and the fields.',
accn='A public road, now Old US 63, from Acwin Street in Gilmore southeast to Ditch No. 2 in Turrell. Drive it; watch '
'for farm traffic.',
links=[NR('09000313'),FORM('d82aab2b-a872-4b4e-bdcb-5cbe52106393','Highway A-7, Gilmore to Turrell')],
brick='no',bcol='none',stars='2'),

N('dabbs-store-west-memphis','Dabbs Store','West Memphis','ar','shop','standing',35.12999,-90.19356,'exact','view','walk','','1912',
'Built in 1912 across from the depot, on one of the few bits of high ground on this flood plain, when West Memphis was still Hulbert. '
'The west storefront held Hulbert\'s first post office and general store, the Dabbs brothers sold dry goods from the east one, and '
'there were apartments upstairs.',
look='A tall red brick store with a wood canopy across wide shop windows, transom panes with spoke-shaped dividers above it, and a '
'heavy cornice with small teeth. The Register form, written around 1982, describes a pressed tin ceiling inside and an old painted '
'sign on the west side.',
accn='1320 South Avalon Street. Look from the street.',
links=[NR('82002112'),FORM('7b2b056e-fe8a-43e3-b8f8-8ad9c33e33b5','Dabbs Store')],
brick='yes',bcol='red',stars='3'),

N('wilson-power-and-light-ice-plant','Wilson Power and Light Company Ice Plant','West Memphis','ar','industry','standing',35.14691,-90.18355,'exact','view','walk','','c.1930',
'An ice house opened about 1930 by the Wilson Power and Light Company on what was then the main highway, US 70. It was later sold '
'to Arkansas Power and Light, which left the ice business in 1945, and then to private owners. When the Register listed it in 2009 it '
'was still making ice.',
look='A brick plant with a loading dock and a stepped parapet. Set into the brickwork is a tile sign reading "Arkansas Power and Light '
'Co."; the Register form calls the original sign "Wilson Power & Light Company".',
accn='120 East Broadway. An ice business: look from the sidewalk and stay clear of the dock unless you are buying.',
name2='Delta Ice',
links=[NR('09001244'),FORM('2a53a9a1-ef1e-44a5-8f54-1bd07e37d390','Wilson Power and Light Company Ice Plant')],
brick='yes',bcol='red',stone='ARKANSAS POWER AND LIGHT CO.',stonew='A photograph on Wikimedia Commons shows the tile sign set in the front wall',stars='3'),

N('hamilton-apartments-west-memphis','Hamilton Apartments','West Memphis','ar','house','standing',35.15072,-90.18607,'exact','view','walk','','1936',
'A small apartment house of 1936 built to look like one large English cottage.',
look='Two stories, red tapestry brick below and cream stucco with false half-timbering above, a gabled bay over the front door and a '
'porch bay at each end, which began as screened porches and have been glassed in.',
accn='113 West Danner Avenue. People live here: look from the street.',
links=[NR('98000618'),FORM('89d4664f-78a6-4219-989d-3f7f5dc6d2a8','Hamilton Apartments'),W('Hamilton Apartments (West Memphis, Arkansas)')],
brick='yes',bcol='red',stars='2'),

N('johnson-portis-house-west-memphis','Johnson-Portis House','West Memphis','ar','mansion','standing',35.15093,-90.19440,'exact','view','walk','','1936',
'Judge J. C. Johnson had this Tudor Revival estate built from 1936 to 1938, when it stood at the western edge of town. George Mahan Jr. '
'and Everett Woods of Memphis designed it, and Highberger and Park drew up a garden plan that was mostly never carried out.',
look='Brick and half-timbering with cut stone, a roof of clay tiles made to look like slate, tall chimneys with decorative pots and '
'leaded windows with stained glass, plus a guest house, caretaker\'s cottage, chicken coop and brick gates. Trees hide most of it.',
accn='400 North Avalon Street. A private home: look from the street only.',
links=[NR('100001648'),FORM('bf364338-9e27-4d38-8625-af96889908fe','Johnson-Portis House')],
brick='yes',arch='George Mahan Jr.; Everett Woods',archw='The National Register form names both as the architects',stars='2'),

N('lawrie-house-west-memphis','Lawrie House','West Memphis','ar','house','standing',35.15297,-90.17697,'exact','view','walk','','1939',
'J. O. E. Beck gave this house and eleven acres to a daughter, Elizabeth, and her husband Donald Lawrie as a wedding present in 1939. '
'The builder was a man named Mite from Memphis, helped by Monroe Manchester of West Memphis.',
look='A white Colonial Revival house raised on a ground floor of painted brick like a plantation cottage, with a columned porch reached by two '
'stairs that meet in the middle. Newer buildings now stand around it.',
accn='600 North 7th Street. It sits among newer buildings on private grounds: look from the public way.',
links=[NR('96000330'),FORM('5ebdd03e-6bbb-4392-99c1-c228d421d357','Lawrie House')],
brick='no',bcol='painted',stars='3'),

N('west-memphis-old-city-hall','Old West Memphis City Hall','West Memphis','ar','gov','standing',35.14560,-90.18658,'exact','view','walk','','1939',
'Built with help from the Public Works Administration and opened on July 18, 1939, with the city offices, the fire station and the jail '
'all inside. Before that the council met in local businesses. A courtroom was added in 1954 and 1955, and the city\'s municipal court '
'was using the building when the Register listed it in 2010.',
look='A two-story Art Deco block with tall round-arched upper windows and "O. L. Bollinger Building" over the door. It was built in red '
'brick with cast concrete trim and has since been painted cream.',
accn='100 Court Street, a half-circle drive off West Broadway. Look from the street.',
name2='O. L. Bollinger Building',
links=[NR('10000444'),FORM('608d57ad-0fc3-431d-a7b6-7c80f3b69350','West Memphis City Hall')],
brick='no',bcol='painted',stars='2'),

N('harahan-bridge-big-river-crossing','Harahan Bridge (Big River Crossing)','West Memphis','ar','bridge','standing',35.13528,-90.08523,'site','open','walk','','1916',
'Three railroads built this bridge over the Mississippi, finished in 1916, and bolted a one-way wagon road onto each side. The plank roads burned in part in 1928 and were closed to cars and tractors in 1954. '
'Trains still cross, and in 2016 one of the old roadways reopened as a public walkway.',
look='A nearly mile-long walk beside a working rail bridge, a great steel truss with a main span of 791 feet, with the stubs of '
'the old auto roadways and the long approach on the Arkansas side.',
accn='Open daily 6 a.m. to 10 p.m. to walkers and cyclists, from Main Street in Memphis to the West Memphis side. The crossing\'s own '
'page says parking is free on both sides.',
hours='Daily 6 a.m.–10 p.m.',
th=[35.13454,-90.08634],thn='Parking at the Arkansas end, off Dacus Lake Road (mapped by OpenStreetMap)',
name2='Big River Crossing',
links=[EOA('big-river-crossing-12235','Big River Crossing'),L('Big River Crossing','https://www.bigrivercrossing.com/'),W('Harahan Bridge')],
brick='no',bcol='none',stars='4'),
]

PIN_NOTES={
'crittenden-county-bank-marion':'Pin on the narrow building on Military Road, seen on a satellite picture.',
'marion-hotel-marion-ar':'Pin on the U-shaped building, seen on a satellite picture.',
'rhodes-storefronts-marion':'Pin on the row of shops by the courthouse square, seen on a satellite picture.',
'marion-colored-high-school-sunset':'Pin on the school, seen among trees on a satellite picture.',
'sacred-heart-church-crawfordsville':'Pin on the church, seen on a satellite picture.',
'bethel-methodist-church-crawfordsville':'Pin on the church at 1384 Old Highway 64, seen on a satellite picture.',
'crawfordsville-main-street':'Pin on Main Street among the old store buildings, seen on a satellite picture.',
'earle-main-street':'Pin among the downtown store blocks, seen on a satellite picture.',
'missouri-pacific-depot-earle':'Pin on the depot by the tracks, seen on a satellite picture.',
'old-earle-high-school':'Pin on the old school building, seen on a satellite picture.',
'george-berry-washington-memorial':'Pin on the monument, on its round patch of grass in the field, seen on a satellite picture.',
'gibson-bayou-cemetery':'Pin on the church in the cemetery beside Highway 149.',
'highway-a7-gilmore-to-turrell':'Pin near the middle of the old road; the road runs about a mile each way from here.',
'dabbs-store-west-memphis':'Pin on the store on South Avalon Street, seen on a satellite picture.',
'wilson-power-and-light-ice-plant':'Pin on the plant on East Broadway, seen on a satellite picture.',
'hamilton-apartments-west-memphis':'Pin at 113 West Danner Avenue, seen on a satellite picture.',
'johnson-portis-house-west-memphis':'Pin on the house among trees at 400 North Avalon Street.',
'lawrie-house-west-memphis':'Pin on the house among the newer buildings at 600 North 7th Street.',
'west-memphis-old-city-hall':'Pin on the building on Court Street, seen on a satellite picture.',
'harahan-bridge-big-river-crossing':'Pin on the walkway ramp at the Arkansas end, seen on a satellite picture.',
}
