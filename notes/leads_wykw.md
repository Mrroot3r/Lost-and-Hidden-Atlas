# leads_wykw: Leads settled: Cargill Pool Elevator, Buffalo
state: New York
region: wny
date: 2026-12-22
places: 1
file: data_leads_wykw.py

## What this batch is
A scheduled leads run. Sixteen leads were handed out by `leadq.py next 16`; 15 were settled or put back, one was not reached. Outcomes: added 1, onmap 0, gone 5, dropped 1, nosource 6, later 2, not reached 1.

Added: the Cargill Pool (Saskatchewan Pool) Elevator on Buffalo's Outer Harbor, from Wikipedia and the Industrial Heritage Trail marker (HMdb 85748); pin looked at on the leaf-off aerial (the bins stand on the pier); brick settled as no (concrete) from the 2011 Commons photograph; parking is a mapped lot on Buffalo Harbor State Park land. Not checked: who owns it now (Wikipedia names South End Marina, but also says an unnamed bidder bought it at auction in 2013, so `conf='mixed'`); its present use; the interior.

Gone: University Homeopathic Hospital, Ann Arbor (North Hall, demolished 2014); Markham House, Atlanta (burned 1896); Oglethorpe Park, Atlanta (Exposition Cotton Mills demolished 1952); Park Street School, Milwaukee (torn down about 1928 for a Boys' Tech addition); Long Lake West / Sabattis (burned 1908; Adirondack Explorer says nothing of the town remains but a Scout camp's gates, a club and the sign).
Dropped: Col. Sidney Berry House, Northumberland (an ordinary private farmhouse seen from the road).
Nosource: old Chemung County jail, Elmira (1879 history describes the 1850 and 1872 jails; nothing says either stands); Spike Cutting Machine, Bridgeton NJ (an OpenStreetMap point only); Hough's Cave, Martinsburg (only the marker; no page says the 2014 search found it); First Methodist Episcopal Church, South, Dallas (only the Texas marker text; nothing on the 1926 building itself, and the video's "standing in part" cannot be tied to a building); Knights of Pythias Orphans Home, Springfield OH ("mostly demolished" in 1944, some buildings reused as Mercycrest; nothing on what stands now); Aurora Steam Grist Mill (demolition begun 1992; nothing says whether walls are left).
Later: Rickly Memorial Hospital, Springfield OH (Springfield News-Sun answered HTTP 429); Red Mountain Park mines, Birmingham (redmountainpark.org and its trail-map PDF reset the connection; bhamwiki answered 403).
Not reached: the bundle of six furnaces (Keep Tryst, Shannondale, Avalon, Charlotteburg, Mount Hope, Hacklebarney), left in the queue. It is six places in one lead; a session that takes it may do better to give each furnace a row of its own.

Hesitations: the Dallas church was closed as nosource rather than later, because the one page that failed to help (SAH Archipedia, "First United Methodist Church (First Methodist Episcopal Church, South)") opened and turned out to be a church in Terrell. Hough's Cave was closed as nosource rather than dropped: the marker stands on a public road, but no source says where the cave is.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `springfieldnewssun.com` answered HTTP 429 to `page.py`; `redmountainpark.org` (and `oldsite.redmountainpark.org`) reset the connection; `bhamwiki.com` answered 403.
- A lead that bundles several places (the six furnaces from `furn_midatl_futw`) can only get one outcome from `leadq.py`, so it is hard to settle in a leads run.
