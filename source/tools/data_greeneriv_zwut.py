# Greene County, New York, the Hudson River side: National Register listings and old works the Atlas did not yet have in
# Catskill, Leeds, Athens, Coxsackie, West Coxsackie and New Baltimore (Thomas Cole's Cedar Grove, the tower of the
# Hop-o'-Nose knitting mill, the Wiley hose house, the Van Gelder octagon house, the 1792 Leeds bridge and the Leeds stone
# church, Zion Lutheran and the Van Loon houses in Athens, Brick Row, Reed Street, New Baltimore, a lime kiln and a paper
# mill ruin). Read from Wikipedia, the National Register records, the Thomas Cole site's own page, Brownstoner, the Upstate
# Weekly News local-history column, Open Valley, Great Northern Catskills and the Historical Marker Database.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'greeneriv_zwut','label':'Greene County river towns, New York','added':'2026-12-17 19:12'}

PLACES=[
N('thomas-cole-house-catskill','Thomas Cole House (Cedar Grove)','Catskill','hud','landmark','standing',42.22577,-73.86146,'exact','open','drive','','about 1812–1816',
  'The Thomson family built this Federal-style house as their farm home on a 155-acre holding above the Hudson; Wikipedia gives 1812 in one place and says construction was finished in 1816 in another, and the place was already called Cedar Grove then. The painter Thomas Cole, founder of the Hudson River School, rented rooms here from the early 1830s, married Maria Bartow in its west parlor in November 1836, painted The Voyage of Life in a studio in part of a barn, and died in the master bedroom in February 1848. The Greene County Historical Society bought it in 1998 with a grant from the Beecher Trust; it opened to the public in 2001, is a National Historic Landmark and has been a National Historic Site since 1999.',
  look='The main house, the Storehouse Studio (Cole\'s "old studio" of 1839, with the extra window he had cut for north light, where visitors see the easels he painted The Voyage of Life on) and the New Studio, Cole\'s own 1846 design, which was demolished in 1973 and rebuilt in 2016 from photographs, sketches by Frederic Church and Jasper Cropsey and a painting by Charles Herbert Moore. The grounds and gardens look west to the Catskill Mountains. The houses are seen by self-guided admission.',
  hook='The farmhouse where American landscape painting began, and the studio rebuilt from Frederic Church\'s sketches.',
  accn='Thomas Cole National Historic Site, 218 Spring Street, an affiliated area of the National Park Service run by its own trust. Enter from Spring Street; the lot is shared with Temple Israel, and more parking is on Hudson Avenue, Gardiner Street and High Street. Admission to the historic buildings by ticket (the Cole Center, shop, park and gardens are free). The Hudson River Skywalk across the Rip Van Winkle Bridge links it to Olana. Hours from the site\'s own Plan Your Visit page, read December 2026.',
  links=[W('Thomas Cole National Historic Site'), NR('66000522','Thomas Cole House'), ['Thomas Cole National Historic Site: Plan your visit','https://thomascole.org/visit/']],
  conf='mixed', th=None, thn=None, brick='?',
  hours='Historic buildings Friday to Sunday 11 a.m. to 3 p.m.; grounds daily dawn to dusk; buildings closed December 20, 2026 to January 7, 2027',
  was='lm-thomas-cole-house'),

N('croswell-parsons-paper-mill-ruin-new-baltimore','Croswell–Parsons Paper Mill Ruin (Hannacroix Creek Preserve)','New Baltimore','hud','industry','ruins',42.45828,-73.80037,'area','public','hike','','1815–1897',
  'A paper mill on the Hannacroix Creek, listed on the National Register in 2008 as an industrial ruin and archaeological site; the Park Service record gives 1815, 1855 and 1897 as its significant years and counts two sites and one structure. The ground is now the 113-acre Hannacroix Creek Preserve, whose Paper Mill Trail follows an old woods road past the sites of several 19th-century paper mills to a run of three waterfalls.',
  look='The foundation of a paper mill (Great Northern Catskills) and the old inside stone walls of the mills (a 2013 hiker\'s account) along the Paper Mill Trail, about a mile each way, with the falls beyond. Nothing stands above the walls. Which wall belongs to which mill was not checked.',
  hook='Stone walls of the mills that made paper on the Hannacroix, at the end of a woods road.',
  accn='Hannacroix Creek Preserve, entered from a parking area on the west side of Route 144 just south of the Albany County line (Great Northern Catskills, which links the New Baltimore Conservancy as the preserve\'s site). The land at the listing\'s point is mapped as Open Space Institute land. Foot trails only, no motor vehicles. Hours not checked. Stay off the walls.',
  links=[W('Croswell-Parsons Paper Mill Ruin'), NR('07001366','Croswell--Parsons Paper Mill Ruin'), ['Great Northern Catskills: Hannacroix Creek Preserve','https://www.greatnortherncatskills.com/explore/hannacroix-creek-preserve-hcp']],
  conf='mixed', th=None, thn=None, brick='?', hours='', was='croswell-parsons-paper-mill'),

N('leeds-bridge-catskill-creek','Leeds stone arch bridge over the Catskill Creek','Leeds','hud','landmark','standing',42.25606,-73.90440,'exact','view','drive','','1760–1792',
  'A four-arch stone bridge carrying the old Susquehanna Turnpike road (County Route 23B) over the Catskill Creek at Leeds. The Catskill Packet reported on August 6, 1792, that the erecting of a bridge over the creek had been completed on Thursday, July 26; a 1936 newspaper says it was built in 1760, and Open Valley says parts date to 1760, after a wooden bridge collapsed, and the rest to 1792. The state widened it by three feet in the early 1930s; in 1936, after a flood undermined the central pier, state engineers proposed a modern bridge, Leeds objected, and State Superintendent Frederick Stuart Green had it rebuilt by taking each piece down and putting it back exactly as it was built.',
  look='Four stone arches over a wide, rocky creek, the stones the same colour as the creek bed. The road deck carries traffic; the arches are seen best from the banks. Its present condition was not checked.',
  hook='A 1792 bridge the state took apart in 1936 and put back exactly as it was.',
  accn='A public road bridge on County Route 23B in the hamlet of Leeds. Look from the road and its shoulders; mind the traffic. Whether the banks below are public was not checked.',
  links=[['Upstate Weekly News: Local history by Dede Terns-Thorpe, Leeds Bridge','https://upstateweeklynews.com/articles/print/local-history-by-dede-terns-thorpe-leeds-bridge-stone-arch-structure-weakened-by-flood-waters/'], ['Open Valley: Leeds Bridge, painting by Joseph Lomoff','https://openvalley.org/items/show/1273']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('hop-o-nose-knitting-mill-tower-catskill','Hop-o\'-Nose Knitting Mill tower','Catskill','hud','industry','ruins',42.21287,-73.86642,'site','view','drive','','1881',
  'A knitting mill put up in 1881 at 130 West Main Street, on the west side of the Catskill Creek, by Wolfe Bros., carpenters, and Mull and Fromer, masons and builders; the Register listed it in 1995 for its architecture and industry, with Romanesque as its style. Wikipedia says the mill has since been demolished except for its tower, which stands over a lot full of brick demolition debris.',
  look='The tower alone, beside West Main Street near the mouth of the creek; the leaf-off aerial shows a small tall structure casting a long shadow over a cleared lot of old foundation slabs. When the mill came down and who owns the lot were not checked.',
  hook='One tower left of a Catskill knitting mill.',
  accn='A lot at 130 West Main Street; owner and any fence not checked. Look from the road.',
  links=[W('Hop-o\'-Nose Knitting Mill'), NR('95000959','Hop-O-Nose Knitting Mill')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Wolfe Bros.; Mull & Fromer', archw='Wikipedia: built by Wolfe Bros., carpenters, and Mull & Fromer, Masons and Builders, in 1881'),

N('houghtaling-farm-lime-kiln-west-coxsackie','Peter Houghtaling Farm and Lime Kiln','West Coxsackie','hud','industry','standing',42.39080,-73.85430,'area','ask','drive','','1794–early 1900s',
  'A farm off Lime Kiln Road whose 1794 stone house, well and smokehouse of about the same date, three 19th-century barns, privy, burying ground and an early 20th-century equipment barn and chicken coop were listed together in 1986. Its lime kiln, built between 1850 and 1880, has battered walls of mortared rubble limestone: it burned the local limestone into lime.',
  look='A stone farmhouse, barns and the kiln, a squat tapering stone stack. The pin is on the only farmstead near the listing\'s point, on a lane off Lime Kiln Road; where on the farm the kiln stands was not checked.',
  hook='A farm with its own lime kiln in the Coxsackie hills.',
  accn='Private farm. Not open; ask the owner before going on the land. Lime Kiln Road is public.',
  links=[W('Peter Houghtaling Farm and Lime Kiln'), NR('86000491','Houghtaling, Peter, Farm and Lime Kiln')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('van-gelder-octagon-house-catskill','David Van Gelder Octagon House (Springside)','Catskill','hud','landmark','standing',42.21823,-73.87326,'exact','view','walk','','1860',
  'A brick house built in 1860 on the eight-sided plan made popular by the phrenologist Orson Squire Fowler, who called it "a superior plan". Each of its two floors has four large square rooms and four small triangular ones, and a central stair climbs to a cupola on the roof; a kitchen wing was added, Wikipedia says, in about the mid-1870s. Listed on the Register in 1998.',
  look='The eight-sided house shows plainly on the aerial among trees on its corner lot, with its cupola. Private home: interior not checked.',
  hook='Fowler\'s octagon plan in a Catskill side street.',
  accn='Private home. Wikipedia gives 21 Walnut Street and the Register record 47 Division Street (the corner). Look from the street.',
  links=[W('David Van Gelder Octagon House'), NR('97001620','Van Gelder, David, Octagon House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('wiley-hose-company-catskill','Wiley Hose Company Building (Hose Company No. 1)','Catskill','hud','civic','standing',42.21711,-73.86952,'site','view','walk','','1900',
  'A three-story firehouse built in 1900 by George W. Holdridge, a local builder, of brick made in the Catskill area, with stone and terra cotta trim. The West Catskill fire company it served began in 1855, took the name of General W. S. C. Wiley, owner of the Kaatskill Knitting Company, in 1893 and became Hose Company No. 1 in 1902. About 1930 the matching porticos on either side were added and the wooden floor of the apparatus bay was replaced with concrete for motor engines; it was a working firehouse until 1971.',
  look='A Queen Anne brick firehouse (the Register gives the style) with stone and terra cotta detail and a portico at each side. Present use and interior not checked.',
  hook='A Catskill hose house named for a knitting-mill general.',
  accn='At 30 West Bridge Street (Register record). Present owner not checked. Look from the street.',
  links=[W('Wiley Hose Company Building'), NR('95000962','Wiley Hose Company Building')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='George W. Holdridge', archw='Wikipedia: built in 1900 by George W. Holdridge, a local builder'),

N('leeds-dutch-reformed-church','Leeds Dutch Reformed Church','Leeds','hud','worship','standing',42.25475,-73.90130,'site','view','drive','','about 1818',
  'A stone church built about 1818 on the Susquehanna Turnpike (now County Route 23B) for the Reformed Dutch congregation of Leeds. It is two stories, gable-fronted, three bays wide and four deep, with plain Federal and Greek Revival touches; the square two-stage belfry with its octagonal spire clad in metal shingles was added about 1855. Listed on the Register in 1996.',
  look='A gable-fronted stone church with a belfry and metal-shingled spire on the main road through Leeds. Interior not checked.',
  hook='An 1818 stone church on the old turnpike.',
  accn='On County Route 23B in Leeds. Whether a congregation still meets and when was not checked. Look from the road.',
  links=[W('Leeds Dutch Reformed Church'), NR('96000141','Leeds Dutch Reformed Church')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('zion-lutheran-church-athens-ny','Zion Lutheran Church','Athens','hud','worship','standing',42.26837,-73.80536,'exact','view','walk','','1853',
  'A Greek Revival brick church built in 1853 on North Washington Street, with a pair of wooden Doric columns in antis (set between the ends of the side walls) and brick pilasters, and a square tower in two stages. Its lot was among land the early settler Albertus Van Loon gave for the town\'s church (Wikipedia). Listed on the Register in 1980.',
  look='The brick front with its two wooden Doric columns and pilasters, and the square tower. Interior not checked.',
  hook='A Greek Revival church on land the Van Loons gave.',
  accn='On North Washington Street (Route 385) in the village of Athens. Service times not checked. Look from the street.',
  links=[W('Zion Lutheran Church (Athens, New York)'), NR('80002620','Zion Lutheran Church')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('albertus-van-loon-house-athens','Albertus Van Loon House','Athens','hud','landmark','standing',42.26695,-73.80533,'exact','view','walk','','1724',
  'A storey-and-a-half house of native stone built in 1724 by Albertus Van Loon, one of the eight children of Jan Van Loon, the area\'s first European settler, who named the settlement Loonenburg; it is one of the oldest buildings in its part of the state. The gambrel roof was added between 1775 and 1800. After Albertus died in 1754 three generations of the family lived here, moving out early in the 1800s.',
  look='A long, low stone house under a gambrel roof on North Washington Street (Route 385), in what was the Upper Village. Private: interior not checked.',
  hook='A 1724 stone house in the village once called Loonenburg.',
  accn='Private home at 85 North Washington Street. Look from the street.',
  links=[W('Albertus Van Loon House'), NR('80002619','Albertus Van Loon House')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='Albertus Van Loon', archw='Wikipedia: built in 1724 by Albertus Van Loon'),

N('athens-lower-village-historic-district','Athens Lower Village','Athens','hud','town','standing',42.25987,-73.81087,'area','view','walk','','1706–1890s',
  'The old river village of Athens, between the Hudson, Route 385 and Vernon and Market Streets: 267 buildings counted in the Register listing of 1980, homes, stores and churches mostly of the 1800s, in the Federal, Greek Revival and late Victorian styles. Its oldest is the Jan Van Loon House at 39 South Washington Street, of 1706, of which one wall survives unchanged; Van Loon, a blacksmith who also worked silver, bought the land in 1685, and his family sold it in 1800 to Isaac Northrup, who laid out the village.',
  look='Streets of 19th-century houses, stores and churches running down to the river, with the Hudson–Athens lighthouse out in the channel. The Jan Van Loon House is a private home.',
  hook='A Hudson river village laid out on a 1685 blacksmith\'s land.',
  accn='Village streets; the houses are private. Look from the street.',
  links=[W('Athens Lower Village Historic District'), NR('80002616','Athens Lower Village Historic District'), W('Jan Van Loon House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('brick-row-athens','Brick Row','Athens','hud','town','standing',42.27799,-73.79826,'site','view','walk','','1860s–',
  'A street of 27 brick row houses just north of the village of Athens, near the river. Brownstoner (2024) says they are 1860s houses that an 1867 map labels tenant houses of the Saratoga and Hudson Railroad, the line Daniel Drew conceived with Cornelius Vanderbilt as an investor, ground for it broken in 1864; later residents worked in the brickyards and ice houses on the waterfront, and by 1920 many were Italian-born. Wikipedia says they were built as apartments for workers of the clay industry in the late 1800s and early 1900s. Listed as a historic district in 1980.',
  look='The row of attached brick houses lines one side of Brick Row off Route 385, plain on the aerial. Private homes.',
  hook='Railroad tenant houses that became the brickyard workers\' street.',
  accn='Brick Row is a village street; the houses are private. Look from the street.',
  links=[W('Brick Row Historic District'), NR('80002617','Brick Row Historic District'), ['Brownstoner: a railroad workers\' house in Athens\' Brick Row (2024)','https://www.brownstoner.com/upstate/athens-greene-county-8-brick-street/']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('reed-street-coxsackie','Reed Street and Reed\'s Landing','Coxsackie','hud','town','standing',42.35165,-73.79724,'site','view','walk','','1810–1890s',
  'The landing at the foot of Reed Street was a hub of commerce and travel by 1810: local goods went to market from here, steamboats docked and a ferry crossed the Hudson (the Reed\'s Landing marker). The street behind it is lined with two- and three-story commercial buildings of the mid-1800s with Italianate brick fronts, ornate brackets and deep eaves, and three late Federal houses; the 30 buildings were listed as a district in 1980.',
  look='A short street of brick commercial blocks near River Front Park, where the Reed\'s Landing marker stands on Pantaleo Place. Twin Federal brick townhouses of 1825 at 2–4 Mansion Street are said to have housed boat captains (Brownstoner, 2015).',
  hook='Coxsackie\'s steamboat landing street.',
  accn='Village streets and River Front Park (owner not checked). Shops\' hours not checked.',
  links=[W('Reed Street Historic District'), NR('80002621','Reed Street Historic District'), ['Historical Marker Database: Reed\'s Landing','https://www.hmdb.org/m.asp?m=179125'], ['Brownstoner: twin Federal townhouses in Coxsackie (2015)','https://www.brownstoner.com/?p=210845']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('bronk-silvester-house-coxsackie','Bronk–Silvester House','Coxsackie','hud','landmark','standing',42.35920,-73.81374,'exact','view','drive','','1811',
  'A Federal brick house of 1811 at 188 Mansion Street: two stories, two bays by five, on a stone foundation under a gabled roof, with a center hall inside. Listed on the Register on March 12, 2002.',
  look='A two-story brick house on Mansion Street. Private: interior not checked.',
  hook='',
  accn='Private home at 188 Mansion Street. Look from the street.',
  links=[W('Bronk-Silvester House'), NR('02000140','Bronk-Silvester House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('new-baltimore-hamlet-historic-district','New Baltimore hamlet','New Baltimore','hud','town','standing',42.44660,-73.78772,'area','view','walk','','late 1700s–1890s',
  'The old core of the Hudson river hamlet of New Baltimore, along Main Street from Route 144 south to Mill Street and on Church, New, Washington and Madison Streets: 94 buildings and a cemetery, dating from the late 1700s to the late 1800s, listed in 1996. It takes in houses, stores, the New Baltimore Reformed Church and its burying ground.',
  look='Federal, Greek Revival and late Victorian houses and stores along Main Street, the Reformed church and the cemetery.',
  hook='',
  accn='Hamlet streets; the houses are private. Look from the street. Whether the cemetery is open was not checked.',
  links=[W('New Baltimore Hamlet Historic District'), NR('96000139','New Baltimore Hamlet Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('salisbury-manor-leeds','Salisbury Manor','Leeds','hud','landmark','standing',42.26236,-73.92019,'site','ask','drive','','1730–1823',
  'A farmhouse built in 1730 by Francis Salisbury for his oldest son Abraham, northwest of Leeds on Route 145, and enlarged in 1760 and 1823, which left it a mix of styles. It was listed on the Register in 1979 for its architecture and as a record of colonial settlement.',
  look='A farmhouse in a clearing among woods; the pin is on the only house the aerial shows near the listing\'s point. Private: interior not checked.',
  hook='',
  accn='Privately owned (Wikipedia). Not open; the house is off the road, so ask before going up.',
  links=[W('Salisbury Manor'), NR('79001585','Salisbury Manor')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Francis Salisbury', archw='Wikipedia: built by Francis Salisbury for his oldest son Abraham; the Register record names Salisbury, Francis'),
]

PIN_NOTES={
 'thomas-cole-house-catskill':'The geocoder\'s point for 218 Spring Street, on the main house; it takes the place of the old landmark pin at the same spot.',
 'croswell-parsons-paper-mill-ruin-new-baltimore':'The Register list\'s point, in woods by the Hannacroix Creek near the Paper Mill Trail and a pool below falls; no wall shows through the trees on the aerial.',
 'leeds-bridge-catskill-creek':'On the County Route 23B bridge over the Catskill Creek, where OpenStreetMap marks the bridge; the aerial shows the deck over the water.',
 'hop-o-nose-knitting-mill-tower-catskill':'On a small tall structure with a long shadow in the cleared lot at 130 West Main Street, as seen on the leaf-off aerial.',
 'houghtaling-farm-lime-kiln-west-coxsackie':'On the only farmstead near the Register point, which falls in woods 300 m north; the farm is reached by a lane off Lime Kiln Road.',
 'van-gelder-octagon-house-catskill':'The geocoder\'s point for 21 Walnut Street and 47 Division Street, on the eight-sided roof that shows on the aerial.',
 'wiley-hose-company-catskill':'The geocoder\'s point for 30 West Bridge Street, among the buildings on the north side of the street; which roof is the firehouse was not settled.',
 'leeds-dutch-reformed-church':'Near the Register point, on a large gable-roofed building south of Route 23B; that it is the church was not confirmed.',
 'zion-lutheran-church-athens-ny':'The geocoder\'s point for Zion Evangelical Lutheran Church, on the large building beside North Washington Street.',
 'albertus-van-loon-house-athens':'The geocoder\'s point for 85 North Washington Street, where OpenStreetMap names the Albertus Van Loon House.',
 'athens-lower-village-historic-district':'On a street of the old village by South Franklin Street, moved off the trees where the Register list\'s point fell, 200 m west.',
 'brick-row-athens':'On the middle of the row of attached houses on Brick Row, seen on the aerial.',
 'reed-street-coxsackie':'The geocoder\'s point for Reed Street, among the commercial blocks above the riverfront park.',
 'bronk-silvester-house-coxsackie':'The geocoder\'s point for 188 Mansion Street, on the house.',
 'new-baltimore-hamlet-historic-district':'On Main Street, where OpenStreetMap has it, 90 m from the Register list\'s point, which fell on a house lot.',
 'salisbury-manor-leeds':'On the one house in a clearing 100 m southwest of the Register point, which falls in woods.',
}
