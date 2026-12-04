# leads_qbwj: Leads finished: Belmont NY, Seattle, the St. Croix and Opelousas
state: Louisiana, Minnesota, New York, Washington
region: la, mn, wa, wny
date: 2026-12-04
places: 4
file: data_leads_qbwj.py

## What this batch is
A scheduled leads session: twelve leads from `tools/leadq.py next 12`, all settled. Outcomes: 4 added, 1 onmap, 2 gone, 0 dropped, 5 nosource, 0 later.
Added: the Belmont Literary and Historical Society Free Library (Belmont, NY), the Pioneer Building (Seattle), the Soo Line High Bridge (Arcola High Bridge, on the St. Croix) and the Opelousas Historic District (courthouse square). Sources were Wikipedia read as raw text, the Park Service's Register record (`form.py`; the Belmont form is not digitized), the Saint Croix National Scenic Riverway's blog page and the Stillwater Public Library's page on the bridge, read with `page.py`. Pins are Wikipedia's or OpenStreetMap's coordinates, each looked at on the aerial; none was moved. Not checked: the Belmont library's own page and hours (none found), parking at all four, whether trains still use the Soo Line bridge, who runs the Arcola Bluffs day-use area, and red brick at Belmont and Opelousas (left '?'). The Soo Line bridge is `conf='mixed'` because the sources give 1909, 1910 and June 1911 for its building.
Closed without a place: St. Croix Cotton Mill site (on the map already); the Electric Pavilion, Galveston (burned 1883) and Akron's first YMCA building (razed for the Mayflower Hotel), both gone; and nosource for the Tioronda Hat Works ruins (demolished about 2011 and burned on developer land; nothing says what is left or that it can be seen from the park), Davenport's 1923 Masonic Temple at Seventh and Main (Clausen & Kruse; nothing read says whether it stands), the Philadelphia Home for Incurables at 48th and Woodland (now Inglis House; nothing read says whether the old building stands), the Philadelphia "Scottish Rite" and the Louisville "normal school" from videos (no way to tell which building is meant).
Where I hesitated: Tioronda (nosource rather than gone, since Scenic Hudson still speaks of ruins); the Home for Incurables (the Library Company of Philadelphia page answered 403 and Inglis's news page is drawn by script, but other pages were read, so it was closed as nosource).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Masonic Temple (1923) | Seventh and Main streets, Davenport, IA | Clausen & Kruse; nearly finished July 1923, opened November 1923 (Davenport Public Library Special Collections blog) | Whether it stands, its exact spot and present owner |
| Philadelphia Home for Incurables (old building) | 48th Street and Woodland Avenue, Philadelphia, PA | Founded 1877 by Caroline Inglis, now Inglis House; on five acres at 48th and Woodland (Penn collaborative history page) | Whether the old building stands; the Library Company page answered 403 |

## Tips
- The Belmont, NY library has no page of its own that a search finds; results go to Belmont, New Hampshire's library (belmontpubliclibrary.org), which is a different place.
- The oscarwildeinamerica.org pages now redirect to oscarwilde.us, which `page.py` reads.
