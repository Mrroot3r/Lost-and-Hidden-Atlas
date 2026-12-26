# hud_cqkm: Columbia County, New York: early houses and farms
state: New York
region: hud
date: 2026-12-26
places: 12
file: data_hud_cqkm.py

## What this batch is
Twelve National Register listings the Atlas did not have (5 rated 3 stars, 7 rated 2): early houses, a tavern, a former church,
two farms, a riverside hotel and the hamlet of Ancramdale. Sources: the Park Service records; the nomination forms and their
photographs for Barringer-Overbaugh-Lasher, Bigelow-Finch-Fowler, Coons Farm and Ancramdale; HistoryPointer pages that quote
Wikipedia; Wikipedia for the Claverack church. Every pin was looked at on the leaf-off aerial. NOT checked: nothing on the
ground; no news search for later demolition or fire (each pin shows a building on the aerial); owners not looked up; red brick is
'?' where no picture or source settled it. The Van Rensselaer pin is matched by the size and shape of the roof only (approximate).
`gaps.py ny` could not count the county (the Park Service map service answered 502).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Donnelly House | New Lebanon, NY (Wikipedia 42.44694, -73.43333) | Wikipedia: saltbox house of about 1760 with two small barns (Register 00000880) | The pin: the coordinate is in woods |
| Hickory Hill | Clermont, NY (42.09417, -73.81833) | Wikipedia: Greek Revival house of 1859 with a brick smoke house | Which building it is; plain |
| Knollcroft | County Route 9, New Concord, NY | Park Service record: Queen Anne house of 1880 | Any description |
| New Concord Historic District | New Concord, NY (42.39579, -73.52629) | Park Service record: Federal and Greek Revival, years 1754 and 1781 | Any description of what stands |
| Wild's Mill Complex | Valatie, NY (Register 82003353) | No form online; most mills gone by 1986 per Wikipedia | What is left to see |
| Claverack Register houses | Claverack, NY (Stephen Storm, Ludlow, Van Ness, Mesick, Hogeboom, Miller, Porter, Jordan, Felpel, Fairview Manor) | Register list only | Not looked at |

## Tips
- Matching Register rows to the map by name words gives false "already there" answers (it showed 15 missing where about 80 were): match by coordinate inside the county.
- historypointer.com/nris/resource/<ref> quotes the Wikipedia article and reads with page.py when Wikipedia answers 429.
- New York nomination forms of about 2012 on carry photographs in the PDF (research/forms/<ref>_nps_0.pdf); `pdfimages` gets them out.
