# leads_wrya: Leads: Austin Dam, Lewis Mill, Dallas Power and Light, Salt Sulphur Springs, Mackay gate lodge, Wichita VA
state: Kansas, Maryland, New York, Pennsylvania, Texas, West Virginia
region: ks, md, nyc, paw, tx, wv
date: 2026-12-10
places: 6
file: data_leads_wrya.py

## What this batch is
A scheduled leads session (PROMPTS.md job 3): sixteen leads from `tools/leadq.py next 16`. Outcomes: 6 added, 3 onmap, 3 gone, 3 nosource, 1 later, 0 not reached.

Added: the Austin Dam ruins in Austin Dam Memorial Park, Potter County, Pennsylvania (Wikipedia, the dam safety officials' case study, Pennsylvania Wilds, Visit Potter-Tioga; dates May to November 1909 from the case study, which the tool marks fast); the Lewis Mill at 3205 Poffenberger Road near Jefferson, Maryland (Wikipedia, Maryland Historical Trust; view only, since whether the pottery still trades was not confirmed); the Dallas Power and Light Building (City of Dallas landmark page read with the web fetch tool, as the shell cannot reach dallas.gov; the Dallas Downtown Historic District Register form for architect, contractors, dates, buff brick); the old Salt Sulphur Springs resort near Union, West Virginia (Wikipedia, e-WV, WV Living, HMdb; the Register form at wvculture.org is a scan with no text layer and was not read); the Mackay Estate Gate Lodge at East Hills, New York (Wikipedia, Roslyn Landmark Society; village-owned, view from Harbor Hill Road); the 1932 Wichita Veterans Administration Hospital (Park Service record and the Kansas Historical Society's copy of the nomination; red brick from the Commons photograph chosen for the place).

Onmap: Denver's 1910 library (denver-central-carnegie-library-co), Sweetwater Dam (sweetwater-dam-bonita), the Mutual Ice Company Building (mutual-ice-company-building-westport-kc, 218 m from the lead's point but the same building by name). Gone: Erie's 1888 federal building (demolished for the 1938 courthouse, Wikipedia), the Hollenbeck Hotel in Los Angeles (demolished February 1932, PCAD), Port Watson in Cortland (only the 1988 roadside marker). Nosource: the Central Street bridge in Southbridge, St. Barnabas Hospital in Portland, Maine, and the Beacon Building in Wichita. Later: the Elks Temple in Kalamazoo (the Kalamazoo Public Library's building pages answered 403).

Not checked: nothing on the ground; parking at Austin Dam (none mapped in OpenStreetMap); the Austin Dam Memorial Association's own page; present use of the Dallas building and the Lewis Mill; whether the Mackay gate lodge restoration is finished; red brick at the Lewis Mill (the Historical Trust says brick, not its colour) and at Salt Sulphur Springs (two brick cottages remain, colour not read). The Salt Sulphur Springs pin is the HMdb marker position by a group of buildings on U.S. 219; which one is the hotel was not settled from the aerial. The Wichita VA pin marks the campus.

Where I hesitated: Port Watson could have been a marker entry, but nothing of the port is left to see, so it was closed as gone. The Mackay lead covered two buildings; the dairyman's cottage is a private house with no source on a view from the road, so only the gate lodge was added. The Dallas tower is zigzag moderne (Art Deco), not modernist, so it was kept. The Southbridge lead had only a postcard title; the town survey report there answered 404.

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mackay Estate Dairyman's Cottage | East Hills, NY (40.80056, -73.62556) | Warren and Wetmore, about 1902, frame over a brick first floor; privately owned (Wikipedia, Roslyn Landmark Society) | Whether it can be seen from a public road |

## Tips
- dallas.gov cannot be reached from the shell; the web fetch tool read the landmark page.
- The Dallas Downtown Historic District form (04000894) is 1.6 million characters with doubled words from OCR; `tr '\n' ' ' | grep -o` on research/forms/04000894.txt with a building's address finds its entry fast.
- The Kansas Historical Society's nomination PDFs read in full with `page.py`, unlike many npgallery scans.
