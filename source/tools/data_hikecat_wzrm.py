# Hikes to ruins and old works in the Catskills and Ulster County, within about 90 minutes of Albany: two fire towers
# (Overlook and Tremper), the Vernooy mill wall at Vernooy Kill Falls, Joppenbergh Mountain's cement mines and ski-jump
# hill in Rosendale, the bluestone quarries on the Onteora Lake loop, the Rochester estate and Eignor farm ruins in
# Rochester Hollow, the Mulford ice house at Falling Waters and the old Princeton Ski Bowl on Bearpen Mountain. Access,
# parking and trail lengths from the pages of whoever manages the land (the state DEC, the Wallkill Valley Land Trust,
# Scenic Hudson); history from Wikipedia, those pages and the Watershed Post.
from data_b import N
from data_ma import W

def DEC(slug, t): return ['NYS DEC: ' + t, 'https://dec.ny.gov/places/' + slug]

BATCH={'key':'hikecat_wzrm','label':'Catskill and Ulster hikes to ruins','added':'2026-12-21 12:53'}

PLACES=[
N('overlook-mountain-fire-tower','Overlook Mountain fire tower and observer\'s cabin','Woodstock','cat','landmark','standing',42.08504,-74.09338,'exact','public','hike','','1927; here since 1950',
  'This 60-foot fire tower was first put up in 1927 on Gallis Hill, west of Kingston, and was moved to the top of Overlook Mountain in 1950, where observers watched for forest fires. Like the other Catskill towers it was closed for safety in 1988; Overlook\'s was the first to reopen after repairs, on June 5, 1999. It is one of the five fire towers still standing in the Catskills, at about 3,140 feet.',
  look='The tower on the summit, with a small ground cabin near its foot (the state calls it the ground cabin; when the tower cab is open or staffed was not checked). On the way up, the trail passes the concrete shell of the Overlook Mountain House at about 2,900 feet.',
  hook='A fire tower that started life on a hill outside Kingston and was carried up a mountain 23 years later.',
  accn='State Forest Preserve land, Overlook Mountain Wild Forest (NYS DEC), open all year. Park at the Overlook Mountain trailhead lot, on the right about 2 miles up Meads Mountain Road from the Woodstock village green (by Rock City Road). The Overlook Spur Trail follows the old carriage road 2.4 miles one way to the summit and tower, a steady climb of 1,370 feet, passing the hotel ruins; the state asks hikers to view those from outside. Stay on the paths: snakes have been seen, and the ledges need care. A privately owned tower stands nearby; respect private property. Groups over 20 need a permit.',
  links=[W('Overlook Mountain'), DEC('overlook-mountain-wild-forest','Overlook Mountain Wild Forest')],
  conf=None, th=[42.07115, -74.12259], thn='Overlook Mountain trailhead', brick='?', hours='',
  apart='overlook-mountain-house: the hotel ruins are a separate place about 500 m down the same trail'),

N('tremper-mountain-fire-tower','Tremper Mountain fire tower and the old bark road','Phoenicia','cat','landmark','standing',42.0744,-74.27779,'site','public','hike','','1916 or 1917',
  'The state put up this 47-foot steel lookout tower on Tremper Mountain in 1916 (the National Register listing says 1917), a ready-made tower from the Aermotor company, and extended the old bark road up the south side so observers could drive to it; the forest historian Michael Kudish calls that road the best surviving bark road in the Catskills, built to haul hemlock bark for the tanneries and later used by a bluestone quarry. The tower closed in 1970, and its observer\'s cabin and storage shed were taken away in 1977. When the state proposed removing the tower too, a local fundraising campaign saved it: it reopened in spring 2001 and was listed on the National Register that year.',
  look='The steel tower on the wooded summit (2,740 feet). Lower down, the trail follows the old road past the remains of the bluestone quarry, at about 1,495 feet on the south side; its ledges hold a rattlesnake den, so look from the trail. Two lean-tos stand along the trail, the Baldwin Memorial Lean-to among them.',
  hook='A fire tower the state wanted gone, saved by the town below it.',
  accn='State Forest Preserve land, Phoenicia–Mt. Tobias Wild Forest (NYS DEC). Park at the Mount Tremper trailhead on County Route 40 (Old Route 28) south of Phoenicia, about 10 cars. The red-marked trail (part of the Long Path) climbs about 2,000 feet in 2.75 miles to the tower. A pipe spring at 2.05 miles may be dry in drought. Camping at least 150 feet from trails and water.',
  links=[W('Mount Tremper'), W('Mount Tremper Fire Observation Station'), DEC('phoenicia-mt-tobias-wild-forest','Phoenicia–Mt. Tobias Wild Forest')],
  conf='mixed', th=[42.06601, -74.30312], thn='Mount Tremper trailhead, County Route 40', brick='no', hours=''),

N('vernooy-mill-vernooy-kill-falls','Vernooy mill wall at Vernooy Kill Falls','Town of Rochester','cat','industry','ruins',41.87249,-74.37091,'area','public','hike','','early 1700s–1809',
  'At the Upper Falls of the Vernooy Kill the stream drops about 60 feet through a run of small pools and falls. Below them, a stone wall 15 to 20 feet tall stands beside the stream: it was part of the mill complex of Cornelius Vernooy, which worked from the early 1700s until 1809.',
  look='The tall stone wall along the stream just below the falls, and the falls themselves.',
  hook='A mill wall from the early 1700s, alone in the woods below a waterfall.',
  accn='State Forest Preserve land, Sundown Wild Forest (NYS DEC). Park at the trailhead lot on Upper Cherrytown Road (from Route 209 take Cherrytown Road, then Upper Cherrytown Road). The trail climbs a steep hill on an old woods road, now a multiple-use trail, and crosses the Vernooy Kill at the falls; the blue-marked Long Path also reaches the falls from Peekamoose, about 8 miles. The state gives no length from the lot to the falls. Horses need a negative Coggins certificate.',
  links=[DEC('sundown-wild-forest','Sundown Wild Forest')],
  conf=None, th=[41.86412, -74.34588], thn='Upper Cherrytown Road trailhead', brick='no', hours=''),

N('joppenbergh-mountain','Joppenbergh Mountain cement mines and ski-jump hill','Rosendale','midh','industry','ruins',41.84583,-74.08556,'area','public','hike','','1800s–1971',
  'A hill of nearly 500 feet above Rosendale\'s Main Street, named for the town\'s founder Jacob Rutsen and mined in the late 1800s for the rock that was burned into Rosendale natural cement (dolomite, Wikipedia says; the land trust says limestone). On December 19, 1899 the mined-out mountain caved in four times, ending at 11:30 in the morning with the fall of the Black Smoke Mine; fifteen men were feared dead, but all 150 miners were outside eating lunch. From 1937 ski jumping on a hill laid out by a Norwegian designer drew crowds of thousands (one summer meet in July 1937 was jumped on borax), and after a revival in the 1960s the last competition was held in February 1971. The Open Space Institute bought the mountain in 2011 and passed it to the Wallkill Valley Land Trust.',
  look='Old mine entrances and passageways in the rock (unstable: do not enter), the summit view over the valley, and the old cement kilns of Willow Kiln Park at the foot of the mountain, where the walk starts. The north end of the Rosendale trestle rests on the mountain. Whether anything of the ski jumps is left was not checked.',
  hook='The mountain that caved in while every miner was out to lunch.',
  accn='Owned and managed by the Wallkill Valley Land Trust; free, open daily from dawn to dusk. Park at the back of the Rosendale municipal parking lot behind Main Street, by Willow Kiln Park; the trails start to the right of the park and lead to the summit. Stay on the trails: climbing, scrambling, bouldering, caving, camping and fires are not allowed, and the rock and the old mine openings are unstable. Dogs on a leash. Ticks are common.',
  links=[W('Joppenbergh Mountain'), ['Wallkill Valley Land Trust: Joppenbergh Mountain','https://wallkillvalleylt.org/joppenbergh-mtn/']],
  conf='mixed', th=[41.84488, -74.0821], thn='Rosendale municipal parking lot (Willow Kiln Park)', brick='?', hours='Daily, dawn to dusk',
  apart=['rosendale-trestle: the railroad trestle that rests on the mountain is its own place','widow-jane-mine: a different cement mine on the Snyder Estate, north of the creek']),

N('onteora-lake-bluestone-quarries','Abandoned bluestone quarries on the Onteora Lake loop','Town of Kingston','cat','industry','ruins',41.97832,-74.07284,'area','public','hike','','',
  'In the Bluestone Wild Forest, a few miles west of Kingston, the yellow-marked Onteora Lake Loop Trail winds past many abandoned bluestone quarries on its way through oak and hemlock woods to Pickerel Pond. The federal place-names file lists a Stony Hollow Quarry and Mill close by, at the lake.',
  look='Quarry pits, ledges and piles of waste slabs along the loop. Old woods roads branch off; some lead onto private land.',
  accn='State Forest Preserve land, Bluestone Wild Forest (NYS DEC), open all year. Park at the Onteora Lake parking area and hand boat launch on Route 28, about 3 miles west of Thruway exit 19 (the sign is on the right). The Onteora Lake Loop Trail (yellow) starts there; the state gives no length. Mountain bikes are allowed on marked trails. The campsite nearest the lot is closed. Do not follow old roads onto private land.',
  links=[DEC('bluestone-wild-forest','Bluestone Wild Forest')],
  conf=None, th=[41.98411, -74.08292], thn='Onteora Lake parking area, Route 28', brick='no', hours=''),

N('rochester-hollow-estate-ruins','Rochester Hollow: the Rochester estate ruins and the Eignor farm','Big Indian, Shandaken','cat','inst','ruins',42.1376,-74.443,'area','public','hike','','',
  'An old woods road with stone walls and culverts climbs Rochester Hollow toward Rose Mountain. Near its high point stands the John Burroughs monument, put up in 1921 by students of the Raymond Riordon School and rededicated in 2013 by Burroughs\'s great-granddaughter Joan Burroughs, beside a spruce plantation set out on an abandoned farm. A little more than half a mile on lie the ruins of the Rochester estate, also called Rose Camp: stone walls, a carriage garage and a small pond held by a dam, with garden irises and vinca gone wild. A red loop passes the stone foundations of the Eignor farm and a giant sugar maple at the edge of an old meadow.',
  look='Stone walls and culverts along the road, the walled Burroughs monument, the estate\'s walls, carriage garage and dammed pond, and the Eignor farm foundations on the red loop. Where exactly each stands was not checked.',
  hook='A lost mountain estate past a monument schoolboys built for John Burroughs.',
  accn='State Forest Preserve land, Shandaken Wild Forest (NYS DEC). Park at the Rochester Hollow parking area at the end of Matyas Road, 0.2 mile off Route 28 in Big Indian; the state says flood damage has left the road fit only for four-wheel-drive vehicles, and ordinary cars should not try it. The blue Colonel Rochester Trail (2.7 miles) follows the old road, with the yellow Burroughs Memorial Forest Trail (0.7 mile) and the red Eignor Farm Trail (1.4 miles) as loops off it. Hunting is allowed in season.',
  links=[DEC('shandaken-wild-forest','Shandaken Wild Forest'), ['Watershed Post: Rochester Hollow, a hidden Catskills trail (2015)','https://watershedpost.com/node/81582']],
  conf=None, th=[42.11789, -74.45179], thn='Rochester Hollow trailhead, Matyas Road', brick='?', hours=''),

N('mulford-ice-house-falling-waters','Mulford ice house ruins, Falling Waters Preserve','Glasco, Saugerties','cat','industry','ruins',42.04698,-73.93967,'area','public','walk','burned','early 1900s–1915',
  'The flat ground at the bottom of the preserve did not exist until the early 1900s, when the river was filled in to build the Mulford ice house: a huge windowless building that held up to 10,000 tons of Hudson River ice, cut each winter and shipped to New York City in the warm months. It burned in 1915. Bricks stamped "Lent" still lie on the flat; the Lent family made bricks from river clay in Glasco from about 1828, but these were most likely made in Coeymans, about 35 miles upriver.',
  look='Scattered bricks, some stamped LENT, on the riverside flat at the foot of the Father C. Jorn Trail. A threatened plant, Davis sedge, grows among the bricks: leave them where they lie.',
  hook='An ice house the size of a warehouse, burned in 1915, its bricks still stamped with their maker\'s name.',
  accn='Owned by Scenic Hudson; free, open every day from sunrise to sunset. Park at the preserve lot at 996 Dominican Lane, Glasco, and walk down the Father C. Jorn Trail to the flat by the river. Dogs on a leash.',
  links=[['Scenic Hudson: Falling Waters Preserve','https://scenichudson.org/explore-the-valley/scenic-hudson-parks/falling-waters-preserve/'], ['Scenic Hudson nature notes: Falling Waters Preserve','https://scenichudson.org/sites/default/files/naturenotes-fwp.pdf']],
  conf=None, th=[42.04872, -73.94063], thn='Falling Waters Preserve parking, Dominican Lane', brick='?', hours='Daily, sunrise to sunset'),

N('princeton-ski-bowl-bearpen-mountain','Princeton Ski Bowl remains, Bearpen Mountain','Prattsville','cat','amuse','ruins',42.27342,-74.48404,'area','public','hike','','late 1950s–1960s',
  'Bearpen Mountain carried a ski area in the late 1950s and the 1960s, first called the Princeton Ski Bowl, which used the ridge\'s northeast-facing slopes and heavy snow. It was skied "upside down": people drove a rough road to the summit and skied down. A land dispute closed it. The mountain is now Bearpen Mountain State Forest, most of it bought by the state between the 1930s and the 1950s.',
  look='Remains of the lodge and of the early rope tows in the woods around the summit. Where on the mountaintop they stand was not checked.',
  hook='A ski area where you drove to the top and skied back to the car.',
  accn='Bearpen Mountain State Forest (NYS DEC), free and open all year. There are no marked hiking trails: walk up Ski Run Road, a public forest road that is also a snowmobile trail, or the old skid trails. Park on the side of Heisinger Road (plowed in winter) without blocking the driveway at its end; the way in starts about 50 feet before the end of the road, on the left, at a steel gate. Hunting is allowed in season.',
  links=[W('Bearpen Mountain'), DEC('bearpen-mountain-state-forest','Bearpen Mountain State Forest')],
  conf=None, th=[42.283542, -74.462056], thn='Heisinger Road, gate to Ski Run Road', brick='?', hours=''),
]

