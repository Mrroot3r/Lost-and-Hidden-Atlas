# cedar_ia_tdkb: Iowa: Cedar County
state: Iowa
region: ia
date: 2026-12-31
places: 19
file: data_cedar_ia_tdkb.py

## What this batch is
Cedar County (Tipton, West Branch, Lowden, Durant, Downey, Stanwood, Massillon): 19 places from the National Register
nominations the Atlas lacked (tools/form.py), Iowa's historic building survey (INV_ID 16-), SAH Archipedia and Wikimedia
pictures (18 of 19 have one). Every pin was checked against August or September 2025 USDA aerials or a dated Esri picture.
Not checked: anything on the ground, insides, parking except at the Hoover site, service times at the churches, and opening
hours for the old jail museum and the West Branch Heritage Museum (their pages did not load or gave none).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fred Hartwig "Dodecagon" barn | near Lowden, IA (41.80669, -90.98167) | Survey record 16-00013 | No twelve-sided roof at that point on the 2025 aerial: gone or the point is off |
| Benjamin Fraseur log cabin (1842) | Massillon Park, Massillon, IA | SAH Archipedia: restored 1976, in front of the Diamond church | Could not tell which small building it is from the air |
| Hickory Grove Friends Meeting House (1867) | Scattergood campus, West Branch (41.66361, -91.30903) | Survey record 16-00005; a building stands there | A second source and a picture |
| Lowden City Hall ("1902 CITY HALL" stone) | Main Street, Lowden, IA | Commons photograph of 2009 | Which building it is |
| Commercial block of 1878 | southwest corner Main and McKinley, Lowden | SAH Archipedia: single story, three stores | Whether it still stands; no picture |
| Mershon and Rhodes Building (c. 1879) | north side of Main, downtown Mechanicsville | SAH Archipedia: metal front with pilasters | Address and picture |
| Alexander Buchanan farmhouse (1883) | south of Mechanicsville (41.75662, -91.22315) | SAH Archipedia and survey: large brick house | A picture to confirm the house |
| Thomas McKee house (1850, brick) | U.S. 30 west of Mechanicsville (41.91772, -91.31623) | Survey | A source beyond the survey |
| Former service station (c. 1925) and bank (c. 1917) | Durant, 5th and 10th Streets | SAH Archipedia | Look and picture |
| Cedar Bluff General Store (1853) | Cedar Bluff (41.78716, -91.30895) | Survey record 16-00042 | Whether it stands, a second source |

## Tips
- Cedar: Commons has a picture for nearly every Register listing; photo_find.py find "<name>" turns them up fast when signed in.
- Esri over Tipton is April 2015; USDA NAIP of August and September 2025 (planetarycomputer) settles what stands.
- Register points were far off for the Gruwell store (400 m), Phillips 66 station (200 m, on a golf course) and Reichert house (150 m); Iowa address points (tools/geo.py) landed on them.
- The Mill Creek Bridge (98000743) was moved in 2020.
