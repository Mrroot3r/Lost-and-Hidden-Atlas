# mcdonough_il_nvsq: Illinois: McDonough and Schuyler Counties
state: Illinois
region: il
date: 2026-12-30
places: 20
file: data_mcdonough_il_nvsq.py

## What this batch is
15 places in McDonough County and 5 in Schuyler, including all 8 National Register listings tools/gaps.py showed as
missing. Sources: Park Service records, the state's copies of the nominations (scans, read with tesseract), the state
survey (HARGIS), county history pages, Wikipedia and local accounts. Every pin was looked at on the state's March 2025
bare-tree aerial (IL_Blk2_West_2025). 13 places have a picture. NOT checked: anything on the ground, parking, most
opening hours and owners' wishes. The jail museum's age is not settled (1857 or 1902, both sources given). The Princess
Theatre rests on one county attractions page. Five entries have the store front or outside only as the survey or a
source described it.

## Leads
"HARGIS" numbers are the state survey's REFNUM. Its points can be a building or a block off.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Tennessee School (HARGIS 304001) | Tennessee, IL (40.41236, -90.83975) | Survey dates it 1873; a building is near the point | Which building it is, from a ground picture |
| House of 1866 (HARGIS 304023) | McDonough County (40.51885, -90.70889) | Stands on the 2025 aerial; survey date | A source that says anything about it |
| Estate of 1876 (HARGIS 304017) | McDonough County (40.37976, -90.47675) | Survey date only | Which building, from a picture |
| Brick school house (HARGIS 304019) | McDonough County (40.46820, -90.50698) | Survey dates it 1900 | Seen standing |
| Hotel of 1871 (HARGIS 303989) | Bushnell, IL (40.55136, -90.50894) | Survey date; the building at the point looks low | A picture that matches the hotel |
| Carriage repository (HARGIS 116719) | Bushnell, IL (40.55337, -90.50769) | In the survey, at 580 East Main Street | The old front confirmed on the building there |
| Opera house block (HARGIS 303990) | Bushnell, IL (40.55206, -90.50869) | The block stands | A date and a picture |
| City hall (HARGIS 303997) | Colchester, IL (40.42616, -90.79219) | In the survey | A date and a ground picture |
| First Christian Church (HARGIS 116778) | Macomb, IL (40.45888, -90.67330) | Stands | A date and a source |
| St. John's Lutheran Church (HARGIS 116576) | Rushville, IL (40.12144, -90.56753) | In the survey | A date and a ground picture |
| Band shell (HARGIS 116582) | Rushville, IL (40.12061, -90.56250) | In the survey, in the courthouse square | A date and a source |
| Post office (HARGIS 116578) | Rushville, IL (40.12174, -90.56215) | In the survey | A date and a source |

Left out as gone (nothing old at the point on the 2025 aerial): HARGIS 304015, 304025, 303982, 303991, 304005, 304013,
304014, 304016; and 304000, where only a modern building stands by the cemetery.

## Tips
- The state aerials are not wired into tools/ortho.py; IL_Blk2_West_2025 covers both counties at 15 cm.
- Commons has Ron Frazier and John pictures of Bushnell that carry no position: photo_find.py look --words "Rialto Bushnell".
- visitforgottonia.com (county tourism) shows a robot check: leave it alone.
- Searches for Rushville pull up Rushville, Indiana (church, Masonic hall, historic district): read the state on each file.
