# lpold_mia: Oldest buildings, Michigan, part 1
state: Michigan
region: mi
date: 2026-12-23
places: 26
file: data_lpold_mia.py

## What this batch is
Twenty-six places from Wikipedia's "List of the oldest buildings in Michigan", part 1: three on Mackinac Island, two in Sault Ste. Marie, four in Detroit, three in and near Holland and Dearborn, and the rest across the Lower Peninsula. Each was read in its Wikipedia article (Sharon Mills and the Calkins Law Office have none) and most in a second source: the National Register record, the full Register form for the Wing-Allore House, SAH Archipedia, a state marker's text, or the page of whoever runs the place. The list's date and the best-supported one differ for St. Augustine (parish 1843, church 1895), Pillar Church (log church 1847, this one begun 1854) and Cobblestone Farm (wing 1835, stone house 1844), and each entry says so. Every pin was looked at on the aerial. Not checked: interiors of private houses; brick or its colour at the McGulpin House, Trowbridge House, land office, Ladies' Literary Club (brick, colour not stated), Sharon Mills and Calkins office; opening hours where the entry gives none; which of two neighbouring roofs in Sault Ste. Marie is the Johnston House (the winged one was taken as Elmwood from its description, although OpenStreetMap gives it the Johnston name).

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Sheldon Inn | Canton, Michigan | gone, 2021: Wikipedia says it was demolished in January 2021 for a parking lot | nothing to see |
| Funke-Bregger Livery | Bangor, Michigan | the list says 1830, a former stagecoach livery | any source about the building; one search found none |

## Tips
- Nearly all 1970s and 1980s Michigan Register forms are placeholders on NPGallery; only the Wing-Allore House form (2014) opened. The state marker texts (dnr.state.mi.us PDFs, HMDB) and SAH Archipedia are read with the web fetch tool, not the shell.
- To tell neighbouring roofs apart, ask Esri's copy of OpenStreetMap for the whole building outline and take its middle: osmnear.py prints only one corner, up to 20 m off.
- The Rogers Mansion in Wyoming is on the list twice under two names; it is in Michigan, part 2.
