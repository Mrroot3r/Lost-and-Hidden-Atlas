# Mississippi lighthouses the Atlas did not have, from the list of lighthouses in Mississippi: read from Wikipedia, Lighthousefriends.com,
# the Lighthouse Directory and the National Park Service.
from data_b import N
from data_ma import W

def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Mississippi', 'https://www.ibiblio.org/lighthouse/ms.htm']

BATCH={'key':'light_ms','label':'Lighthouses, Mississippi','added':'2026-12-23 03:52'}

PLACES=[
N('cat-island-light-ruins-gulfport','Cat Island Light Ruins','Gulfport','ms','light','ruins',30.23087,-89.16164,'exact','boat','boat','','1871',
  'The first lighthouse on Cat Island, a brick tower of 1831, was built straight on the sand with no foundation at all. Gales and the Civil War finished it, and its bricks were carted off to prop up another lighthouse. A square wooden house on iron screw piles took its place and was lit on December 15, 1871. When the keeper, the same one-legged Dan McColl who had been sent over from Ship Island, died out here in 1904, his wife was alone with him for several days until somebody saw the white flag she had put up. The light was put out in 1937 and the empty house burned in 1961.',
  look='A square iron platform standing on its piles in shallow open water off the west end of the island. Local fishermen call it the Bird Cage.',
  hook='Fishermen call what is left of it the Bird Cage.',
  accn='In Mississippi Sound off the west end of Cat Island, about ten miles from Gulfport, by private boat only. It is on the chart as a hazard: look at it from the boat and do not climb it.',
  links=[W('Cat Island Light'), LF('1821'), LD], brick='no'),

N('ship-island-light-site-gulfport','Ship Island Light Site','Ship Island','ms','light','traces',30.21265,-88.96634,'site','public','boat','','1853 to 1972',
  'Three lighthouses have come and gone here. The brick one of 1853 was set on fire by Confederates, relit by the Union, left leaning in 1885 and lost to the water by 1901. The wooden one that followed it in 1886 was 75 feet tall, and one of its keepers, Dan McColl, had lost a leg on the railroad; when more lights were added and he would have had three towers to climb, he was sent to the light on Cat Island instead. Campers burned it down by accident in 1972. A copy that Navy Seabees built on the same foundation in 2000 was destroyed by Hurricane Katrina in 2005.',
  look='Low sand and grass near Fort Massachusetts, with the bare foundation of the wooden lighthouse. A tall steel tower of 1971 nearby carries the light now.',
  hook='One burned by soldiers, one by campers, one carried off by Katrina.',
  accn='On Ship Island in Gulf Islands National Seashore, a short walk from the brick fort. A passenger ferry runs from Gulfport from March to October; private boats may also land.',
  links=[W('Ship Island Light'), ['National Park Service: Ship Island lighthouses', 'https://www.nps.gov/guis/learn/historyculture/shipisland-lighthouses.htm'], LD], brick='no', builder='John Gardner', archw='The National Park Service names the designer and builder of the 1886 tower'),
]

PIN_NOTES={
 'cat-island-light-ruins-gulfport':'On the square platform standing in open water, seen on the federal aerial about 150 m south of the published position.',
 'ship-island-light-site-gulfport':'On a slab and debris in the grass, seen on the federal aerial within 30 m of the published position. The outline is faint from above.',
}
