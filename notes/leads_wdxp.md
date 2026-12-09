# leads_wdxp: Leads settled December 9, 2026
state: District of Columbia, Nebraska, Pennsylvania, Quebec
region: dc, ne, pac, pane, qc
date: 2026-12-09
places: 5
file: data_leads_wdxp.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Of the 16 leads handed out: 5 added, 0 on the map already, 4 gone, 0 dropped, 5 nosource, 1 later, 1 not reached.

Added: Harrisburg Technical High School (Register record and Wikipedia, which cites the nomination), the National Academy of Sciences Building (Register record, Wikipedia, Atlas Obscura), Lincoln High School in Lincoln, Nebraska (Wikipedia, Lincoln Public Schools, UNL's page on Berlinghof & Davis for the architect), the Magog Textile Mill (Parks Canada and the Directory of Federal Heritage Designations), and the Glendon Iron Company furnace foundations in Hugh Moore Park, Easton (HMdb 157274, the National Canal Museum's walk page, Wikipedia). Pages read with `page.py`, `wiki_raw.py` and `form.py`. Pins looked at on the aerial and LiDAR; none moved. Brick for four places from the Wikipedia or Commons picture opened here (Harrisburg's mottled orange-tan tapestry brick was recorded as some/mixed: a judgement call); Glendon left at '?'.

Not checked: the NAS building's hours (the Academy's own page, cpnas.org, refused the shell and needed approval from the fetch tool; the weekday 9-to-5 hours in the access note are Atlas Obscura's and say so, hours='?'); who owns the Magog mill today and how many of its buildings still stand (the satellite picture shows rubble on part of the riverside); where exactly each Glendon foundation lies (the pin is the marker panel, prec area; the LiDAR shows small round hollows near it) and whether the park can be reached on foot while the Glendon Hill Road bridge is closed; interiors of all five.

Hesitations:
- Lincoln High School: a working school with big later additions; added because a source now names the architect (Berlinghof & Davis) and the opening year, which is what the lead was missing. The description of the building itself is still thin.
- Mineral Springs Sanatorium: closed as gone, though Asylum Projects says the administrator's house survives; it stands among private homes and no source says it can be seen from a public road.
- Erie County Almshouse: closed as gone on Asylum Projects (the first almshouse, closed 1918, marked demolished); the year it came down is not given, so no --lost.
- Melvil Dewey birthplace: nosource, not gone. The marker says "born in this house" but nothing read says the house still stands or which house it is.
- Louisville's First Baptist Church: the congregation became Walnut Street Baptist Church in the 1840s; that church (Third and St. Catherine, 1902) is not on the Atlas and is worth a lead of its own.
- LaGrange Furnace (later): abandonedonline.net and lawrencecountyohio.com answered 403 to the shell; the fetch tool read the county page, which has no coordinate. The Ironton Tribune puts the stack in a bend of Little Storms Creek on County Road 21 (Porter Gap Road), on private property.
- Tonopah houses (not reached): about 45 Register listings in Tonopah; it needs a session of its own, listing by listing with `form.py` (Wikipedia's Nye County list gives each one's coordinates).

Pages that failed: legacy.mn.gov (403), abandonedonline.net (403), lawrencecountyohio.com (403 to the shell), nationalacademies.org/arts and cpnas.org (403; fetch tool needed approval), newswire.ca (403), sec.state.ma.us Lynn town report (404).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Walnut Street Baptist Church | Louisville, KY (38.23678, -85.75744, Wikipedia) | Founded 1815 as the First Baptist Church; at Third and St. Catherine since 1902 (Wikipedia) | Architect, what survives inside, service times |

## Tips
- cpnas.org (the National Academy of Sciences' cultural programs, where nationalacademies.org/arts redirects) answers 403 to `page.py`, and the fetch tool asks for approval for it, so an unattended run cannot read the building's hours.
- lawrencecountyohio.com/furnaces/ pages answer 403 to `page.py` but the web fetch tool read one without asking.
