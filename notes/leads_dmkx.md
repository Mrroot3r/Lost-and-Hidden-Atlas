# leads_dmkx: Leads settled: Esmeralda County Courthouse, Basilica of Saint Mary, Temple Emanuel on Curtis Street
state: Colorado, Minnesota, Nevada
region: co, mn, nv
date: 2026-12-12
places: 3
file: data_leads_dmkx.py

## What this batch is
A scheduled leads session: 16 leads handed out by `leadq.py next 16`, all 16 settled (tools/lead_dmkx.py): 3 added, 3 on the map already, 6 gone, 2 dropped, 2 nosource, 0 later, none left untouched. No page failed in a way that left a lead open.

Added: the Esmeralda County Courthouse at Goldfield, Nevada (the 1981 survey sheet G-101 inside the Goldfield Historic District Register form, read with `form.py 82003213`, and the county's own courthouse page; hours are the Clerk-Treasurer's office hours from the county site); the Basilica of Saint Mary in Minneapolis (Wikipedia, and Mass times from mary.org: the upstairs nave is closed during the restoration begun April 2026, so the hours row says Masses are downstairs); Temple Emanuel's 1882 Curtis Street synagogue in Denver (Register record, Wikipedia, Denver Public Library, History Colorado and Clio). Dates recorded for the basilica and the courthouse (tools/built_fvnm.py), facts for all three (tools/facts_yrsp.py), a Commons picture for the Curtis Street temple (tools/pics_ghxn.py). Pins looked at on the aerial; none moved. Not checked: parking for all three; the basilica's brick (`?`: its walls are granite, but Wikipedia mentions bricks being cleaned inside).

Onmap: Port au Choix NHS (port-au-choix-nhs), Orwell Church and School (inside orwell-corner-village, whose links name both), Leeds Iron Foundry (leeds-iron-foundry-new-orleans).
Gone: Murphy's Hotel, Richmond (taken down 2007); the Nims-Blocher mansion, Buffalo (demolished 1926); Bonaventure Station, Montreal (1952); the Majestic Theatre, Erie (1967); the Shubert Theater, Milwaukee (replaced by the Pioneer Building, 1926); the Jackson Hotel, Parkersburg (not in the 2023 downtown district form, which says most old hotels are gone; date not found).
Dropped: Granot Loma and Arden House, both private, with no source naming a public place to see them from.
Nosource: the second Emerson School in Helena (a 1942 school, now district offices, with nothing read about the building itself); the Richardson Hotel in Lowell (known only from postcards beside the old Union Station; nothing on where it stood or whether it stands).

Where I hesitated: Temple Emanuel on Curtis Street is `conf='mixed'`: sources disagree on the architect (Frank E. Edbrooke in the Register record and History Colorado; Willoughby J. Edbrooke with Frank supervising in the Denver Public Library and Clio) and on the fire year (1897 against Clio's 1887), and its present use is not confirmed (Clio says PlatteForum, but PlatteForum's own contact page gives 910 Galapago Street). The 2009 Commons photographs show the walls painted, so brick is `no`, colour `painted`. The Shubert in Milwaukee: the video's name was matched to the Shubert at the Academy of Music on Milwaukee Street, the only Shubert found; the Jackson Hotel was closed as gone without a date of loss.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `form.py nv "Goldfield"` found nothing by name; the Wikipedia list (`wiki_raw.py --rows`) gave the reference number, and `form.py <number>` then read the whole district form with its building-by-building survey sheets.
- The Esmeralda County site (accessesmeralda.com) reads with `page.py`; office hours are on each office's page (the Clerk-Treasurer's has them), not on the county offices index.
