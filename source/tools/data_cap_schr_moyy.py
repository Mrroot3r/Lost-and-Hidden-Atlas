# Schenectady and Rensselaer counties, New York: a gap pass on the Capital District. In Duanesburg, the two octagon houses
# and the own house of the master carpenter Alexander Delos "Boss" Jones, the Federal mansion Catharine Duane built about
# 1812, and the Ferguson farm on US 20; in Rensselaer County, the Sharpe homestead of about 1740 with its family burying
# ground at Defreestville, three farms in Schodack and East Greenbush (Blink Bonnie, Elmbrook, the Craver farmstead on
# its Van Rensselaer manor lease of 1790) and the brick Breese-Reynolds house in Hoosick. All are private homes seen from
# the road. Read from the National Register records (NPGallery), the Duanesburg Multiple Resource Area nomination and the
# Boss Jones Thematic Resources nomination (NPGallery texts), and Wikipedia. Octagon pins found by their roofs on New
# York's leaf-off aerial.
from data_b import N
from data_ma import W

def NR(ref, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
MRA = ['Duanesburg Multiple Resource Area nomination (National Register, 1984)', 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000548_text']
BJTR = ['Boss Jones Thematic Resources nomination (National Register, 1984)', 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000549_text']

BATCH={'key':'cap_schr_moyy','label':'Schenectady and Rensselaer counties, New York','added':'2026-12-13 23:45'}

PLACES=[
N('jenkins-octagon-house-duanesburg','Jenkins Octagon House','Duanesburg','sch','landmark','standing',42.75671,-74.18258,'site','view','drive','','about 1855',
  'An eight-sided farmhouse built in the 1850s by Duanesburg\'s master carpenter Alexander Delos "Boss" Jones for Nathaniel Jenkins, whom the National Register\'s Boss Jones study calls a prominent member of the Society of Friends. With the Shute house up the road it is one of the only two octagon houses in Schenectady County, the form Orson Fowler made popular in the middle of the 1800s. Its walls are not framed with posts and beams but built up of planks stacked flat one on another, a method the Register study knows from only three houses, all by Jones.',
  look='A two-storey clapboarded octagon with Greek Revival trim: a full entablature runs round all eight sides under a low polygonal roof with a central chimney, and a one-storey hip-roofed porch (Wikipedia). From above the eight-sided roof shows plainly beside NY 395, with a wing on its north-west side. The Register listing also counts two barns, a shed and a gazebo. Interior not checked.',
  hook='One of two octagon houses in the county, its walls made of stacked planks.',
  accn='A private home on the west side of NY 395 north of Delanson. See it from the road only; there is no public parking, so do not stop on the highway shoulder.',
  links=[W('Jenkins Octagon House'), NR('84003227','Jenkins Octagon House'), BJTR, MRA, W('Alexander Delos "Boss" Jones')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Alexander Delos "Boss" Jones', archw='National Register record 84003227 names Jones, Alexander Delos (Boss); the Boss Jones Thematic Resources nomination says it was built for Nathaniel Jenkins'),

N('shute-octagon-house-duanesburg','Shute Octagon House','Duanesburg','sch','landmark','standing',42.77306,-74.22117,'site','view','drive','','about 1855; porch about 1906',
  'The second of Boss Jones\'s two octagon houses, built in the 1850s for J. Shute, whose family had held two farm lots here since about 1788; Jones later bought land from Shute and built his own house on it, a little east along McGuire School Road (Boss Jones Thematic Resources nomination). Like the Jenkins octagon it is built of stacked planks rather than a timber frame.',
  look='A two-storey clapboarded octagon with a 1½-storey Greek Revival wing, a full entablature round the walls and a low polygonal roof topped by a widow\'s walk; a one-storey porch with a porte-cochère was added about 1906 (Wikipedia). From above the eight-sided roof and the small square of the widow\'s walk at its peak are plain to see, with the wing to the east. Four barns, a shed and a smokehouse are part of the listing. Interior not checked.',
  hook='An octagon farmhouse with a widow\'s walk, miles from any sea.',
  accn='A private home on the north side of McGuire School Road (County Route 141), in the west of the town just north of US 20. See it from the road; no parking.',
  links=[W('Shute Octagon House'), NR('84003276','Shute Octagon House'), BJTR, MRA],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Alexander Delos "Boss" Jones', archw='National Register record 84003276 names Jones, Alexander Delos (Boss); the Boss Jones Thematic Resources nomination says it was built for J. Shute'),

N('boss-jones-house-duanesburg','A. D. (Boss) Jones House','Duanesburg','sch','landmark','standing',42.772222,-74.214722,'area','view','drive','','about 1860',
  'The master carpenter\'s own house, built about 1860 on land he bought from the Shute family. Alexander Delos Jones was born in 1818, probably in Columbia County, lived in Schoharie County and then at Bramans Corners, married Mary Liddle in 1848 and ran a carpentry shop on Bowmans Creek at Eatons Corners; the Register study calls him Duanesburg\'s most skilled and most prolific master carpenter of the mid-1800s and says nothing is known of his life after the 1850s. Eight of his farmhouses were listed together in 1984. Wikipedia gives his death as 1897.',
  look='A two-storey, five-bay farmhouse, late Greek Revival with Italianate touches: a hipped roof, a wide frieze and broad corner pilasters (Wikipedia). It is one of the three houses known to be built of stacked planks. The 1984 study says its board-and-batten siding had lately been covered with aluminium. Two barns and a shed are part of the listing. Which of the houses on McGuire School Road it is could not be told from above. Interior not checked.',
  accn='A private home on McGuire School Road (County Route 141), west of Duanesburg. See it from the road only.',
  links=[W('A. D. (Boss) Jones House'), NR('84003231','A.D. (Boss) Jones House'), BJTR, MRA],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Alexander Delos "Boss" Jones', archw='Wikipedia and the Boss Jones Thematic Resources nomination: built about 1860 by Jones as his own house'),

N('duane-mansion-duanesburg','Duane Mansion','Duanesburg','sch','landmark','standing',42.75451,-74.12739,'site','view','drive','','1812–1816',
  'James Duane, whose father Anthony had bought the land that became Duanesburg, let it out as a manor of tenant farms; the family gave up the old rents after the farmers formed an Anti-Rent Association in 1858. His youngest daughter, Catharine Livingston Duane, built this house between about 1812 and 1816, with grounds laid out by Joseph-Jacques Ramée, the noted campus designer; his plans survive though no trace of the gardens does. She left it to her nephew James D. Featherstonhaugh, and the 1984 survey says it was still in the family then. Her sister\'s house, the North Mansion, stands about a kilometre to the east.',
  look='The Register survey describes a squarish two-storey frame house with a low hipped roof, a two-storey piazza on Doric columns, round-topped windows reaching to the floor that open onto it, and three matching doorways under gabled porches on slender Ionic columns: "a distinctive example of Federal design". The listing also takes in a Federal carriage barn the survey calls outstanding, a second carriage house, a hay barn, a corn crib and a shed. From above the house stands at the end of a long drive among open lawns and old trees. Interior not checked.',
  hook='A Duane daughter\'s Federal mansion with gardens drawn by Union College\'s designer.',
  accn='Private, at the end of a long private drive off US 20 (Western Turnpike); the aerial suggests little or nothing of it shows from a public road. Do not go up the drive.',
  links=[W('Duane Mansion'), NR('87000910','Duane Mansion'), MRA],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  builder='Solomon Kelly', archw='National Register record 87000910 lists Kelly, Solomon as architect and Wikipedia says it was built by Solomon Kelly; the 1984 Duanesburg survey calls attributions of the Duane houses to master architects speculative'),

N('ferguson-farm-duanesburg','Ferguson Farm Complex','Duanesburg','sch','landmark','standing',42.76048,-74.11607,'site','view','drive','','about 1848',
  'A Duanesburg farm whose house of about 1848 is a vernacular Greek Revival frame house with two wings, a two-storey one and a 1½-storey one; the 1984 survey picks it out, with the Braman house, as the town\'s example of this two-winged form. It was listed in 1987 with its barns.',
  look='A two-storey, three-bay clapboarded house with gable roof, cornice returns, a wide frieze and corner pilasters (Wikipedia). The listing counts a hay barn, a dairy barn, a garage, a shed and a silo; on the aerial a long red-roofed barn and a tall silo stand right on the north side of US 20 at its junction with the road south. Interior not checked.',
  accn='A private farm on the north side of US 20 beside a highway interchange at Duanesburg. See it from the road; do not pull into the farm.',
  links=[W('Ferguson Farm Complex'), NR('87000913','Ferguson Farm Complex'), MRA],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('sharpe-homestead-defreestville','Sharpe Homestead and Cemetery','Defreestville, North Greenbush','renss','landmark','standing',42.65937,-73.69910,'site','view','drive','','about 1740',
  'A 1½-storey frame farmhouse of about 1740, 20 feet by 40, with a steep gable roof (Wikipedia). Beside it is the family burying ground, with about a dozen stones for the Sharpe and Barringer families. It was listed on the National Register in 2005.',
  look='The house rests on a low fieldstone foundation and its steep roof is covered in standing-seam metal (Wikipedia). On the aerial it sits in a clearing at the end of Laura Lane, with woods round it; the burying ground was not picked out. Interior not checked.',
  accn='A private home at 44 Laura Lane, Defreestville, standing alone in a clearing in the woods. Whether Laura Lane is a public road was not checked: look from the road, and keep off the grounds and the burying ground.',
  links=[W('Sharpe Homestead and Cemetery'), NR('05000440','Sharpe Homestead and Cemetery')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('blink-bonnie-schodack','Blink Bonnie','Schodack','renss','landmark','standing',42.56828,-73.70214,'site','view','drive','','about 1850; enlarged about 1915',
  'A Greek Revival farmhouse of about 1850, remodelled and enlarged about 1915, when it gained its Colonial Revival front porch (Wikipedia). The National Register record names the Albany architects Fuller and Robinson and gives education as one of its areas of significance, with the years 1850, 1915 and 1944; no source read says what the school connection was.',
  look='A two-storey frame house with a low gable roof and a large two-storey rear wing, the one-storey entrance porch of about 1915, a big English barn of about 1900, a garage and an ice house later used as a chicken coop (Wikipedia). Interior not checked.',
  accn='A private home at 1368 Sunset Road, Schodack. See it from the road; no parking.',
  links=[W('Blink Bonnie (Schodack, New York)'), NR('00000958','Blink Bonnie')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='Fuller and Robinson', archw='National Register record 00000958 lists Fuller & Robinson as architects; it does not say for which work'),

N('elmbrook-farm-schodack','Elmbrook Farm','Schodack','renss','landmark','standing',42.57352,-73.70656,'site','view','drive','','about 1790–1850',
  'A Schodack farm whose barn of about 1790 and shop or office of about 1800 are older than the house of about 1830, which was given Greek Revival dress some twenty years later (Wikipedia). The farm has its own small family burial plot. It was listed in 2001.',
  look='The farmhouse stands close to the west side of Brookview Road with its outbuildings behind: the old barn, the shop, a milk shed, a corn crib and a cinder-block garage (Wikipedia). Where the burial plot lies was not found. Interior not checked.',
  accn='A private farm at 2567 Brookview Road, Schodack. See it from the road.',
  links=[W('Elmbrook Farm'), NR('01000551','Elmbrook Farm')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('craver-farmstead-east-greenbush','Craver Farmstead','East Greenbush','renss','landmark','standing',42.62443,-73.64233,'site','view','drive','','before 1790',
  'A Federal farmhouse built before 1790 on a 225-acre farm of the Van Rensselaer manor. Wikipedia quotes the lease of February 1, 1790 from the patroon Stephen Van Rensselaer to the tenants Johannes and Henrick Miller, and says a release of the rent was written on its back on December 14, 1863 to Peter Reynolds and John W. Craver. The same article says Alexander Hamilton, the patroon\'s brother-in-law, drew up the form of lease that bound tenants to the manor for good. Listed on the National Register in 1996.',
  look='A two-storey, five-bay house of post-and-beam frame with cedar clapboards, a gabled entrance porch with sidelights, twelve-over-twelve windows and five small frieze windows across the front, on the north side of Craver Road; an English barn with its slate roof stands south of the road, and an old stone wall runs along the north edge of the farm. Wikipedia also gives the remains of two stone foundations, one thought to be a detached kitchen, and an apple orchard of about thirty trees. Interior not checked.',
  hook='A farmhouse whose 1790 manor lease still survives, rent released in 1863.',
  accn='A private home at 115 Craver Road, near West Sand Lake. See it from Craver Road, a town road.',
  links=[W('Craver Farmstead'), NR('96001423','Craver Farmstead')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('breese-reynolds-house-hoosick','Breese-Reynolds House','Hoosick','renss','landmark','standing',42.85803,-73.32496,'site','view','drive','','about 1825',
  'A brick house of about 1825 in the style between Federal and Greek Revival, at 601 South Street in the Town of Hoosick, listed on the National Register in 2007; the record gives early settlement as one of its areas of significance. Wikipedia\'s list of the county\'s listings has a note that it was built by Perry Eldridge in 1880, which does not agree with the record\'s 1825.',
  look='A 2½-storey brick main block, five bays by three, with a slate gable roof, and a 1½-storey wood-framed wing added in the middle of the 1800s (Wikipedia). The colour of the brick was not checked. Interior not checked.',
  accn='A private home at 601 South Street, Hoosick. See it from the road; no parking.',
  links=[W('Breese-Reynolds House'), NR('07000096','Breese-Reynolds House')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'jenkins-octagon-house-duanesburg':'An eight-sided roof with a wing, on the west side of NY 395, picked out on New York\'s leaf-off aerial about 450 m south-east of the Register point (which falls in woods); the pin is on the octagon.',
 'shute-octagon-house-duanesburg':'An eight-sided roof with a small square widow\'s walk at its peak, on the north side of McGuire School Road, picked out on the leaf-off aerial about 160 m south-west of the Register point (in a field).',
 'boss-jones-house-duanesburg':'The Register point, on the edge of a lawn about 50 m north of the houses on McGuire School Road; which house is the Jones house could not be told from above.',
 'duane-mansion-duanesburg':'A large squarish hip-roofed house at the end of a long drive, 40 m east of the Register point, which falls on its lawn.',
 'ferguson-farm-duanesburg':'The farm\'s long red-roofed barn and silo on the north side of US 20, 40 m north-west of the Register point (on the road); the house was not picked out among the buildings.',
 'sharpe-homestead-defreestville':'ArcGIS PointAddress for 44 Laura Lane (the Register address); the aerial shows the house in a clearing there.',
 'blink-bonnie-schodack':'ArcGIS PointAddress for 1368 Sunset Road (the Register address), on a house set back among trees.',
 'elmbrook-farm-schodack':'ArcGIS PointAddress for 2567 Brookview Road (the Register address), on the farmhouse by the road with barns to the west.',
 'craver-farmstead-east-greenbush':'The house on the north side of Craver Road, 14 m from the ArcGIS PointAddress for 115 Craver Road.',
 'breese-reynolds-house-hoosick':'ArcGIS PointAddress for 601 South Street, on the house; 6 m from it after the aerial look.',
}
