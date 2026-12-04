# pe_qzwn: Prince Edward Island, third pass
state: Prince Edward Island
region: pe
date: 2026-12-04
places: 16
file: data_pe_qzwn.py

## What this batch is
Sixteen places in all three counties of Prince Edward Island (115 places on the map before, 131 after): Covehead Harbour Lighthouse, Strathgartney Homestead, Uigg School, the DeSable Free Church of Scotland, the former Tignish convent (now an inn), Zetland Masonic Lodge in Alberton, St. Anne's at Lennox Island, the Palmer Road church, the former Caledonia Presbyterian church, St. Andrew's at Cardigan, Winsloe South United Church (a rural brick church), Wright's front and back range lights at Victoria, the Barachois Inn at Rustico, St. Mark's at Kensington (a Harris church) and Silver Bush at Park Corner. The province was drawn by `choose.py --thinnest`. Every fact comes from the Canadian Register of Historic Places statement of each place (historicplaces.ca, read with `page.py --all`); the ids came from the Wikipedia lists of historic places by county. Pins were checked on the aerial sheet (no LiDAR exists for the province at useful resolution). Not checked: hours and opening seasons for every place, interiors, owners (the Register often gives none), and the colour of the brick at Winsloe South. Pictures were found with `photo_find.py`; Strathgartney and Caledonia have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Victoria Main Street streetscape | Victoria, PE (46.2149, -63.4912) | About a dozen Register buildings (Orient Hotel, Victoria Village Inn, Landmark Café, houses on Main, Nelson, Howard and Russell Streets) | A single `town` entry; not read |
| Lime kiln, Zita Boudreault property | Three Rivers, PE (46.1732, -62.6068) | Register 11369: stone base of a lime kiln of the 1880s, overgrown in woods on private land | No public way to see it |
| Institute Hall, Alberton; Knutsford School | Alberton (46.8131, -64.0637); Knutsford (46.6978, -64.2774) | Register 16482 and 1673: wooden hall of 1877–79; rural school of 1875–79 | Not written up (time) |
| Orwell Church and Orwell School | Orwell Corner (46.1569, -62.8348) | Register 4602 (1861, Gothic Revival, closed 1978) and 4591 (school, 1895) | Part of the Orwell Corner Historic Village already on the map |

## Tips
- Rural Register points were within 40 m for most, but not for St. Andrew's at Cardigan (125 m, on a road) or Strathgartney (the NHS list point was 150 m off); Silver Bush's point was 600 m from the museum at the address OpenStreetMap geocodes (`nom.py "<street address>, PE"` found it).
- `pincheck.py --batch` needs a PIN_NOTES entry for every place before it will run.
- Wikipedia's lists give a Register point for every row, and `{{HPC row}}` lines can be read by splitting `research/wikiraw/<list>.txt` on `{{HPC row`.
