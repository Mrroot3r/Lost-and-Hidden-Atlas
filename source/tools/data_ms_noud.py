# December 27, 2026: Covington County, Mississippi (batch ms_noud), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the National Register nomination of the Mount Olive Historic District (Park Service copy), the state
# historic resources inventory map layer (MDAH), historical marker pages and their photographs (HMdb), Mississippi Rails town pages,
# the Covington County Library System and county historical society pages, Wikipedia, and aerial pictures (USDA, August and September
# 2025) for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
FORM=L('National Register district nomination (Park Service)','https://npgallery.nps.gov/GetAsset/6cbda498-2358-4a6b-a589-914cb61a337c')
NRD=L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/100004507')
def HRI(n): return L('State historic resources inventory (MDAH map layer)','https://gisserver.mdah.ms.gov/arcgis/rest/services/Hosted/Architecture/FeatureServer/0/query?where=primarykey%3D'+n+'&outFields=inventoryno,gishistoricname,historicuses&f=html')
BATCH={'key':'ms_noud','label':'Covington County, Mississippi','added':'2026-12-27 14:49'}

STREET='Private building on a public street: look from the sidewalk. Parking is along Main Street. Who owns or uses it today was not checked.'

PLACES=[
N('downtown-mount-olive-ms','Downtown Mount Olive and its boulevard','Mount Olive','ms','town','standing',31.76118,-89.65560,'site','public','walk','','1899–1969',
'A railroad town laid out in December 1899 around a street 100 feet wide with a grass median down the middle, and incorporated on May 18, 1900. The Gulf and Ship Island '
'Railroad opened through it that July, and as many as five lumber mills worked around the town in its first twenty years. U.S. 49 ran down the boulevard from the 1930s '
'until the bypass of 1974. The National Register district, listed in 2019, takes in the stores on Main and South Sixth streets and the houses along the boulevard.',
look='Walk the median north of the stores: about 100 oaks were planted after the town began, most were lost in the tornado of April 1969, and the trees were planted again. '
'Downtown has its own entries here for the drug stores, the old fire station, the Masonic hall and others. Also look for the First United Methodist Church of 1954, '
'in blond brick with a steeple. Aerial pictures from 2023 and 2025 show part of the store row on the north side of Main Street, and the old fire station, without roofs.',
accn='Public streets, open at any time. The buildings are private property.',
links=[NRD,FORM,L('Mississippi Rails: Mt. Olive','https://msrailroads.com/Towns/Mt_Olive.htm')],
brick='some',bcol='mixed',stars=3),

N('calhoun-drug-company-mount-olive','Calhoun Drug Company building','Mount Olive','ms','shop','standing',31.76061,-89.65407,'site','view','walk','','1900–1903',
'A two-story brick store shaped like a flat iron to fit its corner, at 519 South Main Street. The district nomination calls it the largest commercial building in the '
'district and dates it to 1900 to 1903. Daniel Graham Calhoun, one of four brothers who helped build the town, was its pharmacist.',
look='Reddish-tan brick, three iron storefronts on three sides with double doors, arched second-floor windows, a stepped brick cornice, and at the front corner a '
'triangular sheet metal cap with raised letters that read "Calhoun Drug Co."',
accn='519 South Main Street. '+STREET,
links=[FORM,HRI('6065')],
brick='?',stars=3,stone='Calhoun Drug Co.',stonew='The National Register nomination: raised lettering on a sheet metal cap at the front corner'),

N('city-drug-store-mount-olive','City Drug Store (Dr. Fairly\'s drug store)','Mount Olive','ms','shop','standing',31.76032,-89.65395,'site','view','walk','','about 1900',
'A two-story red brick drug store at 102 South Sixth Street. Dr. Alexander Fairly, who practised in the village until about 1905, is recorded as building a "finely '
'equipped drug store" in Mount Olive in 1900, and deeds point to this building.',
look='The old wooden storefront is largely intact, with recessed double doors between angled windows and transoms above. Over the second floor hangs a curved '
'corrugated metal cover on an iron pipe frame, a kind the nomination says was once common and is now rare. The original front is well preserved behind it.',
accn='102 South Sixth Street. '+STREET,
links=[FORM],
brick='yes',bcol='red',stars=2),

N('calhoun-furniture-store-mount-olive','Calhoun Co. furniture store','Mount Olive','ms','shop','standing',31.76131,-89.65474,'site','view','walk','','1939',
'A one-story store at 502 South Main Street, built in 1939 for the furniture side of the Calhoun Company, one of the town\'s longest-lasting general merchants.',
look='Glass used as decoration: black and orange striped structural glass beside the storefront, and on the sign panel a black glass board lettered '
'"CALHOUN CO. INC. FURNITURE" in Art Deco letters, with a glass diamond at each end. Painted brick, with glazed terracotta capping the parapet. '
'Whether the glass is unbroken today was not checked.',
accn='502 South Main Street. '+STREET,
links=[FORM],
brick='no',bcol='painted',stars=3),

N('old-fire-station-mount-olive','Old Mount Olive Fire Station No. 1 and City Hall','Mount Olive','ms','fire','ruins',31.76133,-89.65509,'site','view','walk','','about 1935',
'The town\'s first surviving government building, two stories of red brick at 410 South Main Street. Fire engines and equipment had the ground floor and the town '
'offices were upstairs, until a new city hall was built across the street in 1975. A Works Progress Administration description of the town from about 1936 mentions it.',
look='The district survey describes a plywood truck door and a smaller door below a painted sign reading "Mt. Olive Fire Station No. 1", two pairs of windows upstairs '
'and panels of basket-weave brick under a stepped parapet. Aerial pictures from 2021 to September 2025 appear to show the roof gone with the walls still up. '
'Whether the sign is still readable was not checked.',
accn='410 South Main Street. Look from the sidewalk and stay outside: the roof appears to be gone. Who owns it was not checked.',
links=[FORM,HRI('6064')],
brick='yes',bcol='red',stars=3),

N('mount-olive-masonic-hall','Mount Olive Masonic Hall','Mount Olive','ms','lodge','standing',31.76085,-89.65478,'site','view','walk','','1938',
'The two-story brick hall of Mount Olive Lodge No. 264, at 505 South Main Street. A fire in January 1938 destroyed the building on Sixth Street that had held the '
'Masonic hall, together with a grocery, a beauty shop and a soda bottling plant. This building carries the date 1938.',
look='The upper floor has no windows, only three brick panels. The middle one holds a square of polished granite with the Masonic emblem above "1938", and a sign '
'with Masonic symbols hangs from the right corner.',
accn='505 South Main Street. '+STREET+' Whether the lodge still meets here was not checked.',
links=[FORM,HRI('6063')],
brick='yes',bcol='red',stars=2,stone='1938',stonew='The National Register nomination: a polished granite square with a Masonic symbol above the date "1938"'),

N('first-baptist-church-mount-olive','First Baptist Church of Mount Olive','Mount Olive','ms','worship','standing',31.76128,-89.65654,'exact','view','walk','','1926–1927',
'A large Neoclassical church of tan brick at 305 South Main Street, built in 1926 and 1927. The nomination names N. W. Overstreet, a well-known Mississippi architect, '
'as its designer, and calls it the older of the two churches in the historic district.',
look='Broad steps climb to a two-story porch with four plain Tuscan columns. Behind them are three pairs of wooden doors with star-patterned lights and transoms. '
'The nomination notes that the brickwork is pointed with silver roofing mastic. Interior not checked.',
accn='305 South Main Street. Look from the sidewalk. Service times and whether the church is open at other times were not checked.',
links=[FORM,HRI('6062')],
brick='no',bcol='buff',stars=3,arch='N. W. Overstreet',archw='The National Register district nomination'),

N('rawls-herrington-crawford-house','Rawls-Herrington-Crawford House','Mount Olive','ms','house','standing',31.76231,-89.65779,'exact','view','walk','','1900',
'A two-story Queen Anne house at 208 South Main Street, much larger than its neighbours of the same age. The merchants Jabus Rawls and his son Lucius came to the new '
'town from Columbia, built houses on Main Street and ran the Lampton-Rawls general store from 1900 to 1951. The nomination calls this one of the most prominent '
'houses of the first years.',
look='An L-shaped front with a two-story porch wrapping the corner on eight-sided columns, gable ends covered in patterned cut shingles, and fretwork in the gable '
'peaks. The walls are now vinyl-sided.',
accn='208 South Main Street. A private home as far as the sources say: look from the street and do not walk into the yard.',
links=[FORM,HRI('2145886954')],
brick='?',stars=2),

N('evans-woods-house-mount-olive','Evans-Woods House','Mount Olive','ms','house','standing',31.76274,-89.66135,'exact','view','walk','','1900',
'A Queen Anne house at 101 South Main Street, built soon after Marion McKay Evans moved to the new town. He had been lieutenant governor of Mississippi from 1890 '
'to 1896 and grand master of the state\'s Freemasons in 1889, and he served as Mount Olive\'s second mayor from 1902 to 1908.',
look='A porch that wraps one corner, a bay window under its own roof and a gabled dormer. The door has a transom and sidelights. The walls are now vinyl-sided. '
'Trees hide much of the house from the air.',
accn='101 South Main Street. A private home as far as the sources say: look from the street and do not walk into the yard.',
links=[FORM,HRI('2145907608')],
brick='?',stars=2),

N('polk-duckworth-feed-mill','Polk & Duckworth Feed Mill','Mount Olive','ms','mill','standing',31.75964,-89.65381,'exact','view','walk','','about 1930',
'A feed store and mill in corrugated iron at 105 Seventh Street South, from about 1930. Its painted name is still the best sign of what it did.',
look='Across the front the nomination records "Polk & Duckworth Feed Mill" and "Feed Seed Fertilizer", with painted "Master Mix" chevrons on each side. There are big '
'sliding doors, a drive-through along the back and four round metal feed bins on legs behind. Whether the lettering is still readable was not checked.',
accn='105 Seventh Street South. Private property: look from the street.',
links=[FORM,HRI('2145908613')],
brick='no',bcol='none',stars=2),

N('boxx-roberts-standard-station','Boxx and Roberts Standard Service Station','Mount Olive','ms','landmark','standing',31.76038,-89.65378,'site','view','walk','','about 1940',
'A gas station at 601 South Main Street, at what was then the junction of the main highway: Main Street carried U.S. 49 through town until the bypass of 1974. The '
'nomination says the building follows a plan set by the Standard Oil Company.',
look='A small white block with a cut-off corner holding the office door, a big window on each side, two garage doors on the Sixth Street side and two restroom doors. '
'The old pole lights and sign post were still there when the district was surveyed; the pumps were gone.',
accn='601 South Main Street, at Sixth Street. '+STREET,
links=[FORM,HRI('2145908608')],
brick='no',bcol='none',stars=2),

N('old-williamsburg-school','Old Williamsburg School (courthouse square)','Williamsburg','ms','school','standing',31.61893,-89.61032,'exact','view','drive','','',
'Williamsburg was the county seat of Covington County from 1829 until 1906. This square held three courthouses, built in 1829, 1854 and 1894; the last was burned by '
'an arsonist in December 1904, after the railroad had passed the town by. A consolidated school opened on the square in 1912. Its high school closed in 1949 and the '
'rest in 1957. The long wooden school building by the historical marker was later used as a furniture store. When it was built was not found.',
look='A one-story white clapboard school with several wings, rows of windows and exposed rafter ends under the eaves. A photograph from December 2017 shows a furniture '
'store sign on the right-hand wing and the courthouse square marker in front.',
accn='938 Lake Mike Conner Road, at Yates Road, west of Collins. A business building: look from the road or the marker unless the shop is open. Whether the store is '
'still trading was not checked.',
links=[L('Historical marker: Courthouse Square at Williamsburg (HMdb)','https://www.hmdb.org/m.asp?m=110966'),L('Covington County courthouses (MSGenWeb)','https://msgw.org/covington/courthouse.htm'),HRI('6083')],
brick='no',bcol='none',stars=3),

N('seminary-depot-ms','Seminary Depot','Seminary','ms','rail','standing',31.56237,-89.49731,'exact','view','drive','','',
'The depot of the Gulf and Ship Island Railroad at Seminary, a town named for the Zion Seminary boarding school that opened here in the 1840s. The county acquired the '
'depot building, and the county library was housed in part of it from 1983 until 2000. A page of the county historical society says its research library is in the '
'depot, open by appointment. When the depot was built was not found.',
look='A long one-story building with a red roof, hipped at the ends, beside the tracks on an aerial picture of August 2025. That roof matches an undated photograph, '
'captioned as the Illinois Central depot, showing a wooden depot with a wide hipped roof and a projecting bay by the track. Older pictures show a taller two-story depot '
'at Seminary, apparently an earlier building. What the walls look like today was not checked.',
accn='Beside the railroad in the middle of Seminary. See it from the street; stay off the tracks. The historical society\'s page, which may be old, says its library '
'there is open to researchers by appointment.',
links=[L('Mississippi Rails: Seminary (older two-story depot)','https://msrailroads.com/Towns/Seminary.htm'),L('Covington County Library System: Seminary library history','https://www.ccls.lib.ms.us/seminary-ms/'),
L('County historical society library (MSGenWeb)','https://msgw.org/covington/ccghs/CCGHSlib.html'),HRI('6073')],
brick='?',stars=2),

N('collins-depot-ms','Collins Depot (Gulf and Ship Island Railroad)','Collins','ms','rail','standing',31.64622,-89.55434,'exact','view','drive','','',
'Collins began as Williamsburg Depot, the stop that drew the sawmills, the people and in 1906 the county seat away from old Williamsburg two miles west. The depot by '
'the tracks was built by the Gulf and Ship Island Railroad and later belonged to the Illinois Central. By 1979 it was an auto parts store. When this building went '
'up was not found. The state\'s historic inventory lists a renovation in 2011.',
look='A long, low building under a broad gabled roof beside the tracks. Photographs from 1979 show gray board-and-batten walls, a freight door and a projecting bay '
'toward the rails. An aerial picture of August 2025 shows the long roof still there; the walls were not checked.',
accn='Beside the railroad crossing in the middle of Collins. Look from the street and stay off the tracks. Who owns and uses it was not checked.',
links=[L('Mississippi Rails: Collins (photographs of 1979)','https://msrailroads.com/Towns/Collins.htm'),HRI('6050'),L('State historic resources inventory: Gulf and Ship Island Depot, Collins','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=6050&view=architectural')],
brick='no',bcol='none',stars=2),
]

PIN_NOTES={
'downtown-mount-olive-ms':'On the median of Main Street among the stores.',
'calhoun-drug-company-mount-olive':'On the corner building at the address listed in the state inventory, seen from the air.',
'city-drug-store-mount-olive':'On the building on South Sixth Street, seen from the air.',
'calhoun-furniture-store-mount-olive':'On the roof on the north side of Main Street, seen from the air.',
'old-fire-station-mount-olive':'On the small square building at the street corner, seen on an aerial picture of September 2025.',
'mount-olive-masonic-hall':'On the hall, seen from the air.',
'first-baptist-church-mount-olive':'On the church roof, seen from the air.',
'rawls-herrington-crawford-house':'On the house among the trees, seen from the air.',
'evans-woods-house-mount-olive':'On the house, partly under trees.',
'polk-duckworth-feed-mill':'On the mill roof, seen from the air.',
'boxx-roberts-standard-station':'On the corner of South Main and Sixth streets.',
'old-williamsburg-school':'On the school building, matched to the photograph beside the historical marker.',
'seminary-depot-ms':'On the depot roof beside the tracks.',
'collins-depot-ms':'On the long roof beside the tracks, taken to be the depot from the 1979 photographs and the state inventory point.',
}
