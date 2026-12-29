# logan_wv_wfvq: West Virginia: Logan County
state: West Virginia
region: wv
date: 2026-12-29
places: 17
file: data_logan_wv_wfvq.py

## What this batch is
Seventeen places, the county's first batch: downtown Logan, the Ethel coal town, Holden, Wilkinson, Whitman, Stollings and the Hatfield
Cemetery. Found by reading all of the county's West Virginia SHPO survey forms (mapwv.gov, 778 records), plus the National Register form
for the Chafin House, Clio, West Virginia Explorer, loganwv.us and coalcampusa.com. Pins were looked at on aerials of 2022 to 2025.
NOT checked: nothing on the ground; hours; parking; present use of most downtown buildings. Many facts about them are from 1991 survey
forms. The Capitol Theatre, Harris, Guyan Hotel and Post Office entries are marked mixed or rest on one form. An aerial shows a roof, not
whether a front survives. Brick colour is '?' where only black and white survey photos were seen.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Camp Chief Logan stone entrance | Chapmanville area, WV (37.96898, -81.97108) | Square stone piers with lettering, angled buttresses (SHPO LG-0044, 1991) | Under trees on the aerial; a recent picture |
| Camp Mamie Flynn stone entrance | Mill Creek Rd, Logan County, WV (37.93510, -81.97331) | Stone wall and square piers, Girl Scout camp (SHPO LG-0049) | Under trees; a recent picture |
| CCC Camp Logan gate posts | Sharples, WV (37.91096, -81.80519) | Stone posts of the 1933 camp, all that was left in 2000 (SHPO LG-0575) | Not seen on the 2024 aerial; mine land |
| Holden drain tunnel, stamped 1922 | Route 119 near Holden, WV (37.80635, -82.07756) | Arched concrete tunnel (SHPO LG-0103) | Not visible on the aerial |
| Holden stone mine portal | Route 119, Holden, WV (37.82630, -82.05345) | Cut stone portal with iron gate (SHPO LG-0107) | Under trees |
| S. Joe Alley cut stone building, 1928 | Mt Gay, WV (SHPO LG-0087) | Three-story cut stone commercial building, vacant in 1991 | No such building seen at the survey point |
| Mallory Coal Co. company store | Huff Creek Rd, Mallory, WV (37.72897, -81.84332) | Two stories, seven bays, stone foundation, 1920s (SHPO LG-0559) | Nothing like it on the 2022 aerial; probably gone |
| Island Creek No. 22 store | Verdunville area, WV | A local column says the four-story brick store still stands as a church's "Dream Center" | Address and pin |
| Ethel company store and tipple ruins | Ethel Hollow, WV (SHPO LG-0063, LG-0174) | A local history says ruins of No. 1 store are visible | Gated private road |
| C&O 2755 steam locomotive | Chief Logan State Park (National Register 06000900) | Built 1947 | After the 1945 line and not a building; not added |

Gone on the aerials or burned: Aracoma Hotel, Logan High School, Chapmanville High School, the Logan Planing Mill, Monitor Coal's brick
office at Monitor, Devil Anse Hatfield's homeplace.

## Tips
- Logan's 778 survey forms: 125 have a text layer and the rest OCR in under five minutes (pdftoppm and tesseract on pages 1 and 2, four at a
  time). Fetching them all took about ten minutes. Forms of 1991 have a photo on page 1; the survey points sat on the buildings.
- loganwv.us (local history columns) and clio read with page.py; sah-archipedia excludes Claude, so it was left.
- gaps.py shows only two listings for the county; the survey is where the places are.
