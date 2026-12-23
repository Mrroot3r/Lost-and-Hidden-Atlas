# Georgia lighthouses the Atlas did not have, from the list of lighthouses in Georgia: read from Wikipedia, the National Register records and
# forms that open, Lighthousefriends.com, the Lighthouse Directory and the pages of the societies that run them.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LDG = ['The Lighthouse Directory: Georgia', 'https://ibiblio.org/lighthouse/ga.htm']

BATCH={'key':'light_ga','label':'Lighthouses, Georgia','added':'2026-12-23 03:35'}

PLACES=[
N('tybee-island-light-station','Tybee Island Light Station','Tybee Island','ga','light','standing',32.02225,-80.84565,'exact','open','drive','','1773; 1866-1867',
  'The bottom sixty feet of this tower are older than the country. John Mullryne built it in 1773, after two before it had been lost, and when Confederate troops burned it early in the Civil War the lower part was kept and a new top was put on. Cholera killed the foreman and four of the workmen in 1866. The light came on again on October 1, 1867. In 1917, with the country at war, keeper Bruggeman was looked into because his family was German.',
  look='A black and white eight-sided tower of about 150 feet with a first-order lens still in the top. Round it stands nearly everything a light station had: three keepers\' houses, of 1861, 1881 and 1885, and a kitchen of 1812.',
  hook='The base is colonial and the top is not.',
  accn='Owned and run by the Tybee Island Historical Society, at 30 Meddin Drive; there is a charge.',
  hours='Daily except Tuesday, 9 to 4:30',
  links=[['Tybee Island Light Station: visitor information','https://www.tybeelighthouse.org/visitor-general-info'], W('Tybee Island Light'), LF('322'), LDG],
  conf='mixed', brick='no', bcol='painted', builder='John Mullryne', archw='Lighthousefriends.com, which names John Mullryne for the tower of 1773'),

N('cockspur-island-light-savannah','Cockspur Island Light','Tybee Island','ga','light','standing',32.02269,-80.88,'exact','view','walk','','1855-1857',
  'In April 1862 the Union guns that broke open Fort Pulaski fired right over this little tower, and it was not hurt. Its keeper Cornelius Maher drowned in 1853, and his wife Mary kept the light after him. The next year a hurricane knocked it down, and it was built again on the same spot. The son of a later keeper, Egan, drowned in August 1871.',
  look='A white brick tower 46 feet tall on a scrap of an islet. The foot of it is shaped like the bow of a ship.',
  hook='A bombardment went over its head and never touched it.',
  accn='Part of Fort Pulaski National Monument, which charges to go in. The tower is closed; do not try to wade to it. Look from the end of the park\'s Lighthouse Overlook Trail, about two thirds of a mile, or from a boat.',
  links=[W('Cockspur Island Light'), LF('324'), LDG],
  conf='mixed', brick='no', bcol='painted', arch='John S. Norris', archw='Lighthousefriends.com, which names the architect John S. Norris'),

N('sapelo-island-lighthouse','Sapelo Island Lighthouse','Sapelo Island','ga','light','standing',31.39126,-81.28565,'exact','permit','boat','','1820',
  'Thomas Spalding sold the government five acres for one dollar and Winslow Lewis built this tower on it in 1820. A hurricane on October 2, 1898, killed at least 179 people. One family, the Cromleys, kept the light for about sixty years. It went dark in 1905, when an iron tower took over, and was lit again on September 6, 1998.',
  look='A fat brick tower 65 feet tall with wide red and white stripes and a rebuilt stair of 77 steps. By it are the brick oil house of 1890, a brick cistern with a low dome, the concrete feet of the iron tower that came next, and the outline of a fort of 1898 from the war with Spain.',
  hook='The land was sold for one dollar.',
  accn='Owned by the state of Georgia. Visitors to Sapelo come by the ferry from Meridian on a tour or as somebody\'s guest, so book with the visitor center first (912-437-3224); which tours stop at the lighthouse was not checked.',
  hours='?',
  links=[W('Sapelo Island Light'), NR('97000335','Sapelo Island Lighthouse'), NF('d7e45e86-46b8-4aed-8623-c705b9dad993'), LF('326'), LDG],
  brick='no', bcol='painted', builder='Winslow Lewis', archw='National Register form'),

N('sapelo-island-range-front-light','Sapelo Island Range Front Light','Sapelo Island','ga','light','standing',31.38993,-81.28416,'exact','permit','boat','','1877',
  'A tiny iron lighthouse that went on being useful long after its light was out: in the Second World War men used it to watch for submarines. It was put up in 1877 so that a ship could line it up with the big tower behind and stay in the channel. The Register form thinks it quite possibly the oldest cast-iron frame of its kind in Georgia.',
  look='An open iron frame about 25 feet tall with an enclosed iron lantern on top, east of the striped tower.',
  hook='A tiny iron lighthouse that watched for submarines.',
  accn='Owned by the state of Georgia, about 600 feet from the lighthouse and seen on the same visit: by ferry from Meridian on a booked tour (912-437-3224).',
  apart='sapelo-island-lighthouse: the iron range light of 1877, about 600 feet away, with its own story',
  links=[W('Sapelo Island Range Front Light'), NF('d7e45e86-46b8-4aed-8623-c705b9dad993'), LF('327'), LDG],
  brick='no'),

N('old-harbor-light-savannah-emmet-park','Old Harbor Light','Savannah','ga','light','standing',32.07931,-81.08426,'exact','public','walk','','1858',
  'It looks like an enormous street lamp. In 1779 the British sank six of their own ships in the river below to keep the French out, and eighty years later the wrecks were still a danger, so this light was set on the bluff in 1858, for $1,969.12, to lead ships past them. The range it belonged to was given up in 1869. The city had it repaired, and it was lit again on January 11, 2001.',
  look='A cast-iron post 25 feet tall with a big lantern on it, its light 77 feet above the river. It burns gas now, for show.',
  hook='It steered ships round six the British sank on purpose.',
  accn='In Emmet Park on East Bay Street, owned by the city. Open ground, any time.',
  links=[W('Old Harbor Light (Savannah, Georgia)'), LF('869'), LDG],
  brick='no'),

N('st-simons-island-light','St. Simons Island Light','St. Simons Island','ga','light','standing',31.13412,-81.39358,'exact','open','drive','','1869-1872',
  'In March 1880 the keeper, Osborne, was shot by his own assistant, Stevens. Families who lived here afterwards told of steps on the tower stair when nobody was there. The first tower, made of oyster-shell tabby by James Gould in 1810, was blown up by the Confederates in 1862. The contractor for this one and the man who stood surety for him both died of sickness before it was done.',
  look='A white tower 104 feet tall with 129 iron steps, joined to a brick keeper\'s house of two stories. The great lens at the top still turns.',
  hook='A keeper was shot here in 1880, and steps are still heard on the stair.',
  accn='Owned by the Coastal Georgia Historical Society, which runs it as a museum at 101 12th Street; there is a charge.',
  hours='Monday to Saturday 10 to 5, Sunday 12 to 5; last tickets at 4:30',
  links=[['Coastal Georgia Historical Society: plan your visit','https://coastalgeorgiahistory.org/visit/plan-your-visit/'], W('St. Simons Island Light'), NR('72000386','St. Simons Lighthouse Keepers\' Building'), LF('328'), LDG],
  brick='?', arch='Orlando M. Poe; Charles B. Cluskey', archw='National Register record, which names General O.M. Poe and Charles B. Cluskey'),
]

PIN_NOTES={
 'tybee-island-light-station':"OpenStreetMap's point. The foot of the tower and its long shadow show at the pin, with the keepers' houses round it.",
 'cockspur-island-light-savannah':"OpenStreetMap's point. The white tower and its shadow show on the small island at the pin.",
 'sapelo-island-lighthouse':"OpenStreetMap's point. The tower shows at the pin beside the causeway road.",
 'sapelo-island-range-front-light':"OpenStreetMap's point. A small structure shows at the pin between the road and the marsh, about 200 meters from the lighthouse.",
 'old-harbor-light-savannah-emmet-park':"OpenStreetMap's point. Trees cover the spot on the satellite picture, at the east end of the park.",
 'st-simons-island-light':"OpenStreetMap's point. The white tower shows at the pin, joined to the roof of the keeper's house.",
}
