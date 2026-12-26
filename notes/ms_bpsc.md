# ms_bpsc: Winston County, Mississippi
state: Mississippi
region: ms
date: 2026-12-26
places: 13
file: data_ms_bpsc.py

## What this batch is
Thirteen places in Louisville and at Betheden (three rated 3, ten rated 2). The Atlas had three in the county before:
the Old Masonic Hall, the McCool lookout tower and Sardis church (from an earlier themed batch), which also gets a
picture here. Sources: the state inventory (inventoryno LIKE '159-%', 345 records, few dates or photos outside
Louisville and Betheden), the Downtown Louisville, Legion State Park and Foster-Fair Register forms, HMdb markers,
and 2025 USDA aerials. Not checked: anything on the ground, owners, parking, services and hours, interiors. Brick
colour is unknown at several Louisville buildings.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Nanih Waiya mound | Southeast Winston County, MS | Sacred to the Choctaw; owned by the Mississippi Band of Choctaw Indians since 2008 (Wikipedia). Their Nanih Waiya Day page is drawn by script and was not read. | Whether the Tribe invites visitors, on its own page |
| Betheden Lutheran Church and Cemetery | Betheden, MS (33.21848, -88.94403) | White frame church and large cemetery, standing on the 2025 aerial; inventory photos of 2009 | Date of the building |
| Pugh's Mill Methodist Church | Winston County, MS (33.27989, -88.90439) | Inventory: 1890. Standing on the 2025 aerial | A photograph; anything about it |
| Lobutcha School | Rural Hill community, MS (33.05878, -89.28312) | Inventory: 1925. Long building standing on the 2025 aerial | A photograph; present use |
| Benjamin Franklin Smyth House | 206 Smyth Road, Louisville, MS | Log house of 1840 enlarged about 1845; Register 1994 | Could not be seen on the aerial; private, set far back |
| Winston and Tombigbee lookout towers | Winston County, MS (33.16899, -89.08815; 33.26846, -89.08979) | Inventory: about 1935 | No tower could be made out on the 2025 aerial |
| Gum Branch School | Gum Springs, MS (33.23458, -89.05375) | About 1925, partly collapsed in 2009 | Looks cleared on the 2025 aerial: likely gone |
| Betheden Store | Bluff Lake Road, Betheden, MS (33.21988, -88.94074) | About 1930, photographed standing in 2009 | Gone: bare slab on aerials of 2020 to 2023 |
| Vernon's Mill | Southeast Winston County, MS (32.98986, -88.84367) | Recorded by HABS in 1936 (MS-100) | The point is now beside open water: likely gone |
| O. V. Scott Barn | Shiloh Road, Winston County, MS | Inventory name only | No building seen at the point |
| Winston Agricultural High School and Noxapater City Hall | Noxapater, MS | Inventory names only | Dates and pictures |
| Hamill Spring reservoir | North of Louisville, MS | Water source and holding reservoir, early 1800s to 1930s (marker) | What is left to see |

## Tips
- MDAH record pages load photos by script: read the thumbs[i][0] paths in the page, then
  img_src.aspx?path=<path>&imgType=FactSheetThumb&adjHeight=600.
- Aerials older than 2025 matter: the inventory's photos are from 2009 and one building has gone since.
- check.py found Sardis church already on the map; tools/start.py had not shown it (it looks only 15 km).
