# on_xqrd: Ontario: Niagara to Georgian Bay, a fourth scatter
state: Ontario
region: on
date: 2026-12-03
places: 8
file: data_on_xqrd.py

## What this batch is
Eight places in Hamilton, Kitchener, Windsor, Gravenhurst, Orillia and Toronto. Facts come from Wikipedia articles read with wiki_raw.py; hours come from web search results that quote the managing bodies' pages (only Parks Canada's Bethune page was opened). historicplaces.ca, waterlooregionmuseums.ca and most municipal sites refused the shell; the web fetch tool read parks.canada.ca. Not checked: interiors, parking, the hours of the Orillia, St. Lawrence Hall and St. James entries, and whether the Brock's Monument and Chantry Island entries (dropped: both already on the map) matter. Pins are Wikipedia coordinates looked at on the aerial; Schneider Haus and Bethune are marked site because the pin sat on a street or the image was coarse. Hamilton Cemetery's first-burial year was not confirmed, so its years are those of church management only.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Moose Factory Staff House and Centennial Park | Moose Factory (51.2556, -80.605 is the town only) | Staff House built 1847-50, oldest building in the James Bay area and last HBC officers' dwelling (Wikipedia) | Exact pin and hours; island reached only by train and boat |
| Discovery Harbour | Penetanguishene | Naval establishment of the 1820s-30s | No Wikipedia article under the titles tried; needs another source |
| Mackenzie Printery | Queenston | Not looked up | Source and pin |

## Tips
- choose.py --thinnest gave Ontario again (122 places); gaps.py cannot count Canada, so check data_on_*.py and dupes.py before writing: my first list of ten included two places already on the map under other ids.
- pincheck --lidar on eight pins took about eight minutes in one command; start it in the background at once.
