# leads_spzh: Leads settled, December 2026 (spzh)
state: Connecticut, Louisiana, Michigan, Minnesota, New York, Pennsylvania
region: ctsw, la, mi, mn, nyc, pae
date: 2026-12-07
places: 6
file: data_leads_spzh.py

## What this batch is
Twelve leads from the queue (tools/leadq.py next 12), all settled: 6 added, 2 onmap, 1 gone, 0 dropped, 3 nosource, 0 later.
Added: the United Illuminating Company Building (New Haven), the Hubbell House (Mantorville), the Central Louisiana State Hospital
Dairy Barn (Pineville), the Chester Waterside Station (Chester, PA), the Michigan League (Ann Arbor) and the Endicott batteries at
Fort Wadsworth as one group entry. Onmap: Ottawa House (ottawa-house-parrsboro) and the Confederate Treasury building in Richmond,
which GSA's history says was the 1858 U.S. Custom House (powell-courthouse-richmond). Gone: the Richman Margeson Estate (demolished 2016,
Wikipedia). Nosource: "Rowan Oak Baptist Church" in Hot Springs (no such church found; caption likely garbled), the Fresno YMCA (cannot
tell which building: a 1906 YMCA of unknown fate, or the Julia Morgan building at 2141 Tuolumne remodeled beyond recognition in 1965),
and the Miller Rubber factory in Akron (location and closing found, nothing on what stands).
Sources were read with page.py, wiki_raw.py, form.py, and the web fetch tool for the Bentley Library and University Unions pages
(page.py got 403). Pins looked at on the aerial; Chester was moved off the Commodore Barry Bridge (where the address lookup fell) onto
the station building. Not checked: hours of the Michigan League (its page gives none), the Hubbell House's opening times (its page
says only closed Mondays and Tuesdays), whether a restaurant is in the New Haven building now, who looks after the old hospital
grounds in Pineville and which road gives the best view of the barn, parking at Chester. Hesitations: the New Haven building's date
and architect differ between Yale's archive (1909, R. W. Foote) and Lost New England (about 1910, Foote & Townsend), so it is conf=mixed;
the Hubbell House gives 1856 (its own site, Wikipedia) and 1855 to 1856 (SAH Archipedia), also conf=mixed. The Fort Wadsworth
batteries are one entry pinned at Battery Catlin, since the Park Service names twelve and only Catlin has a page of its own.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- page.py got 403 from bentley.umich.edu and uunions.umich.edu; the web fetch tool read both without an approval prompt (they came from a search).
- An address lookup of a big riverfront site (2501 Seaport Drive, Chester) fell on a bridge 700 m away; the Wikipedia coordinate was nearer.
