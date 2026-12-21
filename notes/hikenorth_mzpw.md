# hikenorth_mzpw: hikes to old works north of Albany and in southwestern Vermont

## What this batch is

`tools/data_hikenorth_mzpw.py`, six hikes to old works north of Albany and in southwestern Vermont: the Gettysburg marble quarry (Owls Head Town Forest, Dorset VT), the Glen Mining Company paint works behind Crane Mountain and the Crane Mountain fire tower site (Johnsburg NY), the Dutch Hill ski area (Readsboro VT), the Rich Lumber Company logging railroad up Lye Brook Hollow (Manchester VT) and the old graphite mine in Saratoga County's Graphite Range Community Forest (Wilton NY). Fewer than the 8 to 12 asked for: many leads had no land manager's page that says what is there, or no position.

Sources were read with the web fetch tool (Town of Dorset hiking page and Owls Head brochure, DEC's Wilcox Lake Wild Forest page, Green Mountain National Forest pages, Saratoga County and Saratoga PLAN) plus history from the Adirondack Explorer, the Adirondack Council's Wild Thoughts, Vermont Country, Stories from Open Space, New England Ski History, NELSAP and the Green Mountain Club; Wikipedia and the USGS mineral record were read from the shell. Positions are OpenStreetMap points or the USGS record; all six pins were looked at on the aerial and LiDAR.

Not checked: what is left at Dutch Hill and on the Crane Mountain summit (footings?); the exact spot of the paint works (the mapped point sits at a beaver pond); what is on the ground at the graphite mine (the pin is on a trench the LiDAR shows); a parking point for the paint works (a gate on South Johnsburg Road, not mapped) and for Lye Brook (lot not mapped; the Forest Service moved it in a recent project). The Dorset page gives trail distances without saying one way or round trip.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Foxlair, Richard Hudnut's estate | Johnsburg (Route 8, East Branch Sacandaga), NY | Forest Preserve since 1964; buildings burned and bulldozed 1966; stone stairs, walls, boiler, safe, oven, dam, bridges (Adirondack Explorer, ADKX) | A position, and a DEC page for access |
| Freedley Quarry (Freedleyville) | Dorset, VT | Town of Dorset hiking page: opened 1808, biggest Dorset producer, mile-long funicular, tunnelled; trailhead on Dorset Hill Road, 1.25 mi, 500 ft | Who owns the land (the town lists it; Atlas Obscura says a landowner dug up the road); point 43.287263, -73.016818 per Atlas Obscura |
| Cottage Park and the Imperial Hotel ruins, Moreau Lake State Park | Moreau, NY | State park master plan: dam builders' settlement about a mile below Spier Falls Dam, stone wall across from the Spier Falls Road boat launch; Imperial Hotel ca. 1900, burned 1930, "extensive stone foundations, stairways and cellar holes" | Where in the park the hotel ruins are; whether it is a hike (OSM maps a Cottage Park Trail near 43.23, -73.738) |
| Lower Prince and Klondike quarries, Owls Head Town Forest | Dorset, VT | Town page: orange and yellow trails, 0.45 and 1.0 mi | Any history; OSM has both trails |
| Abandoned settlement and Waters Hill Cemetery | Woodford, VT | Vermont Country: early 1800s homes, cellar holes, walls, graves 1794 to 1861, on national forest land, a mile north of Route 9 past the Bennington line | Position, and a Forest Service page |
| Girard's Sugarbush remains | Wells area, NY | DEC Wilcox Lake page: the Girard's Sugarbush Trail passes the remains of the old sugarbush | What remains and when; position |
| Gore Mountain fire tower | North Creek, NY | Wikipedia: 1909 wooden tower, steel tower 1918 to 1920, closed 1989, still stands as a relay tower, closed to the public | A page from ORDA or DEC saying hikers may go up |
| Thomas Mountain cabin | Bolton, NY | Dropped: a 1990s cabin, demolished by DEC, no historical value (Adirondack Explorer) | Nothing to add |

## Tips

- `build/leads.json` (OpenStreetMap ruins) and `build/mines.json` (USGS) are quick ways to find positions in the southern Adirondacks: the paint mine, the Crane tower site and the graphite mine all came from them.
- DEC's unit pages give trailhead coordinates and trail lengths but rarely name ruins; the Adirondack Explorer's history pieces are where the ruins are described.
- The Moreau Lake State Park master plan (chapter two) lists more historic sites in the park (cellar holes on Spier Falls Road, Sweet family cemetery, McAdam estate); its last 20,000 characters were not read.
