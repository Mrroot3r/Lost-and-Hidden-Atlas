# pe_vkrm: Prince Edward Island, second pass
state: Prince Edward Island
region: pe
date: 2026-12-01
places: 17
file: data_pe_vkrm.py

## What this batch is
Seventeen places in Prince Edward Island, spread over all three counties: Tryon (Harris's first church), Kinkora, Foxley River, Alma, Kildare Capes, Springbrook, Tignish, Northport, New London, Hunter River, Emerald, Bonshaw, Abrams Village and four in Charlottetown (Water Works, Old Protestant Burying Ground, Brighton Beach range light, Ravenwood House). Each came from the Canadian Register of Historic Places statement, opened with tools/page.py (ids from the {{HPC row}} templates in Wikipedia's lists of historic places by county), and only what that statement says is in the entry. Pins were put right with OpenStreetMap and the aerial (the Register's points were off for Tryon by 3 km, and for several churches and the Water Works, Emerald station and Ravenwood House by 40 to 100 m). Pictures were found with photo_find.py (11 chosen, 6 none). Dates (begun/finished) recorded for five places.

Not checked: hours, owners and opening for almost all of them (no managing body's page was read; tourismpei.com attraction pages guessed by name were 404); interior of every building; brick colour of the Tignish post office, the Water Works and Bonshaw Hall (Register gives no colour: brick='?'); which of the buildings at the Abrams Village wharf is the 1938 plant; the Kildare Capes pin is on the one building in the clearing on the cape and could not be confirmed as the church; the Emerald station pin is on the long building beside the old track bed. No parking points (th=) were looked up. The Tryon church is listed twice in the Register (Tryon United Church NHS and South Shore United Church); they are one building.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Strathgartney Homestead (NHS, Register 7764) | Bonshaw, PE (Register gives only 46.2, -63.35, which is in woods) | Robert Bruce Stewart's 1860s estate: house, carriage house and seven outbuildings on 32 acres | Where the house stands; owner and opening |
| Northport Sea Rescue Station (Register 15371) | Northport pier complex, PE | 1907 lifesaving station, moved here in 1967, interpretive centre since 2003 | Which small building it is on the aerial; hours |
| Wright's Front and Back Range Lights, Victoria | Victoria, PE (46.2045, -63.4963; 46.2077, -63.5042) | Register 20482 and 20480: front light of 1903 replaced one of 1894, kept by the Wrights 1894 to 1959 | Pins on the aerial; access |
| Hunter River heritage cluster | Hunter River, PE | Register has the Forge (10388), the wood drying kiln (10363), the former St. Mary's of the People church (10501) and the Presbyterian church (10340) beside the Grist Mill | Statements read and pins |
| Tignish Convent of Notre-Dame-des-Anges | Tignish, PE (Register 1904) | On the Register list | Statement and pin |
| Bedeque and Lower Bedeque houses, Maplethorpe, Wright House | Bedeque, PE | Register 20974, 5366, 19742 | Statements read |

## Tips
- The Register's coordinates for rural PEI churches and for the Water Works, Ravenwood House and Emerald station were 40 to 100 m off, and Wikipedia's list put the Tryon church in Crapaud 3 km from where it is. OpenStreetMap's amenities and buildings layers (tools/osmnear.py with -g 'worship|church|lighthouse') found most churches in one call; nom.py found almost none by name.
- tourismpei.com attraction slugs guessed from the name returned 404 for three places; use a search result's address.
- app_smoke.js tests the Android copy and cannot start here; tools/smoke.js against dist/web does run (serve dist with python3 -m http.server).
