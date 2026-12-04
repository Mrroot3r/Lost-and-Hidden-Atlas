# December 4, 2026: a leads session (tools/leadq.py next 12), four leads that stood up as places, in four states.
# Facts come from sources opened in this session: Wikipedia read as raw text, the National Park Service's Register record,
# the Saint Croix National Scenic Riverway's own blog page, and the Stillwater Public Library's page on the Arcola bridge.
# Red brick from the sources' words about what each is built of; '?' where none said the colour.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_qbwj','label':'Leads finished: Belmont NY, Seattle, the St. Croix and Opelousas','added':'2026-12-04 01:52'}
PLACES=[
N('belmont-free-library-ny','Belmont Literary and Historical Society Free Library','Belmont','wny','civic','standing',42.22353,-78.03568,'exact','open','walk','','1893–1904',
  'The village library of Belmont, Allegany County, built between 1893 and 1904 for the Belmont Literary and Historical Society. The Register record names N. G. Tuthill and the Rev. John Ward as its architects and gives 1893, 1904 and 1908 as its significant years. It was listed on the National Register in 2003 and is still the Belmont Free Library.',
  'A two-storey brick building on a triangular lot, with a three-storey clock tower (Wikipedia). Interior not checked.',
  'A village library on a wedge of a lot, with its own clock tower.',
  accn='At 2 Willets Avenue, run by the library itself. Its own page could not be found when this was written, so its hours were not checked. Street parking in the village (not checked on site).',
  links=[W('Belmont Literary and Historical Society Free Library'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/03000599')],
  brick='?',hours='?',arch='N. G. Tuthill; John Ward',archw='The National Park Service\'s Register record, architects: "Tuthill, N.G.; Ward, Rev. John".'),
N('pioneer-building-seattle','Pioneer Building','Seattle','wa','civic','standing',47.60222,-122.33361,'exact','view','walk','','1889–1892',
  'An office block Henry Yesler built on the corner of First Avenue and James Street, where his own house and orchard had stood. Elmer Fisher (Fisher & Clark) drew it; digging began in February 1889, work stalled for want of stone, and it went on after the Great Fire of June 1889 levelled downtown. Finished in 1892 for about $270,000, it held 185 offices, and in the Klondike rush of 1897 48 mining companies had offices here. Its tower room came down after the 1949 earthquake. With the pergola and the totem pole beside it, it is a National Historic Landmark.',
  'Seven storeys in Richardsonian Romanesque: grey Bellingham Bay sandstone on the basement and ground floor, red brick above, terra cotta ornament from Gladding, McBean, and three bays of cast iron, two of them curved. Inside, two light wells (Wikipedia); the offices are private. The Underground Tour starts in the building.',
  'The building the Great Fire made: Yesler\'s office block on the square.',
  accn='Privately owned offices on Pioneer Square, at First Avenue and James Street; seen from the square and the street. The Underground Tour, which has its own entry, starts here. Downtown street meters and pay garages (owners and fees not checked).',
  links=[W('Pioneer Building (Seattle)')],
  brick='yes',bcol='red',arch='Elmer H. Fisher',archw='Wikipedia: "designed by architect Elmer Fisher"; the drawings were by Fisher & Clark.',
  apart='seattle-underground-pioneer-square: the tour passes under several blocks and only starts in this building; this entry is the building itself.'),
N('soo-line-high-bridge','Soo Line High Bridge (Arcola High Bridge)','Stillwater Township','mn','rail','standing',45.12306,-92.74417,'site','boat','boat','','1910–1911',
  'A steel deck arch railway bridge, 184 feet above the St. Croix and 2,682 feet long, with five arches from bluff to bluff. The engineer C. A. P. Turner designed it and the American Bridge Company built it for the Wisconsin Central, to replace a low crossing with steep grades that needed helper engines. Wikipedia gives 1910 to 1911; the National Park Service says 1909 to 1911, and the Stillwater Public Library says it was finished in June 1911. The line passed to the Soo Line in 1961 and with the bridge to Wisconsin Central Ltd. in 1987.',
  'Five steel arches spanning the valley, best seen from the water. National Register, 1977.',
  'Five steel arches 184 feet over the St. Croix.',
  accn='The river is part of the Saint Croix National Scenic Riverway (National Park Service); the Park Service suggests paddling south from where the Apple River comes in to see the bridge from the water. The Stillwater Public Library says it can also be seen from the nearby Arcola Bluffs day-use area (who runs it, and its parking, not checked). Whether trains still use the bridge was not checked: treat it as a working railway and keep off the bridge and the track.',
  links=[W('Soo Line High Bridge'),L('National Park Service, Saint Croix National Scenic Riverway: An Overlooked Gem','https://www.nps.gov/sacn/blogs/an-overlooked-gem.htm'),L('Stillwater Public Library: Arcola Bridge','https://library.stillwatermn.gov/arcola-bridge/')],
  conf='mixed',brick='no',arch='C. A. P. Turner',builder='American Bridge Company',archw='Wikipedia: "designed by structural engineer C.A.P. Turner and built by the American Bridge Company"; the Stillwater Public Library says the same.'),
N('opelousas-historic-district','Opelousas Historic District (courthouse square)','Opelousas','la','town','standing',30.53361,-92.08333,'area','public','walk','','c. 1840–1939',
  'The old business centre of Opelousas, about two acres round the courthouse square, roughly bounded by Bellevue, Court, Landry and Market streets. Its 18 contributing buildings run from about 1840 to 1939 in Greek Revival, Italianate and Classical Revival, and Wikipedia calls it the best preserved historic business district in the parish. National Register, 1989.',
  'The courthouse square with its big live oaks and the Art Deco courthouse of 1939; on its northwest corner the Neoclassical old City Hall of 1932; the Old Federal Building of 1893; and a Greek Revival law office now numbered 129 West Landry Street (Wikipedia). Interiors not checked.',
  'A courthouse square of live oaks, with a century of buildings round it.',
  accn='Public streets round the courthouse square; the buildings are seen from the street. Street parking round the square (not checked on site).',
  links=[W('Opelousas Historic District')],
  brick='?'),
]
PIN_NOTES={
 'belmont-free-library-ny':'OpenStreetMap\'s point for the library, about 25 m from Wikipedia\'s coordinate; on the aerial it falls on a building in the wedge where two streets meet, as a triangular lot would.',
 'pioneer-building-seattle':'Wikipedia\'s coordinate, at the corner of First Avenue and James Street; on the aerial it falls on a corner building by the small plaza.',
 'soo-line-high-bridge':'Wikipedia\'s coordinate, on the bridge over the river; the aerial shows the arches and their shadow on the water.',
 'opelousas-historic-district':'Wikipedia\'s coordinate for the district; the pin marks the area of the courthouse square, and on the aerial it falls on the courthouse among the square\'s trees.',
}
