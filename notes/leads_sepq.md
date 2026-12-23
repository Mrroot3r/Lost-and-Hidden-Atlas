# leads_sepq: Leads: Moultrie church, Desenberg Building, Seward store, Idaho lookouts, Barlow bridge, Eldridge Hotel
state: Alaska, Florida, Idaho, Michigan, Ohio, Washington
region: ak, fl, id, mi, oh, wa
date: 2026-12-23
places: 7
file: data_leads_sepq.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`. Outcomes (in `tools/lead_sepq.py`): 6 added, 1 on the map already, 2 gone, 2 dropped, 0 nosource, 5 later, none left untouched. Seven places were written: Moultrie Church near St. Augustine (Wikipedia and the 2014 Register form, read in full), the Desenberg Building in Kalamazoo (Wikipedia and the Register record; the form is not digitized), the Brown & Hawkins Store in Seward (Wikipedia and the Register record), Granite Mountain and Blue Nose lookouts in Lemhi County, Idaho (Rex's fire lookout pages only; the Salmon-Challis forest's lookout page answered 403), the Mill Branch Covered Bridge on the Barlow fairgrounds in Ohio (the covered bridge society's 2016 map and Ohio's bridge inventory, both read as ArcGIS item data), and the Eldridge Hotel / Y.M.C.A. Building in Tacoma (the City of Tacoma's 2007 landmark nomination, a scan with no text layer, read by OCR of pages 1 to 12; the owner it names was not copied). Every pin was looked at on the aerial; the Barlow bridge shows as a small roofed span over the brook. Not checked: any opening hours (all are view or public), the roads to the two lookouts, whether Brown & Hawkins still trades, whether services are held at Moultrie, red brick for every place (all '?'). Hesitations: the Alaska lead named three listings; Alaska Nellie's Homestead and the Seward Depot were on the map already (the depot was nearly added twice: the first name search missed `seward-depot` in data_ak_tdwn.py, and dupes.py caught it), so only the store was added and the lead closed on it. The Granite Mountain / Blue Nose lead closed on Blue Nose; both were added. The Kilauea plantation houses were dropped as houses of ordinary size on a residential road with nothing saying visitors are welcome. The Eli Morse sawmill foundations were dropped: private woodland in the 1980 form, no public land at the point. No picture could be chosen for Granite Mountain lookout: the one candidate with a position (6 m from the pin, "Granite Mtn..jpg") did not load in the sheet, and the rest were other Granite Mountains.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

None new: the five leads put back with `later` stay in the queue with what was read (Malone churches, Murrell's caves, the Village of Monroe district, the Butler homestead, the Homestake lookout tree).

## Tips
- page.py on `https://html.duckduckgo.com/html/?q=...` worked once as a web search and was reset by the network on the next try; Bing through page.py returned unrelated results.
- The City of Tacoma's landmark register PDF carries a link to each nomination, but the links are only in the PDF's annotations: `pypdf` (`page['/Annots']`, `/A`, `/URI`) lists them. Older nominations are scans; `pdftoppm` and `tesseract` are installed and read them.
- `photo_find.py look` on four places took about nine minutes at Commons' slow pace without a login: run it in the background.
- `grep -il "seward depot"` was run but its hit in data_ak_tdwn.py was overlooked: read every match before writing an entry.
