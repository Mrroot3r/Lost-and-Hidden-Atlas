# grant_wv_sgpf: West Virginia: Grant and Pendleton Counties
state: West Virginia
region: wv
date: 2026-12-29
places: 20
file: data_grant_wv_sgpf.py

## What this batch is
Grant County (12) and Pendleton County (8). Few Register listings were missing (4 in Grant, none in Pendleton), so most
places come from the state historic property survey: the forms for both counties were downloaded and read (2,034 of 2,037).
Also the four Register nominations, Wikipedia, the American Battlefield Trust and Historical Marker Database pages for Fort
Mulligan, and Wikimedia Commons. Every pin was checked on an aerial picture (the state's leaf-off mosaic).
Not checked: nothing was seen on the ground; owners, road visibility and parking were not checked (except Fort Mulligan's
lot); several places rest on one survey form from 2011 or 2012; 15 places have no free photograph.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Solomon's Chapel | Judy Gap, WV | Survey form PD-0277: about 1890; Commons has a photograph | Entry not written; recent aerial check |
| Old Upper Tract Methodist brick church | Upper Tract, WV (38.78764, -79.28188) | Brick church near the Presbyterian church | Date and source read through |
| Dorcas Post Office | Dorcas, WV (38.93906, -79.10621) | Survey form GT-0519: about 1880; standing on 2025 aerial | Entry not written |
| Streby schoolhouse | Grant County, WV (39.08044, -79.24014) | Survey form GT-0660: 1863 | Entry not written |
| Old store and school | Bayard, WV (39.27208, -79.36469) | Survey form GT-0210: about 1875 | Entry not written |
| Old hotel on US 50 | Gormania, WV | Survey form GT-0133; a 2016 Commons photograph shows a tall weathered wooden block | Whether it still stands; date |
| Galen's Country Store | Maysville, WV | Survey form GT-0280 | Entry not written |
| Scherr school and church | Scherr, WV | Survey forms GT-0014 and GT-0013 | Entry not written |
| Schaeffer Store | Mount Storm, WV | Survey form GT-0757 | Entry not written |
| Old post office | Circleville, WV | Survey form PD-0359 | Entry not written |
| Sweedlin Valley School | Pendleton County, WV | Survey form PD-0994: 1909; on a 2014-2018 aerial | Newer aerial check |
| Grant County poorhouse cabins | Grant County, WV | Survey form GT-0001 | Location and whether standing |
| George Judy Farm | Pendleton County, WV | Historic American Buildings Survey record | Location not checked |

## Tips
- Register and Commons points can be wrong here: Gormania church by about 220 m, Rohrbaugh Cabin by about 120 m.
- Pendleton's 2025 community forms (PD-0526_Rev01, PD-0527_Rev01) have colour photographs and history.
- tools/builtrule.py does not exclude earthworks from "Seems impossible" (walls of earth have no mortar), so Fort Mulligan
  was given its finish date only.
