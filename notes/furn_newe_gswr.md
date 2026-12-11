# furn_newe_gswr: Iron furnaces, New England
state: Connecticut, Massachusetts, Rhode Island, Vermont
region: bos, ct, nshore, riprov, south, vtc
date: 2026-12-11
places: 11
file: data_furn_newe_gswr.py

## What this batch is
Eleven iron places in four New England states, for the iron furnaces pass. Massachusetts: Saugus Iron Works (the rebuilt 1646 works) and its 17th-century Iron Works House; the John Winthrop Jr. furnace site in Quincy (1644, the first blast furnace in English America); Furnace Village in Easton (1751 furnace, Revolutionary cannon proved across Old Pond); and the Norton Furnace ghost town in a land-trust refuge. Connecticut: the 1864 Lime Rock furnace stack, the Barnum and Richardson company village round it, the iron company's Trinity Church, and the Holley-Williams House in Lakeville (1768, built for the Salisbury Furnace ironmaster). Vermont: the Forest Dale furnace stack in Brandon. Rhode Island: the Hope Furnace cannon at the Hope Library. Sources read: the National Park Service's Saugus hours and basic-information pages (web fetch tool; nps.gov refuses the shell), National Register records and forms for Forestdale (74000254), Lime Rock (84001064) and Furnace Village (83003938), Wikipedia, HMdb marker pages (web fetch tool), the Salisbury Association, Clio, CTMQ, Housatonic Heritage, the Ames Free Library chronology, Rhode Tour, the American Legion memorial register, the Land Preservation Society of Norton, Trinity Lime Rock's own pages, the Vermont Historical Society and the 2023 Vermont State Historic Sites brochure. Not checked: Forest Dale's visiting hours (the state historic sites site refused both the shell and the web fetch tool); who owns the Lime Rock stack and its exact spot (not picked out on the leaf-off aerial or LiDAR); which Saugus building is the Iron Works House; what stands on the old Belcher Malleable Iron ground in Easton (closed 2007); whether the Hope cannon is indoors or out; where the Norton Furnace remnants lie on the refuge's trails. No place in New Hampshire or Maine was added: the only furnaces found there (Franconia, Katahdin Iron Works) are already on the map.
## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Tyson Furnace | Plymouth, VT | VTDigger (2018): Isaac Tyson Jr. built two blast furnaces in 1837; up to 175 workers; last blast 1872; "the site has been reclaimed by nature" | Any source that something is left to see, and whose land it is |
| East Middlebury Iron Works | East Middlebury, VT (Route 125 near Middlebury Gorge) | HMdb marker (2022): bloomery forge built 1831, three forges, last iron works in Vermont when it closed in 1890 | What remains on the ground; the marker alone was read |
| Stoughtonham Furnace Site | Sharon, MA | National Register 84002881, 1762–1780, Revolutionary-era foundry | Address restricted; no form text; no public page found |
| Furnace Hill Brook Historic and Archeological District (Cranston foundry ruins) | Cranston, RI | National Register 80000097, iron works of 1800–1836; Commons category "Cranston Foundry Ruins" | Address restricted; form not digitized; no page saying the public may visit |
| Rowley Village Forge Site | Boxford, MA | National Register 01000201, Henry Leonard's forge of 1668–1681 | Address restricted; form not digitized |
| New Roxbury Ironworks Site | Woodstock, CT | National Register 96000130 | Address restricted; not read |
| Furnace Carolina Site | Cumberland, RI | National Register 93000341 | No coordinates; not read |
| Lakeville (Salisbury) furnace site, 1762 | Outlet of Lake Wononscopomuc, Lakeville, CT | Housatonic Heritage: Ethan Allen and Samuel Forbes's furnace, later cast cannon | Whether anything is left beside the Holley-Williams House |
| Amesville iron works | Salisbury, CT, across the Housatonic from Falls Village | Already a lead (Lakeville Journal) | Still no source for what remains |
## Tips
- nps.gov, historicsites.vermont.gov, trinitylimerock.org and livingplaces.com are refused by this session's shell (proxy 403); the web fetch tool read the nps.gov and Trinity pages. historicsites.vermont.gov failed in the web fetch tool too (client error); the 2023 Vermont historic sites brochure on vermontvacation.com read, but gives no hours.
- HMdb marker pages read cleanly with the web fetch tool and give the position; `page.py` was not tried on them.
- Forest Dale's dates disagree across sources (1810 start; stack 1823 by the marker, 1824 by the state brochure; closed 1855 by the Register form, briefly reopened 1865 by the marker): both are kept.
- Trinity Church, Lime Rock: the Register form names Richard Upjohn as architect, the parish history Henry Martyn Congdon; no arch= was written until someone settles it.
- `pincheck.py --ids` takes the ids as separate words, not a comma list.
