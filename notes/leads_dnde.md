# leads_dnde: Leads settled, December 7
state: Arizona, New York, Oklahoma, Quebec
region: az, mohw, ok, qc
date: 2026-12-07
places: 4
file: data_leads_dnde.py

## What this batch is
A scheduled leads session: 16 leads from `leadq.py next 16`, all settled or deferred. Outcomes: 4 added, 0 on the map, 3 gone, 2 dropped, 6 nosource, 1 later, 0 not reached.

Added: the Moulin Michel de Gentilly at Bécancour (fieldstone seigneurial mill, now a museum; sources disagree on 1774 or 1783, so `conf='mixed'`; summer hours not checked; Quebec's heritage register page could not be read, it is drawn by script); Kinishba Ruins on the Fort Apache Reservation (the Fort Apache Heritage Foundation, chartered by the White Mountain Apache Tribe, invites visitors on its own page and says they check in at the Fort Apache museum first; Wikipedia and Discover Gila County say a tribal permit is needed, so `acc='permit'`; what stands of the walls today not checked; pin moved 67 m onto the room blocks seen on the satellite picture); the Middle Mill Historic District at New York Mills (the Register record and Wikipedia only, and a NYCOM award page saying Mill No. 2 was rebuilt as senior housing in its likeness with old brick and stone; the Register form is not online; which buildings survive was not checked; `prec='area'`, pin on the main street); First Presbyterian Church, Oklahoma City (the 1954–1964 Gothic church in Crab Orchard limestone at NW 25th and Western, from the church's own pages; the video's lead did not say which of the congregation's buildings it meant, and the older downtown churches were not traced).

Closed: Lancaster County's 1890 courthouse in Lincoln (razed 1969); Albany School No. 22 (empty lot on the aerial; no year found); the Job Allen Iron Works (a county marker only); the Dude Rancher Lodge (mid-century, left out on purpose) and the 1986 Notre Dame de Lourdes church (modern); nosource for the Franklin Club (Columbus), the Sarah Brayton house (Fall River), the 1906 Old Home Week arch (Harrisburg), the William S. Mitchell dredge (broke loose in the 1993 flood; no source says what became of it), Park Presbyterian (Erie; fate of the building unknown) and the Walshtown School (no position for it now). Later: Nebraska State Hospital (the state's 1976 history PDF on dhhs.ne.gov would not open).

Hesitations: Kinishba (on reservation land; added because the tribe's chartered foundation invites visitors on its own page, with the check-in rule stated in the access note); First Presbyterian OKC (a 1950s building, but Gothic in style, not modernist); Job Allen (closed as gone rather than added as a marker: the marker's one sentence is all there is).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fall River Historical Society (Elizabeth Hitchcock Brayton house) | Fall River, MA, Rock Street | Built 1843 on Columbia Street, moved to Rock Street 1869 and enlarged in the Second Empire style; the society's home since it was given in 1935 (society's page; Clio) | Not on the map; needs its address, hours and a pin |

## Tips
- The dhhs.ne.gov PDF host could not be reached by `page.py`, and the web fetch tool said its robots.txt could not be read.
- The web fetch tool asked for approval on Quebec's heritage register (`patrimoine-culturel.gouv.qc.ca/rpcq/...`): in a scheduled run that is refused; `page.py` reads only 696 characters there.
- `leadq.py done` refuses a reason that mentions a page that could not be opened, even when other sources were read; word such a reason as what was read, or use `later`.
