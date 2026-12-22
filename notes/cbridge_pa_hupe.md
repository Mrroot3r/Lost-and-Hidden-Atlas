# cbridge_pa_hupe: Covered bridges, Pennsylvania
state: Pennsylvania
region: paw
date: 2026-12-22
places: 23
file: data_cbridge_pa_hupe.py

## What this batch is
Twenty-three covered bridges in Washington County, Pennsylvania, from Wikipedia's state list (25 rows). Read for them: each bridge's Wikipedia article, its National Register record, the 1979 group nomination for Washington and Greene counties (64000720), the federal National Bridge Inventory row for each of the 17 that still carry a public road (owner, length, headroom, load posting, steel or wood, year rebuilt), and two Historical Marker Database pages. Every pin was looked at on the state's leaf-off aerial of 2021 to 2023: the roof is under the pin at 22, and the McClurg bridge is hidden by evergreens. NOT checked: whether any bridge is shut for repair right now, the posted weight figures themselves (the inventory says only that they are posted), who owns the ground at the Hughes and Ralston Freeman bridges, hours of the two township parks, McGuffey Community Park and Meadowcroft, and siding colors (only McClurg's and Ebenezer's are known). The county tourism, county landmarks, state tourism, PennDOT, coveredbridges.net and newspaper pages could not be opened from here, so the stories of the individual bridges are thin. The inventory's 1887 is repeated for eight bridges and looks like a stand-in; the entries give it as uncertain beside the Register's dates.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Wilson's Mill Covered Bridge | First over Cross Creek southeast of Avella; a copy stands on the Panhandle Trail in McDonald, about 40.36760, -80.23392 | gone, 2002, fire: built 1889, 35 feet, kingpost; moved to Cross Creek County Park in 1978 for the lake, burned by vandals in 2002, taken apart and later given up. A new copy was dedicated in McDonald on July 5, 2011 (marker text, hmdb.org m=297334). Still on the National Register, 79003826 | Nothing: left out because the copy is all new and on another site. Add it if a copy off its site is wanted |
| Martin's Mill Covered Bridge | Tenmile Creek west of Marianna, on the Amwell and West Bethlehem line, 40.01436, -80.12540 | gone, year not found; queenpost, 1888; National Register 79003825. Wikipedia, citing the county landmarks foundation: "no longer exists, though its stone wing walls remain". The 2021-23 aerial shows short walls on the west bank there and no bridge | How and when it went, and whether the walls can be seen from Ten Mile Road; then it could be added as traces |
| Davis, Horn, Overholtzer Bridge | Tenmile Creek between Washington and Greene counties, southeast of Fairfield, 40.00806, -80.06250 | gone, 1994, collapsed; built 1889; National Register 79002354 (Wikipedia's Register list for the county) | Whether abutments can be seen |

## Tips
- The National Bridge Inventory answers from the shell and is the best source for a covered bridge still on a road: ask the NTAD_National_Bridge_Inventory layer (services.arcgis.com/xOi1kZaI0eWDREZv) for the county with VERT_CLR_OVER_MT_053 under 4.6. HISTORY_037 = 1 means on the National Register, STRUCTURE_KIND_043A = 3 or 4 means steel beams and 7 wood, OPEN_CLOSED_POSTED_041 = P means posted for load. It has its own coordinate for each bridge, good to a few yards.
- The Register nomination for Washington and Greene counties is npgallery.nps.gov/NRHP/GetAsset/NRHP/64000720_text. The numbers 64000700 to 64000730 hold most of Pennsylvania's other covered-bridge group nominations (712 Columbia and Montour, 713 Erie, 714 Indiana, 715 Juniata and Snyder, 717 Lancaster, 708 Bradford, Sullivan and Lycoming, 710 Chester).
- Wikipedia's coordinates are a mile or more off for Leatherman and Hughes. The Hughes bridge was found by following the creek on the aerial.
- Leatherman is spelled Letherman in the name of its road on maps.
