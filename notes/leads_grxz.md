# leads_grxz: Leads settled: lime kiln, mill dam, Chisana and four more
state: Alaska, California, Kansas, Texas, Utah, Virginia, Wisconsin
region: ak, ca, ks, tx, ut, va, wi
date: 2026-12-04
places: 7
file: data_leads_grxz.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, settled as 7 added, 0 onmap, 1 gone, 1 dropped, 3 nosource and 0 later (`tools/lead_grxz.py`). Added: the Jens Larson Jenson lime kiln north of Richfield, Utah (Register record and form, HMdb marker); Wilderness Road State Park, Virginia (Wikipedia, the park's own page for hours and fee); the Rocky Ford mill dam on the Big Blue River near Manhattan, Kansas (the Kansas wildlife agency's history and area pages, read with the web fetch tool because the shell got 403); Hamburger's / the May Company building on Broadway, Los Angeles (Wikipedia, PCAD); Galveston City Hall (Wikipedia, Register record); the Maryland Block in Superior, Wisconsin (Register record and form, Wisconsin Historical Society record, which gives it as not demolished); and Chisana, the 1913 gold-rush town in Wrangell-St. Elias (the Park Service's two pages, Wikipedia). Pins looked at on the aerial: the Rocky Ford pin moved from the parking lot onto the dam (the lot is its `th=`), Galveston moved onto the geocoded address, Chisana moved to the buildings by the airstrip (the Park Service's own point is in empty woods 2.5 km east). Not checked: hours at Rocky Ford (the agency gives none), whether Galveston City Hall lets the public in, who owns the kiln land now (private in 1978), interiors everywhere, brick for five places (left '?'). Gone: the Windsor Hotel in Denver (Clio: pulled down 1960). Dropped: Rome State Custodial Asylum (an operating prison since 1989). Nosource: Traverse City's unnamed Victorian houses, Mobile's Crown Theatre (only a 1920 photo record, "Dauphin Street"), the Fall River YMCA (a 2020s renovation article gives the address and size, nothing on its age or design).

Where I hesitated: the kiln, because the Register (finished spring 1903) and the Sons of Utah Pioneers marker (late 1880s, out of use about 1905) disagree; both are in the text and it is `conf='mixed'`. The bundled Copper River lead (Gakona, Kennecott, Chisana, Cape Hinchinbrook) was closed as added with Chisana, because the other three were already on the map (gakona-roadhouse, kennecott-mines, cape-hinchinbrook-light-cordova). Wilderness Road's fort is a modern reconstruction; it is in because the park holds the old road and an 1870s mansion and the fort is said to be a copy. The May Company building: Wikipedia says work started 1905, PCAD cites a 1906 headline "Work begun"; both are in the text and the dates file.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- ksoutdoors.gov (Kansas Wildlife and Parks) answers 403 to page.py, but the web fetch tool read both the area page and its History page without asking for approval.
- The National Park Service's point for Chisana (nps.gov/places/chisana.htm) lies in woods 2.5 km east of the townsite; Wikipedia's point is near the buildings.
- The Wisconsin Historical Society's property records (wisconsinhistory.org/Records/Property/HI...) carry a "Demolished: Yes/No" field and the wall material: a quick answer to "does it still stand" for a Wisconsin Register listing.
