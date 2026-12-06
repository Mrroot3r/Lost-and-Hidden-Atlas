# leads_cbcf: Leads settled, December 6 (afternoon)
state: California, Georgia, Massachusetts, Nebraska, Ohio, Vermont
region: ca, ga, ne, oh, south, vtc
date: 2026-12-06
places: 6
file: data_leads_cbcf.py

## What this batch is
A scheduled leads session settled twelve leads from the queue (`tools/leadq.py next 12`): 6 added, 2 on the map already, 2 gone, 1 dropped, 1 no source, 0 later. Added: the Davol School in Fall River (Wikipedia, the Register survey form, Herald News and WSAR news on its sale); Cleveland's 1926 Central Police Station at East 21st and Payne (FreshWater Cleveland, 2022, and a 2018 Commons photograph); the Willow Springs and Metz brewery buildings at 3rd and Hickory in Omaha (Omaha Exploration, 2025, and Wikipedia); the Butler Island Plantation rice mill chimney near Darien (Wikipedia, Georgia DNR's Altamaha WMA page, Smithsonian, two travel pages); the National Clothespin Factory in Montpelier (Wikipedia, from the Register form); and the Superintendent's Residence of the Stockton State Hospital (one local history page, which quotes the city register). On the map already: Merrill Fountain (the lead asks for the pin to move once the fountain is moved; it had not been reported moved) and the People's Savings Bank in Bridgeport, taken to be the 1917 Bridgeport Savings Bank building at Main and State, which became People's in 1927. Gone: the Alta Vista Hotel in Colorado Springs ("long-gone", welweb.org) and the Old Croton Dam (submerged, Wikipedia). Dropped: the Ashley County Courthouse in Hamburg, Arkansas, whose 2023 listing is the 1968–69 Modern courthouse. No source: "Johns Hopkins University" in the Baltimore video, no building named. Not checked: brick for four places (the Davol School, the Butler Island chimney, Metz and Stockton are '?'); the Cleveland pin falls on a tall-looking building on the corner and was not confirmed as the station; the Butler Island pin is Wikipedia's point for the plantation (`prec='area'`), with the DNR's WMA point as the parking point; no hours or parking were checked on a manager's page for any place.

Where I hesitated: the Davol School ("the Davis School" in the video is only likely to be it, but the school is a place worth adding either way); the Cleveland station (the video's building was not checked; the 1926 station is added on its own merits); People's Bank (an identification, not a certainty: the video row says "beside the First National", which was imploded in 1986 across from the People's board room); the Stockton house rests on one local page, so it carries `conf='mixed'`, and the "said to be on the National Register" was not confirmed and is not claimed; Metz rests on one blog and Wikipedia, which disagree on when the brand moved to Hickory Street (both given, `conf='mixed'`).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The City of Cleveland's landmark pages (clevelandohio.gov) answer 403 to `page.py`, and the old landmark list on planning.clevelandohio.gov answers 404; FreshWater Cleveland's "Masterworks" articles read in full.
- `form.py` with a recent Register number (100009391) found nothing; the National Park Service weekly list for the listing week reads with `page.py` and gives the address, which settled which building was listed.
