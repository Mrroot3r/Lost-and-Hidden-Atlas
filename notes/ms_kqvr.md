# ms_kqvr: Mississippi: Coahoma County
state: Mississippi
region: ms
date: 2026-12-27
places: 20
file: data_ms_kqvr.py

## What this batch is
Coahoma County (Clarksdale, Friars Point, Lula, Mattson, Hopson), one session, no helpers. Read: the MDAH inventory
layer (inventoryno LIKE '027-%', 1,066 points) and records, the Clarksdale (nom/dist/204.pdf) and Friars Point
(nom/dist/27.pdf) district forms, the Bobo High School and Myrtle Hall Library forms (nom/prop/5299, 5304), HMdb.
Standing was checked on USDA aerial pictures of June and August 2025 and current Esri imagery. Not checked: anything on
the ground, service times, hours, owners, present use of most downtown buildings, parking. One picture (Minie Ball
House). No ground photo was found of the Phillip Bayou Bridge; no public road reaches it. City Hall, the Alcazar and
several others have brick left as '?' because no picture settled its colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Paramount Theater | Clarksdale, MS | State record 5257: 1918, John Gaisford; the district form describes a one-story building of about 1920 at 258 Yazoo | Which building it is |
| Haven United Methodist Church | Clarksdale, MS | Marker: completed 1923; civil rights meetings | Left for the next batch |
| Yazoo-Mississippi Delta Levee Board building | Clarksdale, MS | State record 5271, about 1912 | Left for the next batch |
| John Clark House | Clarksdale, MS | 1859, moved and remodeled 1916, the oldest in the downtown district (form) | Left for the next batch |
| Power plant and water works | Clarksdale, MS | State record 5289, about 1925 | Left for the next batch |
| Masonic Temple | Clarksdale, MS | State record 5280, 1923 | Left for the next batch |
| Stovall store, gin and log barns | Stovall, MS (34.2934, -90.6420) | State inventory; undated | A source on what stands |
| Prairie Plantation House | Coahoma County | State form 5325: 1848, oldest in the county | Private estate, not seen from a road |
| Fisher-McKee House, Robinson Brothers Mercantile, 213 Second Street | Friars Point, MS | District form | Left for the next batch |

## Tips
- MDAH record pages answered 403 to Python's default name; set the generic reader name from the first request.
- Commons has "Alcazar Hotel, Clarksdale, Miss. (8080249387).jpg", which photo_find.py did not offer (menus from a St.
  Augustine hotel of the same name crowded it out). There is no way to set a file by name.
