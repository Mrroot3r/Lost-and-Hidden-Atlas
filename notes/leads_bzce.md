# leads_bzce: Leads: Lippitt Mill, Franklin Furnace, Carillon Barracks and more
state: North Carolina, Pennsylvania, Quebec, Rhode Island
region: nc, pac, qc, riprov
date: 2026-12-09
places: 5
file: data_leads_bzce.py

## What this batch is
A scheduled leads session (December 9, 2026) was handed 16 leads by `leadq.py next 16`. Outcomes: 4 added (5 places: one lead held two Register listings), 1 on the map already, 2 gone, 0 dropped, 7 nosource, 1 later, 1 not reached (the Gila County group of listings, which needs a session of its own). Places added: the Lippitt Mill at West Warwick (1809-1810, the Register form of 1974, Wikipedia and the National Equity Fund's page on the unfinished apartment conversion), the Franklin Furnace district and the Mt. Pleasant Iron Works House in Franklin County, Pennsylvania (Park Service records and Wikipedia; both Register forms are not digitized), the Carillon Barracks in Quebec (Parks Canada, the Canadian Register, The Review of 2025: closed since the 2019 flood, so view only) and Old Salem's marker for the pottery kilns on Lot 38 (HMdb's transcription). Not checked: anything on the ground; whether the Lippitt Mill is the white-roofed building at the pin (it fits, the roof does not prove it); where the Franklin Furnace stack stands in its hamlet and whether it shows from the road; which building at the pin is the Mt. Pleasant house; the exact spot of the Carillon Barracks (the list coordinate falls among park trees and the Commons photo by name was taken about 540 m away, so the pin is `area`). Pages that failed: the Indiana Album record for the Grand Hotel, Indianapolis (HTTP 429, lead left as later); monopolycity.com reset the shell's connection and was read with the web fetch tool; an AOL copy of a Franklin County furnaces article answered 404.

Where I hesitated: the Lee-Huckins Hotel (closed as gone, demolished July 1971) has three of its columns lying with a marker at State Fair Park in Oklahoma City, by one blog; with no spot given that is not an entry yet. The Spraker Inn's 1932 marker stands on NY 5 with no building within 200 m on the aerial; no source says whether the inn stands, so nosource rather than gone. The St. John's Hospital lead in Lowell: its 1868 brick main building may or may not survive inside the Saints Campus; no source read said, so nosource.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Lee-Huckins Hotel columns | State Fair Park, Oklahoma City, OK | The Active Historian (2025): three 16-foot columns of the hotel lie on the grass by a sidewalk at the fairgrounds, with a marker | The spot within the fairgrounds, and a second source |
| Hopewell Mills walls | Roaring Brook, South Glastonbury, CT | UConn Stone Wall Initiative (2017): the Historical Society of Glastonbury raised money to restore the mill's stone walls | A description, the spot and who owns the ground |

## Tips
- `geo.py` with a Quebec address and no state at the end searched the whole world and found two other towns' "50 rue Principale"; give Canadian addresses some other way.
- For Canadian national historic sites, historicplaces.ca (Canadian Register) reads in full with `page.py` and gives the character-defining elements; Parks Canada's `parks.canada.ca/en/lhn-nhs/...` pages read too.
