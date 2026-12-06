# leads_mfcr: Leads (December 6, 2026)
state: New Brunswick, New York, Tennessee
region: nb, scho, tn
date: 2026-12-06
places: 4
file: data_leads_mfcr.py

## What this batch is
A scheduled leads run that settled all twelve leads from `leadq.py next 12`: added 3 (4 places), onmap 1 (Gunlogson Farmstead), gone 5 (the Oriental Hotel in Dallas, the Cleveland Chamber of Commerce Building, the 1914 New York Central station in Rochester, Centennial School in Lafayette, Indiana, old Fraser Hall at KU), dropped 2 (Kane's Falls power plant, whose row says no public view; Blandford at Mount Dora, a private house at the end of a private drive), nosource 1 (Saint Anne's Hospital, Fall River), later 0.
Added: the first (1890s) building of Nashville's City Hospital on Rolling Mill Hill, now apartments (Nashville Sites, MDHA's Rolling Mill Hill page, the HMdb marker page, the SeeMidTN blog; the opening is February 1890 on the marker and April 23, 1890 elsewhere, so the entry is mixed); the Fort Carleton site and the Krupp Cannon on the Broadway Boulevard median in Grand Falls, New Brunswick (Canadian Register statements 9627 and 9609, read with `page.py --all`; pins from the Register's own map positions); the Amos Bristol Tavern at West Meredith, New York (Wikipedia, the National Register record through `form.py`, two Waymarking pages for the tavern and its 2018 marker, the Delaware County genealogy site).
Not checked: nothing was seen on the ground; parking at Rolling Mill Hill; brick for the hospital, the cannon and the tavern (left unchecked). The tavern's pin is the roadside marker's position (prec area): the tavern is one of the buildings just south of it, and which one was not settled from the aerial. The lead closed with the Fort Carleton id covers the Krupp Cannon too, which is its own entry.
Pages that failed: Wikipedia's article for Saint Anne's Hospital (404 through `page.py`), abandonedonline.net (403), homeofpurdue.com's Centennial page (404).
Where I hesitated: Saint Anne's Hospital (closed as nosource: the hospital's own pages give only its 1905 founding and nothing on any surviving early building); Fraser Hall (closed as gone for the 1872 hall; the 1967 replacement is mid-century and not wanted; the district's other old halls are on the map); the Nashville lead's "about 1897" against the 1890 opening (MDHA calls the kept building Victorian, 1890s).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Tennessee School for the Blind, last Rolling Mill Hill building | 88 Hermitage Avenue, Nashville, TN | A Commons photograph (2026) describes it as the last remaining building of the school's Rolling Mill Hill campus; the same video lead list names the school | A source beyond the photo caption, its years and owner |

## Tips
- Canadian Register (historicplaces.ca) pages keep the map position in the cached page: grep `research/pages/` for `47\.[0-9]*,-67\.[0-9]*` (the `cLng=` pair). It put both Grand Falls pins on the median.
- `photo_find.py look` on four places took about four minutes without a Commons login: run it in the background.
