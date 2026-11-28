# hours_vsyp: hours for the last six waiting churches and 19 museums and other places
state: several (Alberta, Ontario, New Mexico, Indiana, Missouri, California, Iowa)
region: several
date: 2026-11-28
places: 0
file: hours_vsyp.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only six places of worship were still waiting anywhere (Alberta 2, New Mexico 2, Ontario 1, Indiana 1); all six were looked up. After them, museums and other open places: New York's remaining 57 are nearly all Carnegie library branches in New York City, post offices and hotels, whose pages (NYPL, Brooklyn and Queens libraries, the Met Cloisters) would not open from here or are drawn by script, so the session moved to Missouri, California and Iowa. 25 places recorded: 14 with times, 11 as `?`.

Hours recorded (address or town on each page checked against the place):
- Kysylew Nativity of the Holy Virgin Orthodox, near Andrew AB: the OCA parish page (Sunday 10 a.m. Divine Liturgy, call ahead). Open.
- Basilica of Our Lady, Guelph: the basilica's own site (Mass times). Its contact page also says the basilica is open daily 8 a.m. to 3 p.m., but that page answered 404 while showing the text, so it was left out of the row.
- First Missouri State Capitol (Missouri State Parks hours page); Lone Jack Civil War Museum (historiclonejack.org, March to October); Woodneath (Mid-Continent Public Library branch hours); Hall of Waters (city of Excelsior Springs, 201 E. Broadway, city office hours); Belton historical railroad (2026 schedule, May to October Saturdays); Webster County museum, Marshfield (the historical society's page on mogenweb, "through the summer"; the page looks old).
- Petaluma Historical Library and Museum (20 4th St); Turlock Carnegie Arts Center (250 N. Broadway); Kelso Depot (NPS things-to-do page, last updated 2022; days not given); Yosemite Museum (NPS place page).
- Cedar Rapids Museum of Art (410 3rd Ave SE, the Carnegie building is part of it); Union Pacific Railroad Museum, Council Bluffs (200 Pearl St).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Patrick's, Medicine Hat | holyfamilymh.ca (home and a bulletin PDF) | 403; the Calgary diocese site would not connect; only directories found |
| Muncie Friends Church | searches; muncieevents.com | No page of its own; the note already says it was for sale in 2024 |
| San Ysidro Oratorio, Los Cordovas NM | searches | Private family oratorio; no page of its own |
| Chapel of Santa Cruz, Ojo Caliente NM | searches | No parish page found naming it |
| Patee House and Jesse James Home, St. Joseph | pateehouse.com | **The domain no longer belongs to the museum**: it is a shop selling party supplies. No other own page found |
| Robidoux Row, St. Joseph | stjosephmo.gov/376 | City page gives address and phone only |
| Ben Ferrel Platte County Museum (Krause Mansion) | benferrelmuseum.blog | Only a holiday-tours notice, no regular hours |
| Webb City Carnegie Library | webbcitymo.org/library | Gives only city office hours |
| Healdsburg Museum | healdsburgmuseum.org (visit, contact) | Hours section showed only an autumn closure notice |
| Sonoma Carnegie Library (Sonoma Visitor Center) | sonomavalley.com | **The visitor center's address is now 24 East Spain Street (at the Toscano Hotel)**, not the Carnegie building: whether the old library is still the visitor center wants checking |

## Leads not finished
- Missouri libraries Marceline, Fayette and Albany: one search each found no page of their own; left waiting, not recorded.
- New York City Carnegie branches: bklynlibrary.org answers 403, queenslibrary.org does not connect, nypl.org is drawn by script. A session with a browser could do these.

## Tips for the next session
- No church waits anywhere now; the job is museums (`hours.py list <state>` without `--kind worship`).
- Many small-museum and library sites do not connect from the cloud shell at all; the state park and NPS pages do.
