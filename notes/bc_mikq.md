# bc_mikq: Vancouver: buildings from a video walk-through
state: British Columbia
region: bc
date: 2026-11-28
places: 15
file: data_bc_mikq.py

## What this batch is
Fifteen places in Vancouver, worked from the names in one video about the city's old buildings (record: `source/videos/20220912_eXiY6hlprig.md`; 34 names, 15 added, 6 gone, 1 not found, 8 not checked, 4 other). The video was a tip only. Added: Holy Rosary Cathedral, the former Law Courts (Vancouver Art Gallery), the Orpheum, the Dominion Building, the Sun Tower, the Carnegie Centre, the Vancouver Club, Waterfront Station, the Hotel Vancouver, Gastown, the Burrard Bridge, the Stanley Park Seawall, the 1912 block of St. Paul's Hospital, Chalmers Presbyterian Church (now Holy Trinity) and the Provincial Normal School (now in City Square). Facts come from Canadian Register statements read with curl and `page.py` (historicplaces.ca; their coordinates were used for six pins), Wikipedia (`wiki_raw.py`) and the Vancouver Heritage Foundation's Heritage Site Finder. Hours come from the cathedral's and the Art Gallery's own pages. Not checked: hours for the Orpheum, Carnegie Centre, Waterfront Station, Hotel Vancouver and City Square; services at Holy Trinity (its site gave 404); parking everywhere; red brick for seven places whose sources give no colour; nothing on the ground. Pins: the Normal School was moved off Cambie Street onto the eastern of two old school buildings in City Square, and which of the two is the Normal School was not settled. St. Paul's and the Law Courts are `site`, and the Seawall is `area`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mount Pleasant Baptist Church | Vancouver, BC (Mount Pleasant) | The Heritage Site Finder page for First Baptist says the two churches went up at the same time with similar stone towers | Whether it still stands, and its address; the City archives page for it answered 403 |
| Merchants Bank, Odd Fellows hall, Masonic hall, Mount Pleasant School | Vancouver, BC | Named in the video only | Not looked up |

## Tips
- historicplaces.ca's search page fills its results by script, but its raw HTML still holds the `place-lieu.aspx?id=` numbers of the hits. Fetch each id with curl: the name and address are the two lines after the first `-->`, and the coordinates are in the `Latitude`/`Longitude` meta tags.
- vancouver.ca and vpl.ca answer 403 to the shell; heritagesitefinder.ca (Vancouver Heritage Foundation) reads in full with `page.py`.
