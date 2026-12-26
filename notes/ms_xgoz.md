# ms_xgoz: Holmes County, Mississippi: Lexington, Durant, Tchula, West and the country between
state: Mississippi
region: ms
date: 2026-12-26
places: 14
file: data_ms_xgoz.py

## What this batch is
The first research batch for Holmes County. The map already had three places there (the county courthouse, the Lexington Masonic Temple and the Little Red Schoolhouse, `eureka-masonic-college-richland-ms`). Sources: the Mississippi Department of Archives and History inventory (map layer and record pages), National Register forms, HMdb markers and a few others named in each entry. Every pin was looked at on the aerial. Stars: one 4, eight 3s, five 2s.

Not checked: nothing was visited; interiors, owners and present use for most places; church service times; street parking; whether the Castalian Springs hotel can be seen from the road and its condition since 2009; Franklin church's state since 2009; the Stagecoach Inn since 2020; the depot's restoration since 2012. Sources disagree on the Goodman school's date (1921 or about 1940). Holmes County State Park's old cabins were left out because a 2026 listing site says the park has been closed since May 2024.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First United Methodist Church, Lexington | Lexington, MS | State inventory: 1897, Gothic, red brick with a tower | Nothing but a write-up and a pin check; a good spare |
| Holmes Community College, McDaniel and Grenada Halls | Goodman, MS | State inventory: 1915 and 1916 | Present use and a pin |
| Clifton cottage | near Howard, MS | National Register form: about 1850, private house | Whether it still stands and can be seen from a road |
| Tye House | Pickens, MS | National Register form: 1838 and 1875, private house | Whether it still stands and can be seen from a road |
| Ebenezer stores | Ebenezer, MS | State inventory: about 1920 | The aerial shows only one building at the crossroads; which one stands |
| Harland Creek bridges | east of Tchula, MS | State inventory: 1927 | Bridge type; hidden under trees on the aerial |
| Tchula truss bridge and store row | Tchula, MS | State inventory | Dates and a second source |
| Emory churches | Emory, MS | State inventory: about 1886 to 1890 | Present state |
| Thornton Methodist Church | Thornton, MS | State inventory: about 1887 | Present state |

## Tips
- `tools/start.py "Town, ST"` lists places within 15 km only, so a county batch can miss places already on the map: search the data files by the county's box too.
- The state inventory's map layer (gisserver.mdah.ms.gov, Hosted/Architecture, inventoryno starting with the county code, 051 for Holmes) gives every surveyed building with a position; the record pages have photos and dates.
