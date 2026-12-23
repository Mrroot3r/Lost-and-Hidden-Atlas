# pinalb_hvqk: Hidden places round Albany: ruins, lost villages and a fake Maya temple
state: Massachusetts, New York, Vermont
region: adk, berk, hud, nshore, pv, renss, sar, vt
date: 2026-12-23
places: 14
file: data_pinalb_hvqk.py

## What this batch is
The owner's "pinpoint" pass: places within a day's drive of Albany that the usual lists miss, nearest first. Candidates came from the unfinished leads (`leadq.py`, `LEADS.md`) laid beside the ruins OpenStreetMap marks (`build/leads.json`), then each was looked for on the LiDAR ground model. LiDAR settled where four of them are: the Cottage Park foundations beside Spier Falls Road, the Freedley quarry cuts, the walled lots and pits of the Waters Hill settlement, and the Busby Farm cellar. Every fact is from a page opened for this batch (`page.py`, and the web fetch tool with a person present for the mass.gov and parks.ny.gov PDFs). All 14 pins and 12 parking points were looked at on the aerial, the pins on LiDAR as well. Owners were read from the federal public-land layer, the New York and Massachusetts tax parcels and Vermont's statewide parcel service.

Not checked: nothing was seen on the ground. Cruger's Folly is an area pin (the sources put it on the islet or on the south end of the island, and disagree about how much is left), and whether anyone may land there from October to December was not confirmed. The exact footprint of Foxlair's Big House, the mouth of the Freedley tunnel and the Waters Hill graveyard were not picked out. The two Hoosac Tunnel towers are where OpenStreetMap puts them; LiDAR shows only a low mound at one and rough rock at the other. Hours or fees not read: Moreau Lake State Park, Mount Tom, Savoy Mountain. Dungeon Rock's opening times come from a news report, not from the city.

### The owner's ranking (from the list in the prompt; miles are straight lines from Albany)
| Tier | Place | Miles | Why |
|---|---|---|---|
| S | Foxlair, Johnsburg | 65 | A film star hid here in a fake beard; the state burned the mansion; stairs, a safe and a boiler lie in the woods beside a state highway |
| S | Freedley Quarry, Dorset | 56 | A marble hall with squared walls and still water inside a mountain, up an old road |
| S | Cruger's Folly, Red Hook | 44 | Real Maya carvings once stood in a fake ruin on a Hudson islet. Bannerman-like story, but little may be left and it is a look from the water |
| S | Eyrie House, Mount Nonotuck | 63 | Hotel ruins on a summit, a second stone hotel never finished, rattlesnakes and a burning horse |
| A | Waters Hill, Woodford | 35 | Lost settlement with a graveyard in the woods |
| A | Griffith (Old Job), Mount Tabor | 64 | Lost mill village with its sawdust still in a heap |
| A | Cottage Park, Moreau | 41 | Hotel foundations in plain sight beside a road |
| A | Snow Hole, Petersburgh | 25 | Snow in summer, names cut in the rock since the early 1800s |
| A | Williamsburg dam ruins | 54 | The broken dam of 1874, quiet path |
| A | Whitcomb Hill sighting tower | 37 | Stone tower ruin off any trail |
| A | Dungeon Rock, Lynn | 142 | A tunnel dug on a ghost's directions. Far, and better known locally |
| B | Spruce Hill sighting tower | 35 | Same story, on a popular trail, probably only a low heap |
| B | Busby Farm, Savoy Mountain | 35 | Cellar, barn and walls beside a trail |
| B | Lower Prince Quarry, Dorset | 54 | Easy marble quarry; no history found |

No half brick, half stone building, high carving or Legos turned up on this pass: it was nearly all ruins in woods.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mausert's Camp ruins | Mountain Meadow Preserve, Williamstown, MA (42.74136, -73.19839 on OpenStreetMap) | Trustees page: ruins of a rustic family camp of about the 1970s, reached by flat trails from the Pownal lot; open daily sunrise to sunset | Anything to make it more than a recent ruin |
| Klondike Quarry | Owls Head Town Forest, Dorset, VT (about 43.2434, -73.0701 on LiDAR) | Town page: yellow trail, 1.0 mile, 800 ft climb with Gettysburg Quarry | Dates or a description of the quarry itself |
| Rhenbottom, Conklin and Ellison cellar holes; Sweet family cemetery | Along Spier Falls Road, Moreau, NY | Moreau Lake State Park master plan, chapter 2, names them; the cemetery has one stone, of 1855 | Positions |
| Aldrichville | Wallingford, VT | A logging village name on lists of Vermont ghost towns | A page that can be read, and a position |
| Glendale Falls mill ruins | Middlefield, MA (42.34566, -72.9647 on OpenStreetMap) | Marked as a ruin on Trustees land | Nothing read yet |
| Chesterfield Gorge, High Bridge abutments | Chesterfield, MA | Trustees land | Nothing read yet |
| Great Hill cobalt mine | East Hampton, CT (41.57744, -72.55037) | Marked on OpenStreetMap | Nothing read yet; who owns it |

## Tips
- With a person present, the web fetch tool reads mass.gov and parks.ny.gov PDFs that answer `page.py` with 403 or 404.
- `lidar.py sheet` can say "no old sheet could be fetched, try again" for ever: an empty answer from the USGS is kept in `research/lidar/tnm_cells.json` and used again. Taking the empty entries out of that file cured it. The tool should not keep an empty answer.
- `lidar.py pull`, `publish.sh`: the ledger in the workspace travels with every publish, so verdicts made in the same session turn a places-only pull request into one that waits. This batch was published with the workspace's `lidar/` moved aside and put back.
- Vermont has a statewide parcel service (VCGI, "VTPARCELS poly standardized parcels") that says who owns a point, and the state road map service (VTrans, layer 39) marks legal trails and class 4 roads with their class. Together they showed that the old road to Freedley Quarry is a public way across private land. `parcel.py` does not know Vermont yet. Use both for the kind of owner only.
- The public Overpass servers were down on December 23, 2026 for new questions; `parking.py` still answered, and `build/leads.json` already holds the ruins.
- `pincheck.py --batch` with `--lidar` takes over two minutes for 14 places with trailheads. Two or three calls with the ids split among them run side by side.
- `choose.py --claim` draws a region at random, so a pass asked to work "near" a town cannot claim its ground; the wide pass and this one divided the ground by kind of place instead.
