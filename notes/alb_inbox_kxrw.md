# alb_inbox_kxrw: Albany: places readers sent in round Washington Park
state: New York
region: alb
date: 2026-12-07
places: 5
file: data_alb_inbox_kxrw.py

## What this batch is
The daily inbox run of December 7, 2026: all ten form rows waiting were taken, every one an Albany point sent December 5 or 6, 2026, none signed by the owner's phone (two carried a signature of the first kind, which `inbox.py` says cannot be checked, so they were treated as tips). Each building was named from OpenStreetMap's building at or beside the reader's point and written up only from sources opened in this run. Five places added: the 1875 Washington Park Lake footbridge (Wikipedia's park and lake articles via `tools/wiki_raw.py`; park hours from the Washington Park Conservancy, web fetch tool); the Engine 1 firehouse at Western and Washington avenues (a Times Union article giving 1892, Ernest Hoffman, sandstone and granite, and the city's firehouse list); St. Paul's Evangelical Lutheran Church, 10 Western Avenue (the "Albany Grave Digger" genealogy blog; `conf='mixed'` because the blog gives a church dedicated there in 1856 and a "present church" of 1872 without saying where the latter stands); the former Madison Avenue Presbyterian Church, 820 Madison Avenue, 1897, by Edward Ogden & Son (Hoxsie), now Sts. Mary & George Coptic Orthodox Church (OpenStreetMap, a church directory); and 5 Englewood Place by Robert W. Gibson (Wikipedia's historic district article), which settles one of the three Englewood Place points in `notes/alb_inbox_qmzr.md`. Not checked: service times of both churches (no page of either church's own could be opened: the Coptic church's site needed an approval nobody was there to give), brick for all but the bridge, what each building looks like beyond the aerial, the Times Union article's date, pictures (left to the pictures job). Three rows were dropped: a doorway decoration and a railing on the State Street row near Western Avenue, with no building named and no source, and "Downspouts" 12 m from the Benjamin Walworth Arnold House, a detail on a place already on the map that no source describes. The "huge tree" row at 5 Englewood Place was taken as pointing at the house (a tree is not what the Atlas records).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Paul's Evangelical Lutheran Church: which building | Albany, NY, 10 Western Avenue (42.65896, -73.76871) | Added as `st-pauls-lutheran-church-western-ave-albany`: the Albany Grave Digger blog gives a church at 10 Western Avenue dedicated January 13, 1856, and a "present church" of 1872 | A source saying whether the standing church is the 1856 or the 1872 building, and its architect |

## Tips
- The OpenStreetMap buildings layer (`tools/osmnear.py <lat> <lon> 60 buildings`) named three of the five buildings readers marked with a bare word ("Firehouse", "House of favor", "church"): run it on every unnamed inbox point first.
- Hoxsie's "Albany Architects" posts (hoxsie.org) list Albany buildings by architect with address and year, and read with the web fetch tool.
