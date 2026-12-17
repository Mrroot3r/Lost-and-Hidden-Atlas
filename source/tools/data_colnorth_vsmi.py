# Northern Columbia County, New York, north of latitude 42.30: Kinderhook (the village district, the James Vanderpoel House,
# Martin Van Buren's grave in the Reformed Church cemetery, the Persons of Color Cemetery), Valatie (the 1878 Presbyterian
# church, the Nathan Wild House), Chatham (Tracy Memorial Village Hall, the Spengler truss bridge, the Peck House at North
# Chatham), New Lebanon (Samuel J. Tilden's tomb, the Church of Our Saviour at Lebanon Springs), Canaan (the Lace House)
# and Columbiaville in Stockport (the Smith Octagon House, a grout house of about 1860).
# Read from Wikipedia, the National Register records and the forms for the Persons of Color Cemetery, Tracy Memorial
# Village Hall and the Smith Octagon House, the Cultural Landscape Foundation, the National Park Service, HMdb, Waymarking,
# Bridges and Tunnels, the Columbia County Historical Society, the Episcopal Diocese of Albany and the Village of Chatham.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'colnorth_vsmi','label':'Northern Columbia County, New York','added':'2026-12-17 18:42'}

PLACES=[
N('tilden-monument-new-lebanon','Gov. Samuel J. Tilden Monument, Cemetery of the Evergreens','New Lebanon','hud','burial','standing',42.47496,-73.38564,'exact','public','drive','','1895–1896',
  'The tomb of Samuel J. Tilden (1814–1886), governor of New York, who lost the presidential election of 1876. It was designed by the architect Ernest Flagg, who trained at the Ecole des Beaux-Arts: a nine-and-a-half-ton cut granite sarcophagus on a raised platform of four granite steps, over three brick-arched crypts entered through a cast-bronze gate. Wikipedia says it was built in 1895 and 1896; the Cultural Landscape Foundation says it was completed in 1895. It stands near the middle of the Cemetery of the Evergreens, incorporated in 1872.',
  look='A big plain granite sarcophagus on its stepped platform, set on a round mound edged with cut-granite curbing, the grandest monument in an eight-acre Picturesque cemetery of winding drives and open lawn, with evergreens on the rise to the north and the Wyomanock Creek ravine to the east. The bronze gate to the crypt is in the platform.',
  hook='The loser of 1876, under nine tons of granite in a country cemetery.',
  accn='Cemetery of the Evergreens, on Cemetery Road off NY 22 at Lebanon Springs, in the town of New Lebanon; no page read says who owns or runs it, or gives visiting hours or rules; it is an active cemetery, so visit in daylight, keep to the drives and leave services undisturbed.',
  links=[W('Gov. Samuel J. Tilden Monument'), NR('06000573','Tilden, Gov. Samuel J., Monument'), L('Cultural Landscape Foundation: Cemetery of the Evergreens','https://www.tclf.org/landscapes/cemetery-evergreens')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='Ernest Flagg', archw='National Register record (architect Flagg, Ernest), Wikipedia and the Cultural Landscape Foundation'),

N('church-of-our-saviour-lebanon-springs','Church of Our Saviour, Lebanon Springs','New Lebanon','hud','worship','standing',42.47417,-73.38056,'site','open','drive','','1872–1881',
  'An Episcopal church in the English Gothic Revival style at the old spa hamlet of Lebanon Springs, built between 1872 and 1881 and dedicated in 1881. The diocese says missionaries came to the Wyomanock valley from 1710, that Bishop Doane made the parish a mission of the Diocese of Albany in November 1869, and that it is still a working parish. The National Register record names Charles S. Edgerton among its designers.',
  look='A simple stone and wood church: a rectangular nave with the chancel at the rear, a side vestibule and a small sacristy, a steep slate roof, a three-stage bell tower and lancet windows. A rectory of about 1890 and a 1934 garage stand on the lot. Interior not checked.',
  accn='Episcopal Diocese of Albany parish at 14460 State Route 22, near its junction with US 20. Sunday service time from the diocese\'s parish page; the church\'s own site was not read. Look from the road at other times.',
  links=[W('Church of Our Saviour (New Lebanon, New York)'), NR('97000067','Church of Our Saviour'), L('Episcopal Diocese of Albany: Church of Our Saviour, Lebanon Springs','https://albanyepiscopaldiocese.org/church-of-our-savior-lebanon-springs-ny/')],
  conf=None, th=None, thn=None, brick='no', hours='Sunday service 8:30 a.m.',
  arch='Charles S. Edgerton', archw='National Register record (architects "Edgerton, Charles S., et al")'),

N('lace-house-canaan','Lace House (Uriah Edwards House)','Canaan','hud','landmark','standing',42.37691,-73.4292,'exact','view','drive','','1806',
  'Uriah Edwards, a storekeeper from Richmond, Massachusetts, built this Federal house in the hamlet of Flatbrook two years after his 1804 marriage to Betsy Olmsted; the National Register record names the Fuller Brothers as its designers. It is far more ornamented than other Federal houses in the county, with most of the decoration lavished on the porch, and was nicknamed the Lace House soon after it was built. Edwards sold land to the Albany and West Stockbridge Railroad and served as town supervisor and assemblyman; after a long inheritance suit the house stood empty until 1921, and a family that bought it in the 1980s restored it and ran it as a bed and breakfast.',
  look='A two-story, five-bay clapboarded house on a drystone foundation with a south wing and brick chimneys at the ends. The front portico has paired fluted columns and a pediment with dentils, fluted pilasters run up the front and the corners to a frieze of medallions and dentils, and the main door has a large fanlight. Wikipedia says much original plaster, carved moulding and mantels survive inside; the kitchen wing is a 20th-century replacement. A private house.',
  hook='A Federal house so fancy the neighbors called it lace.',
  accn='Private house on the east side of NY 22 opposite Miller Road, about a mile north of the Thruway\'s Berkshire spur. Look from the road; there is no public parking.',
  links=[W('Lace House (Canaan, New York)'), NR('85000336','Lace House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Fuller Brothers', archw='National Register record (architects Fuller Brothers) and Wikipedia'),

N('spengler-bridge-chatham','Spengler Bridge','Chatham','hud','landmark','standing',42.43083,-73.59898,'exact','view','drive','','1880',
  'An iron Pratt truss bridge over Kinderhook Creek, built in 1880 by the Morse Bridge Company of Youngstown, Ohio, and named for Henry Cones Spengler (1847–1911), a highway commissioner. It is two Pratt trusses with counters, each 138 feet long, carrying a 16-foot roadway. Bridges and Tunnels says the county thought of demolishing it in 1968 because of its deck and it was renovated for foot traffic in 1977; its listing calls it pedestrian, while a reader comment there says the county has since closed it even to walkers and that local groups are working on the deck.',
  look='A single through truss of iron on the old line of Spengler Road over the creek. Whether you can walk onto it now is not settled: the sources disagree.',
  accn='On Spengler Road (mapped as Spangler Road) over Kinderhook Creek in the town of Chatham. No page read says who owns it now. Look from the road ends; do not go onto the bridge if it is barricaded, and do not park in the roadway.',
  links=[W('Spengler Bridge'), NR('73001172','Spengler Bridge'), L('Bridges and Tunnels: Spengler Bridge','https://bridgestunnels.com/location/spengler-bridge/')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Morse Bridge Company', archw='National Register record (Morse Bridge Co.) and Wikipedia: built by the Morse Bridge Company of Youngstown, Ohio'),

N('tracy-memorial-village-hall-chatham','Tracy Memorial Village Hall','Chatham','hud','civic','standing',42.3636,-73.59467,'exact','open','drive','','1912–1913',
  'Chatham\'s village hall, built in 1912 and 1913 by the Torrington Building Company of Connecticut to the plans of Horace W. Peaslee, a Columbia County man then starting a career in Washington that took in Meridian Hill Park and the grounds of the Marine Corps War Memorial. Delia and Margaret Tracy, the mother and widow of Albert E. Tracy (1866–1910), paid more than $40,000 for it and set up a fund for its upkeep, and it was dedicated in 1913. A cup fountain made by the H.F. Jenks Company of Pawtucket to water horses was set in Central Square in front of it in 1914, and a brick firehouse went up behind it in 1925.',
  look='A two-story Neoclassical hall of brick in Flemish bond over hollow terra cotta block, with cut marble dressings, a cupola, and a grey marble Ionic portico on pink granite steps; the frieze reads "TRACY MEMORIAL VILLAGE HALL". The form says much of the 1913 mahogany furniture, lighting, doors and woodwork is still in use; the old fire company\'s hall upstairs is the town courtroom. The firehouse behind carries a tablet, "CHATHAM FIRE DEPT 1925", and the horse fountain stands in the roundabout.',
  hook='A marble-porticoed village hall that launched a Washington landscape architect.',
  accn='Village of Chatham, 77 Main Street (NY 66), on Central Square; it holds the village offices, the police department, the town court and a food pantry. The village page read gives no office hours: call 518-392-5821. Parking behind the hall by the driveway on its northeast side.',
  links=[W('Tracy Memorial Village Hall Complex'), L('National Register nomination: Tracy Memorial Village Hall Complex','https://npgallery.nps.gov/GetAsset/5daf401c-04f9-429c-b219-2d9887b9ac88'), L('Village of Chatham: village government','https://villageofchathamny.gov/village-government')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Horace W. Peaslee', builder='Torrington Building Company', archw='National Register nomination (architect Peaslee, Horace W.; contractors Torrington Building Company) and the Village of Chatham'),

N('peck-house-north-chatham','Peck House','North Chatham','hud','landmark','standing',42.47523,-73.63255,'site','view','drive','','about 1848',
  'An imposing Greek Revival house at the crossroads of County Road 32 and NY 203 in the hamlet of North Chatham, reconstructed about 1848. It is listed on its own and as part of the North Chatham Historic District, a 2012 district of 131 buildings and structures strung along NY 203.',
  look='A symmetrical two-story house five bays wide and one deep, with a large one-and-a-half-story wing behind, a three-bay porch on Doric columns, and a brick smokehouse on the lot. Wikipedia says Greek Revival detail survives inside. A private house.',
  accn='Private house at the corner of County Road 32 and NY 203. Look from the road. The North Chatham depot is a short walk south.',
  links=[W('Peck House (Chatham, New York)'), NR('99000869','Peck House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('first-presbyterian-church-valatie','First Presbyterian Church, Valatie','Valatie','hud','worship','standing',42.41525,-73.67622,'exact','view','drive','','1878',
  'A High Victorian Gothic church built in 1878 for the Presbyterians of Valatie, the mill village where nine cotton mills once ran on the falls of the Valatie Kill and Kinderhook Creek; the National Register record names the firm of Ogden and Wright. It is still the congregation\'s church.',
  look='A one-story church of face brick with limestone trim under three very steep gable roofs of polychrome slate, with dormers, a porte cochere and an engaged brick tower topped by an open belfry. The white building behind is the fellowship hall. Interior not checked.',
  accn='On Church Street, Valatie. The congregation\'s page gives a 10 a.m. Sunday service by Facebook or Zoom and does not say the building opens otherwise; look from the street.',
  links=[W('First Presbyterian Church (Valatie, New York)'), NR('79001574','First Presbyterian Church'), L('First Presbyterian Church of Valatie','https://sites.google.com/view/firstpresbyterianchurchofvalat/home')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Ogden and Wright', archw='National Register record (architects Ogden & Wright)'),

N('nathan-wild-house-valatie','Nathan Wild House','Valatie','hud','landmark','standing',42.41396,-73.67911,'site','view','drive','','1826',
  'Nathan Wild and his brother James came from England soon after 1800, and the Wilds\' cotton mills made Valatie an industrial village; Nathan built the first brick mill in 1828 and this house in 1826. It began as a two-story Federal house and grew wings, an Italianate dress and, before 1873, a ballroom on the west wing as the mills prospered. The mills themselves are gone: Wikipedia says the last of Wild\'s mills, a five-story brick mill of 1846 on Kinderhook Creek, was demolished about 1986, and only the old mill office, now a house, stands.',
  look='A wood-frame house facing south over Main Street on a 3.7-acre lot that runs a full block, with a front porch, a small back porch of about 1850 and its long wings. Wikipedia says little original detail is left inside. A private house; it was a bed and breakfast for some years.',
  hook='The mill owner\'s house outlived every one of his mills.',
  accn='Private house on Main Street (NY 203) in the village of Valatie. OpenStreetMap maps an information board for it on the street. Look from the sidewalk.',
  links=[W('Nathan Wild House'), W("Wild's Mill Complex"), NR('91000612','Nathan Wild House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('james-vanderpoel-house-kinderhook','James Vanderpoel House (House of History)','Kinderhook','hud','landmark','standing',42.39528,-73.69958,'exact','open','drive','','about 1819–1820',
  'Built about 1819 or 1820 for James Vanderpoel, a Kinderhook lawyer and judge, and the strongest Federal house in the village, which grew fast in those years. The Columbia County Historical Society keeps it as a museum, showing paintings and decorative arts from its collection, with its shop and bookshop.',
  look='A two-story, five-bay house of local brick trimmed with marble, on a fieldstone foundation, under a side-gabled roof. Inside: exhibitions from the society\'s collection (portraits of New Yorkers when it was read).',
  accn='Columbia County Historical Society, 16 Broad Street (US 9), Kinderhook. Days, times and the $10 adult admission (members, students and children free) are from the society\'s page, which says the season opens April 27 and gives no closing date; check before going.',
  links=[L('Columbia County Historical Society: James Vanderpoel House','https://cchsny.org/?p=415'), W('Kinderhook Village District')],
  conf=None, th=None, thn=None, brick='?', hours='From late April: Friday to Sunday 11 a.m. to 4 p.m.'),

N('kinderhook-village-historic-district','Kinderhook village (Kinderhook Village District)','Kinderhook','hud','town','standing',42.39536,-73.69858,'area','public','walk','','1713 on',
  'Martin Van Buren\'s home village, settled by Dutch farmers from Fort Orange in the 17th century on the bluff above a bend of Kinderhook Creek. The Register district of 1974 held 250 buildings, most older than 1900: the Cornelius Schermerhorn House at 33 Broad Street (1713 to 1770), Dutch gambrel roofs at 26 William Street and 15 Hudson Street, David Van Schaack\'s brick house of 1774 at 24 Broad Street, where the defeated General Burgoyne was entertained in October 1777, Federal and Greek Revival houses of the boom years, and St. Paul\'s Episcopal Church in Carpenter Gothic. The railroads passed it by after 1850, so the village changed little; the commercial row on Hudson Street replaced buildings lost in an 1880 fire.',
  look='Walk out from the square where Albany Avenue, Broad, Chatham and Hudson streets meet: Broad Street (US 9) holds the Van Schaack and Vanderpoel houses, Hudson Street the post-1880 commercial row and a marker near the site of the Van Buren tavern at 46 Hudson Street, and William and Sylvester streets the older houses and St. Paul\'s. The houses are private.',
  hook='A Dutch village the railroad forgot, so it never changed.',
  accn='Public streets in the Village of Kinderhook; park on the streets round the square. The houses are private: look from the sidewalk. The Vanderpoel House museum on Broad Street opens on weekends in season.',
  links=[W('Kinderhook Village District'), W('Kinderhook (village), New York')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='james-vanderpoel-house-kinderhook: the district is the whole village; the Vanderpoel House is one museum building in it'),

N('van-buren-grave-kinderhook-cemetery','Martin Van Buren\'s grave, Kinderhook Reformed Church Cemetery','Kinderhook','hud','burial','standing',42.40298,-73.70305,'site','public','drive','','1818 on',
  'The burying ground of the Kinderhook Reformed Church, which was organized in 1712. The old ground was in the village centre; in 1817 the people asked the state to move it, which it allowed on condition that every grave be reburied, and the first parcel here was bought in 1818, with more added in 1845, 1858 and 1899. Martin Van Buren, the eighth president, born in Kinderhook, was buried here in 1862 beside his wife Hannah, who died in 1819, and their son Martin Jr.',
  look='The Van Buren family plot is marked by a granite obelisk about 15 feet tall; its worn inscription is copied on a plaque at the base, and a state marker stands at the cemetery entrance. A graveside ceremony is held at the obelisk every December 5, Van Buren\'s birthday.',
  hook='A president\'s grave in a Dutch church\'s village burying ground.',
  accn='Owned and kept by the Kinderhook Reformed Church, on Albany Avenue (County Route 21) about 0.6 mile northwest of the village square. Hours are from the National Park Service page; the entrance sign also says motor vehicles are not allowed inside, so park on the road shoulder at the entrance and walk in.',
  links=[L('National Park Service: Martin Van Buren gravesite','https://www.nps.gov/places/martin-van-buren-gravesite.htm'), W('Reformed Dutch Church (Kinderhook, New York)'), L('HMdb: Gravesite','https://www.hmdb.org/m.asp?m=37474'), L('Waymarking: Kinderhook Reformed Church Cemetery','https://www.waymarking.com/waymarks/WM14KMM_Kinderhook_Reformed_Church_Cemetery_Kinderhook_NY_USA')],
  conf=None, th=None, thn=None, brick='no', hours='Sunrise to sunset, all year'),

N('persons-of-color-cemetery-kinderhook','Persons of Color Cemetery at Kinderhook','Kinderhook','hud','burial','standing',42.395505,-73.704275,'site','public','walk','','about 1816–1861',
  'A burial ground for Kinderhook\'s Black residents, set up about 1816 on land willed for the purpose by John Rogers, an Irish-born storekeeper who lived in the Van Schaack house on Broad Street. Nobody knows how many people lie here: the National Register form says countless, and takes it, while saying it is far from clear, that some had once been enslaved and others belonged to the free Black community; it was used until the ground was full. Boy Scouts cleared it in the 1970s, the village has mowed it since about 1990, and it was listed in 2016.',
  look='A plain lawn of about a third of an acre with a small group of simple gravestones dated 1816 to 1861; only 11 can still be read, three for adults and eight for children. A wooden fence runs along one side.',
  accn='Beside the Village of Kinderhook\'s park (playground and ball fields, deeded to the village by the Rothermel family in 1951; the deed names the cemetery beside it), reached by the extension off Rothermel Avenue, north of Broad Street and west of Albany Avenue. The form says the village mows it; who holds title to the burial plot itself, and any rules, were not found. It is a burial ground: walk on the grass with care and leave the stones as they are.',
  links=[L('National Register nomination: Persons of Color Cemetery at Kinderhook','https://npgallery.nps.gov/GetAsset/30e1889b-2b7a-43d8-b77c-d389c24de28c'), NR('16000107','Persons of Color Cemetery at Kinderhook')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('smith-octagon-house-columbiaville','Smith Octagon House','Columbiaville','hud','landmark','standing',42.32858,-73.75295,'exact','view','drive','','about 1860',
  'An eight-sided house of about 1860 in the mill hamlet of Columbiaville, built on the plan Orson Fowler set out in "A Home for All", with walls two feet thick of grout: sand, gravel, lime and stones poured in place. The nomination names no builder; it belonged to the Smith family. After a 1962 sale it was abandoned and parts of the grout walls fell, until a buyer of 2002 restored it. It is now on the National Register and is a private house.',
  look='Two stories with eight equal sides, six-over-six windows set one and two to a wall, a low eight-sided hipped roof and an octagonal belvedere on top. The grout walls are plastered and, since the 1920s, covered in clapboards.',
  hook='Fowler\'s poured-gravel octagon, brought back from collapse.',
  accn='Private house at 1250 US Route 9, Columbiaville, town of Stockport. Look from the road; no parking.',
  links=[L('National Register nomination (New York State copy): Smith Octagon House','https://www.parks.ny.gov/documents/shpo/national-register/SmithOctagonHouseStockportColumbiaCo.pdf')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),
]

PIN_NOTES={
 'tilden-monument-new-lebanon':'Started at OpenStreetMap\'s point for the Cemetery of the Evergreens and moved about 30 m onto the round mound inside the loop drive, with a monument at its centre, that the leaf-off aerial shows in the middle of the cemetery, where the Cultural Landscape Foundation puts the tomb.',
 'church-of-our-saviour-lebanon-springs':'Wikipedia article coordinate, on a lawn south of the NY 22 and US 20 junction beside a small group of buildings; which of them is the church could not be told from the aerial, so the pin is marked site, not exact.',
 'lace-house-canaan':'Wikipedia\'s point fell on NY 22; moved about 27 m north onto the house with the round front drive on the east side of the road that the aerial shows.',
 'spengler-bridge-chatham':'Wikipedia\'s point was in a field west of the creek; moved about 60 m east, in two steps, onto the dark through truss over Kinderhook Creek that the aerial shows at the end of the road.',
 'tracy-memorial-village-hall-chatham':'Address lookup of 77 Main Street (PointAddress); the aerial shows it on a large building just southeast of the Central Square roundabout.',
 'peck-house-north-chatham':'Wikipedia\'s point was in woods about 70 m west of the crossroads; moved onto the crossroads of County Road 32 and NY 203 at the bridge, where Wikipedia says the house stands. Which corner house it is was not settled on the aerial, so the pin is marked site.',
 'first-presbyterian-church-valatie':'OpenStreetMap place-of-worship point (nom.py), about 35 m east of Wikipedia\'s point, which was on the street; the aerial shows a long church building there east of the road.',
 'nathan-wild-house-valatie':'Started at the OpenStreetMap information board on Main Street and moved about 37 m north onto the large many-winged house north of the road that the aerial shows; marked site because no source gives its footprint.',
 'james-vanderpoel-house-kinderhook':'Address lookup of 16 Broad Street (PointAddress); the aerial shows it on a dark-roofed house set back from Broad Street.',
 'kinderhook-village-historic-district':'The village square where Albany Avenue, Broad, Chatham and Hudson streets meet (start.py\'s village centre); the aerial shows the crossroads at the ring.',
 'van-buren-grave-kinderhook-cemetery':'Waymarking\'s coordinate for the cemetery (N 42 24.179, W 73 42.183); the aerial shows rows of stones on both sides of the cemetery road there. The obelisk itself could not be picked out, so the pin is marked site.',
 'persons-of-color-cemetery-kinderhook':'Register list coordinate; the aerial shows open grass beside the road between the two ball fields of the village park, which fits the form\'s description. The stones are not visible, so the pin is marked site.',
 'smith-octagon-house-columbiaville':'Address lookup of 1250 US Route 9, which matches the nomination\'s 42.328562, -73.752900; the aerial shows the round eight-sided house with its circular drive right on the pin.',
}
