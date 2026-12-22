# leads_bbjo: Leads: Brunckow's Cabin, a Seward telegraph office, Jasper, and a Heinz settlement house
state: Alaska, Arizona, Arkansas, Pennsylvania
region: ak, ar, az, paw
date: 2026-12-22
places: 4
file: data_leads_bbjo.py

## What this batch is
A scheduled leads run (PROMPTS.md job 3): sixteen leads from `tools/leadq.py next 16`, all settled. Outcomes are in `tools/lead_bwms.py`: 4 added, 1 on the map already, 3 gone, 2 dropped, 6 nosource, 0 later; none left untouched.

Added: Brunckow's Cabin (adobe ruin on the BLM's San Pedro Riparian National Conservation Area, Arizona), the 1905 Government Cable Office in Seward, Alaska (a private house), Jasper's courthouse square in Arkansas as one town entry (the 2010 district nomination on Arkansas Heritage, read in full, and the courthouse article), and the 1914 Sarah Heinz House settlement house in Pittsburgh. Sources: Wikipedia read with `wiki_raw.py`, the Park Service record (`form.py`), the Arkansas district nomination and the Sarah Heinz House Association's and BLM's pages with `page.py`; brick for Sarah Heinz House from an August 2026 Commons photograph. Not checked: anything on the ground; Brunckow's Cabin pin is OpenStreetMap's point, `area` precision, with no trail or parking named by BLM (about 0.9 km east of Charleston Road over BLM land); the Seward pin is an address lookup that falls on the street in front of the house; brick for the cable office and for Jasper is `?`.

Closed: Old Davidsonville is `davidsonville-townsite` (the note `wv_pqdn` filed it under West Virginia by mistake; it is in Arkansas). Gone: the Charles F. Brush House (Wikipedia's mansions list: demolished 1930) and Topeka's 1884 post office and courthouse (the 2015 Register form of the present building: razed, demolished 1931). Dropped: the "modern four-screen cinema" in Zanesville (the video's own words) and Job Carr's cabin in Tacoma (what stands is a replica museum). Nosource: Old Augusta, Mississippi (form read; no owner or public way in), Tauy Baptist Church (no record, form or Kansas listing found), the Strand in Salt Lake City (Cinema Treasures; only a comment says demolished), the Sioux Falls "new YMCA" (which building cannot be told), First Christian Church in Asheville (the congregation sold its downtown church in the early 2000s; which building and its fate not found), Fresno High School of 1896 (fate not found), and the Stedman Foundry in Helena (form read; neither point on the aerial shows the three stone buildings).

Where I hesitated: the Stedman Foundry. Its 1996 form is now readable and describes three limestone buildings, but at the address point and the lead's point the aerial shows US 12 and a large modern building with a parking loop by Spring Meadow Lake; I could not make out three parallel long buildings within half a kilometre, so it was closed as nosource rather than added. Job Carr: a replica museum (open Fridays and Saturdays in fall) could be argued for; it was dropped because nothing of 1865 is there.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

None: every lead handed out was settled.

## Tips
- `leadq.py done` refuses a reason that contains a number like "500 m" or "503": `lookrule.failed()` reads it as an HTTP error. Write "half a kilometre".
- `brick.py look <id> --pic 2` is worth running even for a new place whose first article picture is an old photograph: Commons often has a recent one as the second.
