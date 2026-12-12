# leads_nbrp: Leads: the Frank Phillips house in Bartlesville, Monmouth at Natchez, a Parkersburg hardware house that holds the Oil & Gas Museum, and the Santa Fe Trail ruts and graves at Point of Rocks
state: Mississippi, New Mexico, Oklahoma, West Virginia
region: ms, nm, ok, wv
date: 2026-12-12
places: 4
file: data_leads_nbrp.py

## What this batch is
A scheduled leads session (sixteen from `leadq.py next 16`). Outcomes, in `tools/lead_nbrp.py`: 4 added, 2 on the map
already, 2 gone, 2 dropped, 6 nosource, 0 later; none left untouched. Added: the Frank and Jane Phillips House
(Bartlesville; the Frank Phillips Foundation's own tour page gave the hours and prices that the old okhistory.org page no
longer does), Monmouth (Natchez; tour times from the inn's own amenities page; the pin moved from the address match, which
fell in woods, onto the house at the inn's OpenStreetMap point), the W. H. Smith Hardware Company Building that holds the
Oil & Gas Museum (Parkersburg; the Register form and the museum's own page), and the Point of Rocks Historic District
on the Santa Fe Trail near Springer (the Register form's text layer, which form.py's OCR copy misses, and two byway
markers on HMdb). Sources were read with page.py, form.py and wiki_raw.py; web search found addresses. Not checked: Monmouth's
tour price and parking; Point of Rocks's present owner and whether visitors are still welcome (the byway markers invite a
courteous visit on private land, so it is `ask` and `conf='mixed'`; the pin is the district's middle from the form's UTM
corners, `area`); Monmouth's brick (stucco over brick, the kitchen's brick colour not seen: `'?'`). Red brick for the Phillips
house and the hardware building is from the pictures. Places with hesitation: Springfield High School (old building) was
closed as on the map as the 1911 Dome, which the video's row separates from "the new high school"; First Baptist,
Birmingham was closed as gone because its downtown church became a bank's parking lot in 1984 (the source says the bank
bought the site for parking; demolition is the plain reading); Michigan Stadium was dropped as a much-rebuilt working stadium.
Pages that failed: bhamwiki.com (403), landandfarm.com (403), New York's file for the Hillig Castle nomination (404).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Southwestern Bell Telephone Building of 1928 | South Akard between Jackson and Wood, Dallas, TX | Lang and Witchell with I. R. Timlin; Flashback Dallas says it still stands inside the AT&T complex, its bell over the door gone | A second source on what stands and an address; then the aerial |
| Hillig Castle | Washington Mountain, Liberty, NY | Stone house completed 1937 by Otto Hillig, privately owned and refurbished (Sullivan County Democrat) | Position, and whether it shows from a public road |

## Tips
- Point of Rocks, New Mexico: `form.py 94000328` reads the photo-caption scan (754 characters); the full form with a text layer is a different Park Service asset, `https://npgallery.nps.gov/GetAsset/bcc25847-ffec-42ef-aee8-b44ee505d41f`, found by a web search.
- `pyproj` is not installed in the workspace; `pip install --break-system-packages pyproj` converts a form's NAD 27 UTM corners (EPSG:26713 for zone 13).
- HMdb answered `page.py` this session (three marker pages read).
