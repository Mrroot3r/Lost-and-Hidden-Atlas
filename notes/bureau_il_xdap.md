# bureau_il_xdap: Illinois: Bureau County
state: Illinois
region: il
date: 2026-12-30
places: 22
file: data_bureau_il_xdap.py

## What this batch is
The first batch for Bureau County from this project: National Register buildings in Princeton, La Moille, Tiskilwa, Sheffield and Manlius, four buildings from the two Princeton downtown districts, four places on the Hennepin Canal and the Cherry Mine slag piles. Sources were the state copies of the nominations (scans read by OCR), the two district forms, the Illinois DNR recreational guide to the canal, pages about the Cherry mine, and Wikimedia Commons pictures. Pins were set from address points, OpenStreetMap, aerial pictures of 2023 to 2025 and, for the slag piles, USGS LiDAR. Not checked: nothing was seen on the ground; interiors, present owners and museum hours; whether the outbuildings at Greenwood Cottage and the Marshall gate at Lock 16 are still there. The Manlius bank pin is marked "site": the building was picked from the aerial. The Cherry museum hours are from a June 2024 news story.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oakland Cemetery Historic District | Princeton, IL (41.3663, -89.4832) | National Register 100006864 | Form not read; which monuments or buildings are worth a visit |
| First National Bank building | Manlius, IL, corner of Maple and Second (41.4563, -89.6690) | State survey (HARGIS 125491) photo shows a two-story brick bank with an arched corner door, 1970s | A dated source and whether it still stands |
| Union Brewing Company Building | 108 W. St. Paul, Spring Valley, IL (41.32485, -89.20048) | State survey record 125375 | A source for its date and whether it still stands |
| Hennepin Canal lockmen's houses | Locks 17 and 20, and Bridge 16 | Illinois DNR guide says they still stand | Positions, and which of them are in Bureau County |

## Tips
- Illinois state copies of Register forms are scans with no text layer: download them and run tesseract (it was not installed; apt-get install tesseract-ocr worked).
- The DNR's Hennepin Canal recreational guide (PDF on dnr.illinois.gov) says which lift bridges, gates, aqueducts and lockmen's houses remain; OpenStreetMap (tools/nom.py "Lock Number 16, Hennepin Canal Parkway") places each lock and aqueduct.
- Commons has Chris Light's 2019 canal photos by file name ("Lock 21 2019-04-01"), with no positions.
