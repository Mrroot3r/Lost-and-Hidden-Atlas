# on_mzrk: Ontario: more National Historic Sites
state: Ontario
region: on
date: 2026-12-01
places: 12
file: data_on_mzrk.py

## What this batch is
Twelve National Historic Sites across Ontario, a second scatter after on_vtqe: Sir John Johnson House (Williamstown), the Smiths Falls bascule bridge, the Ridout Street Complex (London), the Nazrey AME church (Amherstburg), the Oro AME church, Ruthven Park (Cayuga), the Old Stone Church (Beaverton), the Elora drill shed, Annandale House (Tillsonburg), the Prescott and Belleville Grand Trunk stations and Wolfe Island Township Hall. The facts come from each place's historicplaces.ca statement (read with page.py). Owners, present use and hours come from web search results that quote the managing bodies' pages; those pages were not opened, and where listings disagreed both versions are in the entry. Not checked: parking (no `th=` points), whether Ridout Street, Belleville and Prescott buildings can be entered, Ruthven's brick colour, and the photo sheets were chosen mostly from file titles that name the building. Pins: two moved (Ruthven, Belleville) after looking at the aerial. The tool listed no Ontario count by county, so ground was judged from the Wikipedia list of National Historic Sites in Ontario.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Penman Textile Mill | Paris, ON (43.1976, -80.3897) | National Historic Site, 1874, first plant of Penmans (Wikipedia list) | Its Register page was not read; present state and owner |
| Forbes Textile Mill | Hespeler, Cambridge, ON (43.4275, -80.3202) | National Historic Site, 1863 (Wikipedia list) | Register page, present state, owner |
| Macdonell-Williamson House | Pointe-Fortune, ON (45.5636, -74.3832) | Stone Palladian house of 1817-1819 for John Macdonell (Register) | Whether the public can see it |
| Fort Norfolk | Turkey Point, ON | 1814-1815 British post; Register says no remains | Only a site; marker not found |
| Stratford City Hall, Finnish Labour Temple, Bethune Memorial House, Leaskdale Manse | Ontario | National Historic Sites with Wikipedia articles | Sources not finished |

## Tips
- historicplaces.ca read well one page at a time with a 3-second pause. The Wikipedia list of National Historic Sites in Ontario carries a DFHD or CRHP id for each row (CRHP is the historicplaces.ca id).
- `choose.py --thinnest` again gave Ontario, which already has 100+ places; other provinces may be thinner by the count the tool uses. Check the tool's region count.
- `photo_find.py look` takes a few minutes for five places with a Commons login; its output lists the names, which was enough to choose when the title names the building.
