# New Hampshire lighthouses the Atlas did not have, from the list of lighthouses in New Hampshire: read from Wikipedia, the National Register records,
# Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LW = ['The Lighthouse Directory: New Hampshire', 'https://ibiblio.org/lighthouse/nh.htm']

BATCH={'key':'light_nh','label':'Lighthouses, New Hampshire','added':'2026-12-23 02:06'}

PLACES=[
N('isles-of-shoals-light-white-island','Isles of Shoals Light','Rye','nhl','light','standing',42.96726,-70.62332,'exact','view','boat','','1859 or 1865; station of 1821',
  'A lighthouse on a bare rock that the sea can wash clean over. Thomas Laighton lost an election for governor, came out here as keeper in 1839 and swore he would never set foot on the mainland again, though he often did. In one March gale a bleeding sailor came to the door: he had been let down off the bow of a Russian brig that had struck the rocks, and the men in the house got the whole crew off with a line. In 1957 the keeper grew one big pumpkin, and a Coast Guard helicopter blew it into the sea.',
  look='A round white tower 58 feet tall with a black lantern, joined to the keeper\'s house by a covered walk that has been carried off by storms again and again, last in April 2007. Most accounts call it brick under a coat of stucco and date it 1859; Wikipedia says granite walls two feet thick, and 1865.',
  hook='The storms keep taking the walkway; a helicopter took the pumpkin.',
  accn='White Island State Historic Site. The state says there is no dock or safe landing and that visits have to be arranged beforehand; the tower is closed. Harbor cruises from Portsmouth go past. A group of schoolchildren, the Lighthouse Kids, got the money to save it.',
  links=[W('Isles of Shoals Light'), LF('664'), ['New Hampshire State Parks: White Island', 'https://www.nhstateparks.org/find-parks-trails/white-island-historical-site'], LW],
  conf='mixed', brick='no', bcol='painted'),

N('herrick-cove-light-lake-sunapee','Herrick Cove Light','New London','nhs','light','standing',43.41114,-72.04169,'exact','view','boat','','1893',
  'The only one of Lake Sunapee\'s three little lighthouses that is still the first one built. The Woodsum brothers, who ran steamboats here, began putting them up in the 1890s after a rival\'s steamer, the Edmund Burke, ran aground. In 2003 this one was lifted off its footing by helicopter to be mended ashore, and got a dip in the lake on the way. It came home in 2004.',
  look='A white six-sided wooden tower about 27 feet tall, standing on a new concrete base in the water. The other two on the lake, at Loon Island and Burkehaven, are copies of 1960 and 1983.',
  hook='Steamboat men built it; a helicopter gave it a ducking.',
  accn='Owned by the state and kept up by the Lake Sunapee Protective Association; closed. In the water, seen from boats and the lake cruises out of Sunapee Harbor.',
  links=[LF('665'), ['Lake Sunapee Protective Association: lighthouse history', 'https://www.lakesunapee.org/lighthouse-history'], LW],
  brick='no', builder='Woodsum brothers', archw='the Lake Sunapee Protective Association, which says the Woodsum brothers had the lighthouses built'),

N('spindle-point-tower-meredith','Spindle Point Tower','Meredith','nhl','curio','standing',43.62517,-71.44919,'site','view','boat','','1892',
  'Lake Winnipesaukee\'s only lighthouse never was one. A man named Charles Cummings put up this stone tower on the very tip of Spindle Point in 1892, and it has never been an aid to navigation. People on a local forum say he built it as a painting studio for his daughter; others there had heard it was to help sell house lots.',
  look='A stone tower about 40 feet tall at the end of a thin wooded point, with a house behind it.',
  hook='It looks like a lighthouse and may have been a painter\'s studio.',
  accn='Private and closed. Seen from the lake.',
  links=[['US Lighthouse Society archives: Spindle Point', 'https://archives.uslhs.org/places/spindle-point'], ['Winnipesaukee Forum: More on Spindle Point', 'https://www.winnipesaukee.com/forums/archive/index.php/t-7003.html'], LW],
  conf='mixed', brick='?', builder='Charles H. Cummings', archw='a local history forum, which says Cummings built it in 1892 and that his name is cut in the rock'),
]

PIN_NOTES={
'isles-of-shoals-light-white-island':'Moved a few meters to the foot of the tower\'s shadow, at the seaward end of the covered walk.',
'herrick-cove-light-lake-sunapee':'The white tower and its shadow show at the pin, in the water off the point.',
'spindle-point-tower-meredith':'Set on the building at the very tip of Spindle Point, which is where the sources put the tower; trees hide its shape from above.',
}
