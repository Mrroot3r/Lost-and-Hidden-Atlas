# leads_jpte: Leads settled: Troy NH depot, Lowman schoolhouse, Charlestown taverns, Dallas Allen Building
state: Maryland, New Hampshire, New York, Texas
region: md, nhs, tx, wny
date: 2026-12-22
places: 4
file: data_leads_jpte.py

## What this batch is
A leads session started by a schedule (PROMPTS.md job 3), sixteen leads from `leadq.py next 16`. Outcomes (in `tools/lead_jpte.py`): 4 added, 4 on the map already, 2 gone, 3 nosource, 3 later, 0 dropped; none left untouched.

- **Added:** the Cheshire Railroad depot at Troy, NH (the Town of Troy's depot page for the Troy Historical Society's hours, NH State Parks for parking, Nashua City Station timetables; no source read gives the depot's building date, so `years` is empty and `conf='mixed'`); Chemung District School No. 10 at Lowman, NY (the National Register record and Wikipedia only; the form is a placeholder; owner, use and interior not checked; pin moved 25 m off the crossroads onto the small building beside the road, `prec='site'`); the Indian Queen Tavern and Black's Store at Charlestown, MD (the 1975 Register form and the Maryland Historical Trust page; nothing read after 1997 says they still stand, though the aerial shows houses at the address); the Allen Building in Dallas (the City of Dallas preservation page and the 2014 Dallas Landmark nomination; dates recorded in `built_dzyf.py`, work begun 1925, opened August 2, 1926).
- **On the map:** Grates Cove walls (`grates-cove-walled-landscape`); the Lawrence trail swales (`first-umc-trail-swales-lawrence-ks`); the Sherburne Historic Park lead (`sherburne-district-schoolhouse`), whose entry in `data_scho_exwh.py` was brought up to date from the Town of Sherburne's Historic Park pages: the schoolhouse belongs to the Historic Park, with its original blackboard, desks and bell, and the park holds three more small buildings. No opening hours were found, so it stays `view`.
- **Gone:** the 1892 Equitable Building in Atlanta (Wikipedia: demolished 1971); the Funke Opera House in Lincoln (Cinema Treasures: demolished January 1940).
- **Nosource:** the Nunda canal warehouse (the walking tour does not say if it stands); the Columbian Club in Dallas (which clubhouse is meant cannot be told); the "Congregational church beside the Ladies Library" in Traverse City (the building next door is Central United Methodist, already on the map; the video's name and date fit no building found); St. John's Hospital, Sioux City (nothing found).
- **Later:** O'Keefe Ranch update (okeeferanch.ca 429, Castanet 403); St. Joseph's Hospital, Sioux City (the parish's page on ecatholic.com 403); Janesville city hospital (Wisconsin Historical Society property records 403).

Red brick: the Troy depot is a wooden depot with a red brick chimney in a 2021 Commons photograph (`some`); the other three are `?` (no picture was looked at; the Allen Building's brick colour is not stated by its sources). Pictures: Troy got the Commons photograph; the Allen Building had none that fit; the other two have Wikipedia pictures. Hesitations: the Troy depot rests on its operator's page and timetables with no building date; the Charlestown taverns rest on a 1975 form and a 1997 state photograph.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Troy depot's building date | Troy, NH | Troy Village Historic District form (02001500) is a scan whose text layer is unreadable; the Troy walking-tour pamphlet (squarespace PDF) answered 429 | A date for the depot, from the walking tour or the district form |

## Tips
- `wisconsinhistory.org/Records/Property/...`, `castanet.net`, `okeeferanch.ca` (429) and `history.nebraska.gov` answered page.py with 403 or 429 on this day.
- `dallas.gov` cannot be reached from the shell, but the same pages on `dallascityhall.com` read in full with page.py (the Dallas Landmark nominations are PDFs with text layers).
- `leadq.py done` refuses a reason that mentions a page answering 403 even when another source settled the lead: leave the failed page out of the words.
