# leads_sqza: Leads: Fort Donelson's water batteries, Belton depot, Wabasha and a Fells Point coffee house
state: Maryland, Minnesota, Montana, New York, North Carolina, North Dakota, Tennessee
region: cny, md, mn, mt, nc, nd, tn
date: 2026-12-23
places: 8
file: data_leads_sqza.py

## What this batch is
A scheduled leads run. 16 leads were handed out by `leadq.py next 16`; 13 were settled, 2 put back as later and 1 not reached: 8 added, 2 already on the map, 3 gone, 0 dropped, 0 nosource, 2 later. The NY rocks lead (Skenandoah Boulder, Target Rock, Letterrock Mountain, Spook Rock, Cat Rocks, Turk's Face; six places under one key) was not reached and stays in the queue.
Added: Fort Donelson's water batteries and earthen fort (Park Service pages for tour stops 2 and 4, the auto tour and hours; Wikipedia), Old Mandan High School (Wikipedia, the Register record and form), the Belton depot at West Glacier (Wikipedia, Great American Stations), the London Coffee House at 854 South Bond Street, Fells Point (Maryland Unearthed's site summary for 18BC57), Trinity Episcopal Church at Seneca Falls (Exploring Upstate, Wikipedia's district article), the old Jones County jail at Trenton, North Carolina (North Carolina's copy of the Trenton Historic District nomination, JN0005, and Courthouses.co), the Wabasha Commercial Historic District (Wikipedia on the district and the Anderson House, the Register record, the chamber of commerce), and the Rotunda in Baltimore (Wikipedia, Explore Baltimore Heritage, the Rotunda's own history page). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; web searches found the addresses. Pins were looked at on the aerial (one sheet).
Not checked: present use of the Mandan school (2017 plans for apartments; whether finished not read), the coffee house and the Trenton jail; the Trenton jail's year (the nomination gives none) and its exact building among those beside the courthouse (pin marks the spot roughly); hours of the Belton depot shop (glacier.org answered 403) and the Rotunda's shops; service times at Trinity, Seneca Falls (no parish page found). Red brick is '?' for the coffee house, the jail and the Rotunda: no source gave the colour and no picture was looked at. Pictures: Wikipedia did not answer when `photo_find.py new` ran, so the places with articles were not checked; the coffee house had no fitting picture.
Hesitations: Vesper Hall was put back as later and not closed as nosource only because the county's Fleming Park Meeting Hall page answered 403; the one Vesper Hall found is an event venue in Blue Springs. Fort Macleod's 1874 site was closed as gone ("1883 moved"): the Register says brush and fields with buried remains, and its plaque is in town. Saranac Inn closed as gone ("1978 fire"); its cottages stand and Lady Tree Lodge is already on the map. The Rotunda's architect: Wikipedia names Otto Simonson, Baltimore Heritage the firm Simonson and Pietsch; both are in the entry and it is marked mixed.

## Leads
None new: the two leads left over (Vesper Hall, Caln Hexagonal Schoolhouse) stay in the queue as later.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Pages that failed: calntownship.org, hsp.org, glacier.org, makeyourdayhere.com (403); news.chescoplanning.org (500); nps.gov/fodo/planyourvisit/places.htm (504); twt-assets.washtimes.com (no connection). NPS place pages (nps.gov/places/...) and tour-stop pages read fine.
- North Carolina's Register forms are at files.nc.gov/ncdcr/nr/<county code><number>.pdf (Jones County is JN; the Trenton district is JN0005) and read with `page.py`; `form.py` has no road to them yet.
- `photo_find.py new` and `look` need well over two minutes: run them in the background.
