# on_wqnb: Ontario: a third scatter
state: Ontario
region: on
date: 2026-11-30
places: 10
file: data_on_wqnb.py

## What this batch is
Ten places in Ontario, claimed with `choose.py --thinnest` (Ontario had 91). Six are in Toronto (Enoch Turner Schoolhouse, Little Trinity Church, Montgomery's Inn, Todmorden Mills, Spadina Museum, and Guild Park's rescued facades in Scarborough), and the rest are the Rockwood woollen mill ruins near Guelph, Whitehern in Hamilton, Cove Island Lighthouse off Tobermory and the Silver Centre ghost town in Timiskaming. Facts come from Wikipedia articles (read with `wiki_raw.py -g`) and, for Spadina, Todmorden Mills and Montgomery's Inn, the City of Toronto's own pages and, for Rockwood, the Grand River Conservation Authority's page. Not checked: hours and fees for Whitehern, Enoch Turner, Little Trinity, Guild Park and Cove Island (their pages did not open); interiors; parking except where a city page gives it; who owns the Silver Centre land. Pins: all but two are Wikipedia's points and sit on the building on the aerial; Rockwood was moved onto the mill's walls with `pix.py`; Silver Centre is Wikipedia's rough point (area). Pictures: eight places have a Wikipedia picture, Rockwood got a Commons choice, Silver Centre has none. Brick is `?` except the two limestone/stone places. Cornerstone dates (Little Trinity, 20 July 1843) were not recorded with `built.py`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Port Burwell Lighthouse and marine museum | Port Burwell, ON (42.6467, -80.8028) | Wikipedia names a marine museum and historic lighthouse | No article of its own was found; needs the date and hours from the municipality |
| Nancy Island Historic Site | Wasaga Beach, ON | Wikipedia: visitor centre has a theatre, museum and lighthouse | The ship and island history were not read |
| St. Raphael's Ruins | Glengarry County, ON | Remembered as a ruined stone church; no source opened | Any source, coordinate and access |
| Fort William Historical Park | Thunder Bay, ON (48.3428, -89.3583) | A 1973 reconstruction of the 1815 fur-trade post | Reconstruction, so left out |

## Tips
- `choose.py --thinnest` picked Ontario, but `start.py "Kingston, Ontario"` lists only the places near Kingston; the 91 places are in `data_on_*.py`, and `grep -ho "^N('[^']*'"` over them is the quickest way to see what is taken. `moose-factory-centennial-park` was almost added twice (a `head -100` cut my list short): the build's duplicate-id check caught it.
- Several Wikipedia titles guessed wrongly (no "Ruthven Park", "Discovery Harbour" goes to Hawaii); open the county or Ontario heritage lists first.
- `page.py` read toronto.ca museum pages and grandriver.ca well; hamiltoncivicmuseums.ca returned a picture and the Toronto parks page 404.
