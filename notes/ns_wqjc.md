# ns_wqjc: Nova Scotia: mines, inns and wooden churches
state: Nova Scotia
region: ns
date: 2026-12-03
places: 14
file: data_ns_wqjc.py

## What this batch is
Fourteen places spread over the Eastern Shore (Goldenville), Cumberland County (Springhill, Fort Lawrence), Inverness County (Port Hood, Mabou), Yarmouth and Darlings Lake, the Halifax shore (Peggys Cove, Georges Island), Hants County (Falmouth, Windsor) and Lunenburg County (Rose Bay, Chester). All come from leads left by earlier Nova Scotia batches. Every text is taken from the Canadian Register of Historic Places statement for the place, read with `page.py --all -n 60000`; pins come from the ArcGIS geocoder (street addresses) or the Register list point, and each was looked at on the aerial (no LiDAR exists for Nova Scotia). Not checked: any operator's own page (so every `hours` is `?` and every interior is "not checked" unless the Register describes it), owners, parking, whether the inns (Haus Treuburg, Clockmaker's Inn, Churchill Mansion) still take guests, whether the Old Yarmouth Academy tea room is still open, the Georges Island ferry. The Mabou lighthouse pin marks only the area (see its pin note). The Springhill pin is the Miners' Museum's mapped point, about 1.4 km from the corner the Register names. Chapman House sits near the New Brunswick border, so check.py warns that its pin is just outside the coarse Nova Scotia outline; on the aerial it is on the house. Old Yarmouth Academy opened on a day the Register gives (September 10, 1832): recorded in `built_majz.py`; its frieze with triglyphs is recorded as `trig='yes'` from the Register's own words.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Jubilee United Church | Port Hood Island (Register id 15166) | 1904 Gothic Revival Methodist church, municipally registered | Island reached by water; not written up |
| Richmond Hill Farm | College Road, Windsor (Register id 6956) | c.1830 Georgian farmhouse above the Avon River, private | Not written up; view-only |
| Pictou Academy | Church and Willow streets, Pictou (Register id 14445) | National historic site; the building is gone (demolished 1932), only a cairn and plaque stand | Left out: nothing to see |
| Margaretsville "Tower" | Margaretsville (Register id 10084) | Listed only as "Tower" | The Register page returned no statement text; what it is |
| Mabou Harbour Lighthouse pin | McKeens Point, Mabou | Pin is on a small tower-shaped object at a lane end on the north shore of the harbour mouth | A person on the ground to confirm; a Commons caption says the light has operated since 1884 while the Register says 1908 |

## Tips
- historicplaces.ca place pages read fine one at a time (19 pages, 2 s apart, no resets). The page text is one long line, with the statement after the words "Statement of Significance" and the Architect and Builder fields after the character-defining list; a short script that splits there saves reading.
- `geo.py` PointAddress matches landed on the building for 11 of 14 street addresses; for a place named only by a locality (Mabou lighthouse, Springhill site) the geocoder gave an inland junction or a point 1.4 km off.
- A 5 km-wide `ortho()` render (research/mabou_wide.jpg style) is a quick way to find a harbour-mouth light that has no address; then a 700 m render to find the pale tower.
- `photo_find.py look` for 14 places took about five minutes in the background and logged in to Commons; 8 had candidates (4 got a picture, 4 were set to none because the candidates were of other places), and the tool itself recorded 6 as none.
