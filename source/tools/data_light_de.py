# Delaware lighthouses the Atlas did not have, from the list of lighthouses in Delaware: read from Wikipedia, the National Register records and
# forms that open, Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Delaware', 'https://ibiblio.org/lighthouse/de.htm']

BATCH={'key':'light_de','label':'Lighthouses, Delaware','added':'2026-12-23 02:06'}

PLACES=[
N('marcus-hook-rear-range-light','Marcus Hook Rear Range Light','Bellefonte','de','light','standing',39.76224,-75.50320,'exact','view','drive','','1919-1920',
  'A concrete giant in a street of houses, once called the highest light on the Atlantic coast. It was cast in nine lifts of reinforced concrete and first shown on December 27, 1919, by one account, or in 1918 or 1920 by others. When the keeper was away tending other lights for weeks, his son Robert minded this one; thunderstorms dripped water on the bulb and knocked it out, usually in the middle of the night, and he had to climb up with a new one. It was put out in June 2019, when new lights took over.',
  look='A square, bare gray concrete tower about 100 feet tall with buttressed corners. Beside it is a two-and-a-half-story brick keeper\'s house in the Colonial Revival style, with a porch across the front, its walls laid in Flemish bond, and a brick garage and oil house behind.',
  hook='A boy had to climb it in thunderstorms to change the bulb.',
  accn='Sold by the Coast Guard in 2010; a private home, closed. The tower is plain to see from Lighthouse Road, south of Bellefonte, and from far around.',
  links=[W('Marcus Hook Range Rear Light'), NF('86b99f6b-eebd-4a4b-b1e9-4c7e4ee26548'), LF('468'), LD],
  conf='mixed', brick='some', builder='Rust Engineering Company', archw='Lighthousefriends.com, which names the Pittsburgh firm that built the tower'),

N('bellevue-rear-range-light-wilmington','Bellevue Rear Range Light','Wilmington','de','light','standing',39.72032,-75.51787,'exact','view','drive','','1909',
  'A lighthouse beaten by a rubbish heap. It was built in 1909 to line ships up at the mouth of the Christina River, and lost its keeper in the 1930s. One of its keepers, William Johnson, was said never to have taken a day of his fifteen days\' leave. The city\'s landfill grew up around it until, about 2001, the hill of trash threatened to hide the light from the ships. A new tower was put up elsewhere and this one was left where it stood.',
  look='A black iron skeleton tower, 104 feet tall, with a stair tube up the middle and a small lantern, standing at the foot of the landfill. The Lighthouse Directory calls it abandoned and going to pieces.',
  hook='The landfill grew taller than the lighthouse.',
  accn='The Coast Guard owns the tower and the Delaware Solid Waste Authority runs the land. Visits used to be allowed through the landfill and Lighthousefriends.com says they no longer are; the Lighthouse Directory says to ask at the landfill gate. It can be seen from the I-495 bridge over the Christina River.',
  links=[W('Bellevue Range Rear Light'), NF('069946ab-ca1a-4d6f-beb9-e536d0953d36'), LF('467'), LD],
  brick='no', arch='US Lighthouse Board', archw='National Register record, which names the Lighthouse Board as designer'),

N('new-castle-front-range-keepers-house','New Castle Front Range Keeper\'s House','New Castle','de','light','traces',39.64255,-75.59535,'exact','view','drive','','1876',
  'Two lights were lit here on November 15, 1876, to keep ships off Bulkhead Shoal. In his log for February 1877 the front keeper, Alexander Jarrell, wrote up the steamship Ontario, which ran aground and had to be freed days later by ice boats, and also complained that there was no manure to be had in New Castle for his garden. The wooden light tower was torn down in the 1960s. The couple who had rented the house in the war bought it at auction in 1953 for $5,000, and it stayed in their family.',
  look='The keeper\'s house, much added to, with a brick oil house, an old well and a privy, on the river bank behind an industrial yard. The rear light\'s house, half a mile inland, was burned down on purpose by the fire company in 1982.',
  hook='A keeper\'s log about an ice-bound steamer, and no manure to be had.',
  accn='A private home reached through an industrial site at the east end of Grantham Lane; closed. Do not go in without leave. It can be seen from the river.',
  links=[LF('881'), W('New Castle Range Front Light'), LD],
  brick='some'),

N('baker-rear-range-light-port-penn','Baker Rear Range Light','Port Penn','de','light','standing',39.54086,-75.56986,'exact','view','drive','','1896; moved here 1904-1906',
  'The last of its kind, by the Lighthouse Directory: a three-sided range tower. It stood first in the village of Port Penn and was shifted up to the edge of the marsh when the ship channel moved. Hannah Hill kept it burning while her husband, the keeper, lay ill, climbing the tower and walking a mile every night and morning. In 1923 he had spent two hours freeing a man stuck in the marsh mud. The light was moved to a new post in the river in 2016.',
  look='A black iron tower, triangular in plan, about 110 feet tall, in open marsh beside the mouth of St. Georges Creek. The lamp used to be hauled up and let down again into a lamp house at the foot. Its first keeper\'s house and brick oil house are still at the north end of Congress Street in Port Penn, as a private home.',
  hook='The keeper\'s wife walked the marsh twice a day to keep it lit.',
  accn='Owned by the Coast Guard; closed. It can be seen from Route 9 about 1.7 miles north of Port Penn, and from the marsh trails nearby.',
  links=[W('Baker Shoal Range Rear Light'), LF('885'), LD],
  conf='mixed', brick='no'),

N('liston-front-range-light','Liston Front Range Light','Port Penn','de','light','standing',39.48274,-75.59185,'exact','view','drive','','1908',
  'A big white house with a lantern on its roof, built as the lower light of a pair that lined up ships coming up the bay. The first light here was a makeshift one of 1904, and the house was lit on December 28, 1908. The keeper\'s son remembered that the spare rooms were kept shut in winter and so cold that the ink had to be thawed in the kitchen before a letter could be written. The keeper died here in 1943 and his wife Sophia went on tending the lamp until 1948. Later on a grandson of the first keeper bought it back.',
  look='A white wooden house with red roofs, two full stories and a hipped roof with a square watch room and lantern on top. The old Fresnel lens is still up there. The oil house is of white glazed brick.',
  hook='So cold inside that the ink froze.',
  accn='A private home in the private Bayview Beach community, sold in 2023; closed, and visitors are not welcome in the lanes. Look from Route 9 or from the river.',
  links=[LF('464'), LD],
  conf='mixed', brick='no'),

N('reedy-island-rear-range-light','Reedy Island Rear Range Light','Taylors Bridge','de','light','standing',39.40660,-75.59020,'exact','view','drive','','1910',
  'The first light here was a locomotive headlamp on a tall pole, in 1904. The iron tower was lit on July 27, 1910. Keeper Aaron Kimmey and his wife Annie eked out the pay by growing corn, lima beans, apples and pears on the grounds, and he died in her arms in 1927; his doctor put some of the blame on the lighthouse stairs. The keeper\'s house burned down on April 6, 2002, and the old barn later fell under a load of snow.',
  look='A black iron skeleton tower, 110 feet or more, with a tube for the stair and an eight-sided lantern, standing by the road in farm country with nothing left around it but footings.',
  hook='It started as a railroad headlight on a pole.',
  accn='Owned by the Coast Guard and put up for auction in June 2026. Closed. It stands right beside Route 9 at Taylors Bridge and can be seen well from the road; the fields around it are private.',
  links=[W('Reedy Island Range Rear Light'), NF('d5b3dd4e-c35a-4d20-9102-15c53fbfc504'), LF('457'), LD],
  brick='no'),

N('mispillion-lighthouse-lewes','Mispillion Lighthouse','Lewes','de','light','standing',38.77665,-75.14557,'exact','view','drive','','1873; rebuilt here 2004-2005',
  'What is left of an old lighthouse is inside a new one. The light of 1873 stood at the mouth of the Mispillion River and was called the most endangered lighthouse in the country, and on May 2, 2002, lightning struck the tower and burned the top off. The charred remains were sold, carried to Lewes and worked into a larger house built to the old plans. In 1844 a keeper of the light before it had been turned out for being "a good Whig."',
  look='A two-story house in the Carpenter Gothic manner with a square tower at one corner and a lantern on top. Much of it is new, with a big addition behind, so take it as a copy with old bones.',
  hook='Lightning finished the old one, and what was left of it went into this.',
  accn='A private home among the moved old houses of Shipcarpenter Square; look from Burton Avenue. The old site, at the river mouth north of Slaughter Beach, is now the DuPont Nature Center, and nothing of the light is left there.',
  links=[W('Mispillion Light'), NR('86002919','Mispillion Lighthouse and Beacon Tower'), LF('455'), LD],
  conf='mixed', brick='no'),

N('green-hill-light-ruins-lewes','Green Hill Light Station','Lewes','de','light','ruins',38.78970,-75.16940,'site','public','walk','','1881; closed 1919',
  'The lighthouse left for Florida. An iron tower was lit here on November 1, 1881, as the rear mark of a range into the harbor behind the Delaware Breakwater, and some 600 trees and shrubs were set out around it in 1901. The cape kept growing until the range was no use, and in 1919 the tower was taken to pieces, sent south by train and put up again in 1927 on Gasparilla Island, where it still guides ships into Boca Grande. The houses stayed behind in the marsh.',
  look='The shell of a concrete assistant keeper\'s house of 1910, a brick oil house of about 1898 and the footings of the tower, overgrown on a low rise in the Great Marsh.',
  hook='The tower was shipped to Florida; the empty house is still here.',
  accn='Owned by the City of Lewes and open ground. Go to the end of Pilottown Road, about two miles from town, and follow the old overgrown road into the trees on foot. Bad for ticks, chiggers and mosquitoes in warm weather.',
  links=[W('Delaware Breakwater Range Rear Light'), LF('884'), LD],
  brick='some'),

N('harbor-of-refuge-light-lewes','Harbor of Refuge Light','Lewes','de','light','standing',38.81452,-75.09233,'exact','view','boat','','1926',
  'It takes the full force of the sea at the end of the outer breakwater. A frame tower was swept away in September 1903, in the storm that smashed the schooner Hattie A. Marsh on these rocks and drowned the captain and four of the crew. The wooden lighthouse of 1908 was shoved two inches along its base by a storm in 1918 and two more in 1920, and was given up. This iron one, lit on November 15, 1926, has held. Its men kept their beer cold, against the rules, by hanging it in the drinking-water tank.',
  look='A white iron tower, 76 feet tall, with a black lantern on a black iron base, at the end of a mile and a half of tumbled stone.',
  hook='The sea pushed the last lighthouse here right off its footing.',
  accn='Owned by the Delaware River and Bay Lighthouse Foundation. Tours have stopped because the breakwater is unsafe, and there is talk of moving the tower ashore. Seen from the point at Cape Henlopen State Park and from the Cape May-Lewes Ferry.',
  links=[W('Harbor of Refuge Light'), LF('456'), LD],
  brick='no'),
]

