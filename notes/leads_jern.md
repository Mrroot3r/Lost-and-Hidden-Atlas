# leads_jern: Leads settled: the Cohodas Lodge, Georgia's first Catholic church and the Atlanta Tabernacle
state: Georgia, Michigan
region: ga, mi
date: 2026-12-12
places: 4
file: data_leads_jern.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`, all sixteen settled. Outcomes (in `tools/lead_jern.py`): 3 added (four places), 3 onmap, 3 gone, 1 dropped, 4 nosource, 2 later, 0 not reached.

Added: the Sam Cohodas Lodge on Lake Michigamme (Wikipedia, the Mining Journal 2023, the Register record; private, look only); the Church of the Purification at Sharon, Georgia, and Locust Grove Cemetery 1.7 miles away, both of the Purification Heritage Center (Georgia Bulletin 2016 and 2019, Vanishing Georgia, the heritage center's front page, the 2006 Register form for the cemetery, whose UTM reference agrees with the OpenStreetMap outline); and the Tabernacle in Atlanta, built 1909–1911 as the Baptist Tabernacle (Wikipedia: architect, ground-breaking, cornerstone and its words, opening; dates recorded in `built_mgzf.py`). Facts in `facts_khvp.py`, one picture (the cemetery) in `pics_fjzt.py`.

Onmap: Branford College (the Memorial Quadrangle) → `harkness-tower-yale`, whose entry is the quadrangle's tower; the Ash Fork Steel Dam → `ash-fork-bainbridge-steel-dam` (the lead row's longitude, -111.41575, is a typo for -112.4); Pioneer Park, Fairbanks → `wickersham-house-fairbanks` (the Nenana and the Harding car are on the map as well).

Gone: Mount Hope Retreat (Maryland survey BA-3288: main building demolished, industrial park; no year given, so no `--lost` year); the Pantages Theatre in San Diego (1964); Fairmount Hall at Wichita (burned 1929).

Not checked: no place was seen on the ground. The Cohodas Lodge's view from US 41 is not known (the aerial puts it at the lake shore at the end of a private drive). The Tabernacle's show times and the Purification church's visiting arrangements beyond the three yearly Masses: the venue's site answered HTTP 429 and the heritage center's inner pages 404. Brick of the Tabernacle is '?': Wikipedia's picture text says brick but not its colour, and no picture was looked at. Parking for all four not checked.

Hesitations: the Tabernacle lead was "Baptist Tabernacle?" from a video that said only "Tabernacle"; the building stands well on its own sources, so it was added and the lead closed as added. Walnut Canyon Dam was dropped, not left: the 1979 form is now read (it is a full text form at npgallery asset 8af2f444, not only photo sheets), but the owner then was the Santa Fe railroad, the point is on no mapped public land, and no page says the public may reach it. The Tauy Creek Bridge was written up and then taken out: the 2024 Kansas aerial shows the gravel road ending at the Tauy Jones House drive and only a possible narrow structure over the creek, so it was closed as nosource rather than added as standing.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Walnut Canyon Dam | Walnut Canyon, SE of Flagstaff, AZ (35.16599, -111.47568) | Register form (1979, npgallery GetAsset/8af2f444-1069-4b60-a240-f5ee31851d60): arched ashlar limestone dam, 77.6 ft, reservoir first filled March 8, 1898; railroad-owned then | Present owner, and any lawful way to see it (closed in the queue as dropped) |
| Tauy Creek Bridge | North-east of Ottawa, KS, just south-west of the Tauy Jones House (crossing about 38.66416, -95.22175) | Register form 90001567: c.1895 double-intersection Warren truss by the Kansas City Bridge Company | Whether it still stands and the road to it is still public (closed in the queue as nosource) |

## Tips
- Walnut Canyon Dam's Register entry has two npgallery assets: 195d9314 is the photo sheets, 8af2f444 the full text form. `form.py` found only the photos; a web search for the listing number turned up the second.
- `leadq.py done ... --lost` cannot be redone once recorded (the lead is closed); give `--lost` only when the source names the year.
- `photo_find.py look` on two places took about three minutes without a Commons login; run it in the background from the start.
