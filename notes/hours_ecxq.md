# hours_ecxq: hours for 17 New York post offices and one Newfoundland church
state: several (New York, Newfoundland and Labrador, South Dakota)
region: several
date: 2026-11-30
places: 0
file: hours_ecxq.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three churches were still waiting anywhere (two in South Dakota, one in Newfoundland); after them, New York's working post offices, which had waited because the Postal Service's location pages give `hours.py page` only a placeholder template (a Washington, DC address and sample hours), not the real office.

Twenty places were looked up: 18 got hours, 2 are recorded `?`.

Hours recorded:
- Holy Apostles, Renews NL: the Archdiocese of St. John's page for Holy Family Parish (Brigus South–Cappahayden), which lists Holy Apostles Church – Renews among its churches and gives "Sunday: 9:30am – Renews".
- 17 New York post offices (Amsterdam, Beacon, Lake Placid, Hoosick Falls, Cooperstown, Ticonderoga, Schenectady, Port Jervis, Scotia, Hudson, Delmar, Hudson Falls, Bangall, Rhinebeck, Ballston Spa, Middleburgh, St. Johnsville): each from its own USPS location page (`tools.usps.com/locations/home.htm?location=<n>`). The page fills itself in with JavaScript, so it was read in the workspace's headless Chromium (Playwright, page text after load), not with `hours.py page`. The street address on each page was checked against the place: exact for Lake Placid (2591 Main), Port Jervis (20 Sussex), Scotia (224 Mohawk Ave), Hudson (402 Union), Hudson Falls (114 Main), Delmar (Delaware Ave), Ballston Spa (Front St); Amsterdam's page says 10 Church St where the place text says 12–16 Church St, and Rhinebeck's 6383 Mill St where the place says 6387: the same building in each case as far as can be told (one post office in each town). The others are the only post office in their town. The hours are the page's main post office hours; lobby and PO box hours can be longer.

Not checked: nothing seen on the ground, no telephone calls.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Agnes Church, Utica SD | Diocese of Sioux Falls parish list (sfcatholic.org/parishes/) | **Utica is not in the diocese's list of parishes and churches**; no parish page or Mass times found. It may no longer hold regular Mass; check the place text |
| Vangen Church, Mission Hill SD | searches for a congregation or synod page | Only directories (churcheslist, faithstreet, dakotaathome); no page of its own |

## Leads not finished (left waiting, not recorded)
- Troy, Whitehall, Saratoga Springs (475 Broadway) and Gouverneur post offices: their USPS location numbers were not found by search (guessed neighbouring numbers were Troy IN/SC/ME/TX and Whitehall PA/MT), and Saratoga's page (location 1433497) would not render. Gouverneur's place text says its present use as a post office is not confirmed. Not marked `?` because the Postal Service does have a page for each that a later session can read.
- Hotels (DeWitt Clinton Albany, Syracuse, Utica) and the West Taghkanic Diner: not looked at / no own site found for the diner (only OpenTable and listing sites).

## Tips for the next session
- USPS location pages: search `tools.usps.com locations <Town> NY <ZIP> post office` with the domain limited to usps.com; the numbers run roughly alphabetically by town, so an unfound town is often a few numbers from a listed neighbour. Read the page with a headless browser (Playwright, `domcontentloaded`, wait ~6 s, take `document.body.innerText`); `hours.py page` gets only the template.
- No church waits anywhere now; the next hours session starts on museums (leave off `--kind worship`).
