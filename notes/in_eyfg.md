# in_eyfg: Indiana: Boone County
state: Indiana
region: in
date: 2026-12-30
places: 21
file: data_in_eyfg.py

## What this batch is
The first Boone County batch from this project: 21 places around Zionsville, Lebanon, Thorntown, Jamestown and Advance. Sources: Park Service National Register forms (tools/form.py), Indiana DNR county survey report pages (surveyed about 1981), Indiana Landmarks, the federal bridge inventory and a news report. Every pin was looked at on the state's February 2025 leaf-off aerial. 12 places have a picture; Wikimedia then answered "too many requests" and no more were asked for. Not checked: nothing on the ground; opening hours; owners and present use of most buildings; whether Holliday Road Bridge is open; whether the Gothic barn keeps its trim and cupola.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Traders Point Hunt Rural Historic District | Eagle Twp (39.94208, -86.32529) | Listed 2009 | Which single buildings to add |
| Ulen Historic District | Lebanon (40.06593, -86.46528) | 1920s golf-course suburb, listed 2015 | A building worth its own pin |
| The E. R. Jaques Co. building | 127 Plum St, Thorntown (40.1286, -86.60461) | Survey: brick, about 1885, name on stone plaques | A February 2025 aerial does not clearly show the three-and-a-half-storey block |
| No. 5 Sugar Creek Schoolhouse | SR 47 and CR 900 W (40.12977, -86.63819) | Survey: 1894, now a house, datestone | Room in the batch; a look at the house |
| Trinity Chapel Church | US 52 and CR 450 N (40.10477, -86.5386) | Survey Outstanding, about 1885, Gothic with bell tower | Room in the batch |
| Boone County Jail, First Presbyterian, First Baptist, St. Joseph's, Post Office | Downtown Lebanon | Survey report pages with dates; all standing on the 2025 aerial | Room in the batch |
| Thorntown: Home National Bank, Main Street commercial block (1876), Grand Lodge (1935), Presbyterian Church | Main Street | Survey report pages; photos of the lodges on Commons | Room in the batch |
| Jamestown, Advance churches; Jackson Twp School No. 1; Slabtown inn and store (US 421) | rural | Survey report pages | Room; a current picture |
| Indiana Condensed Milk Co. factory | 904 E Walnut St, Lebanon | Survey: about 1890, MILK smokestack | The smokestack does not show on the 2025 aerial |

## Tips
- Powell Chapel (Oak Hill Cemetery, Lebanon) is razed although Commons pictures and the Register form show it: check older against newer aerials (tools/standing.py --older 3).
- boonecountyhistorical.org and youarecurrent.com answer 403: leave them.
- Nyttend's Commons pictures cover the single listings; the 1976-1983 survey photographs are on Commons as "(Lebanon, Ind.) DPLA" and "(Thorntown, Ind.) DPLA".
- Scotland Bridge is gone (2023 bridge in the federal inventory). form.py's "REMOVAL FROM THE REGISTER" warnings were false on five forms.
