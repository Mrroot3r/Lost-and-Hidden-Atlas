# leads_mfsv: Leads: Talladega square, a Hartford children's village, a Cincinnati YMCA and an Annapolis Royal inn
state: Alabama, Connecticut, Nova Scotia, Ohio
region: al, cthv, ns, oh
date: 2026-12-10
places: 4
file: data_leads_mfsv.py

## What this batch is
A scheduled leads run. Sixteen leads were handed out by `leadq.py next 16`, and all sixteen were settled: 4 added, 1 on the map already, 5 gone, 3 dropped, 3 nosource, 0 later, 0 not reached. Added: Talladega Courthouse Square (the 1972 Register form, read in full through `form.py`); the Children's Village of the Hartford Orphan Asylum (Wikipedia and the Register record; the Park Service form holds only photo captions); the Central Parkway YMCA in Cincinnati (WCPO's 2016 reopening article, the YMCA of Greater Cincinnati's own pages); and the Bailey House in Annapolis Royal (the Canadian Register statement, Wikipedia, the inn's own page). Not checked: whether the Talladega buildings the 1972 form names still stand as described; what of the Hartford campus can be seen from Albany and Bloomfield Avenues; the parking for all four (the YMCA's lot on Gandolfo Alley is a mapped lot whose owner was not checked); interiors. Red brick for three places was read from the Commons photographs chosen for them; the Bailey House is wood with a red brick chimney in its photograph (`some`). The Bailey House's date is given both ways (`conf='mixed'`): about 1770 (Canadian Register) and 1815-1820 (Wikipedia; about 1817 on the inn's page). Build dates were recorded for the YMCA only (cornerstone 1917, completed 1918).

Lead outcomes and where I hesitated:
- Gone: Lankershim Hotel (Wikipedia: largely demolished in the early 1980s; a parking garage was built on its remaining first floor, now retail; gone was chosen because nothing of the hotel is described as left to see); Worcester Block, Portland (Oregon Encyclopedia: demolished 1941); Agricultural Hall of the Centennial Exposition (Wikipedia names the four exposition buildings left, and it is not among them); St. James's Club, Montreal (1864 clubhouse demolished 1961; the 1960 office building is a modern block, not wanted); Sacred Heart Hospital's first building, Spokane (site now the Convention Center).
- On the map: St. Croix Boom Company house and barn, whose existing entry `st-croix-boom-site` already names them as standing nearby, apart from the wayside.
- Dropped: Buena Vista, Abell House and Ocean Hall in St. Mary's County, Maryland (two ordinary private frame houses and a private 1703 house at the end of a farm lane; hesitated over Ocean Hall, which is old enough to be wanted, but no source says it can be seen from a public road); Old Riedel Dam (only the marker is public; the remains lie 250 yards off on land that is not public); Homansville kilns (no public land at either point, deep pits, nothing seen on the aerial before).
- Nosource: the St. Johnsville milk plant (OpenStreetMap and the aerial only; no written history found); Akron City Hospital's old building (nobody can tell which building the video meant; the first hospital was a frame house at Broadway and Center); the Order of Railway Conductors building in Cedar Rapids (the order's headquarters is named in the city's survey, but nothing read says what became of the 1897 building or what stands on the corner).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ocean Hall | Bushwood, St. Mary's County, MD (38.28361, -76.80278) | Wikipedia: a house believed built in 1703, Flemish bond brick walls original, on the Register since 1973 | Whether it can be seen from a public road, or ever opens (a house tour, a heritage day) |

## Tips
- `leadq.py done` cannot correct a reason once recorded ("closed already"): write the reason carefully the first time, or fix the row in your own `tools/lead_<four letters>.py` by hand.
- An apostrophe inside a single-quoted pin note ("the square's") breaks the data file; `build_sites.py` says so, but `leadq.py done ... added` run straight after a failed build still accepts the place from the previous build.
- `photo_find.py look` on four places took about six minutes without a Commons login: run it in the background from the start.
