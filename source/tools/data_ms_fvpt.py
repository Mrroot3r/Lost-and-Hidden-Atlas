#!/usr/bin/env python3
# Alcorn County, Mississippi (Corinth, Rienzi, Jacinto), batch ms_fvpt, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs), the National
# Register forms (single places, the Downtown Corinth, Midtown Corinth and Rienzi Commercial districts), the Siege and
# Battle of Corinth National Historic Landmark form, the National Park Service, the Department of Veterans Affairs, the
# American Battlefield Trust, the Crossroads Museum, Preservation in Mississippi, The Takeout and Wikipedia.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
NHL=L('National Historic Landmark form, Siege and Battle of Corinth sites','https://npgallery.nps.gov/NRHP/GetAsset/NHLS/91001050_text')

BATCH={'key':'ms_fvpt','label':'Mississippi: Alcorn County','added':'2026-12-27 02:44'}

PLACES=[
N('liddon-castle-corinth','Liddon Castle (B. F. Liddon House)','Corinth','ms','mansion','standing',34.93659,-88.51672,'site','view','walk','','c.1907–1908',
'A house built about 1907 by Benjamin Franklin Liddon, a Corinth banker and theater owner who was his own architect. He joined '
'a rough stone mansion with a crenellated tower to a porch of tall Corinthian columns. A preservation blog says the limestone '
'came from Moulton, Alabama, and that one African American stonemason worked the whole front.',
look='A two-story house of rough, squared stone with a round battlemented tower at one corner, four fluted columns under a '
'pediment and dormers in the roof. The blog speaks of mosaic tile floors and leaded glass inside, which visitors do not see.',
accn='804 Webster Street. A private home: look from the street only. It was reported as being restored in 2018.',
links=[L('Preservation in Mississippi: Liddon Castle','https://misspreservation.com/101-mississippi-places-to-see-before-you-die/liddon-castle-corinth/'),
MD(2588),DIST(52,'Midtown Corinth Historic District')],
arch='B. F. Liddon',archw='The Midtown Corinth district form and Preservation in Mississippi say Liddon designed it.',
brick='no',bcol='none',stars=4),

N('citizens-savings-bank-corinth','Citizens Savings Bank Building','Corinth','ms','bank','standing',34.93423,-88.51961,'exact','view','walk','','c.1903–1904',
'A three-story bank of about 1903 and 1904, designed by the Corinth designer B. F. Liddon in the heavy Romanesque manner of '
'H. H. Richardson. The state inventory calls it perhaps the best surviving Richardsonian Romanesque commercial building in '
'Mississippi.',
look='Rough-faced stone walls, a round turret over the corner door, an arched porch carried on one squat column, round-arched '
'openings and a carved scroll frieze above the shopfronts.',
accn='601 Cruise Street, at the corner of Franklin Street, downtown. See it from the sidewalk; interior not checked.',
links=[MD(2231),DIST(18,'Downtown Corinth Historic District')],
arch='B. F. Liddon',archw='The Downtown Corinth district form says the local designer B. F. Liddon designed it.',
brick='no',bcol='none',stars=3),

N('alcorn-county-courthouse-corinth','Alcorn County Courthouse','Corinth','ms','gov','standing',34.93495,-88.51899,'exact','view','walk','','1918',
'The county courthouse, dedicated in 1918 after a fire of 1917 destroyed the courthouse of 1880. N. W. Overstreet of Jackson '
'designed it in brick and terra cotta, Neo-Classical with touches of the Prairie style.',
look='Six columns over a two-tier stair, clock faces at the corners of the top story, short terra cotta pilasters between the '
'attic windows and a deep cornice. A statue of Colonel William P. Rogers, put up in 1895 and moved here in 1920, stands in the grounds.',
accn='609 Waldron Street. A working courthouse on its own block; the grounds are seen from the sidewalks. Opening hours not checked.',
links=[MD(2321),DIST(18,'Downtown Corinth Historic District')],
arch='N. W. Overstreet',archw='The Downtown Corinth district form says the courthouse was built to the designs of N. W. Overstreet.',
brick='no',bcol='buff',stars=3),

N('corinth-depot-crossroads-museum','Corinth Depot (Crossroads Museum)','Corinth','ms','rail','standing',34.93391,-88.52232,'exact','open','walk','stations','c.1917',
'The depot of about 1917 where two railroads that date from before the Civil War cross, the third depot on the spot. The '
'junction is why both armies fought for Corinth in 1862. The Crossroads Museum has been in the building since 2007.',
look='A long, low station bent into a V to face both lines, with stucco walls over a brick base and wide eaves.',
accn='221 North Fillmore Street. The Crossroads Museum charges 5 dollars for adults (children 12 and under free) and takes group '
'bookings at 662-287-2130. The tracks beside it are working railroad: stay off them.',
hours='Tuesday to Friday 10 a.m. to 3 p.m., Saturday 10 a.m. to 2 p.m.',
links=[L('Crossroads Museum: visit','https://www.crossroadsmuseum.com/visit-us'),MD(2329),W('Corinth station (Mississippi)')],
brick='some',bcol='red',stars=3),

N('coliseum-theatre-corinth','Coliseum Theatre','Corinth','ms','theatre','standing',34.93406,-88.51850,'exact','view','walk','','1924',
'A movie palace and stage house of 1924, designed and built by B. F. Liddon with about a thousand seats on the main floor, a '
'mezzanine and a two-tier balcony. It has ornate plaster and white marble inside, and in 1932 it got an air conditioning '
'system cooled by artesian well water.',
look='A two-story front with a tall arched entry, smaller arched doors and quoined pilasters, and behind it the long brick '
'walls of the auditorium.',
accn='404-408 Taylor Street. Owned by Alcorn County and run as the Corinth Coliseum Civic Center, according to Preservation in '
'Mississippi. Opening times and tours not checked; see the front from the street.',
links=[W('Coliseum Theatre (Corinth, Mississippi)'),
L('Preservation in Mississippi: Coliseum Theatre','https://misspreservation.com/101-mississippi-places-to-see-before-you-die/coliseum-theatre-corinth/'),
NR(2295),MD(2295)],
arch='B. F. Liddon',builder='B. F. Liddon',archw='The National Register form says it was designed and built by Benjamin Franklin Liddon.',
brick='some',bcol='mixed',stars=3),

N('corinth-high-school-1938','Corinth High School of 1938','Corinth','ms','school','standing',34.94322,-88.51222,'exact','view','drive','','1938',
'A high school built in 1938 with Public Works Administration money, in the Streamlined Moderne style. The state inventory '
'also gives it the name Corinth Junior High School.',
look='Long bands of red and brown brick, rounded corners and columns at the entrances, carved panels over the doors and the '
'school name set into the front.',
accn='1000 Fifth Street. It is a school: see the front from the street and do not walk the grounds in school hours.',
links=[MD(2374)],
brick='yes',bcol='red',stars=3),

N('old-post-office-corinth','Old U.S. Post Office','Corinth','ms','post','standing',34.93565,-88.52042,'exact','view','walk','','1913; repaired 1925–1929',
'A post office finished in 1913. A fire on December 28, 1924 badly damaged it, and it was repaired and enlarged and in use '
'again in 1929. It stopped being a post office in 1987.',
look='Red brick laid in Flemish bond with limestone trim, a front of four engaged Doric half-columns carrying a frieze of '
'triglyphs, three arched openings between them and stone corner blocks.',
accn='515 Fillmore Street, at the corner of Foote Street. The state inventory also lists it under the name Farmers and Merchants '
'Bank; see it from the sidewalk. Present use and hours not checked.',
links=[NR(2266),MD(2266),DIST(18,'Downtown Corinth Historic District')],
arch='James Knox Taylor; James A. Wetmore',
archw='The state inventory says it was designed under James Knox Taylor, Supervising Architect of the Treasury, and repaired after the fire under James A. Wetmore.',
brick='yes',bcol='red',trig='yes',legow='The National Register form says the portico columns carry an entablature "embellished with the triglyph-and-metope motif".',stars=2),

N('borroums-drug-store-corinth',"Borroum's Drug Store and Soda Fountain",'Corinth','ms','shop','standing',34.93463,-88.51934,'exact','open','walk','','c.1870–1875',
'A drug store with a soda fountain, run by the same family for more than 150 years and called the oldest of its kind in '
'Mississippi. Dr. Andrew Jackson Borroum opened the business, and a grandson added the soda fountain in the 1930s. The brick '
'building it is in dates from about 1870 to 1875.',
look='A two-story brick front in the Italianate manner with arched upper windows and a toothed cornice; the shopfront was '
'changed in the 1960s. A 2013 photograph shows the upper front painted dark, with white window arches. The draw is the old soda '
'fountain inside.',
accn='604 Waldron Street, facing the courthouse block. A working business. Hours not checked.',hours='?',
links=[L('The Takeout: the history of Borroum\'s','https://www.thetakeout.com/1760580/mississippi-borrums-drug-store-soda/'),
MD(2319),DIST(18,'Downtown Corinth Historic District')],
brick='no',bcol='painted',stars=3),

N('baxter-block-corinth','Baxter Block','Corinth','ms','shop','standing',34.93482,-88.52009,'exact','view','walk','','1898',
'A two-story brick store block of 1898 in the Romanesque Revival style, built by B. M. Nelson. The Downtown Corinth district '
'form counts it among the major buildings of the business district of that time.',
look='Seven bays of round-arched windows between brick pilasters, bands of brick in a second color, and a parapet with a '
'panel naming the block and the year. The shopfronts are newer.',
accn='506-508 Waldron Street, downtown. See it from the sidewalk; interior not checked.',
links=[MD(2309),DIST(18,'Downtown Corinth Historic District')],
builder='B. M. Nelson',archw='The Downtown Corinth district form names B. M. Nelson as the builder.',
stone='Erected by B.M. Nelson, 1898',stonew='The Downtown Corinth district form quotes a stone panel on the front.',
brick='yes',bcol='red',stars=2),

N('fillmore-street-chapel-corinth','Fillmore Street Presbyterian Church (Chapel)','Corinth','ms','worship','standing',34.93701,-88.51994,'exact','view','walk','','1871',
'A Cumberland Presbyterian church built in 1871, the oldest church building left in Corinth. The front with its two towers '
'comes from a remodeling that the state inventory dates to 1898 and the district form to about 1900 to 1905. The congregation '
'merged in the 1950s and the building passed to the Methodist church beside it.',
look='A Gothic front of old brick with worn white paint, a tall tower with a red spire, a smaller steeple on the other side, '
'pointed stained glass windows, stepped buttresses and a crenellated brick cornice.',
accn='711 Fillmore Street. It belongs to a church: see the outside from the sidewalk. Whether visitors may go in was not checked.',
links=[MD(2433),DIST(52,'Midtown Corinth Historic District')],
brick='no',bcol='painted',conf='mixed',stars=3),

N('waldron-street-christian-church-corinth','Waldron Street Christian Church','Corinth','ms','worship','standing',34.93437,-88.51851,'exact','view','walk','','1911–1912',
'A brick church built in 1911 and 1912 on the Akron plan, mixing Gothic Revival and Dutch Colonial Revival.',
look='Red brick with stepped gables capped in stone, a large pointed window with crossing tracery in the middle of each front, '
'round vents above and stepped buttresses by the doors.',
accn='700 Waldron Street, at Taylor Street. See it from the sidewalk; service times and interior not checked.',
links=[MD(2325),DIST(18,'Downtown Corinth Historic District')],
brick='yes',bcol='red',stars=2),

N('corinth-clothing-company-building','Corinth Clothing Manufacturing Company Building','Corinth','ms','industry','standing',34.93168,-88.51946,'exact','view','walk','','1897–1898',
'A garment factory finished in 1898, later used by the Adams Machine Company and Berry Motors. It is one of the few industrial '
'or mill buildings from before about 1905 left in Mississippi.',
look='A long, narrow two-story brick building, now painted white, with shallow pilasters between rows of tall windows and a '
'gable end toward the street.',
accn='700 Tate Street. See it from the street; present use and interior not checked.',
links=[NR(2354),MD(2354)],
brick='no',bcol='painted',stars=2),

N('corinth-national-cemetery','Corinth National Cemetery','Corinth','ms','burial','standing',34.92653,-88.51014,'site','open','walk','cemeteries,forts','1866',
'A national cemetery laid out in 1866 for Union dead from the Battle of Corinth and the fighting around it. By late 1870 it '
'held more than 5,688 burials, 3,895 of them unknown.',
look='Rows of white stones, the four-foot brick wall of 1872 with its concrete coping, the wrought iron gates on granite '
'piers, and the superintendent\'s lodge of 1934 with a brick ground floor and half-timbered gables.',
accn='Cemetery Street, southeast of the courthouse. Run by the Department of Veterans Affairs.',
hours='Open daily 8 a.m. to sunset',
links=[L('Department of Veterans Affairs: Corinth National Cemetery','https://www.cem.va.gov/cems/nchp/corinth.asp'),NR(2624),MD(2624)],
brick='?',stars=3),

N('battery-f-corinth','Battery F earthwork','Corinth','ms','fort','traces',34.94793,-88.55148,'exact','public','walk','forts','1862',
'One of the outer batteries that Union troops built in the early summer of 1862 to guard Corinth, designed by Captain Frederick '
'E. Prime. On October 3, 1862, two guns of the 3rd Ohio Battery and an Iowa brigade held it, and Confederates took it that '
'evening.',
look='A crescent of earth about 150 feet long, the bank three to six feet high with a ditch in front, facing northwest toward '
'the railroad it covered.',
accn='At Bitner Street and Davis Street, on the west side of town, among newer houses. The National Park Service gives it as stop '
'5 of the fourth Corinth tour of Shiloh National Military Park. Who holds title to the plot, parking and hours were not checked. '
'Do not climb on the banks.',
links=[L('National Park Service: Battery F','https://www.nps.gov/places/tour-4-stop-5-battery-f.htm'),
L('American Battlefield Trust: Battery F','https://www.battlefields.org/visit/heritage-sites/battery-f'),NHL,NR(2616)],
brick='no',bcol='none',stars=3),

N('harper-road-earthworks-corinth','Harper Road Union earthworks','Corinth','ms','fort','traces',34.97633,-88.50148,'exact','view','drive','forts','1862',
'Union rifle pits dug during the advance on Corinth in the spring of 1862 by the divisions of Generals Hurlbut and Davies. '
'The state inventory calls it the best preserved earthwork left from the siege.',
look='A bank running north and south beside the road, about 1,160 feet long, three to four feet high and ten to twelve feet '
'wide, under pine and hardwood trees.',
accn='On the west side of Harper Road, about 1,000 feet south of Mississippi Highway 2, north of town. Ownership not checked: '
'look from the road and do not cross fields or fences.',
links=[NHL,MD(2619)],
brick='no',bcol='none',stars=2),

N('jacinto-doctors-office','Jacinto Doctor\'s Office','Jacinto','ms','civic','standing',34.76168,-88.42845,'site','view','drive','','c.1873',
'A tiny wooden doctor\'s office built for Dr. A. L. Moorman at Bexar, in Marion County, Alabama, and later moved to Jacinto. '
'The state inventory says it was supposedly built about 1840 but more likely about 1873.',
look='A one-room gable-fronted building with a painted false front of scalloped trim, small ornaments and two tall windows '
'beside the door.',
accn='In the Jacinto historic grounds near the old courthouse. See it from outside; opening days and interior not checked.',
links=[MD(2657)],
brick='some',bcol='red',conf='mixed',stars=3),

N('rienzi-commercial-district','Rienzi business district','Rienzi','ms','town','standing',34.76599,-88.52817,'site','view','walk','','c.1900–1930',
'The little business center of Rienzi grew up from about 1859 beside the Mobile and Ohio Railroad. The buildings standing now '
'date from about 1900 to 1930, several of them put up or repaired after a tornado in 1913.',
look='A few one- and two-story brick stores around Front Street and Main Street. The C. B. Curlee Store of about 1913 at 87 Main '
'Street kept its shopfront and interior, the warehouse beside it has a stepped parapet, and the J. B. Perry building at 90 Main '
'has cast iron pilasters. Details are from the 1996 district form.',
accn='Front Street and Main Street. See the fronts from the street.',
links=[DIST(63,'Rienzi Commercial Historic District'),MD(2669)],
brick='?',stars=2),

N('bynum-house-rienzi','Dr. Joseph M. Bynum House','Rienzi','ms','house','standing',34.76194,-88.52779,'exact','view','walk','','1876–1877',
'A Gothic Revival cottage built in 1876 and 1877, also known as the Robbins House.',
look='A story-and-a-half wooden house with a steep center gable, carved bargeboards along the eaves, pointed upper windows '
'and a metal roof.',
accn='48 South Front Street. A private home: look from the street only.',
links=[NR(2678),MD(2678)],
brick='no',bcol='none',stars=2),

N('oak-home-corinth','Oak Home','Corinth','ms','house','standing',34.93735,-88.51927,'site','view','walk','','1857',
'A house of 1857 that was the headquarters of Confederate General Leonidas Polk from late March to May 29, 1862. It was '
'enlarged and restyled in a Colonial manner about 1930.',
look='A Greek Revival cottage with sidelights and a transom round the front door, a balustrade and urns on the added bedroom '
'wing and a breezeway to the garage.',
accn='At the northeast corner of Bunch and Fillmore Streets. A house: look from the street only.',
links=[NHL,MD(2436)],
brick='?',stars=2),

N('fish-pond-house-corinth','Fish Pond House','Corinth','ms','house','standing',34.93549,-88.51418,'exact','view','walk','','1857',
'A house of 1857 that was General P. G. T. Beauregard\'s headquarters from late March to May 29, 1862. It is said to take its '
'name from a rooftop cupola that held a water tank and has since been removed.',
look='A one-story weatherboard house with a deep cornice trimmed with small drop-like ornaments, a porch on square columns and '
'sidelights and a transom at the door. One account calls the cornice millwork original; the district form says the drops may '
'date from about 1925 to 1930.',
accn='708 Kilpatrick Street, at Childs Street. A house: look from the street only.',
links=[NHL,DIST(52,'Midtown Corinth Historic District'),MD(2498)],
brick='some',bcol='red',conf='mixed',stars=2),
]

