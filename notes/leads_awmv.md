# leads_awmv: Leads settled: a Brooklyn vaudeville house, two Croton churches, quarry and fort ruins, and more
state: Connecticut, Florida, Minnesota, New York, Texas
region: ctsw, fl, midh, mn, nyc, tx
date: 2026-12-09
places: 7
file: data_leads_awmv.py

## What this batch is
A scheduled leads run: 16 leads from `leadq.py next 16`. Outcomes: 6 added (7 places, since one lead held two Croton-on-Hudson listings), 1 onmap, 3 gone, 4 nosource, 2 later, 0 not reached. Added: the Bushwick Theatre (RKO Bushwick) in Brooklyn, Asbury Methodist Church with Bethel Chapel and cemetery and St. Augustine's Episcopal Church in Croton-on-Hudson, the Banning sandstone quarry ruins (Minnesota), the Fort Dade ruins on Egmont Key (Florida), the Shafter silver mining town (Texas), and the dam that is all that is left of Doane's Sawmill at Messerschmidt Pond (Connecticut; the mill was demolished in 1987). Onmap: Father Pandosy Mission. Gone: the Nixon Theater, Pittsburgh (demolished 1950); the Elks Home, Evansville (fire 1977); the 1850s Masonic Hall on Chestnut Street, Philadelphia; and the Plum Valley House site in California (a marker only). Nosource: the "Nevada" sanatorium row (names no building), the "First National Bank, Austin, building of 1896" (the only 1869/1896 pair found is in Austin, Minnesota, so the video's building cannot be told), and South Side High School in Newark (the school says it was built in 1912, but the only photograph shows a late-20th-century wing and no source says what of 1912 survives). Later: the Congress Square Hotel, Portland, Maine (the Maine State Archives item answered 403; nothing read says whether it stands) and the old Quincy City Hall (the city's historic photos page answered 403; which city hall the video meant is not known). Sources were read with `page.py`, `wiki_raw.py` and `form.py`, plus the web fetch tool twice (the Asbury church site and the Library Company's Masonic Hall item). Not checked: Banning's ruins were not seen on the aerial (the pin marks the lower Quarry Loop Trail, `area`) and the park is closed until October 2027; the Egmont Key ferry's times were not checked with its operator; Shafter's church and cemetery owners were not checked; Asbury's brick colour (the article's only picture is the cemetery); the Asbury cemetery's hours.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done ... nosource` refuses a reason that mentions a page that answered 403, even when other sources were read; give it `later` then, as the tool says.
- The web fetch tool asked for approval on a floridastateparks.org address that had not come from a search, and the request lapsed unanswered; search first and fetch a result link. The Florida Park Service brochure PDF (`/sites/default/files/media/file/egk-brochure.pdf`) reads with `page.py` where the park page answers 403.
- The Minnesota DNR park page is drawn by script; the park's map-and-guide PDF (a copy on hinckleymn.com) and the DNR closure page read in full.
