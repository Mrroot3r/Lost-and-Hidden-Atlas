# towns_gndx: Puerto Rico town centres: San Germán, Central Aguirre, Ponce and Old San Juan
state: Puerto Rico
region: pr
date: 2026-12-27
places: 4
file: data_towns_gndx.py

## What this batch is
Towns job, scheduled run. choose.py drew Puerto Rico. The Park Service's map service answered 502 all session, so gaps.py --districts
could list nothing; the districts were found in Wikipedia's six regional Register lists instead. Four town entries. Sources: the
Register record and nomination form for San Germán (94000084, 1993), Central Aguirre (02001208, 2000) and Old San Juan (72001553,
1971); Wikipedia's articles on those, on Porta Coeli, and on the Ponce Historic Zone, its cathedral, firehouse, city hall and
theatre, with the Register list rows for Ponce; a Puerto Rico Day Trips page for Aguirre today. Ponce's zone is not on the
National Register (it is on Puerto Rico's own), so it rests on Wikipedia alone.

Stars: Old San Juan 5, the other three 4. Brick is `?` for all four: sources name brick for some walls, never red.

Where the sources disagree the entry gives both: Porta Coeli (about 1606, or 1609 with a chapel of 1692), Ponce city hall (1846, or
1844 to 1847). Not checked: anything on the ground; whether each named building still stands as the older forms describe it (San
Germán 1993, Aguirre 2000); museum, church and fort hours and charges; Ponce's earthquake repairs; Aguirre's two chimneys and the
visitor centre today. The Aguirre pin was placed by eye at the road junction by the mill gate. San Germán, Aguirre and Ponce pins
and parking were looked at on the aerial only; Aguirre and Ponce have no parking point. Smoke test run on the workspace build
(Central Aguirre): passes, leaf-off and LiDAR tiles load, no page errors.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hacienda Aguirre brick sugar mill | Central Aguirre, Salinas (near the Route 705 fork) | Register form 02001208: brick mill building of about 1850, part of the district | Its own position and present state |
| Vives sugar mill (Ingenio Azucarero Vives) | Guayama | Register 76002249: remains of a windmill and works of about 1828, river rock, granite and some brick (Wikipedia list row) | Form not opened; position and access not checked |
| Resolución Historic District | Punta Arenas, eastern Puerto Rico | Register 92001242, address restricted | Any description |

## Tips
- Puerto Rico has no county lists: Wikipedia splits the Register into western, northern, central, southern and eastern lists
  ("National Register of Historic Places listings in southern Puerto Rico"), plus one for San Juan and one for Ponce;
  `wiki_raw.py --rows` reads them, with coordinates and reference numbers. `form.py` found full nomination text for San Germán
  and Central Aguirre.