PIN_NOTES={
'marcus-hook-rear-range-light':'Moved a few meters onto the square concrete tower, which stands beside its house and throws a long shadow north on the satellite picture.',
'bellevue-rear-range-light-wilmington':'The iron tower, leaning in the picture with its shadow, stands in the shallows at the pin, with a walkway to the shore; the position is the one published for the light.',
'new-castle-front-range-keepers-house':'The keeper\'s house shows at the pin on the river bank on the satellite picture, at the end of its own drive below the industrial yard.',
'baker-rear-range-light-port-penn':'The three-sided tower and its shadow show at the pin in the marsh. The position usually printed for this light is that of the newer front light, so it was not used.',
'liston-front-range-light':'The red-roofed white house shows at the pin on the river bank; the position is from the open street map.',
'reedy-island-rear-range-light':'The foot of the tower is at the pin, with its shadow running to the northeast and an old shed to the east.',
'mispillion-lighthouse-lewes':'The gray-roofed house shows at the pin just off Burton Avenue; the position is the one Lighthousefriends.com gives.',
'green-hill-light-ruins-lewes':'Published position for the station. Trees hide the ruined house from above, so the pin marks the wooded rise at the edge of the Great Marsh and not a wall.',
'harbor-of-refuge-light-lewes':'Moved about 15 meters onto the round base of the lighthouse, which shows plainly on the breakwater.',
}
