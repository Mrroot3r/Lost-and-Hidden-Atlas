# ms_gdrz: Mississippi: Grenada County (Grenada and its edges)
state: Mississippi
region: ms
date: 2026-12-26
places: 10
file: data_ms_gdrz.py

## What this batch is
Ten places in Grenada County, Mississippi: the downtown historic district of Grenada (a town entry, pinned at the courthouse square), the Illinois Central depot, Grenada Bank, the 1915 post office, All Saints' Episcopal Church on South Main Street, the Lee-Dubard House (1880), the Walthall-Townes House (1856), Evergreen Plantation (about 1855 to 1859, brick, on Hardy Road), Glenwild Plantation Manager's House (1920) and Providence Cemetery east of town. The county had three places already on the map (the Masonic Temple, the Odd Fellows and Confederate Cemetery, and the Confederate fort at Grenada Lake). Sources: all sixteen National Register listings for the county were read, from the Park Service record and the nomination form for each (tools/form.py). The 1988 South Main and Margin Street district forms and the 2014 downtown district form were read for their inventories. Street addresses were geocoded (tools/geo.py, ArcGIS PointAddress), and All Saints' point was checked against OpenStreetMap. Pins were checked on the aerial and on the bare-ground LiDAR sheet (tools/pincheck.py --lidar). Stars: six 3s (the downtown district, the depot, the bank, All Saints', Lee-Dubard and Evergreen) and four 2s (Walthall-Townes, the post office, Glenwild, Providence). No 4s or 5s. Brick from the forms: yes for the depot, bank, post office and Evergreen; no for the frame houses; some for the downtown district; not checked for All Saints' and Providence. Not checked: whether any of these is open to the public, hours, owners' wishes, interiors, whether the post office and the bank are still in use as such, and whether the depot's railroad lets visitors in. Pins: the depot, bank, post office, All Saints', Lee-Dubard and Walthall pins sit on the building in the aerial; Evergreen and Providence are area pins (the house roof shows only under trees, and the cemetery's graves are not visible at that scale). The Confederate Redoubt (Register 15000296, 1862 to 1863, extant earthworks) was researched and dropped: the aerial shows no earthwork at its Register point, and the bare-ground model there was not clear enough to pin it.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Confederate Earthworks (Register 73001008) | West of Grenada off MS 8, near Grenada Reservoir (no coordinate in the record) | Register record and 1973 form: Confederate earthworks of 1862 to 1863, MILITARY, "near Grenada Reservoir" | A coordinate from the form's map or a source that places it; whether it is the same fort as the Grenada Lake fort already on the map |
| Confederate Redoubt (Register 15000296) | West side of Grenada, 33.7766, -89.8196 | 2015 form: extant earthworks, 1862 to 1863, boundary "along the exterior of the extant earthworks" | The form's boundary map (not opened) to place the pin on the banks; the aerial showed woods and a road cut at the point |
| Margin Street Historic District (Register 87002338) | Margin St. and part of Line St., Grenada | 1988 form: 34 contributing buildings, Greek Revival, Late Victorian and Colonial Revival houses; the Gloday-Bondurant and Moore-Whitaker houses named | A town-level pin is enough; the houses are not written up one by one (ordinary houses) |
| South Main Historic District (Register 87002345) | South Main St., Grenada | 1988 form: the best Queen Anne street in town, the Heath House with a tower at 350 South Main | Whether the Heath House stands and who lives in it; a second pin for the district |
| Grenada County Courthouse | Green Street, on the square, 33.78345, -89.80231 | The Downtown District form names it on Green Street as the county's courthouse since the seat moved in 1870 | Its build date and architect; no form for the courthouse itself was found |
| Grenada Army Air Field | 5.2 km north of town (federal names file: 33.83139, -89.79861) | Listed as an old military site, vanished | Its dates and whether anything remains; a source for it was not opened |
| Brick Academy | 0.5 km south-west of the square (33.78067, -89.80564) | Vanished school site, federal names file | Date and what is left |

## Tips
- The Register form's header can be another listing's: the Evergreen Plantation form opens with the words "Grenada County Courthouse" but its text describes Evergreen. Read the body, not the header, and cite the record.
- For street-address buildings, the geocoder's PointAddress matched the aerial better than the Register list point (the depot's list point was about 60 m off).
- tools/gaps.py said "no National Register list for Mississippi" for this county, so the county's sixteen listings came from the Wikipedia list (wiki_raw.py --rows) instead.
