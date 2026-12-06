# leads_pmde: Leads: Hartford, Clarenville, Sussex and New Orleans
state: Connecticut, Louisiana, New Brunswick, Newfoundland and Labrador
region: cthv, la, nb, nl
date: 2026-12-06
places: 4
file: data_leads_pmde.py

## What this batch is
A leads session from the queue (`leadq.py next 12`): all twelve settled. Added 4: the Orient Insurance Company Building in Hartford (description from the Elm Street Historic District Register form, 84001003, and Historic Buildings of Connecticut; the dome the video mentioned is gone), the 1942 Clarenville railway station in Newfoundland, now the Clarenville Heritage Museum (Canadian Register 7280 and the Town of Clarenville's pages), Kirkhill Cemetery with the Old Kirk foundation in Sussex, New Brunswick (Canadian Register 8704), and the French Market in New Orleans (Wikipedia and the French Market Corporation's pages). On the map already 1 (Craig Colony, `craig-colony-sonyea-ny`). Gone 3 (the 1888 Toledo federal building, razed 1964 per the Federal Judicial Center; the Harral-Wheeler house in Bridgeport, which the Smithsonian abstract says no longer stands; Mercur, Utah). Dropped 1 (Temple Beth Zion, Buffalo: the present building is Modernist, the 1890 temple burned in 1961). Nosource 3 (the Gund brewery office in La Crosse, Rockby near Sparta, Teviotdale at Linlithgo). Later 0. Pages that failed: cga.ct.gov's state-buildings page (no connection), repository.si.edu and historicnewengland.org (403 to page.py; the Smithsonian abstract was read with the web fetch tool). Pins: the Register positions and an address point, each looked at on the aerial; Kirkhill moved about 20 m onto the cemetery. Not checked: who owns Kirkhill Cemetery and its rules (marked look-from-the-road), whether the public may enter the Orient building, the museum's opening times of day at Clarenville, which French Market buildings are the 1813 ones, and brick for Kirkhill and the French Market. The French Market page gives two flea-market times (10 to 4 in its heading, about 9 to 6 in its text); both are in the entry, which is marked mixed.

Where I hesitated: the Sussex lead named two places; the Wallace Twins Houses (1875 Queen Anne frame houses, private) were left out as ordinary houses, and the lead was closed as added with the cemetery. Rockby and Teviotdale have Register records but nothing read says whether either house can be seen from a public road or which building on the aerial it is, so both were closed as nosource rather than pinned on a private house. The Gund "brewery office" could not be told apart from the Gund and Heileman offices already on the map.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- historicplaces.ca pages carry the place's latitude and longitude in their meta tags (`Latitude" content=`); the kept copy in research/pages/ has them, which saves a geocoder search for Canadian Register places.
