# laud_kvrm: Florence, Alabama and around: old houses, churches, a stone water tower and a river bridge
state: Alabama
region: al
date: 2026-12-23
places: 23
file: data_laud_kvrm.py

## What this batch is
23 old places in Lauderdale County, Alabama (Florence, St. Florian, Waterloo, Smithsonia) and one just over the river in Sheffield, most of them from the National Register list. Read: the Register forms (`tools/form.py`; nearly all have text), the state's list of Register places of November 2024 (to see what still stands), historical markers, the Alabama Cultural Resource Survey (omeka.lib.auburn.edu), the Encyclopedia of Alabama, the city's and museums' own pages. Every pin was looked at on the aerial. Not checked: anything on the ground, interiors, and parking except at the wagon works (River Heritage Park) and the railroad bridge.

- Strongest: Old Railroad Bridge, Florence Wagon Works ruins, Old Florence Water Tower, Wesleyan Hall. Next: Rogers Hall, Sweetwater, Mapleton, Trinity and St. Michael's churches.
- Wagon works: the pin is on foundations seen on bare-ground laser mapping beside the creek. The Register form's corners fall 100 to 200 m south, in the canal. No sign or path from the paved trail to the walls was confirmed.
- Sweetwater Mansion: no current page with tours or the state of the repairs.
- St. Michael's (St. Florian) and the Culver museum (Waterloo): no opening hours or Mass times on a page of their own.
- Red brick not settled for Sweetwater (black and white picture only), Trinity church and the Koger House. No free picture for nine places, the wagon works and St. Michael's among them.
- Koger House: its present state is known from the aerial only.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Globe Factory / Cypress Mill ruin | Florence, AL (34.80937, -87.70791) | Cotton mill on Cypress Creek, burned 1863, rebuilt 1873, closed 1893 (omeka item 434; marker 83938); OpenStreetMap marks a ruin | Who owns the land, and what is left |
| Old Natchez Trace segment 310-2A | Lauderdale County, AL (34.92528, -87.84389) | Register form 76000156; Park Service land | Whether the old roadbed can be told from the later county road, and where to stop |
| Armistead House | Waterloo Road, Florence, AL | c. 1825 Tidewater cottage, much altered (form 86001540) | Pin |
| Forks of Cypress Cemetery | near Dowdy Road, Florence, AL | 5 acres, 56 monuments (form 00000140) | Access: a private lane |
| Maud Lindsay Kindergarten | Florence, AL (34.80754, -87.64928) | 1913 frame building, moved four times, vinyl sided | Whether it is worth a stop |
| St. Mark Baptist Church | Florence, AL (34.79902, -87.67243) | Building of 1901, renovated 1951 (marker 99898) | A picture; it may be much altered |
| Muscle Shoals Canal, Lock Six | near Killen, AL | Marker 28452 | What is left above water |
| East Florence Historic District | Florence, AL | 12 buildings of a mill district (marker 35769) | Pin and a look at what stands |
| Cherry Cotton Mill | East Florence, AL | omeka item 429 | What is left |
| Colbert County Register listings | Tuscumbia, Sheffield, Leighton, AL | 19 left by gaps.py: Rather, Winston and Christian houses, Johnson's Woods, The Oaks, Preuit Oaks, John Johnson House, Chambers-Robinson House, Nitrate Village No. 1, Tuscumbia and Sheffield districts and more; the forms have text | Not started |

## Tips
- Gone: Coffee High School and the Larimore House (burned 2018), both Florence. Left out by the style rule: the Rosenbaum House (1940) and the Lustron houses. `choose.py --skip` was not run for these.
- Marker pages for Florence are plentiful and `tools/page.py --all` reads them. The city's own marker page answers 500.
- stmichaelscatholic.org is a parish in Cullman, not St. Florian: do not take its Mass times.
- `tools/brick.py look` takes one place at a time.
