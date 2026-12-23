# leads_sgwd: Leads settled (Peoria, Viroqua, Haines Falls, Lebanon, Sioux City)
state: Illinois, Iowa, New York, Tennessee, Wisconsin
region: cat, ia, il, tn, wi
date: 2026-12-23
places: 5
file: data_leads_sgwd.py

## What this batch is
A scheduled leads run: sixteen leads from the queue (`leadq.py next 16`), all sixteen settled. 5 added, 5 on the map already, 2 gone, 0 dropped, 4 nosource, 0 later; none left untouched. Added: the Rock Island Depot and Freight House in Peoria (Wikipedia and the Register record; the form is not digitized), the Bekkedal Leaf Tobacco Warehouse in Viroqua (Register form 03001167, Wikipedia, State Trunk Tour 2026 for "privately owned, not open"), The Alpine boarding house at Haines Falls (the June 2023 nominations announcement, read in the copy at longisland.com; no form or record online), and two town entries: Lebanon's Public Square, Tennessee (form 99001373) and Historic Fourth Street, Sioux City (form 95000966, Wikipedia). Read with form.py, wiki_raw.py and page.py; web search was used to find pages, never as a source. Every pin was looked at on the aerial. Not checked: Peoria's restaurant hours (the Blue Duck's own page answered 403), the present use and owner of The Alpine (a Commons photo of 2023 shows it standing and weathered), and whether the shops named in the 1999 Lebanon form are still there. Red brick: the warehouse is cream brick (form), The Alpine is frame (photo), Lebanon has some red brick (photo); Peoria and Fourth Street were left '?'.

Outcomes: Wofford Lookout, Dwight Hall, the Manufacturers' building at the State Fairgrounds (the Center of Progress Building), the Livingston County Poorhouse and Medicine Hat Clay Industries (Medalta; Hycroft also has its own entry) were already on the map. Gone: the 1897 Pottawatomie County courthouse at Tecumseh (American Courthouses: torn down 1936) and the Frozen Head fire tower (Wikipedia: replaced by a deck in 2006; Wolfpen's tower rests on the earlier note alone). Nosource: the Murtha House and Brick Yard (1982 form: a private home and a kiln floor below ground; nothing says what survives), the Manchester fire tower (lookout association page: the 1913 tower went in 1969; a working 1969 tower with no stated access), the Reardon House in Kingstree (no source beyond the oldest-buildings list), and "Minnehaha County" (a county, not a place).

Where I hesitated: the Vernon County lead named the courthouse (already on the map) and the Bekkedal warehouse; it was closed as added with the warehouse. The Medicine Hat lead asked about other factory remains; the Hycroft entry already describes them, so it was closed as on the map. Manchester's tower could be revisited if the state's fire-tower page says whether the public may go up.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The Governor's Register nomination announcements (copied in full at longisland.com and similar) describe listings of recent years that have no Park Service record and no form online; that is how The Alpine was read.
- `photo_find.py new` and `look` take more than two minutes; run them in the background from the start.
