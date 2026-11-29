# nb_xkpm: Saint John, Fredericton, Miramichi, St. Andrews, Moncton, Memramcook, Florenceville, Bathurst, Dalhousie and Grand Falls, New Brunswick
state: New Brunswick
region: nb
date: 2026-11-29
places: 12
file: data_nb_xkpm.py

## What this batch is
Twelve places in New Brunswick (81 on the map before, 93 after) taken from the Canadian Register of Historic Places: the Prince William Streetscape in Saint John, the Marysville company town at Fredericton, Beaverbrook House (Miramichi), the Algonquin Hotel (St. Andrews), the Thomas Williams House (Moncton), the Gayton and Florenceville covered bridges, and four churches in Bathurst, Dalhousie and Grand Falls. Each Register statement was read with `page.py --all` (the second Beaverbrook statement too, since the two disagree on its storeys); the covered-bridge coordinates and the Marysville and streetscape points came from Wikipedia's lists. Region nb was claimed with `choose.py --thinnest`. Pins were looked at on the Esri aerial (no LiDAR or state imagery in Canada); two were moved onto the church (Dalhousie, Grand Falls Assomption). Not checked: opening hours for every place the public goes into (Beaverbrook House, Thomas Williams House, the Algonquin, the churches: all `hours='?'` or "not checked"), interiors, parking, and what is open inside Marysville. The Gayton Covered Bridge pin is approximate: Wikipedia's point falls in a field away from the river, and Commons' photograph of it is about 630 m from that point, so the true spot is nearby but was not fixed. The All Saints (Grand Falls) pin marks its street address; the church was not picked out on the aerial. Pictures: six found on Commons through `photo_find.py`, six places have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Post Office, Bank of New Brunswick, Palatine and Stockton buildings | Prince William Street, Saint John, NB | Each has its own Register page (the streetscape page names them); they are part of the Prince William Streetscape entry | Individual entries and pins |
| Dalhousie Town Hall and Old Bathurst Post Office | Dalhousie and Bathurst, NB | Appeared as provincial historic sites in a Register search | Register ids and statements |
| Fort Nashwaak, Meductic, Tonge's Island, La Coupe Dry Dock, Denys Fort, Minister's Island pre-contact sites | NB | National Historic Sites on Wikipedia's list | What can be seen above ground; several are Indigenous or archaeological sites that need care |
| St. George's Anglican Church (Bathurst, Register id 5969) and Gayton-area covered bridges (about 60 remain in the province, 15 in Kings County) | NB | Register page read for the church (1864-73; the page also shows a post-fire picture); Wikipedia's list of covered bridges has a table with coordinates | Whether the church was rebuilt after the fire; which covered bridges are worth a batch |

## Tips
- Searching historicplaces.ca through web search with allowed_domains returns Register ids quickly; the Register's own search page is not needed. `python3 tools/page.py <url> --all -n 30000` and cutting between "Share | -->" and "Recognition ." gives the statement.
- `tools/geo.py "<number> <street>, <town>, New Brunswick"` on a Register street address gave a PointAddress match on the building for 8 of 10 addresses; `nom.py` found almost none of New Brunswick's churches by name.
- Wikipedia's "List of covered bridges in New Brunswick" is read with `page.py --all` (not `wiki_raw.py`, which returns no table); it gives a coordinate for each bridge, but at least Gayton's is off the river.
- If `publish.sh` stops and `resync.sh` says it kept many files in tools/, they may be stale copies from an older workspace, not your own work: the build then breaks ("N() got an unexpected keyword argument"). Setting the workspace up afresh with `setup.sh` from a clone reset to origin/main, and copying back only your data file and pics file, fixed it here.
- `photo_find.py look` stops with "cirrussearch-too-busy" if asked for five places at once when Commons is slow; run it again after a minute (it keeps what it already did).
