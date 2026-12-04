# leads_gabc: Leads settled: a West Virginia covered bridge, Heart's Content cable houses, a stone house in Independence and the Iowa Masonic Library
state: Iowa, Missouri, Newfoundland and Labrador, West Virginia
region: ia, kcmo, nl, wv
date: 2026-12-04
places: 4
file: data_leads_gabc.py

## What this batch is
A leads session started by a schedule: twelve leads from `tools/leadq.py next 12`. Outcomes: 4 added, 0 on the map already, 1 gone, 5 nosource, 1 dropped, 1 later (all in `tools/lead_gabc.py`). Added: the Sarvis Fork Covered Bridge near Sandyville, West Virginia (Wikipedia, the West Virginia Department of Transportation's page, SAH Archipedia, West Virginia Explorer); the Cable Staff Houses #1 and #2 at Heart's Content, Newfoundland, as one entry for the duplex (the two Canadian Register statements, Heritage NL's encyclopedia page read with the web fetch tool); the John and Adele Georgen House in Independence, Missouri (the National Register record and the Missouri state copy of the form, found by `form.py`, which the lead had called not on line); and the Iowa Masonic Library and Museum in Cedar Rapids (Wikipedia, SAH Archipedia, the Grand Lodge of Iowa's library and contact pages, which gave the hours). Gone: Luna Park, West Hartford (connecticuthistory.org: razed in the 1930s, a Home Depot on the site). Nosource: the Kalamazoo "seven churches" card (no names), Lynn's "police station" (no building can be told), the Boston Trade School for Girls (three buildings over its life; the video does not say which), the "Old Lock 33 Wall" at Mindenville (nothing read describes it), and Enterprise Plantation (no source places the house among the Patout sugar factory's grounds). Dropped: the Long Moss Plantation House at Canton, Mississippi (a private home moved onto a private rural lot; no known way to see it). Later: First Baptist Church, 14th and K, Lincoln (what became of the 1888 church is not said by KLKN or Waymarking; History Nebraska answered 403 and memories.ne.gov reset the connection).

Not checked: nothing was seen on the ground. The Heart's Content pin marks only the general area (the Register's one point for both halves lands in a field among houses; which house is the duplex could not be told on the aerial). The Sarvis Fork bridge has no mapped parking. The builders of the Sarvis Fork bridge differ between sources (both versions given, `conf='mixed'`); the Heart's Content houses' dates differ within and between sources (1879 commission, 1882, 1888; all given). Red brick was left `'?'` for the bridge and the cable houses. No build dates recorded: the Georgen form's "apparently began in 1904" is hedged, and the other sources give only spans.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cable Avenue Municipal Heritage District | Bay Roberts, NL (47.5966, -53.2538, Wikipedia's Avalon list) | Named on the Canadian Register (id 19611) | The statement: historicplaces.ca reset the connection for this one page while the Heart's Content pages read |
| First Baptist Church of 1888, 14th and K | Lincoln, NE | KLKN-TV: built 1888 at 14th and K; the congregation moved to a new building at 13th and K in 1965 | Whether the 1888 church stands (History Nebraska 403; memories.ne.gov reset) |

## Tips
- `form.py` found the Georgen House form at Missouri's 2025 address although the lead said "not on line": re-run `form.py` on any Missouri lead that says the form could not be read.
- `historicplaces.ca` and `heritage.nf.ca` reset the connection to `page.py` for some pages and not others in the same minute; the web fetch tool read heritage.nf.ca.
- The leadq outcome file is named with its own four letters (`lead_gabc.py` here), not the data file's; name the data file and batch after the lead file, or rename once the first outcome is recorded.
