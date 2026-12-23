from data_b import N
from data_ma import W

BATCH={'key':'leads_sgwd','label':'Leads settled (Peoria, Viroqua, Haines Falls, Lebanon, Sioux City)','added':'2026-12-23 18:16'}

PLACES=[
N('rock-island-depot-peoria','Rock Island Depot and Freight House (River Station)','Peoria','il','rail','standing',40.68833,-89.59,'site','open','drive','stations','1899–1978',
  'The Chicago, Rock Island and Pacific Railroad built this two-story depot and the one-story freight house beside it on the Illinois River bank in 1899, as the end of a busy branch line into Peoria; crowds came to its opening in 1900. Its clock tower came off in 1939. The last Rock Island train, the Peoria Rocket, left in 1978, the year the buildings went on the National Register. Since then, as River Station, it has held restaurants and bars.',
  look='The depot and the low freight house on the riverfront, next to the Peoria Riverfront Museum, without the clock tower it lost in 1939. The Register calls its style Italianate. Wikipedia names the tenants as Martinis On Water Street and the Blue Duck Barbecue Tavern; interior not checked.',
  hook='The last Rock Island station in Peoria, now pouring drinks by the river.',
  accn='A privately run restaurant and bar building on the downtown riverfront (Register address 32 Liberty Street). The Blue Duck\'s own page could not be opened when this was written, so hours were not checked; street parking downtown and riverfront lots.',
  links=[W('Peoria station (Rock Island Line)'),['National Register record 78001180','https://npgallery.nps.gov/AssetDetail/NRIS/78001180']],
  brick='?',hours='?'),

N('bekkedal-tobacco-warehouse-viroqua','Bekkedal Leaf Tobacco Warehouse (Northern Wisconsin Co-op Tobacco Pool)','Viroqua','wi','industry','standing',43.5575,-90.88375,'site','view','drive','','1906',
  'Martin H. Bekkedal, a Norwegian immigrant who had become the biggest leaf tobacco dealer in western Wisconsin, built this warehouse in 1906 to plans by Parkinson and Dockendorff. It held 6,000 cases of leaf, sorted and packed in the basement and stored above. When prices fell in 1921 the area\'s growers formed the Northern Wisconsin Co-op Tobacco Pool, the first tobacco marketing co-operative in the country, and in December 1922 Bekkedal sold them the building; the 2003 Register form says it had been the Pool\'s headquarters since the 1930s.',
  look='A long cream brick warehouse, 160 feet by 48, on a rough limestone base, with dark brown brick pilasters, a corbelled cornice and curved, metal-capped parapets at both ends. The Decker Street front carries the painted sign "Northern Wisconsin Co-op Tobacco Pool" over "Leaf Tobacco", a three-leaf medallion in a brick circle, and a 1906 date block. The 2003 Register form found the scale, the sweating rooms and the old sorting room with its tin ceiling still inside. Privately owned and not open for tours (State Trunk Tour, 2026).',
  hook='Where Wisconsin\'s tobacco farmers ganged up on the dealers, in 1922.',
  accn='Private property at 504 East Decker Street (Highways 56 and 82), just east of downtown Viroqua. Look from the street; not open for tours.',
  links=[W('Northern Wisconsin Co-op Tobacco Pool Warehouse'),['National Register form 03001167','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001167.pdf'],['State Trunk Tour: Northern Wisconsin Tobacco Pool Warehouse','https://statetrunktour.com/?p=7495']],
  brick='no',bcol='buff',arch='Parkinson and Dockendorff',archw='National Register record and form 03001167 (original blueprints by Parkinson and Dockendorff, 1906); Wikipedia'),

N('the-alpine-haines-falls','The Alpine (boarding house)','Haines Falls','cat','hotel','standing',42.1960,-74.1052,'area','view','drive','hotels','c.1905–1963',
  'A Queen Anne lodging house built about 1905 on the mountain highway through Haines Falls, in the years when the Catskills filled with summer boarders. It began small and grew wings and a gambrel roof to take more lodgers, up to thirty-five guests. It was among the last boarding houses still taking guests in Haines Falls, until 1963, and went on the National Register in 2023 as one of the few left from that era.',
  look='A frame boarding house in the Queen Anne manner with added wings, a gambrel roof and a long front porch. A photograph of 2023 on Wikimedia Commons shows it standing with its clapboards bare and weathered. Present use and the interior not checked.',
  accn='Not known to be open; treat it as private and look from the road. No page of an owner was found.',
  links=[['Governor\'s announcement of 16 Register nominations, June 2023 (copy at longisland.com)','https://www.longisland.com/news/06-12-23/governor-hochul-announces-16-nominations-for-state-and-national-registers-of-historic-places.html']],
  brick='no',bcol='none'),

N('lebanon-commercial-historic-district','Lebanon Public Square (Lebanon Commercial Historic District)','Lebanon','tn','town','standing',36.20779,-86.29115,'site','public','walk','','1880s–1947',
  'Lebanon was laid out round its square in the early 1800s on what the nomination calls a Philadelphia square plan, with the corners cut out of the four blocks that meet there. A bad fire struck in 1881, and on December 30, 1898 another fire left the south-east side of the square an empty shell, so most of what stands was built or rebuilt between the mid 1880s and 1920; the last of the contributing buildings went up in 1947. The courthouse was taken off the square in 1968 and its lot became parking.',
  look='Fifty-three buildings, forty-four of them counted as historic, nearly all two-story brick shopfronts in the Italianate manner round the square and a block down College, Cumberland, Main and Market Streets. Worth finding: the old Bank of Lebanon at 100 Public Square (about 1882) and the Wilson County Bank at 151 (about 1898), whose corner doors were angled to face the square after the 1898 fire; the Bradshaw Building at 124 (about 1882); the Weir Dry Goods store at 140 (1909); and the Beaux Arts post office of 1914 at 203 East Main Street, with six Corinthian columns and a cornerstone naming the supervising architect Oscar Wenderoth and the year MCMXIII. A Confederate memorial statue stands in the middle of the square. Shops and tenants are as the 1999 form gives them, not checked since.',
  accn='Public streets and sidewalks round the square in downtown Lebanon; the old courthouse lot in the middle is parking. The shops keep their own hours.',
  links=[['National Register record 99001373','https://npgallery.nps.gov/AssetDetail/NRIS/99001373'],['National Register form 99001373','https://npgallery.nps.gov/GetAsset/10af2ac2-f5ce-477c-9e67-290e5e4c1d8c']],
  brick='some',bcol='red'),

N('fourth-street-historic-district-sioux-city','Historic Fourth Street (Fourth Street Historic District)','Sioux City','ia','town','standing',42.49417,-96.39611,'site','public','walk','','1889–c.1914',
  'Fifteen commercial blocks on two blocks of Fourth Street, between Virginia and Iowa Streets, built in Sioux City\'s boom from 1889, much of it with money from the East: the Boston Investment Company put up three of them. Eight date from 1889 to about 1897 and the rest are smaller infill up to 1914. The nomination calls it the best group of late nineteenth-century commercial buildings in the city. It went on the National Register in 1995 and is now a street of restaurants, bars and shops.',
  look='Richardsonian Romanesque fronts in rock-faced stone with terra cotta trim and arcades of round arches. Worth finding: the five-story Boston Block (1005-13 Fourth Street, 1890-91), faced in grey Ohio sandstone with two-story iron and glass shopfronts; the Krummann Block (1101-03, 1889, with its date block on the south front); the Bay State Block (1105-13, 1890); the Evans Block (1126-28, about 1890) in large blocks of Black Hills sandstone with a deep round-arched entry, built for the Northwestern National Bank; and the full quarter-block Plymouth Block at 1100-10, which has its own entry on the Atlas.',
  accn='Public streets in downtown Sioux City; the restaurants and shops keep their own hours.',
  links=[W('Fourth Street Historic District (Sioux City, Iowa)'),['National Register record 95000966','https://npgallery.nps.gov/AssetDetail/NRIS/95000966'],['National Register form 95000966','https://npgallery.nps.gov/GetAsset/5a3231fb-770e-42a8-a280-6eb81adba542']],
  brick='?',arch='Charles P. Brown; E. W. Loft',archw='National Register record 95000966 lists Charles P. Brown and E. W. Loft as architects in the district',
  apart='plymouth-block-sioux-city: the whole two-block district, of which the Plymouth Block is one building'),
]

PIN_NOTES={
 'rock-island-depot-peoria':'Wikipedia article coordinate for the station; on the aerial it falls on the railway tracks on the riverfront south-west of the Peoria Riverfront Museum, beside the low buildings by the tracks, which could not be told apart from above, so the pin marks the site.',
 'bekkedal-tobacco-warehouse-viroqua':'Wikipedia article coordinate for 504 East Decker Street; on the aerial it is on a long, narrow north-south building on the north side of Decker Street, the size the Register form gives.',
 'the-alpine-haines-falls':'The National Register list\'s point for the listing; no street address was found, so the building is not confirmed: on the aerial the point is beside a building on the north side of the highway through Haines Falls, and a 2023 photograph on Wikimedia Commons is placed at the same point.',
 'lebanon-commercial-historic-district':'Address lookup for Public Square, Lebanon: on the aerial it is the round island in the middle of the square, with the blocks of shopfronts on every side.',
 'fourth-street-historic-district-sioux-city':'Wikipedia article coordinate for the district; on the aerial it is at a street corner on Fourth Street among the old blocks.',
}
