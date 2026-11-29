# ns_tmbq: Nova Scotia: Halifax to Cape Breton
state: Nova Scotia
region: ns
date: 2026-11-29
places: 16
file: data_ns_tmbq.py

## What this batch is
Sixteen places spread over Halifax (St. George's Round Church, the Little Dutch Church, the Old Burying Ground), Bedford (Scott Manor House), Cole Harbour (the 1831 Methodist meeting house), Sydney and Whitney Pier (St. Patrick's, the Ukrainian, Polish and African Orthodox churches), Sydney Mines and New Victoria (the two WWII harbour batteries), Louisbourg (the S&L railway station), St. Peter's (Fort Toulouse site), Inverness (railway station), Pugwash (the red-brick station) and Smith's Cove (temperance hall). Drawn with `choose.py --thinnest` (Nova Scotia had 77 places). Every text rests on the place's Canadian Register of Historic Places statement, read with `page.py --all` (candidates from Wikipedia's county lists of historic places). Pins: street addresses through `geo.py` (PointAddress, agreeing with the list points to within 15 m) and the aerial. Not checked: any operator's own page, so every hours field is `?`; parking; interiors; what is above ground at Chapel Point and Fort Toulouse. The Fort Toulouse pin is the Register point, which falls by the St. Peters Canal bridge and not in a clearing, so it is marked `area`. Chapel Point is `ruins` on the strength of Wikimedia Commons pictures (concrete emplacements, a fire-control tower). Pictures: eleven of sixteen from Commons by `photo_find.py`; none fit Holy Ghost, Cole Harbour and Fort Toulouse.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Springhill Coal Mining NHS | Springhill (45.5691, -62.6574 on Wikipedia) | National Historic Site of Canada, listed | Register statement not read |
| Marconi National Historic Site | Glace Bay (46.211, -59.9...) | Two NHS entries (Marconi, Marconi Wireless Station) | Statements and remains not read |
| Royal Battery, Grassy Island Fort, Fort McNab, Fort Charlotte (Georges Island) | Louisbourg, Canso, Halifax | NHS listings on Wikipedia's lists | Parks Canada pages not read |
| Africville | Halifax (44.6744, -63.6194) | NHS listing | Statement and what stands (park, church replica) not read |
| Peggys Cove: St. John's Anglican (Register 3320), Peggy's Point Lighthouse | Peggys Cove | Listed | Not read |
| Sangster Inn, Clockmaker's Inn, Richmond Hill Farm | Falmouth, Windsor | Register ids 7015, 2908, 6956 | Not read |
| Queens County, Nova Scotia | Liverpool region | No Wikipedia list under the two titles tried ("... Queens County, Nova Scotia") | Try the Register's search or Wikipedia's category |


## Tips
- `start.py` reaches only 15 km: before choosing from a county list, grep every `tools/data_ns_*.py` (names in double quotes as well as single) for the id. Saint Ninian's, Antigonish, was already in `data_ns_hdtv.py` and I found out by its PIN_NOTES entry.
- Wikipedia's "List of historic places in <county>, Nova Scotia" pages have no NRHP rows; `wiki_raw.py --rows` prints 0. The raw text is cached in `research/wikiraw/` and the `{{...}}` blocks carry `name`, `municipality`, `lat`, `lon` and a Register id in `idp` (or in `idm` where `idp` is blank). Halifax's list is titled "List of historic places in Halifax, Nova Scotia".
- `page.py --all -n 60000` on a historicplaces.ca place page read every time at three seconds apart; the `PlaceLatitude` meta tag did not appear in what `page.py` kept, so coordinates came from Wikipedia's list and the geocoder.
- `choose.py --thinnest` exists and worked.
