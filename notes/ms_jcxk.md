# ms_jcxk: Mississippi: Ocean Springs, Pascagoula, Moss Point and Gautier
state: Mississippi
region: ms
date: 2026-12-02
places: 9
file: data_ms_jcxk.py

## What this batch is
Nine places on the Mississippi Gulf Coast in Jackson County (Mississippi had 104 places, 113 after), claimed with `choose.py --thinnest`: the rebuilt Round Island Lighthouse, the L&N depots of Ocean Springs and Pascagoula, the 1913 Farmers and Merchants bank, the 1927 Old Ocean Springs High School, Shearwater Pottery and the Anderson compound, the Fort Maurepas site, the Griffin House (Moss Point) and the Lewis House, "Oldfields" (Gautier). Read: National Park Service records and Register forms through `form.py` (the 1970s and 80s forms are rough OCR), Wikipedia as raw text, the Mississippi Gulf Coast National Heritage Area page. Hours came only from web search summaries of listings, not from operators' own pages, so every `hours` is `?`. Not checked: interiors, present owners, parking beyond mapped lots, whether the depots' galleries and visitor centre are open. The Fort Maurepas pin is the federal names file's point and falls at the beach park; Wikipedia puts the original site on private land. Brick colour is not stated in any source read, so brick is `?` except where the building is wood or painted white.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Pascagoula Central Fire Station No. 1 | Pascagoula, MS (30.36651, -88.55830) | 1924 Mission/Spanish Revival, architect Charles Owen (Park Service record) | The form is photos only; a description and use |
| Saint John's Episcopal Church | Ocean Springs, MS (30.41146, -88.83131) | Register listing 87000588 | The form has no text layer; a source on its date and fabric |
| St. Mary's By the River | Moss Point, MS (30.39667, -88.55279) | Tudor Revival and Mediterranean stuccoed country house, Register form 91000542 | Its date and whether anyone may visit |
| Gautier School | Gautier, MS (30.38837, -88.63002) | 1940 school with 1962 classrooms, Register form 12000922 (noisy scan) | Clean description and who runs it |

## Tips
- Register points for Ocean Springs and Pascagoula were right; the Griffin House point from `gaps.py` was on the house, a street-name geocode was a mile off. Use the `gaps.py` coordinate first.
- `tools/app_smoke.js` is for the Android build; for dist/web run `tools/smoke.js http://localhost:8766/web/ <place id>` after `python3 -m http.server -d dist 8766`.
- Web search results gave operating hours for several places but they are directory listings; the operators' own sites (shearwaterpottery.com, roundislandlighthouse.org) refused the shell.
