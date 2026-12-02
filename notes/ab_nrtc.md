# ab_nrtc: Alberta: a fur-trade post in the Rockies, boomtown fronts, railway stations and Ukrainian settlement buildings
state: Alberta
region: ab
date: 2026-12-02
places: 11
file: data_ab_nrtc.py

## What this batch is
Eleven places across Alberta (105 before, 116 after): Jasper House in the Rockies, a Lethbridge Chinese club and fire hall, Fort Macleod's Union Bank, Redcliff's clinker-brick church, Ukrainian log buildings near Willingdon and Waskatenau, Peace Country and prairie stations and false-front shops (Peace River, Hanna, Valhalla Centre, Vilna). Each was read from its historicplaces.ca statement (one page at a time, 5 to 8 second pauses, no resets) with pins from the Register or the ArcGIS geocoder. Hours for the Peace River station and Vilna come from web-search result summaries, not the operators' pages. Not checked: owners and present use of most buildings, interiors, and whether the Willingdon church and McDonald Stopping House admit visitors. Pins on the Kuo Min Tang building, the Union Bank and the Peace River station sit on blocks or open ground on the aerial and are marked as site or area pins. The Redcliff church photograph on Commons is tagged 339 m from the geocoder's pin; the geocoder's POI agreed with the pin, so the photo tag is probably the one that is off.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Mary's Romanian Orthodox Church of Boian | Boian, AB (Register id 5758) | Log church 1903-05, one of the oldest Romanian Orthodox churches in use in North America | Position: the Register says 9.7 km east of Willingdon, but Boian lies west of it; the geocoder only finds the locality |
| Fort Whoop-Up site | Lethbridge, AB (Register id 18984, 49.626 -112.888) | National historic site; no above-ground traces, a stone-lined well and cellar depressions | A source for access to the actual site |
| Medicine Hat Clay Industries district | Medicine Hat (id 12133) | Landscape of I-XL, Hycroft and Alberta Clay Products sites beside Medalta | Which remains stand and who owns them |
| Rundle's Mission | Pigeon Lake, AB (id 13218) | National historic site, nothing visible above ground | Marker or access detail |

## Tips
- `choose.py --thinnest` gave Alberta again (105 places); the "what is left" count cannot be made for Canada.
- The Register's SOS text stops reading cleanly after about 3,500 characters in my cut; the owner and present-use lines after "Source:" were lost. Use `-n 60000` and no cut if you need the owner.
- Commons photograph positions near Alberta towns are often 300 m or more off; a "names it" photograph that far away is not proof the pin is wrong.
- Wikipedia's "List of historic places in Southern/Central/Northern Alberta" lists read with the `{{HPC row` split; many rows remain unadded (Red Deer houses, Lethbridge houses, Lacombe blocks, Lamont County churches, Grande Prairie homesteads).
