# lpnhl_bosb: National Historic Landmarks, Boston, M to U
state: Massachusetts
region: bos
date: 2026-12-22
places: 20
file: data_lpnhl_bosb.py

## What this batch is
Twenty National Historic Landmarks in Boston, Massachusetts, the second half of the state list (William C. Nell House to Union Oyster House). Read from the Wikipedia articles, the National Register and Landmark forms, and the pages of the museums, churches and the orchestra that run the open ones. The pins are on the building outlines OpenStreetMap has for each address, moved to the middle of the roof and looked at on the state's 2023 leaf-off aerial; the Charles Sumner and Pierce-Hichborn houses are on the state's own address points. The Massachusetts State House was left out because it is already on the map. Dates of building for six places and wall materials for seventeen are in the two short lists that go with it. Not checked: the hours of the Union Oyster House (its page shows no times that could be read), which of two parish pages is right about services at Old West Church, how current St. Paul's service times are (the page has no date), what siding the Trotter House has now, and the insides of the private houses. No source read names the peg blocks or grooved blocks of a Doric eave on any of them. Red brick was marked only where a source says red.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips
- The state's address points (MassGIS Master Address Points) answer the shell and settle a house number in a dense row where OpenStreetMap has none; Hancock Street on Beacon Hill was one.
- `tools/osmnear.py` prints a corner of a building's outline, not its middle: on city blocks move the pin to the middle before looking at the aerial.
- The Landmark forms for Old West Church (70000691) and St. Paul's (70000730) gave no text through `tools/form.py`; the Park Service's `NHLS/<number>_text` address had it.
- The Pierce-Hichborn House is "closed until further notice" on the Paul Revere House hours page; look again for an opening date.
