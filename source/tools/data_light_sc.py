# South Carolina lighthouses the Atlas did not have, from the list of lighthouses in South Carolina: read from Wikipedia, the National Register
# records and forms that open, Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LDS = ['The Lighthouse Directory: South Carolina', 'https://ibiblio.org/lighthouse/sc.htm']

BATCH={'key':'light_sc','label':'Lighthouses, South Carolina','added':'2026-12-23 03:35'}

PLACES=[
N('morris-island-lighthouse-folly-beach','Morris Island Lighthouse','Folly Beach','sc','light','standing',32.69536,-79.88363,'exact','view','walk','','1873-1876',
  'In 1880 the sea was 2,700 feet away. Jetties built for Charleston harbor before 1900 turned the current, the island washed out from under it, and the water reached the tower in 1938. It now stands alone in the ocean. It was first lit on October 1, 1876. The first lighthouse here had its cornerstone laid on May 30, 1767, and Confederate troops blew up its successor in December 1861. The present one sits on more than 200 wooden piles driven into the mud.',
  look='A brick tower of about 160 feet, leaning a little, standing in open sea. Its black and white bands have worn away to brown. The foot of it was made safe between 2008 and 2010.',
  hook='It was built half a mile from the sea and now stands in it.',
  accn='Owned by the state and cared for by a group called Save the Light; closed. Seen across the water from the beach at Lighthouse Inlet Heritage Preserve, at the far end of East Ashley Avenue on Folly Beach: about half a mile on foot.',
  links=[W('Morris Island Lighthouse'), NR('82003837','Morris Island Lighthouse'), NF('1e99664c-b16f-463e-bc0f-7b2f142a1f89'), LF('333'), LDS],
  conf='mixed', brick='?'),

N('cape-romain-lighthouses-mcclellanville','Cape Romain Lighthouses','McClellanville','sc','light','standing',33.01896,-79.37367,'exact','boat','boat','','1827; 1857',
  'Two lighthouses stand together on an island in a wildlife refuge. Winslow Lewis built the short one in 1827 and it was too dim to be of much use. The tall one was built by enslaved workmen in 1857 and first lit on New Year\'s Day 1858, and it was leaning before it was finished. In April 1873 the wife of keeper Johnson was found dead at the station. Keeper Wichmann brought in the crew of a wrecked ship in July 1916.',
  look='An eight-sided brick tower of 150 feet, more than three feet out of true, with 212 iron steps. Near it is the round brick tower of 1827, a ruin, which was red once. Sources give the old one as 65 or 87 feet tall.',
  hook='The tall one leans more than three feet.',
  accn='On Lighthouse Island in the Cape Romain National Wildlife Refuge, by boat only. Visitors may walk round the towers but not go in. Trips are run about six times a year; ask at the refuge\'s Sewee center. In October 2026 the tower had scaffolding on it.',
  links=[W('Cape Romain Lighthouses'), LF('335'), LDS],
  conf='mixed', brick='?', builder='Winslow Lewis', archw='Lighthousefriends.com, which names Winslow Lewis for the tower of 1827'),

N('georgetown-light-north-island','Georgetown Light','Georgetown','sc','light','standing',33.22264,-79.18503,'exact','boat','boat','','1811-1812; raised 1867',
  'The first lighthouse on North Island was made of cypress wood and blew down in 1806. The brick one that followed was finished in 1812 and was damaged in the Civil War; it was built higher in 1867. The Charleston earthquake stopped its clock at 9:57 in the evening on August 31, 1886. An explosion in 1938 killed an assistant keeper named Ellis. In 1980 the authorities caught smugglers near it with twelve tons of marijuana.',
  look='A white round tower, 87 feet tall. A small oil house of 1890 is beside it; the keepers\' houses burned in 1968.',
  hook='Drug smugglers were caught by it in 1980 with twelve tons of marijuana.',
  accn='In the state\'s Tom Yawkey Wildlife Center on North Island, by boat only. The grounds may be walked; the tower is closed. Its lens is in the South Carolina Maritime Museum in Georgetown.',
  links=[W('Georgetown Light'), NR('74001857','Georgetown Lighthouse'), LF('336'), LDS],
  brick='no', bcol='painted'),

N('bloody-point-front-range-light-daufuskie','Bloody Point Front Range Light','Daufuskie Island','sc','light','standing',32.09716,-80.87312,'exact','open','boat','','1882-1883; moved 1899',
  'The lamp of this lighthouse was a window: it shone from a dormer in the roof of the keeper\'s house, first on April 20, 1883. The beach wore away, so in December 1899 the house was moved 4,350 feet inland. Papy Burn bought it in 1926, and in 1953 he took to making wine in the old lamp house beside it. It is said that he can still be felt about the place.',
  look='A white wooden cottage with a dormer in the roof; it was red for a time. The little lamp house where the wine was made and a brick oil house are in the yard.',
  hook='Its light shone from a dormer window, and its lamp house became a winery.',
  accn='Now a small museum and gift shop. The island is reached by ferry.',
  hours='Daily 10 to 4 except some holidays, by Lighthousefriends.com',
  links=[W('Bloody Point Range Lights'), LF('654'), LDS],
  brick='no'),

N('haig-point-rear-range-light-daufuskie','Haig Point Rear Range Light','Daufuskie Island','sc','light','standing',32.14529,-80.83654,'exact','view','boat','','1873',
  'The house stands on the foundations of an old plantation house, made of tabby, a kind of concrete with oyster shell in it. James H. Reed built it for $7,681 and it was lit on October 1, 1873. In the 1930s a guest who had been drinking fell from the tower. It was put right and lit again on October 18, 1986.',
  look='A white two-story wooden house with a square tower on top and a red roof on the lantern. The old oil house and water cistern are near it.',
  hook='A lighthouse sitting on the oyster-shell walls of a plantation house.',
  accn='In a private club community, which uses it as a guest house; no way in by land for others. It is seen from the water of Calibogue Sound.',
  links=[W('Haig Point Range Lights'), LF('653'), LDS],
  brick='no', builder='James H. Reed', archw='Lighthousefriends.com, which names James H. Reed as the contractor'),

N('parris-island-range-light-lamp-house','Parris Island Range Light, lamp house','Parris Island','sc','light','traces',32.3129,-80.6774,'site','ask','drive','','1881',
  'The oldest building on Parris Island, where the Marines train their recruits, is this shed, by one account. By day it held the lamp, a locomotive headlight, of an iron tower about 132 feet tall; at dusk the lamp was run up the tower on rails. The tower and a lower one in front guided ships into Port Royal Sound from August 1, 1881, until 1912.',
  look='A small red-brick building, repaired in 2005. The towers and the keeper\'s house are gone.',
  hook='The oldest building on a Marine base is a lighthouse\'s lamp shed.',
  accn='On the Marine Corps Recruit Depot. Everybody goes through the gate and must follow the base\'s rules for visitors, so ask the base before going.',
  links=[W('Parris Island Range Lights'), LF('868'), LDS],
  brick='yes', bcol='red'),
]

PIN_NOTES={
 'morris-island-lighthouse-folly-beach':"OpenStreetMap's point. The tower and its shadow show at the pin, with sea all round, on the federal aerial.",
 'cape-romain-lighthouses-mcclellanville':'Position from Lighthousefriends.com, moved onto the foot of the tall tower on the satellite picture. The old red tower and the brick walls of a house show about 65 meters south-west.',
 'georgetown-light-north-island':"OpenStreetMap's point, moved about 4 meters onto the white tower on the satellite picture.",
 'bloody-point-front-range-light-daufuskie':"OpenStreetMap's point. The white house shows at the pin in its clearing on the satellite picture.",
 'haig-point-rear-range-light-daufuskie':'Moved from the published position onto a building with a bit of red roof among the trees by the shore on the satellite picture; most likely the lighthouse.',
 'parris-island-range-light-lamp-house':"OpenStreetMap's point. Trees cover the ground there and the small building could not be seen.",
}
