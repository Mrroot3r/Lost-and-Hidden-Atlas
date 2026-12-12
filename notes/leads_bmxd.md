# leads_bmxd: Leads: Ottawa's Main Street, a Davenport Turner hall, Conwell Hall and an old iron mine
state: California, Iowa, Kansas, New York, Pennsylvania
region: ca, ia, ks, midh, pae
date: 2026-12-12
places: 5
file: data_leads_bmxd.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. **Added 5:** the Historic Ottawa Central Business District in Kansas (Register record and the 2006 form, now readable as text through `form.py 06000622`, plus the Kansas Historical Society's listing page; the KSHS page says listed February 7, 2008 where the form's supplementary sheet says February 7, 2006: no year is given in the entry); the Northwest Davenport Turner Society Hall (Wikipedia; a Commons photograph shows it covered in siding, so `brick='no'`, `bcol='maybe'`); Conwell Hall at Temple University (Temple's own building-namesakes story and Gerry Wilkinson's Carnell Hall history; dedication 1924 recorded in `built_bgxy.py`); Fresno's 1939 U.S. Post Office at 2309 Tulare Street, now Fresno Unified offices (Historic Fresno's Local Register page only, copyright 2010; whether the small post office inside still runs was not checked; "Monumental Moderne" is that page's word, judged not modernist in the sense of the rule); and the Hasenclever Mine in Harriman State Park (losthistory.net and Harriman Hiker for what is there, the State Parks page for hours; `mixed` because losthistory gives both 1765 and 1760). Pins: four address lookups and one OpenStreetMap point, all looked at on the aerial; the Hasenclever parking point is the mapped Tiorati Brook Road lot about 1.4 km east of the mine, not checked against the trail. No LiDAR sheet was made. Interiors not checked anywhere.

Counts: handed 16; added 5, onmap 2 (Wardman Park Hotel: the 1918 wing was demolished in 1979 and its surviving Wardman Tower is `wardman-tower-dc`; Eudora Main Street: `gaps.py` lists no Eudora Register listing missing, closed against `cohn-gardner-hill-store-eudora-ks`), gone 1 (First Baptist, Fort Worth), dropped 1 (the six private Virginia houses, left out on purpose; Waveland and Morven are on the map separately), nosource 4 (Philadelphia Record Building, the Ellsworth in Atlantic City, Luna Park in Scranton, the Potato Hill house), later 1 (Akron's First Methodist Episcopal Church: akron.thomconte.com reset the connection); not reached 2 (Fort Massachusetts on Ship Island, which still needs Mississippi's outline widened by the maintainer, and the roadside pit esf3, which needs a look on the ground).

Hesitations: the Wardman lead was closed as on the map though the 1918 building itself is gone; Eudora Main Street was closed as on the map though there is no single street entry; Luna Park has remnants but no source says the public may reach them.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py look` on five places took about seven minutes without a Commons login; run it in the background from the start.
- Wikipedia's only "Record Building" is in St. Augustine, Florida; a video's Philadelphia "record building" needs another road (Philadelphia Architects and Buildings, the PhillyHistory blog).
