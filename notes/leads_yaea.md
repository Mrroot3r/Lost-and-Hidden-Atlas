# leads_yaea: Leads finished: New Orleans, Philadelphia, Sioux Falls and Southbridge
state: Louisiana, Massachusetts, Pennsylvania, South Dakota
region: la, pae, sd, worc
date: 2026-12-09
places: 4
file: data_leads_yaea.py

## What this batch is
A scheduled leads session (tools/leadq.py next 16, the owner's sixteen-lead trial of December 7). Sixteen leads handed out; all sixteen settled: 4 added, 2 on the map already, 2 gone, 1 dropped, 7 nosource, 0 later, none left undone. Added: the Isaac Delgado Museum of Art (New Orleans Museum of Art), Hayden Hall (Penn's old Dental Hall), the Presentation Children's Home in Sioux Falls and the Southbridge Soldiers and Sailors Monument, all four from names in Old World Exploration videos. Sources were read with wiki_raw.py, page.py, form.py and web search: Wikipedia, SAH Archipedia, NOMA's visitor page (hours), Penn Facilities, the Register record 92001852, HMdb 122587 and the Massachusetts Civil War Monuments Project. Pins are OpenStreetMap points (the monument: the coordinates the Monuments Project gives), each looked at on the aerial. Not checked: on the ground; parking for Hayden Hall, the Children's Home and the monument; who owns the Presentation Children's Home now and what it is used for (no source found); Hayden Hall's date (SAH 1894, Penn 1895, so conf mixed). Red brick for Hayden Hall and the monument from the Commons pictures chosen for them.

Where I hesitated: Dental Hall (Penn) - the dental school's history page says the school moved into "Dental Hall" the year after 1878, which may be an earlier building; Penn Facilities lists "Dental Hall" among Hayden Hall's other names, so Hayden Hall was taken. Park Street church, Lynn - the Lynn Public Library has an 1879 photograph titled only "Park Street Church"; First Baptist (7 Park Street) is on the map but nothing tied the name to it, so nosource, not onmap. Pittsburgh "first methodist" - more than one First Methodist church, so nosource. Bethel Historic District - the Register form as scanned holds only 1973 photo sheets; nosource. Stillwater mill - remains exist (Smith-Appleby House, 2019) but where they stand and any public view could not be found; the TrailLink walkway PDF answered 404. Candidate bemsf20 - dropped, as the LiDAR ledger had already judged it "no" (could be a tip-up). No page failure left a lead unsettled.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Manitoba City School Houses | 215-219 Fuller Avenue, Manitou, MB | Manitoba Historical Society has a page for school houses moved from the ghost town of Manitoba City | Read the MHS page; what stands and whether seen from the street |

## Tips
- photo_find.py look asks Commons again from the start when run a second time; one run with all ids under a ten-minute limit is enough, then read the sheets in research/.
- A video's "First Methodist" or "Park Street Church" with no address is usually unsettleable: a local library's photo title alone does not name a building.
