# leads_sjfw: Leads settled: Potomac Dam No. 5, a Claverack library, a Tonkawa house and a Fairhope concrete-block house
state: Alabama, New York, Oklahoma, West Virginia
region: al, midh, ok, wv
date: 2026-12-24
places: 4
file: data_leads_sjfw.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads were handed out and all sixteen settled: 4 added, 4 already on the map (onmap), 0 gone, 2 dropped, 6 nosource, 0 later, none left undone. **Added:** Power Plant and Dam No. 5 on the Potomac (Wikipedia, and the National Park Service's page on the abutment repairs for the 1857–1870 dates, the closed Dam No. 5 lot and the detour; C&O Canal Trust for the lot); the old Claverack Free Library building of 1932 (the library's own history, Wikipedia, a 2019 radio-station copy of the library's offer to lease or sell it); the Mahoney House, Tonkawa, and the Zurhorst House, Fairhope (each from its National Register record and form, read as text with `form.py`, and a Commons photograph of 2013 or 2012 showing it standing). Pins: three address lookups that land on the buildings on the aerial; the dam pin was moved from Wikipedia's point in the river onto the dam crest. **Not checked:** nothing was seen on the ground; whether the Dam No. 5 lot has reopened (the Park Service expected the work to run through winter 2026–27); what has become of the old Claverack library since 2019; the Mahoney House's brick colour comes only from the 2013 photograph (tan, so `brick='no'`, `bcol='buff'`); the Dam No. 5 power house's brick colour was not seen (`brick='some'` for a brick plant and a stone dam).
**onmap:** Henry Covered Bridge, Francis Hopkinson House, Rikard's Mill, Indian Camp Covered Bridge (each within 53 m of an entry of the same name).
**dropped:** East Farm, Head of the Harbor (private estate about 300 m from any public road on the aerial, no source names a place to see it from); Walker County alms house cemetery (the University of Alabama list gives only a section number; unmarked graves on unknown land).
**nosource:** Mount Victory tower (federal names file only); Zemurray Gardens (64 Parishes, from a 2003 book, says the gardens could be visited in spring; nothing newer found, private drive); Stone Quarters on Burgin Road (record address restricted, form a handwritten survey sheet); Osceola Town Hall (no source ties the 1882 church to a building; the town's 1426 Osceola Road building is a large low one on the aerial); the Lowndes County stores (no text source at all); Old Autaugaville Post Office (OpenStreetMap note only).
**Where I hesitated:** the Fairhope lead named two buildings; only the Zurhorst House was added and the lead was closed with it, so the Greeno Masonic Lodge is put back below. The Claverack library is modest and empty; kept because the owner prefers a doubtful old building to none, and it is view-only. Zemurray could become a place if a current page of the owners or the parish says the gardens open.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Greeno Masonic Lodge | 66 South Section Street, Fairhope, AL (30.52155, -87.90316) | Lodge of 1911, described in the city's 2015 survey (note atmore_yoqd) | The survey not read this time; a source newer than 2015 that it stands |

## Tips
- `leadq.py done` refuses any outcome text holding a number like 500 ("over 500 unmarked graves"): `lookrule.py` reads it as an HTTP error. Write the number in words.
- `photo_find.py look` on two places took about three minutes without a Commons login: start it in the background from the first, as PROMPTS.md warns.
