# fl_lkmd: Lake County, Florida: nine old buildings
state: Florida
region: fl
date: 2026-12-01
places: 9
file: data_fl_lkmd.py

## What this batch is
Nine standing buildings in Lake County, Florida (Mount Dora, Tavares, Howey in the Hills, Fruitland Park, Umatilla, Montverde, Eustis), taking Florida from 99 places to 108: Lakeside Inn, the old Atlantic Coast Line station, the old courthouse museum, Howey Mansion, Holy Trinity Episcopal Church, the Umatilla Methodist church, Harper House, Witherspoon Lodge and Clifford House. Sources: each building's National Register record and form (tools/form.py), Wikipedia (wiki_raw.py), and the operators' pages read with page.py (lakeside-inn.com, holytrinityfp.com, the City of Tavares museum page, thehoweymansion.com). Howey Mansion tour arrangements also come from a web search. Pins are Esri address points, looked at on the aerial (all on buildings; no LiDAR, as all are in towns). Not checked: anything on the ground; interiors; parking everywhere; Lakeside Inn dining hours; the old station's present use; Umatilla church services and the colour of its brick (brick '?'). The Register form for the Lake County courthouse says 1923-26 and Wikipedia says 1922; both are given. Pictures: four from Commons by Ebyabe; none fit the old station.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mote-Morris House | Leesburg (28.81089, -81.88368) | Register 74000647; the form text was mostly a scan | A readable source and owner |
| Donnelly House; Purdy Villa; Pendleton House | Mount Dora; Eustis | Register 75000560, 04000143, 83001427; forms for the first and third found but not worked | Owners, access, a source for what stands |
| Blandford | Mount Dora (28.75877, -81.67071) | Register 07001115: 1927-28 Tudor Revival estate of banker William T. Bland II | Owner and any public access (likely private) |
| Lee School, Leesburg | 207 N Lee St | Wikipedia says delisted from the Register in 2025 | Whether it still stands |
| Eustis and Mount Dora historic districts; Okahumpka Rosenwald School; Clermont Woman's Club | Lake County | Register 05000654, 09000777, 100007365, 92001747 | Not read (the Rosenwald school's form is a picture) |

## Tips
- photo_find.py new/look can take 10+ minutes when Wikimedia is slow: run look in the background with nohup, then wait with a bounded loop on the log.
- tavaresfl.gov's museum page answered page.py and gave the hours; lakecountyfl.gov answers 403. The Howey Mansion site is at thehoweymansion.com (www. fails).
- form.py's cached text of a Register form is easiest to search with a sentence pattern over "Section number 8 Page 1" for the significance summary.
