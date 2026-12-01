# nv_qmtc: Nevada: Carson City and a first scatter
state: Nevada
region: nv
date: 2026-12-01
places: 9
file: data_nv_qmtc.py

## What this batch is
Nine places: seven in Carson City (Governor's Mansion, Brougher Mansion, St. Peter's Episcopal, the Carson Brewing Company building, Kitzmeyer Furniture Factory, Ormsby-Rosser House, Stewart Indian School) and two in Clark County (Walking Box Ranch near Searchlight, Tule Springs Ranch in Las Vegas). Sources: the Park Service record and form for each listing (tools/form.py), Wikipedia as raw text, the Stewart Indian School's page, the Diocese of Nevada church list, BLM and City of Las Vegas pages (through web search results), and the address geocoder for pins. Not checked: interiors, who uses the Brougher, Kitzmeyer and Ormsby-Rosser buildings now, the Brewery Arts Center's own hours (its site would not open; hours left "?"), Tule Springs hours, whether Walking Box tours are running (BLM pages disagree), the Governor's Mansion tour schedule. The Park Service's and Wikipedia's coordinates for Brougher Mansion (400 m off) and Kitzmeyer (about 900 m off) were wrong: pins come from address lookups and sit on buildings on the aerial. Wikipedia and the Register say 1864 for the brewery building; a Carson Now history says 1865 by John Wagner; both are in the entry. Kitzmeyer's photo was set from Commons (picked by name; the Wikipedia article had none). No LiDAR check (town and open-desert pins).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Nye Mansion (Gov. James W. Nye) | 108 N. Minnesota St, Carson City (Register 75002128) | 1860s house; form read, altered | Current use and access |
| Lakeview House | US 395 at Washoe Lake, Carson City (78003211), 1873 | Water company supervisor's house beside the V&T line | Owner and a public viewing point |
| Old Winters Ranch / Winters Mansion | US 395, Washoe City (74001150), 1862-1864 Gothic Revival | Register form read | Owner and access: sources disagree on whether the county owns it; hmdb and Archipedia pages returned 403 |
| Raycraft Ranch | US 395 north of Carson City (76002243) | First airplane flight in Nevada, June 23, 1910 | What stands there and where |
| Old Boulder City Hospital | Boulder City (82003211) | Demolished in late 2015 (Wikipedia) | Nothing: gone |

## Tips
- page.py could not reach many Nevada sites (nvgovernorsmansion.com, breweryartscenter.org, hmdb.org 403, SAH Archipedia 403); the web fetch tool read stewartindianschool.com, and web search results carried hours for the rest.
- Wikipedia's coordinates for Carson City Register listings can be hundreds of metres off along Carson Street; use tools/geo.py on the street address.
- The county lists thin out quickly: Carson City still has about 15 listings left (Sadler, Cavell, Sears-Ferris, Bank Saloon, Adams, Spence, Smaill, Leport-Toupin, Foreman-Roberts houses) and Washoe's rural ranches (Peavine, Frey, Patrick) are unread.
