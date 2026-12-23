# Pennsylvania lighthouses the Atlas did not have, from the list of lighthouses in Pennsylvania: read from Wikipedia, the National Register records,
# Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LW = ['The Lighthouse Directory: Western Pennsylvania', 'https://ibiblio.org/lighthouse/pa.htm']
LE = ['The Lighthouse Directory: Eastern Pennsylvania', 'https://ibiblio.org/lighthouse/pase.htm']

BATCH={'key':'light_pa','label':'Lighthouses, Pennsylvania','added':'2026-12-23 02:06'}

PLACES=[
N('erie-harbor-north-pier-light','Erie Harbor North Pier Light','Erie','paw','light','standing',42.15619,-80.07106,'exact','public','walk','','1857-1858; moved 1882, 1891 and 1940',
  'The one before it was knocked down by a ship. A schooner ran into the wooden beacon on this pier in 1855 or 1857, by different accounts, and this iron tower replaced it; some say it was forged in France and put together here. It has been picked up and moved three times as the pier grew. In 1913 keeper Robert Allen threw a line to one drowning swimmer and went in himself after the other, a young woman, and got a medal for it. When the steamer Tempest sank in the channel in 1918, the keepers\' wives helped haul the men out of the water.',
  look='A square, tapering iron tower, white with a black band round the middle and a black lantern, sheathed in steel plates since 1940. The Lighthouse Directory puts its height at 34 feet and knows of no other American light like it still standing.',
  hook='A ship knocked down the last one.',
  accn='On the north pier at the far end of Presque Isle State Park. Park near the Coast Guard road and walk out on the pier. The grounds are open; the tower is closed.',
  links=[W('Erie Harbor North Pier Light'), LF('292'), LW],
  conf='mixed', brick='no'),

N('erie-land-light','Erie Land Light','Erie','paw','light','standing',42.14387,-80.06223,'exact','open','walk','','1867; station of 1818',
  'The third lighthouse on this bluff, because the first two sank. The one of 1818 was among the very first the United States lit on the Great Lakes. Its replacement, of brick shipped in from Milwaukee over the objections of people in town, cracked and had to come down in 1866, and quicksand was found under it. So for this one they dug down twenty feet and laid eight layers of oak timbers first. Its lantern was carried off to Marblehead, Ohio, about 1900 and never came back; the copy put up in its place was wrecked by the wind in 2003.',
  look='A round, bare sandstone tower 49 feet tall, lined with brick, with a small stone room at its foot, a new copper-roofed lantern and the wooden keeper\'s house beside it.',
  hook='Two lighthouses sank here before this one held.',
  accn='In Lighthouse Park, open every day. The tower is opened to climb in season by the group that looks after it, with a fee; the two lists of days disagree, so check before you go.',
  hours='Tower Fri-Mon 10-5, Memorial Day to Labor Day; weekends in spring and fall',
  links=[W('Erie Land Light'), NR('78002397','Erie Land Lighthouse'), LF('289'), LW],
  conf='mixed', brick='no', stone='1867', stonew='Lighthousefriends.com, which says the year is cut above the door'),

N('presque-isle-light-erie','Presque Isle Light','Erie','paw','light','standing',42.16577,-80.11530,'exact','open','walk','','1873; tower raised 1896',
  'The first keeper, Charles Waldo, called it the loneliest place on earth. To get to town he walked a mile and a half of path and then rowed across the bay; there was no road until 1927. His wife gave birth here in 1876, the first child born on Presque Isle. A scow with 6,000 bricks for the walls had been lost in the landing. The lake then ate thirty feet of beach in two years, until a jetty was built in 1886.',
  look='A square white brick tower with a black lantern, rising out of a story-and-a-half brick house. The tower was a plain stub of 40 feet at first, was built up by 17 feet in 1896 and was painted white in 1899. The walls are five bricks thick.',
  hook='"The loneliest place on earth," said its first keeper.',
  accn='In Presque Isle State Park, on the lake side; owned by the state and shown by the Presque Isle Light Station group. There is a charge to climb the 78 steps. Published dates differ from year to year, so check before you go.',
  hours='Daily 10-5 in summer; fewer days in spring and fall',
  links=[W('Presque Isle Light'), NR('83002242','Presque Isle Light'), LF('290'), LW],
  conf='mixed', brick='?'),

N('erie-waterworks-tower-presque-isle','Erie Waterworks Tower','Erie','paw','water','standing',42.14800,-80.13000,'site','public','walk','','1906',
  'It looks like a little lighthouse and it never was one. It was a gear house: chains and wheels inside it worked the lid of a water intake for the city, in the years when Erie was fighting typhoid by reaching farther out into the lake for its water. It rusted for a long time until a local couple paid for its repair about 2017, when it was moved a short way to its present spot. In 2025 it was given a light.',
  look='A small iron tower like a toy lighthouse, by the dock and water-taxi landing on the bay side of Presque Isle.',
  hook='A lighthouse that is really a water valve.',
  accn='In the Waterworks area of Presque Isle State Park, a short way in from the entrance; open ground.',
  links=[['Erie News Now: Presque Isle\'s Waterworks tower', 'https://www.erienewsnow.com/story/47315128/spotlight-on-presque-isles-waterworks-tower'], ['HMdb: Expanding Erie', 'https://www.hmdb.org/m.asp?m=132259'], LW],
  brick='no'),

N('snug-harbor-light-conneaut-lake','Snug Harbor Light','Conneaut Lake','paw','light','standing',41.61000,-80.29720,'area','view','drive','','1924',
  'A private lighthouse on an inland lake. A man named E. H. Shartle built it in 1924, and it is a familiar sight on the shore of Conneaut Lake. It is still lit.',
  look='A round white tower about 30 feet tall among the lake cottages.',
  hook='Somebody\'s own lighthouse, still lit.',
  accn='Private and closed, among the houses on Konneyaut Trail near the southeast corner of the lake. Look from the water.',
  links=[LW],
  brick='?', builder='E. H. Shartle', archw='the Lighthouse Directory, which says E. H. Shartle built it'),

N('turtle-rock-light-philadelphia','Turtle Rock Light','Philadelphia','pae','light','standing',39.96997,-75.18982,'exact','view','walk','','1887',
  'A lighthouse on a city river. Frank Thurwanger built it in 1887 for $2,663 at the upper end of Boathouse Row, to guide boats on the Schuylkill, and it burned gas. It stood by itself for fifteen years. Then the Sedgeley Club was given leave to build here, and its architect, Arthur Brockie, wrapped a shingled clubhouse round the foot of the tower. The club is still in it.',
  look='A round tower of bare red brick with a six-sided white lantern and an eight-sided walk, rising from a shingled house on the river bank.',
  hook='A clubhouse was built around the lighthouse.',
  accn='At 15 Kelly Drive, the last of the boathouses going upstream. The Sedgeley Club owns it and it is closed except for private parties and open houses; the river path goes right past.',
  links=[W('Turtle Rock Light'), LE],
  brick='yes', bcol='red', builder='Frank Thurwanger', archw='Wikipedia, which says Frank Thurwanger constructed the lighthouse and that Arthur H. Brockie designed the house round it',
  apart='boathouse-row-philadelphia: that entry is the whole row of boathouses; this one is the lighthouse at its upper end'),
]

PIN_NOTES={
'erie-harbor-north-pier-light':'Moved about 13 meters onto the white tower at the end of the pier, which shows on the satellite picture.',
'erie-land-light':'Moved a few meters to the foot of the tower\'s long shadow in the park.',
'presque-isle-light-erie':'The white tower and the red-roofed house show at the pin, inside the fenced yard by the beach.',
'erie-waterworks-tower-presque-isle':'Set on the green beside the Waterworks dock, where the sources say it now stands; it is too small to be sure of from above, so the pin may be 30 meters or so off.',
'snug-harbor-light-conneaut-lake':'No source gives a position. The pin is only the middle of the lake shore along Konneyaut Trail; the tower was not picked out among the cottages.',
'turtle-rock-light-philadelphia':'Moved about ten meters onto the clubhouse at the upper end of Boathouse Row; the tower rises from its river side.',
}
