# leads_mwcq: Leads settled December 7, 2026
state: New York, North Carolina, Ontario, Saskatchewan
region: nc, nyc, on, sk
date: 2026-12-07
places: 6
file: data_leads_mwcq.py

## What this batch is
A scheduled leads session: twelve leads from `leadq.py next 12`, all settled. Outcomes: 4 added (6 places), 1 onmap, 4 gone, 0 dropped, 3 nosource, 0 later. Added: the George Vanderbilt Hotel in Asheville, now the Vanderbilt Apartments (NC Architects and Builders, WLOS 2023, Mountain Xpress read with the web fetch tool because `page.py` got 403); the Former Capitol Theatre, the Fire Hall and the CNR station in Moose Jaw (all three from the Moose Jaw lead, each from its Canadian Register page, ids 6462, 2673 and 1526; the theatre's hours from the Moose Jaw Cultural Centre's own page, which lists shows only, so `hours='?'`); the old Riverhead post office (Wikipedia and the Register record 88002424; the form is not digitised; the district nomination was not read); the Inglis Falls mill ruins near Owen Sound (Wikipedia and Grey Sauble Conservation's 2023 management plan, a 263-page PDF that `page.py` reads). Onmap: the St. Rose of Viterbo convent is `mary-of-the-angels-chapel-la-crosse`. Gone: the Boston Post Office and Sub-Treasury (the McCormack building stands on its site), the Rennert Hotel in Baltimore (a parking lot, Baltimore Heritage), the Lyric in Bridgeport (demolished 1956, Cinema Treasures), and the Eight Mile Creek truss bridge at Ottawa, Kansas (replaced: Franklin County's project page and BridgeLookup give a new bridge of 2024, and the 2024 Kansas aerial shows no truss). Nosource: the Phoenix Club in Grand Rapids and the Studebaker dealership in Louisville (no way to tell which building the video meant), Corporation Hall in Green Island (only the two HMdb panels, which do not say which corner building).

Not checked: brick for five of the six (only the Vanderbilt Hotel's picture settled it, red); interiors; the Inglis Falls conservation area's hours and the parking fee amount; whether the old Eight Mile Creek truss was moved elsewhere. Pins are address points except Riverhead (Wikipedia point, on the building) and Inglis Falls (Wikipedia point at the falls, `prec='site'`, with the Falls Road lot as parking). The CNR station architect is spelled "Schoefield" in the register; the entry uses John Schofield, the CN chief architect the register describes, as the Atlas already spells him.

Where I hesitated: the Inglis Falls lead named three places (Elora Mill, Inglis Falls, Cabot Head Lighthouse) and only Inglis Falls was added; the other two are in the table below. The Eight Mile Creek bridge was closed as gone from the replacement, though no page read says what became of the truss itself.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Elora Mill | Elora, ON | Named with Inglis Falls in an earlier lead; no Wikipedia article under "Elora Mill" or "Elora Mill Hotel" | A source for the mill's history and its present use and access |
| Cabot Head Lighthouse | Bruce Peninsula, ON | Named with Inglis Falls in an earlier lead; no Wikipedia article under "Cabot Head Light" or "Cabot Head Lighthouse" | A source, the keeper's page for season and hours, a pin |

## Tips
- `photo_find.py look` on four places took about seven minutes with no Commons login: run it in the background from the start.
- Wikipedia's "List of historic places in <town>" raw text gives each row's Canadian Register id as `idm` (or `idf` for a federal one): `historicplaces.ca/en/rep-reg/place-lieu.aspx?id=<idm>` reads in full with `page.py --all`, and its "Function - Category" part gives the present use.
- Mountain Xpress (mountainx.com) answers 403 to `page.py`; the web fetch tool reads it.
