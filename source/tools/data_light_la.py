# Louisiana lighthouses the Atlas did not have, from the list of lighthouses in Louisiana: read from Wikipedia, the National Register forms
# that open, Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Louisiana', 'https://ibiblio.org/lighthouse/la.htm']

BATCH={'key':'light_la','label':'Lighthouses, Louisiana','added':'2026-12-23 03:52'}

PLACES=[
N('new-canal-light-new-orleans','New Canal Light','New Orleans','la','light','standing',30.02701,-90.11327,'exact','open','drive','','1890, rebuilt 2012',
  'A white house with a light on its roof, first lit on June 2, 1890 at the lake end of a canal into New Orleans. Several of its keepers were women. Caroline Riddle was commended for saving the lens in the hurricane of 1915, and Margaret Norvell rowed out and rescued a Navy pilot who had crashed in the lake. Katrina and Rita wrecked the house in 2005 and a cold front brought it down that November. It was taken apart, and what could be saved, about half of the old material, went into a new building on taller piles that was lit on September 26, 2012. So it is a rebuilding, with a good deal of the old house in it.',
  look='A two-story white wooden house with a red roof and a square tower with a black lantern, standing on piles at the point of the harbor wall.',
  hook='Katrina knocked it down; half of the old house is in the new one.',
  accn='On Lakeshore Drive at the lake end of West End Boulevard. Run by the Pontchartrain Conservancy as a museum of the lake. The grounds are open.',
  hours='Museum tours Tue to Sat 10 am to 4 pm by one source; check first',
  links=[W('New Canal Light'), LF('340'), LD], conf='mixed', brick='no'),

N('port-pontchartrain-light-milneburg','Port Pontchartrain Light','New Orleans','la','light','standing',30.03214,-90.06221,'exact','public','walk','','1855',
  'It was built about 2,100 feet out in Lake Pontchartrain and now stands on a lawn, because the lake shore was filled in round it and the bottom eight feet or so were buried. This was the harbor of Milneburg, at the end of a railroad from the French Quarter. Margaret Norvell, who became a keeper after her husband drowned at another light in 1891, took in more than 200 people here in the storm of 1903. The light went out for good about 1929, and from 1939 the tower stood in the Pontchartrain Beach amusement park, where it was used for a time as an office.',
  look='A small brick tower painted white and shaped like a dumbbell: narrow in the middle and flared at the top, where seven feet of brickwork were added in 1880.',
  hook='A lake lighthouse that ended up on dry land in an amusement park.',
  accn='On the University of New Orleans research park, on the lake side of Lakeshore Drive at Elysian Fields Avenue. The grounds are open; the tower is closed.',
  links=[LF('807'), LD], brick='no', bcol='painted'),

N('pass-a-loutre-light-venice','Pass a l\'Outre Light','Venice','la','light','ruins',29.19014,-89.03706,'site','boat','boat','','1852, moved 1855',
  'A lighthouse that is sinking into the mud standing up. The iron tower was put up at Head of Passes in 1852, then taken apart and moved here, where it was lit in 1855 with its light 77 feet up. The delta could not hold it, and lately less than half of it has stuck out. In 1919 it was painted with black and white stripes like a barber\'s pole. Put out in 1930, it then served the Coast Guard as a lookout for rum runners until the end of Prohibition. Katrina shook the lantern loose and it fell off about 2007.',
  look='The top 40 feet or so of a round, rusty iron tower with no lantern, standing in marsh and open water. The newest aerial pictures show only water at this spot, so it may be gone.',
  hook='The tower sank straight down into the Mississippi mud.',
  accn='In the marsh of the Mississippi delta, by boat only. Owned by the US Fish and Wildlife Service. The tower is closed. Ask locally whether anything still shows before making the trip.',
  links=[W('Pass A L\'Outre Light'), LF('814'), LD], conf='mixed', brick='no'),

N('sabine-pass-lighthouse-cameron-parish','Sabine Pass Lighthouse','Johnson Bayou','la','light','standing',29.71650,-93.85018,'exact','public','drive','','1857',
  'The ground was so soft that the engineer, Danville Leadbetter, gave the tower eight fins of brick to spread its weight, and it looks like a rocket. Confederate and Union men both used it as a lookout, and men were killed in a skirmish at it on April 16, 1863. In 1886 a hurricane took the keepers\' house while they sheltered in the tower. When another storm stopped the clockwork in 1915 they turned the light by hand all night. It went dark on May 21, 1952. The iron stair fell in when Hurricane Ike came through in 2008.',
  look='An eight-sided brick tower about 75 feet tall with eight big buttresses spreading out at the foot, alone in a marsh. It was once painted white with black bands. Steel straps of 2019 hold the top together.',
  hook='A brick lighthouse shaped like a rocket.',
  accn='In the marsh on the Louisiana side of the pass. The way in is a private gated road, passable only when dry; the gate code comes from the Johnson Bayou library. The tower is closed. It can also be seen across the water from Sabine Pass Battleground in Texas.',
  links=[W('Sabine Pass Lighthouse'), LF('151'), LD], conf='mixed', brick='?', arch='Danville Leadbetter', archw='Wikipedia names the designer', builder='John Wilson'),

N('ship-shoal-light-louisiana','Ship Shoal Light','Cocodrie','la','light','standing',28.91454,-91.07113,'site','boat','boat','','1859',
  'An iron tower standing in the open Gulf, put together in Philadelphia in January 1858 and then shipped down in pieces. The keepers fell ill in 1866, and the cause was found in their drinking water: the cisterns had been painted with red lead. In 1876 they caught a shark with a watch, two buttons and a buckle inside it. The sea dug under one side and gave the tower a lean that heaps of granite could not cure. It was put out in 1965. The town of Berwick has tried for years to bring it ashore, without success.',
  look='A rusty iron skeleton about 125 feet tall on eight piles, leaning, with what is left of a round iron house for the keepers near the bottom.',
  hook='The keepers were poisoned by the paint in their water tanks.',
  accn='In open water about 34 miles southwest of Cocodrie, by boat only. Owned by the Coast Guard, abandoned and unsafe; look at it from the water. It carries warning lights so that ships do not hit it.',
  links=[W('Ship Shoal Light'), LF('816'), LD], brick='no', builder='I. P. Morris Company', archw='Lighthousefriends.com names the ironworks'),

N('south-pass-light-port-eads','South Pass Light','Port Eads','la','light','standing',29.01525,-89.16684,'exact','boat','boat','','1881',
  'The iron for this tower was meant for Trinity Shoal, out in the Gulf, where in November 1873 a storm wrecked the works and threw sixteen men into the sea, all of whom were saved. It was put up here instead and lit on August 25, 1881, by the jetties James Eads had just built to keep the river mouth open. Three lighthouses before it, from 1832 on, rotted or washed away. Katrina swept off everything else at Port Eads and left the lighthouse standing. It has been dark since about 2014.',
  look='A white iron skeleton with six sides and a black lantern, standing over the reeds beside a dock near the mouth of the Mississippi.',
  hook='Katrina took all of Port Eads except the lighthouse.',
  accn='On South Pass, about two miles from the light on the end of the jetty, and seen by boat or from the air. Owned by the Coast Guard. The tower is closed; sources disagree on whether the ground round it is open. A marina here shut in 2019.',
  links=[W('South Pass Light'), LF('812'), LD], conf='mixed', brick='no'),

N('southwest-pass-light-1873','Southwest Pass Light (1873)','Burrwood','la','light','standing',28.97183,-89.39183,'exact','boat','boat','','1873',
  'The third lighthouse at the busiest mouth of the Mississippi. It came from Ohio in pieces in December 1872 and went up on 185 piles; the lamp was lit on July 1, 1873. In 1894 a fire ran up the middle of the tower, and the keepers had it working again by June 15. Later lights took over from it, and it has been left alone in the marsh.',
  look='An open iron tower with eight sides and a cylinder up the middle, its light once 128 feet up, rising out of flat green marsh with nothing else round it.',
  hook='An iron giant left alone in the marsh at the mouth of the Mississippi.',
  accn='In marsh beside Southwest Pass. It is almost impossible to reach; it is seen from the river by boat, or from a seaplane. The owner is not known from the pages read.',
  links=[LF('841'), LD], conf='mixed', brick='no', apart='southwest-pass-light-1839: the iron tower that replaced the leaning brick one, about a mile off'),

N('southwest-pass-light-1839','Southwest Pass Light (1839)','Burrwood','la','light','ruins',28.97989,-89.38847,'exact','boat','boat','','1839',
  'The first tower here, of 1832, fell over in 1837. Its replacement, built by Leonard Hammond and Allen Dexter of Mattapoisett, Massachusetts, began to tip almost as soon as it was finished, and was soon five feet out of true. By 1850 it was standing in a foot of water. Even so it was kept in use until the iron tower was ready in 1873. A stub of it is still there.',
  look='The stump of a round brick tower, once about 65 feet tall, with no lantern, in open marsh.',
  hook='It began to lean almost as soon as it was built, and was used for more than thirty years.',
  accn='In marsh about a mile northeast of the iron tower that replaced it, and almost impossible to reach; seen from the water or from a seaplane. The owner is not known from the pages read.',
  links=[LF('832'), LD], conf='mixed', brick='?', builder='Leonard Hammond; Allen Dexter', archw='Lighthousefriends.com names the contractors', apart='southwest-pass-light-1873: the older brick tower, about a mile from the iron one'),

N('southwest-reef-light-berwick','Southwest Reef Light','Berwick','la','light','standing',29.69431,-91.21628,'exact','public','drive','','1858, moved 1987',
  'An iron lighthouse with sloping walls in the Egyptian taste, which stood in the shallow water of Atchafalaya Bay from the 1850s. For most of its working life it was painted black. It was put out on March 31, 1916, when a new channel left the reef to one side, and it rusted out there for seventy years. The town of Berwick had it lifted off its legs on October 8, 1987 and brought about 25 miles up the river, and later set it up in a park.',
  look='A square tower of iron plates, three stories tall, bright red, with walls that lean inward and a lantern on top, standing on its platform at the water\'s edge by the highway bridge.',
  hook='A bright red iron lighthouse in the Egyptian style.',
  accn='In Everett S. Berry Lighthouse Park on the river front in Berwick, just south of the bridge. The park is open and the tower is closed. Owned by the town.',
  links=[W('Southwest Reef Light'), NF('970f4cec-5811-4549-9e2f-19613f32e2fd'), LF('341'), LD], conf='mixed', brick='no'),

N('tchefuncte-river-light-madisonville','Tchefuncte River Light','Madisonville','la','light','standing',30.37963,-90.16913,'exact','view','drive','','1867',
  'The first lighthouse at the mouth of the Tchefuncte was built in 1837 and badly damaged in the Civil War. This one went up on the same foundation, with some of the same bricks, ten feet taller, and was lit on December 1, 1867. Its lantern came from the destroyed lighthouse on Cat Island in Mississippi. The last keeper left in 1939. The keeper\'s house was sold and hauled into town, where it was a doctor\'s home, a boatyard office and a camp before it went to the maritime museum in 2004.',
  look='A white tapering brick tower with a black lantern and one tall black stripe, which pilots lined up with a second light to find the channel. It stands on a spit with water on three sides.',
  hook='Built with the bricks of one ruined lighthouse and the lantern of another.',
  accn='On the lake shore south of Madisonville, reached only by boat. Seen across the river mouth from the end of Main Street, about two miles south of Highway 22. The Town of Madisonville owns it; closed. The keeper\'s house is at the Maritime Museum Louisiana in town.',
  links=[W('Tchefuncte River Range Lights'), LF('808'), LD], conf='mixed', brick='no', bcol='painted'),
]

PIN_NOTES={
 'new-canal-light-new-orleans':'On the red roof of the rebuilt lighthouse at the point, seen on the satellite picture.',
 'port-pontchartrain-light-milneburg':'On the white tower inside its ring path, seen on the satellite picture.',
 'pass-a-loutre-light-venice':'The position Lighthousefriends.com gives. Both the satellite picture and the federal aerial show open water here and no tower.',
 'sabine-pass-lighthouse-cameron-parish':'On the tower, whose eight fins show like a star on the federal aerial.',
 'ship-shoal-light-louisiana':'The position Lighthousefriends.com gives; no picture shows this water, so the tower could not be seen.',
 'south-pass-light-port-eads':'At the foot of the iron tower behind the dock, seen with its shadow on the federal aerial.',
 'southwest-pass-light-1873':'On the iron tower in the marsh, seen with its long shadow on the federal aerial.',
 'southwest-pass-light-1839':'On the round stump in the marsh, seen with its shadow on the federal aerial.',
 'southwest-reef-light-berwick':'On the red iron tower in the riverside park, seen on the satellite picture.',
 'tchefuncte-river-light-madisonville':'On the tower at the end of the spit, seen on the federal aerial.',
}
