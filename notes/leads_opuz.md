# leads_opuz: Leads: Grace Methodist in St. Augustine, the Brooklyn Masonic Temple, the Poughkeepsie Trust Company and the B. F. Avery plow works
state: Florida, Kentucky, New York
region: fl, ky, midh, nyc
date: 2026-12-22
places: 4
file: data_leads_opuz.py

## What this batch is
A scheduled leads run (job 3): sixteen leads from `leadq.py next 16`. Fifteen were settled or put back; one was not reached. Outcomes: 4 added, 1 on the map, 1 gone, 1 dropped, 5 nosource, 3 later, 1 not reached (the East Tintic headframes).

Added: Grace United Methodist Church, St. Augustine (Wikipedia, the 1979 Register form, the church's own site for service times); the Brooklyn Masonic Temple, Fort Greene (Brownstoner and Bklyner; they disagree on the year, 1906 against completion in 1909, so the entry gives both and is `conf='mixed'`; no Register form was read); the Poughkeepsie Trust Company (Wikipedia and the Park Service record; the form is not digitized; Wikipedia's coordinate falls in Connecticut, so the address point was used); and the B. F. Avery and Sons plow works district, Louisville (Register record and the full 1990 form). The Avery pin was moved from the address point onto the row of clerestory factory buildings seen on the aerial: that they are the Avery buildings is a reading of the aerial against the form's description, not checked otherwise, and what has happened to each building since 1990 was not checked. Brick: Avery 'yes' from the Commons picture of its warehouses; Poughkeepsie 'some' from Wikipedia's red-and-yellow brick diamond pattern and the picture; Grace and the Masonic Temple left '?'. Not checked: the Masonic Temple's interior and current use beyond Bklyner, whether Grace opens to visitors outside services, parking at all four.

Closed: Honokaʻa main street onmap (the People's Theatre and Hotel Honokaʻa Club are on the map; the Bank of Hawaiʻi and the others were not researched). St. Vincent's Hospital, Los Angeles, gone (PCAD: the Naud Street building, 1884 to 1886, torn down in 1933). Center Market, Newark, dropped (Newark's Attic: altered beyond recognition, now 1100 Raymond Boulevard). Nosource: Lancaster General Hospital (no historic building named); the earlier Dallas YMCA (no building identifiable); the Carman Mill site at Pine Plains (marker read, aerial inconclusive about any dam); the rest of the Starkville listings (forms are photo pages only; the Lampkin-Owens House is an ordinary frame house); the Berks and Chester County furnaces (records only, forms not digitized; Robesonia already on the map).

Later: St. Vincent de Paul, Fort Wayne (icatholic.org 403); Johnstown Jail, Ohio (the historical society's page 403); the Southbridge National Bank (Digital Commonwealth answers with a robot check).

Hesitations: the Carman Mill marker could carry a marker-only entry under rule 8, but nothing read says what is left at the mill, so it was closed as nosource. The Starkville lead was closed whole although The Cedars (1837 to 1840, W. B. Montgomery) may deserve an entry if a description is found. The Brooklyn lead's "two other Masonic temples" could not be identified from the record.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| The Cedars (Montgomery House) | Starkville, MS (33.475278, -88.801111) | Register record 85003003: Greek Revival, 1837 to 1840, W. B. Montgomery | A description; the form online is photographs only. Owner and access |

## Tips
- digitalcommonwealth.org (Massachusetts library photo records) now answers every request with an Anubis robot check; `page.py` reads nothing there.
- `photo_find.py look` on three places took over five minutes; run it in the background from the start.
