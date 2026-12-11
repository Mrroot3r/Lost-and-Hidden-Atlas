# leads_tpcb: Leads: Smyrna, Billings, Las Vegas NM, Philadelphia, Brownsport Furnace
state: Delaware, Montana, New Mexico, Pennsylvania, Tennessee
region: de, mt, nm, pae, tn
date: 2026-12-11
places: 6
file: data_leads_tpcb.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. Outcomes: 6 added, 0 on the map, 0 gone, 0 dropped, 8 nosource, 1 later, 1 not got to. Added: the Smyrna Opera House and Old Town Hall (HMdb marker text, SAH Archipedia read with the web fetch tool, the Town of Smyrna's page), the Carpenter Paper Company warehouse in Billings (the Montana Historical Society's 2025 to 2026 listings page and a Western Montana News article; the state nomination PDF answered 404), St. Paul's Memorial Episcopal Church in Las Vegas, New Mexico (Wikipedia and the Register record), the Fidelity-Philadelphia Trust Company Building (Wikipedia and the Register record), the 1933 Philadelphia High School for Girls building, now Masterman School (Wikipedia and the Register record), and Brownsport Furnace in Decatur County, Tennessee (Decatur County's attractions page, which says the county parks department looks after the stack and that it is open to the public; HMdb's state marker). Not checked: any interior; hours for the Smyrna Opera House (the town points to its events calendar, so `hours='?'`); whether St. Paul's still holds services; the Carpenter Paper building's present use; parking at Brownsport (the county page's trailhead sentence belongs to Carroll Cabin Barrens, about 6 km away, not to the furnace). Brownsport's start is given both ways (the 1830s on the county page, 1848 on the state marker), `conf='mixed'`; Smyrna's stage wing is 1886 (Archipedia) or 1887 (the town), also mixed. Brick was settled from Commons pictures for the Billings warehouse and the Masterman building (both red); Smyrna and Brownsport stay `?`.

Leads closed nosource, and why I hesitated where I did:
- William S. Greene School, Fall River: no source gave the building's age or history.
- First Church of Christ, Scientist, Jackson MI: Postcard Past gives 1925, Leonard H. Field Jr., sold 2020, but no address for the building, so no pin.
- Washington Street Baptist, Lynn: still no readable history of the building.
- Parkersburg YMCA: the 1906 Eighth Street building is named in the News and Sentinel, but nothing says whether it stands.
- Fonda Tavern and Veeder Home: the markers do not say whether the houses stand.
- Camp Hygeia: the parish library blog gives the move to New Orleans in 1931 and no site.
- Drexel house and Buffalo State Teachers College: which building the video meant cannot be told.
Later: Moslah Shrine Temple, Fort Worth (txgenwebcounties.com's shrine mosque page answered 404).
Not got to: the Monroe State Forest LiDAR candidate msf4 (it needs the Greylock sheet read with the LiDAR tool).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| First Church of Christ, Scientist (1925 building) | Jackson, MI | Postcard Past: opened 1925, by Leonard H. Field Jr., classical revival, sold 2020 | The building's address |

## Tips
- Decatur County, Tennessee's attractions page (decaturcountytn.gov/?p=40) runs paragraphs together: the parking sentence after Brownsport Furnace belongs to Carroll Cabin Barrens.
- hometownbyhandlebar.com, which web search still lists for Fort Worth buildings, now serves a casino spam page.
