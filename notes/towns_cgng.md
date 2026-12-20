# towns_cgng: Connecticut town centres: Durham, Pomfret and Ridgefield
state: Connecticut
region: cte, cthv, ctsw
date: 2026-12-20
places: 3
file: data_towns_cgng.py

## What this batch is
Three town centres (cat town, one entry each) from the National Register's historic districts the Atlas lacked: Durham (Main Street Historic District, 86002837), Pomfret Street (98000372) and Ridgefield Center (84000817). Each was written from the Register nomination form read with form.py (text layer), plus Wikipedia read with page.py (Durham, Pomfret, Ridgefield) and the Ridgefield Historical Society's home page. Every building named carries the year the form gives. Districts shown by gaps.py: 12 (Connecticut, 148 of 348 are town centres).

Checked: pins looked at on the aerial (Durham moved from the Park Service point, in a field, to the Town Green beside the Town Hall; Pomfret on Christ Church; Ridgefield on Main Street at Catoonah Street). The smoke test passed on the build. Not checked: nothing was seen on the ground; hours of the churches, libraries and museums are not recorded (hours not read); the parking lots are OpenStreetMap lots on no mapped public land, so the entries say whose they may be. Pomfret has no parking point because the only mapped lot sits inside a school campus. Keeler Tavern's own site would not open from here, so its museum status rests on the Wikipedia article. Brick: Pomfret 'some' (the form says the school buildings are brick and wood), Durham and Ridgefield '?'.

Where sources differ: Christ Church, Pomfret, is "completed in 1883" in the form's text and inventory, while another passage of the same form dates the published designs 1885; the entry says 1883. Rectory School is founded 1925 in the form and 1920 on Wikipedia; the entry does not give a year.

Set aside: Branford Electric Railway HD (83001278, notwanted: a trolley line), Haddam Center (89000012, nosource: scanned form unreadable by OCR), Chaplin (78002856, nosource: the form holds only photo captions) and East Haddam (83001273, nosource: the form holds only photo captions). Not looked at: Sharon Valley, East Granby, Guilford, Old Lyme and Stratford. Old Lyme's form is a poor scan whose dates are misread by OCR; Guilford's and Stratford's nearest Atlas places are close and need a check that they are not the same town under another name.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Keeler Tavern Museum | Ridgefield, CT (132 Main Street) | Tavern of about 1760, Cass Gilbert's home from 1907 (the Register form) | Its own page, for hours and a place entry |
| Florence Griswold House and Lyme Art Association | Old Lyme, CT (Lyme Street) | Belcher house of 1817 and Platt gallery of 1920, per the Old Lyme form (OCR) | A clean source for the dates |

## Tips
- Several Connecticut forms (Haddam, Chaplin, East Haddam) are photo captions or bad scans; gaps.py could mark such districts as likely nosource before a session spends time on them.
- The Park Service's district point can be a field at one end of the street (Durham) or a private lawn (Pomfret); look before trusting it.
