# December 28, 2026: Lincoln County, Arkansas (Star City and the country round it). County claimed by name. Sources
# read: the National Register nomination forms (tools/form.py), the Encyclopedia of Arkansas and recent aerial pictures.
# A thin county: six places. Nothing was seen on the ground.
from data_b import N
BATCH={'key':'ar_mrts','label':'Arkansas: Lincoln County','added':'2026-12-28 04:15'}

def NR(asset,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/GetAsset/'+asset]
EOA_DIST=['Encyclopedia of Arkansas: Star City Commercial Historic District','https://encyclopediaofarkansas.net/entries/star-city-commercial-historic-district-7506/']

PLACES=[
N('star-city-downtown-ar','Downtown Star City','Star City','ar','town','standing',33.94152,-91.84555,'area','public','walk','','c. 1916\u20131928',
  'The old business block of the county seat, on West Bradley and South Jefferson streets just off the courthouse square. A fire in 1922 destroyed all but two buildings on the south side of the square, and most of what stands now went up in the few years after. It was listed on the National Register in 1999.',
  'Brick and stucco storefronts with patterned brickwork along the tops. The two-storey Vick Building of 1923 at 200 Bradley has windows with geometric panes; Nichols Hardware next door at 202 kept its old display windows and wooden door when the district was listed; an old neon sign for the G.D. Smith store hangs on 204-206; the two-storey Peacock Inn of 1928 is at 208. The buildings at 218 and 220 are the two that came through the fire. The Star Theatre of 1928 stood at 212-214 and collapsed in the early 2000s. The clock tower on the square is new, built in 1992 to hold the clock face from the courthouse of 1911.',
  'The brick block that went up after the 1922 fire.',
  'Public sidewalks around the courthouse square. The buildings are privately owned; go in only where a business is open. Street parking round the square; parking was not checked on the ground.',
  [NR('abc0b4f0-16a8-4a14-9d2b-6db3353448f9','Star City Commercial Historic District'),EOA_DIST],brick='some',bcol='mixed',stars=2),
N('star-city-confederate-memorial-ar','Star City Confederate Memorial','Star City','ar','curio','standing',33.94192,-91.84583,'exact','public','walk','','1926',
  'A white marble soldier on a tall marble base on the courthouse square. The Lincoln County chapter of the United Daughters of the Confederacy raised about $2,500 for it by running a food stand at the yearly old soldiers\u2019 dinner, and it was unveiled on October 8, 1926. It was moved to the grounds of the newer courthouse when the old one was pulled down in 1962, and came back to the square in 1992.',
  'A six-foot soldier holding a rifle on top of a marble shaft, with carved words on all sides of the base. A bronze plaque behind it gives the year of putting up as 1928 and calls the statue Alex.',
  'A marble soldier that left the square for thirty years and came back.',
  'On the courthouse square, which is public property, near South Jefferson and West Bradley streets. Street parking round the square; parking was not checked on the ground.',
  [NR('fefa4843-6554-4b39-b470-3cfdec0c03cc','Star City Confederate Memorial'),EOA_DIST],brick='no',bcol='none',
  stone='IN MEMORY OF OUR CONFEDERATE HEROES 1861-1865',stonew='the National Register nomination quotes the front of the base',stars=2),
N('oscar-crow-house-ar','Oscar Crow House','Star City','ar','house','standing',33.93911,-91.84754,'exact','view','drive','','1929',
  'A small Craftsman house built in 1929 for Oscar Crow and Hazel Vick Crow by the brothers Robert and Doug Verdue, two well-known local builders. Oscar Crow died in 1934, only five years after the house was built. It was listed on the National Register as a little-altered example of its kind.',
  'One storey with its gable end to the street, a recessed porch on two square columns, narrow overlapping board siding and windows with three panes over one. A shed room was added at the back in 1936, and the garage is nearly as old as the house.',
  '',
  'A private home at 404 Washington Street. Look from the street only.',
  [NR('f4e8de0f-19b0-45e6-9f69-666b2d063b05','Oscar Crow House')],brick='no',bcol='none',
  builder='Robert Verdue; Doug Verdue',archw='National Register nomination',stars=2),
N('parker-house-star-city-ar','Parker House','Star City','ar','house','standing',33.91525,-91.84606,'site','view','drive','','1926\u20131927',
  'A flat-roofed stucco house unlike anything round it, built by Robert Preston Parker for himself. Parker was a civil engineer who had been in the Alaska gold rush and had surveyed railroads, surveyed Star City and named most of its streets. Work began in 1926 and finished in 1927, from plans ordered from California.',
  'White stucco over cypress framing, flat roofs with wide eaves, rows of windows, a porch on Tuscan columns and a small second storey in the middle. The Register form calls it a blend of the International style and Mediterranean influences. A wooden railing round the roof was taken off in 1966.',
  'A white flat-roofed villa on a country highway.',
  'A private home on the east side of US 425, about two miles south of Star City, up a dirt drive. Trees hide much of it in summer. Look from the road only; do not go up the drive.',
  [NR('03bd9cca-24d8-4dfc-9f39-792d59f8f9c2','Parker House')],brick='no',bcol='none',
  builder='Robert Preston Parker',archw='National Register nomination: Parker built it, from plans ordered from California',stars=3),
N('mount-zion-presbyterian-relfs-bluff-ar','Mount Zion Presbyterian Church','Relfs Bluff','ar','worship','standing',33.79219,-91.83866,'exact','view','drive','','1925',
  'A white country church at a crossroads, with its cemetery beside it. Early settlers formed the congregation in 1859, and this building went up in 1925: Charlie Blakely of the Rock Springs community was the carpenter and church members did most of the work. The villages it once served have nearly vanished.',
  'A weatherboard church on a red brick foundation with a rusty metal roof. It mixes bungalow details, with exposed rafter ends and brackets, with a porch on slim Tuscan columns under a tall arch and keystones over the windows. The cemetery lies beside and behind it.',
  'Bungalow brackets and classical columns on a crossroads church.',
  'Beside US 425 (the highway older papers call Arkansas 81) at East Mount Zion Road, about 12 miles north of Monticello. The church owns it; see it from the road, and ask before going in. Service times were not found.',
  [NR('5f3d5b37-a09d-4c95-9c55-61236e2da9bc','Mount Zion Presbyterian Church')],brick='some',bcol='red',
  builder='Charlie Blakely',archw='National Register nomination',hours='?',stars=3),
N('rice-family-cemetery-varner-ar','Rice Family Cemetery','Varner','ar','burial','standing',34.04296,-91.61257,'exact','view','drive','','1870s\u20131965',
  'A small family graveyard on what was Captain Robert R. Rice\u2019s plantation, holding the Varner, Rice and Douglas families who settled the place, and Robert Douglas, a house servant of Captain Rice, buried apart from them. The family says Moses Collins, an enslaved man, planted the walnut trees. The last burial was in 1965.',
  'A wrought iron fence with large walnut trees round it, some grown through the rails. Inside are tablets, draped obelisks, a carved little girl, a cradle grave, two joined box tombs, and later garden pieces: a statue of Saint Francis, a sundial and iron benches.',
  'An iron-fenced graveyard under walnut trees, out in the fields.',
  'On private land at the north-east corner of US 65 and Arkansas 388, a quarter mile north-west of the state\u2019s Cummins prison farm. Look from outside the fence or ask the owners first. Do not photograph or walk toward the prison.',
  [NR('6ef589fd-a3f0-49cf-b2e9-bd2aa95d26e0','Rice Family Cemetery')],brick='no',bcol='none',stars=3),
]

PIN_NOTES={
'star-city-downtown-ar':'On the block of old stores along West Bradley Street, south of the courthouse square, seen on a 2025 aerial.',
'star-city-confederate-memorial-ar':'On the monument at the corner of the square, seen on a 2025 aerial and matching a marker database position.',
'oscar-crow-house-ar':'On the house at 404 Washington Street, seen on a 2025 aerial.',
'parker-house-star-city-ar':'On the house under the trees east of US 425, seen on 2010 and 2025 aerials; the Register\u2019s own position is off. Not confirmed on the ground.',
'mount-zion-presbyterian-relfs-bluff-ar':'On the church at the crossroads, seen on a 2025 aerial.',
'rice-family-cemetery-varner-ar':'On the clump of trees with a drive looping round it at the corner, seen on a 2025 aerial.',
}
