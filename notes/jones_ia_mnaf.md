# jones_ia_mnaf: Iowa: Jones County
state: Iowa
region: ia
date: 2026-12-31
places: 18
file: data_jones_ia_mnaf.py

## What this batch is
National Register listings in Jones County that the Atlas did not have, read in the Park Service's copies of the
nominations (tools/form.py), with a few web pages for present use. Pins from the state historic inventory, street
addresses and dated aerial pictures; several Register and inventory points were off by 50 to 650 m. All 18 have a
Commons picture. Not checked on the ground: what the inside of anything is like, hours (Antioch School and the old
St. Luke's church have hours='?'), owners of private houses and bridges, and parking.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| State Quarry, Iowa Men's Reformatory | Anamosa (42.1232, -91.3204) | Register 92001666: 1904-05 stone dining hall and tool building, 1912 truss bridge, inside prison fence | A way to see it from public ground |
| Scotch Grove village | Scotch Grove (42.1724, -91.1072) | Register 13001137: 39 properties of 1872-1963; the 1872 depot was gone by the July 2019 USDA picture | A building worth the pin and a source on it |
| Columbia Hall and quarry remains | Stone City | Hall torn down 1938; other Green estate quarry buildings in the state inventory (53-00092 to 53-00099, 53-00544) | Which walls still stand |
| Wapsipinicon Golf Club House | Anamosa (42.0983, -91.2910) | State inventory: log clubhouse of 1924; Commons has a picture | A history of it and a pin seen from above |

## Tips
- Iowa inventory and Register points in Jones County were often wrong (St. Joseph's by 650 m): the survey's street address through tools/geo.py, or a USDA picture, fixed them.
- Two Register bridges here are gone (Corbett's/Eby's Mill 2010, Moore's Ford): read the bridge's Wikipedia article before pinning one.
- Where Esri's picture is from 2011, the USDA picture of 2025 (planetarycomputer, naip) caught a depot that no longer exists.
- tools/form.py warns of "removal from the Register" on Iowa forms from a blank checkbox; grep before believing it.
