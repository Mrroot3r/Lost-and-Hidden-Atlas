# leads_hwtq: Leads settled, December 4 (hwtq)
state: Idaho, Illinois, North Carolina, Oklahoma, Pennsylvania, South Carolina
region: id, il, nc, ok, pae, sc
date: 2026-12-04
places: 6
file: data_leads_hwtq.py

## What this batch is
A leads session from the queue (`leadq.py next 12`, outcomes in `tools/lead_xpkw.py`): 12 leads settled as 6 added, 1 on the map, 0 gone, 0 dropped, 5 nosource, 0 later. Added: the Old Market House in Galena (Illinois DNR's own page for the description and hours), the Market House in Fayetteville (Wikipedia; the city's museum page through the web fetch tool, since `page.py` got a 403), the Walterboro Library Society Building (Wikipedia and the City of Walterboro's page), the Mackay Methodist Episcopal Church (Wikipedia only; its lead row also named the Episcopal church, already on the map), the Kaw City Depot (Wikipedia's Kaw City article, the Park Service record and the photographs-only form, TravelOK) and the Philadelphia Museum of Art (Wikipedia and the museum's own page). Gillette's railroad is covered by the Gillette Castle entry, which already names the trail along the railroad's bed. The five video names from Lynn, Cheyenne, Pueblo, Parkersburg and Bay City found no source that says which building is meant or what it is. Not checked: insides, brick colour at Galena and Fayetteville (Commons pictures through the Wikipedia articles may settle it), whether the Fayetteville Market House museum still opens (Wikipedia says so; the city's page names it only as a walking-tour stop, so it is `view` and `conf='mixed'`), the Kaw City museum's hours (only the state tourism listing gave any, so `hours='?'` and the listing's words are in the access note), the Mackay church's exact building (pin is `area`). Pages that failed: fayettevillenc.gov and fcpr.us (403 to `page.py`), scpictureproject.org (403), wyomingtalesandtrails.com (403), itemlive.com (paywall).

## Leads
None: every lead that could not be finished was closed in the outcome file with what was read.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The Illinois DNR historic-site pages put every site's text in one long page; `page.py --all` shows another site's (Albany Mounds) JSON first. Read the page's `cmp-contentfragment` blocks by their `element-title` (Timings, Page Content) to get the right site's hours.
- `photo_find.py look` takes two to three minutes without the Commons login; run it with a longer timeout than the shell's default two minutes.
