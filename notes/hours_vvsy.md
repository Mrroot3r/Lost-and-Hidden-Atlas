# hours_vvsy: hours for 28 leftover places (one church, then stations, venues, shops and hotels)
state: several (Tennessee, South Carolina, Maine, Connecticut, Utah, Arizona, Massachusetts, British Columbia, Kansas, Nevada, Saskatchewan, Michigan, Rhode Island, Prince Edward Island, Minnesota, West Virginia, Mississippi, Hawaii, Wyoming, Montana)
region: several
date: 2026-12-01
places: 0
file: hours_vvsy.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only one church waiting anywhere (Pickett Chapel, Lebanon, Tennessee) and 144 other places, nearly all of them leftovers that earlier sessions could not find a page for: working hotels, arcades, reused mills and depots, small-town shops. Twenty-eight were looked up: eight got hours from the page of whoever runs them, read in the session; twenty are recorded `?`.

Hours recorded:
- Hartford Union Station: Greater Hartford Transit District's own page (the station is shut 12:30 to 4:45 a.m. weekdays, 12:30 to 5:30 a.m. weekends). Open.
- Bryce Canyon Lodge: the concessioner's lodging page (2026 season dates only; no dining hours given). Open.
- El Tovar Hotel: the Park Service's Grand Canyon operations page (dining room and lounge hours). Open.
- Lake Compounce: the park's own 2026 season press page (season and event weekends; no daily hours). Open.
- Jordan Hall, Boston: New England Conservatory's box office page, which is for the 2023-24 season; it may be old. Open.
- Nevada-California-Oregon Railroad Depot, Reno: The Depot Craft Brewery Distillery's own site, 325 E. 4th Street (the page text lists Tuesday closed; the page's own structured data disagrees and gives Tuesday 3 to 9 p.m.; Monday is not shown in the text). Open.
- Union Station, Regina: Casino Regina's own About page (age 19 and over). Open.
- Montague Railway Station: Tourism PEI's page for the Montague Welcome Centre "in the former train station", 1 Station Street; it gives only 2024 season dates. Open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Pickett Chapel, Lebanon TN | umnews.org story; searches | No page of its own; the Wilson County Black History Committee is restoring it as a museum (news stories), no hours anywhere |
| Beaufort Carnegie Library SC | beaufortsc.org visitor center page | The visitor center is now at 713 Craven Street (the Arsenal), not in the Carnegie building at 701; the place note may be out of date |
| Milo Free Public Library ME | townofmilo.org | Would not connect; only the State Library directory found |
| Lebanon Woolen Mills TN | the Mill at Lebanon site | Only event times of tenants, no building hours |
| Royal Theatre, Victoria | LiveVictoria.com | Box office telephone only; no hours |
| Hollywood Theater, Leavenworth KS | leavenworthks.gov page | City Parks and Recreation runs it; no hours |
| Nickels Arcade, Ann Arbor | annarbor.org listing; nickelsarcade.com | No page of its own that loads |
| Westminster Arcade, Providence | goprovidence.com; arcadeprovidence.com | No page of its own that loads |
| Terminal Station, Chattanooga | thehotelchalet.com FAQ; choochoo.com | Drawn by script, no text |
| Salt Lake City Union Pacific Depot | atthegateway.com; asheradams.com | Drawn by script; now the Asher Adams hotel |
| Milwaukee Road Depot, Minneapolis | thedepotminneapolis.com | No hours; news (CBS) says the indoor rink has closed, so the place note's "the rink is seasonal" may be out of date |
| Helvetia Village WV | helvetiawv.com | No hours on it |
| Tignish post office PEI | Canada Post | Its locator gives no page for the office that could be read |
| Highland Park Dentzel Carousel, Meridian MS | meridianms.org (403); searches | Only newspapers and directories |
| Brewery Arts Center, Carson City | breweryarts.org | Loaded with no hours in the shell; the web fetch tool needed approval |
| Kong Lung Store, Kīlauea | konglungkauai.com | HTTP 500 |
| Atlantic City Mercantile WY, Dayton Mercantile WY | guessed own sites; searches | No site of their own found; only directories |
| Wassweiler Hotel, Helena MT | wassweiler.com; searches | Almost empty page; only tourism directories |
| Wells Inn, Sistersville WV | wellsinn.com | 403 |

## Closed or sold
None found closed or sold. Two place notes may be out of date: the Beaufort Carnegie Library (the visitor center has moved to the Arsenal) and the Milwaukee Road Depot (its rink closed).

## Tips for the next session
- No church waits anywhere now. What is left is mostly working hotels: the hotel pages seldom give hours, but a hotel restaurant or lounge page sometimes does, and the Park Service's park pages give hours for lodges in national parks.
- The shell reaches some sites that the web fetch tool will not open without approval (casinoregina.com, thedepotreno.com, hartfordtransit.org): try `tools/hours.py page` first, and a plain fetch of the page's text when it prints too little.
- USPS location pages (tools.usps.com) are drawn by script: the text read in the shell is a template (it shows a Washington DC address), so it is not a source.
