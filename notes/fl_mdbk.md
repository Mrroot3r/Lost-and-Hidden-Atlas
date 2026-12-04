# fl_mdbk: Miami-Dade County, Florida: thirteen places
state: Florida
region: fl
date: 2026-12-04
places: 13
file: data_fl_mdbk.py

## What this batch is
Thirteen places in Miami-Dade County, taking Florida from 117 places to 130: downtown Miami (the 1928 courthouse tower, Gesu Church, the Olympia atmospheric theater), Coral Gables (City Hall, the first church, the Douglas Entrance), Coconut Grove (Plymouth Congregational Church, the Ransom School Pagoda), the Redland farm country (the Silver Palm school and Anderson's store), Florida City (the Pioneer Museum and rebuilt Homestead depot), Miami Springs (the Curtiss Mansion) and the Deering Estate at Cutler. Facts come from the Park Service records and nomination forms (form.py), Wikipedia (wiki_raw.py) and the operators' pages read with page.py (Deering Estate, Curtiss Mansion, Plymouth Church). Nothing was checked on the ground. Hours were not found for the Deering Estate, the Curtiss Mansion, Plymouth Church or the Pioneer Museum (`hours='?'`); Gesu Church's and the Coral Gables Congregational Church's sites answer 403, so their service times are not given. The Ransom Pagoda's pin marks the school campus only (the Register point lies in Biscayne Bay); which building is the Pagoda was not checked. Silver Palm and Anderson's store pins are the address points and sit close together on SW 232nd Street. Coral Castle was already on the map (`coral-castle`), so it was dropped from this batch.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Other Miami-Dade Register listings | Miami, Coral Gables, Opa-locka, Miami Springs (gaps.py lists 160 more) | Coral Gables Police and Fire Station, the Opa-locka Bank and Opa-locka's Moorish Revival houses, Trinity Cathedral, Miami Women's Club, Halissee Hall, the Curtiss House I and II and the Osceola Apartment Hotel in Miami Springs | Only the Park Service's photo form is online for many (no text), so each needs a Wikipedia article or another page before it can be written up |
| Fulford by the Sea Entrance | North Miami Beach (25.9345, -80.1544) | Park Service form of 55,000 characters, architect Harry J. Beshgetoorian, 1925 | Not read in this session; no Wikipedia article |

## Tips
- Gaps.py gives the Register coordinates, which were 1 km out for Plymouth Church and put the Ransom Pagoda in Biscayne Bay; take the Esri address point (geo.py) first.
- A preview sheet from photo_find.py shows a Commons file's distance from the pin; here the distance was from a wrong Register point, so do not use it to place a pin.
- floridapioneermuseum.org is a spam site (casino text); the real museum's address was not found. start.py's radius skips places beyond 15 km, so check `grep "'<name>'" tools/data_*.py` before writing a famous place (Coral Castle).
