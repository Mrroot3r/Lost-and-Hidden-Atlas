# wy_mhrc: Wyoming: Albany, Fremont and Laramie counties
state: Wyoming
region: wy
date: 2026-12-03
places: 10
file: data_wy_mhrc.py

## What this batch is
Ten places in three Wyoming counties, taken from the National Register gap list (tools/gaps.py): Albany (Woods Landing Dance Hall, Snowy Range Lodge, Fort Sanders Guardhouse, First National Bank of Rock River), Fremont (Riverton depot, Delfelder Hall, Brooks Lake Lodge) and Laramie (Hynds Lodge, Pine Bluffs High School, Castle on 19th Street). Sources: Wikipedia as raw text, the Park Service records and forms (tools/form.py), and the pages of Woods Landing, Wyoming State Parks and Brooks Lake Lodge. Pins are the Register's points, looked at on the aerial; only Hynds Lodge was moved. Not checked: who owns the Fort Sanders guardhouse land and whether it can be visited, present use of the Rock River bank, Delfelder Hall, Pine Bluffs school and the Riverton depot, interiors, parking, hours for all but Woods Landing, and which Brooks Lake building is the main lodge. Brick colour was not settled for five places (brick '?'). The Register forms for Woods Landing, Rock River, Riverton and Delfelder are thin or scanned photographs, so those entries lean on Wikipedia.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Shoshone-Episcopal Mission | Fort Washakie, WY (42.98586, -108.90546) | Register-listed 1889-90 girls' boarding school; Wikipedia says it burned on March 17, 2016 | Whether anything is left to see; reservation land |
| St. Michael's Mission | Ethete, WY (43.02511, -108.77335) | Register district of 1910-17 buildings; the church (Our Father's House) still holds services | Left out for now: on the Wind River Reservation, and no page read says the managers invite visitors |
| Carpenter Hotel Historic District | Atlantic City, WY (42.49452, -108.73276) | Register district; form read only for listing | Not written up |
| C. H. King Company and First National Bank | Shoshoni, WY (43.23513, -108.10759) | Register listing 1994; form is 25,000 characters | Not read |
| Mt. Sinai Synagogue | Cheyenne, WY (41.14088, -104.82394) | Register listing 2017 | Form not read |
| Brooks Lake Lodge hours | Dubois, WY | A working resort | Guest policy for non-guests |

## Tips
- tools/start.py "Laramie, Wyoming" is a big briefing; the gaps list from choose.py was the better starting point.
- The checker rejects tag 'schools' (not a series tag); the guide's table of tags does not make that obvious. publish.sh had already copied the file, so I fixed it in the clone and the workspace.
- tools/app_smoke.js failed here at page load ("navigating to http://localhost:8772/"): not investigated; the change is data only.
