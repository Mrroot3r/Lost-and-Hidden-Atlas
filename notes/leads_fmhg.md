# leads_fmhg: Leads: Lancaster, Lookout Mountain, Atlanta, Atlantic City and St. Stephen
state: Georgia, New Brunswick, New Jersey, Pennsylvania
region: ga, nb, njs, pae
date: 2026-12-09
places: 5
file: data_leads_fmhg.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. 13 closed, 1 put back, 2 not reached. **Added 5:** Southern Market in Lancaster (Register record, Wikipedia, the Historic Preservation Trust, Lancaster County Magazine, the market's own about page for its days); the Lookout Mountain Hotel, now Covenant College's Carter Hall (Register record and form, Wikipedia: the form gives the opening as June 28, 1928 and Wikipedia June 23, so both are in the text and the place is `mixed`); the 1921 Cyclorama building in Grant Park, Atlanta, now Zoo Atlanta's Savanna Hall (Wikipedia, New Georgia Encyclopedia, Rough Draft Atlanta); St. Michael's Church in Ducktown, Atlantic City (a Waymarking cornerstone post, the Inquirer and WHYY on the 2015 merger; `mixed`, because the diocese said in 2015 it would close and later sources say Masses went on; whether it is in use now was not confirmed); the Todd Mansion in St. Stephen (Canadian Register). Of that last lead's other two buildings, the Ganong factory and the cotton mill site were already on the map (`old-ganong-candy-factory-st-stephen`, `st-croix-cotton-mill-site-st-stephen`). **Gone 3:** Louisville's Orpheum (block cleared for the Hyatt in the 1970s), the old Concordia College campus in Fort Wayne (its halls demolished; the later Saarinen campus is modernist), the Elks club at State Street and South Park Row in Erie (cleared for City Hall). **Nosource 5:** Sacramento's State Fair Machinery Hall, the Pine Meadow power canal, Cincinnati's National Theater (which of two is meant cannot be told), Park Springs Ranch (no readable form, no access), Eagleville Sanatorium (nothing on which buildings are old). **Later 1:** Halfmoon Academy (the town's schools page answered 403 again). **Not reached 2:** the Exeter State Forest roadside pit (esf3) and the Troy waterworks lead stay in the queue. Pins were looked at on the aerial; all sit on the building. Not checked: parking at any of the five, the Covenant College visitor rules, Zoo Atlanta's event-hall opening, red brick at four of the five (St. Michael's front is pale, from a Commons picture).

Counts: handed 16; added 5, onmap 0, gone 3, dropped 0, nosource 5, later 1; not reached 2 (Troy waterworks pumping station remains, roadside pit esf3).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done` refuses any reason with a number such as "500-seat" (it reads 500 as an HTTP error); write numbers like that in words.
- The web fetch tool asks for approval on an address that came from a lead row, not a search; in an unattended run it hangs about five minutes and fails. Search for the page first, or skip it.
