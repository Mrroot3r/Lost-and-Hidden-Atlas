# North Carolina lighthouses the Atlas did not have, from the list of lighthouses in North Carolina: read from Wikipedia, the National Register
# records and forms that open, Lighthousefriends.com, the Lighthouse Directory and the pages of those who run them.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LDN = ['The Lighthouse Directory: North Carolina', 'https://ibiblio.org/lighthouse/nc.htm']

BATCH={'key':'light_nc','label':'Lighthouses, North Carolina','added':'2026-12-23 03:35'}

PLACES=[
N('bald-head-light-old-baldy','Bald Head Light (Old Baldy)','Bald Head Island','nc','light','standing',33.87351,-78.00035,'exact','open','boat','','1817',
  'The oldest lighthouse standing in North Carolina. It was built in 1817 for a little under $16,000, partly with the bricks of the first tower here, which had been lit two days before Christmas in 1794. The first keeper, Henry Long, was killed in a hunting accident in 1806. Sedgwick Springs kept the present tower for thirty years.',
  look='A squat eight-sided brick tower under old stucco that has gone gray, tan and white in patches. The walls are five feet thick at the bottom, the lantern sits off to one side of the top, and 112 wooden steps go up inside.',
  hook='It was built with bricks saved from the lighthouse before it.',
  accn='Run by the Old Baldy Foundation, which opens the tower and a small museum; there is a charge. The island has no bridge: a passenger ferry goes from Southport, and the tower is five minutes\' walk from the landing.',
  hours='Spring and fall Tuesday to Saturday, 10 to 4; from after Memorial Day through the summer Monday to Saturday, 9 to 4:30; closed January and February',
  links=[['Old Baldy Foundation: visit','https://oldbaldy.org/visitus'], W('Bald Head Light'), NR('75001242','Bald Head Island Lighthouse'), LF('349'), LDN],
  conf='mixed', brick='no', bcol='maybe', builder='Daniel S. Way', archw='National Register record, which gives D.S. Way; Lighthousefriends.com calls Daniel Way the builder'),

N('cape-fear-light-station-captain-charlies','Cape Fear Light Station (Captain Charlie\'s)','Bald Head Island','nc','light','traces',33.846619,-77.965884,'site','view','boat','','1903; tower demolished 1958',
  'Charlie Swan kept the Cape Fear light from its first night in 1903 until 1933, and the three keepers\' cottages are still called Captain Charlie\'s. His helper Devaney Jennette climbed to the watch room on December 5, 1932, and was found dead there. Swan\'s son sold turtle eggs for ten cents a dozen. The 150-foot iron tower was demolished in 1958, and the man who did the job was given the great lens and sold it off a prism at a time.',
  look='Three wooden keepers\' cottages alone on the dunes. The concrete feet of the tower stand in the middle of a traffic circle nearby, with a red-brick generator house.',
  hook='Its giant lens was sold off one prism at a time.',
  accn='The cottages are let to guests, so look from the road. The island is reached by passenger ferry from Southport, and the station is at its far end, by the cape. What is left of the lens belongs to the Old Baldy Foundation.',
  links=[W('Cape Fear Light'), NR('78001931','Cape Fear Lighthouse Complex'), LF('350'), LDN],
  brick='some', bcol='red'),

N('cape-hatteras-lighthouse-buxton','Cape Hatteras Lighthouse','Buxton','nc','light','standing',35.25056,-75.52884,'exact','public','drive','','1868-1870; moved 1999',
  'The tallest brick lighthouse in the United States. By the 1990s the sea was at its feet, so between June 17 and July 9, 1999, the whole tower was slid 2,900 feet inland. Dexter Stetson built it with more than a million bricks, and it was lit on December 16, 1870; the sandstone tower of 1803 before it was then blown up. Unaka Jennette was the keeper from 1919 to 1939.',
  look='Black and white stripes, put on in 1873, wind round a tower of about 200 feet; the base is bare red brick. Two old keepers\' houses, of 1854 and 1871, stand near it.',
  hook='The whole tower was slid half a mile in twenty-three days.',
  accn='In Cape Hatteras National Seashore, off Route 12 at Buxton. The grounds are open. The tower was closed for repair in 2026 and is expected to open for climbing again in 2027; read the park\'s page before going.',
  links=[['National Park Service: hours and seasons','https://www.nps.gov/caha/planyourvisit/hours.htm'], W('Cape Hatteras Lighthouse'), NR('78000266','Cape Hatteras Light Station'), LF('356'), LDN],
  conf='mixed', brick='some', bcol='mixed', builder='Dexter Stetson', archw='Lighthousefriends.com, which names Dexter Stetson as the man in charge of the building'),

N('ocracoke-light-nc','Ocracoke Light','Ocracoke','nc','light','standing',35.10898,-75.98603,'exact','public','drive','','1823-1824',
  'The oldest lighthouse still working in North Carolina, built by Noah Porter of Massachusetts for $11,359.35. Its white coat was once mixed from an official recipe: lime, salt, whiting, glue and ground rice. When a hurricane flooded the island in 1944, Daisy Gaskill brought her baby here in a rowboat to be safe. The keeper\'s house was raised five feet in 2025 to be ready for the next one.',
  look='A stout white tower about 70 feet tall, leaning in to a small lantern, with a white keeper\'s house beside it. Under the coat it is brick.',
  hook='Its whitewash was made with ground rice.',
  accn='In Cape Hatteras National Seashore, on Lighthouse Road in Ocracoke village, with a few parking spaces. The island is reached only by ferry. The grounds are open and the tower is not climbed; the bottom is opened for a few hours in summer, so ask at the park\'s Discovery Center.',
  links=[W('Ocracoke Light'), NR('77000110','Ocracoke Light Station'), NF('0459e104-2f30-4306-a064-b4f3f7de3003'), LF('355'), LDN],
  conf='mixed', brick='no', bcol='painted', builder='Noah Porter', archw='Lighthousefriends.com, which names Noah Porter as the builder'),

N('prices-creek-front-range-light-southport','Price\'s Creek Front Range Light','Southport','nc','light','ruins',33.93609,-77.98971,'exact','view','boat','','1849-1851',
  'One of a string of small lights that the government put along the Cape Fear River before the Civil War, and the only one left standing. Its bricks were brought from England. In the Civil War the Confederates used the station to pass signals between Fort Fisher and Fort Caswell. In 1868 a man named Robert Ruark died when the stairs inside gave way under him.',
  look='A bare round brick tower 20 feet tall with a hole where the lantern was, at the water\'s edge by a factory. The other light of the pair was on the roof of the keeper\'s house, which is gone; people carted off its bricks.',
  hook='It passed signals between two Confederate forts.',
  accn='On the grounds of a factory, with no way in. The ferry between Southport and Fort Fisher goes right by it.',
  links=[W('Price Creek Light'), LF('351'), LDN],
  brick='?', builder='Wood Brothers', archw='Lighthousefriends.com, which names the Wood brothers as the contractors'),

N('roanoke-river-lighthouse-edenton','Roanoke River Lighthouse','Edenton','nc','light','standing',36.05606,-76.61089,'exact','open','drive','','1887; moved 1955, 2007 and 2012',
  'The only screwpile lighthouse in North Carolina that still looks like one. The two before it were burned in 1885 and wrecked by ice in January 1886. In the 1950s Elijah Tate bought three of these old lighthouses for ten dollars each and lost two of them trying to move them. Emmett Wiggins bought the third, sank a landing craft beneath it, pumped the water out to float it free, and lived in it from 1960 until 1995.',
  look='A white wooden house of two stories with a square lantern tower on one corner, standing on piles in the harbor.',
  hook='Bought for ten dollars, and lived in for thirty-five years.',
  accn='On the waterfront at Edenton, owned by the state and shown by guides from the Historic Edenton State Historic Site; a ticket is needed. The outside is seen at any time from the park.',
  hours='Tuesday to Saturday, 10 to 4, by Lighthousefriends.com; the Lighthouse Directory gives Monday and Wednesday to Saturday, so ask the site first',
  links=[['Edenton visitor page: 1886 Roanoke River Lighthouse','https://edentonthisweek.com/business/edentonvisitorscenter/things-do/1886-roanoke-river-lighthouse'], W('Roanoke River Light'), LF('359'), LDN],
  conf='mixed', brick='no'),

N('north-river-light-rodanthe-community-center','North River Light (Rodanthe Community Center)','Rodanthe','nc','light','standing',35.59553,-75.46851,'exact','view','drive','','1866; moved here about 1920',
  'A public hall that used to be a lighthouse. It stood on piles in the North River from December 1, 1866, until the ice of the winter of 1917 and 1918 pushed it off them. The county bought what was left in 1920, brought it down the sound to Rodanthe and made it a school, which it was until 1951.',
  look='A plain low wooden hall beside the road, much altered, with no lantern left on it.',
  hook='A lighthouse that became a school and then the village hall.',
  accn='On Myrna Peters Road, across Route 12 from the Chicamacomico Life-Saving Station. It is the community center; look from the road unless something is on.',
  links=[LF('1916'), LDN],
  brick='no'),

N('oak-island-range-rear-light-base-caswell','Oak Island Range Light, brick base','Caswell Beach','nc','light','ruins',33.89233,-78.02958,'exact','ask','walk','','1881; lights of 1849 blown up 1861',
  'Two range lights stood on this spit to bring ships in to the Cape Fear River. The brick pair of 1849 was blown up in 1861, at the start of the Civil War. A new pair went up afterwards, and from 1881 the back one stood on a brick pier ten feet high. They were given up by 1895.',
  look='A low square of brick at the edge of the marsh, behind the last houses before the old fort. The light that stood on it is gone.',
  hook='A brick block in the marsh is all that is left of two pairs of lights.',
  accn='At the edge of the marsh behind private houses, west of the gate of Fort Caswell, which is a conference center now. The marsh is marked as state land on the map of public lands, but private houses stand between it and the road and no path to it is known, so ask before you go near.',
  links=[LF('1902')],
  brick='?'),

N('harbor-island-bar-light-foundation-nc','Harbor Island Bar Light, foundation','Cedar Island','nc','light','traces',35.007425,-76.221168,'exact','view','boat','','1888; first light 1867',
  'A lighthouse on legs in the open sound. The first was built in 1867 and its place was taken by another, lit on June 10, 1888. It was given up in 1936.',
  look='A platform on old piles in the open sound, used now to carry a marker for boats.',
  hook='The house went; the legs still have a job.',
  accn='In open water off Cedar Island. Do not land. Seen by boat.',
  links=[LF('1911')],
  brick='no'),

N('laurel-point-light-foundation-nc','Laurel Point Light, foundation','Albemarle Sound','nc','light','traces',36.00187,-76.39222,'exact','view','boat','','1880',
  'The light on the south side of Albemarle Sound was first lit on January 31, 1880. Its keeper Benjamin Cox once walked through a blizzard for a day and a night.',
  look='The old platform on its legs in the sound, with a modern light on top in place of the wooden house.',
  hook='Its keeper once walked a day and a night through a blizzard.',
  accn='In open water; the working light belongs to the Coast Guard. Do not land. Seen by boat.',
  links=[LF('1913')],
  brick='no'),

N('pamlico-point-light-pilings-nc','Pamlico Point Light, pilings','Pamlico River','nc','light','traces',35.313274,-76.45579,'exact','view','boat','','1891; first light 1828',
  'A brick lighthouse was built on this point at the mouth of the Pamlico River in 1828. In 1891 a wooden one on iron legs, out in the water, took its place.',
  look='Some old piles in the water with a warning post among them.',
  hook='First a brick tower on the point, then a house on legs in the water.',
  accn='In open water at the mouth of the Pamlico River, and a danger to boats. Seen by boat.',
  links=[LF('1919')],
  brick='no'),

N('oliver-reef-light-pilings-hatteras','Oliver Reef Light, pilings','Hatteras','nc','light','traces',35.263403,-75.760352,'site','view','boat','','1874',
  'A lighthouse on legs behind Hatteras Inlet, first lit on October 1, 1874. A woman, Eulalia Simpson, was assistant keeper here from 1894 to 1896.',
  look='A few old piles in the shallow sound, where the lighthouse once stood on them.',
  hook='Eulalia Simpson helped keep this light in the 1890s.',
  accn='In Pamlico Sound, north-west of Hatteras village. Seen by boat.',
  links=[LF('1912')],
  brick='no'),
]

