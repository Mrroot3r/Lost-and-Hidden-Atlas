# leads_qvtm: Leads: a club, an army post, a gallery bridge, two churches and a cotton mill
state: Connecticut, Georgia, Mississippi, Ohio, Texas, Wyoming
region: ctsw, ga, ms, oh, tx, wy
date: 2026-12-05
places: 6
file: data_leads_qvtm.py

## What this batch is
Twelve leads from the queue (leadq.py next 12), Outcome count: added 6, onmap 0, gone 2, dropped 1, nosource 2, later 1.

Added: the Athletic Club of Columbus (Wikipedia, Park Service record), Fort Mackenzie in Sheridan, Wyoming (Wikipedia, the
1981 Register form read in full, the VA's page), the Old Yale Art Gallery, Street Hall and the bridge over High Street in New
Haven (Wikipedia; hours from the gallery's visit page through the web fetch tool, as page.py got 403), First Presbyterian
Church of Dallas (Wikipedia; service times from the church's own front page, in an August 2026 news item), Bethany
Presbyterian Church near Union Point, Georgia (Georgia Historical Society marker page; Emory's Historic Rural Churches
collection page, which says the 1872 sanctuary is the present one) and the John M. Stone Cotton Mill in Starkville (SAH
Archipedia through the web fetch tool; Mississippi State University's 2025 news page). Build dates recorded for Dallas,
Columbus and the 1928 Yale building (built_qtsr.py). Pins looked at on the aerial; the Dallas pin was moved 44 m from the
address point onto the church's dome. Not checked: anything on the ground; red brick except Fort Mackenzie (the form says
red brick), so the rest are '?'; whether Bethany still holds services; the VA's present visitor rules (its page says to
call); parking everywhere. No Commons picture fitted the three places without a Wikipedia picture.

Closed: Mobile Yacht Club gone (the present clubhouse is post-1979); Tacoma's Central School at 12th and G gone (demolished
1914); Lewis Academy and the 1908 central fire station in Wichita nosource (could not tell which building the video meant;
the Tihen newspaper notes give no address); the nine Lee's Summit residential districts dropped as ordinary houses.
Later: the Victoria lead mine chimney at Rossie, NY (Mindat 403; the one page read gives no spot or owner).

Hesitations: the Dallas lead also named "an older one" (the 1882/1897 church at Harwood and Main); nothing read says what
became of it, so only the 1913 church was added. The Lee's Summit lead bundled the Bailey Family Farm (Register 06000537,
private, form of 2006) with the districts; it was closed with them, but the farm could be a lead of its own.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bailey Family Farm Historic District | SW corner of Bailey and Ranson Roads, Lee's Summit, MO | Register 06000537; privately owned farmstead with an English barn and a dairy barn (form, Missouri State Parks copy, 2006) | Whether it still stands and can be seen from the road |

## Tips
- photo_find.py look for three places ran past the two-minute shell limit; run it with a longer timeout.
- leadq.py done refuses a nosource whose text mentions a page answering 403, even when another page was read; use later then.
