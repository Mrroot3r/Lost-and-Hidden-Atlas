# Hikes to ruins east and southwest of Albany: the Shaker Trail in Pittsfield State Forest (the North Family mill sites
# and the Holy Mount Sacred Lot), Mount Greylock's Thunderbolt ski trail and its CCC shelter, the Beebe Hill fire tower
# in Austerlitz, the broken dams of Basin Pond in Lee, the CCC lookout at Raycroft in Monroe State Forest, the Old Mill
# Trail between Hinsdale and Dalton, and the Hammertown foundation on the Clam River in Sandisfield. Read from the
# managing bodies' own pages (Massachusetts DCR trail guides, NYS DEC, the Berkshire Natural Resources Council) and
# Wikipedia, with New England Ski History for the Thunderbolt.
from data_b import N
from data_ma import W

BATCH={'key':'hikeeast_rqvb','label':'Hikes to ruins east of Albany: Berkshires and Taconics','added':'2026-12-21 12:52'}

SHAKER_TH=[42.43046,-73.34069]
SHAKER_THN='Hancock Shaker Village lot on Route 20 (the Shaker Trail starts behind the Meeting House)'
SHAKER_GUIDE=['Massachusetts DCR: Shaker Trail guide (Pittsfield State Forest)','https://www.mass.gov/doc/shaker-trail-guide/download']

