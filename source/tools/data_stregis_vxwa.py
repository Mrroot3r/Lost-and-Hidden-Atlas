# The lakes country of southern Franklin County, New York: Upper Saranac Lake, the St. Regis lakes, Paul Smiths, Lake Clear
# and Tupper Lake. Great Camps on the Register (Camp Wild Air, Moss Ledge, Prospect Point, Northbrook Lodge,
# White Pine Camp, Lady Tree Lodge, The Moorings), the Paul Smith's Hotel grounds, the Lake Clear Junction
# station, and Tupper Lake's Oval Wood Dish factory, mill ruins and Sunmount hospital. Read from Wikipedia, the National
# Register records and forms, the Historic Saranac Lake and Tupper Lake local wikis, the Adirondack Daily Enterprise,
# the Adirondack Explorer, the Historical Marker Database and the camps' own pages.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HSL(p, t): return ['Historic Saranac Lake wiki: ' + t, 'https://localwiki.org/hsl/' + p]
def TL(p, t): return ['Tupper Lake local history wiki: ' + t, 'https://localwiki.org/tupperlake/' + p]

BATCH={'key':'stregis_vxwa','label':'Saranac, St. Regis and Tupper lakes, New York','added':'2026-12-17 20:01'}

PLACES=[
N('white-pine-camp-paul-smiths','White Pine Camp (Coolidge\'s Summer White House)','Paul Smiths','adk','inst','standing',44.45807,-74.22938,'area','open','drive','','1907–1916',
  'A Great Camp on Osgood Pond built for the New York businessman Archibald White from 1907, designed by the architect William Massarene, later refurbished by Addison Mizner, and built by the local contractor Ben Muncil; the Great Room dates from 1907–08, the bowling alley from 1911 and the gate house from about 1916. President Calvin Coolidge made it his Summer White House from July 7 to September 18, 1926, guarded by 53 Marines, when it belonged to the Kansas City Star publisher Irwin Kirkwood. Julius Rosenwald\'s daughters owned it from 1930 and gave it to Paul Smith\'s College in 1948; the college used it for student housing and sold it in 1983, and the present owners bought it in 2003 and run it for guided tours and as rental cottages. The local wiki\'s own introduction gives another account, that the camp was begun in the early 1920s on land leased from Paul Smith from 1907.',
  look='About twenty buildings on 35 acres: the owner\'s cottage the Coolidges used, the Great Room, sleeping cabins, two boathouses, a tennis house, a bowling alley the camp says the President used, and a Japanese tea house on a small island reached by a 300-foot wooden bridge. The local wiki describes asymmetrical frame buildings with steep roofs, angled corners and wavy-edged "Adirondack" siding, and stone fireplaces no two alike. A fire in June 2020 destroyed the service buildings; the main buildings were not harmed.',
  hook='The Great Camp where Coolidge ran the country for ten weeks in 1926.',
  accn='Privately owned and run as a rental camp and museum. Guided public tours start at the camp gate at the end of White Pine Road, off Route 86 in Paul Smiths; the Adirondack Daily Enterprise gave the 2024 tours as Wednesdays and Saturdays at 11:30 a.m. through late September, about 1 hour 45 minutes, cash only, no pets. The camp\'s own home page gives no tour times; it lists a phone number for questions.',
  links=[W('White Pine Camp'),HSL('White_Pine_Camp','White Pine Camp'),['White Pine Camp','https://www.whitepinecamp.com/'],['Adirondack Daily Enterprise: White Pine Camp tours offered','https://www.adirondackdailyenterprise.com/news/local-news/2024/06/white-pine-camp-tours-offered']],
  conf='mixed', th=None, thn=None, brick='?', hours='Summer guided tours, Wednesdays and Saturdays at 11:30 a.m. through late September (2024 season, from the local newspaper)',
  arch='William Massarene; Addison Mizner', builder='Benjamin A. Muncil', archw='Wikipedia: "designed by architects William Massarene and Addison Mizner and built by Ben Muncil"; Historic Saranac Lake wiki: Massarene worked on it in 1907 and 1908, Mizner later refurbished it and designed the tennis tea house'),

N('northbrook-lodge-paul-smiths','Northbrook Lodge','Paul Smiths','adk','inst','standing',44.44639,-74.22639,'area','view','drive','','c. 1919–1922',
  'Wilfred L. McDougald of Montreal, a Canadian senator (as the Register form calls him), bought ten acres on a peninsula in Osgood Pond in April 1919 and had the local builder Ben Muncil design and build a summer camp there, said years later to have cost $500,000. William P. Schwartau bought it and ran it as the Northbrook Lodge resort for more than forty years; it was a resort until 2009 and is now a private camp, listed on the National Register in 2014.',
  look='More than a dozen one-story shingled bungalows on uncoursed stone foundations, brown shingles with green trim and green roofs, each gable finished with a curved, flared vergeboard that the Register form calls the camp\'s own detail. A rubble-stone bridge 150 to 180 feet long with an arched culvert carries the entry road, with square stone lamp posts; the boathouse lounge has a massive stone fireplace with a double oven built into it, and walks of triangles of Redford stone cross the lawn. A small cobblestone house held the electric service. Interior not seen.',
  hook='A Canadian senator\'s 1920s camp by the builder of Coolidge\'s Summer White House.',
  accn='Private camp at 58 Northbrook Road, Paul Smiths, reached by its own road through a gate; not open to the public. The Register form says nearly all of the original buildings stand and are kept up.',
  links=[W('Northbrook Lodge'),NR('14000127','Northbrook Lodge'),['National Register nomination (2014)','https://npgallery.nps.gov/GetAsset/3a9ff12e-372a-4bc6-a2fc-4e5a6e604e6d']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Benjamin A. Muncil', builder='Benjamin A. Muncil', archw='National Register form (2014): "Architect/Builder Muncil, Ben; architect and builder"; "designed and built for Canadian Senator Wilfred L. McDougald by the renowned Adirondack builder Benjamin Muncil"'),

N('camp-wild-air-upper-st-regis-lake','Camp Wild Air (Whitelaw Reid\'s Great Camp)','Paul Smiths','adk','inst','standing',44.40861,-74.275,'area','boat','boat','','1882; 1917',
  'Begun in 1882, Camp Wild Air was the first permanent camp on Upper St. Regis Lake, built by the newspaper publisher Whitelaw Reid (Wikipedia: of the New York Herald Tribune) on a 29-acre peninsula reached only by water. Reid\'s niece Ella Spencer Reid designed the first camp and named it; the land was leased at first and bought in 1890. After a fire (1916 by a photo caption on the local wiki) the main lodge, called the Living Room, was built in 1917 to designs by McKim, Mead & White. The camp still belongs to descendants of the first owners.',
  look='Twelve buildings, ten of them older than 1931, joined by stone walkways. The Living Room is of unpeeled cedar logs, with sitting and billiard rooms over the lake, and is the only known rustic design by McKim, Mead & White. At the water\'s edge stands the "Bishop\'s Palace", a small log octagon with a massive fireplace and chimney, one of three such buildings by William Rutherford Mead. There are also an eight-bedroom guest cottage, two boathouses and a recreation hall. Interior not seen.',
  hook='The only rustic log lodge McKim, Mead & White ever designed.',
  accn='Private family camp on a peninsula in Upper St. Regis Lake, reached only by water; no public access and no landing. Interior not open.',
  links=[W('Camp Wild Air'),NR('86002930','Camp Wild Air'),HSL('Camp_Wild_Air','Camp Wild Air')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='Ella Spencer Reid; McKim, Mead & White; William Rutherford Mead', archw='Wikipedia: originally designed by Ella Spencer Reid; the Living Room "was designed by McKim, Mead and White"; the Bishop\'s Palace and two similar buildings "all designed by William Rutherford Mead"; National Register record: Mead, William Rutherford, et al.'),

N('moss-ledge-upper-saranac-lake','Moss Ledge','Saranac Inn','adk','inst','standing',44.2836,-74.3342,'area','boat','boat','','1898',
  'A Great Camp designed in 1898 by William L. Coulter for Isabel Ballantine, granddaughter of the Newark brewer, one of Coulter\'s first commissions after he came to Saranac Lake to cure his tuberculosis. An 1899 newspaper item said she had bought the Jesse Warren camp on the lake the year before and spent about $7,500 on it, so how much is Coulter\'s and how much older is not settled. The Girl Scouts used it, Syracuse University was given it in 1948, and it has been in private hands since 1971.',
  look='A main lodge, guest house, dining hall, boathouse and, apart from the rest on a promontory, a tea house. The buildings are of unpeeled logs cut on the property: some are notched-corner log cabins, others are shingles over plank walls. The camp is named for a moss-covered rocky ledge on the shore, still a landmark of Gilpin Bay. Interior not seen.',
  hook='Coulter\'s first Great Camp, of logs cut on the spot.',
  accn='Private camp on Gilpin Bay, Upper Saranac Lake; no public access. Seen only from the water.',
  links=[W('Moss Ledge'),NR('86002942','Moss Ledge'),HSL('Moss_Ledge','Moss Ledge')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='William L. Coulter', archw='National Register record: architect Coulter, William L.; Wikipedia: "designed by William L. Coulter in 1898 for Isabel Ballantine"'),

N('prospect-point-camp-upper-saranac-lake','Prospect Point Camp (Saranac Village)','Saranac Inn','adk','inst','standing',44.2786,-74.345,'area','boat','boat','','1902–1905',
  'A Great Camp designed by William L. Coulter for the New York copper magnate and financier Adolph Lewisohn (the Register gives 1902 and 1905; Wikipedia 1903). Unlike most camps hidden in the woods it stands high over the shore, reached by broad flights of steps from the water, and had its own gasoline generator and telephones throughout. Sold in the 1940s, it was briefly a lodge, Sekon in the Pines, then from 1951 a summer camp for Jewish girls; since 1969 it has belonged to Young Life, which runs it as Saranac Village.',
  look='Chalets modelled on hunting lodges. The main lodge is a three-story chalet with a half-timbered look in which birch bark fills the panels where brick or stucco would usually go; birch bark also lines the ceilings between the beams, and the inside walls are of local spruce and southern pine stained green or tan. Its boathouse was the largest on the lake. Interior not checked.',
  hook='A copper king\'s chalet with birch bark where the plaster should be.',
  accn='A private youth camp run by Young Life on the north part of Upper Saranac Lake, east of Route 30; not open to visitors. Seen from the water.',
  links=[W('Prospect Point Camp'),NR('86002947','Prospect Point Camp')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='William L. Coulter', archw='National Register record: architect Coulter, William L.; Wikipedia: "William L. Coulter\'s design is a significant example of the Adirondack Rustic style"'),

N('lady-tree-lodge-saranac-inn','Lady Tree Lodge (Belo Cottage)','Saranac Inn','adk','inst','standing',44.34559,-74.31619,'site','view','drive','','1896',
  'Built in 1896 as a cottage of the Saranac Inn, one of the great hotels of Upper Saranac Lake, and one of the oldest buildings left on the lake. It was the summer home of the Dallas newspaperman Colonel Alfred H. Belo and, in 1908 and 1909, of Governor Charles Evans Hughes. In the 1930s it was sold to Frederick E. Altemus, a son-in-law of the inn\'s owner, and has been on its own since. The inn closed in 1962 and its remains burned on June 17, 1978; sparks burned one cottage, but Lady Tree Lodge survived.',
  look='An Adirondack rustic cottage with a monumental gable screen of bark-on logs and double porches facing the lake, taken, says the Register form, from Durant\'s 1877 chalet at Camp Pine Knot. Split logs with tight mitred corners cover the first floor to look like log walls; shingles cover the second. It is painted black with red trim, with windows whose upper sashes are patterned in diamonds, squares and triangles. Inside it is paneled in narrow spruce beadboard. A boathouse, two sheds and a pump house stand behind and below.',
  hook='A Saranac Inn cottage painted black and red, where Governor Hughes summered.',
  accn='Private house at 21 Loon Over Lane, among the cottages on the old Saranac Inn grounds; not open. The Register form names no architect, and says the details recall William L. Coulter though no attribution can be proved.',
  links=[W('Lady Tree Lodge'),NR('100002188','Lady Tree Lodge'),['National Register nomination','https://npgallery.nps.gov/GetAsset/8cfa7ca0-8493-4baf-bb0e-d483a93f8425'],W('Saranac Inn')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('the-moorings-big-wolf-lake','The Moorings (Wintergreen)','Tupper Lake','adk','inst','standing',44.28235,-74.46712,'area','view','drive','','1918; 1965',
  'A lake camp on the east shore of Big Wolf Lake, three miles north of Tupper Lake village. Arthur Rice bought the land in November 1917 and the New York architect Frederick P. Kelley designed the Lake House, Beach House and Carriage House, dated by the Register form to 1918. The Moore family and their relations owned it from about 1920 to 2002 apart from 1928 to 1945; Wintergreen, a second house, was designed in 1965 by the Saranac Lake architect William G. Distin.',
  look='The Lake House is board-and-batten on log posts, with unfinished log porch posts, green-and-white painted lattice and stone fireplaces; its old icehouse is now a bedroom. The Beach House is a boathouse with guest rooms; the Carriage House at the entrance holds the garage and a staff flat. Wintergreen has cedar shingles, a stone terrace and chimney and brick kitchen walls. Interior not seen.',
  hook='A 1918 board-and-batten camp on Big Wolf Lake.',
  accn='A private family camp at 365 Big Wolf Road East, Tupper Lake; not open to the public. The Register form does not say whether it can be seen from the road or the lake.',
  links=[NR('100012186','The Moorings'),['National Register nomination (New York State Historic Preservation Office)','https://parks.ny.gov/documents/shpo/national-register/TheMooringsTupperLakeFranklinCounty.pdf']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Frederick P. Kelley; William G. Distin', archw='National Register nomination: the Lake House, Beach House and Carriage House "designed by New York architect Frederick P. Kelley for Arthur Rice"; Wintergreen (1965) designed by William G. Distin'),

N('oval-wood-dish-factory-tupper-lake','Oval Wood Dish Factory','Tupper Lake','adk','industry','standing',44.2347,-74.4654,'area','view','walk','','1915–2008',
  'The Oval Wood Dish Company, founded in Delta, Ohio, in 1883, moved its plant to Tupper Lake from Michigan about 1917 (the state\'s trail marker gives 1915, when it bought the A. Sherman Lumber Co.). It made oval wooden dishes, clothespins, bowling pins, tongue depressors, popsicle sticks and hardwood flooring, owned more than 100,000 acres of forest, and built the village\'s first ski hill. The company closed in 1964, and later owners made plastic goods here until 2008. The factory and its smokestack were listed on the National Register in 2021, and a Syracuse developer bought the eight-building complex that year to turn it into apartments.',
  look='An eight-building factory of about 100,000 square feet on Demars Boulevard, with its smokestack, a village landmark, which the developer said would be kept. In 2021 the buildings stood mostly empty, with broken windows and leaking roofs; a later, undated Adirondack Explorer article reported a $3 million state award to start the delayed conversion. Interior not open.',
  hook='Where Tupper Lake made the world\'s popsicle sticks.',
  accn='Private property on Demars Boulevard, closed; look from the street. A redevelopment into housing was planned; check its state before going.',
  links=[TL('Oval_Wood_Dish_Corporation_Factory','Oval Wood Dish Corporation Factory'),['Adirondack Daily Enterprise: Big plans in works for OWD factory (2020)','https://www.adirondackdailyenterprise.com/news/local-news/2020/09/big-plans-in-works-for-owd-factory'],['Adirondack Daily Enterprise: A walk in the factory (2021)','https://www.adirondackdailyenterprise.com/news/local-news/2021/04/a-walk-in-the-factory'],['Center for Land Use Interpretation: Oval Wood Dish Company plant','https://clui.org/projects/adirondack/explore-adirondack_park/oval-wood-dish-company-plant'],['Adirondack Explorer: Oval Wood Dish redevelopment receives $3M funding boost','https://www.adirondackexplorer.org/?p=313213']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('tupper-lake-mill-ruins','Raquette Pond mill ruins and stack (Relics of the Industrial Past)','Tupper Lake','adk','industry','ruins',44.23657,-74.46538,'site','view','walk','','1889–1994',
  'The shore of Raquette Pond was Tupper Lake\'s mill ground: Howard H. Hobson built the first sawmill here in 1889, and the A. Sherman Lumber Co. ran the Sisson Mill until 1915. Part of the ground was a chemical works of the Brooklyn Cooperage Company and then the Tupper Lake Chemical Co. until 1919; the stack still standing belonged to the Draper Division of Rockwell International, which made maple bobbin blanks for textile looms. Up the shore, John Hurd\'s Big Mill (1890–1926), once holder of a world one-day sawing record, was torn down in 1930; its site is the Municipal Park, with a small monument.',
  look='Industrial ruins on both sides of the Crossroads of the Adirondacks Trail, with the old stack beyond: the state\'s trail marker "Relics of the Industrial Past" stands among them and its photographs show ruins south of the trail and the former chemical site north of it. What is left was not described in more detail in the sources read.',
  hook='The ruins of the lumber town that once rivalled Glens Falls.',
  accn='Seen from the Crossroads of the Adirondacks Trail, a walking trail in the village with New York State Department of State markers; the marker is about half a mile south of Cedar Street. Who owns the trail and the ruined ground beside it was not found, so keep to the trail and look from there.',
  links=[['Historical Marker Database: Relics of the Industrial Past','https://www.hmdb.org/m.asp?m=251989'],TL('Santa_Clara_Lumber_Company_Mill','Santa Clara Lumber Company Mill (the Big Mill)')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('sunmount-veterans-hospital-tupper-lake','Sunmount Veterans Hospital (Sunmount DDSO)','Tupper Lake','adk','inst','standing',44.23006,-74.44057,'area','view','drive','','1924',
  'In July 1922 the Veterans\' Bureau chose Tupper Lake for a 500-bed, $1,500,000 hospital for tubercular veterans of the First World War, on the Hosley farm, which the town bought for $20,000 and passed to the government for a dollar. Sunmount opened in 1924, to the dismay of Saranac Lake, whose cure cottages had housed many of the veterans and lost their contracts. It closed as a tuberculosis hospital in 1965 and became a center for people with developmental disabilities, Sunmount DDSO, which it still is.',
  look='A cottage-plan hospital campus in a Classical Revival style (Asylum Projects); the buildings were not described further in the sources read. Seen from Franklin Avenue.',
  hook='The veterans\' TB hospital Saranac Lake lobbied to stop.',
  accn='A working institution on Franklin Avenue, Tupper Lake; the grounds are not a place to wander. Look from the public road.',
  links=[HSL('Sunmount_Veterans_Hospital','Sunmount Veterans Hospital'),TL('Sunmount','Sunmount'),['Asylum Projects: Sunmount Developmental Center','https://asylumprojects.org/index.php/Sunmount_Developmental_Center']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('lake-clear-junction-station','Lake Clear Junction station','Lake Clear','adk','rail','standing',44.36989,-74.23021,'area','view','drive','','1909 or 1911',
  'Lake Clear Junction, first called Saranac Junction, is where the line to Saranac Lake and Lake Placid left the Adirondack line of William Seward Webb\'s railroad (1891–92), which the New York Central soon bought; Paul Smith ran an electric railway about six miles from here to his hotel. The Register district\'s page dates the passenger station to 1909, while a local historian says a new depot was built in 1911. Passenger trains north to Malone ended in 1957 and the station closed in 1965. The Junction House beside it, now Charlie\'s Inn, has stood since the railroad was built.',
  look='A shingled frame station with wide overhanging eaves, which the local wiki says still stands; its canopy, put up in 1909, was taken down in 1937. Charlie\'s Inn, the old Junction House hotel, is a working restaurant nearby. Present use of the station not checked.',
  hook='The junction where Paul Smith\'s guests changed to his electric line.',
  accn='At the crossing of Routes 30 and 186 east of Lake Clear. The station\'s owner and use were not found; look from the road. Charlie\'s Inn is a private restaurant.',
  links=[HSL('Lake_Clear_Junction','Lake Clear Junction'),HSL('Adirondack_Railroad_Historic_District','Adirondack Railroad Historic District')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('paul-smiths-hotel-site','Paul Smith\'s Hotel site and cottages (Paul Smith\'s College)','Paul Smiths','adk','hotel','traces',44.43444,-74.25194,'area','view','walk','','1859–1930',
  'Apollos "Paul" Smith opened the St. Regis House on Lower St. Regis Lake in 1859 (a 1930 article gives 1856). It grew from seventeen rooms to 255, with a casino, a bowling alley, its own sawmill, shops and store, a boathouse for sixty guides and a wire to the New York Stock Exchange, and drew Presidents Cleveland, Theodore Roosevelt and Coolidge. The main hotel burned on September 5, 1930, and the estate of Smith\'s son Phelps founded Paul Smith\'s College on the grounds. The hotel store, saved in 1930 and listed on the Register in 1980, was torn down in 1982.',
  look='The college campus on the lakeshore. Five hotel cottages survive, the local wiki says: Glover Cottage (about 1890), the Summer Executive Mansion for President Coolidge in 1926 and since the 1940s the college president\'s house; Baker Cottage (1893); Harriman Cottage (about 1894); Lambert and McNaughton cottages. Nothing of the main hotel stands.',
  hook='The hotel with a stock ticker in the wilderness, now a college.',
  accn='Paul Smith\'s College, on Routes 30 and 86 at Paul Smiths. The cottages are college buildings in use; see them from the campus roads and do not go in.',
  links=[W('Paul Smith\'s Hotel'),HSL('Paul_Smith\'s_Hotel','Paul Smith\'s Hotel'),HSL('Paul_Smith\'s_Cottages','Paul Smith\'s Cottages')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'white-pine-camp-paul-smiths':"The Wikipedia point fell in trees 50 m from the camp; moved onto the long building beside the clearing on the aerial, with the boathouse on the shore to the east and the long bridge across the lagoon to the southwest. Area, because the camp's buildings are spread along the shore.",
 'northbrook-lodge-paul-smiths':'The Wikipedia point, on the camp road among trees with small buildings close by and Osgood Pond to the north; the camp buildings are not told apart on the aerial, hence area.',
 'camp-wild-air-upper-st-regis-lake':'The Wikipedia point, at the base of a wooded peninsula on Upper St. Regis Lake; a wider view shows the peninsula with buildings under the trees, not picked out one by one, hence area.',
 'moss-ledge-upper-saranac-lake':'The Register list point, in woods about 150 m above the shore; a wider view shows buildings along the shore to the southwest, but which are Moss Ledge was not settled, hence area.',
 'prospect-point-camp-upper-saranac-lake':'The Register list point, on the camp road with buildings along it and the camp sports fields and beach by the lake to the southeast; area for a large camp.',
 'lady-tree-lodge-saranac-inn':'The ArcGIS geocoder point for 21 Loon Over Lane (a point on the address); the aerial shows a house on the lakeshore with a dock to the east.',
 'the-moorings-big-wolf-lake':'The ArcGIS geocoder point for 365 Big Wolf Road East, on the east shore of Big Wolf Lake; the aerial shows only trees along the shore there, hence area.',
 'oval-wood-dish-factory-tupper-lake':'The Register list point, on the long dark-roofed factory complex beside Demars Boulevard on the aerial; area for an eight-building plant.',
 'tupper-lake-mill-ruins':'The Historical Marker Database position of the Relics of the Industrial Past marker; the aerial shows the trail curving through broken ground with heaps of debris beside it, and the LiDAR shows pits and banks north of the trail.',
 'sunmount-veterans-hospital-tupper-lake':"OpenStreetMap's Sunmount Developmental Disability Services Office point, in an open field among the campus roads; the aerial shows scattered buildings around, hence area.",
 'lake-clear-junction-station':"OpenStreetMap's Charlie's Inn, the white building on the aerial; the station was not picked out (a long building beside the old rail line about 70 m to the south is the nearest candidate), hence area.",
 'paul-smiths-hotel-site':'The Wikipedia point for the hotel, on the campus lawn between college buildings by Lower St. Regis Lake; the surviving cottages were not picked out, hence area.',
}
