# mb_qtvx: Manitoba: third scatter
state: Manitoba
region: mb
date: 2026-12-01
places: 10
file: data_mb_qtvx.py

## What this batch is
Ten places in Manitoba (96 before, 106 after), spread from Brandon and Reston in the west, Elkhorn, Deloraine, Pilot Mound and Arden in the south and middle, to Holland, Roseisle (Leary Brickworks) and Winnipeg: the Brandon Armoury, Reston CPR engine house, Elkhorn Masonic Hall, three surviving bank vaults of towns that moved to the railway (Old Deloraine, the Old Mound at Pilot Mound, Arden), the Leary Brickworks, the Holland Trappist monastery, Ralph Connor House and St. Boniface City Hall. Every fact is from the Manitoba Historical Society's "Historic Sites of Manitoba" page for the place (read with page.py; coordinates are theirs), plus the Armoury museum's own page for its hours. Not checked: owners, parking, interiors, hours for Ralph Connor House (its site would not open from the shell), whether anything shows at the Old Mound or Leary pins on the aerial (no LiDAR in Manitoba; both are marked as area pins). Brick colour came only from the Commons picture of St. Boniface City Hall (red) and the Society's words for Leary (salmon-red); others are "?".

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sidney Brickworks | Sidney, North Norfolk | MHS: 1911 brickworks, 10 kilns, drying tunnels, remnants visible; private land, no visits | A site coordinate (the MHS page prints none) and a legal way to see it |
| Bank of Toronto Vault, Holmfield | Holmfield | Named on the MHS bank-vault pages | The MHS page address (not found by guess) |
| Carberry Agricultural Society Display Building | Fairgrounds, Carberry (49.86438, -99.37395) | Provincially designated; MHS page has only the coordinate | A description from the Province's heritage page |
| Killarney flax fibre warehouses | North Railway St, Killarney | MHS: three metal-clad late-1970s warehouses | Probably too modern to want |

## Tips
- MHS page slugs can be listed in one go: fetch the HTML of mhs.mb.ca/docs/sites/abandoned.shtml with requests and take every href ending .shtml (about 590 slugs, the names of heritage buildings and ruins). Guessing slugs mostly fails.
- Wikipedia's NHS list prints badly through wiki_raw.py; page.py --all -n 60000 on the article reads it.
- Brandon City Hall and Pine Falls paper mill have MHS pages but are demolished; do not add them. app_smoke.js is for the Android app; for a hosted build use smoke.js after serving dist/web.
