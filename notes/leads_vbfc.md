# leads_vbfc: Leads (December 8, 2026, vbfc)
state: Georgia, Idaho, Louisiana, Minnesota, New York, Nova Scotia, Pennsylvania
region: albco, ga, id, la, mn, ns, pae
date: 2026-12-08
places: 7
file: data_leads_vbfc.py

## What this batch is
A scheduled leads run (the queue, `leadq.py next 16`). 16 leads were handed out; 9 were settled: 7 added, 0 on the map, 1 gone, 1 dropped, 0 nosource, 0 later. 7 were not reached and stay in the queue (Lincoln School in Walla Walla, Idaho State Hospital North at Orofino, Polytechnic College / Texas Wesleyan in Fort Worth, Wessington Springs opera house and Vessey House, General Electric's Schenectady works, the Citizens' Bank of Louisiana in New Orleans, First Baptist Church in Wichita).
Added: the Federal Fibre Mills Building (New Orleans), the Mary Leila Cotton Mill and Village (Greensboro, Georgia), the John T. Cyphers grout house (Lakeland, Minnesota), the Avery Ranger Station (Idaho), the CCC camp and game farm at Five Rivers (Delmar, New York), Peggys Point Lighthouse (Nova Scotia) and Historic St. Mary's Church (Lancaster, Pennsylvania).
Closed: Old Central School, Evansville, gone (razed 1973, University of Southern Indiana special collections blog); Nazareth College, Kalamazoo, dropped (a campus of 1959 to 1989, its main buildings torn down in 1995-96, by Wikipedia).
Sources: Register records and forms through `form.py`, Wikipedia through `wiki_raw.py`, the state's Five Rivers pages, Idaho Magazine, a Times Union blog post (web fetch tool), a real estate blog for the Fibre Mills' later use. Not checked: anything on the ground; St. Mary's Mass times (the parish site, stmaryslancaster.org, gave 403 and the fetch tool's approval went unanswered: hours='?'); which Avery log buildings match those the 1974 form lists (Commons photos show a log office, two bunkhouses and a residence standing); which Five Rivers buildings are of the CCC; the Mary Leila mill itself on the aerial (pin marks the district); the Fibre Mills pin (Register point, marks the area). The Fibre Mills' designers (Favrot and Livaudais) and its rope making rest on one real estate page and are flagged as such; the Register form says architect unknown.
Hesitated: Cyphers House is a private house, added because its 1858 grout-and-boulder walls are a rarity (view from the street only). Avery is now a private home by Idaho Magazine, so view only.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- stmarylancaster.org is St. Mary's in Lancaster, OHIO (Diocese of Columbus); the Pennsylvania parish is stmaryslancaster.org, which answers 403 to page.py.
- The Five Rivers state page (dec.ny.gov/places/five-rivers-center) has a full history paragraph in its raw HTML (id="History") that page.py -g misses most of; read the kept copy.
