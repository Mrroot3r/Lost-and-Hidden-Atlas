# hamc_ukqb: Hamilton County (Adirondacks), New York
state: New York
region: adk
date: 2026-12-17
places: 12
file: data_hamc_ukqb.py

## What this batch is
Twelve places in Hamilton County, New York (region `adk`), filling in the central Adirondacks around Raquette Lake, Blue Mountain Lake, Long Lake, Inlet and Lake Pleasant. Great Camps and camps: Camp Uncas (private, no public view found), Echo Camp on Long Point (by boat), Camp Taiga on Long Lake and Dollar Island Camp on Fourth Lake (both private, from the water), and The Hedges (still a resort, open June to October). The railway and steamboat era: the Raquette Lake Railway terminus (2021 markers; the station's foundation shows on LiDAR at the pin), the Marion River Carry route (the shortest standard-gauge railroad, now a canoe carry on Forest Preserve land), and the caving-in Nehasane station at Lake Lila. Also the Adirondack Hotel in Long Lake, the raised wreck of Durant's steamboat Buttercup at the Long Lake town offices, the 1927–28 Raquette Lake Chapel, and Colonel Loring Peck's walled family burying ground on state land near Speculator. Sources read: the National Register records (all), the Camp Taiga and Dollar Island Camp nominations (NPGallery PDFs), Wikipedia, the William G. Pomeroy Foundation's marker pages, the Adirondack Explorer, the Adirondack Daily Enterprise, the Open Space Institute, the Center for Land Use Interpretation, existingstations.com, Hamilton County tourism pages, the Hedges' own site, the NYGenWeb cemetery list and a Raquette Lake history site (adk.bar-z.com). Not checked: the insides of all the camps; whether the Buttercup wreck is still on show (last stated 2021); whether any rails or ties survive on the Marion River carry; the Adirondack Hotel's hours from its own page; the Raquette Lake Chapel's service times; which building at Camp Uncas and Camp Taiga is the historic one (both pins are area pins). No cornerstone, groundbreaking or opening dates were found, so no built rows.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Whelan Camp | Raquette Lake, Town of Long Lake (Register: Mick Road) | Register district (89002089), Shingle Style Great Camp of 1915–18: Main Lodge, Garcon Lodge, power house, lean-to, workshop (Wikipedia) | Its position: Wikipedia's point (43.8075, -74.65361) falls in woods on state land beside a road, nowhere near a camp |
| Prospect House site | Prospect Point, Blue Mountain Lake | Built by Frederick Durant, opened 1882; adirondack.net calls it the first hotel with electric light in every room; closed 1903, torn down 1915 | What is on the site now and its exact position; whether anything is left to see |
| Rhinelander estate ruins | Hills above the southwest shore of Elm Lake (Kunjamuk River), Town of Lake Pleasant | Adirondack Explorer: foundation ruins with trees growing through them; the mansion burned in 1874 | Position, landowner (Lyme Timber owns land along the river) and whether the public may go there |
| Kunjamuk Cave | About 1.7 miles up the Kunjamuk River from Kunjamuk Bay, 0.4 mile east of a logging-road bridge | A man-made egg-shaped cavity about 30 feet into bedrock with a skylight, makers unknown (Adirondack Explorer) | Landowner and public access; position |
| Long Lake West / Sabattis | End of the gravel road into Sabattis, Town of Long Lake | Burned in the 1908 fire; a 1935 state marker stands; Adirondack Explorer says nothing of the town remains but a Boy Scout camp's gates | Anything to see beyond the marker |
| Raquette Lake Supply | 1 Main Street, Raquette Lake | General store rebuilt after the 1927 fire, keeps old glass cases; a 2021 marker (mentioned in the terminus entry) | The store's own page for hours; the rebuilding year |

## Tips
- Hamilton County's Pomeroy Foundation markers (Raquette Lake station, rail bed, hotel, store; Long Lake's Buttercup) each have a page at wgpfoundation.org/historic-markers/<name> with an exact point and the 2021 state of the ground; the web fetch tool reads them.
- The Camp Taiga (100001068) and Dollar Island Camp (100000892) forms read in full through `form.py`; the older Great Camp forms (Uncas, Echo Camp, Whelan) give only the Park Service record. The New York Central Adirondack Division district's record is filed under Remsen, Oneida County.
- The Nehasane station is a few dozen metres west of the existing Forest Lodge pin (`forest-lodge-lake-lila`); that pin may sit nearer the station than the lodge terraces, worth a second look.
- The shell could not reach hamilton.nygenweb.net, hmdb.org (403) or livingplaces.com; the web fetch tool read the NYGenWeb page.
- OpenStreetMap names Colonel Peck's grave as a cemetery ("Col Peck's Grave"); its mapped path reaches it from the west, while the tourism page puts the trailhead on South Shore Road; no parking lot is mapped.
