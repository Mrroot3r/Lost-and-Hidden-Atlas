# Oregon lighthouses the Atlas did not have, from the list of lighthouses in Oregon: read from Wikipedia, the National Register records and forms that
# open, Lighthousefriends.com, the Lighthouse Directory and the pages of the agency and the museum that run them.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Oregon', 'https://www.ibiblio.org/lighthouse/or.htm']

BATCH={'key':'light_or','label':'Lighthouses, Oregon','added':'2026-12-23 03:52'}

PLACES=[
N('tillamook-rock-light','Tillamook Rock Light','Cannon Beach','or','light','standing',45.93731,-124.01905,'exact','view','drive','','1880-1881',
  'Everything about "Terrible Tilly" was hard. The master mason sent to measure the rock, John Trewavas, slipped while landing in September 1879 and drowned. Crews then blasted off the top 30 feet and built for more than 500 days. Days before the lamp was lit on January 21, 1881, the bark Lupatia struck in the fog close by; all 16 of her crew died and only the ship\'s dog got ashore. Storms threw rocks through the lantern more than a hundred feet up. The last keeper, Oswald Allik, put out the light on September 1, 1957, and wrote in the log, "Farewell, Tillamook Rock Light Station. An era has ended." From 1980 the building was sold as a resting place for ashes, called Eternity at Sea, until it lost its license in 1999.',
  look='A two-story house of dark basalt blocks with a square tower rising from the middle of its roof, about 60 feet tall, alone on a rock 1.2 miles out to sea. The windows are filled with concrete block and painted to look like windows from the shore.',
  hook='A lighthouse at sea that became a tomb.',
  accn='Privately owned, closed, and inside a national wildlife refuge for seabirds: no landing. It was advertised for sale in 2022 for $5.6 million. Seen from Ecola State Park, Cannon Beach and Seaside; bring binoculars.',
  links=[W('Tillamook Rock Light'), NF('ebe1ac49-fe73-4bf2-a0ac-8a741dd710c5'), LF('135'), LD],
  brick='no', bcol='none', arch='G. L. Gillespie', archw='National Register form, which names Colonel Gillespie of the Army Corps of Engineers'),

N('warrior-rock-light-sauvie-island','Warrior Rock Light','Sauvie Island','or','light','standing',45.8486,-122.78841,'exact','public','hike','','1889, 1930',
  'Lieutenant William Broughton of George Vancouver\'s expedition landed near here on October 28, 1792, and found himself surrounded by 23 canoes of Chinook warriors. Nobody fought, and he named the spot Warrior Rock. A small wooden lighthouse was built in 1889 and given a fog bell cast in Philadelphia in 1855, which had already served at Cape Disappointment and West Point in Washington. When the river flooded, the keeper Frank DeRoy rode to work on a cable he had strung from a tree. On May 27, 1969, a barge hit the lighthouse. The bell was being taken off when it fell in the river and cracked.',
  look='A stubby white eight-sided concrete tower, about 28 feet tall, on the sandstone base of the first lighthouse, on a small beach of the Columbia River. It is the smallest lighthouse in Oregon. The cracked bell is outside the old Columbia County Courthouse across the water in St. Helens.',
  hook='The keeper came to work on a cable strung from a tree.',
  accn='Owned by the US Coast Guard; the tower is closed and the grounds are open. It is about three miles on foot from the end of Reeder Road, at the north end of the island, through a state wildlife area open 4 am to 10 pm. The wildlife area needs a parking permit. A short boat ride from St. Helens also reaches it.',
  links=[W('Warrior Rock Light'), ['Oregon Department of Fish and Wildlife: Sauvie Island Wildlife Area','https://myodfw.com/sauvie-island-wildlife-area-visitors-guide'], LF('136'), LD], conf='mixed',
  th=[45.80854,-122.79836], thn='Parking lot at the end of NW Reeder Road, in the Sauvie Island Wildlife Area',
  brick='no', bcol='none', arch='Carl W. Leick', archw='Wikipedia names the designer of the first lighthouse'),

N('willamette-river-light-kelley-point','Willamette River Light, site','Portland','or','light','traces',45.65080,-122.76448,'area','public','walk','','1895',
  'An eight-sided wooden house on stilts was lit at the mouth of the Willamette on December 31, 1895. When the keeper died in 1908 his widow, Mary Dunphy, kept the lamp and the bell going for a month until a new man came. The light went dark in 1935. In 1946 the Portland Merchants Exchange had the building lifted onto pilings at Kelley Point, and men in it called ahead to the docks when a ship came in. It burned in 1958 or 1959.',
  look='Little to see: Wikipedia says broken wooden pilings still stand out of the water near Kelley Point Park, where the Willamette meets the Columbia. The Lighthouse Directory only knows of an obstruction marked on the chart.',
  hook='A widow kept the light alone for a month.',
  accn='Kelley Point Park is a Portland city park and open to the public. The spot of the old light is in the river; look from the shore.',
  links=[W('Willamette River Light'), LF('1788'), LD], conf='mixed',
  brick='no', bcol='none', arch='Carl W. Leick', archw='Wikipedia names the architect'),

N('yaquina-head-light-newport','Yaquina Head Light','Newport','or','light','standing',44.67673,-124.07942,'exact','open','drive','','1871-1873',
  'The tower took about 370,000 bricks, shipped from San Rafael, California. Three of the sixteen crates that held the lantern were lost at sea. It was first lit on August 20, 1873. The rock under it has a vein of magnetic iron that turns the compasses of ships that pass too close. A keeper named John Zenor told of someone unseen who came in and climbed the spiral stairs, and said it stopped after the Second World War.',
  look='The tallest lighthouse in Oregon, a white tower 93 feet high at the end of a rocky headland. The great lens made in Paris in 1868 is still in place and still working. There are 114 steps to the top.',
  hook='Something unseen used to climb the stairs.',
  accn='Run by the Bureau of Land Management as Yaquina Head Outstanding Natural Area, at the end of Lighthouse Drive off US 101; there is an entry fee. Tours inside are free but limited: book ahead or ask at the visitor center, 541-574-3100.',
  hours='?',
  links=[W('Yaquina Head Light'), ['Bureau of Land Management: Yaquina Head Lighthouse tours','https://www.blm.gov/visit/yaquina-head-lighthouse-tours'], NR('73002340','Yaquina Head Lighthouse'), LF('133'), LD],
  brick='no', bcol='painted'),

N('lightship-columbia-astoria','Lightship Columbia (WLV-604)','Astoria','or','light','standing',46.19039,-123.82377,'exact','open','drive','','1950',
  'From 1951 to 1979 this ship sat at anchor about five miles off the mouth of the Columbia River and marked it for everyone else, in all weathers. An earlier lightship on the same station, No. 50, broke her anchor chain in a storm in November 1899 and was run ashore near Cape Disappointment. A year and a half later she was dragged 700 yards overland, launched in the bay on the other side and sent back to work.',
  look='A steel ship at the dock behind the Columbia River Maritime Museum. She came back in 2022 after a long repair. You can go aboard and see where the crew lived.',
  hook='A lighthouse that rode out storms at anchor for 28 years.',
  accn='Columbia River Maritime Museum, 1792 Marine Drive. Going aboard comes with museum admission. A National Historic Landmark.',
  hours='Daily 11-3; museum daily 9:30-5',
  links=[['Columbia River Maritime Museum: Lightship Columbia','https://www.crmm.org/lightship-columbia.html'], LF('554'), LD],
  brick='no', bcol='none', builder='Rice Brothers', archw='Lighthousefriends.com names the shipyard'),
]

PIN_NOTES={
 'tillamook-rock-light':"OpenStreetMap's coordinate for the lighthouse; the aerial picture shows the tower at the point.",
 'warrior-rock-light-sauvie-island':"OpenStreetMap's coordinate for the lighthouse; the aerial picture shows the small white tower at the tip of the point. The parking point is the lot mapped at the end of Reeder Road.",
 'willamette-river-light-kelley-point':"Lighthousefriends.com's coordinate for the site, off the tip of Kelley Point; nothing of the light can be made out on the aerial picture, only water beside the wooded point.",
 'yaquina-head-light-newport':"OpenStreetMap's coordinate for the lighthouse; the aerial picture shows the tower at the point.",
 'lightship-columbia-astoria':"OpenStreetMap's coordinate for the ship; the aerial picture shows her at the dock behind the museum.",
}
