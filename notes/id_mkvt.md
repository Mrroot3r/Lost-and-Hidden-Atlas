# id_mkvt: Idaho: Weiser and Cambridge, Washington County
state: Idaho
region: id
date: 2026-12-02
places: 13
file: data_id_mkvt.py

## What this batch is
Thirteen standing buildings in Washington County, Idaho: nine in Weiser (the Oregon Short Line depot, Star Theatre, Pythian Castle, St. Agnes, St. Luke's, the 1885 Church of the Chimes, the Drake and Butterfield houses, the Institute Canal pump house) and four in or near Cambridge (News Office, Jewell Building, Salubria Lodge, Edwards/Gillette barn). Idaho was the thinnest region (105 places). Sources: the Park Service records and nomination forms (tools/form.py), Wikipedia (Pythian Castle), the Idaho Architecture Project page for the depot, and a web search result for the depot's ownership. Pictures for all 13 were chosen from Commons candidates by their captions, which name each building; the sheets were not all looked at.
Not checked: interiors, opening hours, present owners and present use for every place (hours are '?' where a place is open at set times); the Butterfield house and the barn pins (the barn's Register point was in an open field and was moved to the nearest farm buildings, 90 m from where a Commons photo is placed). No built date work (tools/built.py) was done. Left out on purpose: Washington County Courthouse (1939 Moderne in concrete) as outside what is wanted.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Weiser houses in the 1982 thematic listing (Haas, Kurtz-Van Sicklin, Sommer, Varian, Watlington, Numbers, Anderson-Elwell, Nesbit, Galloway, Fisher) | Weiser | Register listings 82000373 to 82000382, 78001105/6, 86002146, 91000458; ordinary houses | Forms not read; add only the best |
| Weiser Post Office | Weiser (44.24688, -116.97132) | NR 82000383, Colonial Revival 1932, Tourtellotte and Hummel (photos only in the Park Service file) | A description source |
| Idaho County and Custer County Register gaps | Riggins, Elk City, Challis | tools/gaps.py lists 23 and 20 listings | Not started |

## Tips
- Read the photo_find.py listing in full before setting a number: cutting its output with tail once recorded the wrong picture for the depot (corrected before the pull request).
- Register forms in the 1970s thematic sets are headed "Washington County Courthouse" whatever the building: the description is still the right one.
