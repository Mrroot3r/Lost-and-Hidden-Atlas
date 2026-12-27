#!/usr/bin/env python3
# Lincoln County, Mississippi (Brookhaven and Bogue Chitto), batch ms_bzbx, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs), its National
# Register forms for the Downtown Brookhaven district and several houses and buildings, the Historical Marker Database,
# Wikipedia and two Daily Leader articles. Every pin was looked at on a USDA aerial of 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
DIST=L('National Register form, Downtown Brookhaven Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/158.pdf')
def HM(n,t='Historical marker (Historical Marker Database)'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def DL(u,t): return L(t,'https://dailyleader.com/%s/'%u)

BATCH={'key':'ms_bzbx','label':'Mississippi: Lincoln County','added':'2026-12-27 04:47'}

PLACES=[
N('downtown-brookhaven','Downtown Brookhaven historic district','Brookhaven','ms','town','standing',31.57836,-90.44400,'site','view','walk','','c. 1866–1949',
'Brookhaven was laid out in the 1850s where the New Orleans, Jackson and Great Northern Railroad came through, and the old '
'center still faces the tracks. The oldest building is the Storm Building of about 1866 on South Whitworth Avenue. The '
'district was listed on the National Register in 1999.',
look='Blocks of brick storefronts along both sides of the tracks and up West Cherokee Street. Look for the McGrath store of '
'about 1892 with its bracketed metal cornice and wrapping porch at 201 South Railroad Avenue, the three-story Perkins '
'building of 1905 in concrete block made to look like stone at West Monticello and Whitworth, pressed-tin fronts at 138 '
'West Cherokee and 210 South Whitworth, and the old Jitney Jungle sign painted on the side of 120 West Monticello.',
accn='See it from the public sidewalks, with street parking. The buildings are businesses and private property.',
links=[DIST,HM(79094,'Historical marker: Brookhaven')],
brick='some',bcol='mixed',stars='3'),

N('bnai-sholom-temple-brookhaven','Temple B’nai Sholom','Brookhaven','ms','synagogue','standing',31.57808,-90.44640,'exact','open','walk','','1896',
'A small white wooden synagogue built in 1896 for a congregation formed in 1894. It was deconsecrated in 2009 and given to '
'the Lincoln County Historical and Genealogical Society, which keeps its museum there.',
look='A clapboard building with a tower beside the door, an onion-curved roof on the tower, keyhole-shaped windows and doors, '
'fish-scale shingles in the gable and stained glass. Inside, the museum shows the congregation’s menorah and county items.',
accn='229 South Church Street, at West Chickasaw Street. The museum is free; the Daily Leader gave its days in January 2025. Street parking runs along the blocks here.',
links=[MD(32684),DIST,W('Temple B\'nai Shalom (Brookhaven, Mississippi)'),DL('2025/01/04/brookhaven-museums-home-to-history','Daily Leader: Brookhaven museums (2025)')],
hours='Tue and Thu 11 a.m. to 3 p.m., first Saturday of the month, and by appointment',brick='no',bcol='none',stars='4'),

N('first-presbyterian-church-brookhaven','First Presbyterian Church','Brookhaven','ms','worship','standing',31.57785,-90.44540,'exact','view','walk','','1906–1907',
'A Gothic Revival brick church of 1906 and 1907 with a tower at each of its four corners. Inside, the seats curve round in '
'rings on a diagonal. Wings were added about 1940 and about 1955 to 1960.',
look='Four square towers with steep pyramid roofs, each ringed with small stone pinnacles, pointed windows, a large round '
'rose window and an arcaded porch.',
accn='220 South Jackson Street. A working church: look from the street. Street parking runs along the blocks here.',
links=[MD(32693),DIST],
brick='yes',bcol='red',stars='4'),

N('first-methodist-church-brookhaven','First United Methodist Church','Brookhaven','ms','worship','standing',31.57873,-90.44567,'exact','view','walk','','1916–1917',
'The congregation’s third church, by the Memphis architect John Gaisford, with its cornerstone laid in December 1916 and '
'opening ceremonies in June 1917.',
look='A red brick temple front with a pediment in checkerwork brick and six Tuscan columns over a wide flight of steps. Look '
'for the small pale medallions set into the brick above the columns and windows, and the stained glass.',
accn='215 West Cherokee Street. A working church: look from the street. Street parking runs along the blocks here.',
links=[MD(32673),NR(32673),DIST],
arch='John Gaisford',builder='I. C. Garber',archw='The National Register form: John Gaisford architect, I. C. Garber builder.',
brick='yes',bcol='red',stars='3'),

N('first-baptist-church-brookhaven','First Baptist Church, old sanctuary','Brookhaven','ms','worship','standing',31.57801,-90.44092,'exact','view','walk','','1914',
'The 1914 sanctuary of First Baptist Church, now part of a larger group of church buildings.',
look='Three stories of brown brick under a red roof, with a white dome in the middle, smaller domes at the corners and a '
'columned front.',
accn='East Cherokee Street at South First Street. A working church: look from the street. Street parking runs along the blocks here.',
links=[MD(21907)],
brick='no',bcol='dark',stars='3'),

N('st-francis-of-assisi-church-brookhaven','St. Francis of Assisi Catholic Church','Brookhaven','ms','worship','standing',31.57791,-90.44011,'exact','view','walk','','1887–1888',
'A wooden Gothic Revival church for a parish founded in 1866. The Daily Leader says it was built in 1887, the state '
'inventory says 1888. It was restored between 2003 and 2007.',
look='A white frame church with a slender steeple, pointed windows and round windows in the front.',
accn='227 East Cherokee Street. A working church: look from the street. Street parking runs along the blocks here.',
links=[MD(21906),DL('2007/06/04/st-francis-of-assisi-renovations-complete','Daily Leader: the restoration (2007)')],
brick='no',bcol='none',stars='2'),

N('old-brookhaven-city-hall','Old Brookhaven City Hall','Brookhaven','ms','gov','standing',31.57744,-90.44399,'exact','view','walk','','1910',
'City hall from 1910 until 1981, with the mayor’s office, the public library and a courtroom under one roof. It was paid '
'for with a bond issue of $12,000 and stands next to the 1909 fire station.',
look='Two stories of red brick with tall round-headed windows upstairs, brick pilasters with carved capitals, a deep cornice '
'on small blocks and a columned entrance up marble steps.',
accn='South Whitworth Avenue at Chickasaw Street, beside the tracks. Look from the street; present use and hours were not checked. Street parking runs along the blocks here.',
links=[MD(32744),NR(32744),DIST],
arch='Paul R. Henckle',builder='Frazier & Bossich',archw='The National Register form: Paul R. Henckle architect, Frazier & Bossich contractor.',
brick='yes',bcol='red',stars='3'),

N('brookhaven-post-office-1913','Brookhaven Post Office of 1913','Brookhaven','ms','post','standing',31.57868,-90.44526,'exact','view','walk','','1912–1913',
'A federal post office built in 1912 and 1913, begun under James Knox Taylor, Supervising Architect of the Treasury, and '
'finished under Oscar Wenderoth.',
look='One story of brick on a high stone basement with an arcade of round arches, a low tile roof with deep bracketed eaves and '
'decorative brickwork under the cornice.',
accn='201 West Cherokee Street. Look from the street; present use and hours were not checked. Street parking runs along the blocks here.',
links=[MD(32672),NR(32672),DIST],
arch='James Knox Taylor',archw='The state inventory: designed and begun under James Knox Taylor, completed under Oscar Wenderoth.',
brick='yes',bcol='red',stars='3'),

N('inez-hotel-brookhaven','Inez Hotel','Brookhaven','ms','hotel','standing',31.57924,-90.44211,'exact','view','walk','','1904',
'A railroad hotel built in 1904 for Mr. and Mrs. R. T. Scherck and named for their daughter. Diboll & Owen of New Orleans '
'designed it.',
look='Three stories of red brick in a restrained Romanesque style, round-arched windows along the top floor, a bracketed '
'cornice and a narrow iron balcony facing the tracks.',
accn='104 East Monticello Street, at Railroad Avenue. Look from the sidewalk; present use was not checked. Street parking runs along the blocks here.',
links=[MD(32695),NR(32695),DIST],
arch='Diboll & Owen',archw='The National Register form and the state inventory name Diboll & Owen of New Orleans.',
brick='yes',bcol='red',stars='3'),

N('whitworth-college-brookhaven','Whitworth College campus (Mississippi School of the Arts)','Brookhaven','ms','school','standing',31.57943,-90.44581,'site','view','walk','','1883–1920',
'A Methodist college for women, opened in 1859 and closed in the late 1950s. Since 1999 the campus has been home to the '
'Mississippi School of the Arts. The oldest building left is the Johnson Institute of 1883 and 1884.',
look='Red and brown brick halls round a green: the Johnson Institute with its corbelled brickwork, the Lampton Auditorium of '
'the 1910s with tall Ionic columns, and Cooper and Enoch halls of 1914 and 1920 with shaped parapets. The founding stone is '
'at the foot of the Johnson Institute.',
accn='South Jackson Street at West Cherokee Street. A state school campus: look from the street, or ask at the school. Street parking runs along the blocks here.',
links=[MD(32745),MD(32747,'Inventory record: Johnson Institute'),MD(32746,'Inventory record: Lampton Auditorium'),DIST],
stone='FOUNDED JUNE 19, 1883 BY H. F. JOHNSON. THIS STONE WAS PRESENTED BY THE SENIOR CLASS OF 1882-83',
stonew='A 2009 survey photograph in the state inventory record of the Johnson Institute shows the stone.',
brick='yes',bcol='red',stars='3'),

N('haven-theatre-brookhaven','Haven Theatre','Brookhaven','ms','theatre','standing',31.57890,-90.44426,'exact','view','walk','','c. 1935',
'A downtown movie house with an Art Deco front, remodeled after World War II. A movie theater was already on the spot in '
'1925. The Brookhaven Little Theatre bought it in 1983 and stages plays there.',
look='A white stucco front with a tall sign spelling HAVEN, a wraparound marquee and a curved glass block wall at the ticket '
'booth.',
accn='126 West Cherokee Street. See the front from the sidewalk; go inside when the Little Theatre has a show. Street parking runs along the blocks here.',
links=[MD(32664),DIST,DL('2014/03/08/get-out-and-enjoy-show-at-the-haven','Daily Leader: a show at the Haven (2014)')],
brick='no',bcol='maybe',stars='3'),

N('brookhaven-high-school-1937','Brookhaven High School building of 1937','Brookhaven','ms','school','standing',31.57867,-90.43686,'exact','view','walk','','1937',
'The town’s third high school building, put up in 1937 in the Art Deco style.',
look='A long pale tan front with a taller entrance block and rows of windows, set back behind a lawn. Survey photographs show '
'an auditorium with its original Art Deco seat ends.',
accn='443 East Monticello Street. School grounds: look from the street. Parking was not checked.',
links=[MD(22771)],
brick='no',bcol='maybe',stars='2'),

N('scherck-house-brookhaven','R. T. Scherck House','Brookhaven','ms','house','standing',31.57504,-90.44367,'exact','view','walk','','1896',
'A Queen Anne house of 1896, which the National Register form calls exceptionally lavish and unusually well preserved. The '
'form gives Chris Larson as the builder.',
look='An eight-sided corner tower with a bell-shaped roof, a porch full of turned posts, spindles and cut-out brackets, '
'sunbursts in the gables and windows edged with small square panes.',
accn='417 South Whitworth Avenue, also given as South Railroad Avenue. A private house: look from the street. Parking was not checked.',
links=[MD(22398),NR(22398)],
builder='Chris Larson',archw='The National Register form names Chris Larson as builder.',
brick='?',stars='3'),

N('captain-jack-hardy-house','Captain Jack C. Hardy House','Brookhaven','ms','house','standing',31.57157,-90.44782,'exact','view','walk','','1877',
'A square red brick Italianate town house built in 1877 by Captain Jack Hardy and Ellen Hooker Hardy, once on the edge of '
'town. Ellen’s niece Lulah Ragsdale, one of Mississippi’s first women authors, was among the family who lived there.',
look='A one-story porch of chamfered posts and flat arches across the front, brick dentils under the eaves, tall arched '
'windows, bay windows and three corbelled chimneys.',
accn='205 Natchez Street. A private house: look from the street. Parking was not checked.',
links=[MD(21458),NR(21458)],
builder='J. A. Hoskins',archw='The National Register form gives Captain J. A. Hoskins as contractor.',
brick='yes',bcol='red',stars='3'),

N('emile-cohn-house-brookhaven','Emile Cohn House and its twin','Brookhaven','ms','house','standing',31.57400,-90.44703,'exact','view','walk','','c. 1905',
'Built about 1905 for the Brookhaven merchant Emile Cohn in the Beaux Arts style. A matching house stands next door to the '
'south, so the two read as a pair.',
look='Ionic columns, roof balustrades, a Palladian window, stained glass half-rounds and a cornice with blocks and floral '
'swags.',
accn='536 South Jackson Street. A private house: look from the street. Parking was not checked.',
links=[MD(21477),NR(21477)],
brick='?',stars='3'),

N('edgewood-house-brookhaven','Edgewood','Brookhaven','ms','mansion','standing',31.57547,-90.45002,'exact','view','walk','','1906',
'A large Beaux Arts house of 1906. Survey photographs of 2016 show it in need of work; a 2025 aerial shows it standing.',
look='Two-story columns with leafy capitals across the front, a curved entry, a balcony, an arched window in the dormer and a '
'wing with a wall of tall windows.',
accn='417 Storm Avenue. A private house: look from the street. Parking was not checked.',
links=[MD(21524)],
brick='some',bcol='red',stars='3'),

N('brookhaven-watering-trough','Horse and mule watering trough','Brookhaven','ms','curio','standing',31.58011,-90.44461,'site','view','walk','','early 1920s',
'A long concrete trough built in the early 1920s so that farmers coming to town with mule wagons could water their animals. '
'The city piped water to it by a spigot. It fell out of use as cars took over, and it is still where it was built.',
look='A long, narrow concrete channel set into the grass beside the sidewalk, with a historical marker at one end.',
accn='West Monticello Street at South Jackson Street. Look from the public sidewalk. Street parking runs along the blocks here.',
links=[HM(117566)],
brick='no',bcol='none',stars='2'),

N('foxx-cox-house-bogue-chitto','Foxx-Cox House','Bogue Chitto','ms','house','standing',31.43900,-90.45546,'exact','view','drive','','c. 1895',
'A one-story Queen Anne house of about 1895, which its National Register form calls the grandest house left from Bogue '
'Chitto’s years of prosperity around 1900.',
look='A steep hipped roof with three gables, two angled bay windows, a porch with vaulted beadboard ceilings and turned '
'spindlework.',
accn='At the corner of Monticello Street and Morgan Street. A private house: look from the street. Parking was not checked.',
links=[MD(33376),NR(33376)],
brick='?',stars='2'),

N('hawkins-chapel-methodist-church','Hawkins Chapel Methodist Church','Brookhaven','ms','worship','standing',31.56151,-90.51953,'exact','view','drive','','c. 1890',
'A white country church of about 1890 in the woods west of Brookhaven, with a graveyard beside it.',
look='A frame church with a thin white spire, a small porch, tall windows down each side and patterned shingles filling the '
'front gable.',
accn='On Zetus Road. A country church: look from the road and the churchyard, and leave services undisturbed. Parking was not checked.',
links=[MD(32786)],
brick='no',bcol='none',stars='2'),

N('henry-strong-house','Henry Strong House (Cedar Hills Farm)','Brookhaven','ms','house','standing',31.60761,-90.46418,'exact','ask','drive','','c. 1858',
'A farmhouse built about 1858 by Henry Strong, a two-story Carolina I-house with Greek Revival details. Strong, an ardent '
'supporter of the South, left for Brazil after the Civil War. The house is a Mississippi Landmark.',
look='A long white two-story house with a brick chimney at each end, a full front porch and a wide doorway with sidelights.',
accn='1271 Antique Lane. Private property: ask before going up the lane. Parking was not checked.',
links=[MD(32780)],
brick='some',bcol='red',stars='2'),
]

PIN_NOTES={
'downtown-brookhaven':'The pin is on West Cherokee Street near the tracks, in the middle of the old business blocks.',
'bnai-sholom-temple-brookhaven':'State inventory position, moved about 12 m onto the roof seen on a 2025 aerial.',
'first-presbyterian-church-brookhaven':'State inventory position, on the building on a 2025 aerial.',
'first-methodist-church-brookhaven':'State inventory position, moved about 16 m onto the roof seen on a 2025 aerial.',
'first-baptist-church-brookhaven':'State inventory position, by the dome on a 2025 aerial.',
'st-francis-of-assisi-church-brookhaven':'OpenStreetMap position, on the church on a 2025 aerial.',
'old-brookhaven-city-hall':'State inventory position, moved about 13 m onto the roof seen on a 2025 aerial.',
'brookhaven-post-office-1913':'State inventory position, on the building on a 2025 aerial.',
'inez-hotel-brookhaven':'State inventory position, on the building on a 2025 aerial.',
'whitworth-college-brookhaven':'The pin is on the Johnson Institute, the oldest building on the campus.',
'haven-theatre-brookhaven':'State inventory position, on the building on a 2025 aerial.',
'brookhaven-high-school-1937':'State inventory position, on the building on a 2025 aerial.',
'scherck-house-brookhaven':'State inventory position, on the house on a 2025 aerial.',
'captain-jack-hardy-house':'State inventory position, on the house on a 2025 aerial.',
'emile-cohn-house-brookhaven':'State inventory position, on the house on a 2025 aerial.',
'edgewood-house-brookhaven':'State inventory position, on the house on a 2025 aerial.',
'brookhaven-watering-trough':'The historical marker’s position, at the trough.',
'foxx-cox-house-bogue-chitto':'State inventory position, on the house on a 2025 aerial.',
'hawkins-chapel-methodist-church':'State inventory position, moved onto the church roof seen on a 2025 aerial.',
'henry-strong-house':'State inventory position, on the house on a 2025 aerial.',
}
