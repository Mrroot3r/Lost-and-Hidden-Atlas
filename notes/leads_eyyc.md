# leads_eyyc: Leads settled: Schulenburg, Tonto Natural Bridge, San Diego, West Yellowstone, Yankton, Montreal, New Haven
state: Arizona, California, Connecticut, Montana, Quebec, South Dakota, Texas
region: az, ca, ctsw, mt, qc, sd, tx
date: 2026-12-06
places: 8
file: data_leads_eyyc.py

## What this batch is
A scheduled leads session settled twelve leads from the queue (`tools/leadq.py next 12`): **7 added** (8 places: the West Yellowstone lead also gave the Kennedy Building, next door to the Madison Hotel), **0 onmap, 1 gone, 0 dropped, 4 nosource, 0 later**. Added: Sengelmann Hall at Schulenburg (Texas Historical Commission copy of the Register form, National Trust story); Goodfellow Lodge at Tonto Natural Bridge (Arizona State Parks' history, lodge, tour and facility pages, which give the hours and fee); Old City Hall in San Diego (City of San Diego digital archives, Wikipedia's Gaslamp list); the Madison Hotel and the Kennedy Building at West Yellowstone (Register forms, Historic Montana, the hotel's own site); the Excelsior Flour Mill at Yankton (Register record, South Dakota Magazine 2011, Commons photographs that show the 1872 datestone); the Bell Telephone Building in Montreal (Wikipedia, imtl.org); and the Hotel Duncan in New Haven (Chapel Street district Register form, New Haven Independent 2017 and 2019). Gone: Hotel Superior, Superior, Wisconsin (burned June 18, 1940: Wisconsin Historical Society postcard record). Nosource: Bridgeport Hospital's 1884 building (no source says whether it survives), the Knights of Columbus building "Terre Haute" from the Paducah video (cannot tell which building), Becker's Lock on the Champlain Canal (one index line; houses on the aerial), and the Pueblo County poor farm (no source at all). No page failed in a way that left a lead open.

Not checked: whether Sengelmann Hall, the Excelsior mill's tavern and the Kennedy Building are open now (no owner pages found; all three are `view`); the Madison Hotel's season and the Hotel Duncan's present brand name (it reopened in 2019 as the Graduate New Haven); the Tonto pin sits on a large building by the lower parking loop that was not otherwise confirmed to be the lodge (`site`); the Bell building's pin is Wikipedia's (`site`); the Excelsior pin is the Register list point on the group of buildings (`site`). Red brick: Sengelmann yes (form), Excelsior some/mixed (Commons photograph), Old City Hall no/painted (Commons photograph: painted pale grey, though the city calls it brick), the two West Yellowstone log buildings no; Tonto, Bell and Duncan `?`. The Union Pacific water tower named in the West Yellowstone lead was not researched. No build dates were recorded: no source gave a start and a finish.

Hesitations: the Bell Telephone Building rests on a short Wikipedia article and imtl.org; it is kept because both agree on the dates, height and use, and no architect was recorded because imtl.org's credit ("Ernest Isabell Barott & Blackader") is garbled. Sengelmann Hall's builder "Bohlmann" is known only by surname from oral tradition, so it was left out of `builder`.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Union Pacific water tower | West Yellowstone, MT (near 44.6582, -111.1007) | Named in an earlier note beside the Madison Hotel and Kennedy Building | Any source on the tower itself |

## Tips
- `facts.py set` stops the whole `&&` chain on one short "how it is known" ("Wikipedia" alone is refused): give the source and its words every time.
- Arizona State Parks pages read cleanly with `page.py`; the hours sit in the kept copy under "CURRENT HOURS" and are cut from the `-g` output, so read the kept page for them.
