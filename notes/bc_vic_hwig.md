# bc_vic_hwig: Victoria, British Columbia: buildings from a video
state: British Columbia
region: bc
date: 2026-11-29
places: 13
file: data_bc_vic_hwig.py

## What this batch is
Thirteen places in Victoria and Saanich, worked from the names in one video about the city's old buildings (record: `source/videos/20220620_re-SgHUyxuc.md`; 28 names: 13 added, 2 already on the Atlas, 3 gone, 6 not checked, 4 other). The video was a tip only. Added: St. Andrew's Presbyterian Church, the Bay Street Armoury, the Royal Theatre, Victoria's Chinatown, Christ Church Cathedral, Victoria City Hall, the Empress Hotel, the Parliament Buildings, the Pemberton Memorial Operating Room at the Royal Jubilee Hospital, the Carnegie Library, the Metropolitan Methodist Church (Victoria Conservatory of Music), the Provincial Normal School (Young Building) and the Glenshiel. Facts from the Canadian Register statements (historicplaces.ca, read with `page.py --all -n 60000`), the Parks Canada directory (Chinatown), Wikipedia and the Victoria Heritage Foundation (the Glenshiel). Hours from the Legislative Assembly, Christ Church Cathedral, St. Andrew's and the City of Victoria's own pages. Not checked: anything on the ground; hours of the Royal Theatre (its site is drawn by script) and the Empress; whether the Carnegie Library, the Conservatory, the Normal School or the operating room let visitors in; parking downtown (street and paid lots, not named); the colour of the brick on the Armoury, the Royal Theatre, City Hall, the Empress, Chinatown and Christ Church (left `?`). City Hall's completion is 1890 in the Parks Canada statement and 1891 in the city's, so it is `conf='mixed'` with both.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Odd Fellows Hall, Douglas Street | 1313 or 1315 Douglas Street, Victoria, BC | A city heritage property, cornerstone 1879 (a UVic student page); sources give 1878 and 1879 and two street numbers | A Register statement or the city's heritage record to settle the address and date |
| Odd Fellows Hall, Fort Street | 500 Fort Street, Victoria, BC | Register: 1862, a storey added in 1865 by Richard Lewis, part of the 1860s Commercial Row (search result summary only) | Read the Register page (historicplaces.ca id 14789) and the present use |
| Government House grounds | 1401 Rockland Avenue, Victoria, BC (48.41846, -123.34243) | Wikipedia: the house of 1957 to 1959 replaced one of 1903 that burned; the grounds are a tourist attraction | The grounds' opening hours from the Lieutenant Governor's page; whether the 1959 Tudor Revival house is wanted |

## Tips
- historicplaces.ca's search page (`results-resultats.aspx?Keyword=...`) returned no place ids to curl this time; a web search limited to historicplaces.ca, or the `CRHP|id|` templates on Wikipedia's list of national historic sites, gave the ids.
- On that Wikipedia list Victoria City Hall and Victoria's Chinatown both carry id 7548 (City Hall's); Chinatown's statement is in the Parks Canada directory, `pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=852`, which `page.py` read in full.
- The geocoder's point for 3100 Foul Bay Road (Camosun College) was 350 m from the Young Building; `photo_find.py look` gave it away (every named photograph 348 m off) and `nom.py "Young Building, Saanich, British Columbia"` put it on the building.
- The geocoder put 930 Burdett Avenue and 721 Government Street on the lawns in front of Christ Church Cathedral and the Empress; both moved onto the roofs.
