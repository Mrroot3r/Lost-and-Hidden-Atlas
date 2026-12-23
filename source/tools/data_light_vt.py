# Vermont lighthouses the Atlas did not have, from the list of lighthouses in Vermont: read from Wikipedia, the National Register records,
# Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LW = ['The Lighthouse Directory: Vermont', 'https://ibiblio.org/lighthouse/vt.htm']

BATCH={'key':'light_vt','label':'Lighthouses, Vermont','added':'2026-12-23 02:06'}

PLACES=[
N('colchester-reef-light-shelburne','Colchester Reef Light','Shelburne','vtn','light','standing',44.37533,-73.23136,'exact','open','walk','','1871; moved here 1952',
  'A lighthouse on a lawn. It was built out on a reef in Lake Champlain in 1871, to a plan by Albert Dow, a Burlington man who won a national contest for it. In January 1888 the keeper\'s wife went into labor; the doctor set out over the ice, was carried off on a floe and came ashore four miles away, and the baby was born without him. Another keeper, August Lorenz, rowed home in such a freezing spray that he had to chip himself loose from the boat with a knife. It was sold at auction in 1952, and Electra Webb had it taken apart, numbered and put up again at her museum.',
  look='A two-story wooden house with a mansard roof of slate and tin, scrolled window frames and a small tower with a lantern on it, held down by iron rods an inch and a half thick.',
  hook='The keeper froze fast to his own rowboat.',
  accn='On the grounds of Shelburne Museum, Route 7, and included in the ticket. The stone base it stood on is still out on the reef, and shows from the causeway path in Colchester.',
  hours='Museum daily 10-5, early May to late October (May 9 to October 25 in 2026)',
  links=[W('Colchester Reef Light'), LF('671'), ['Shelburne Museum: visit', 'https://shelburnemuseum.org/visit'], LW],
  brick='no', arch='Albert R. Dow', builder='Luther Whitney', archw='Lighthousefriends.com, which says Albert R. Dow won the contest for the design and Luther Whitney built it',
  apart='museum-covered-bridge-shelburne: a lighthouse and a covered bridge, both moved to the same museum grounds'),

N('isle-la-motte-light','Isle La Motte Light','Isle La Motte','vtn','light','standing',44.90650,-73.34344,'exact','view','boat','','1881',
  'A pink lighthouse. It was painted bright red once, and the red has faded to what people here call Nantucket red. The first light here was a lantern hung in a pine tree in 1829, or so the story goes, and after that one in the upstairs window of a stone house that is still standing. Wilbur Hill was keeper for close to fifty years; when he died in March 1919 his daughter Gladys kept the lamp going until a new man came. It was put out in 1933 and lit again on October 5, 2002.',
  look='A round iron tower 25 feet tall, faded to rose pink, with a white lantern, beside a wooden keeper\'s house at the north tip of the island.',
  hook='Bright red once, rose pink now.',
  accn='Private, house and tower both; no way in without leave. There is a distant view from North Point Road, and it can be seen from the lake.',
  links=[W('Isle La Motte Light'), LF('669'), LW],
  brick='no'),

N('juniper-island-light-burlington','Juniper Island Light','Burlington','vtn','light','standing',44.44996,-73.27611,'exact','view','boat','','1846; house rebuilt 2001-2003',
  'The oldest cast-iron lighthouse still standing in the United States, on an island three miles out from Burlington. In 1903 the assistant keeper, Peter Kirby, walked over the ice to town for medicine for his family; the ice broke up behind him, and he fell sick, and he died that February. The next January the keeper\'s hands and feet froze in an open boat, and his wife took the oars and brought them in. A camper\'s fire burned out the house in 1962. The family that owns the island saved 17,890 of the old bricks and built it again.',
  look='A stubby round tower of four iron rings, painted white, with a black lantern, joined to a two-story brick house, and a wooden fog-bell house nearby. Trees hide all but the top from the lake.',
  hook='The oldest iron lighthouse in the country, four rings high.',
  accn='A private island; no landing. Seen from a boat.',
  links=[W('Juniper Island Light'), LF('670'), LW],
  brick='?'),

N('windmill-point-light-alburgh','Windmill Point Light','Alburgh','vtn','light','standing',44.98182,-73.34184,'exact','view','drive','','1858',
  'The northernmost lighthouse on Lake Champlain. Its first keeper was a woman of 55, Clarinda Mott, the only one Vermont ever had. It was replaced by a lamp on a steel frame in 1931, and the customs service moved into the house to chase rumrunners. The light went back into the old tower in August 2002, because it was cheaper to do that than to mend the steel one.',
  look='An eight-sided tower of rough blue limestone from Isle La Motte, 40 feet or so tall, with a lantern whose red has gone orange, joined by a passage to a low stone house.',
  hook='Kept by the only woman lightkeeper Vermont ever had, then by customs men in Prohibition.',
  accn='Private, and the lane to it is private too; do not drive in. It can be seen across the water from a breakwater at the end of Stony Point Road on the New York side, by Rouses Point.',
  links=[W('Windmill Point Light (Vermont)'), LF('668'), LW],
  brick='no', builder='Ellis and O\'Neil', archw='Wikipedia and Lighthousefriends.com, which name Ellis and O\'Neil as the contractors'),
]

PIN_NOTES={
'colchester-reef-light-shelburne':'The green-roofed lighthouse shows at the pin on the museum lawn, east of the big steamboat.',
'isle-la-motte-light':'The round tower shows at the pin beside the old keeper\'s house at the north tip of the island.',
'juniper-island-light-burlington':'Moved about 12 meters to the small round object beside the rebuilt house, which is where the sources put the tower.',
'windmill-point-light-alburgh':'The tower shows at the pin, joined to the west side of the house, with its shadow running out to the lake.',
}