PIN_NOTES={
'liddon-castle-corinth':'Set on the house roof on the aerial picture, 14 m west of the state inventory point; trees hide the outline.',
'citizens-savings-bank-corinth':'Set on the corner building at Cruise and Franklin Streets on the aerial picture, a few metres from the address point.',
'alcorn-county-courthouse-corinth':'The state inventory point, on the courthouse roof.',
'corinth-depot-crossroads-museum':'The state inventory point, on the V-shaped depot roof.',
'coliseum-theatre-corinth':'The state inventory point, at the theatre on Taylor Street.',
'corinth-high-school-1938':'The state inventory point, on the school roof.',
'old-post-office-corinth':'The state inventory point, on the building.',
'borroums-drug-store-corinth':'The state inventory point, on the store block.',
'baxter-block-corinth':'The state inventory point, on the block.',
'fillmore-street-chapel-corinth':'The state inventory point, on the red church roof.',
'waldron-street-christian-church-corinth':'The state inventory point, on the church roof.',
'corinth-clothing-company-building':'The state inventory point, on the long factory roof.',
'corinth-national-cemetery':'The state inventory point, on the drive among the rows of graves.',
'battery-f-corinth':'On the crescent bank, which shows clearly in the bare-ground laser survey; trees hide it from the air.',
'harper-road-earthworks-corinth':'The state inventory point; the bank shows in the bare-ground laser survey beside the road.',
'jacinto-doctors-office':'The state inventory point, on a small roof north of the courthouse.',
'rienzi-commercial-district':'At the C. B. Curlee Store, 87 Main Street, from the state inventory.',
'bynum-house-rienzi':'Set on the house on the aerial picture, 22 m from the state inventory point.',
'oak-home-corinth':'The state inventory point, on a roof among trees.',
'fish-pond-house-corinth':'The state inventory point, on the house roof.',
}
