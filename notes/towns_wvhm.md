# towns_wvhm: South Dakota town centres: Aberdeen, Yankton, Doland and Salem
state: South Dakota
region: sd
date: 2026-12-20
places: 4
file: data_towns_wvhm.py

## What this batch is
A towns session (PROMPTS.md job 14) on South Dakota, drawn by `choose.py --claim`. `gaps.py sd --districts 12` showed 12 of 47 missing districts (23 marked town centre). Four town centres were added, one entry each with cat='town': Aberdeen's Main Street (Aberdeen Commercial Historic District, 88000586), downtown Yankton (82003950), Doland (100004622) and downtown Salem (03001527). Sources: the Register nomination forms read with page.py (Aberdeen, Doland and Salem from the Park Service's text layer; Yankton's is a doubled scan whose building dates were checked against its own inventory sheets), SAH Archipedia's Aberdeen essay, Clio's Aberdeen walking tour, the Historical Marker Database entry for Third and Walnut in Yankton, and Wikipedia's Doland, Salem and Yankton articles. WebFetch was not used.

Set aside: Vermillion Historic District (75001714) and Aberdeen Historic District (75001711), both marked notwanted: they are residential districts, Vermillion's round the university, and the Aberdeen nomination holds only photo captions. Not looked at: Madison (76001742, its form is photographs only), Fairburn (95000772, photographs only), Pierre Hill (residential) and the rest of the list.

Where I hesitated:
- Yankton: the Register list gives 42.880, -97.390 for the district, about a kilometre north of Third and Walnut; the pin is at that corner, from the address point and the HMdb marker's position. The nomination is a 1980 form with a later boundary decrease; I do not know which of its buildings still stand, so the text says what the nomination says and names the Carnegie library as its own entry. The listing year was not found in the record, so none is stated.
- Doland and Salem rest on their nominations (plus Wikipedia for the town's founding); no second local source was found. Doland's brick colour is not stated, so brick is '?'.
- Aberdeen: the nomination calls the Capitol Building Moorish and Gothic Revival and dates it 1926; SAH Archipedia calls the theatre Art Deco and gives 1927 for its opening. Both are in the text. The Alonzo Ward Hotel and the other buildings are described as the 1988 nomination has them; I did not check that all still stand. Museum and theatre hours were not looked up (the text says they keep their own).
- Parking points for Aberdeen and Yankton are OpenStreetMap lots looked at on the aerial (the first Yankton lot was a courtyard, so the point was moved to the lot south of it). Doland and Salem have no mapped lot.
- Nothing was checked on the ground. Smoke test run on the workspace build (Yankton place): passes, leaf-off and LiDAR tiles load, no page errors.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Madison Historic District | Madison, Lake County, SD (44.0109, -97.1124) | Register district 76001742, 25 buildings; the nomination on the Park Service site is photographs only | A readable description of the buildings; Madison's Carnegie library is already on the map |
| Fairburn Historic Commercial District | Fairburn, Custer County, SD (43.6855, -103.2115) | Register district 95000772, 2 buildings; photographs only | Any description |
| Pierre Hill Residential Historic District | Pierre, Hughes County, SD (44.3712, -100.3483) | 138 buildings, residential | A reason to take a residential district |

## Tips
- `form.py` for a South Dakota district often gives only the photograph captions (1970s and 1990s forms). Searching the web for the district's name finds the full nomination under another npgallery asset id (`GetAsset/<uuid>`), which `page.py --all -n 200000` reads in full; that is how Aberdeen, Doland and Salem were read.
- The Park Service's coordinate for a district can be a kilometre off its main street (Yankton); take the pin from an address point and the HMdb marker, and look at it.
- smoke.js takes the served URL first and the place id second: `node tools/smoke.js http://localhost:8766/web/ <id>`, with `python3 -m http.server 8766` run in `dist/`.
