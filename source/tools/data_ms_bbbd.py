#!/usr/bin/env python3
# Hancock County, Mississippi (Bay St. Louis, Waveland, Kiln, Pearlington, Logtown, Santa Rosa), batch ms_bbbd,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record
# pages and survey photographs), the Hancock County Historical Society's pages, the Historical Marker Database, the
# Waveland Ground Zero Museum, INFINITY Science Center, the Picayune Item and Great American Stations. Every pin was
# looked at on an aerial picture (Esri), Logtown's on a leaf-off one.
from data_b import N

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t='Historical marker (Historical Marker Database)'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
DIST=L('Hancock County Historical Society: Old Bay St. Louis Historic District','https://www.hancockcountyhistoricalsociety.com/preservation/nr_district-old-bay-st-louis.htm')
MARKERS=L('Hancock County Historical Society: the county’s state markers','https://www.hancockcountyhistoricalsociety.com/history/magnoliamarkers.htm')

BATCH={'key':'ms_bbbd','label':'Mississippi: Hancock County','added':'2026-12-27 06:13'}

PLACES=[
N('bay-st-louis-depot','Bay St. Louis railroad depot','Bay St. Louis','ms','rail','standing',30.30849,-89.33425,'exact','open','walk','stations','1928–1929',
'The Louisville and Nashville Railroad built this two-story depot in 1928 and 1929 to replace one that burned. The '
'railroad left it in 1993, the city bought and restored it, and it now holds a visitor center and two museums.',
look='A long poured-concrete building under stucco in the Mission style, with curving parapets, pointed Moorish-looking '
'arches around the doors and windows, four-lobed ornaments along the roofline and clay tile coping. Trains still stop '
'at the platform behind it.',
accn='1928 Depot Way. The city owns the building and the parking lot, with a park in front. The Mardi Gras Museum and, '
'upstairs, the Alice Moseley Folk Art Museum (free) are inside; no page read gave their hours.',
links=[MD(8877),L('Great American Stations: Bay St. Louis','https://www.greatamericanstations.com/stations/bay-saint-louis-ms-bas'),
L('Mississippi Gulf Coast National Heritage Area: Alice Moseley museum','https://msgulfcoastheritage.ms.gov/historic/museums/alice-mosley-folk-art-museum/')],
hours='?',brick='no',bcol='none',stars='4'),

N('hancock-county-courthouse','Hancock County Courthouse','Bay St. Louis','ms','gov','standing',30.31087,-89.32818,'exact','view','walk','','1911',
'The county’s courthouse of 1911, by the New Orleans firm Keenan and Weiss, enlarged in 1920. A poured concrete jail '
'was added at the back in 1937. It was badly damaged by Hurricane Katrina in 2005 and then restored.',
look='Tall Ionic columns across the front, with the words HANCOCK COVNTY COVRT HOVSE above them, the Us cut as Vs. The '
'1937 jail behind has plain Art Moderne styling.',
accn='150 Main Street. A working courthouse: see it from the sidewalk; interior not checked.',
links=[MD(8850),MD(102247,'Inventory record: the 1937 jail'),DIST],
arch='Keenan & Weiss; Nolan & Torre; Vinson B. Smith, Jr.',archw='The state inventory record: Keenan and Weiss 1911, Nolan and Torre for the 1920 enlargement, Vinson B. Smith, Jr. for the 1937 jail.',
stone='HANCOCK COVNTY COVRT HOVSE',stonew='A state survey photograph of December 2008 shows the words over the columns.',
brick='no',bcol='painted',stars='3'),

N('old-city-hall-bay-st-louis','Old Bay St. Louis City Hall','Bay St. Louis','ms','gov','standing',30.30893,-89.33019,'exact','view','walk','','1905',
'A brick city hall built in 1905 by G. G. Gardebled to a design by the firm of Diboll and Owens.',
look='Red brick with the main floor raised high: twin stairs climb to a porch with white columns under a triangular '
'gable, and a small cupola sits on the roof. A state marker about Old Shieldsboro, the town’s first name, stands in front.',
accn='300 South Second Street. See it from the street; its present use was not checked.',
links=[MD(8825),DIST,MARKERS],
arch='Diboll & Owens',builder='G. G. Gardebled',archw='The state inventory record (spelled "Diball & Owens" there).',
brick='yes',bcol='red',stars='3'),

N('100-men-hall','100 Men D.B.A. Hall','Bay St. Louis','ms','lodge','standing',30.30956,-89.33479,'exact','view','walk','','1922',
'Built in 1922 by the One Hundred Members Debating Benevolent Association, a Black society that helped its members when '
'sick and buried its dead. Its dances brought in blues and jazz players, Etta James, Guitar Slim and Professor Longhair '
'among them. Katrina nearly finished it; it was restored and is a music hall again.',
look='A one-story clapboard hall on brick piers, with a porch and a roof that is hipped below and gabled above. A '
'Mississippi Blues Trail marker stands by it.',
accn='303 Union Street. An events venue: go inside when there is a show; otherwise see it from the street.',
links=[MD(8889),L('Mississippi Gulf Coast National Heritage Area: 100 Men Hall','https://msgulfcoastheritage.ms.gov/historic/sites/100-men-d-b-a-hall/'),MARKERS],
brick='no',bcol='none',stars='3'),

N('bay-ice-light-bottling-works','Bay Ice, Light and Bottling Works building','Bay St. Louis','ms','industry','standing',30.30699,-89.33657,'exact','view','walk','','c. 1900',
'Built about 1900 to hold the bottling line of the Bay Ice, Light and Bottling Works, which also made the town’s ice and '
'electricity. It is made of "patent stone", hollow concrete blocks cast to look like rock.',
look='A yellow two-and-a-half-story block with porches under gables, a long gallery over the ground floor and rough-faced '
'blocks in the walls.',
accn='398 Blaize Avenue. Private property: see it from the street. A restoration for a community theater was under way '
'when the historic district was written up.',
links=[MD(8754),DIST],
brick='no',bcol='none',stars='3'),

N('a-and-g-theater-bay-st-louis','A & G Theater','Bay St. Louis','ms','theatre','standing',30.31106,-89.32536,'exact','view','walk','','1927',
'A brick movie palace of 1927 by the New Orleans architect William T. Nolan, built by its owners, Ames and Gaspard, for '
'$60,000, with a thousand seats and a balcony. It was damaged by Katrina.',
look='A tall stucco front with a curving Spanish-style gable, urns at the corners, diamond tiles and two arched panels. The '
'marquee and most of the old trim are gone.',
accn='150 North Beach Boulevard. Private property: see it from the street. Whether it is in use now was not checked.',
links=[MD(8511),L('Hancock County Historical Society: The Bay’s early movie houses','https://www.hancockcountyhistoricalsociety.com/vignettes/the-bays-early-movie-houses/'),
L('Hancock County Historical Society: 150 North Beach Boulevard','https://www.hancockcountyhistoricalsociety.com/preservation/streets/beach-n0150')],
arch='William T. Nolan',archw='The state inventory record.',
brick='no',bcol='maybe',stars='3'),

N('our-lady-of-the-gulf-church','Our Lady of the Gulf Catholic Church','Bay St. Louis','ms','worship','standing',30.30790,-89.32781,'exact','view','walk','','1908–1926',
'The mother church of the county’s Catholics. This building, by Theodore Brune of New Orleans, was begun in 1908 and '
'finished in 1926, and came through Katrina.',
look='A buff brick Romanesque church facing the water, with a clock in the taller of its two towers, a row of white '
'columns at the door and a white balustrade.',
accn='228 South Beach Boulevard. A working church: see it from outside unless it is open for services.',
links=[MD(8523),DIST,MARKERS],
arch='Theodore Brune',archw='The state inventory record.',
brick='no',bcol='buff',stars='3'),

N('st-augustine-seminary-bay-st-louis','St. Augustine’s Seminary chapel and grotto','Bay St. Louis','ms','worship','standing',30.31682,-89.33128,'exact','ask','walk','','1923–1936',
'The first Catholic seminary meant to train Black men as priests. The Divine Word Missionaries began it in Greenville in '
'1920 and moved it here in 1923. The chapel is dated 1936 by the historic district and 1926 in the state record’s text. '
'The grounds are now a retreat center.',
look='A red brick Italian Renaissance chapel with a rose window, an arcaded band, a tile roof and an octagonal dome at the '
'back. On the grounds is the Agony Grotto of about 1935, built of rough stones with a cement dome, and a later shrine '
'made partly from broken road and seawall.',
accn='199 Seminary Drive. Private religious grounds: ask at the retreat center before walking around.',
links=[MD(9136),DIST,MARKERS],
brick='yes',bcol='red',stars='3'),

N('webb-school-bay-st-louis','Webb School','Bay St. Louis','ms','school','standing',30.30441,-89.33855,'exact','view','walk','','1913',
'The town’s first neighborhood primary school, and the oldest school building left in Bay St. Louis.',
look='A wooden schoolhouse lifted high on concrete piers with keyhole-like shapes cut into them, two curved stairways, a '
'long porch and a row of seven doors.',
accn='300 Third Street. Private property: see it from the street.',
links=[MD(9204),DIST],
brick='no',bcol='none',stars='3'),

N('old-bay-high-school','Old Bay High School','Bay St. Louis','ms','school','standing',30.31462,-89.32812,'exact','view','walk','','1927',
'The public high school built in 1927 for $80,000, to a design by William T. Nolan of New Orleans. A large wing was added '
'at the back in the 1930s.',
look='A two-story Spanish Revival school in stucco with a scalloped parapet, carved ornament and paired arched windows '
'over the door, and clay tile awnings, behind a big live oak.',
accn='400 North Second Street. See it from the street; its present use was not checked.',
links=[MD(9102),DIST],
arch='William T. Nolan',archw='The state inventory record.',
brick='no',bcol='maybe',stars='3'),

N('woodmen-of-the-world-hall-bay-st-louis','Woodmen of the World Hall','Bay St. Louis','ms','lodge','standing',30.31077,-89.32932,'exact','view','walk','','1909',
'A frame lodge hall built in 1909 for the Woodmen of the World, a fraternal insurance society whose tree-stump gravestones '
'turn up all over the county.',
look='Two stories of clapboard with porches stacked across the front and an outside stair, next to Cedar Rest Cemetery.',
accn='112 South Second Street. Private property: see it from the street.',
links=[MD(8872),DIST],
brick='no',bcol='none',stars='3'),

N('main-street-methodist-church-bay-st-louis','Main Street Methodist Church','Bay St. Louis','ms','worship','standing',30.31116,-89.32877,'exact','view','walk','','1895–1897',
'A wooden Gothic church begun in 1895 for a congregation organized in 1852. It was damaged by Katrina but survived.',
look='White clapboard with pointed art-glass windows, decorated gable boards, buttresses and a corner tower with a tall '
'thin spire.',
accn='162 Main Street. A working church: see it from the street.',
links=[MD(8848),DIST],
brick='no',bcol='none',stars='3'),

N('hancock-bank-building-bay-st-louis','Hancock Bank building','Bay St. Louis','ms','bank','standing',30.31036,-89.32591,'exact','view','walk','','1899–1900',
'The first two-story brick building in Bay St. Louis, built by John T. McDonald for the Hancock County Bank and finished '
'in September 1900. It later held a post office and a customs office, and was repaired after hurricanes in 1969 and 2005.',
look='A square white-painted block with HANCOCK BANK across the top and an arched doorway. A state marker stands in front.',
accn='Main Street at Beach Boulevard. Private property: see it from the sidewalk.',
links=[MD(8516),MARKERS],
builder='John T. McDonald',archw='The county historical society’s text of the state marker.',
brick='no',bcol='painted',stars='2'),

N('waveland-elementary-school','Old Waveland School (Ground Zero Hurricane Museum)','Waveland','ms','school','standing',30.28631,-89.37440,'exact','open','drive','','c. 1927',
'A brick grade school of about 1927, later the town’s civic center. It was the only building left standing on Coleman '
'Avenue, and the only public building left in Waveland, after Katrina. It has been restored and holds a hurricane museum.',
look='A one-story brick building in Tudor style with a battlemented parapet, a rounded brick entry arch and tall '
'many-paned windows.',
accn='335 Coleman Avenue. The city owns it. The museum is free; its hours are from its own contact page.',
links=[MD(24933),L('Waveland’s Ground Zero Museum','https://www.wavelandgroundzero.com/contact-us')],
hours='Tuesday to Saturday 9:30 a.m. to 2:30 p.m.',brick='yes',bcol='red',stars='3'),

N('curets-grocery-kiln','Curet’s Grocery (Jourdan River Lumber company store)','Kiln','ms','shop','standing',30.40733,-89.43022,'exact','view','drive','','c. 1913',
'The brick company store of the Jourdan River Lumber Company, built about 1913. It went on as a grocery and post office '
'after the mill closed in 1930, and is one of very few buildings left in Kiln from the lumber boom. The state record’s '
'date field says about 1900.',
look='A low brown-red brick store with a shaped parapet, rounded brick arches over the door and windows and patterned '
'brickwork along the top.',
accn='6148 Kiln-DeLisle Road. Private business property: see it from the road. A state photograph of 2009 shows it used by a '
'lawn-equipment shop.',
links=[MD(2145889153)],
brick='yes',bcol='red',stars='3'),

N('annunciation-church-kiln','Annunciation Catholic Church','Kiln','ms','worship','standing',30.40449,-89.42226,'exact','view','drive','','1886',
'A wooden Carpenter Gothic church of 1886, the second oldest building standing in Kiln. Side wings were added later.',
look='A white country church with a center tower and pointed spire, pointed windows with stained glass and a rounded apse '
'at the back. The walls have since been covered in vinyl siding.',
accn='5370 Kiln-DeLisle Road. A church: see it from the road or the grounds during services.',
links=[MD(9423)],
brick='no',bcol='none',stars='3'),

N('first-baptist-church-of-kiln-old','Old First Baptist Church of Kiln','Kiln','ms','worship','standing',30.41055,-89.43902,'exact','view','drive','','1924',
'Built in 1924 by a Black Baptist congregation that had begun meeting in 1897.',
look='A white wooden church with two square towers, a doorway in each, and small triangular-topped windows with colored '
'glass. A 2011 photograph shows boards over one tower window.',
accn='6442 Kiln-Picayune Road. Private property: see it from the road. Its present condition was not checked.',
links=[MD(2145884441)],
brick='no',bcol='none',stars='2'),

N('mcgee-house-pearlington','William and Mary McGee House','Pearlington','ms','house','standing',30.25409,-89.61102,'exact','view','drive','','c. 1904',
'A narrow side-hall shotgun house of about 1904, one of the few left from before 1910 in Pearlington, once a big lumber '
'town. It belonged to a Black family and was listed on the National Register in 2021.',
look='A small clapboard house with a full porch on turned posts with sawn brackets and diamond-shaped shingles in the gable. '
'State photographs up to 2011 show it boarded up.',
accn='16634 Whites Road. Private property: see it from the road. Its present condition was not checked.',
links=[MD(101885)],
brick='no',bcol='none',stars='2'),

N('logtown-cemetery','Logtown (lost mill town) and its cemetery','Pearlington','ms','town','traces',30.28262,-89.62465,'exact','public','hike','cemeteries','1848–1964',
'Logtown grew around sawmills on the Pearl River, above all the Weston Lumber Company’s, one of the biggest in the country '
'in the 1920s, and had two to three thousand people early in that century. The mill stopped in 1930. In the early 1960s '
'the government moved out the last residents to make a safety zone around NASA’s rocket test stands. The cemetery remains.',
look='A cemetery in the woods with 435 graves, some in above-ground vaults, with Woodmen of the World markers. The oldest '
'stone is dated 1853 and was moved here from the lost town of Gainesville. Two markers tell the story; the town itself is '
'gone. Possum Walk, a Black settlement, lay across Bogue Homa.',
accn='At the end of the Possum Walk Trail, which starts at INFINITY Science Center (exit 2 on Interstate 10). Its tram '
'tours were closed when the page was read. The land is in the Stennis Space Center’s buffer zone. A marker listing puts '
'the cemetery 1.5 miles west of Highway 604; whether cars may drive there was not checked.',
th=[30.31186,-89.60486],thn='INFINITY Science Center, where the trail starts (state inventory point).',
links=[HM(107883,'Historical marker: Logtown Cemetery and Possum Walk'),HM(107866,'Historical marker: Logtown'),
L('INFINITY Science Center: outdoor offerings','https://www.visitinfinity.com/outdoor-offerings/'),
L('Mississippi Gulf Coast National Heritage Area: Historic Logtown','https://msgulfcoastheritage.ms.gov/?p=432')],
brick='?',stars='3'),

N('santa-rosa-turtle-skin-cemetery','Santa Rosa (lost town) and Turtle Skin Cemetery','Santa Rosa','ms','town','traces',30.41160,-89.63724,'exact','public','drive','cemeteries','1814–1961',
'Santa Rosa had stores, a church, a post office and the one-room Aaron Academy. Its residents were moved out in 1961 for '
'the safety zone around NASA’s rocket test stands. Turtle Skin Cemetery, named for the creek behind it, is what is left; '
'the earliest grave on record dates from 1814.',
look='An old country cemetery beside the highway, with obelisks, a low wall and a state marker that tells of the town. It '
'also took in graves moved from Gainesville in 1964.',
accn='On Highway 607, just north of the north entrance to Stennis Space Center. The county voted in 2019 to care for it as '
'a public cemetery. Stay on the cemetery; the land around is the federal buffer zone. Watch the traffic.',
links=[HM(149621,'Historical marker: Santa Rosa'),L('Picayune Item: The mystery of Turtleskin Cemetery (2014)','https://www.picayuneitem.com/?p=47035'),
L('Picayune Item: the county takes over (2019)','https://www.picayuneitem.com/?p=105813'),MD(2145913577)],
brick='?',stars='3'),
]

