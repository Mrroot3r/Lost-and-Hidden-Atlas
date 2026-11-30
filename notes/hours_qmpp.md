# hours_qmpp: hours for 24 libraries, courthouses and businesses in Indiana and Missouri
state: several (Indiana, Missouri)
region: several
date: 2026-11-29
places: 0
file: hours_qmpp.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. No church waited anywhere, so this took the non-worship places waiting in Indiana and Missouri (`tools/hours.py list "<state>"`). New York's 25 waiting are almost all working post offices and hotels, whose own pages (USPS) give the tools nothing usable, so they were left. Twenty-four places were looked up: five got hours from the page of whoever runs them, read in the session; nineteen are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Tippecanoe County Courthouse: the county's Courts page (301 Main Street, Lafayette). Open.
- Purdue Memorial Union: Purdue's PMU hours page gives only a dated two-week table, so the row says hours vary by date and gives the offices' Mon-Fri 8-5. Open.
- Warren Public Library: its own About page (123 E. Third St., Warren). Open.
- West Lebanon-Pike Township Public Library: its own home page (200 N. High Street). Open.
- Kelly's Westport Inn: its own site (500 Westport Road); the page words its hours loosely. Open.

## Closed, sold or changed
- Johnson County Courthouse, Warrensburg: the county's site (jocomo.gov) says the courthouse is closed for remodelling, with temporary offices at 301 W. Market Street. The place's access line should say so.
- Rieger Hotel, Kansas City: therieger.com is a parked domain; a Kansas City Magazine article says The Rieger closed in the pandemic and The Wise Guy, an Italian tavern (thewiseguykc.com, not opened), opened in the building in April 2024. The place text needs updating.
- Loose Mansion: its own site offers only booked tours for event clients; no public hours.
- Wabash Station No. 2, Excelsior Springs: no page of "The Dairy" found; one directory names a "Wabash BBQ" there, so which business is in the depot now is not checked (left waiting, not recorded).

## Pages that would not open
Most small Indiana library sites (*.lib.in.us and the like) reset the shell's connection, and the web fetch tool either could not read their robots.txt or would not open an address no search had returned. These libraries do have their own sites (the Indiana State Library's 2026 directory lists them); a session with better reach could fill them in: Clinton, Seymour (myjclibrary.org), Salem, Union City (its home page shows only old pandemic-era hours), Princeton, Roann (the directory gives 245 South Chippewa Street, not 240 South Chippewa Road: check the place's address), Orleans, Owensville, Roachdale, Pierceton, Shoals (the library moved out temporarily in 2025 for an addition; whether it is back was not checked), Van Buren.
Missouri: Fayette and Albany Carnegie libraries and the St. George Hotel, Weston, had no own page found in two searches (guessed addresses would not connect).
Linton's Carnegie Heritage and Arts Center: no own page found; the city's facilities page returned 404.

Left waiting, not looked up far enough to record: Rising Sun veterans museum, Woody's Library Restaurant (Carmel), Carnegie's (Greenfield; a Toast ordering page exists, not opened), Higginsville depot museum, the Wabash depot.

## Tips for the next session
- .gov and .edu pages read fine with `tools/hours.py page`; most small-town library and business sites do not, from the cloud shell.
- A web search restricted to the library's own domain puts its pages in reach of the web fetch tool, but several still fail on robots.txt.
