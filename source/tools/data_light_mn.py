# Minnesota lighthouses the Atlas did not have, from the list of lighthouses in Minnesota: read from Wikipedia, the National Register
# records and forms, Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Minnesota', 'https://ibiblio.org/lighthouse/mn.htm']

BATCH={'key':'light_mn','label':'Lighthouses, Minnesota','added':'2026-12-23 03:52'}

PLACES=[
N('minnesota-point-light-ruin','Minnesota Point Light Ruin','Duluth','mn','light','ruins',46.71004,-92.02586,'site','public','hike','','1858',
  'All the first maps of Lake Superior were measured from this spot. A British navy surveyor, Henry Bayfield, picked it as his starting point in 1823, and when Minnesota got its first lighthouse, in 1858, it was built on the same place. The bricks came by ship from Cleveland. The house beside it leaked and shed its plaster within ten years, and the light was put out for good in 1885, after a newer one had been built on the pier.',
  look='The stump of a round red brick tower, about 30 feet left of the first 40, broken off at the top and standing in the pines behind a wire fence. It was once coated with white mortar. A big hollow concrete storehouse from a government buoy depot of the early 1900s stands not far off.',
  hook='The zero point of Lake Superior, in red brick.',
  accn='U.S. Army Corps of Engineers. Park by Sky Harbor Airport at the end of Minnesota Avenue and walk about a mile and a half out along the point through sand and pines. The tower is fenced and may not be entered.',
  links=[W('Minnesota Point Light'), NR('74002206'), LF('263'), LD],
  brick='yes', bcol='red', builder='R. G. Coburn; Adam Dopp', archw='Lighthousefriends.com names Coburn as the contractor and Dopp as the mason'),

N('duluth-north-pier-light','Duluth North Pier Light','Duluth','mn','light','standing',46.78093,-92.08826,'exact','public','walk','','1910',
  'On the night of April 30, 1967, three brothers named Halverson, two of them 16 and one 17, were on this pier when waves swept them off. Three Coast Guardsmen tied themselves together and went out along it to look for them. A wave took one of them, Edgar Culbertson, into the lake and he died as well; the rope broke both wrists of the man next to him. A plaque on the pier remembers him. The pier had been left dark for years before this tower was lit in 1910, even after the famous wreck of the Mataafa just outside in 1905.',
  look='A round, tapering white steel tower 37 feet tall with a black lantern at the very end of the pier, right beside the ships as they come in.',
  hook='A plaque for a man who went out after three boys.',
  accn='Owned by Rethos, a preservation group in St. Paul. Walk out on the north pier from Canal Park; the tower is closed. Keep off the pier when waves are coming over it.',
  links=[W('Duluth Harbor North Pier Light'), NR('16000340'), LF('266'), LD],
  brick='no', arch='U.S. Lighthouse Service, 11th District', archw='National Register record'),

N('duluth-south-breakwater-outer-light','Duluth South Breakwater Outer Light','Duluth','mn','light','standing',46.78007,-92.08770,'exact','public','walk','','1901',
  'Duluth has been fighting over its fog horn since 1885. The steam whistles were so loud that they were given a reflector in a box of sawdust to throw the noise out over the lake, and in one year they blew for 1,048 hours. Then in 1968 the deep two-note horn was changed for an electric beep, and people found they missed it. A club called TOOT, for "reTurn Our Old Tone", raised nearly $100,000, got the old horns from Kewaunee in Wisconsin and had them sounding again from 1995. They were taken out in 2006.',
  look='A long, low brick building with a bright red roof and a small round tower at its corner, 35 feet tall, all of it painted white over pale brick. The lantern is black.',
  hook='The town that wanted its fog horn back.',
  accn='Owned since 2025 by the Lake Superior Marine Museum Association, which hopes to open it for tours in 2027. Walk out on the south pier of the ship canal; the building is closed for now. Keep off the pier when waves are coming over it.',
  links=[W('Duluth South Breakwater Outer Light'), NR('16000341'), LF('265'), LD],
  brick='no', bcol='painted', arch='U.S. Lighthouse Service, 11th District', archw='National Register record'),

N('duluth-south-breakwater-inner-light','Duluth South Breakwater Inner Light','Duluth','mn','light','standing',46.77871,-92.09202,'exact','view','walk','','1901',
  'A captain lined this one up behind the light at the end of the pier and knew he was in the middle of the canal. Lighting it did not help everyone: the first tower here was lit on September 1, 1889, and on the 17th a ship called the India hit the end of the pier. Two men from Duluth, Steve Sola and Matt Kampf, bought the present one at auction in 2008 for $31,000.',
  look='An open iron tower about 67 feet tall, black with a white lantern, with a thin tube up the middle for the stairs, standing on the grass next to the great lift bridge. The colors were the other way round when it was new.',
  hook='Bought at auction for $31,000, beside the lift bridge.',
  accn='Privately owned and closed. It stands right by the south pier of the ship canal, where people walk past it; the old lens is in the visitor center across the canal.',
  links=[W('Duluth South Breakwater Inner Light'), NR('83000945'), LF('264'), LD],
  brick='no'),

N('two-harbors-east-breakwater-light','Two Harbors East Breakwater Light','Two Harbors','mn','light','standing',47.01063,-91.66956,'exact','public','walk','','1906, put back 1950',
  'The big ore docks need a light at the end of the wall, and this one has been taken off and put back. It was lit in August 1906 with a 1,500-pound fog bell made by a fire alarm company and wound up like a clock. In 1947 it was carried away while the breakwater was made longer, and in 1950 the same old tower was set up again on the new end. A boater can make the fog horn sound by clicking a radio five times.',
  look='A small white iron tower with open legs, a closed square room above them and an eight-sided black lantern, at the end of a long pink concrete wall.',
  hook='An iron tower that came back when the wall grew.',
  accn='U.S. Coast Guard. Walk out along the breakwater from the parking area at the end of Third Street; the tower is closed. The old brick lighthouse is on the hill behind.',
  links=[W('Two Harbors Breakwater Light'), LF('268'), LD],
  conf='mixed', brick='no'),

N('grand-marais-light-minnesota','Grand Marais Light','Grand Marais','mn','light','standing',47.74519,-90.33805,'exact','public','walk','','1922 or older',
  'Grand Marais waited nearly thirty years for its light. Congress voted the money in 1856, somebody decided it was not needed, and nothing was built until 1885. The keeper then had no house for eleven more years. Its first keeper, Joseph Mayhew, stayed until 1902. The iron tower on the pier took over from a wooden one.',
  look='A white steel tower 34 feet tall with open legs and an enclosed top, on the end of the east breakwater. The keeper\'s house of 1896 is in town.',
  hook='A small light on a wall you can walk, at the edge of the wild shore.',
  accn='U.S. Coast Guard. Park at the south end of Broadway and walk out along the breakwater; the tower is closed. The keeper\'s house of 1896 is the county history museum.',
  links=[W('Grand Marais Light'), LF('652'), LD],
  conf='mixed', brick='no'),
]

PIN_NOTES={
 'minnesota-point-light-ruin': 'OpenStreetMap position, a few metres from the one on the Lighthousefriends page; the aerial shows a gap among pines beside the trail, but the stump itself is not made out in the shade.',
 'duluth-north-pier-light': 'OpenStreetMap position; the close aerial shows the small round tower in the walled end of the pier.',
 'duluth-south-breakwater-outer-light': 'OpenStreetMap position; the close aerial shows the red-roofed building at the end of the pier with the tower at its corner.',
 'duluth-south-breakwater-inner-light': 'OpenStreetMap position; the close aerial shows the iron tower and its long shadow on the grass next to the lift bridge.',
 'two-harbors-east-breakwater-light': 'Position from the Lighthousefriends page moved three metres on the close aerial onto the tower at the end of the breakwater.',
 'grand-marais-light-minnesota': 'Position from the Lighthousefriends page moved about ten metres on the close aerial onto the white tower at the end of the breakwater.',
}
