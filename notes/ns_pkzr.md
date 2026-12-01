# ns_pkzr: Nova Scotia: sixteen more, Canso to Halifax
state: Nova Scotia
region: ns
date: 2026-12-01
places: 16
file: data_ns_pkzr.py

## What this batch is
Sixteen places in Nova Scotia, one or two per county across twelve counties, from the Canadian Register of Historic Places: forts and fort sites (Grassy Island Fort at Canso, Fort Saint-Louis at Port La Tour, Fort McNab on McNabs Island), churches (Argyle Historic Church, St. Denis at Minudie, Holy Rosary at Ballantynes Cove), public buildings (Province House, the Victoria County Court House, Convocation Hall at Windsor, Birchtown School, the Pictou station), and houses and odd survivors (the Fraser Octagon House, Ottawa House, Lawrence House, Thinkers' Lodge, the Lone Shieling). The region was taken with `choose.py --thinnest` (93 places before).

Every description comes from the Register's statement of significance for that place, read with `page.py` (historicplaces.ca). Parks Canada's pages (Canso Islands, Fort McNab) and the Nova Scotia Parks page for Battery Provincial Park were read for access. Pins: OpenStreetMap points for Ottawa House, Pictou station, Lawrence House, Holy Rosary, Thinkers' Lodge, Province House and the Baddeck courthouse; Register list points for the rest; Grassy Island Fort was moved onto the rampart outline seen on the aerial; all were looked at on the aerial. Fort McNab's pin sits on a gun emplacement, not the fort's centre. No LiDAR sheet was read (nothing here is in woods that the aerial hides, except Fort Saint-Louis, which has no remains above ground and is pinned "area").

Not checked: hours and seasons for every museum and church (the Nova Scotia Museum, Black Loyalist Heritage Society, Parrsborough Shore Historical Society and Argyle and Minudie sites did not open from here), how visitors reach Grassy Island and McNabs Island, who owns the Fort Saint-Louis site, parking for all sixteen, and every interior. The red-brick answer is "?" for the Pictou station (a source says brick, not its colour) and for places whose source gives no material; wood, stone and sandstone buildings are "no" from the Register's words. Two candidates (Fort Toulouse at St. Peter's, St. Ninian's Cathedral) turned out to be on the map already under other ids and were dropped.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Georges Island National Historic Site (Fort Charlotte) | Halifax harbour (44.6413, -63.5593) | Register no. 7619; several former military buildings listed on the island | A source on visiting (ferry, season); not read |
| Goldenville Heritage Society | Goldenville, Guysborough County (45.1243, -62.009) | Register no. 15156; former gold-mining village | Register page would not open (connection reset); what the building is |
| Springhill Coal Mining NHS and Lamp Cabin | Springhill (45.5691, -62.6574 on the list; the list gives two different coordinates) | Register nos. 17988 and 9809 | Which coordinate is right; what stands |
| Chapman House NHS | Fort Lawrence, Amherst area (45.8747, -64.246) | Register no. 7568 | Register statement not read |
| Haus Treuburg; Jubilee United Church; Mabou Lighthouse | Port Hood and Port Hood Island, Mabou (Inverness County) | Register nos. 15307, 15166, 4221 | Statements not read |
| Old Yarmouth Academy; Churchill Mansion | Yarmouth; Darlings Lake (Yarmouth County) | Register nos. 6527, 5213 | Statements not read |

## Tips
- The map-wide id check that `all.sh` makes caught two of my ids that were already published under other batches (Prescott House, Smith's Cove Temperance Hall) and `dupes.py` caught two more (Fort Toulouse, St. Ninian's). My first list of what was on the map came from a regular expression over the data files and missed places written with double-quoted names. Check candidates against `build/sites.json` by distance before researching them.
- Wikipedia's lists of historic places by county (`List_of_historic_places_in_<County>,_Nova_Scotia`) give the Register number, address and coordinates for every place; reading them with `page.py --all -n 90000` and splitting on "Upload Photo" makes a usable table. For Halifax the page title is `..._in_Halifax,_Nova_Scotia` (not "Halifax Regional Municipality"), and the Register's list coordinate for Province House has a wrong latitude.
- Searching a website by name can find the wrong organisation: "lawrencehouse.ca" is a gallery in Sarnia, Ontario, not the shipbuilder's house at Maitland. Check the town on the page before taking hours from it.
- `nom.py` found nothing for most names here (it answered only for Ottawa House); `osmnear.py` with the `buildings` and `amenities` layers found the right building every time.
