# leads_pqep: Leads settled: Tabby Manse, the Willey House site, Cardozo and five more
state: Connecticut, District of Columbia, New Hampshire, New York, Newfoundland and Labrador, Pennsylvania, South Carolina
region: ctsw, dc, nhw, nl, paw, sc, wash
date: 2026-12-10
places: 8
file: data_leads_pqep.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. Outcomes: 8 added, 0 on the map already, 3 gone, 1 dropped, 3 nosource, 1 later, 0 not reached. Added: Tabby Manse (Beaufort SC), the Willey House site and boulders (Crawford Notch NH), Home Farm (East Whitehall NY), Cypress Cemetery with the Collegiate School (Yale) site (Old Saybrook CT), the Harbour Grace railway station museum (NL), Cardozo Senior High School, the old Central High (DC), Smithfield United Church of Christ (Pittsburgh) and the Church of the Sacred Heart (New Haven). Gone: Starling Medical College / St. Francis Hospital, Columbus (razed 1957, OSU Medical Heritage Center); old North High, Minneapolis (site now Hobbs Field); the Republican House, Milwaukee (taken down 1961). Dropped: Potosi Badger Huts Site (private archaeological site, location not for publication). Nosource: Grand Union Hotel, Montreal and the Lynn casino (no building can be told from the video's word), the Cooperstown D&H stone station (sources disagree, no present use or spot). Later: Heavenrich Brothers building, Saginaw (websites.delta.edu reset the connection). Sources were Register records and forms read with `form.py`, Wikipedia with `wiki_raw.py`, HMdb, NH State Parks, the Canadian Register, Heritage NL, the New Haven Building Archive and others through `page.py`. Not checked: anything on the ground; hours for the cemetery, the church and the Harbour Grace museum (its season is from the province's tourism listing, a directory); who owns Sacred Heart now and whether it is still vacant (last described 2018, counted standing in a 2023 article); red brick for five places.

Hesitations: Sacred Heart rests on the New Haven Building Archive (which gives 1854 but files it under the era 1860 to 1910) and a 2023 blog listing it among Stone's standing works; marked conf='mixed', and its pin was moved 36 m from the address point (a parking lot) onto the large building beside it, taken to be the church without a picture to confirm. Home Farm's address point sits on a small building in a field ringed by woods with no farm cluster plain on the aerial, so its pin is prec='area'. Smithfield's dates differ (1925–1926 on the Landmarks marker, 1927 on Brookline Connection). Harbour Grace's age differs (1881 Canadian Register, about 1884 Heritage NL).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The pin check stalled for more than five minutes on New Hampshire's state aerial (nhgeodata.unh.edu: the proxy tunnel closed on every tile) and never fell through to Esri. Running the other pins with `--ids` and drawing the NH pin with `ortho.export(ortho.ESRI, ...)` directly got round it.
- The Willey House lead: both of its buildings burned in September 1899 (Lost New England, twice); NH State Parks' own pages do not say so.
