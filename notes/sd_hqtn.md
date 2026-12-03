# sd_hqtn: South Dakota: courthouses, a campanile, a mansion and prairie churches across five counties
state: South Dakota
region: sd
date: 2026-12-03
places: 12
file: data_sd_hqtn.py

## What this batch is
Twelve standing places across South Dakota, claimed as the thinnest state (115 places before, 127 after): county courthouses at Clear Lake, Belle Fourche, Faulkton and Gettysburg, the Gary Odd Fellows hall, the Wide Awake Grocery at Belle Fourche, the Pickler Mansion at Faulkton, the Hoven "Cathedral of the Prairie", the Brookings depot, the Coughlin Campanile, the Micheel arched-roof barn and the Holy Fellowship mission church. Sources: National Register records and forms read with tools/form.py, Wikipedia, the Faulkton city tourism page for the Pickler Mansion's hours, and search results for the Hoven parish. Pins were looked at on the aerial; two (Hoven, Gettysburg) were moved about 40 m onto the building, and the Holy Fellowship church shows only trees at its Wikipedia point, so it is `prec='area'`. Not checked: interiors, courthouse office hours, current owners and use of the Brookings depot and Gary and Belle Fourche shops, Hoven Mass times (directories disagree), the Micheel barn's visibility from a road, and the brick colour of most brick buildings (left '?'). Several Register forms (Rising Hail Colony, Holy Fellowship, Church of Christ in LaRoche Township, Farmers State Bank of Platte) are photographs only with no readable text. The Gary Odd Fellows building is 1898 on the nomination and 1889 in Wikipedia's text; both are given.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rising Hail Colony | Greenwood, SD (43.0036, -98.4828) | Register 75001713, a 1938 cooperative community | The form is photographs only; no readable source |
| Church of Christ in LaRoche Township | Academy, SD (43.4556, -99.0824) | Register 82003920, 1883 to 1900 | Form is photographs only |
| Farmers State Bank of Platte | Platte, SD (43.3868, -98.8450) | Register 83003004, 1909 | Form is photographs only |
| G. L. Stocker Blacksmith Shop | Gettysburg, SD (45.0111, -99.9574) | Register 96000744, vernacular false-front, moved in 1920 | Its description and history text were not readable in the cached form |
| Tri State Bakery | Belle Fourche, SD (44.6717, -103.8494) | Register 93000781, 1927 brick commercial building | Not read beyond the summary |

## Tips
- Several 1970s to 1980s South Dakota Register forms are only photograph pages; `form.py` says "read" for them, so check the text for a description before planning on one.
- `ex`-style extraction (find "DESCRIBE THE PRESENT" and "STATEMENT OF SIGNIFICANCE" in research/forms/<ref>.txt) read the old forms quickly.
- Jerrye and Roy Klotz's 2013 Commons photographs name most South Dakota courthouses exactly; `photo_find.py` offers them first.
