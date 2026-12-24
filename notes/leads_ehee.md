# leads_ehee: Leads settled: a canal office, a 1797 house, a carnival museum, a lost battery and a camp-meeting town
state: Alabama, Alaska, Connecticut, New York
region: ak, al, cthv, nyc, wny
date: 2026-12-24
places: 5
file: data_leads_ehee.py

## What this batch is
A scheduled leads session: 16 leads from `tools/leadq.py next 16`. Outcomes: 5 added, 1 on the map already, 0 gone, 1 dropped, 7 nosource, 1 later, 1 not reached (the Sacramento video names). Added: the Farmington Canal office building at 12 West Main Street, Avon, Connecticut (Wikipedia and Historic Buildings of Connecticut; the second only says it is "thought to have" held the canal offices, so `conf='mixed'`); the McBurney House of 1797 near Canisteo, New York (the 1932 state marker on HMdb, Wikipedia, and a 2025 Hornell Sun piece whose claim that it is a historical-society museum with a tunnel is written as not confirmed); the Mobile Carnival Museum in the Bernstein-Bush House (Wikipedia and the Encyclopedia of Alabama, which calls it a Creole cottage of 1872 where Wikipedia says mansion; the museum's own site answered 403, so `hours='?'`); Fort Babcock, the unfinished Battery 290 on Kruzof Island near Sitka (the Army Corps of Engineers' fact sheet of August 2024 and KCAW, January 2022; Tongass National Forest, by boat); and Shelter Island Heights as a town entry (the Park Service record, Wikipedia and the Town of Shelter Island's plan, which says Robert Morris Copeland laid it out in 1872). Pages were read with `page.py`, `wiki_raw.py` and `form.py`, found by web search. Pins are address points (Avon, McBurney, Mobile), the federal names-file point (Fort Babcock, `area`, nothing picked out under the trees, no 1 m LiDAR there) and Wikipedia's district point (Shelter Island Heights, `area`). The Avon address point falls beside a small building west of the church, so it is `site`; the picture chosen for it is a Commons photo of a white two-storey building on Route 44 (West Main Street) 55 m from the pin, the likeliest match, not proved. NOT checked: anything on the ground; red brick for all five (`?`); parking; the museum's hours; how much of Fort Babcock's camp, power plant and Lava Point station is left, and whether the 2025 clean-up was done.

Hesitations: the McBurney lead also named the Kanestio Castle marker in Canisteo (a Native village burned in 1764; the marker is all there is, and no one who manages the site invites visitors), which was not added. The Kansas City lead held five Register listings and was closed as on the map for the Barclay Building, which was there already; of the rest, the Aines Farm Dairy is a Moderne plant of 1946 (past the year line), the Goodenow Textiles building and the Kuehne-Schmidt Apartments are plain commercial and apartment buildings (forms read from Missouri's copies), and the Hiland Telephone Exchange has only its Park Service record. The Shelter Island lead also named Camp Quinipet, a children's camp of the Methodist conference; no page says it takes visitors, so it stays out. The Alabama Baptist building was closed as nosource although it surely stands: it was moved to Furman in January 2022, but nothing read says where in the village. The Rookery Tavern at Deposit rests on a one-line marker only; a search result at theoldhouselife.com answered 404.

Pages that failed: churcheslist.com (403), alabamamosaic.org (no connection), mobilecarnivalmuseum.com (403), fortwiki.com (403), theoldhouselife.com (404).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Alabama Baptist building (moved) | Furman, Wilcox County, AL | Moved from Judson College, Marion, on January 26, 2022 and given to Bethsaida Baptist Church; on the Wilcox Historical Society's 2026 tour (The Alabama Baptist, January 27, 2022) | Where in Furman it stands |
| Camp Quinipet | Shelter Island Heights, NY (41.0708, -72.3822) | Methodist children's camp since 1922, Register district 2005 (nps.gov/places/camp-quinipet.htm) | Whether visitors are welcome |
| Goodenow Textiles, Kuehne-Schmidt Apartments, Hiland Telephone Exchange | 3710 Main, 3737 Main, 1020 E 63rd St, Kansas City, MO | Register forms read for the first two (Missouri's copies); record only for the exchange | Something to make them more than ordinary buildings |

## Tips
- `W('Title')` from `data_ma` already returns a `[label, address]` pair: do not wrap it in `L(...)`. `photo_find.py new` crashes on a nested link (it reads the label as a list).
- `photo_find.py look` on four places took eight minutes at Commons' slow pace with no login; run it in the background from the start.
