# leads_nmaj: Leads: Douglas border station, Ransom County Courthouse and Lisbon hotel, two Ann Arbor Greek Revival houses and the St. Joe depot
state: Arizona, Arkansas, Michigan, North Dakota
region: ar, az, mi, nd
date: 2026-12-09
places: 6
file: data_leads_nmaj.py

## What this batch is
A scheduled "leads" run: sixteen leads from `tools/leadq.py next 16`, all settled but one. Outcomes (in `tools/lead_nmaj.py`): 4 added, 3 onmap, 2 gone, 0 dropped, 4 nosource, 2 later, 1 not reached (the Sam Cohodas Lodge, left in the queue).

Six places were added from four leads: the U.S. Inspection Station at Douglas, Arizona (1932-33); the Ransom County Courthouse (1937-38, Art Deco, Ira Rush) and the Bradford Hotel (1909) in Lisbon, North Dakota; the Kempf House Museum and the Judge Robert S. Wilson House, two Greek Revival houses in Ann Arbor; and the St. Joe Missouri and North Arkansas depot, now a museum. Sources: the National Register records and forms (`form.py`), Wikipedia read as raw text, the Encyclopedia of Arkansas, the Ann Arbor Observer's guide, and Ransom County's own site for courthouse hours. Pins are Register or Wikipedia points, each looked at on the aerial; none was moved. Dates recorded for Douglas only (ground broken August 30, 1932, occupied June 1, 1933: the build is marked fast). Not checked: whether the Bradford Hotel still stands (only the 1987 form and the aerial, which shows a large building at the point), parking anywhere, the Kempf House's and the St. Joe depot's hours with the museums themselves (`hours='?'`; the encyclopedia and the newspaper guide give hours), interiors.

Where I hesitated:
- Bradford Hotel / Ransom County Courthouse, Kempf / Wilson: each lead named two buildings; both were added and the lead is closed against one of them.
- Dutton-Thomas-Soule Farm, Edgerton Grange Hall, Graham Rogers House: closed as onmap (edgerton-grange-hall-ks); the Graham Rogers House is on the map too. The Dutton-Thomas-Soule farm in De Soto was not looked into: it is a farmstead known only from a State Register summary.
- Soldiers' Home in Washington: closed as onmap against lincoln-cottage-dc, the one building on the Armed Forces Retirement Home grounds that the public can visit.
- Laramie County Courthouse "of the 1880s": closed as gone. American Courthouses gives the first courthouse as red brick of 1872 and the second as 1917-19 (on the map as city-county-building-cheyenne); no source read names a courthouse of the 1880s.
- Twelfth Street School, Milwaukee: gone (OnMilwaukee: closed 1977, torn down for the new North Division High School; the year of demolition is not given, recorded as about 1977).
- First Presbyterian Helena, Wesley United Methodist Worcester: only Waymarking postings were found; nosource. Both buildings probably stand and a congregation's own page or a state inventory (MACRIS for Worcester) would carry them.
- The Sam Cohodas Lodge: Wikipedia and a 2023 Mining Journal piece (a bed and breakfast from the 1970s) were read, but its present use and whether it can be seen from US 41 could not be settled, and the lodge could not be picked out on the aerial; left in the queue.

Pages that failed: the Kempf House Museum's own site (connection reset; the web fetch tool asked for approval), rootsweb's Kane County early hospitals page (403), the Quebec heritage register's record 11456 ("Élément inexistant"), Bonjour Québec's and mes-racines.ca's Moulin de Beaumont pages (404), sortirauquebec.com (403).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done` takes one place id; a lead row that names two buildings can only be closed against one of them, so say in the note which other place it added.
- The Quebec heritage register's `detail.do?...id=` addresses given in older notes may no longer resolve ("Élément inexistant"); search the register by name instead.
