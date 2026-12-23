# Illinois lighthouses the Atlas did not have, from the list of lighthouses in Illinois and Indiana: read from Wikipedia, the National
# Register records, Lighthousefriends.com and the Lighthouse Directory. Chicago's water cribs, which carry lights, are in it too.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Illinois', 'https://ibiblio.org/lighthouse/il.htm']

BATCH={'key':'light_il','label':'Lighthouses, Illinois','added':'2026-12-23 03:52'}

PLACES=[
N('chicago-harbor-lighthouse','Chicago Harbor Lighthouse','Chicago','il','light','standing',41.88931,-87.59062,'exact','view','boat','','1893, moved 1918',
  'The very first lighthouse in Chicago fell down before it was finished. On October 30, 1831, not long after visitors had climbed it, the 50-foot tower came crashing down, and the builder blamed quicksand. This one was finished for the world\'s fair of 1893. Its great lens had won a prize at an exhibition in Paris and was meant for Point Loma in California, but it was shown at the fair and Chicago kept it. In 1979 a magazine salesman named Stirling Bemis signed a lease to live out here.',
  look='A white iron tower 48 feet tall between two small steel buildings with bright red roofs, at the south end of the breakwater. It was moved out here in 1918, when the fog signal building and boathouse were added.',
  hook='It kept a prize lens that was meant for California.',
  accn='Owned by the City of Chicago, which has been asked to hand it back to the federal government; a friends\' group has applied for it. The lighthouse is closed. Look from the end of Navy Pier or from one of the harbor tour boats.',
  links=[W('Chicago Harbor Light'), NR('84000986'), LF('234'), ['Chicago Landmarks','https://webapps1.chicago.gov/landmarksweb/web/landmarkdetails.htm?lanId=1273'], LD],
  brick='no', arch='U.S. Lighthouse Board', archw='Wikipedia gives the Lighthouse Board as the architect'),

N('chicago-southeast-guidewall-light','Chicago Harbor Southeast Guidewall Light','Chicago','il','light','standing',41.88834,-87.60255,'exact','view','walk','','1912, moved here 1938',
  'This tower had a whole life in Wisconsin first. It was put up at Kewaunee in 1912 and stood there until the lighthouse on that pier was rebuilt in 1931. When the big lock was built at the mouth of the Chicago River, the old tower was brought down and set up at the end of the lock\'s long wall in 1938. The harbor\'s assistant keeper, Albert Van Velzen, saved a boy in August 1919 who had been under water at least eight minutes; he hooked him with a grapnel on the second throw.',
  look='A small white steel tower 30 feet tall with open legs, an enclosed upper part with a green band, and a black lantern with upright bars. The old fog bell was hung on a bracket on the lake side.',
  hook='A Wisconsin pier light that found a second job in Chicago.',
  accn='U.S. Coast Guard, at the end of the lock\'s guide wall, which is closed. The good view is from the south side of Navy Pier.',
  links=[LF('235'), LD],
  brick='no'),

N('grosse-point-light-evanston','Grosse Point Light','Evanston','il','light','standing',42.06390,-87.67602,'exact','open','drive','','1872-1874',
  'On a September night in 1860 the steamer Lady Elgin was rammed by a schooner off this shore and some 300 people died. A student from the college here, Edward Spencer, pulled seventeen of them out before he collapsed. The town begged for a lighthouse, and after the Civil War it got one. Keeper Edwin Moore lit it for about forty years and collapsed in March 1924 just after turning on the light. In the Second World War university scientists used the dark tower to test ways of seeing with infrared.',
  look='A white tower 113 feet tall with a red top, the brick covered with concrete since 1914, joined by a passage to a double house for the keepers. Two fog signal houses stand between it and the lake. The big second-order lens is still in use, the last of its size at work on the Great Lakes.',
  hook='Built because of the wreck of the Lady Elgin.',
  accn='Run by the Lighthouse Park District. The grounds are open all year; the tower and museum open for tours on summer weekend afternoons, for a fee, first come, first served, with nobody under 8 on the tower stairs. 2601 Sheridan Road; the beach lot is just north.',
  hours='grounds daily; tower tours Sat-Sun 2, 3 and 4 pm, June-September',
  links=[W('Grosse Point Light'), NR('76000707'), LF('237'), ['Grosse Point Lighthouse visitor information','https://www.grossepointlighthouse.net/visitor-information.html'], LD],
  brick='?', arch='Orlando M. Poe', archw='Wikipedia and Lighthousefriends.com say Poe drew the plans'),

N('waukegan-harbor-light','Waukegan Harbor Light','Waukegan','il','light','standing',42.36069,-87.81345,'exact','public','walk','','1889 or 1899, moved 1905',
  'Keeper John Williams lost an arm at Gettysburg and kept Waukegan\'s light until he died in 1892; his son, who was 17, had taken over the lamp when he fell ill. In December 1907 another keeper, Frederick Raether, slipped on the icy pier and drowned. In the great storm of November 1913 the assistant, Emil Tews, rowed out alone to a swamped boat and saved a steelworker. He was given a Carnegie medal for it, but by then he had quit, because the job paid only $49 a month. A fire on June 1, 1967 burned off the lantern and the fog signal house.',
  look='A plain round iron tower 35 feet tall, white with a wide green band at the top and a modern lamp where the lantern was. The keepers\' double house of red brick, from 1909, still stands back in town at Madison Street and Harbor Place.',
  hook='A one-armed keeper, a drowned keeper and a hero who quit over his pay.',
  accn='U.S. Coast Guard. Walk out along Government Pier, repaired in 2019, from the foot of Madison Street; the tower is closed. Stay off the pier in waves or ice.',
  links=[W('Waukegan Harbor Light'), LF('238'), LD],
  conf='mixed', brick='no'),

N('dunne-68th-street-cribs-chicago','68th Street and Dunne Cribs','Chicago','il','water','standing',41.78631,-87.53138,'exact','view','boat','','1892 and 1909',
  'Chicago drinks from stone islands like these, standing out in the lake where the water is clean. Men lived on them year round to keep the intakes open, with pike poles and sometimes dynamite when ice blocked them. The older one is a hexagon of concrete with a brick house on it, from 1892; the round one was added beside it in 1909. That January fire broke out in the wooden barracks of a temporary crib on the line of the new tunnel, and some 60 to 70 of the workers were burned or drowned as they tried to get away over the ice.',
  look='A six-sided island with a building in the middle and a round drum-shaped one 110 feet across beside it, joined by a red steel bridge. The lighthouse is a red skeleton tower about 50 feet tall with a silver lantern.',
  hook='Lake islands where men lived to keep Chicago\'s water running.',
  accn='Chicago Department of Water Management. No boats inside the marked zone around it. Seen far off from the shore at Jackson Park and South Shore.',
  links=[W('Water cribs in Chicago'), LF('864'), LD],
  conf='mixed', brick='?'),

N('dever-harrison-cribs-chicago','Harrison and Dever Cribs','Chicago','il','water','standing',41.91649,-87.57211,'exact','view','boat','','1900 and 1935',
  'Two water intakes side by side, named for two mayors. The older one is for Carter Harrison, but which one is not agreed: Lighthousefriends.com says the mayor who was murdered in 1893, and Wikipedia says the later mayor of the same name. The Dever crib of 1935 took over most of the work and the light. The tunnel under the old one fell in during 1998, when it was drained to be looked at, and it has not been used since. Weather forecasters still read the instruments out here.',
  look='A round stone and brick building and a second round one joined by a red steel bridge, about three miles out. The light is on a white frame tower on top of the newer one.',
  hook='Two mayors\' islands, one with a fallen tunnel beneath it.',
  accn='Chicago Department of Water Management. No boats inside the marked zone around it; seen from a boat or from the air.',
  links=[W('Water cribs in Chicago'), LF('866'), LD],
  conf='mixed', brick='?'),

N('four-mile-crib-chicago','Four Mile Crib','Chicago','il','water','standing',41.87280,-87.54553,'exact','view','boat','','1891',
  'The second of the city\'s water islands, built when the river and the shore had become too foul to drink from. It cost $472,890.93, down to the cent. Steam heat was put in in 1898 so that fewer extra men were needed to fight the ice in winter. The last crew was taken off in 1990, and it is now on the list to be pulled down.',
  look='A round stone and brick house on the water with a red six-sided iron frame tower about 30 feet tall and a silver lantern. Pictures taken from the air in 2023 show it falling to pieces.',
  hook='A crumbling Victorian house alone in Lake Michigan.',
  accn='Chicago Department of Water Management. No boats inside the marked zone around it. Seen far off from Navy Pier.',
  links=[W('Water cribs in Chicago'), LF('865'), LD],
  conf='mixed', brick='?'),

N('wilson-avenue-crib-chicago','Wilson Avenue Crib','Chicago','il','water','standing',41.96601,-87.59120,'exact','view','boat','','1915-1918',
  'When the stone house was set on its steel base out in the lake, it turned out to be leaning a foot and a half. The builders blasted away the concrete between them, put 300 jacks underneath and lifted the whole thing level, which held up the opening until May 1, 1918. It is kept only as a spare now and is on the list to be taken down.',
  look='A round fort of square-cut granite blocks 90 feet across, with a red round light tower 47 feet tall on top.',
  hook='A stone fort in the lake, straightened with 300 jacks.',
  accn='Chicago Department of Water Management. No boats inside the marked zone around it. Between two and three miles off Montrose Harbor.',
  links=[W('Water cribs in Chicago'), LF('867'), LD],
  brick='no'),
]

PIN_NOTES={
 'chicago-harbor-lighthouse': 'OpenStreetMap position moved a few metres on the close aerial onto the white tower between its two red roofs.',
 'chicago-southeast-guidewall-light': 'Position from the Lighthousefriends page; the close aerial shows the small tower and its shadow at the end of the wall.',
 'grosse-point-light-evanston': "OpenStreetMap position; the close aerial shows the top of the tower at the end of the passage from the red-roofed keepers' house.",
 'waukegan-harbor-light': 'Position from the Lighthousefriends page moved three metres onto the round tower at the end of the pier.',
 'dunne-68th-street-cribs-chicago': 'Position from the Lighthousefriends page, on the older, six-sided crib; the close aerial shows the round Dunne crib beside it and the red bridge between.',
 'dever-harrison-cribs-chicago': 'OpenStreetMap position, on the Dever crib; the government aerial shows both round buildings and the red bridge between them.',
 'four-mile-crib-chicago': 'OpenStreetMap position in open water; the aerials show only blank water or nothing there, so the pin could not be checked against a picture.',
 'wilson-avenue-crib-chicago': 'OpenStreetMap position in open water, the same as the Lighthousefriends page; the aerials show only blank water or nothing there, so the pin could not be checked against a picture.',
}