PIN_NOTES={
'overlook-mountain-fire-tower':'OpenStreetMap point for the Overlook Mountain Fire Tower; the aerial shows a small clearing on the summit with the tower and cabin at the ring. The trailhead is the existing Overlook Mountain House parking point (lot visible).',
'tremper-mountain-fire-tower':'OpenStreetMap point for the fire tower on the Warner Creek and Phoenicia trails, 30 m from the Wikipedia summit coordinate; the leaf-off aerial shows wooded summit and the tower is not plainly seen. Trailhead: OpenStreetMap lot on County Route 40 at the DEC coordinate, a road pull-off on the aerial.',
'vernooy-mill-vernooy-kill-falls':'OpenStreetMap waterfall point for Vernooy Kill Falls; the aerial shows the stream bend in woods, the wall below the falls cannot be seen. Trailhead: OpenStreetMap Upper Cherrytown Road lot (a gravel lot on the aerial); the DEC page gives 41.871867, -74.369789 for the lot, which is beside the falls, not on the road, so it was not used.',
'joppenbergh-mountain':'Wikipedia coordinate for the mountain; wooded hill on the aerial, the mine openings are not seen. Trailhead: the municipal lot behind Main Street, a paved lot on the aerial behind the Main Street buildings (OpenStreetMap lot).',
'onteora-lake-bluestone-quarries':'Middle of the Quarry Loop path in OpenStreetMap, east of Onteora Lake; woods with rock ledges on the aerial, no single quarry picked out. The federal quarry point lies in the lake, so it was not used. Trailhead: DEC coordinate for the Onteora Lake lot, a gravel lot on the aerial.',
'rochester-hollow-estate-ruins':'Point on the Colonel Rochester Trail (OpenStreetMap) near the Burroughs Memorial Trail junction, about where the Watershed Post puts the estate; woods with a few conifers on the aerial, the pond and walls not seen. Trailhead: OpenStreetMap Rochester Hollow trailhead on Matyas Road; the DEC coordinate falls on a house and yard 165 m south, so it was not used.',
'mulford-ice-house-falling-waters':'Lower end of the Father C. Jorn Trail in OpenStreetMap, on the wooded flat by the river; no building remains show on the aerial. Trailhead: OpenStreetMap lot at the preserve entrance, a gravel lot on the aerial.',
'princeton-ski-bowl-bearpen-mountain':'Wikipedia summit coordinate; leaf-off woods on the aerial, no lodge or tow lines seen. Trailhead: the DEC coordinate for the end of Heisinger Road, a road end among trees on the aerial.',
}
