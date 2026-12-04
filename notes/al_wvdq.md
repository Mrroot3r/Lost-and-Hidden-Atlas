# al_wvdq: Alabama: a second scatter (Marshall, Walker, Hale, Perry, Colbert and Madison counties)
state: Alabama
region: al
date: 2026-12-04
places: 11
file: data_al_wvdq.py

## What this batch is
Eleven National Register listings in six Alabama counties (Marshall, Walker, Hale, Perry, Colbert, Madison) that the Atlas did not have: two mills (one a ruin), a depot, three churches or church buildings, four houses and a commercial block. Sources: the Park Service record and nomination form of each listing (tools/form.py) and Wikipedia (tools/wiki_raw.py). Pins were looked at on the Esri aerial (not LiDAR; none is in woods). Not checked: owners, parking, hours and service times (no page of any owner or manager was read, so every house is marked view-only and no hours are given), interiors, and whether Boshell's Mill still has anything beyond its dam and piers. The Stephenson House pin is marked area-level because the aerial shows only trees at the Register point. One picture was chosen (Albertville Depot); the others use their Wikipedia article's picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Millwood (river hotel and plantation house) | Greensboro, Hale County (about 32.659, -87.750) | Register no. 89000314: a house of 1830 on the east bank of the Black Warrior River, also a river hotel in the later 1800s (Wikipedia) | Both the Wikipedia and the Register points fall in the river on the aerial; the house itself was not found. Needs the form (not opened) or a map to place the house |
| Hale County houses: McGehee-Stringfellow, Hatch, Borden Oaks and others | Greensboro and Prairieville area | Register nos. 80000686 (Flemish bond brick, 1824 and 1831), 91001483, 94000685 and others; 17 Hale County listings are still not on the Atlas | Forms read only in part; owners and any public access not known |
| Boshell's Mill neighbours | Walker County | Gilchrist House (72000188, 1812 farmhouse) burned in the 1990s; Bankhead House (73000375) and William B. Bankhead House (100007850) in Jasper | Gilchrist is gone with nothing to see; the Bankhead houses were not read |
| Guntersville Hydroelectric Project, Guntersville City School, Downtown Guntersville district | Guntersville, Marshall County | Register nos. 16000432, 03001135 (architect Gus Alred, 1926), 12001022 | Not read beyond the Park Service record |

## Tips
- tools/choose.py --thinnest took Alabama (115 places before, 126 after) but the state still has 1,060 Register listings that are not on the Atlas; Jefferson, Mobile, Madison, Baldwin and Calhoun counties each have 50 or more.
- Several Register points in Alabama land on a neighbour (Julia Street church, Waldwic) or in water (Millwood): always look at the aerial before keeping one.
- A Wikipedia article that names the colour of the brick (Kenworthy Hall) settles `brick`; the Register form often says only "brick".
