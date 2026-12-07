# leads_efne: Leads settled: a Lake Michigan light, a normal school, an Asheville church, a bootlegger's rock house
state: North Carolina, Wisconsin
region: nc, wi
date: 2026-12-07
places: 4
file: data_leads_efne.py

## What this batch is
A leads session (PROMPTS.md job 3) from the queue, twelve leads handed out by `leadq.py next 12`. Eleven were settled: 4 added, 0 on the map, 4 gone, 0 dropped, 3 nosource, 0 later (the twelfth is the Orpheum, below). Added: the Port Washington Light Station (Wisconsin; the historical society's museum, cream brick with a datestone reading 1860 seen on a Commons photograph), the Milwaukee Normal School / Girls' Trade and Technical High School (Register record and form, OnMilwaukee 2017 on its use by the Milwaukee Rescue Mission and the cream paint), Central United Methodist Church in Asheville (NC Architects & Builders gives cornerstone August 25, 1902 and first service November 5, 1905; Sunday worship at 10 a.m. from the church's own newsletter of January–February 2026; stone, seen on a Commons photograph), and Rigsbee's Rock House near Hillsborough (North Carolina Register form OR0302). Gone: the Scott Block in Erie (Old Time Erie: demolished 1969), the Cook Library in Davenport (Wikipedia: torn down, delisted 2014), the Hotel Aragon in Atlanta (Wikipedia: razed about 1930), Unity Church in Denver (First Unitarian Society history and a Denver Public Library clipping card: to be razed about 1959). Nosource: the "Kanatenah apartments" in Utica (no such building found) and the Macomber Stone House in Duanesburg (record gives only Barton Hill Road; no way to tell which house). The First Methodist Church in Mechanicville was also closed nosource (no building date found). Not checked: Rigsbee's Rock House since 1988 (conf mixed; pin is the road junction the form names, the house not picked out on the aerial, brick left '?': the form mentions brick sills); the Port Washington light's opening days and times (the society gives only the season); inside any of the four. The Orpheum in Louisville (lead Ldb75ad5562) was read and is gone (Broken Sidewalk, 2016: the 300 block of West Jefferson cleared for the Hyatt and its garage in the 1970s), but `leadq.py` refused the record because the reason held the seat count, a number the page-failure check reads as an HTTP code; the lead was left in the queue.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done` refuses any reason that contains a bare number like 500 or 403 (`lookrule.failed`), even a seat count or a price: write such numbers in words or leave them out from the first try.
- A Wix site (pwhistory.org, the Port Washington Historical Society) moved its pages from the old domain; the old portwashingtonhistoricalsociety.org front page links the new ones in its cached HTML (grep `href=` in `research/pages/`).
- An ArcGIS intersection search for "Lawrence Rd & US Hwy 70 Byp" near Hillsborough landed on another junction 1.1 km off; check an intersection point against `osmnear.py ... highways`.
