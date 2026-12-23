# leads_tnxs: sixteen leads from the queue, December 23, 2026

## What this batch is

A scheduled leads session took 16 leads from `leadq.py next 16` and settled 12: **6 added, 2 on the map, 2 gone, 2 nosource, 3 later, 1 not touched.**

Added (every fact from a page read in the session):

- **First Baptist Church, 218 Lauderdale Street, Selma** (the 2003 Old Town district form, building 343; the church's own history and service-times pages; Encyclopedia of Alabama). Architects Wilson and Edwards from the church's history; dated 1909 (dedicated), first worship September 1904 in the note. How it came through the January 2023 tornado was not checked; the church's page lists current services.
- **Old Childress County Jail** (Courthouses.co, a Texas Escapes caption, and the 2016 Childress Commercial Historic District nomination). The sources disagree on its year, 1905 or 1924, so the entry gives both and is `conf='mixed'`. The pin was moved onto the small building at the courthouse square's northeast-facing corner by the aerial; not seen on the ground.
- **Ybor City Museum State Park (Ferlita Bakery), Tampa** (Wikipedia, the park's brochure PDF and its 2016 unit management plan). Hours come from the brochure, which is undated; the park's web pages answer 403. Tan brick per the plan, so `brick='no'`, `bcol='buff'`. Filed as `industry` (built as a bakery), with `apart=` to the Ybor City district entry.
- **Indian Shell Mound Park, Dauphin Island** (Wikipedia, Outdoor Alabama, Alabama Indigenous Mound Trail). A Native American site: the managing body, the Alabama Department of Conservation and Natural Resources, invites a self-guided tour on its own page (Outdoor Alabama). No hours or parking were given; no `th=` was set. `check.py` warns that the pin is outside Alabama's coarse outline: it is in the park's woods on the aerial.
- **Southern Aid Society–Dunbar Theater Building, Washington** (the 1986 Register form, Wikipedia, the D.C. Historic Preservation Office, HMdb, Cinema Treasures). The words SOUTHERN AID BUILDING on the frieze plaque are taken from the form's description. Cinema Treasures says the ground floor is a bank; the theatre's interior was not checked. Pin marked `site`.
- **Beadle, Kennedy and East Halls (Madison Historic District), Madison, South Dakota**: the lead was the district. Its 1976 form describes a campus and a street of houses, which the towns job would pass over, so the entry is the district's three Romanesque college halls, with the Egan Avenue houses named. Dakota State University's pages confirm that Beadle Hall stands and reopened in August 2025. Red brick left `?`: the photo of Beadle Hall shows reddish masonry that could be stone or brick.

Closed without a place: the Haskell School in Troy is gone (demolished August 2, 2023, Wikipedia). The Old Lycoming County Courthouse is gone (Courthouses.co: the present courthouse dates from 1968 to 1970, and no demolition year is given). Milton Historical Society hours were on the map already (`cannon-museum-milton`); its hours file `hours_rwqz` already holds the society's page, and the entry's own `hours=` line ("weekends to Dec 27") may now be stale: the society's page says the last open day of 2026 was Friday, December 18, and it reopens in April 2027. The Hall House Hotel in Gurley is named in `gurley-historic-district-gurley`, so it was closed as on the map.

Nosource: the Seeley Farmhouse in Glenville (the Register record's address, 2 Freeman's Bridge Road, is the Lighthouse restaurant's, and nothing read says whether the restaurant is the farmhouse). The Hague Baptist Church (no record, no form, no description; only the town's listing of a working church).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

(The three "later" leads stay in the queue by `leadq.py later`: Prospect Peak Lookout, the 1898 Harnett County Courthouse and the 1880s Leon County Courthouse. The Burr Oak Woods pit, `bowca2`, was not touched: it is a LiDAR candidate and belongs to a LiDAR session through `lidar.py`, as `leads_krso` already said.)

## Tips

- Courthouses.co answered the first two or three requests from `page.py`, then sent a robot check ("One moment, please... your request is being verified") for every page after that. Ask it for the pages you need first, and delete the cached check page in `research/pages/` before trying again.
- `leadq.py done` refuses a reason that names a failed page (403), and rightly: record `later` instead. A lead whose only gap is the year a building came down, where the county's own history pages answer 403 (Leon County, Florida), goes back to the queue.
- Pages that failed: nps.gov/places/prospect-peak-fire-lookout.htm (timed out), summitpost.org (403), docsouth.unc.edu (reset), cms.leoncountyfl.gov and 2ndcircuit.leoncountyfl.gov (403), floridastateparks.org park pages (403; its brochure PDF under /sites/default/files/ reads fine), dsu.edu news pages of 2021 (404).
- The Florida DEP unit management plans (`floridadep.gov/sites/default/files/<Park>_ApprovedPlan_<year>.pdf`) read cleanly through `page.py` and describe each historic building's material and the parking.
