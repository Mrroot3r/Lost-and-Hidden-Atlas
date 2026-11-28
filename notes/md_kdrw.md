# md_kdrw: Dorchester County, Maryland: Cambridge, Taylors Island and the Eastern Shore
state: Maryland
region: md
date: 2026-11-28
places: 18
file: data_md_kdrw.py

## What this batch is
Eighteen places in Dorchester County, Maryland, mostly in and around Cambridge, with one each at Hurlock, East New Market, Vienna, Eldorado, Taylors Island and the Bay. Facts come from the Park Service's National Register records (tools/form.py) and Wikipedia articles read as raw text; nearly every Register form for the county is a photo-caption sheet only, and the Maryland Historical Trust copies were not tried. Hours come from the pages of Christ Church and the Dorchester County Historical Society (the society's Monday to Saturday hours are from a search result and conflict with older listings). Nothing was checked on the ground; interiors, parking and owners of the private houses are mostly "not checked". Brick is "?" where no source gave its colour. Pins were checked on the aerial; Stanley Institute, Handsell and Christ Church were moved from the Register point onto the building. The Hooper Island Light pin is in open water: the aerial would not download, so it rests on the Register and Wikipedia point.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hughes A.M.E. Chapel | Bucktown, MD (Register 38.44806, -76.07528; Wikipedia 38.33933, -76.07144) | Frame chapel of 1894-1900, now the Nause-Waiwash longhouse; Wikipedia article | Neither point shows a building on the aerial (field edge and marsh); the real position is not found |
| Grace Episcopal Church Complex | Taylors Island, MD (38.47103, -76.30863) | Register 79001127 | No Wikipedia article under that title was found; form is photo captions only |
| Other Dorchester Register listings (Cambridge Historic District, Pine Street district, Patricia log canoe, Hooper Island and others) | Dorchester County | Listed in tools/gaps.py | Districts and a boat were left out; Queen Anne's County (39 left) and Washington County (94 left) are still empty |

## Tips
- Maryland Register forms on npgallery are mostly photo captions; form.py has no road to the Maryland Historical Trust copies yet.
- Register points in Dorchester County can be 300 m or more off (Handsell, Stanley Institute, Hughes Chapel): look before trusting them.
- Open water has no aerial in the pin check (red tile on retry); do not spend time retrying for offshore lights.
