# leads_hfef: Leads settled: five Brandon heritage sites, the Natural History Museum and two more
state: District of Columbia, Louisiana, Manitoba, New Brunswick
region: dc, la, mb, nb
date: 2026-12-22
places: 8
file: data_leads_hfef.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. Outcomes: 4 added (8 places), 2 on the map already, 3 gone, 0 dropped, 4 nosource, 3 later, 0 not reached.

Added: the Brandon lead from `mb_wqzd` (Provincial Heritage Sites 011, 015, 018, 024 and 104; 060, Villa Louise, was already on the map) became five places, each read from the Province of Manitoba's own site page: Paterson/Matheson House, the 1884 Brandon Court House, Brandon Normal School, the Merchants Bank Building and St. Matthew's Anglican Cathedral (the lead is recorded as added under St. Matthew's). Also the National Museum of Natural History in Washington (Wikipedia; hours from the Smithsonian's MySmithsonian page, as the museum's own visit page and si.edu answered 403), the Michel Prudhomme House in Opelousas (National Register record, the City of Opelousas walking tour, an Opelousas Daily World article reprinted on Yahoo News) and the Acadian Battlefield at Hillsborough, New Brunswick (Canadian Register).

On the map already: Wichita VA hospital (wichita-va-hospital-1932), the Houghtaling farm and lime kiln. Gone: the Sodus Point coal trestle (HMdb 79660: burned 1971, a marina on its footprint), the Provident Life & Trust bank in Philadelphia (Wikipedia: demolished from 1959), the Dubuque Elks lodge (Encyclopedia Dubuque: torn down 1975). Nosource: the Troy River Street reader's tip, the earlier Davidson County courthouse, Pittsburgh's Franklin School, the Whitehall D&H shops. Later: Prospect Bluff (every Forest Service page answered 403), the Bay State House in Worcester (MHC town report 404; the 2012 Telegram column behind a paywall), the Crescent Furniture factory in Evansville (city-countyobserver.com refused the connection).

Hesitations:
- Brandon: pins are address lookups that sit on buildings on the aerial; the Normal School pin may be on a neighbouring wing. Brick was settled only for Paterson/Matheson and St. Matthew's (Commons pictures by Abbeywood); the other three are '?'. None of the Province's pages gives hours; all are view-only.
- Michel Prudhomme House: the City's page gives both 1128 and 1152 Prudhomme Circle and two telephone numbers; the Register gives 1775, the City "c. 1770"; conf='mixed', acc='ask' (tours by appointment), pin marks the area because the aerial is blurred under trees.
- Acadian Battlefield: the address point fell on a small building beside the marsh; the cairn could not be seen, so the pin was moved onto Main Street and marks the area. The owner of the field is not stated anywhere read: view-only.
- National Museum of Natural History: hours read from my.si.edu, not the museum's own visit page (403).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- In a `leadq.py done` reason, a street number such as "407" reads as an HTTP error to the failure check (`lookrule._FAILED`) and the row is refused as a failed page; leave the house number out.
- my.si.edu/locations/... reads with `page.py` where naturalhistory.si.edu and si.edu answer 403.
- The Province of Manitoba's site pages (gov.mb.ca/chc/hrb/prov/pNNN.html) all read in full with `page.py --all`; the Brandon addresses geocode exactly with `geo.py`.
