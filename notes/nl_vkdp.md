# nl_vkdp: Newfoundland and Labrador: Twillingate, Brigus, Port au Port, Woody Point, Okak
state: Newfoundland and Labrador
region: nl
date: 2026-12-02
places: 8
file: data_nl_vkdp.py

## What this batch is
Eight places, drawn by `tools/choose.py --thinnest` (region nl, 104 places before). Twillingate: the 1906 Masonic Temple and the Hodge Brothers fish store on posts over the harbour. Brigus: Lakeview, the Bartlett/Burke House and the Hearn House. Our Lady of Mercy Church (1914-25, W. F. Butler) on the Port au Port isthmus, the Orange Lodge at Woody Point (now the Heritage Theatre), and Okak, the abandoned Moravian mission on the northern Labrador coast. Every entry was written from its Canadian Register of Historic Places statement; positions came from heritagenl.ca map links or OpenStreetMap, Okak from Wikipedia. Not checked: hours for the church and the theatre (recorded `?`), parking, owners, interiors, anything on the ground. Okak's pin marks the general area, not one ruin, and who manages the land there was not found. Photos: Masonic Temple, Our Lady of Mercy and the Orange Lodge have Commons pictures; the rest have none. The Heart's Content Cable Station was drafted and dropped: it is already on the map as `hearts-content-cable-station`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Corner Brook Public Building | 2 West Street, Corner Brook | Register id 2342: 1925-26 neo-classical concrete government building by J. Melville Miller, first customs house, courthouse and post office there | Map position (nom.py found nothing); current use and hours |
| 67 Central Street | Townsite, Corner Brook | Register id 2341: 1925 Andrew Cobb "Type 4" company house | A public way to see it; private house |
| St. Peter's Anglican Church | Twillingate | Register id 2229-area search hit: timber-framed Gothic Revival, 1842-44, Bishop Feild | Not checked against the existing St. Peter's entry on the map |
| Jenkins House | Durrell, Twillingate | Register id 19412: mid-1800s saltbox with rare pocket windows | Position, public view |
| Joseph Bartlett House, Fowler House, St. George's Anglican (Brigus) | Brigus | heritagenl.ca pages exist (search "heritagenl.ca <name>") | Register read and positions |

## Tips
- The name check in `start.py` and `dupes.py` missed an existing `hearts-content-cable-station` when my id differed; grep `tools/data_*.py` for the town name before writing an entry for a well-known site.
- A web search restricted to `historicplaces.ca` or `heritagenl.ca` returns Register ids by town, which `wiki_raw.py` lists could not. Then `page.py ...place-lieu.aspx?id=N --all` prints the statement; heritagenl.ca pages carry a `q=lat,lon` map link.
- `nom.py` finds nothing for most small Register buildings; `osmnear.py <lat> <lon> 3000 buildings -g '<word>'` found the Masonic hall and the theatre.
