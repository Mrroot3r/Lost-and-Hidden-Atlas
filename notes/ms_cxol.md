# ms_cxol: Mississippi: Jackson County
state: Mississippi
region: ms
date: 2026-12-27
places: 20
file: data_ms_cxol.py

## What this batch is
Twenty places in Jackson County: Ocean Springs, Pascagoula, Moss Point, Gautier and the country near Hurley. Sources were the
Mississippi historic resources inventory (layer and record pages, county code 059), the Mississippi Gulf Coast National
Heritage Area pages, Wikipedia, HMdb and the pages of the places themselves. Katrina took many listed buildings, so every
pin was looked at on a USDA aerial picture of July 2025. A roof from the air does not show a building's condition. NOT
checked: anything on the ground, parking, and hours except where a place's own entry gives them. Several inventory
descriptions date from before or soon after the 2005 storm. No National Register map list exists for Mississippi here;
the Wikipedia county list was used.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| DeGroote House | Hurley, MS, Highway 613 | National Register 1982 | No building visible on the aerial at the state's point |
| Hilda fire tower | By I-10, Jackson County | In the state inventory | No tower visible on the aerial at the inventory point |
| O'Keefe-Clark Boarding House | 2122 Government Street, Ocean Springs | About 1850 | Hidden by trees on the aerial |
| Bertuccini House and Barbershop | 619 Washington Avenue, Ocean Springs | Listed building; a Commons photo exists | Hidden by trees on the aerial |
| Gautier L&N depot | 320 Wind Drift Lane, Gautier | 1898 depot, moved, later a guest house | A source on what is left of the old building and whether it shows from the road |
| W. D. Hughes House | 2425 Pascagoula Street, Pascagoula | 1899 | Not looked into |
| Mathilde and Adele Krebs House | 3604 Magnolia Street, Pascagoula | In the state inventory | Not looked into |
| Moss Point Presbyterian Church | Moss Point, MS | 1879 | Not looked into |
| Caswell Springs, Red Hill and Mount Pleasant churches | Northern Jackson County | In the state inventory | Dates and a look at each |
| Ocean Springs Community Center | 510-512 Washington Avenue, Ocean Springs | Block hall of 1949-50 with Walter Anderson murals | Later than the year line; the owner's call (a near miss) |

## Tips
- tools/start.py for a county shows only places within 15 km of its middle; it missed the Pascagoula fire station. Check
  build/sites.json by coordinates before writing a town's old city hall or fire station.
- Before tools/built.py set on a place already on the map, grep tools/built_*.py for its id: set writes over a fuller record.
