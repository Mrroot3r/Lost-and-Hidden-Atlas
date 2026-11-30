# Montana: ten places in Lewis and Clark County, read from the National Register nomination forms (where they could be read),
# Wikipedia, Historic Montana and the pages of those who run the places.
from data_b import N
from data_ma import W

def NRHP(n, label): return [label + ' (National Register record)', 'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]

BATCH={'key':'mt_rkvz','label':'Montana: Marysville church, Gilman bank, Wolf Creek hotel, Wassweiler springs, Lincoln Lodge, bridges, brickworks and Stearns Hall','added':'2026-11-30 18:30'}

PLACES=[
N('methodist-church-marysville','Methodist-Episcopal Church of Marysville','Marysville','mt','worship','standing',46.75139,-112.29944,'site','view','drive','','1886–1939',
  'A plain wooden church from the years when Marysville was a silver and gold camp of more than 3,000 people around the Drumlummon mine. The Register form dates it 1886 or 1887 and says it follows a standard design repeated across Montana mining camps and homestead towns. It stood unused for many years, was bought and restored by a Helena couple in 1967, and has been called one of the most often photographed and painted buildings in the state.',
  'A one-storey clapboard church with a steep gable roof, a square belfry with a spire over the entrance porch, and a dry-laid sandstone foundation. The 1984 form says the original bell (cast in Baltimore in 1888) had been taken from the tower and the windows shuttered against vandals. Interior not checked.',
  'The most-painted ghost-town church in Montana.',
  'Private property in the town of Marysville (owner in 1984 was a private couple from Helena; present owner not checked). Look from 3rd Street; do not go inside. Park on the street.',
  [NRHP('84002489','Methodist-Episcopal Church of Marysville'),W('Methodist-Episcopal Church of Marysville'),['National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/096e8b7f-e810-4437-bfe0-0a53210a1488']],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('gilman-state-bank','Gilman State Bank','Gilman','mt','civic','standing',47.50972,-112.35944,'area','view','drive','','1912–1923',
  'The only building left standing from the railroad town of Gilman, named for a Great Northern employee when the line bypassed Augusta. The Augusta State Bank became the Gilman State Bank in 1912 and built here in polychrome brick so that it looked like a bank. It closed on November 28, 1923, one of 214 Montana banks to fail in the early 1920s, and when the railroad reached Augusta that year the townspeople moved their buildings there. The depot went in 1925 and the post office closed in 1942.',
  'A one-storey, 30 by 60 foot building of pressed buff brick with red brick corbelling and pilasters in Prairie School style, a pressed-metal cornice and a cast concrete sign reading "The Gilman State Bank". The 1983 form says all the original hardwood window frames remained. It stands on Main and Center Streets among the foundations of the lost town. The form lists its use then as an artist\'s studio (Gilman Studios); a Wikimedia Commons caption of recent years says it has been completely refurbished and may be a residence; its use now was not checked.',
  'A bank left alone in a vanished prairie town.',
  'Private property (the owner in 1983 was a person in Augusta; present owner not checked). The pin marks the old townsite area; a photograph on Wikimedia Commons puts the bank about 480 m from it. Look from the street; nothing in the sources says the public may go in.',
  [NRHP('83003993','Gilman State Bank'),W('Gilman, Montana'),['National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/3a711e74-86fc-4a50-8ac3-a69981a090ca']],
  conf='', th=None, thn=None, brick='some', bcol='mixed', hours=''),

N('wassweiler-hotel-helena','Wassweiler Hotel and Bath Houses','Helena','mt','hotel','standing',46.59732,-112.10597,'exact','open','drive','','1883–',
  'Ferdinand Wassweiler, a German immigrant, settled by the hot springs west of Helena and built this second hotel in 1883 on the land he kept after selling part of it to Colonel Charles Broadwater. Broadwater\'s grand hotel and natatorium opened nearby in 1889 and have since vanished; this small inn and its stone bathhouse remain. The Register nomination says the older part of the brick house may have been made with straw-fired local brick.',
  'A one-storey red brick house with a steep gable roof on a fieldstone foundation, later additions in harder brick, and a separate field-stone bathhouse. The building now holds a restaurant, the Wassweiler Dinner House and Mercantile.',
  'An 1883 hot-springs inn that outlived the grand hotel next door.',
  'A business on US Highway 12 west of Helena, 4528 West Highway 12; phone 406-422-1442. Its own page gave no days or hours when read, so hours are not checked; call first. Parking at the building.',
  [NRHP('78001688','Wassweiler Hotel and Bath Houses'),['Wassweiler Dinner House & Mercantile (Visit Montana)','https://visitmt.com/listing/wassweiler-dinner-house-mercantile'],['National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/99d142b9-549e-40e8-9048-ff3e616a307c']],
  conf='', th=None, thn=None, brick='yes', bcol='red', hours='?'),

N('wolf-creek-hotel','Wolf Creek Hotel','Wolf Creek','mt','hotel','standing',47.00624,-112.07005,'exact','view','drive','','1887–1946',
  'A stage and railroad hotel begun in 1887, the year the Montana Central Railroad reached Wolf Creek. James Carter built a one-storey log hotel here; Charles Forman, an English butcher, bought it around 1890 and built a two-and-a-half-storey frame hotel against the old log house. The Register form calls it an exceptionally well preserved railroad-era hotel of the 1890s. Property searches report that it is no longer a working hotel.',
  'A clapboard hotel with a high hipped roof and full-width porch, joined to a small hewn-log house under drop siding that is the remnant of the first hotel. The log house kept its original room plan and wide pine floor boards in 1997. Interior not checked now.',
  'A log hotel remnant inside an 1890s railroad hotel.',
  'Beside the Interstate 15 exit at Main and Bissonnette Streets, Wolf Creek. A web search found it listed for sale as a private property (not confirmed); look from the street and do not go in.',
  [NRHP('97001381','Wolf Creek Hotel'),['National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/d93217a6-2001-4c5e-b614-94b90ea24910']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('lincoln-lodge','Lincoln Lodge','Lincoln','mt','hotel','standing',46.95628,-112.68154,'exact','view','drive','','1929–',
  'A 22-room summer camp of 1929 built by Leonard Lambkin, a local businessman who promoted tourism in Lincoln. The Register listing calls it an excellent example of rustic design influenced by the Adirondack style, using native materials to suit the Helena National Forest setting. About 1960 a ranch-style addition was put on for a motel office and the owner\'s home.',
  'A two-storey log building with a gable roof on a concrete foundation, with the one-storey addition at one end. Whether it takes guests now was not checked.',
  'A 1929 Adirondack-style log lodge in the mountains.',
  'On Stemple Pass Road in Lincoln. Present ownership and use not checked; look from the road unless it is open to guests.',
  [NRHP('86002931','Lincoln Lodge'),W('Lincoln Lodge')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('dearborn-river-high-bridge','Dearborn River High Bridge','Augusta','mt','landmark','standing',47.2812,-112.39121,'exact','public','drive','','1897–',
  'A pin-connected Pratt half-deck truss bridge built 1896 to 1897 for $9,997, where the Dearborn River crossing had long been used by the Blackfeet and was known as Ponderay Crossing. Wikipedia calls it the last standing bridge of its kind in the United States. The Montana Department of Transportation rehabilitated it in 2003.',
  'Four spans with a wooden plank deck, the roadway carried in the middle of the trusses rather than on top or bottom. It is still a road bridge on Lake Bean Road (Montana Secondary 435), about 15 miles southwest of Augusta.',
  'The last pin-connected Pratt half-deck truss bridge in the country.',
  'On a public road over the Dearborn River; Wikipedia says the Montana Department of Transportation rehabilitated it in 2003, which is how it is known to be a state-kept road; Wikipedia says its design suits light loads, so expect a narrow, slow crossing. Pull off carefully; no facilities.',
  [NRHP('03001298','Dearborn River High Bridge'),W('Dearborn River High Bridge')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('missouri-river-bridge-wolf-creek','Missouri River Bridge (Wolf Creek)','Wolf Creek','mt','landmark','standing',47.01902,-112.01198,'exact','public','drive','','1933–',
  'A three-span riveted Warren through truss, 476 feet long, built in 1933 for old US Highway 91 near the mouth of Prickly Pear Canyon. The Register form says it was the first continuous-span through truss designed and built by the Montana Highway Department and the model for seven more, and a New Deal project whose labour rules the state and contractor were unready for. It carried the highway until Interstate 15 bypassed it.',
  'A steel truss on concrete piers with two concrete approach spans, 21 feet wide, still intact. It lies on the Recreation Road about two miles northeast of Wolf Creek.',
  'Montana\'s first continuous-span truss, a Depression-era road project.',
  'On the Recreation Road, the old US 91, which the Montana Highway Department built the bridge for (present maintainer not checked); look and photograph from the road ends or the bridge. Roadside parking only; mind traffic.',
  [NRHP('09001181','Missouri River Bridge')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', builder='William A. Roscoe Company', archw='National Register nomination form: Montana Highway Department designed it; William A. Roscoe Company built it'),

N('western-clay-archie-bray-helena','Western Clay Manufacturing Company brickyard (Archie Bray Foundation)','Helena','mt','industry','standing',46.61417,-112.08194,'site','open','drive','','',
  'A brickyard whose beehive kilns, cook house and barn survive on the grounds of the Archie Bray Foundation, a ceramic arts residency. Archie Bray, a brickmaker, founded it here in 1951; the first artists, Rudy Autio and Peter Voulkos, worked in the brick factory by day. Western Clay closed in 1960 and the foundation bought the abandoned buildings and kilns in 1984. The Register lists the old brickyard as the Western Clay Manufacturing Company.',
  'Beehive kilns (one under a shed), an older kiln, the cook house, a barn and the Bray house, listed in the Register photographs of 1984, among working studios. The gallery is open to visitors and photographs are allowed in daylight, but not in any building marked "keep out". Which buildings and kilns survive in their 1984 form was not checked.',
  'Beehive brick kilns turned into an art colony.',
  'Run by the Archie Bray Foundation, about 3 miles from downtown Helena. Hours from archiebray.org/visit, read November 2026. Free access; do not enter buildings marked "keep out".',
  [NRHP('85001052','Western Clay Manufacturing Company'),W('Archie Bray Foundation for the Ceramic Arts'),['Visit the Bray (Archie Bray Foundation)','https://www.archiebray.org/visit']],
  conf='mixed', th=None, thn=None, brick='?', hours='Gallery Tuesday to Friday 11 a.m. to 5 p.m., Saturday 12 to 4 p.m.'),

N('stearns-hall','Stearns Hall','Wolf Creek','mt','civic','standing',47.2075,-112.27583,'area','view','drive','','1911–',
  'The last standing building of the small homestead town of Stearns, which grew up about 1890 between Wolf Creek and Augusta. Local members of the Modern Woodmen of America built the hall in 1911, and for the ten years the town lasted (1911 to 1921) it was the centre of dances and social life. The Register form calls it the last reminder of the nation\'s final homestead boom.',
  'A one-and-a-half-storey balloon-framed hall with a gambrel roof, narrow lap siding, cut wood shingles and a native stone and concrete foundation. When the form was written the windows were boarded and the porch replaced by a cement pad. Its present condition and ownership were not checked.',
  'A homestead-boom dance hall, the only thing left of its town.',
  'Ownership not checked; assume private and look from the road. The pin marks the area given by the Register point (about 2 miles north of the junction of Montana 200 and 434), not the hall itself.',
  [NRHP('95000382','Stearns Hall')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('montana-governors-old-mansion-helena','Former Montana Executive Mansion','Helena','mt','landmark','standing',46.58783,-112.03514,'exact','view','drive','','1888–1959',
  'A three-storey Queen Anne house built in 1888 for William Chessman and bought by the state in 1913 as the governor\'s residence. Nine governors and their families lived in it until 1959. Wikipedia credits the St. Paul firm of Hodgson, Stem and Welter and puts the cost at about $85,000.',
  'Pressed brick with terracotta and stone, 20 rooms and seven fireplaces, with a two-storey brick carriage house still standing. Interior and current use not checked.',
  'The house nine Montana governors lived in.',
  'Public street in Helena; look from the sidewalk unless a source says it is open. Look from the sidewalk.',
  [NRHP('70000357','Former Montana Executive Mansion'),W('Montana Governor\'s Residence')],
  conf='mixed', th=None, thn=None, brick='?', arch='Hodgson, Stem and Welter', archw='Wikipedia: designed by the St. Paul firm of Hodgson, Stem, & Welter'),
]

PIN_NOTES={
 'methodist-church-marysville':'Wikipedia\'s position for the church, on 3rd Street.',
 'gilman-state-bank':'The Register position as Wikipedia gives it. The bank could not be picked out on the aerial, so the pin marks the area of the old town.',
 'wassweiler-hotel-helena':'The National Register point, on US 12 at the restaurant.',
 'wolf-creek-hotel':'The National Register point, at Main and Bissonnette Streets.',
 'lincoln-lodge':'The National Register point, on Stemple Pass Road.',
 'dearborn-river-high-bridge':'The National Register point on the bridge.',
 'missouri-river-bridge-wolf-creek':'The National Register point on the bridge.',
 'western-clay-archie-bray-helena':'The Register and Wikipedia points for the brickyard grounds.',
 'stearns-hall':'The Register position as Wikipedia gives it, beside the road; the hall could not be picked out on the aerial, so the pin marks the area.',
 'montana-governors-old-mansion-helena':'The position Wikipedia gives, which sits on an old house in the downtown grid; the Register point was on a hillside half a mile away and was not used.',
}
