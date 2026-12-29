# fayette_wv_jrzc: West Virginia: Fayette County
state: West Virginia
region: wv
date: 2026-12-29
places: 19
file: data_fayette_wv_jrzc.py

## What this batch is
19 places in Fayette County: 18 from the National Register listings the Atlas did not have, plus the burned bridge piers at Gauley
Bridge. Facts come from each listing's Register record and nomination (tools/form.py), with a few other pages linked in the entries.
Pins: state survey points, form grid points and addresses, checked on dated aerials. 15 places have a Commons picture.
Not checked: nothing was visited. Hours for Contentment and the Hawks Nest museum were not found. Whether the private houses are
lived in now, and the present use of the Glen Jean bank, Old Main, Hawkins House and Mount Hope office, were not checked. The
Hawkins House and Hawks Nest museum pins are the least certain. No newer picture than 2020-2022 was found for Prince store,
Camp Washington-Carver, the Glen Jean bank or the Mount Hope company office.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Soldiers and Sailors Memorial Building | Fayetteville, WV (38.05207, -81.10530) | Register 16000312: Neo-Classical Revival memorial gym dedicated May 30, 1953 | Left out as a post-1950 memorial; the style is old, so the owner may want it |
| New Deal cabins, Babcock State Park | Clifftop, WV (37.98, -80.94) | Register 100003518; survey forms FA-0157 to FA-0187 | No nomination read (only a placeholder at NPS) |
| Rush Run and Stone Cliff coke ovens | New River Gorge, WV (37.96316, -81.06207 and 37.93657, -81.06191) | OpenStreetMap ruins | A source on each and the trail to it |
| Fayetteville and Mount Hope district buildings | Fayetteville and Mount Hope, WV | Both nominations list buildings one by one | Picking the best ones |
| Gauley Bridge stores | Gauley Bridge, WV (38.1666, -81.1937) | Survey FA-0780 Jarvis Hardware and FA-0782 G.D. Walker store, about 1910-20 | Forms not read |
| Montgomery downtown | Montgomery, WV | Survey: 1936 post office, about 1915 Merchants National Bank, about 1919 high school | Forms not read |

## Tips
- Fayette has a second batch in it: the survey layer has 1,257 records, 370 with a date, nearly all with a form PDF.
- Grid points in the 1970s-2000s forms are on the 1927 datum: convert them on the 1927 ellipsoid, or they land about 200 m south.
- archive.wvculture.org nomination copies answered 522; npgallery's own files and wvculture.org/wp-content/uploads copies read.
- form.py refuses 80004017 because the record's title differs from the list name; it is the same place (Camp Washington-Carver).
- The cat for a railroad station is `rail`; `depot` is not a kind, and check.py did not catch it (export.py stopped on it).
