# Gloversville, New York (Fulton County), the glove and leather city: the tanneries along the Cayadutta Creek that the
# city and the EPA list as brownfields (Daniel Hays, Tradition Leather, Comrie, the Lincoln Street plant that pressed
# Decca records), the FJ&G Railroad's headquarters site, the 1906 ballpark, and the downtown and Kingsboro buildings the
# Atlas did not have (the Methodist church, the Levor house, the Kingsborough Hotel, the Palace Diner, Memorial Hall,
# the old City Hall, the Eccentric Club, Prospect Hill Cemetery, the Kingsboro church).
# Read from Wikipedia, the National Register records, the EPA's 2024 brownfield grant work plan for Gloversville, NY DEC
# fact sheets, the city's Brownfield Opportunity Area study (2023) and walking tours, the Governor's DRI releases,
# HMdb markers, the State Senate's resolution for the diner, Cuyler Reynolds's 1911 Hudson-Mohawk memoirs, Beers's 1878
# county history, WAMC, InsuranceNewsNet and the Adirondack scenic byways pages.
from data_b import N
from data_ma import W

def L(t, u): return [t, u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

EPA = L('EPA brownfield grant work plan for Gloversville (2024)', 'https://epa.gov/system/files/documents/2024-05/r02-24-m-002.pdf')
BOA = L('Gloversville Brownfield Opportunity Area nomination study (NY Department of State, 2023)', 'https://dos.ny.gov/gloversville-boa-nomination-plan')
TOUR = L('City of Gloversville: self-guided tour of historic downtown', 'https://www.downtowngloversville.org/_files/ugd/64607e_6b53a041d0744275b0d5561e8f20f815.pdf')
WALK = L('City of Gloversville and Fulton County Center for Regional Growth: Downtown Gloversville historic walk', 'https://www.downtowngloversville.org/_files/ugd/64607e_b669b32eaa4248e7892814c58140998d.pdf')
DRI = L('Governor\'s Office: Gloversville Downtown Revitalization projects (November 28, 2022)', 'https://www.governor.ny.gov/news/governor-hochul-announces-transformational-projects-gloversville-part-10-million-downtown')
DRI25 = L('Governor\'s Office: four Gloversville projects completed (May 30, 2025)', 'https://www.governor.ny.gov/news/governor-hochul-announces-completion-four-major-projects-city-gloversville')

BATCH={'key':'glov_yhvr','label':'Gloversville, New York','added':'2026-12-17 15:49'}

PLACES=[
N('first-methodist-church-gloversville','First United Methodist Church','Gloversville','mohawk','worship','standing',43.05215,-74.34621,'exact','view','walk','','1869–1870, addition 1909',
  'A Romanesque Revival church at Bleecker Square designed by Horatio Nelson White and built in 1869 and 1870, with a two-story polygonal brick addition of 1909 holding a chapel, a Sunday school room and a parish hall. The congregation sold it in 2000 to another church body, and it has stood empty since; it was listed on the National Register in 1998. A scenic byways page dates the church to 1909, the year of the addition.',
  look='A two-story red brick sanctuary on a cut stone foundation, with a staged entrance and bell tower at one side and a two-story office wing at the other, and the polygonal 1909 wing behind. The state\'s 2023 brownfield study describes it as vacant and boarded up. Interior not checked; it is closed.',
  hook='A boarded-up 1870 brick church on the square where the glove city met.',
  accn='Vacant private building at 7 Elm Street, corner of Bleecker Street (Bleecker Square). Look from the sidewalks; do not go onto the property. Street parking.',
  links=[W('First United Methodist Church (Gloversville, New York)'), NR('98000128','First United Methodist Church'), BOA],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Horatio Nelson White', archw='National Register record (architect White, Horatio Nelson) and Wikipedia'),

N('gustav-levor-house-gloversville','Gustav Levor House','Gloversville','mohawk','landmark','standing',43.05312,-74.34127,'exact','view','walk','','1892',
  'A Queen Anne house of 1892 at Prospect Avenue and Littauer Place, just outside the downtown district, that bears the name of Gustav Levor. It was listed on the National Register in 2005.',
  look='A two-and-a-half-story frame house of irregular shape: a polygonal bay, crossing roofs and gables, and a round corner tower with a conical roof (Wikipedia). A private house; interior not checked.',
  hook='',
  accn='Private house at 23 Prospect Avenue. Look from the street only. Street parking.',
  links=[W('Gustav Levor House'), NR('05000572','Gustav Levor House'), BOA],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('kingsboro-congregational-church-gloversville','Old Kingsboro church and Kingsboro Historic District','Gloversville','mohawk','worship','standing',43.06714,-74.33674,'exact','view','walk','','1804 (first church); 1838 or 1852',
  'Kingsborough, part of Sir William Johnson\'s lands and one of the county\'s earliest settlements, was settled by New England families after the Revolution; its church faces the village green, now Veterans Park. The scenic byways page says the first church was built in 1804 and replaced by this one in 1852, the second Congregational church in the area; Wikipedia\'s summary of the Register district dates the Kingsboro church to 1838. The Kingsboro Historic District, listed in 1975, takes in the green, the cemetery and 18 buildings, mostly Greek Revival houses of 1820 to 1840.',
  look='The church at 255 Kingsboro Avenue stands across from the park, with the Kingsboro Cemetery to the north, the monument to Rev. Elisha Yale in the park, and the 1900 school that is now the Fulton County Museum. Interior not checked.',
  hook='A New England village green that Gloversville grew round.',
  accn='255 Kingsboro Avenue, across from Veterans Park; the park and the street are public. The byways page lists the church as an attraction with no fee but gives no hours; who uses the church now was not checked, so look from the park. Parking at the Fulton County Museum, 237 Kingsboro Avenue, when it is open.',
  links=[W('Kingsboro Historic District'), NR('75001190','Kingsboro Historic District'), L('Adirondack Scenic Byways: Historic Old Kingsboro Congregational Church','https://adirondackscenicbyways.org/resource/historic-old-kingsboro-congregational-church.html')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  apart='fulton-county-museum-gloversville: the museum is the 1900 school; this is the church across the green'),

N('kingsborough-hotel-gloversville','Kingsborough Hotel','Gloversville','mohawk','hotel','standing',43.04964,-74.34657,'exact','view','walk','hotels','1903',
  'The glove city\'s grand hotel, opened in 1903 with guest rooms, a banquet hall, a ballroom and a tavern in the basement; the city\'s walking tour names Theodore and Franklin Roosevelt and Samuel Goldwyn among its guests. In 2017 it was renovated into 40 affordable apartments.',
  look='The hotel building on South Main Street a block south of the Four Corners, now apartments. Interior not open to visitors.',
  hook='Where Samuel Goldwyn and two Roosevelts stayed in the glove city.',
  accn='Kingsborough Apartments, 34 South Main Street; a residence, so look from the street. Street parking downtown.',
  links=[WALK, TOUR, BOA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('palace-diner-gloversville','Palace Diner','Gloversville','mohawk','landmark','standing',43.04895,-74.34708,'site','open','walk','','1923',
  'A dining car built by the Jerry O\'Mahony Dining Car Company of Bayonne, New Jersey, sent by rail to Fonda and trucked to South Main Street, where Albert C. Main opened it in 1923 as a 24-hour eatery for the leather and glove workers. The State Senate marked its hundredth year in 2023, calling it one of the last dining cars still in operation; it has been remodeled and enlarged, but many original features are still to be seen.',
  look='A working diner, the car itself with later additions; go in when it is open.',
  hook='A hundred-year-old O\'Mahony dining car that fed the glove shops.',
  accn='62 South Main Street, a working restaurant. No page of its own was read for its hours. Street parking downtown.',
  links=[L('New York State Senate Resolution J1270 (2023): 100th anniversary of the Palace Diner','https://nysenate.gov/legislation/bills/2023/J1270'), TOUR, WALK],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('schine-memorial-hall-gloversville','Memorial Hall (Schine Memorial Hall)','Gloversville','mohawk','civic','standing',43.05156,-74.34462,'site','view','walk','','1881',
  'A Second Empire block of 1881 on North Main Street with an opera house on its second floor, where the city\'s walking tour says John Philip Sousa played and Theodore Roosevelt spoke. The Schine theatre chain, based in Gloversville, bought the Glove Theatre next door and turned the hall into three floors of offices and a private screening room. It was restored with a Restore New York grant; in 2025 its third floor was finished for artists\' work space and to take in the Storto glove museum.',
  look='The 1881 front on North Main Street beside the Glove Theatre. Offices and businesses inside; the glove museum\'s hours were not checked.',
  hook='',
  accn='North Main Street (40 to 42; the city\'s papers give both); a private building with offices. Street parking downtown.',
  links=[W('Downtown Gloversville Historic District'), WALK, TOUR, DRI25, BOA],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='glove-theatre-gloversville: Memorial Hall is the 1881 office and opera house block next to the 1914 theatre'),

N('old-city-hall-gloversville','Former Gloversville City Hall','Gloversville','mohawk','civic','standing',43.05169,-74.34446,'site','view','walk','','1885',
  'Gloversville\'s Queen Anne city hall, designed in 1885 (the city\'s walking tour), had a jail cell in which, the tour says, a young Arthur "Harpo" Marx was once held. It no longer serves as city hall: it has apartments upstairs, and a state downtown grant of $250,000 was given in 2022 for a restaurant and bakery on the ground floor.',
  look='The Queen Anne building next to the Glove Theatre on North Main Street. Interior not checked.',
  hook='The old city hall whose cell once held Harpo Marx.',
  accn='44 North Main Street, a private mixed-use building. Look from the street. Street parking downtown.',
  links=[TOUR, WALK, DRI],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='glove-theatre-gloversville: the old city hall stands beside the theatre'),

N('eccentric-club-gloversville','Eccentric Club','Gloversville','mohawk','civic','standing',43.05338,-74.34385,'exact','view','walk','','1908',
  'The clubhouse of the Eccentric Club, built in 1908 in the Renaissance Revival style on North Main Street and pictured in Nelson Greene\'s 1925 History of the Mohawk Valley. It is one of the buildings Wikipedia shows for the Downtown Gloversville Historic District, listed in 1985.',
  look='The 1908 clubhouse at 109 North Main Street. A private club; interior not checked.',
  hook='',
  accn='109 North Main Street; a private club. Look from the street. Street parking.',
  links=[W('Downtown Gloversville Historic District'), L('Schenectady Digital History Archive: The Eccentric Club (from Greene, History of the Mohawk Valley, 1925)','https://schenectadyhistory.org/resources/mvgw/images/eccentric_club.html'), BOA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('fjg-headquarters-trail-station-gloversville','FJ&G Railroad headquarters and station site (Trail Station Park)','Gloversville','mohawk','rail','marker',43.05103,-74.34990,'site','public','walk','stations','1870–1984 (station 1888)',
  'The Fonda, Johnstown and Gloversville, incorporated in 1867, carried the glove trade\'s workers and salesmen to the New York Central at Schenectady, latterly as an electric interurban; passenger service ended in 1938 and the line was abandoned in 1984. Here on West Fulton Street it built its passenger depot and offices in 1888, for $25,000. The site is now Trail Station Park, the head of the FJ&G Rail Trail, with markers put up in 1995 and 1996.',
  look='Two markers on West Fulton Street, one the county historian\'s for the railroad\'s headquarters of 1870 to 1984 and one a monument of 1996 to the station and to the glove workers; the park has a rail car, and the rail trail runs south on the old bed. The depot itself is not described as standing by any source read. Just west, the city-owned land at 115 to 119 West Fulton was the north end of the freight yard, with a roundhouse, coal sheds, a foundry and a car shop from the late 1890s to 1990 (EPA); a transit building stands there now.',
  hook='Where the glove city caught the trolley to Schenectady.',
  accn='City park on West Fulton Street (NY 29A) with parking; restrooms and a splash pad came with an expansion finished by 2025; the FJ&G Rail Trail starts here. Park hours not checked.',
  links=[W('Fonda, Johnstown and Gloversville Railroad'), L('HMdb: FJ&G Headquarters','https://www.hmdb.org/m.asp?m=58952'), L('HMdb: Trail Station Park','https://www.hmdb.org/m.asp?m=68346'), TOUR, EPA, L('Downtown Gloversville: Food, fun and facts on the FJ&G Rail Trail (2023)','https://www.downtowngloversville.org/post/food-funandfactsonthefj-grailtrail')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('daniel-hays-tannery-gloversville','Daniel Hays glove factory and tannery (Daniel Hayes Mill)','Gloversville','mohawk','industry','standing',43.05059,-74.35388,'site','view','walk','','1887–2000s',
  'Daniel Hays learned glove making in Gloversville in 1851 and tanned all his own leather; in 1888 he built a four-story brick factory on West Fulton Street with leather mills beside it (Reynolds, 1911), and the firm became Daniel Hays and Company in 1890. The EPA\'s 2024 work plan says a tannery worked here from 1887 until it closed in the mid-2000s, leaving two vacant buildings of 75,000 square feet. In 2022 the state gave $1,050,000 to turn the four-story wood-framed brick building, which the city calls structurally sound, into apartments.',
  look='The four-story wood-framed brick mill and lower masonry buildings beside it, on the north side of West Fulton Street. Closed; it is a contaminated former tannery being redeveloped.',
  hook='A glove maker\'s 1888 mill on the creek, about to become lofts.',
  accn='177 West Fulton Street; private, vacant and under redevelopment. Look from the street. Trail Station Park, a few hundred metres east, has parking.',
  links=[L('Reynolds, Hudson-Mohawk Genealogical and Family Memoirs (1911): Daniel Hays','https://schenectadyhistory.org/families/hmgfm/hays-2.html'), EPA, TOUR, DRI, BOA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('tradition-leather-tannery-gloversville','Tradition Leather tannery ruins','Gloversville','mohawk','industry','ruins',43.06321,-74.34400,'site','view','walk','burned','1902–2017',
  'A tannery on the Cayadutta Creek from 1902; Frank Perrella, of a glove-making family, founded JBF Industries here in 1966 and sold it about thirty years later, and Tradition Leather ran it until it failed, charged in 2006 with a fish kill in the creek. The city took the land for taxes. The EPA\'s 2024 plan says a fire in 2017 destroyed the 50,000-square-foot building and the city cleared the debris; a news report gives a suspicious fire on a Saturday morning, February 10, 2018, in the vacant tannery.',
  look='What the EPA describes as left: a smokestack and a 5,000-square-foot building, on cleared ground beside the creek between West Tenth and West Eleventh Avenues. Contaminated ground; closed.',
  hook='A tannery smokestack left standing after the fire.',
  accn='City-owned brownfield at 30 and 34 West Tenth Avenue and 44 and 47 West Eleventh Avenue. Look from the street; do not enter the site.',
  links=[EPA, L('InsuranceNewsNet (The Daily Gazette): Vacant Gloversville tannery catches fire (2018)','https://insurancenewsnet.com/oarticle/vacant-gloversville-tannery-catches-fire'), BOA],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('comrie-tannery-gloversville','Comrie tannery','Gloversville','mohawk','industry','standing',43.02782,-74.35335,'site','view','drive','','1905–1982',
  'A tannery on Harrison Street in south Gloversville from 1905 until 1982, listed by the EPA under the name Comrie, Inc. The EPA\'s 2024 brownfield plan describes abandoned, deteriorated two-story buildings totalling 83,485 square feet, part of them owned by the city.',
  look='The abandoned two-story tannery buildings on Harrison Street. Deteriorated; closed.',
  hook='',
  accn='92 and 96 Harrison Street; abandoned buildings, partly city-owned. Look from the street; do not enter.',
  links=[EPA, BOA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('lincoln-street-tannery-decca-gloversville','Lincoln Street tannery and Decca record plant','Gloversville','mohawk','industry','standing',43.05605,-74.34973,'site','view','walk','','late 1880s–2002',
  'From the late 1880s until 2002 this site held, in turn, a tannery, a vinyl record maker and a toy maker (EPA, 2024); the EPA lists the site as the former Decca Records plant. The building, 109,250 square feet, is privately owned and in 2024 was used to store vehicles, auto parts and waste oil.',
  look='The large plant on Lincoln Street, north-west of downtown. Private and unsecured; look from the street.',
  hook='Gloversville pressed records as well as gloves.',
  accn='80 Lincoln Street; private. Look from the street; do not enter.',
  links=[EPA, BOA],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('prospect-hill-cemetery-gloversville','Prospect Hill Cemetery','Gloversville','mohawk','burial','standing',43.04767,-74.33542,'area','view','walk','cemeteries','1855',
  'Twenty acres on the east side of Gloversville were bought for a cemetery in 1855, at a cost of $1,000, and the first burial was that of Lewis Meade (Beers, 1878).',
  look='A hillside cemetery of the later 1800s on the east side of the city. Monuments not checked.',
  hook='',
  accn='On the east side of the city. Who owns and runs it, and its visiting rules, were not checked: look from its entrance.',
  links=[L('Beers, History of Montgomery and Fulton Counties (1878): Gloversville','https://fulton.nygenweb.net/history/FWBeersglov.html')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('aj-and-g-park-gloversville','A. J. & G. Park (Parkhurst Field)','Gloversville','mohawk','amuse','standing',43.03158,-74.35487,'site','view','walk','','1906',
  'The A., J. & G. Baseball Park opened on July 12, 1906, as home of the "Jags" of the New York State League; the markers say it had a grandstand for 1,500 and hosted future Hall of Famers, major league, Negro league, semi-pro and factory teams. The Parkhurst family sold the grounds to Gloversville Little League in 1992, and baseball is still played here.',
  look='The Little League field, with a marker on a building gable and a monument at the original home plate of "JAG Park"; the old railroad beyond left field is now the rail trail. The grandstand is spoken of in the past.',
  hook='Over a century of baseball where Negro league teams once played.',
  accn='Gloversville Little League\'s Parkhurst Field, Harrison Street. Look from the street or the rail trail; field hours not checked.',
  links=[L('HMdb: A. J. and G. Park','https://www.hmdb.org/m.asp?m=76527'), L('HMdb: Parkhurst Field','https://www.hmdb.org/m.asp?m=304569')],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'first-methodist-church-gloversville':'ArcGIS geocoder point for 7 Elm Street.',
 'gustav-levor-house-gloversville':'ArcGIS geocoder point for 23 Prospect Avenue.',
 'kingsboro-congregational-church-gloversville':'ArcGIS geocoder point for 255 Kingsboro Avenue.',
 'kingsborough-hotel-gloversville':'ArcGIS geocoder point for 34 South Main Street.',
 'palace-diner-gloversville':'ArcGIS geocoder point for 62 South Main Street; on the aerial it falls at the edge of the street beside small buildings, so the diner itself was not picked out (site).',
 'schine-memorial-hall-gloversville':'ArcGIS geocoder point for 40 North Main Street.',
 'old-city-hall-gloversville':'ArcGIS geocoder point for 44 North Main Street.',
 'eccentric-club-gloversville':'OpenStreetMap club point and ArcGIS geocoder point for 109 North Main Street agree.',
 'fjg-headquarters-trail-station-gloversville':'HMdb position of the Trail Station Park marker on West Fulton Street; the aerial shows the green of the park.',
 'daniel-hays-tannery-gloversville':'ArcGIS geocoder point for 177 West Fulton Street, on a large mill building on the aerial.',
 'tradition-leather-tannery-gloversville':'Geocoder point for 44 West Eleventh Avenue fell on the street; moved 56 m south-east onto the rubble field between West Eleventh and West Tenth Avenues that the leaf-off aerial shows (the aerial may predate the clearance); a dark building just south may be the one left standing.',
 'comrie-tannery-gloversville':'ArcGIS geocoder point for 92 Harrison Street, on a large flat-roofed building; a long, broken-roofed building lies about 80 m south-west, which may be part of the same tannery.',
 'lincoln-street-tannery-decca-gloversville':'ArcGIS geocoder point for 80 Lincoln Street, on a large saw-tooth-roofed plant filling the block.',
 'prospect-hill-cemetery-gloversville':'OpenStreetMap cemetery area point; the aerial shows wooded grounds with lanes and rows of stones. An area pin.',
 'aj-and-g-park-gloversville':'HMdb position of the Parkhurst Field marker, at the field house between the diamonds on the aerial.',
}
