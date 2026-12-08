# leads_bpze: Leads settled: Harrisburg, Galveston, Columbia, Madison, Binghamton
state: Florida, New York, Pennsylvania, South Carolina, Texas
region: cny, fl, pac, sc, tx
date: 2026-12-08
places: 5
file: data_leads_bpze.py

## What this batch is
A scheduled leads session (job 3) handed sixteen leads by `tools/leadq.py next 16`. Outcomes: 5 added, 2 on the map, 1 gone, 4 nosource, 4 later, 0 dropped, none left untouched.

Added: the Walnut Street Bridge at Harrisburg (the 1890 Phoenix truss, now a footbridge to City Island); Reedy Chapel A.M.E. Church at Galveston (1886); the old Confederate Printing Plant at Columbia (now a Publix and town houses); the Wardlaw-Smith House at Madison, Florida; and the Broome County Forum Theatre at Binghamton. Sources: Wikipedia read with `wiki_raw.py`; the Park Service records with `form.py`; the Reedy Chapel nomination (Texas Historical Commission copy) and the Wardlaw-Smith form (Park Service), both read in full; Historic Columbia's page on 501 Gervais Street; the ASCE and Historic Harrisburg Association pages on the bridge; the Broome County Arena and Forum page; the church's own service-times page. Pins looked at on the aerial: the Forum's Wikipedia coordinate fell about 275 m north on a railway viaduct and was moved to the geocoded address (it now sits on the building the federal map calls the Forum Performing Arts Center); the Wardlaw-Smith pin was moved about 20 m onto the house. Not checked: anything on the ground; whether the Walnut Street Bridge closes at any hours or who owns it (no city page read); Publix's store hours and the Forum's box-office hours (`hours='?'`); red brick at the printing plant and the Forum (`'?'`). Wardlaw-Smith is `conf='mixed'`: the Register form says the house was probably not finished in late 1863, a travel write-up says built 1860. The bridge is `conf='mixed'`: two or three spans lost in 1996, depending on the source. Wardlaw-Smith's red brick ('some') is the brick piers and steps seen on its Commons photograph.

The lead "Dial-Goza House, Wardlaw-Smith House" was closed as added with the Wardlaw-Smith House alone: the Dial-Goza form on the Park Service site is only its photograph sheet, and Wikipedia gives an address and nothing more.

Hesitations: the Old Ladies' Home at Erie was first written as nosource, then as later because one page (the 1930 census page) answered 403; it is most likely the Sarah Reed home, but nothing read says which building. The Glen Rock Hotel at Asheville has two dates that disagree (a hotel of that name by 1896; a building of 1930–31 by Henry Irven Gaines) and no address of its own; left as later.

Pages that failed: ashvegas.com/?p=6151 (403), library.usi.edu records (202, empty), kancoll.org Cutler's Shawnee County (connection reset), sites.rootsweb.com 1930 Old Ladies Home census (403), the city of Saginaw's 1973 historic-assets PDF (404), kpl.gov (403 to the shell; its stored copy was another building).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Dial-Goza House | Madison, FL (30.47028, -83.41278) | 105 NE Marion Street, Late Victorian, 1880, Register 1973 (Park Service record) | The Register form text (only its photograph sheet is online); who owns it and whether it opens |

## Tips
- `leadq.py done ... nosource` refuses a reason that names a failed page (403 and the like); if one page failed, it is `later`, even when the page would probably not have settled it.
- Wikipedia's coordinate for the Broome County Forum Theatre is about 275 m off; the ArcGIS geocoder put 236 Washington Street on the building.
