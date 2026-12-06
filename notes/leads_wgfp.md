# leads_wgfp: Leads: Commerce Trust in Kansas City, the Tavern at Eufaula, the Block Barn at Cuba, Lowell's Masonic Temple
state: Alabama, Massachusetts, Missouri, New York
region: al, kcmo, nshore, wny
date: 2026-12-06
places: 4
file: data_leads_wgfp.py

## What this batch is
A leads session from the queue (`leadq.py next 12`). Of the twelve leads handed out, eleven were settled: 4 added, 2 on the map already, 3 gone, 0 dropped, 2 nosource, 0 later. The twelfth, the LiDAR walled-farm candidate msf4 in Monroe State Forest (key L42af3a93ba), needs the Greylock sheet read with the LiDAR tool and was not touched; it stays in the queue.

- Added: the Commerce Trust Building (National Bank of Commerce Building) at 922 Walnut in Kansas City, from the 2015 Register form for the Commerce Trust Company Historic District, Wikipedia and Clio; the Tavern at Eufaula, from the 1970 Register form, Wikipedia, two HMdb markers and an Alabama Pioneers page; the McKinney Stables (Block Barn) at Cuba, New York, from the Register record (the form is not digitised), Wikipedia and a page about the barn; the Masonic Temple at 79 Dutton Street in Lowell, from the Doors Open Lowell 2024 sheet.
- On the map already: Star of the Sea Painted Church (star-of-the-sea-painted-church); Elks Lodge No. 99 / Park Plaza Hotel (park-plaza-hotel-elks-lodge-99-los-angeles).
- Gone: the Narragansett Hotel, Providence (demolished 1960, quahog.org); the Princess Theatre, Wichita (demolished 1927, Cinema Treasures); the 1859 Pennsylvania Railroad station in downtown Lancaster (closed and demolished 1929; Wikipedia and a local railroad-history blog).
- Nosource: Ball Seminary, Hoosick Falls (the 1936 state marker is the only source; nothing says whether the building stands); the Lutheran Hospital, La Crosse (the hospital became the modern Gundersen campus; the state inventory lists its nurses' home as not extant; which building the video meant cannot be told).
- Not checked: hours and current owners. The Tavern's present owner and use were not found (the 1970 form gives the Cowikee Mills Foundation), so it is view-only. The Commerce Trust Building's storey count differs between Wikipedia (15) and the Register form (16), both given. The Tavern's date: the Register gives 1836, an older account quoted by Alabama Pioneers gives 1827, both given. The Lowell sheet says 1928 and shows the temple under construction in December 1928. No build dates were recorded: no source gave a start and finish as such. Brick for the Commerce Trust Building is '?' (granite and stone faces; the district form lists brick walls but not where).
- Pins: address points looked at on the aerial; the Cuba pin moved 80 m from a shed onto the long barn. The Tavern's address point is about 600 m east of the Register's rough 1970 point; it sits on a small building on the bluff over the lake and is marked site.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `geo.py` puts 105 Riverside Drive, Eufaula, about 600 m from the Register point for the Tavern; the Register's 1970 point is given only to 30 seconds of arc and is downtown.
- The video lead "Commerce Trust Building" is listed on the Register as the National Bank of Commerce Building (99000530), now inside the Commerce Trust Company Historic District (15000772); `form.py 15000772` reads the district form, which describes it in full.
