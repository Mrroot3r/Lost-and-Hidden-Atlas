# clayton_ia_dcne: Iowa: Clayton County
state: Iowa
region: ia
date: 2026-12-31
places: 24
file: data_clayton_ia_dcne.py

## What this batch is
24 National Register places in Clayton County (Elkader, Garnavillo, Ceres, Clayton, Guttenberg, McGregor, St. Olaf,
Strawberry Point, Mederville). Facts from each nomination (tools/form.py), Wikipedia and the managing body's page where one
exists. 22 carry a Commons picture (not St. Joseph's or the Rialto Price House). Standing checked on Esri (2023 to 2025) and
USDA (September 2025) aerials. NOT checked: anything on the ground, parking, present owners and uses of most houses and
commercial buildings, Mass times, whether the Mederville Bridge is open to walk, whether the Franklin Hotel has reopened.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Elkader Downtown Historic District | Elkader, IA | Register 12000095, form read by text layer | not written up |
| Moser Stone House, Stone Barn, Weber, Wehmer, Eckert, Fuerste, Kolker, Matt-Bahls, Nieland, McClaine and Parker houses | Guttenberg, IA | Register 1984, one-page survey forms | plain; not written up, several lie inside the Front Street district |
| Lakeside Ballroom | Guttenberg, IA | Register 01001539, built 1927, standing on the 2025 aerial | plain metal-clad; not written up |
| Farmers' State Bank | Volga, IA (42.80297, -91.54123) | Register 100002983, standing on the September 2025 aerial | not written up |
| Guttenberg Corn Canning Co.; Guttenberg National Fish Hatchery | Guttenberg, IA | Register 84001226, 91001833 | canning building not picked out on the aerial; hatchery not written up |
| German Methodist Episcopal Church | near McGregor, IA | Register 100011791 | no readable form |
| Dry Run Bridge; Garnavillo, Monona and Read Township culverts; Garnavillo Township Bridge | Clayton County | Register 1998, forms read | Dry Run not visible on the aerial; small culverts not written up |

## Tips
- Elkader and Guttenberg: Commons has a Register picture for nearly every listing; photo_find.py is fast here.
- Register and survey points can be 30 to 100 m off; tools/geo.py address points hit the buildings.
- The USDA aerial (planetarycomputer naip, September 2025) settles what Esri's 2018 to 2020 pictures cannot.
- The federal bridge inventory shows which listed Clayton bridges were replaced (Mallory Township, Osterdock).