PIN_NOTES={
'bay-st-louis-depot':'State inventory point, on the depot on the aerial.',
'hancock-county-courthouse':'State inventory point, on the courthouse roof.',
'old-city-hall-bay-st-louis':'State inventory point, on the building.',
'100-men-hall':'State inventory point, on the hall.',
'bay-ice-light-bottling-works':'State inventory point, on the building.',
'a-and-g-theater-bay-st-louis':'State inventory point, on the front of the theater.',
'our-lady-of-the-gulf-church':'State inventory point, on the church.',
'st-augustine-seminary-bay-st-louis':'State inventory point, on the chapel.',
'webb-school-bay-st-louis':'State inventory point, on the school.',
'old-bay-high-school':'State inventory point, on the school.',
'woodmen-of-the-world-hall-bay-st-louis':'State inventory point, on the hall.',
'main-street-methodist-church-bay-st-louis':'State inventory point, on the church.',
'hancock-bank-building-bay-st-louis':'State inventory point, on the building.',
'waveland-elementary-school':'State inventory point, on the building.',
'curets-grocery-kiln':'State inventory point, on the store.',
'annunciation-church-kiln':'State inventory point, on the church.',
'first-baptist-church-of-kiln-old':'State inventory point, on the church.',
'mcgee-house-pearlington':'State inventory point, on a roof at that spot.',
'logtown-cemetery':'Graves seen on a leaf-off aerial picture, about 80 m northwest of the marker’s position.',
'santa-rosa-turtle-skin-cemetery':'State inventory point, on the graves beside the highway.',
}
