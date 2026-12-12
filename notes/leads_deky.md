# leads_deky: Leads settled: a Chatham County mill, a LaFarge chapel and six city buildings
state: Massachusetts, Michigan, New York, North Carolina, Oregon, Washington, Wisconsin
region: mi, midh, nc, nyc, or, south, wa, wi
date: 2026-12-12
places: 8
file: data_leads_deky.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). All sixteen leads handed out were settled: 8 added, 0 on the map already, 2 gone, 4 dropped, 2 nosource, 0 later, 0 not reached.

Added: Baldwin's Mill near Pittsboro, NC (from the state's copy of the 1985 Register form, files.nc.gov CH0535); St. George's Church, Mohegan Lake, NY (Register record and Hudson Valley Ruins, 2012); the Milwaukee Auditorium, now the Miller High Life Theatre (Wikipedia, the theatre's box office page; cornerstone and dedication dates recorded); the Estes "Flat Iron" building, Fall River (Fall River Historical Society blog; a 2017 Commons photograph confirms it stands); the Mohawk Hotel, Clinton Hill, Brooklyn (Brownstoner 2010, one source); the Electric Building, Portland, Oregon (Register form 1988); Washington School, Tacoma (Register form 2006, KING 5 2013); the Masonic Temple (City Center), Jackson, Michigan (JTV, WKAR, the city's news page). Five were video names; the building meant was worked out from the town and name: the Brooklyn "Hotel Mohawk" taken to be the Clinton Hill one, and the Tacoma "washington school" the Register's Washington School, whose other name is Washington-Hoyt.

Gone: Sherburne Tannery marker site, Duanesburg (HMdb: the 1932 marker was found missing in 2013, nothing else to see); the earlier Lee Hotel, Oklahoma City (became the Lee-Huckins, demolished 1971). Dropped: North Battleford CNR station (International style, left out on purpose); Delaware Cemetery, Linwood, Kansas (a Delaware burial ground on private land with no manager's page inviting visitors, read from the 2020 nomination on kansashistory.gov); Mt. Sinai Synagogue, Cheyenne (the form classes it Mid-Century Modern); the Colrain LiDAR maybe casf1 (the ledger already holds a "no road" verdict of November 21; the sheet drawn again shows the same soft hollow, and the verdict was left as it was). Nosource: Enlarged Erie Locks 38 and 39, Little Falls (a 2026 blog says erased, the canal society sheet says fragments; nothing says what shows); the Elks lodge seen in the Paducah and Terre Haute video (no address or present state found).

Not checked: nothing on the ground. Hours: only the Milwaukee theatre is `open`, with hours='?' (shows by ticket). Present use of St. George's Church (the winery's web address has lapsed) and whether the Jackson City Center has opened were not confirmed. Baldwin's Mill is described from a 1985 form; the pin is the Register point, which the aerial shows in trees near the road and pond, not on a building picked out for certain. Red brick: Washington School yes (form), Baldwin's Mill and St. George's no (timber and stone); the rest '?'. The Electric Building's brick is "orangy-brown" in its form, left '?'.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- In a scheduled run, `lidar.py sheet` on one candidate took more than two minutes; run it in the background. Before `lidar.py mark`, check whether the lead's candidate already has a verdict: `mark` overwrites it (casf1 had one from November 21; it was put back by copying the clone's unit file over the workspace's).
- `lidar.py mark` notes: a semicolon in an unquoted note ends the shell command; quote the note.
- thewineryatstgeorge.com now serves an unrelated blog; do not take it as the winery's page.
- millerhighlifetheatre.com/box-office reads with `page.py`; /plan-your-visit and /venue-info answer 404.
- Kansas Register nominations: the county search page on kansashistory.gov links each PDF; grep the cached page in research/pages/ for `nominationsNRDB` to get the address.
