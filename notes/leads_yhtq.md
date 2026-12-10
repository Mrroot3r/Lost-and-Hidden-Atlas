# leads_yhtq: Leads settled: a Salem AME church, Oak Place in Akron, a Jackson bank tower, the Kaskaskia Bell, a Catskills Irish hotel, a tripoli mill and Leesburg
state: Idaho, Illinois, Michigan, New Hampshire, New Jersey, New York, Ohio
region: cat, id, il, mi, nhw, njs, oh
date: 2026-12-10
places: 7
file: data_leads_yhtq.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all settled. 7 added, 1 on the map already, 3 gone, 3 nosource, 2 later, 0 not reached. Added: Mt. Pisgah AME Church at Salem, NJ (New Jersey Historic Trust page and the HMdb marker; they disagree on the building year, about 1871 against 1878, so `conf='mixed'`); the Lewis Miller House (Oak Place) in Akron (Register record and Clio); the Jackson County Tower Building in Jackson, MI, taken as the "Union Bank" of the video (The Skyscraper Center and Wikipedia's Peoples National Bank article; that the video meant this building is a reasonable reading, not certain); the Kaskaskia Bell State Memorial (Illinois DNR's own page for hours, Wikipedia); the Weldon House at East Durham, NY (Wikipedia only: whether it still takes guests was not found, `conf='mixed'`); the Livermore Tripoli Company mill ruins off Tripoli Road, NH (Wikipedia, White Mountain History, the Concord Monitor, New England Trail Finder); and Leesburg, Idaho (Register record and the 1980s survey that serves as its form, Forest Service brochure, Wikipedia). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; Clio and utahrails.net with the web fetch tool. Not checked: anything on the ground; red brick (all `'?'`: no source names the colour, and the one clear picture, of Oak Place, might be painted brick); service times for Mt. Pisgah; Forest Service fees on Tripoli Road; the road to Leesburg; whether the Jackson tower's lobby is open. The Tripoli and Leesburg pins mark the area only. Kaskaskia's pin is Wikipedia's coordinate on a clump of trees; LiDAR shows a small footprint under them.

Closed: Fort Reno (DC) on the map as `reno-school-dc`, which was what its row suggested. Gone: the Wayne Hotel in Fort Wayne (burned 1975 as the Rosemarie Hotel), the Mammoth Rink in Philadelphia (rowhouses since about 1890), the Bushwick Democratic Club House (destroyed by fire after 1970). Nosource: the Grand Central Mine headframe in Utah (nothing after the 1979 form says whether it stands); Staub Memorial / Sunnyside Congregational in Portland (Wikipedia's stub gives no date or present use); the Wichita high school "with columns" (cannot tell which building). Later: Lu Lu Temple, Philadelphia (Historical Society of Pennsylvania record 403; nothing read gives its address or fate), and Union Methodist, Fall River (pluralism.org 403, the MHC Fall River report 404).

Hesitations: the Jackson tower (which building the video meant); the Weldon House (one source); Leesburg's `material` fact is "log" because the form says most buildings are log, not all.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `form.py` reads Leesburg's Register entry (75000634) as a 494,000-character survey report; grep the kept copy for "remain|cabin|Forest Service" rather than reading it.
- A region code must be from `tools/states.py` (`njs`, `cat`, `nhw`), not the state's letters; `check.py` catches it only at publish time.
