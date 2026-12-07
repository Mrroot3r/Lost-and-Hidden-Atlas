# leads_qtwk: Leads: an Armenian church, a fort turned internment camp, a log cabin and three more
state: California, New Hampshire, New York, North Dakota, Texas, Utah
region: ca, cny, nd, nhl, tx, ut
date: 2026-12-07
places: 6
file: data_leads_qtwk.py

## What this batch is
A scheduled leads run (sixteen leads from `leadq.py next 16`; outcomes in `tools/lead_vbpy.py`). Handed 16: **6 added**, 0 onmap, **2 gone**, 0 dropped, **8 nosource**, 0 later, none left undone. Added: Holy Trinity Armenian Apostolic Church in Fresno (Wikipedia, the parish's services page, Register record); the Johnson City Square Deal Arch (WNBF articles of January, September and October 2026, Wikipedia); the Dudley House in Exeter, New Hampshire (Register record and form, Wikipedia); Fort Lincoln at Bismarck, now United Tribes Technical College (Wikipedia, the Densho Encyclopedia, the college's memorial page); the Moab Cabin with the Elk Mountain Mission marker beside it (Wikipedia, Register record, HMdb, JacobBarlow.com, Moab Happenings); Camp Peña Colorado in Post Park near Marathon, Texas (Wikipedia, Brewster County's facilities page, HMdb, Texas Time Travel). Gone: the Buffalo Brewing Company brewery in Sacramento (PCAD marks it demolished) and the Mount Royal funicular (dismantled 1920). Nosource: the Cincinnati Altenheim, the Spring Family store at Shawnee, Mason and Finley in Tacoma, the Hotel Grand View in South Bend, the Delaware County Orphans' Home and the Muncie Elks lodge, First Baptist in Sioux Falls, and the Webster Wagner House. Pages that failed: the Queen City Tour blog post on the Altenheim (404), the South Bend history museum page (403), fortwiki's Fort Peña Colorado page (404), South Bend's document viewer (drawn by script). Not checked: anything on the ground; hours for Post Park, the Moab church grounds and the Fort Lincoln campus; parking at Fort Lincoln and Post Park. Build dates recorded for Holy Trinity (ground, cornerstone, consecration) and the arch (work begun, dedication).

Where I hesitated: **the Johnson City arch** is marked standing with conf='mixed' because the last report read (October 30, 2026) had it being reassembled, not finished. **Fort Lincoln**: Wikipedia's point fell in a field west of University Drive; the pin was moved on the aerial to the middle of the college's older buildings, prec='area'. Access is 'ask' (a working campus whose page says visitors to the internment site have been welcomed with the college's guidance); it is not reservation land and the subject is the Army post and internment camp. The founding year differs (1895 in Wikipedia; "first decade of the twentieth century" on the college's page): both given. **Moab Cabin**: the Register says about 1893, the marker beside it about 1881; both given. It stands on church grounds by the sidewalk, so access is 'view'. **Dudley House**: the form says built by a timber merchant as a speculation, Wikipedia says for Dr. William Perry; both given. The "Exeter waterfront" half of that lead (Register district 80000299) was not written up as a place of its own. **Webster Wagner House**: sources show it decaying with a demolition permit in 2014 and pictures to 2016; none says whether it stands, so it was closed as nosource rather than gone. **Delaware County Orphans' Home**: one blog says the 1890 home still stands, Minnetrista's page says it "was located" on its East Lawn; closed as nosource.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Exeter Waterfront Commercial Historic District | Exeter, NH (Water, High, Front and Chestnut streets) | Register 80000299 (1980, enlarged 1986 with the Exeter Manufacturing Company mill); Wikipedia: brick Water Street rebuilt after mid-19th-century fires, the Gilman grist mill on Kimball Island | A pin and a choice of what to show (the mill complex or the grist mill may make better single entries) |

## Tips
- `tools/smoke.js` takes a served address, not a folder: `(cd dist && python3 -m http.server 8766 &)` then `node tools/smoke.js http://localhost:8766/web/ <id>`.
- A Wikipedia point for a campus or reservation-era post can sit in an empty field: look at a 500 m view (`look.py`) round the college's own address before trusting it.
