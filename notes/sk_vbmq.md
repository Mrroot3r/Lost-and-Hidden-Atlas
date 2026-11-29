# sk_vbmq: Saskatchewan: a lost elevator, court houses, prairie churches and a Mennonite village
state: Saskatchewan
region: sk
date: 2026-11-29
places: 11
file: data_sk_vbmq.py

## What this batch is
Eleven places spread over Saskatchewan: the burned Fleming Lake of the Woods elevator (a national historic site until the fire of February 2010), three Maurice Sharon court houses (Yorkton, Kerrobert, Estevan), the Weyburn Security Bank, the National Hotel at Rosthern, the Grand Hotel at Shaunavon, wooden churches at Prud'homme, Zenon Park and Buchanan, and the Mennonite Heritage Village at Swift Current. Chosen from Wikipedia's list of historic places in Saskatchewan (its raw wikitext, filtered against the register ids already on the map) and each read in its Canadian Register of Historic Places statement with page.py. Pins: ArcGIS address points (Yorkton, Weyburn, Rosthern, Shaunavon, Buchanan), OpenStreetMap buildings (Estevan, Kerrobert and Prud'homme courthouse/church, Zenon Park), the OSM museum point (Swift Current); all looked at on the aerial. Fleming's pin is the Register's point, set to area precision because the aerial shows only a farmyard. Hours: only the Mennonite village's, from its own website (the search result's text; the page itself was not opened). Not checked: interiors, whether the court houses still sit, owners, parking, services at the churches. Wikimedia pictures were chosen for Estevan, Kerrobert, Yorkton and Prud'homme; Commons had none for the rest. Colour of brick was not stated for Kerrobert, Yorkton, Rosthern or Shaunavon (brick='?').

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cattle Barn (Building 14), Indian Head Research Farm | Valley Road at 18th Street, Indian Head, SK | Register id 18717: 1912-1914 bellcast-gambrel federal cattle barn, an L with Stable No. 15 (id 18719) | The Register point (50.5331, -103.656) is a crossroads in fields and the buildings 300 to 700 m round it are houses and an RV park: the farm's true position was not found. |
| Biggar Railway Station (Grand Trunk Pacific) and Scott Grain Elevator 22 | Biggar and Scott, SK | Both are on Wikipedia's list as federal sites | Their Register pages did not load under the ids on the list (federal ids differ from the list's number). |
| Assiniboia, Shaunavon, Wynyard, Melfort court houses | SK | The same Sharon series; Register ids 3100, 7505, 6394, 7508 | Not read beyond the Assiniboia statement. |

## Tips
- The Wikipedia list of historic places in Saskatchewan is on disk after `wiki_raw.py` as research/wikiraw/List_of_historic_places_in_Saskatchewan.txt; split on `{{HPC row` and read `idm` for the register id. Federal sites carry `idf`, and historicplaces.ca did not answer to that number for Biggar or Scott.
- OpenStreetMap had the court houses at Kerrobert and Estevan 45 to 50 m west of the geocoder's address point; the address point is the lot, the OSM building is the building.
- `app_smoke.js` needs the Android www server; for a place-list pull request the hosted-build `smoke.js` (serve dist/web) is the one that runs.
- choose.py's thinnest list is by region, and the first state in it is Saskatchewan (81 places): sk has had five batches already, so a county-level count was not possible (no gaps list for Canada).
