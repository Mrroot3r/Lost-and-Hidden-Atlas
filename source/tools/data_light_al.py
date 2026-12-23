# Alabama lighthouses the Atlas did not have, from the list of lighthouses in Alabama: read from Wikipedia, Lighthousefriends.com,
# the Lighthouse Directory and the Coast Defense Study Group's page on Fort Morgan.
from data_b import N
from data_ma import W

def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Alabama', 'https://www.ibiblio.org/lighthouse/al.htm']

BATCH={'key':'light_al','label':'Lighthouses, Alabama','added':'2026-12-23 03:52'}

PLACES=[
N('sand-island-light-dauphin-island','Sand Island Light','Dauphin Island','al','light','standing',30.18764,-88.05067,'exact','view','drive','','1873',
  'When this tower was built there was an island of more than 400 acres round it. Now there is a heap of boulders. It took the place of a taller lighthouse, only four years old, that Confederate soldiers blew up with gunpowder on February 23, 1863 because Union men were using it to spy on Fort Morgan. The light was lit on September 1, 1873. A hurricane in 1906 swept away the keepers\' house with the assistant keeper and his wife in it, and in 1919 two keepers were lost at sea trying to get back. In 2011 a new island was pumped up round the tower for six million dollars; Hurricane Isaac washed it away within a year.',
  look='A bare brick tower about 132 feet tall, tapering and streaked, rising straight from a ring of rocks in open water. The roof of the lantern has gone.',
  hook='An island of 400 acres washed away and left the lighthouse standing in the sea.',
  accn='About three miles out, in the mouth of Mobile Bay. It can be seen far off from the shore at Fort Morgan and Dauphin Island; close to only by boat. The Town of Dauphin Island owns it. The tower is closed and landing on the rocks is hard.',
  links=[W('Sand Island Light (Alabama)'), LF('649'), LD], conf='mixed', brick='?', apart='fort-morgan-gulf-shores: the lighthouse is three miles out from the fort'),

N('middle-bay-light-mobile','Middle Bay Light','Mobile Bay','al','light','standing',30.43743,-88.01127,'exact','boat','boat','','1885',
  'A six-sided wooden house on iron legs in the middle of Mobile Bay. As the piles went in, it sank seven and a half feet into the mud on September 12, 1885; more piles stopped it, and it was lit that December 1. In the summer of 1916 the keeper\'s wife had a baby out here and could not nurse it, so a milk cow was brought out and penned on the deck. The Coast Guard had leave to pull the house down in 1967. The harbor pilots objected, saying that they used it as a mark on their radar, and it was spared.',
  look='A white wooden cottage with six sides and a pointed slate roof, standing on iron piles over open water, with a red light on a pole at the top.',
  hook='The keeper kept a cow on the deck, to feed the baby.',
  accn='In the water about fourteen miles north of Fort Morgan, seen only by boat. Owned by the Alabama Historical Commission; closed, and no landing. A lighthouse lantern room and a lens are shown at the maritime museum in Mobile.',
  links=[W('Middle Bay Light'), LF('650'), LD], brick='no', arch='John Grant', archw='Wikipedia names the designer'),

N('mobile-point-light-keepers-house-fort-morgan','Mobile Point Light Keeper\'s House','Fort Morgan','al','light','standing',30.22761,-88.02460,'site','view','walk','','1872',
  'There was a lighthouse on this point before there was a fort. The first, of 1822, was so hard to find a keeper for that a soldier from the fort tended it. Guns wrecked it in the Battle of Mobile Bay in 1864. The iron one that followed, a small skeleton tower only thirty feet tall, was lit on February 15, 1873. It was taken down in the 1960s, brought back in 1991 and taken away again in 2003, and it has been lying in pieces at a foundry in Alexander City ever since, waiting for money. The keeper\'s house is what is left here, and it is the oldest building outside the walls of Fort Morgan.',
  look='A low white wooden house with a story and a half, among the old wooden Army buildings southwest of the brick fort. A plain steel tower carries the light now.',
  hook='The house is here; the lighthouse is in pieces in a foundry yard.',
  accn='In Fort Morgan State Historic Site, at the end of Alabama 180, which has an entry charge. The house is used by the site\'s staff and is seen from outside.',
  links=[W('Mobile Point Range Lights'), LF('597'), ['Coast Defense Study Group: Fort Morgan', 'https://cdsg.org/fort-morgan-mobile-bay/'], LD], conf='mixed', brick='no', apart='fort-morgan-gulf-shores: the lighthouse station, older than the fort and outside its walls'),
]

PIN_NOTES={
 'sand-island-light-dauphin-island':'At the foot of the tower on its ring of rocks, seen with its shadow on the federal aerial.',
 'middle-bay-light-mobile':'On the white six-sided roof, plain on the satellite picture.',
 'mobile-point-light-keepers-house-fort-morgan':'On a house in the group of old buildings southwest of the fort, next to the position of the lighthouse. No source read says which building is the keeper\'s house, so it may be a neighbor.',
}
