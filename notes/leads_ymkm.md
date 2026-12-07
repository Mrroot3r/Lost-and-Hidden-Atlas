# leads_ymkm: Leads settled (December 7, 2026)
state: District of Columbia, Pennsylvania, Vermont
region: dc, pane, vt
date: 2026-12-07
places: 4
file: data_leads_ymkm.py

## What this batch is
Twelve leads from the queue (`leadq.py next 12`), all settled: 4 added, 0 onmap, 4 gone, 1 dropped, 3 nosource, 0 later. Added: the Equinox House at Manchester, Vermont (Register form 72000107 read in full, the resort's own site for its present use); the Herbert C. Hoover Building in Washington (Wikipedia, the Park Service's White House Visitor Center page); the Wetzell-Archbold Farmstead in Washington (Register record, Wikipedia, Glover Park History, which says the house survives); and the Charles Baber Cemetery gatehouse in Pottsville (Wikipedia and SAH Archipedia, read with the web fetch tool). Gone: Murphy's Hotel, Richmond (deconstructed 2007), the Temple (Philharmonic) Auditorium, Los Angeles (demolished 1985, losangelestheatres.blogspot.com), the K Street School, Fresno (razed by the 1930s, PCAD), and the State National Bank Building, Oklahoma City (the Hales Building, imploded 1979: OHS Hillerman map and Clio). Dropped: the Zita Boudreault lime kiln, PEI (private land, left out on purpose by its own row). Nosource: the Shafer Round Barn (no barn on the aerial at its Register address, and nothing read says it was demolished), the Third German Presbyterian Church, Newark (an 1897 county history gives its 1883 site at Hamburg Place and Ann Street; nothing on whether it stands), and the Commonwealth Bank building, Dallas (which building is meant could not be told).
Not checked: the White House Visitor Center's hours (the Park Service hours page gave none), visiting hours for the Baber cemetery (no page of its own found), the Baber gatehouse's exact spot (pin is the Market and 14th intersection, prec area) and its brick, and how much of the Equinox interior the 1972 form describes survives. No place was visited.
Hesitations: the Hoover Building is a 1932 federal block, but Classical Revival with a Doric colonnade, not modernist, so it was added. The Wetzell-Archbold pin falls in National Capital Parks land on the federal map, beside a park; the address is a private home and the entry is view-only.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Third German Presbyterian Church | Hamburg Place (Wilson Ave) and Ann St, Newark, NJ | Essex County, N.J., Illustrated (1897): church of 1883, parsonage 1884, lecture room 1891-1895 | Whether the building stands and what it is now |
| Shafer Round Barn | 1600 S. Powder House Rd, Sioux Falls, SD | Register 95001470: 1920 hollow clay tile round barn, 1919 silo | A source on its demolition; the aerial round the address shows none |

## Tips
- `leadq.py done` refuses a reason that contains "500 m" (or 403, 404 and the like next to a unit): lookrule reads it as an HTTP error. Write "half a kilometre".
- The okhistory.org Hillerman Map Project pages name the original names of downtown Oklahoma City buildings; it tied "State National Bank" to the Hales Building.
