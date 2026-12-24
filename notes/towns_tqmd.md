# towns_tqmd: Five New Hampshire village centres: East Derry, Goffstown, Hollis, Dublin, New Ipswich
state: New Hampshire
region: nhs
date: 2026-12-24
places: 5
file: data_towns_tqmd.py

## What this batch is
Five old village centres, each one place of the kind town, from the National Register districts the Atlas lacked in New Hampshire (`gaps.py nh --districts` showed 83, 54 of them town centres; the first 12 were read). Each entry rests on the Park Service nomination for the district (`form.py`) and on the Wikipedia article read as raw text (`wiki_raw.py`). Sources used: East Derry Historic District (82004991), Goffstown Main Street Historic District (07000153), Hollis Village Historic District (01000204), Dublin Village Historic District (83004019), New Ipswich Center Village Historic District (91001173). The first draw of ground was the Northwest Territories, which has no Register list, so the claim was released and New Hampshire drawn.

Not checked: nothing on the ground; no opening hours (the library, town halls, churches, Barrett House museum and Dublin Historical Society are named as keeping their own hours); parking (mapped lots exist but their owners were not found, so no `th=` was given and the entries say parking was not checked); red brick (`'?'` for all five: the sources say brick for the Derry Bank, Taylor Library and Goffstown library but give no colour). No second local source (historical society or walking tour) was read for any town; Historic New England's page for Barrett House was not opened. Hollis Town Hall is dated 1886 in the nomination's list and 1887 in its text; the entry gives both. Pins are on the aerial and marked `area`; East Derry, Hollis and New Ipswich were moved from the Park Service centroid onto the village street or square.

Set aside: Jaffrey Center (75000122) as onatlas, since `jaffrey-center-meetinghouse` already holds its Old Meeting House, Little Red Schoolhouse and Melville Academy. Centre Harbor (83001126) was looked at and left: its nomination text is only a photo form and no fuller source was read.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Centre Harbor Village Historic District | Centre Harbor, NH (43.7005, -71.4623) | Park Service record: Main and Plymouth Streets, Greek Revival, Classical Revival and Late Victorian buildings, 1800 to 1922 | The nomination text on file is only a photo sheet; a town or historical society source is needed |
| Lower Village District, Claremont | Claremont, NH (43.3747, -72.3434) | Park Service listing 78003455, 20 buildings | Not read |
| Exeter Waterfront Commercial Historic District | Exeter, NH (42.9828, -70.9458) | Park Service listing 80000299, 66 buildings; Atlas has a place 0.2 km away | Check that it is not the same ground as an entry already there |

## Tips
- `parking.py` gave mapped lots with no owner in most village centres; a town's own page or the aerial would be needed before using one as `th=`.
- The Park Service centroid for a district can fall in a field or beside the road (East Derry, Hollis, New Ipswich): check the pin on the aerial, as the tool says.
- `dupes.py` run by hand on five ids took longer than two minutes here; `check.py` runs the same test and finished.
