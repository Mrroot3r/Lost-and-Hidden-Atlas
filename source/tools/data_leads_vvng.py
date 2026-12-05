# December 5, 2026: a "leads" session (PROMPTS.md job 3), three places from the lead queue. Sources read: Wikipedia and
# the National Register record for the Galveston federal building; Forgotten New York, Brownstoner and NYU's finding aid
# for the Navy YMCA on Sands Street; Wikipedia, the National Register record and the Cayuga County GenWeb page of Quaker
# records for the North Street meeting house. Pins looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_vvng','label':'Leads: Galveston\'s 1937 federal building, the Navy YMCA in Brooklyn and a Quaker meeting house near Aurora','added':'2026-12-05 13:50'}

def L(t,u): return [t,u]

PLACES=[
N('galveston-federal-building-1937','U.S. Post Office, Custom House and Courthouse (Galveston Federal Building)','Galveston','tx','civic','standing',29.30254,-94.79594,'exact','open','walk','','1937–',
  'Galveston\'s federal building of 1937, an eight-storey Art Deco block faced with fossil-bearing shell limestone on a granite base, designed by Alfred C. Finn and built by the Algernon Blair Construction Company. It took the place of a Romanesque post office and federal building of the early 1890s on the same ground. It was planned to be faced with brick until the local congressman and the collector of customs pressed for stone. It held the post office, customs, the federal court and other offices from the start, and still serves as the post office and the federal court for the Galveston Division.',
  look='Seven storeys rising over a two-storey wing, the front divided by flat pilasters with incised panels and carved United States shields, carved eagles over the entries, limestone blocks (mutules) under a plain cornice, and a red tile roof. Look closely at the stone: shell fossils show in it. The first-floor lobby keeps Art Deco light fixtures and ceiling reliefs. The original entrance doors and the windows have been replaced.',
  accn='A working federal building at 601 25th Street (Rosenberg Avenue): the post office lobby is open in its business hours, which could not be read when this was written; the courts and offices are behind security. Street parking downtown.',
  links=[W('Galveston United States Post Office and Courthouse'),L('National Register record (01000438)','https://npgallery.nps.gov/AssetDetail/NRIS/01000438')],
  brick='no',bcol='none',hours='?',arch='Alfred C. Finn',builder='Algernon Blair Construction Company',
  archw='Wikipedia: architect Alfred C. Finn, builder Algernon Blair Construction Co.; the National Register record names Finn, Alfred C. and Fraser, Andrew, et al.',
  lego='yes',legow='Wikipedia, from the General Services Administration\'s description: "Limestone mutules support a simple cornice."'),
N('navy-ymca-sands-street-brooklyn','Navy YMCA (China Mansion), 167 Sands Street','Brooklyn','nyc','civic','standing',40.70031,-73.98405,'exact','view','walk','','1901–1902',
  'A Beaux-Arts YMCA for sailors and marines beside the Brooklyn Navy Yard, built in 1901–1902 as the gift of Helen Miller Gould and Mrs. Russell Sage. The Brooklyn Navy YMCA, founded in 1899, was the first permanent branch of the Navy YMCA; it had a swimming pool, library and reading rooms, a gymnasium and rooms to let, and stayed open until 1964. In the 1980s it was made into apartments, now called China Mansion after the panels on its roofline. It and an electric substation are the only buildings of the old Sands Street to survive the expressway, Cadman Plaza and Farragut Houses clearances.',
  look='A large red brick and limestone building with sea-themed carving: a pair of fish over the front entrance and roundels with an anchor and with six-oared sailing ships. The arched windows at the back have been bricked up. It can also be seen from the Manhattan Bridge approach. Apartments inside.',
  accn='Private apartments: look from Sands Street. The Brooklyn Navy Yard\'s Sands Street gate is close by; York Street subway station is a few blocks west.',
  links=[L('Forgotten New York: Sands Street, Navy Yard','https://forgotten-ny.com/?p=106384'),L('NYU Special Collections: Louise Hasbrook Brooklyn Navy YMCA collection','https://findingaids.library.nyu.edu/cbh/arc_042_hasbrook_navy_yard'),L('Brownstoner: Walkabout, Brooklyn\'s YMCA, Part 2','https://www.brownstoner.com/brooklyn-life/walkabout-brook-9/')],
  brick='yes',bcol='red'),
N('north-street-friends-meetinghouse-ledyard','North Street Friends Meetinghouse','Ledyard (near Aurora and Sherwood)','cny','worship','standing',42.76152,-76.65109,'site','view','drive','','1834–',
  'A brick Greek Revival Quaker meeting house on Brick Church Road, built about 1834 for the North Street Preparative Meeting (Orthodox) after the Hicksite split had kept its members out of their old meeting house. The meeting\'s minutes say it was to be faithfully built of brick on a lot of one and a half acres, part of it set aside as a burial ground. It is listed on the National Register for its ties to abolition, the Underground Railroad and the women\'s rights movement in central New York; the Howland family attended it. It is now a private house.',
  look='A two-storey red brick meeting house with a pale lintel over its door, set back among trees on the east side of Brick Church Road, west of Sherwood. Whether the burial ground can be seen was not checked. Interior not checked.',
  accn='A private home at 2960 Brick Church Road: look from the road only, and do not go onto the lot.',
  links=[W('North Street Friends Meetinghouse'),L('National Register record (05001386)','https://npgallery.nps.gov/AssetDetail/NRIS/05001386'),L('Cayuga County GenWeb: North Street (Brick) Friends Meeting House','https://www.cayuga.nygenweb.net/friends/pg2p.html')],
  brick='yes',bcol='red'),
]

PIN_NOTES={
  'galveston-federal-building-1937':'The Wikipedia (National Register) point for 601 25th Street fell on the lawn just south of the building; moved about 37 m onto the tall red-roofed block on the aerial.',
  'navy-ymca-sands-street-brooklyn':'OpenStreetMap building mapped as apartments at 167 Sands Street, matching the address lookup.',
  'north-street-friends-meetinghouse-ledyard':'Address lookup for 2960 Brick Church Road, moved onto the gabled building in the tree-ringed lot east of the road on the leaf-off aerial. The Register list point, about 200 m north, is in a field.',
}
