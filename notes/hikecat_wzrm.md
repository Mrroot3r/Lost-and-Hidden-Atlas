# hikecat_wzrm: Catskill and Ulster hikes to ruins

## What this batch is
Eight places in `tools/data_hikecat_wzrm.py`, all reached on foot from a parking point within about 90 minutes of Albany (Rochester Hollow, Vernooy Kill Falls and Bearpen are at the far edge, about 1 h 30 to 1 h 40):
Overlook Mountain fire tower and cabin (shares the Overlook Mountain House parking point), Tremper Mountain fire tower and the old bark road with its bluestone quarry, the Vernooy mill wall at Vernooy Kill Falls, Joppenbergh Mountain's cement mines and ski-jump hill (Rosendale), the abandoned bluestone quarries on the Onteora Lake loop, the Rochester estate and Eignor farm ruins in Rochester Hollow, the Mulford ice house at Falling Waters (a short walk, eff='walk'), and the Princeton Ski Bowl remains on Bearpen Mountain.
Access, parking and trail facts were read on the land managers' own pages: DEC unit pages (Overlook Mountain WF, Phoenicia–Mt. Tobias WF, Sundown WF, Bluestone WF, Shandaken WF, Bearpen Mountain SF), the Wallkill Valley Land Trust's Joppenbergh page and Scenic Hudson's Falling Waters page and nature notes. History came from Wikipedia (read from the shell), those pages and the Watershed Post (Alan Via, 2015) for Rochester Hollow.
Not checked: whether any ski-jump structure is left on Joppenbergh; where exactly the Rochester estate walls, pond and Eignor foundations stand (pin is area); where on Bearpen the lodge and tow remains are; the length of the walk from the Upper Cherrytown lot to Vernooy Kill Falls (DEC gives only the 11.2-mile loop); the Onteora loop's length. No bricks were looked at: brick is '?' where no source says what it is built of.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Platte Clove Preserve (cabin, old mills) | Elka Park / Platte Clove, NY | Catskill Center preserve, 208 acres, small red artist cabin | Catskill Center page gives no history, mills, trails or parking |
| Upper Esopus fire tower | Ashokan Reservoir, Olive, NY | OpenStreetMap has a "Upper Esopus Fire Tower" on an interpretive loop at 42.02849, -74.27099 | Where it came from, when moved, who runs the loop |
| West Hurley station ruins | West Hurley, NY | OpenStreetMap building=ruins "West Hurley Train Station" at 41.99418, -74.09221, near the Ashokan Rail Trail east end | Any source on what is left; whether it is on the rail trail's land |
| Willow Kiln Park cement kilns | Rosendale, NY | Kilns at the foot of Joppenbergh (Wikipedia, Joppenbergh article); mentioned in that entry | A town page with dates and access as its own walk entry |
| Kaaterskill Rail Trail grade | Haines Falls, NY | DEC trail on the old Kaaterskill Railroad | DEC page not read this session |
| Rose Camp / Rochester estate owner | Big Indian, NY | Watershed Post calls it the Rochester Estate, "Rose Camp" | Who Colonel Rochester was, dates of the house |

## Tips
- dec.ny.gov, wallkillvalleylt.org and hudsonvalleyone.com refuse the shell here; read them with the web fetch tool. Wikipedia works from the shell with `tools/wiki_raw.py`.
- DEC parking coordinates are not always the lot: the Vernooy Kill "Upper Cherrytown Road" coordinate sits beside the falls, and the Rochester Hollow one lands on a house 165 m south of the mapped trailhead. Check them on the aerial before using them.
- The federal quarry point for Stony Hollow Quarry and Mill lies in Onteora Lake; OpenStreetMap's "Quarry Loop" path is a better guide.
- `overlook-mountain-house` has 1.6 mi one way to the hotel ruins (DEC page, recorded in the trails job); the fire tower entry has DEC's 2.4 mi one way to the summit. Both share one parking point.
