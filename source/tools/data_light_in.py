# Indiana lighthouses the Atlas did not have, from the list of lighthouses in Illinois and Indiana: read from Wikipedia,
# Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Indiana', 'https://ibiblio.org/lighthouse/in.htm']

BATCH={'key':'light_in','label':'Lighthouses, Indiana','added':'2026-12-23 03:52'}

PLACES=[
N('michigan-city-east-pierhead-light','Michigan City East Pierhead Light','Michigan City','in','light','standing',41.72899,-86.91163,'exact','public','walk','','1904',
  'For 43 years Harriet Colfax kept Michigan City\'s light, and she wrote that she always trimmed and lit the lamps herself. In October 1904 the light was carried out to this new building on the pier, and she gave up her post, 80 years old and said to be the oldest keeper at work in the country. The next keeper, Thomas Armstrong, saved two men from drowning in 1916 and a boy who fell off the pier in 1917.',
  look='A white eight-sided steel tower 49 feet tall rising from a square house with a red roof. The high iron catwalk that let the keepers reach it over the waves still runs along the pier, one of the few left on the Great Lakes. On the end of the separate breakwater across the entrance is a small square beacon of 1911, white with a red band.',
  hook='Its iron catwalk still runs above the pier.',
  accn='City of Michigan City. Walk out on the pier from Washington Park; the tower is closed. Waves wash the pier in rough weather and it ices over in winter. The old lighthouse in the park is a museum.',
  links=[W('Michigan City East Light'), LF('233'), LD],
  brick='no'),

N('gary-breakwater-light','Gary Breakwater Light','Gary','in','light','standing',41.63038,-87.32035,'exact','view','boat','','1911',
  'In April 1914 an electrician from the steel mill, Sy Meredith, was out here fixing something when a storm shut him in. The life-savers from South Chicago got to the lighthouse at six in the evening but could not take him off, and had to wait beside it until daybreak; on the third try the next morning they pulled him aboard. The mill still owns the light. In 2017 it was lifted off by a crane, brought ashore to be cleaned and painted, and put back.',
  look='A round, tapering tower of red steel plates, 30 to 40 feet tall, on a long concrete wall. The first small lens is still inside, with a modern lamp above it.',
  hook='A steel lighthouse that belongs to a steel mill.',
  accn='U.S. Steel, at the end of a private wall in the Gary Works. No way in from land; look from a boat.',
  links=[LF('661'), LD],
  brick='no'),

N('buffington-harbor-breakwater-light','Buffington Harbor Breakwater Light','Gary','in','light','standing',41.64605,-87.41032,'exact','view','boat','','1926',
  'A cement company built this harbor, so of course it built the lighthouse of concrete. The Vice President of the United States, Charles Dawes, raised the flags at the opening on June 10, 1927. Later the gambling boats of Donald Trump and another developer were tied up inside, from the 1990s until the last casino here shut in 2021. The cement works sold its land to the city of Gary in 2000.',
  look='A round concrete tower 46 feet tall on an oval base, painted red and faded toward orange, at the end of a 1,200-foot wall of rock.',
  hook='A concrete lighthouse for a cement company\'s harbor.',
  accn='City of Gary, at the end of a private breakwater. The tower is closed. Seen from a boat, or a long way off from Industrial Drive.',
  links=[LF('662'), LD],
  brick='no', builder='Universal Portland Cement Company', archw='The Lighthouse Directory says the company built it'),

N('indiana-harbor-east-breakwater-light','Indiana Harbor East Breakwater Light','East Chicago','in','light','standing',41.68085,-87.44111,'exact','view','boat','','1935',
  'There is a whole family of these white steel towers of the 1930s on the Great Lakes: Port Washington in Wisconsin is its twin and Huron in Ohio is a cousin. This one marks the way in to a steel mill harbor dug from 1901 on. The keepers\' concrete and brick lighthouse of 1924 stood closer in and was pulled down in the 1980s, though its big pier is still there.',
  look='A square white Art Deco steel tower 75 feet tall with stepped edges, standing on an open concrete arch, with a green light on top in place of the lantern.',
  hook='A twin of the Port Washington light, among the steel mills.',
  accn='U.S. Coast Guard. The breakwater is inside a private industrial area, so it is seen only from a boat.',
  links=[W('Indiana Harbor East Breakwater Light'), LF('663'), LD],
  brick='no'),

N('calumet-breakwater-south-end-light','Calumet Harbor Breakwater South End Light','Hammond','in','light','standing',41.72604,-87.49336,'exact','view','boat','','1907, moved here 1937',
  'This tower spent its first thirty years on the north pier at Holland, Michigan. It was brought down the lake and lit here on June 4, 1937, at the end of a new breakwater most of a mile long. The big keepers\' lighthouse on the older wall close by is gone; in December 1928 four men were marooned in it for four days in weather below zero, and in 1995 it took 22 days to knock down.',
  look='A white steel tower 45 feet tall on four legs, closed in at the top, with a red band. It has lost its lantern and a small solar lamp sits on it.',
  hook='Thirty years at Holland, Michigan, and then a new life here.',
  accn='U.S. Coast Guard, on a breakwater that touches no land. Seen far off from Calumet Park in Chicago, better from a boat.',
  links=[LF('845'), LD],
  brick='no'),

N('lake-shafer-stone-lighthouse','Lake Shafer Stone Lighthouse','Monticello','in','light','standing',40.82298,-86.79003,'exact','view','drive','','about 1929 to the 1930s',
  'The Norway Dam made a lake here, and soon after it filled, this little lighthouse was built of rough stones on the point where Mallard Bay opens into it. The land is an inn now, and the lighthouse gives it its name.',
  look='A round tower of rubble stone, about 25 feet tall by the Lighthouse Directory\'s figure, with a small lantern and a railing, on the grass at the tip of the point.',
  hook='A homemade stone lighthouse on an Indiana reservoir.',
  accn='On the grounds of the Lighthouse Lodge, a bed and breakfast on Boxman Place; for its guests only. It can be seen from a boat on the lake. The tower is closed.',
  links=[LD, ['Lighthouse Lodge on Lake Shafer','https://www.bbonline.com/united-states/indiana/monticello/115998.html']],
  conf='mixed', brick='no'),

N('falls-park-lighthouse-pendleton','Falls Park Lighthouse','Pendleton','in','light','standing',40.00524,-85.74425,'site','public','drive','','1928',
  'A lighthouse a long way from any ship. It went up in 1928 in the pond of the town park. By the end of the century it was leaning badly; it was pulled straight and mended in 2003.',
  look='A small tapering stone tower, about 24 feet tall, in the park pond.',
  hook='A leaning lighthouse in a park pond, set straight in 2003.',
  accn='Falls Park, the town park. Look from the path round the pond.',
  links=[LD, ['Lighthouse Digest database','https://foghornpublishing.com/Digest/database/uniquelighthouse.cfm?value=3218']],
  brick='no'),
]

PIN_NOTES={
 'michigan-city-east-pierhead-light': 'OpenStreetMap position; the close aerial shows the red roof and tower near the end of the pier, with the catwalk running up to it.',
 'gary-breakwater-light': 'Position from the Lighthousefriends page; the close aerial shows the round tower and its shadow on the wall.',
 'buffington-harbor-breakwater-light': "Position from the Lighthousefriends page; the close aerial shows the tower's shadow at the end of the rock wall.",
 'indiana-harbor-east-breakwater-light': 'Position from the Lighthousefriends page; the close aerial shows the tower on its base with a long shadow.',
 'calumet-breakwater-south-end-light': 'Position from the Lighthousefriends page; the close aerial shows a round pier with a small tower on it at the end of the breakwater.',
 'lake-shafer-stone-lighthouse': "Found from the inn's street address; the close aerial shows the tower and a shadow shaped like a lighthouse on the grass at the tip of the point.",
 'falls-park-lighthouse-pendleton': 'On the only small structure standing in the park pond on the close aerial, which is taken for the lighthouse; sources say it stands on the pond.',
}
