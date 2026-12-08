# leads_fdac: Leads: Columbus Ironworks, Henderson Castle, Elgin's First Congregational, the Montague
state: Georgia, Illinois, Michigan, New York
region: ga, il, mi, nyc
date: 2026-12-08
places: 4
file: data_leads_fdac.py

## What this batch is
A scheduled leads session (PROMPTS.md job 3) handed 16 leads by `leadq.py next 16`. Outcomes: 4 added, 2 onmap, 3 gone, 1 dropped, 4 nosource, 2 later, 0 not reached.
Added: the Columbus Ironworks (Columbus, Georgia; the lead had waited on the state-line test, which now measures to the outline's edges and only warns: `check.py --where` says so), Henderson Castle (Kalamazoo), First Congregational Church (Elgin, Illinois) and The Montague, 105 Montague Street (Brooklyn Heights; the video's "Hotel Monticue", identified by Brownstoner's note of the faded "Hotel Montague" sign and the 1885 date).
Sources were read with `page.py`, `wiki_raw.py` and `form.py`: Wikipedia, the National Register record, HMdb markers, Columbus State University's archive, the castle's and the church's own sites, Brownstoner. Pins were looked at on the aerial; Henderson Castle's tile is hazed over, so it is `prec='site'`.
Not checked: the age of the Columbus Ironworks' present walls (Wikipedia and the Register say 1853; the riverwalk marker says the company rebuilt after a 1902 fire, so it is `conf='mixed'`); red brick for the Ironworks, the castle and the Montague (`'?'`); event hours at the Columbus convention centre; set tour times at Henderson Castle (its page gives none); parking everywhere. The Montague's picture is a likely one (a red Queen Anne apartment house 30 m from the pin), not certain: the Parfitts' Berkeley and Grosvenor stand a few doors away and look alike.
Onmap: the Indian Head cattle barn (`indian-head-cattle-barn`) and the Mutual Benefit Life building in Newark (`mutual-benefit-life-300-broadway-newark`).
Gone: Pureair Sanatorium (Wisconsin inventory: demolished 1987; a local blog says early 1990s), the Hotel Ansley / Dinkler Plaza in Atlanta (razed 1972), the Bijou / Regent in Jackson, Michigan (torn down 1950).
Dropped: the Kahuku Marconi station, private land behind a guarded gate with no public view found (Civil Beat, 2024).
Nosource: Meridale Farms (the marker speaks of barns that "stood" there; nothing says what is left), the Forge Masters Dwelling at Union Furnace (owner and view from the road not found), Montreal's "West School" (several schools fit the name), the Boston "YMCA 1892" (no YMCA building of that year found).
Later: Greenwood School, Shawnee (Clio refuses the shell; nothing else says whether it stands, and the aerial at 6305 Lackman Road shows townhouses), Vine Street School, Kalamazoo (kpl.gov answers 403, the MSU record 429).

Hesitations: the Montague identification rests on the video name plus Brownstoner, which fits well; the Forge Masters Dwelling could become a view-only entry if anyone finds who owns it and where the house stands on the lot.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Berkeley and Grosvenor apartments | 111–117 Montague Street, Brooklyn Heights | Twin seven-storey brick and stone Queen Anne apartment houses by the Parfitt Brothers, permit March 1885 (Brownstoner) | A pin on the aerial and a second source |

## Tips
- kpl.gov (Kalamazoo Public Library's local history) answers 403 to `page.py`; the Making of Modern Michigan (mmm.lib.msu.edu) answered 429.
- The Wisconsin Historical Society's property records (`wisconsinhistory.org/Records/Property/HI<n>`) read with `page.py --all` and give "Demolished: Yes" and a date, which settled a sanatorium lead.
- `photo_find.py look` on two places ran past two minutes; run it in the background from the start.
