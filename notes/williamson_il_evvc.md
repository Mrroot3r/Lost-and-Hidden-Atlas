# williamson_il_evvc: Illinois: Williamson County
state: Illinois
region: il
date: 2026-12-31
places: 20
file: data_williamson_il_evvc.py

## What this batch is
The five National Register listings the county lacked (read with tools/form.py; the state's scans OCR with tesseract), then
buildings from the state survey (HARGIS, 1971-1975), Marion's public square, and Carterville, Herrin and Johnston City.
Sources: county historical society pages (wcihs.org), Landmarks Illinois, Enjoy Illinois, the Johnston City library,
Cinema Treasures, KBSI and Wikimedia Commons. Buildings were looked at on the state's 2025 leaf-off aerial
(IL_Blk4_East_2025); a picture on the ground was seen for 14 of the 20. NOT checked: anything on the ground, parking,
interiors, present use and most hours. Several entries have no date because no page read gave one. "brick" is '?' where only
a black and white survey photograph was seen. Our Lady of Mount Carmel was rated without seeing a ground picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Jeff Cox building (1898), M.W. of A. hall (1899), J. J. Hunter building (1902) | Carterville, IL (106 N. Division, 111 and 107 E. Illinois) | HARGIS gives names and years | a picture showing each front still stands |
| Old corner bank with stone-framed arches | Johnston City, IL (123 E. Broadway) | HARGIS photo; a building is still on the corner on the 2025 aerial | a recent picture and a name |
| T. W. Harland building; J. D. Heyde building | Herrin (201 N. 16th); Marion (200 N. Market) | HARGIS photos; buildings on the 2025 aerial | a recent picture, a date |
| First Southern Bank, classical columned bank | Marion public square | Seen in a Commons picture | its old name and date from a source |

## Tips
- Commons has Brian Stansberry's 2021 town pictures ("<Town>-<Building>-il.jpg") and Nyttend's pictures of Marion's square and listings.
- mihp.org (the main Marion history site) asks Claude to stay out in robots.txt: leave it.
- The survey's street points in Carterville can sit mid-street; tools/geo.py "PointAddress" lands on the building.
