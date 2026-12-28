# ar_glmd: Arkansas: Scott County (Waldron, Bates, Parks and the Ouachita forest)
state: Arkansas
region: ar
date: 2026-12-28
places: 12
file: data_ar_glmd.py

## What this batch is
Twelve places in Scott County: downtown Waldron, the Scott Theatre, the two stone school buildings, the C. E. Forrester
House, Bates School, the Mount Pleasant and Birdsview churches, the Waldron Methodist Church, Parks School, the Poteau
Work Center, a CCC powder magazine near Blue Ball and the Forester town site. Sources: Park Service records and forms
(the scanned ones read with tesseract), Wikipedia, the Scott County ARGenWeb pages, a 2026 UCA article, Arkansas
Valley Electric's page on Forester, the state survey layer for positions, Commons photographs. Not checked: anything
on the ground, parking, owners of the private and unlisted places, the theatre's show times, any church's service
times, and whether the present Methodist church on Featherston Street is the 1920 building (its footprint fits; seen
only from the air). Encyclopedia of Arkansas answered 403 to the script after some pages and was then left alone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cold Spring (CCC spring cover) | NE of Waldron, FR 19 by Sugar Creek (34.96097, -93.89211) | Built c. 1936 by CCC Company 1707; Register 93001082; a 2018 Commons photo by Ava Norman | Nothing shows from the air or on LiDAR, so the pin is unproven |
| Square Rock Dipping Vat | FR 296 and 565A (about 34.95911, -93.99492) | Register 06000464, concrete cattle vat of the 1920-1943 tick campaign | Not visible; the survey point is the 1927-datum grid point, about 210 m south |
| Dooley Dipping Vat | by FR 95 and Countiss Creek (about 34.76682, -94.01951) | Register 06000466, same campaign | Not visible; same datum trap |
| John T. Forrester House | 115 Danville Road, Waldron (34.89896, -94.08888) | Listed 1980; house shows from the air | Register gives no form and restricts the address; no date, no picture |
| Mansfield Home Economics Building | 402 Grove, Mansfield (35.06208, -94.24786) | State survey: eligible | No source for its date or look |
| Cauthron School and Masonic Lodge | Highway 28, Cauthron (34.92085, -94.30052) | Two-storey frame building photographed 1994 (argenweb.net/scott/cauth3.htm) | Probably gone: cleared lot on a 2010 aerial, woods now |
| Memorial Hall, Waldron | 96 US 71B | Red brick hall built 1946-47 (district nomination) | Just after the year line and plain; left out |
| Jackson Hon home | Hon | "built in 1845" (argenweb photo, argenweb.net/scott/patten15.htm) | Whether it stands, and where |
| Store at Abbott | Abbott | Said to be standing on an undated ARGenWeb page | Position and date |

## Tips
- Forms that form.py calls "placeholder only" may still be on disk in research/forms/*.pdf as full scans; `apt-get update && apt-get install tesseract-ocr` reads them.
- Commons "Mount Pleasant Methodist Church.JPG" is really Pleasant Grove No. 3 Baptist Church: the nomination's grid point is 2.4 km off. The state survey point is right.
- argenweb.net/scott has dated church pages and old photographs.
- Both removal warnings from form.py here were false (an unticked box).
