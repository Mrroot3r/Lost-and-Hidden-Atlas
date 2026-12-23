# Nebraska's lighthouses, all three built for show in 1939 and 1940: read from Wikipedia, the National Register forms, the Lighthouse
# Directory and the state's farm press.
from data_b import N
from data_ma import W

LD = ['The Lighthouse Directory: Nebraska', 'https://ibiblio.org/lighthouse/ne.htm']

BATCH={'key':'light_ne','label':'Lighthouses, Nebraska','added':'2026-12-23 03:52'}

PLACES=[
N('linoma-lighthouse','Linoma Lighthouse','Gretna','ne','light','standing',41.06423,-96.32088,'exact','view','drive','','1939',
  'A lighthouse on the Platte River, with a filling station in the bottom. An old sand pit halfway between Lincoln and Omaha was turned into a bathing beach in 1924, and its name is made from the two towns. The owner, Lawrence Simpson, saw a lighthouse on a holiday in the Caribbean and had one built to pull drivers off the highway. When the Second World War ended, its lamp flashed V for victory in Morse code. Gas rationing had already hurt the place, and the tower fell into decay before new owners bought it in 2010.',
  look='A white eight-sided tower about 100 feet tall by the highway, with LINOMA on it in black letters, a wide base with windows on five sides where gas was sold, and balconies at the second and tenth stories. Under the paint it is a wooden frame braced with steel cable, on a base faced with sandstone.',
  hook='A gas station disguised as a 100-foot lighthouse.',
  accn='Private property beside U.S. Highway 6, on the north bank of the Platte. Look from the highway; the beach is no longer open to the public.',
  links=[W('Linoma Beach'), ['National Register form','https://npgallery.nps.gov/GetAsset/f961a90e-ce7f-464a-846a-07c04b1d8829'], ['Omaha Exploration: Linoma Beach','https://omahaexploration.com/2023/10/30/linoma-beach'], LD],
  conf='mixed', brick='no', arch='Stanley W. Thornton', builder='Stanley W. Thornton', archw='National Register form'),

N('lake-minatare-lighthouse','Lake Minatare Lighthouse','Scottsbluff','ne','light','standing',41.93061,-103.50140,'exact','open','drive','','1937-1939',
  'A stone lighthouse on the high plains, a very long way from any sea. It was put up between 1937 and 1939 by a camp of war veterans, the older men\'s branch of the Depression work corps, on a lake made to water the farms. It never had a real light in it. The men built it as a shelter and a lookout and made it look like a lighthouse.',
  look='A round, tapering tower of rough native stone, 55 feet tall, growing out of a low stone shelter on a point in the lake. A narrow winding stair goes up to the lookout at the top.',
  hook='Built by Depression veterans on a prairie lake, and you can climb it.',
  accn='In Lake Minatare State Recreation Area, run by the Nebraska Game and Parks Commission, north-east of Scottsbluff. Open for climbing in the season; the area shuts from October 1 to mid-January to leave the wild ducks and geese in peace. A park entry permit may be needed; that was not checked.',
  hours='January 15 to September 30; daily hours not found',
  links=[W('Lake Minatare Lighthouse'), ['Nebraska Farmer','https://farmprogress.com/farm-life/western-nebraska-s-only-lighthouse'], ['Lighthouse Digest database','https://lighthousedigest.com/Digest/database/uniquelighthouse.cfm?value=1120'], ['Recreation.gov: Lake Minatare','https://www.recreation.gov/camping/gateways/78'], LD],
  brick='no', builder='Veterans Conservation Corps', archw='Wikipedia and Nebraska Farmer name the corps'),

N('harmon-park-rock-garden-lighthouse-kearney','Harmon Park Rock Garden and Lighthouse','Kearney','ne','light','standing',40.70810,-99.08950,'site','public','drive','','1936-1940',
  'In 1936 the town asked everybody to bring home a rock from their travels, and the railroad carried more in for nothing on its flat cars. Relief workers set them into a stream with eleven bridges, along with pipes, chain and broken manhole covers. Stones from the first school, the old courthouse and the city hall went in too. One rock of 8,400 pounds rolled off its sled into the stream and could not be moved, so they dug under it and left it there. The little stone lighthouse was the last touch, in 1940, and across from it is a pyramid said to hold a rock from every state.',
  look='A small stone lighthouse with a stair curling round the outside, above a winding rock garden with waterfall, ponds and islands. Look for the stones set as faces and stars. The white Art Deco bandstand of 1938, called the Sonotorium, is in the same park.',
  hook='A lighthouse in a garden built of everyone\'s vacation rocks.',
  accn='A city park, open to all. The rock garden is at the north end, between the swimming pool and the tennis courts.',
  links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/10001002'], ['National Register form','https://npgallery.nps.gov/GetAsset/228bc18d-c99e-4463-84d5-ed8782880daa'], LD],
  brick='no', builder='Works Progress Administration', archw='National Register form, for the rock garden'),
]

PIN_NOTES={
 'linoma-lighthouse': 'OpenStreetMap position; the close aerial shows the white eight-sided top and its long shadow beside the highway.',
 'lake-minatare-lighthouse': "OpenStreetMap position; the close aerial shows the building and the tower's long shadow at the end of the point.",
 'harmon-park-rock-garden-lighthouse-kearney': 'On the middle of the rock garden, which the close aerial shows between the pool and the tennis courts; the little lighthouse itself was not picked out for certain.',
}
