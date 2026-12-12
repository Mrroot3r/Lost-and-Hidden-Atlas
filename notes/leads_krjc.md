# leads_krjc: Leads settled: the Paradise Valley grain elevator, St. Anthony's in Dubuque and the 1935 Helena High School
state: Alberta, Iowa, Montana
region: ab, ia, mt
date: 2026-12-12
places: 3
file: data_leads_krjc.py

## What this batch is
A scheduled leads run (PROMPTS.md job 3 from the queue, sixteen leads as the trial asks). Handed 16; ended as 3 added, 1 onmap, 2 gone, 3 dropped, 2 nosource, 5 later; none left untouched. Added: the 1929 Alberta Wheat Pool elevator at Paradise Valley, now the Climb Thru Time Museum (Canadian Register statement 10403, Go East of Edmonton, Lakeland Connect); St. Anthony's Church in Dubuque, 1900, by Guido Beck (Encyclopedia Dubuque, Loras College digital collections, the parish's October 2026 newsletter, which says weekend Masses are no longer held there); and the second Helena High School of 1934 to 1935, wrecked by the October 1935 earthquakes weeks after it opened and now Helena Middle School (helenahistory.org; Wikipedia's 1935 Helena earthquake article, which dates the dedication differently, so conf='mixed' and both dates given). Pins are geocoder PointAddress results, each checked on the aerial. Not checked: the elevator museum's hours on its own page (only a tourism listing gives summer opening, so hours='?'), interiors, red brick for the church and the school (no picture on Commons; brick='?'), and whether the 1935 school building is wholly the one standing today (the aerial shows a large school with later-looking additions). The Alberta lead was one row naming four places: Stirling Agricultural Village and the Star Edna church were already on the map, the elevator was added, and the Blood Indian Hospital (Cardston) was not looked at; its Register id 9737 gives an empty page.

Lead outcomes worth a second look:
- Hotel Muskogee: dropped, not gone. Demolition was set for May 2026 (Wikipedia, KJRH), but no report read here confirms it came down.
- Overholser Opera House: gone. Cinema Treasures says the building (later the Warner Theatre) was demolished in 1964; that the video meant this opera house is a guess from its being the city's best-known one.
- Tennessee Hospital for the Insane gatehouse: closed as onmap (tennessee-hospital-for-the-insane-nashville-tn). The gatehouse itself is still not found: Asylum Projects and TNGenWeb say nothing of it.
- Later (pages that failed): Manhattan Hotel, Wichita (Green Book page, connection refused); Hotel Rochester (Rochester History 1969 on libraryweb.org 403, City of Rochester PDF 403); Marion County Jail, Indianapolis (Centennial History copy on ldsgenealogy.com 403); Dallas Merchandise Mart (SAH Archipedia TX-02-DS49 reset); Cold Spring Harbor Fish Hatchery (its own site refused the connection).

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Blood Indian Hospital | Cardston, AB | Named in a combined lead with Register id 9737 (that page is empty) | Any source; whether it is on reserve land and invites visitors |

## Tips
- photo_find.py look on three places took about ten minutes without a Commons login; run it in the background from the start.
- Encyclopedia Dubuque (encyclopediadubuque.org) reads cleanly with page.py --all and gives parish histories with architects.
- The Canadian Register page for a place id can come back as an empty search page (9737): the id in an old lead may be wrong.
