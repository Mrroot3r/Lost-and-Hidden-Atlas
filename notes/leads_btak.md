# leads_btak: Leads finished (December 10, 2026)
state: Montana, New York, Tennessee, Wisconsin
region: mt, nyc, tn, wi
date: 2026-12-10
places: 4
file: data_leads_btak.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. 15 settled: 4 added, 1 on the map already, 5 gone, 3 dropped, 2 nosource, 0 later; 1 not recorded (the LiDAR candidate msf4, below). Added: the Brooklyn Academy of Music's Peter Jay Sharp Building (Wikipedia, BAM's own history page; the two give different cornerstone dates, May 25, 1907 and April 1906, so the entry is `conf='mixed'` and both are given); the Capitol Theater inside Madison's Overture Center (UW–Madison's Overture Center collection, Cinema Treasures, Overture's fact sheet for building hours); Reed's Fort Post Office in Lewistown, Montana (National Register record and form 10000545; pin from the form's UTM reference); and the Bellwood Furnace ruin on Cross Creeks National Wildlife Refuge, Tennessee (U.S. Fish and Wildlife Service history and rules pages, HMdb's Stewart County iron marker; pin is the federal names file point, where the bare-ground LiDAR shows a raised oval mound in trees, not confirmed on the ground to be the stack; `conf='mixed'`). Pages that failed: lostnewengland.com and banknotehistory.spmc.org refused the shell (the first was then read with the web fetch tool); the Cross Creeks visit pages and brochure answered 404, so refuge rules came from its law-enforcement page and main page. Not checked: interiors, Capitol Theater's outside on a picture (brick '?'), Bellwood's brick and how much of the stack stands, BAM's visiting hours (none on its visit page).

Leads I hesitated on:
- Capitol Theater, Madison (Le5ebc296e7): first recorded by mistake as onmap at the Orpheum (whose text only mentions it), then corrected in the outcome file to added `capitol-theater-madison`.
- Reed's Fort Post Office: the Register list and the federal names file put it about 200 to 250 m north of the form's UTM point, among houses; the UTM point falls in a small park with trees, which matches the form's "city park setting", so the pin stays there (`prec='site'`). Worth a look on the ground. The same lead row named the Symmes Park Minuteman missile (HMdb 143339: installed 1968, dedicated 1969) and the Carnegie library (already on the map); the missile was not added.
- Massasoit-Pocasset Bank, Fall River: closed nosource. The downtown district form says the Massasoit Bank building was at 29 Bedford Street until the 1928 fire; nothing read says whether an 1889 bank building survives.
- City National Bank, Dallas: closed gone on Flashback Dallas, whose author places it where One Main Place stands; the 1963 demolition year is from a reader's comment there, so it is recorded as c1963.
- Endor Iron Furnace: dropped for want of any managing body's page saying the public may visit; it should come back if Lee County or the state opens the site or the greenway reaches it.
- Time and the Valleys Museum: dropped as a 2011 building with a recreated farm (one 1870s barn moved and put up again).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Walled farm site, candidate msf4 (lead L42af3a93ba, left open) | Monroe State Forest, MA (42.699552, -72.999870) | The Greylock sheet of 1898 (MA_Greylock_352741_1898_62500_geo.tif), read with `lidar_sheet.py sheet`, draws a small solid building symbol on the north side of the road just west of the sheet's east margin, at the ticks: the map building the Hawley and Rowe sheets could not show | A LiDAR session to change the verdict in the unit ledger (`lidar.py mark`, then `check` and `draft`); this leads run could not touch the ledger |
| Symmes Park Missile | Lewistown, MT (47.070924, -109.414810, Register list) | A Minuteman I-B on display, installed November 5, 1968, dedicated May 17, 1969 (HMdb 143339) | Whether the Atlas wants it (a curio); Register 100006312 has no record or form online |

## Tips
- A Register form's UTM reference may sit a couple of hundred metres from the Register list point (Reed's Fort Post Office); look at both on the aerial before choosing.
- `leadq.py done` will not replace an outcome already recorded in the same session; a wrong one has to be mended in the session's own `lead_<letters>.py` row by hand.
- For a LiDAR lead that needs another sheet read, `lidar_sheet.py maps <lat> <lon>` then `get` and `sheet` does it in three commands.
