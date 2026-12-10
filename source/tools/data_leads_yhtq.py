# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: Mt. Pisgah AME Church at Salem, New Jersey; the Lewis Miller House (Oak Place) in Akron; the Jackson County
# Tower Building in Jackson, Michigan; the Kaskaskia Bell State Memorial; the Weldon House at East Durham, New York;
# the Livermore Tripoli Company mill ruins off Tripoli Road in New Hampshire; and the Leesburg ghost town in Idaho.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_yhtq','label':'Leads settled: a Salem AME church, Oak Place in Akron, a Jackson bank tower, the Kaskaskia Bell, a Catskills Irish hotel, a tripoli mill and Leesburg','added':'2026-12-10 15:53'}
PLACES=[
N('mt-pisgah-ame-church-salem-nj','Mt. Pisgah African Methodist Episcopal Church','Salem','njs','worship','standing',39.56320,-75.46077,'site','view','drive','','1800 congregation; building c. 1871 or 1878',
  "A brick church on South Yorke Street that is home to what the state's historic trust calls the oldest African Methodist Episcopal congregation in New Jersey. The marker in front says Reuben Cuff founded the church in 1800 and that the present building went up in 1878; the New Jersey Historic Trust dates the building to about 1871. In 2002 the trust gave the congregation a matching grant for a preservation plan covering repairs, restoration and better access.",
  "The brick church on the west side of South Yorke Street, with the congregation's marker in front. Interior not checked.",
  '',
  "An active church, owned by its congregation, at 15 South Yorke Street (County Route 658), about 0.2 miles south of East Broadway; seen from the street. Service times were not found on a page of the church's own.",
  [L('New Jersey Historic Trust: Mt. Pisgah African Methodist Episcopal Church','https://nj.gov/dca/njht/funded/sitedetails/mtpisgahamehurch.shtml'),L('HMdb: Mt. Pisgah African Methodist Episcopal Church marker','https://www.hmdb.org/m.asp?m=127817')],
  conf='mixed',hours='?',brick='?'),

N('lewis-miller-house-oak-place-akron','Lewis Miller House (Oak Place)','Akron','oh','landmark','standing',41.08433,-81.52259,'site','view','drive','','1870',
  "The home of Lewis Miller, the Akron inventor and maker of farm machinery, built in 1870. It is a brick house with gables, listed on the National Register in 1976 as Italianate, with 1870 and 1886 as its significant years. In 1886 Thomas Edison married Miller's daughter Mina in its parlour. The house, called Oak Place, has been kept as an apartment building.",
  "The gabled brick mansion, now apartments. Clio's write-up says the 12-foot ceilings, a wooden spiral staircase and a marble fireplace survive inside; the interior is private.",
  'Where Thomas Edison married Mina Miller in 1886.',
  "Private apartments, owned by a developer: look from the street only. The Register gives the address as 142 King Drive; Clio says the building itself is numbered 127 Dawes Avenue.",
  [L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76001531'),L('Clio: Oak Place Mansion','https://theclio.com/entry/28804')],
  brick='?'),

N('jackson-county-tower-building-mi','Jackson County Tower Building (Union & Peoples National Bank)','Jackson','mi','civic','standing',42.24784,-84.40665,'site','view','drive','','1929',
  "A 17-storey tower of 1929 at 120 West Michigan Avenue, about 190 feet tall, designed by Albert Kahn Associates; it has also been called the National Bank of Jackson and Golden Towers. It was the new headquarters of the Union & Peoples National Bank, formed in 1929 when the Peoples National Bank merged with the National Union Bank. That bank was declared insolvent in the Depression, closed in 1933 and never reopened. The building was refitted between 2007 and 2011.",
  "The tower is downtown Jackson's tallest landmark and is seen from the street. Interior not checked.",
  '',
  "An office building on West Michigan Avenue, seen from the street; whether the lobby is open to visitors was not checked.",
  [L('The Skyscraper Center: Jackson County Tower Building','https://www.skyscrapercenter.com/building/jackson-county-tower-building/22304'),W('Peoples National Bank Building (Jackson, Michigan)')],
  brick='?',arch='Albert Kahn Associates',archw='The Skyscraper Center lists Albert Kahn Associates as the architect.'),

N('kaskaskia-bell-state-memorial','Kaskaskia Bell State Memorial','Kaskaskia','il','curio','standing',37.92270,-89.91470,'site','public','drive','','1741 bell; memorial 1948',
  "A small brick building of 1948 that holds the Kaskaskia Bell, cast at La Rochelle in 1741 and given by King Louis XV of France to the church of the Illinois Country. Villagers rang it on July 4, 1778, when George Rogers Clark's men took Kaskaskia from the British, and it has been called the Liberty Bell of the West ever since. The old town, Illinois's first capital, was destroyed by the Mississippi: the river's change of channel in 1881 took it, the present village stands on what became an island, and the flood of 1993 put it under more than nine feet of water. The bell was swept from its stand in the floods of 1973 and 1993; its crack widened and it can no longer be rung.",
  "The bell inside the memorial, with murals of Kaskaskia's history and a recorded talk. Nearby stands the Church of the Immaculate Conception, the brick church of 1843 that the village took apart and rebuilt here in 1893. A Fourth of July ceremony is still held.",
  'The Liberty Bell of the West, on an island the Mississippi made.',
  "A state historic site run by the Illinois Department of Natural Resources, on 1st Street on Kaskaskia Island, open from sunrise to sunset every day. The only road onto the island comes from the Missouri side of the river.",
  [L('Illinois DNR historic sites: Kaskaskia Bell Memorial','https://dnrhistoric.illinois.gov/experience/sites/site.kaskaskia-bell-memorial'),W('Kaskaskia Bell State Memorial'),W('Kaskaskia, Illinois')],
  hours='Daily, sunrise to sunset',brick='?'),

N('weldon-house-east-durham','Weldon House','East Durham','cat','hotel','standing',42.36528,-74.08139,'site','view','drive','','1923',
  "A resort hotel built in 1923 at East Durham, in the Catskills: a two-storey frame building with a broad verandah on three sides of the main block and a long rear wing, enlarged about 1945 and 1965. It has 60 guest rooms for up to 140 guests, and the grounds keep the owners' house and laundry, a stable, small kiosks, pump houses and storage huts. It was listed on the National Register in 2000.",
  "The long frame hotel with its verandah, from the road. Whether it still takes guests was not confirmed; interior not checked.",
  '',
  "Privately owned; look from the road. No page of its own was found, so whether the hotel still operates was not checked.",
  [W('Weldon House')],
  conf='mixed',brick='?'),

N('tripoli-mill-ruins-livermore','Livermore Tripoli Company mill ruins','Livermore','nhw','industry','ruins',43.99812,-71.57730,'area','public','hike','','1911–1919',
  "From 1911 to 1919 the Livermore Tripoli Company dredged diatomaceous earth, sold as tripoli, from the bottom of East Pond and piped it down to a mill beside the Woodstock and Thornton Gore logging railroad. There the material was dried in wood-fired kilns and ground; photographs show at least ten buildings. The company was dissolved in 1919, and Tripoli Road takes its name from the mill.",
  "Scattered stone walls and brick foundations in a small clearing just off the trail, about a third of a mile in, where blackberries now grow. The trail follows the old railroad grade for part of the way.",
  'A forgotten mill that ground pond-bottom diatoms into polish.',
  "White Mountain National Forest. The Little East Pond Trail starts from Tripoli Road, a gravel road closed in winter west of the West Branch Road junction. Forest Service fees and rules were not checked.",
  [W('Livermore, New Hampshire'),L('White Mountain History: Livermore Tripoli Company','https://www.whitemountainhistory.org/livermore-tripoli-company'),L('Concord Monitor: A tale and trail of two ponds (2017)','https://www.concordmonitor.com/2017/09/24/basch-a-tale-and-trail-of-two-ponds-12705082/'),L('New England Trail Finder: East Ponds','https://www.trailfinder.info/print/trails/trail/east-ponds')],
  brick='?'),

N('leesburg-ghost-town-id','Leesburg','Leesburg','id','town','ruins',45.22389,-114.11389,'area','view','drive','','1866–1942',
  "A gold camp on Napias Creek west of Salmon, founded after gold was found in 1866 and named for Robert E. Lee by its many Southern settlers. At its height it had about 7,000 people, Chinese miners among them, a hundred businesses and a mile-long main street; miners dug over 400 miles of ditches to sluice the gravel, and by 1930 the work was almost all hydraulic. The post office lasted until 1942. The whole townsite has been on the National Register since 1975.",
  "Log cabins, many of them collapsing, line a dirt road through the old double row of buildings, and the town cemetery has weathered picket fences among the pines. The Forest Service pictures the Rood Butcher Shop as still standing. A survey of the 1980s recorded 79 features, half of them buildings or their remains.",
  'A Civil War-era gold camp of 7,000 people, now log cabins in the forest.',
  "In the Salmon-Challis National Forest. The Register form says the high road is passable by car only in summer and that mining claims cover the area, with a claimant owning the buildings; look from the road and do not enter the cabins. Road conditions were not checked.",
  [W('Leesburg, Idaho'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/75000634'),L('Salmon-Challis National Forest: historic sites brochure (PDF)','https://www.fs.usda.gov/media/112243'),L('Visit Salmon Valley: ghost towns','https://visitsalmonvalley.com/historic-adventures/ghost-towns')],
  brick='?'),
]
PIN_NOTES={
 'mt-pisgah-ame-church-salem-nj':'Address lookup of 15 South Yorke Street, the address on the marker page; the aerial shows the church building in the ring.',
 'lewis-miller-house-oak-place-akron':'Address lookup of 142 King Drive, the Register address; the aerial shows a large house among later apartment blocks on the bluff.',
 'jackson-county-tower-building-mi':'Address lookup of 120 West Michigan Avenue; the aerial shows a tall building casting a long shadow in the ring.',
 'kaskaskia-bell-state-memorial':"Wikipedia's coordinate for the memorial; the aerial shows a clump of trees there and the bare-ground LiDAR a small raised footprint under them, so the pin marks the site.",
 'weldon-house-east-durham':"Wikipedia's coordinate (the Register point); the aerial shows a long hotel building in the ring.",
 'tripoli-mill-ruins-livermore':'The Tripoli Mill point in OpenStreetMap; the bare-ground LiDAR shows a level bench, likely the old railroad grade, at the pin. The pin marks the area only.',
 'leesburg-ghost-town-id':"Wikipedia's coordinate for the townsite; the aerial shows small cabins scattered along the dirt road round the pin, which marks the area only.",
}
