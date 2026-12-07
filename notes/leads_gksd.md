# leads_gksd: Leads: Pythian Temple in New Orleans, Hotel Deming in Terre Haute, three Lamont County churches, Montrose near Tallulah
state: Alberta, Indiana, Louisiana
region: ab, in, la
date: 2026-12-07
places: 6
file: data_leads_gksd.py

## What this batch is
A leads-queue run: twelve leads from `leadq.py next 12`. Outcomes: 4 added (6 places: the Lamont County lead held three churches not yet on the map), 0 onmap, 2 gone, 0 dropped, 2 nosource, 4 later.

Places added: the Pythian Temple in New Orleans (HMdb marker 115974 for the cornerstone and opening, 64 Parishes for its later history, SAH Archipedia, read with the web fetch tool, for architects, materials, the 1957 slipcover and its removal in 2017); the Hotel Deming in Terre Haute (the Wabash Avenue–West Historic District nomination on NPGallery, Wikipedia's district article, Inside Indiana Business); three Ukrainian churches of Lamont County, Alberta, from their Canadian Register statements: St. Nicholas near St. Michael (7920), the Presentation church at Delph (7921) and the Nativity church at Leeshore (7924); and the Montrose Plantation House near Tallulah, Louisiana (a second National Register form on NPGallery with a text layer, `GetAsset/a56b1c67-...`, which the earlier note had not found; Wikipedia).

Gone: the 1884 Iowa Masonic Library building in Cedar Rapids (demolished 1952; the 1955 building on its site is already on the map). Fort Harrison at Terre Haute: only marker stones remain, inside the private Elks Fort Harrison Country Club.

Nosource: the Kansas City Bolt and Nut plant (no source says what stands; a post-closure hazardous-waste site split among owners, Port KC holding most of it); the Granville Friends Meeting House (only the 1932 marker text).

Later (a page would not open): the Topeka auditorium (tscpl.org local-history pages 405), South Argyle United Presbyterian Church (403s and a 404), the Knickerbocker Ice ruins at Rockland Lake (the state parks' master-plan PDFs now 404), St. Paul's Methodist Episcopal in Atlantic City (umc.org 403).

Not checked: whether any of the six opens to visitors; service times at the three Alberta churches; the Hotel Deming's exact building (the address point for 619 Cherry Street fell on a parking lot; the pin was moved onto the tallest block beside it and marked area, and no picture of the hotel was found); that the house at the Montrose pin is Montrose (marked area; the form is from 1982); red brick at the Deming, St. Nicholas and Montrose. Pythian brick recorded as no and buff from SAH Archipedia's "light-brown brick", though the Commons photographs look orange-tan.

Where I hesitated: Topeka: the video's "auditorium with a pipe organ" could be the old city auditorium (whose 1905 organ was junked in 1930) or the 1938–1939 Municipal Auditorium; left as later, since the library pages that would settle it would not open. Fort Harrison: closed as gone, not added as a marker site, because the markers stand on private club ground with no source saying visitors may go in. Montrose: a modest frame house kept as a rare surviving Greek Revival plantation house in its parish (the form's own words); a reviewer may judge it too ordinary.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- historicplaces.ca pages carry the Register's position in their page source (`Latitude" content=`); `page.py` keeps the page in `research/pages/`, so grep there rather than fetching again.
- For a Louisiana listing whose form `form.py` finds as photographs only, search NPGallery for a second asset: Montrose had a text form under another GetAsset id.
- `photo_find.py look` on five places took well over ten minutes without a Commons login; run it in the background.
