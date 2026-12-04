# az_mfpc: Arizona: bridges, ranger cabins, courthouse, church, hotel and store
state: Arizona
region: az
date: 2026-12-04
places: 11
file: data_az_mfpc.py

## What this batch is
Eleven places in Coconino, Pinal and Gila counties, chosen to scatter across northern, central and southern Arizona: four bridges and ranger cabins on the Colorado Plateau, a territorial courthouse, a church, a hotel, a store and a research house. Facts come from Wikipedia (read with wiki_raw.py), the Park Service records and forms (form.py), Arizona State Parks' McFarland page and the Hotel Magma site. Three forms (Navajo Bridge, Magma Hotel, Tonto Natural Bridge Lodge) are photo sheets only and were not used for facts. Not checked: hours and parking for most places (Museum of Casa Grande's site would not open from the shell), who owns the Cameron, Navajo and Canyon Diablo bridges today, whether the Gila Pueblo building can be visited, whether the Perkins Store museum still opens, brick colour where a source says only "brick". Pins: the Park Service coordinate for the First Florence Courthouse fell in an empty field (the courthouse is McFarland State Historic Park) and the one for the Gila Valley Bank fell on houses; both were moved and marked site level. The Hull Cabin pin is area level: Commons photos of the cabin are geotagged about 600 m from it. Hotel Magma's own hours were not on its page.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ash Fork Steel Dam | Ash Fork, AZ (35.22533, -111.41575) | National Register 76000373, built 1898 by the Santa Fe Railroad; the form is photo sheets only | A source describing it and whether it still stands |
| Walnut Canyon Dam | Flagstaff, AZ (35.16599, -111.47568) | National Register 79000417, 1885 to 1898; form is photo sheets only | A source describing it |
| Tonto Natural Bridge Lodge | Payson, AZ (34.32233, -111.45374) | National Register 86001558, built 1925 to 1926; form is photo sheets only | A source for the building and its current use |
| Pinal and Coconino Register listings (about 200 not yet on the Atlas) | Casa Grande, Florence, Flagstaff and Globe | Whole historic districts of houses, e.g. Casa Grande 85000879 to 85000900, Flagstaff 86000897 to 86000913 | Pick the best buildings; most are ordinary houses |

## Tips
- Several Arizona Register forms (1970s and 80s) are photograph sheets with no description at all: form.py reports them as read. Wikipedia is the better source there.
- The Wikipedia Register coordinates for older Pinal County listings can be far off (the Florence courthouse, the Globe bank): check the pin before trusting them. For Globe, tools/geo.py found the street address correctly.
- Hull Cabin and other Kaibab National Forest places have Forest Service captions on Wikimedia Commons that state access (rental program); page.py reads Commons file pages.
- The gaps list named Lonely Dell Ranch and Hopi House as missing though they are on the Atlas under other ids: check data files with grep before writing.
