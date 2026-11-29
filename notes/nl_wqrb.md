# nl_wqrb: Newfoundland and Labrador: the Strait of Belle Isle, Notre Dame Bay, the Avalon and Burin ends, Labrador
state: Newfoundland and Labrador
region: nl
date: 2026-11-29
places: 13
file: data_nl_wqrb.py

## What this batch is
Thirteen places in the parts of Newfoundland and Labrador the earlier batches reached least: the Strait of Belle Isle and Northern Peninsula (Red Bay, Point Amour, Port au Choix, St. Anthony), Notre Dame Bay (Boyd's Cove), central Newfoundland (Grand Falls-Windsor), the north and south ends of the Avalon (Grates Cove, Cape Pine, Argentia, Avondale, Petty Harbour), the Burin Peninsula (Grand Bank) and Nain on the Labrador coast. Each was written from its Canadian Register of Historic Places statement; hours came only from web search results quoting Parks Canada, seethesites.ca and MuseumsNL, and are said to be so. Not checked: anything on the ground; whether the Argentia battery, Cape Pine tower, Petty Harbour station or Nain church can be entered; Port au Choix hours; Grenfell House hours (a tourism listing only). Pins: the Register points for Grates Cove, Grenfell House and Harmsworth Hall were wrong (in the sea, in the harbour, 9 km off); they were replaced from OpenStreetMap or the Heritage Foundation's map links. The Grenfell House pin is still only an area (a Commons photograph of the house is about 600 m from it). Red brick: only Harmsworth Hall (orange-red in a Commons picture); others wood or stone or unchecked. Pictures from Commons were chosen for 11 of 13 (none for the Thorndyke or the Argentia battery).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Grenfell House exact position | St. Anthony, NL (about 51.3618, -55.5878) | Register point is in the harbour; the Heritage Foundation's link falls in woods by the hospital; a Commons picture is about 600 m from that | The house's true spot (227 West Street per a tourism listing) |
| Okak Moravian mission | Labrador coast (57.5648, -61.9809) | National Historic Site; abandoned 1919 (Register list) | A source saying whether anything stands and whether visits are allowed |
| Bay Bulls Harbour, Fermeuse graffiti rocks, Fleur de Lys soapstone quarry, Woody Point group, Twillingate Ashbourne premises | Avalon, Northern Peninsula, Notre Dame Bay | Registered or municipal heritage sites in the Wikipedia lists | Each needs its Register statement and access |

## Tips
- Register list points can be kilometres wrong (Grates Cove in the sea, Harmsworth Hall 9 km off): check each pin on the aerial; heritagenl.ca page links (`q=lat,lon`) and OpenStreetMap were right more often.
- `tools/wiki_raw.py` cannot open the Wikipedia "List of historic places in ..." pages with `--rows`; read them as raw text and split on `| name =`. The Register id for a provincial listing is its `idp`, for a federal one `idf`.
- `tools/page.py --all -n 9000` on a historicplaces.ca id gives the whole statement; without --all only a few sentences print.
- Commons coordinates could not be read from the API (rate-limited); `photo_find.py look` prints the distance from the pin, which exposed the bad Grenfell pin.
- One web search result contained text addressed to an AI summarizer; it was ignored.
