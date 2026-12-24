# leads_vyym: Leads: Rancocas, Wasioja, Lake Butler, Columbus, the Willows bridge
state: Florida, Kansas, Minnesota, New Jersey, Pennsylvania
region: fl, ks, mn, njs, pae
date: 2026-12-24
places: 5
file: data_leads_vyym.py

## What this batch is
A scheduled leads run (tools/leadq.py next 16), December 23, 2026. Sixteen leads were handed out and all sixteen were settled or put back: 5 added, 2 on the map already, 4 dropped, 4 nosource, 1 later, 0 not reached.

Added (data_leads_vyym.py):
- Rancocas Historic Village, New Jersey (cat town): from the 1975 Register form, which does describe thirteen buildings one by one (the earlier note thought it was photographs only), Wikipedia and the New Jersey Historic Trust's Lyceum page. The Trust and the form disagree about the lyceum building (built 1877, or the Lyceum founded 1860 and Rancocas Hall built in the 1880s), so the entry is conf='mixed'. Brick left '?': the form says brick but never the colour.
- Wasioja, Minnesota (cat town), with apart= to the seminary ruins already on the map: the 1975 Register form, Wikipedia, the Dodge County Historical Society and MPR News (July 29, 2026: the recruiting station restored and reopened). Opening times of the recruiting station and the school not found; the kiln's ground and access not checked. Pin moved off a house roof to the crossroads.
- Old Union County Courthouse (Lake Butler Woman's Club), Florida: the 2003 Register form. Courthouses.co says it was moved in 1936, the form 1938 (conf='mixed'). apart= to the brick Union County Courthouse. Pin from an address lookup, on the building on the aerial. Whether the club still meets there not checked.
- Cherokee County Courthouse clock tower, Columbus, Kansas (cat curio): KSGenWeb's clock tower page, the HMdb marker inside the tower and Courthouses.co. Sources say 1888 or 1889 for the old courthouse (conf='mixed'). Brick not checked.
- The Willows Covered Bridge, East Lampeter Township, Pennsylvania: its HMdb marker and the Amish Farm and House's own pages (ticketed farm visit, hours by season). The bridge could not be picked out on the aerial, so the pin marks the farm (prec area). Whether the bridge can be seen without the farm ticket not checked.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Little River State Forest lake and spillway (closed) | 580 H. Kyle Road, Escambia County, AL (31.25711, -87.48647) | CCC lake, dam and ironstone spillway of 1934 (Forestry Commission page) | Closed to the public on December 23, 2026: add when the Forestry Commission says it has opened |

## Tips
- Outcomes, with where I hesitated:
  - Wright's Front and Back Range Lights, Victoria PE: onmap (both lights are in data_pe_qzwn.py; recorded against the front light).
  - Old Parmer County Jail, Farwell TX: onmap parmer-county-courthouse-farwell, whose look text already names the brick jail of 1916 raised in 1929. Hesitated: it is a separate building, but a separate entry would repeat the courthouse's sentence, and its Register form answered 504 today.
  - Devil's Foot Rock, North Kingstown RI: dropped. A Native place, and no page of whoever manages it invites visitors; a web search found only roadside write-ups.
  - Irish Bend Covered Bridge, Corvallis OR: dropped, as its row says it was left out on purpose (1954).
  - Carved stone settee, Brandywine DE: dropped, on private land by its own row.
  - Little River State Forest lake and spillway, AL: dropped for now. The Forestry Commission's page (forestry.alabama.gov/Pages/Management/LittleRiverSF.aspx) still says the recreation area is closed until repairs are made, and NorthEscambia.com (April 2026) says the official opening is still to come. Hesitated: dropped closes the lead for good; it deserves a new lead the day the Commission says it has opened. The leads queue has no way to park a lead until a date.
  - Mohican Point, Bolton Landing NY: nosource. The state's copy of the Register form (parks.ny.gov/documents/shpo/national-register/MohicanPointBoltonLandingWarrenCo.pdf, the address a web search gives) answers 404; the only page read was lakegeorge.com's (Bixby summer house by Wilson Eyre, 1901-1902, on the site of the Mohican House). A private family house with no source saying it can be seen from a public way. When the form turns up at the state's new address it may be worth another look.
  - Moulton Church of Christ, AL: nosource. Its marker says the congregation has been on the corner since 1925; nothing read dates the building standing now.
  - Catawba Springs Baptist Church, AL: later. trackingyourroots.com answered a robot check; the 2018 news pieces read say nothing of the building.
  - Furnace Hill, Sheffield AL: nosource. The marker and the Muscle Shoals Heritage Area history say the furnaces were dismantled; nothing says what the banks in the woods are or who owns them.
  - Traverse County fairgrounds exhibit hall, Wheaton MN: nosource. The county's fair page says nothing of the buildings; no date or description found beyond the Dale Travis list.
- Pages that failed: parks.ny.gov's Mohican Point form (404), npgallery's Parmer County courthouse form (504), forestry.alabama.gov's LittleRiver.aspx (error page; LittleRiverSF.aspx read), trackingyourroots.com (robot check), legacy.mn.gov (403), ksgenweb.org/cherokee/... (404; the KSCherokee address read), a cloudfront copy of a Moulton church page (no connection).
- tools/photo_find.py look on five places took about ten minutes; run it in the background from the start.
