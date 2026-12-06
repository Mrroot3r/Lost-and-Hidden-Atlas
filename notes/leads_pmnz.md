# leads_pmnz: Leads settled: the Newark Orphan Asylum, the Butler Brothers Building in Dallas and two Long Plain buildings in Acushnet
state: Massachusetts, New Jersey, Texas
region: njn, south, tx
date: 2026-12-06
places: 4
file: data_leads_pmnz.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, eleven settled. Outcomes: **added 3** leads (4 places: the Newark Orphan Asylum, now Eberhardt Hall at NJIT; the Butler Brothers Building at 500 South Ervay, Dallas; the Long Plain Friends Meetinghouse and the Long Plain School/Museum in Acushnet, one lead covering both), **onmap 3** (the Douglas, Arizona Grand Theatre / depot / YMCA lead: all three are in `data_az_wkdp.py` and `data_az_cwhm.py`; Georgen House and Noland House in Independence; the Springfield State Fairgrounds dairy building, inside the fairgrounds district already on the map, which the Sangamon County history page says holds beef and dairy cattle barns of 1928 and 1931), **gone 2** (Assembly Hall in Washington, Mississippi, burned 1993, per the "Site of Assembly Hall" marker text on HMdb and MDAH's Mississippi History Now; First United Methodist in Tacoma, sold to MultiCare in 2006 and torn down by June 2008), **dropped 0**, **nosource 3** (Pineville Mill ruin in Killingly; Christ Church, Bridgeport; Birmingham's earlier post office), **later 0**. The Manitoba provincial heritage sites lead (twelve buildings in one row) was not reached and stays in the queue. Sources were read with `wiki_raw.py`, `form.py` (Park Service forms for 73001094, 86001374, 12000413, 78001587; the Texas Historical Commission's copy of 08001299) and `page.py`. Not checked: hours for the two Long Plain buildings (no page of the Acushnet Historical Society's own was found; Wikipedia's "weekend tours" is in the access note only), parking for all four, whether the public may enter Eberhardt Hall, and what the Butler Brothers Building looks like since its 2016-on renovation into a hotel and homes (its brick may still be under 1950s-60s panels and stucco, so brick is '?'). No build dates recorded: no source gave a cornerstone, groundbreaking or day work began.

Hesitations: the Tacoma lead's video said only "first methodist"; First United Methodist is the one I found and it is gone, and the demolition is known from the Everett Herald's 2006 report of the sale and planned demolition plus a 2008 news piece reproduced on a local blog, not from a newspaper page itself. The fairgrounds dairy building was closed as on the map because it lies inside the district entry; no source read names a building called "Dairy Building" as such. The Butler Brothers Building is a non-contributing building in its Register district (because of the later cladding) and is `conf='mixed'`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py look` on one place took more than two minutes (Commons, no login): run it with output to a file and a long time limit from the first try.
- `facts.py` refuses half floors ("3½"): a 3½-storey building has to leave `floors` out.