PLACES=[
N('shaker-trail-north-family-mills','Shaker Trail: North Family mill sites and dams','Hancock','berk','industry','ruins',42.4381,-73.3405,'area','public','hike','','before 1818–1926',
  'Along Shaker Brook above Hancock Shaker Village the Shakers dammed the stream and ran a string of mills. The state\'s trail guide lists a Low Dam built before 1818, with the dam and a riveted iron aqueduct pipe still there; mill sites below it where threshing, grist and saw mills ran before 1818, and a brick carding and fulling mill was added in 1845 and burned in 1865, never rebuilt; and a High Dam of about 1810 beside the foundations of a sawmill built after 1858, which burned in 1926. Nearby is the site of the North Family\'s dwelling, lived in from about 1821 to 1867; when the family broke up its house was moved down to the main village.',
  look='A wheel pit and a stone-lined tailrace at the mill sites, the stones of the Low Dam with its riveted iron pipe, the High Dam and the sawmill\'s foundations, and the stone footings of an old wagon bridge over the brook. The dwelling site shows nothing much: it is known from a dig of 1983.',
  hook='Shaker dams and mill pits in the woods a short walk behind the Meeting House.',
  accn='In Pittsfield State Forest (Massachusetts DCR). The Shaker Trail, marked with green triangles with a white dot, starts behind the Meeting House at Hancock Shaker Village (the village charges admission and opens April through October) or at a pull-off on US Route 20. The state guide gives 1.0 mile round trip, 65 feet of climb, for the North Family and mill sites. Dogs on a leash of 10 feet or less.',
  links=[SHAKER_GUIDE, W('Hancock Shaker Village')],
  conf=None, th=SHAKER_TH, thn=SHAKER_THN, brick='?', hours='',
  apart='hancock-shaker-village: the village is the museum below; these are its mill sites up the brook'),

N('holy-mount-sacred-lot','Holy Mount: the Shakers\' Sacred Lot and feast ground','Hancock','berk','worship','traces',42.4505,-73.3542,'area','public','hike','','1842–about 1852',
  'In the 1840s each Shaker village cleared a hilltop for outdoor worship twice a year. Holy Mount was the feast ground of the Mount Lebanon Shakers over the ridge in New York: a 45-acre Sacred Lot dedicated on May 1, 1842 and used for about ten years. The state\'s trail guide reckons the stone fences round the lot took some 350 days of men\'s labor. A spring at its southwest corner sits beside a natural amphitheater. Hancock\'s own feast ground, Mount Sinai on Shaker Mountain, is on the same trail, but nothing built is left there.',
  look='Stone fences still mark out the lot in the woods near the top of Holy Mount (1,930 feet by the guide; Wikipedia gives the summit 1,968 feet). The rest has grown back to forest.',
  hook='A walled mountaintop where the Shakers danced and sang to the open sky.',
  accn='In Pittsfield State Forest (Massachusetts DCR), on the Shaker Trail from Hancock Shaker Village or a pull-off on US Route 20. The state guide gives 4 miles round trip and 743 feet of climb to the North Family sites and Holy Mount, says part of the route is walked in reverse and its blazes may be missing, and gives the full Shaker Trail loop as 6.5 miles with 1,165 feet of climb (Wikipedia says 5 miles). Allow a few hours.',
  links=[SHAKER_GUIDE, W('Holy Mount'), W('Mount Lebanon Shaker Society')],
  conf='mixed', th=SHAKER_TH, thn=SHAKER_THN, brick='no', hours='',
  apart='mount-lebanon-shakers: the village that used this feast ground stands 2 km west, in New York'),

N('thunderbolt-ski-trail-greylock','Thunderbolt Ski Trail and its CCC shelter, Mount Greylock','Adams','berk','amuse','standing',42.63829,-73.16576,'exact','public','hike','','1934–, revived 2008',
  'The 107th Company of the Civilian Conservation Corps cut this racing trail down the east face of Mount Greylock in three months in the fall of 1934, and named it after a roller coaster at Revere Beach. There was never a lift: racers climbed the mountain to the start. In 1938 a German team came, and 7,000 people lined the trail to watch Fritz Dehmel narrowly beat Rudy Konieczny of Adams in the Eastern Downhill Championships. Twenty Adams men joined the 10th Mountain Division in the war; Konieczny was the one who did not come back, killed in April 1945. Mount Greylock\'s last international (FIS) race was in 1948, Wikipedia says; New England Ski History says the Williams College Outing Club renovated the trail in 1956 and it was neglected in the 1980s. Volunteers, the Thunderbolt Ski Runners, set about clearing it in 2008, and races came back. The CCC also built the stone Thunderbolt Shelter at the top.',
  look='A narrow, steep run through the woods, about 2,000 feet down in a mile and a half (Wikipedia says 1.6 miles, New England Ski History about 1.4 miles and a 2,175-foot drop). At the summit end stands the CCC\'s Thunderbolt Shelter, with a plaque.',
  hook='Where Adams\'s ski racers met the Nazi team, and its own hero.',
  accn='In Mount Greylock State Reservation (Massachusetts DCR). The DCR\'s trail list says the upper section of the Thunderbolt Trail is closed to hiking to control erosion: walk up from Thiel Road in Greylock Glen on its lower section (0.9 mile to the Bellows Pipe Trail) and on to the summit by the Bellows Pipe Trail (2.6 miles, rated "aggressive"). The summit and the shelter can also be reached by the summit road in its season (dates not checked).',
  links=[W('Thunderbolt Trail'), ['Massachusetts DCR: hiking trail mileages, Mount Greylock State Reservation','https://www.mass.gov/doc/hiking-trail-mileages-mount-greylock-state-reservation/download'], ['New England Ski History: CCC ski trails, Mt. Greylock','https://newenglandskihistory.com/cccskitrails/Massachusetts/mtgreylock.php'], ['Massachusetts DCR: Bradley Farm trail guide (the CCC on Greylock)','https://www.mass.gov/doc/bradley-farm-trail-mount-greylock-state-reservation/download']],
  conf='mixed', th=[42.63242,-73.13946], thn='Greylock Glen lot by Thiel Road (Thunderbolt Trail, lower end)', brick='?', hours=''),

N('beebe-hill-fire-tower','Beebe Hill fire tower','Austerlitz','hud','landmark','standing',42.3362,-73.48627,'exact','public','hike','','1928; here 1964–1987',
  'A steel fire tower that has stood on three mountains. It was first put up on Alander Mountain in the Berkshires in 1928, moved to Washburn Mountain in Columbia County (in 1933, says Wikipedia), and set up on Beebe Hill in 1964, where it watched for fires until 1987. Local people, the Forest Fire Lookout Association and the state began work to restore it in 1997.',
  look='A 60-foot steel tower with a cab, on the wooded 1,726-foot summit, with a lean-to just off the summit on the main trail. The state\'s page read in December 2026 calls it a fire tower open to the public; Wikipedia says that in late 2024 it was deemed unsafe. Check the state\'s page before you climb it.',
  hook='A fire tower that moved twice before it settled here.',
  accn='In Beebe Hill State Forest (NYS DEC, Region 4). DEC parking areas: East Hill Road off Route 22; Barrett Pond on Osmer Road; Fog Hill Road; Engle Road. About 30 miles of trails across this and Harvey Mountain State Forest; camping at least 150 feet from water, trails and roads; hunting in season.',
  links=[['NYS DEC: Beebe Hill and Harvey Mt. State Forests','https://dec.ny.gov/places/beebe-hill-and-harvey-mt-state-forests'], W('Beebe Hill State Forest')],
  conf='mixed', th=[42.33896,-73.47367], thn='State forest trail parking east of the summit', brick='no', hours=''),

N('basin-pond-dams-lee','Basin Pond: the broken dams of 1886 and 1968','Lee','berk','water','ruins',42.3020,-73.1690,'site','public','hike','','1873–1968',
  'East Lee\'s mill owners dammed the outlet of this pond in 1873 to store water for their mills. On April 20, 1886 the dam gave way: the flood destroyed 25 mills and many homes and killed seven people. In 1965 the Cromwell-Wright Company built a new 25-foot earthen dam to make a lake for a resort it sold as the "Lee Colony on the Lake". On March 24, 1968 its middle collapsed and about 12 million gallons ran down Greenwater Brook, killing two people on Cape Street. The pond has been Mud Pond and Lake Lee; beavers made the marsh that is there now.',
  look='What is left of the 1965 earthen dam, seen from a viewing platform at the end of a short spur, with the beaver marsh behind it.',
  hook='A pond that broke its dam twice, 82 years apart.',
  accn='A Berkshire Natural Resources Council reserve (left to it by N. Robert Thieriot, who bought it in 1992). Trailhead lot on Becket Road, about a third of a mile off Route 20 east of Lee. The Basin Pond Trail is 2.5 miles round trip, about 1 hour 45 minutes, with an upper and a lower fork that meet at the dam spur; some stream crossings are on stepping stones.',
  links=[['Berkshire Natural Resources Council: Basin Pond','https://bnrc.org/reserves/basin-pond']],
  conf=None, th=[42.29601,-73.16122], thn='Basin Pond trailhead, Becket Road', brick='no', hours=''),

N('raycroft-lookout-monroe','Raycroft Lookout','Monroe State Forest','pv','landmark','standing',42.68886,-72.98143,'site','public','walk','','1941',
  'A stone lookout built by the Civilian Conservation Corps in 1941 on a ledge high above the Deerfield River, in Monroe State Forest.',
  look='A low stone platform and parapet on the edge of the ledge, with the river valley below.',
  hook='A CCC stone balcony over the Deerfield gorge.',
  accn='In Monroe State Forest (Massachusetts DCR). The DCR\'s hike list: from Route 2 at Whitcomb Hill Road in Florida, follow Monroe Road 2.1 miles, turn right onto a dirt road and go about 0.2 mile under the power lines to a dirt turnaround; the trail starts in the woods there, 0.56 mile round trip. Nothing mapped at the turnaround, so no parking point is given.',
  links=[['Massachusetts DCR: Monroe State Forest hikes','https://www.mass.gov/doc/monroe-state-forest-hikes/download'], W('Monroe State Forest')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('old-mill-trail-hinsdale','Old Mill Trail: the Plunkett mills, their dam and the Crane penstock','Hinsdale','berk','industry','ruins',42.4520,-73.1292,'area','public','hike','','1772–1936',
  'The East Branch of the Housatonic drops 257 feet between Hinsdale and Dalton, and it was first turned to run a sawmill in 1772; six Hinsdale textile mills used it until the last closed in 1930. Charles H. Plunkett built the Lower Valley woolen mill here in 1851, and after 1887 the family\'s second mill made broadcloth, cassimeres and satinets with about 250 workers on shifts of about 60 hours a week, children among them as bobbin runners. In 1905 Zenas and Winthrop Crane laid a 4-foot pipe, a penstock, about a mile down the valley to turn turbines at the Renfrew Mill in Dalton and make electricity for the Crane paper mills. The mill dam that fed both burst in 1936; nobody died.',
  look='Ruins of mills along the riverbank: a narrow corner of the Lower Valley Mill\'s foundation, stone foundations, the breached dam, the open trench where the penstock lay, a big concrete penstock block and the piers that held the pipe over the river. A 1938 Oldsmobile lies up the hill. The trail ends at the 1870 stone Renfrew Mill in Dalton, now condominiums.',
  hook='A river that ran six woolen mills, then lit the currency-paper mills downstream.',
  accn='Owned by the Berkshire Natural Resources Council, which looks after the trail with the Housatonic Valley Association. Trailhead lot on Old Dalton Road, the first left off Route 8 about 0.4 mile south of the Dalton-Hinsdale line. 3 miles round trip, out and back, about 2 hours; the first part, 1.4 miles round trip, is built for wheelchairs.',
  links=[['Berkshire Natural Resources Council: Old Mill Trail','https://www.bnrc.org/reserves/old-mill-trail'], ['BNRC: Old Mill Trail guide','https://www.bnrc.org/wp-content/uploads/2021/06/OldMillTrailGuide-FINAL_web-version.pdf']],
  conf=None, th=[42.44794,-73.13054], thn='Old Mill Trail lot, Old Dalton Road', brick='?', hours=''),

N('hammertown-foundation-clam-river','Hammertown Loop foundation, Clam River reserve','Sandisfield','berk','landmark','ruins',42.1252,-73.1060,'area','public','hike','','1700s–early 1900s',
  'The hill farms of Montville and Beech Plain were cleared in the 1700s; in the 1800s tanneries and mills ran on the Clam and Farmington rivers, and sheep were the money crop until about 1840, which is why the woods are full of stone walls. Around the turn of the 1900s, the land trust says, a philanthropist helped Jewish families from Eastern Europe, living in New York, take mortgages on failed farms here. On the hill above the river the Hammertown Loop reaches the foundation of what the land trust calls "an imposing residence", with old apple trees near it that were kept for hard cider.',
  look='An intact house foundation with an enclosed, covered stone structure in the middle of the cellar, among stone walls and old wood roads. The reserve also holds traces of a mill dam, and the Wolf Pine Trail passes an old cellar hole.',
  hook='A big house\'s cellar, with a stone room inside it, on a Sandisfield hillside.',
  accn='A Berkshire Natural Resources Council reserve. Hammertown Road lot (three seasons, closed in winter): from Route 57 turn left onto Hammertown Road and go about 1.5 miles to the small lot before the Clam River bridge. The Hammertown Loop is 1.6 miles round trip, about an hour and a half: half a mile along the river, then a quarter-mile climb to the foundation. Year-round trailhead at the Town Hall Annex, 66 Sandisfield Road.',
  links=[['Berkshire Natural Resources Council: Clam River','https://bnrc.org/reserves/clam-river']],
  conf=None, th=[42.13231,-73.10567], thn='Hammertown Road lot by the Clam River bridge', brick='no', hours=''),
]
PIN_NOTES={'shaker-trail-north-family-mills': 'Put on the North Family Trail where it meets Shaker Brook (OpenStreetMap path); the aerial shows only woods, the LiDAR shows the brook with banks and an oval basin just south-west. The mill sites, dams and bridge footings are along this stretch of the brook; the exact spot of each was not seen.',
 'holy-mount-sacred-lot': 'On the Holy Mount Trail near the summit (OpenStreetMap path); woods on the aerial, and the LiDAR shows only a faint straight line that may be one of the stone fences. The lot is somewhere round the top.',
 'thunderbolt-ski-trail-greylock': 'OpenStreetMap hut "Thunderbolt Shelter"; the aerial shows a small building at the pin beside the summit parking loop, north of the war memorial tower.',
 'beebe-hill-fire-tower': 'OpenStreetMap tower "Beebe Hill Fire Tower"; the aerial shows the tower\'s small dark cab and shadow at the pin, with the lean-to just south-east.',
 'basin-pond-dams-lee': 'At the west end of the pond, where the Dam Spur Trail ends (OpenStreetMap); the LiDAR shows a broken earthen embankment across the outlet in the ring, with its long arm running south-west.',
 'raycroft-lookout-monroe': 'OpenStreetMap viewpoint "Raycroft Outlook"; the aerial shows a bare rocky clearing in the spruce at the pin.',
 'old-mill-trail-hinsdale': 'On the Old Mill Trail by the river (OpenStreetMap path); the LiDAR shows a long straight trench running north and south through the ring, which fits the open penstock trench the guide describes. The mill foundations and the dam lie along this stretch; each was not seen.',
 'hammertown-foundation-clam-river': 'On the Hammertown Loop (OpenStreetMap path) up the hill from the river; woods on the aerial and nothing clear on the LiDAR. The foundation is somewhere on this loop.'}