PIN_NOTES={
 'bald-head-light-old-baldy':'Position from Lighthousefriends.com, moved about 12 meters onto the foot of the tower, which shows with its shadow on the satellite picture.',
 'cape-fear-light-station-captain-charlies':'The position Wikipedia gives for the tower. It falls on the traffic circle where the concrete feet are; the cottages show on the dunes to the south-west.',
 'cape-hatteras-lighthouse-buxton':'Position from Lighthousefriends.com, moved about 18 meters onto the tower, which shows inside scaffolding with a long shadow on the satellite picture.',
 'ocracoke-light-nc':"OpenStreetMap's point. The white tower shows at the pin at the end of its boardwalk on the satellite picture.",
 'prices-creek-front-range-light-southport':'Position from Lighthousefriends.com. The little tower and its shadow show at the pin, on the edge of the river on the satellite picture.',
 'roanoke-river-lighthouse-edenton':"OpenStreetMap's point. The roof shows at the pin, over the water by the waterfront park.",
 'north-river-light-rodanthe-community-center':"OpenStreetMap's point. The roof of the community center shows at the pin.",
 'oak-island-range-rear-light-base-caswell':"OpenStreetMap's point for the range light, moved 2 meters. A small square outline shows at the edge of the marsh on the satellite picture and is taken for the brick base.",
 'harbor-island-bar-light-foundation-nc':"OpenStreetMap's point. The platform shows at the pin, alone in the sound on the satellite picture.",
 'laurel-point-light-foundation-nc':"OpenStreetMap's point, moved 4 meters onto the platform, which shows on the federal aerial.",
 'pamlico-point-light-pilings-nc':"OpenStreetMap's point. A small ring of piles shows at the pin on the federal aerial.",
 'oliver-reef-light-pilings-hatteras':"OpenStreetMap's point. No aerial covers this part of the sound, so it could not be seen.",
}
