# leads_akgv: Leads settled: the Keenan Building, the Hotel Clark, the Caddo Parish Courthouse, Robidoux Pass and three more
state: Arkansas, British Columbia, California, Louisiana, Nebraska, New York, Pennsylvania
region: ar, bc, ca, la, mohw, ne, paw
date: 2026-12-08
places: 7
file: data_leads_akgv.py

## What this batch is
A leads session from the queue (`leadq.py next 16`), started by a schedule. All 16 leads handed out were settled: 7 added, 1 on the map already, 5 gone, 2 dropped, 1 nosource, 0 later, 0 not reached. Added: the Keenan Building (Midtown Towers) in Pittsburgh, the Hotel Clark in Los Angeles, the 1926–1928 Caddo Parish Courthouse in Shreveport, Robidoux Pass near Gering (marker and graves, private land the Park Service says the public may visit), the Van Buren County Road 2E Bridge in Arkansas, the Japanese Canadian memorial in the Slocan cemetery, and the piers of the Enlarged Erie Canal aqueduct over Oriskany Creek that carry Route 69. On the map already: the Butler Brothers Building in Dallas. Gone: the 1884 federal court house and post office in Topeka (razed 1933, Wikipedia's list of Kansas federal courthouses), the Strand Theater in Madison (1990–1996, Cinema Treasures), the Tacoma Hotel (fire 1935, HistoryLink), the Senator in Atlantic City (imploded 1998, Wikipedia), and the Tivoli in Newark (Cinema Treasures). Dropped: the Bonavista Bay region houses (a group of mostly private houses, not one place) and the Wooster mill site in Oxford, Connecticut (a private house; the aerial shows only house lots on Park Road). Nosource: St. Ann's in New Haven (no St. Ann's church in New Haven found; Hamden and Meriden have one each, and which one the video passes cannot be told). Sources were read with `page.py`, `wiki_raw.py` and `form.py` (Register records and forms for Robidoux Pass and the bridge), plus news and magazine articles for the Keenan Building and the Hotel Clark. Pins were checked on the aerial; the Slocan pin was moved about 90 m from a road junction into the cemetery and marks the area only. Not checked: interiors, parking, the courthouse's public hours, the hotel lobby's hours, where the two graves at Robidoux Pass are, how much of the Oriskany piers shows from the road, and red brick at the Hotel Clark and the aqueduct.

Where I hesitated: the Oriskany aqueduct rests on one line of the American Canal Society's sheet ("Oriskany Blvd, Rte. 69 carried on piers") and its coordinate, which matches the OpenStreetMap ruin; the entry says only that, with conf mixed. For the Senator, a Margate library blog post's address says 1988 for the demolition, but the page would not open (403), so only Wikipedia's 1998 was used. The Keenan Building's brick is recorded as no with colour "maybe" from a Commons photograph showing a pale facing (terra cotta or brick cannot be told). Hotel Clark's reopening rests on Wikipedia and one travel-news report (September 2026).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done ... gone` refuses a reason that mentions a page that would not open, even as an aside; keep such remarks for the note.
- mdpl.org (Margate library blog) answers 403 to `page.py`.
