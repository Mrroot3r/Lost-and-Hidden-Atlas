# leads_ewtt: Leads finished: Studebaker Building 84, South Bend; two fishermen's houses in Newfoundland
state: Indiana, Newfoundland and Labrador
region: in, nl
date: 2026-12-23
places: 3
file: data_leads_ewtt.py

## What this batch is
A scheduled leads session (`leadq.py next 16`). Of the sixteen leads handed out, fourteen were settled: 2 added (3 places), 3 on the map already, 3 gone, 0 dropped, 3 nosource, and 3 put back as later. Two were not tried and stay in the queue: the Monroe State Forest LiDAR candidate msf4 (needs the Greylock sheet read with the LiDAR tool) and the Gallatin County one-room schools (about two dozen Register listings in one row, too large for one lead slot, as the leads_geyt session also found).

Added: Studebaker Assembly Building 84 in South Bend (from Discover Indiana and the Renaissance District's own page; it stood for the lead "Studebaker wagon and car works", of which it is the largest piece left), the Jacob A. Crocker House at Trout River and the Porter House at Hibb's Cove, Newfoundland (both from the Canadian Register of Historic Places and Museums NL; both one lead, which also named Drogheda at Clarke's Beach). Sources read with `page.py`, `geo.py` and web search. Not checked: hours of the two Newfoundland museums (no page read gives them, so `hours='?'`), parking at all three, the owners' present use of Building 84, red brick at all three (`'?'`). Pins mark the site, not the exact building: the satellite picture could not tell which South Bend roof is No. 84, which Trout River house is the Crocker house, or which Hibb's Cove building is the Porter House. The South Bend picture is a 1988 photograph at the old Studebaker plant 70 m from the pin; whether it shows No. 84 itself was not settled.

Outcomes: on the map already: Children's Museum of Rock County (first-national-bank-janesville), the Ward feed mill district in Bath (ward-feed-mill-bath), the old Hartley County jail (described in hartley-county-courthouse-channing). Gone: the 1891 Los Angeles County Courthouse (PCAD: razed by the WPA January to May 1936 after the 1933 earthquake), Hotel Cliff in Oak Cliff (Flashback Dallas: the 1890 Oak Cliff Hotel building, Hotel Cliff 1904 to about 1915, razed 1945), the Sargent and Company factory in New Haven (the company's own history: its Water Street site is now the Teletrack and Maritime buildings; when it came down was not found). Nosource: Eddy fire tower (the state forest plan names it, no history), the Schwendeman covered bridge (nothing to see on the satellite picture through the trees), the bricks at 761 Madison Avenue, Albany (only real-estate listings). Later: Methodist Episcopal Orphanage, Philadelphia (Library Company record 403), First Baptist Church of 1903, New Haven (ldsgenealogy 403, New Haven Building Archive 503, an npgallery asset 504), Superior's first log cabin (Wisconsin Historical Society image record 403).

Where I hesitated: closing the Hartley jail as on the map, because it has no entry of its own, only a sentence in the courthouse entry (two-storey brick jail on the south side of the grounds); the Sargent factory as gone without a demolition date; and the Newfoundland lead as added with only two of its three houses written up.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Drogheda (Valley of Hope) | Clarke's Beach, NL | Canadian Register (historicplaces.ca id 1897): one-storey house of about 1850 built by John Coveyduck, with barn, outhouse and well, still lived in by the family; Registered Heritage Structure 1997 | A position, and whether it can be seen from the road; a private home, so view only |
| Studebaker Assembly 84, brick | South Bend, IN | A 1988 Commons photograph at the old plant shows red brick factory walls | Whether that is No. 84 itself; then brick for studebaker-building-84-south-bend |

## Tips
- historicplaces.ca pages read in full with `page.py --all` and give date, builder and character-defining elements for Newfoundland heritage structures; museumsnl.ca gives the operator and phone, not hours.
- PCAD (pcad.lib.washington.edu) reads from the shell and is good for lost West Coast buildings, with demolition dates and newspaper citations.
- nhba.yale.edu (New Haven Building Archive) answered 503 for every page tried, and ldsgenealogy.com 403.
