# clark_il_sdcm: Illinois: Clark and Cumberland counties
state: Illinois
region: il
date: 2026-12-31
places: 22
file: data_clark_il_sdcm.py

## What this batch is
22 places: 17 in Clark County (Marshall, Martinsville, Westfield) and 5 in Cumberland County (Greenup, Neoga). They come from
the National Register listings the Atlas lacked, the state's historic sites survey (HARGIS, its photos and scanned cards), and
a few local pages. Nine of the Register nominations are the state's scans, read with tesseract. Every pin was looked at on the
Illinois 2025 leaf-off aerial (IL_Blk3_East_2025). NOT checked: anything on the ground, interiors, present use of most
buildings, service times, hours of the Greenup Depot and the Moonshine Store, parking (town places say park on the street).
Several descriptions rest on the survey's 1970s photograph and say so. 13 places have a Commons picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Thornton Ward Estate | U.S. 40, three miles west of Greenup, IL (about 39.226, -88.217) | Register listing 01001308: brick Italianate farmhouse of about 1875 facing the old National Road pavement | No matching house seen at the survey point or the nomination's map reference on the 2025 aerial; may be gone |
| Old Stone Arch Bridge at Clark Center | Clark Center, IL (39.37024, -87.75808) | Register listing 78001117: limestone National Road arch of 1828 to 1837; a Commons picture is titled "bridge site" | Proof that the arch still stands, and whether the woods around it may be entered |
| Casey National Bank and Casey Opera House | South Central Avenue, Casey, IL | Survey photos: a columned bank front and an 1800s opera house block; buildings still stand at the points | A current ground view showing the fronts survive, and a date |
| Kline Memorial Library | 311 East Main Street, Casey, IL | 1930s stone library in the survey; a building stands there | A date and its present use |
| Toledo Evangelical and United Brethren Church | Main and Missouri Streets, Toledo, IL (39.27295, -88.24791) | Survey card: a brick church; a building stands at the point | Whether it is the same building (the tower is not evident from above) |
| Janesville Schoolhouse | Janesville, IL (39.3726, -88.2428) | Survey photo: a two story brick school, empty in the 1970s | Woods hide the spot; needs a ground view |
| Elliott farmhouse | North of Casey, IL (39.34465, -87.98003) | Survey: an 1860 farmhouse and barn; a house stands there | A source that describes it |

## Tips
- form.py says the Illinois state copies did not download; `curl -L` on the address it prints works, then tesseract.
- The Marshall Business Historic District nomination at NPGallery has a text layer and dates each downtown building.
- About half of HARGIS's buildings here are gone (Clarksville stores, rural schools, Neoga depot, Marshall's jail and old school).
- clarkcountyil.org/moonshine and cityofcaseyil.org answer 403 (left alone); clarkcountyil.org/historical-museum reads.
- Commons answered 429 late in the session on a File: page fetch.
