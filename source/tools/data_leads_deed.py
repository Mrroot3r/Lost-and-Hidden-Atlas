# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: the Grand Rapids Masonic Temple (1915), the Dubuque Star Brewery (1898),
# the Milwaukee Gas Light Building (1930) and the Homer (Barn) Covered Bridge (1881) at Caldwell Pioneer Acres.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_deed','label':'Leads settled: a Grand Rapids temple, a Dubuque brewery, a Milwaukee gas tower and a bridge that was a barn','added':'2026-12-23 05:57'}

PLACES=[
N('masonic-temple-grand-rapids-mi','Masonic Temple (Grand Rapids Masonic Center)','Grand Rapids','mi','lodge','standing',42.96352,-85.66290,'site','view','walk','','1915',
  "The Masons of West Michigan opened this six-storey temple in November 1915 with a nine-day Inaugural Fair; the Grandville Avenue Record wrote that week that it had cost, furnished, over half a million dollars, and that President Wilson was to press the button that opened the fair. It still stands at 233 East Fulton Street, where a commercial listing calls it the historic Masonic Center, built in 1915, and leases offices in it.",
  look="A six-storey downtown temple of 1915 on East Fulton Street. The leasing listing speaks of its architecture inside and out and of a fine staircase; interior not checked beyond that.",
  hook="A Masonic temple that the President was to open by pressing a button from afar.",
  accn="Privately owned; offices are leased in it. See it from the public sidewalks of East Fulton Street; street parking and downtown garages nearby. No visiting hours were found.",
  links=[L('Kent County MIGenWeb: The New Grand Rapids Masonic Temple (Grandville Avenue Record, November 5, 1915)','https://kent.migenweb.org/GR/bldgs/masonictemple.html'),
         L('Grand Rapids Association of Realtors: listing at 233 East Fulton Street','https://grar.com/property/mls/22046290')],
  brick='?'),

N('dubuque-star-brewery','Dubuque Star Brewery','Dubuque','ia','industry','standing',42.49944,-90.65417,'site','view','walk','','1898–1974',
  "Joseph Rhomberg founded Dubuque Star in 1898, and Fred Rautert, a brewery architect who worked across the country, drew the plans that year: a five-storey brick brew house in the Romanesque style, a two-storey north wing for offices, rooms and a saloon, and five more buildings each with its own job, the Register nomination says; additions followed in 1935, 1946 and 1974. It shut for Prohibition, reopened after repeal in 1933, and suffered from Mississippi floods, among them the flood of 1965. It was listed on the National Register in 2007, when the City of Dubuque owned it and a winery was moving into the ground floor.",
  look="The tall brick brew house with its Romanesque detailing, a corner turret with a conical roof over the entrance, and the lower brewery buildings behind it, just north of the Ice Harbor and a short walk from the Shot Tower. What is inside today was not checked.",
  hook="A riverfront brewery that outlived Prohibition and the floods.",
  accn="Owned by the City of Dubuque when the Register nomination was written (2007); 500 East Fifth Street on the riverfront. See it from the street and the plaza in front; whether the businesses inside keep public hours was not checked.",
  links=[W('Dubuque Star Brewery'),L('National Register record 07000348','https://npgallery.nps.gov/AssetDetail/NRIS/07000348'),
         L('National Register nomination form','https://npgallery.nps.gov/GetAsset/5a24f8a7-c021-4794-8930-d27583d74583')],
  brick='?', arch='Fred Rautert', archw='National Register record 07000348 names Fred Rautert as architect; the nomination shows his original plans of 1898'),

N('milwaukee-gas-light-building','Milwaukee Gas Light Building (Wisconsin Gas Building)','Milwaukee','wi','civic','standing',43.03948,-87.90366,'exact','view','walk','','1930',
  "A stepped Art Deco office tower of 1930 by Eschweiler & Eschweiler, 20 floors and 250 feet, built for the Milwaukee Gas Light company, Wikipedia says. Its walls go from dark at the foot to light at the top, where it is crowned in Milwaukee's cream-coloured brick. In 1956 a flame-shaped weather beacon 21 feet tall was put on the roof; its colour tells the forecast. It was turned off in the energy crisis of 1973 and lit again in 1985. The building was sold in 2004 and let as offices, and went into foreclosure in 2025.",
  look="Copper panels between the windows, terracotta and leafy patterns on the front, and the gas-flame beacon on top, which is the thing to look for at night.",
  hook="A gas company tower whose flame on top tells you tomorrow's weather.",
  accn="Privately owned office building at 626 East Wisconsin Avenue; seen from the public sidewalks downtown. Street parking and garages nearby. No visiting hours.",
  links=[W('Wisconsin Gas Building')],
  brick='?', arch='Eschweiler & Eschweiler', archw='Wikipedia, Wisconsin Gas Building: "designed by architects Eschweiler & Eschweiler"'),

N('homer-barn-covered-bridge-rushville','Homer (Barn) Covered Bridge','Rushville','in','bridge','standing',39.55745,-85.48257,'area','open','walk','','1881',
  "Archibald M. Kennedy and Sons built this bridge over Mud Creek near Homer in 1881, with king-post trusses rather than the Burr arch they usually used. A flood in 1892 swept it off its piers into a field, and the farmer used it as a barn for more than a century. In 2009 the Pioneer Engineers Club of Indiana took it apart and rebuilt it over a ravine on its grounds, Caldwell Pioneer Acres, as a footbridge from the sawmill to the tractor display. The club gives its length as 65 feet; a covered-bridge listing gives 53 feet.",
  look="The rebuilt covered bridge, with the builders' name and date reproduced on it and an old painted advertisement for W. H. Moffett & Co. that survived on the timbers. The trusses are original; the foundation timbers, siding and roof are new.",
  hook="A covered bridge that floated away and spent a century as a barn.",
  accn="On the private grounds of the Pioneer Engineers Club of Indiana, Caldwell Pioneer Acres, south of Rushville. The club holds its reunion with threshing demonstrations there every August; when else the grounds are open was not checked. A covered-bridge listing gives the way in: South 200 West, then a dirt lane to a parking lot with the bridge ahead.",
  links=[L('Pioneer Engineers Club of Indiana: Covered Bridge','https://pioneerengineers.com/Projects/Bridge/CoveredBridge.html'),
         L('Pioneer Engineers Club of Indiana','https://pioneerengineers.com'),
         L('Roadtirement: the Homer Covered Bridge saga','https://roadtirement.com/tag/homer-covered-bridge'),
         L('Dale J. Travis covered bridges: Homer or Barn','https://dalejtravis.com/bridge/indiana/htm/1407009.htm')],
  conf='mixed', brick='no', bcol='none', builder='Archibald M. Kennedy and Sons', archw='Pioneer Engineers Club: "built in the 1881 by Archibald M. Kennedy and Sons over Mud Creek"',
  hours='Each August during the club\'s reunion; dates and other times not checked'),
]

PIN_NOTES={
 'masonic-temple-grand-rapids-mi':'Address point for 233 East Fulton Street; it falls on a large building on the north side of Fulton Street on the aerial.',
 'dubuque-star-brewery':'Wikipedia coordinate for the brewery; on the aerial it falls on a building with a plaza in front, by the railway and the river levee, as the nomination describes.',
 'milwaukee-gas-light-building':'Address point for 626 East Wisconsin Avenue; on the aerial it falls on a tall tower casting a long shadow.',
 'homer-barn-covered-bridge-rushville':'Position from a covered-bridge listing (N39 33.447 W85 28.954) on the club grounds; the aerial shows grass and lanes there and the bridge itself could not be told, so the pin marks the area.',
}
