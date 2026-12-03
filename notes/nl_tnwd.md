# nl_tnwd: Newfoundland and Labrador: Burin, Grand Bank, Corner Brook, Woody Point, Fogo, Twillingate, Pouch Cove, Seal Cove, St. John's
state: Newfoundland and Labrador
region: nl
date: 2026-12-03
places: 11
file: data_nl_tnwd.py

## What this batch is
Eleven Registered Heritage Structures drawn by `tools/choose.py --thinnest` (region nl, 112 places before): the Bank of Nova Scotia at Burin, the George C. Harris House and Buffett House at Grand Bank, Victoria Hall and Jenkins House at Twillingate, the Corner Brook Public Building, Hezikiah House at Woody Point, Fogo United Church, Clifton Lodge SUF #46 at Pouch Cove, Morgan House at Seal Cove and Bishop Feild College in St. John's. Every entry was written from its Heritage NL (heritagenl.ca) property page, which carries the Register statement and the map position; the pins come from that map link, checked on the aerial. Jenkins House and Hezikiah House fell on open ground, so they are `area` pins. Not checked: owners, parking, hours (museum seasons were seen only in search listings, so Harris House, the Public Building and Fogo church are `hours='?'`), interiors, and the Harris House's year of building. Pictures: five found on Commons, six none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Petites Bethany United Church | Petites | Heritage NL "similar properties" list names it as a Registered Heritage Structure | Page slug guessed wrong (404); statement and position |
| Old Bonaventure St. Luke's Anglican Church | Old Bonaventure | Same list | Same |
| Fogo Old RC Schoolhouse | Fogo | Named in Heritage NL lists | Page not opened |
| John William Roberts House | Woody Point | Page read: built 1898, saved from the 1922 fire; position 49.5031,-57.913215 | Written up only if wanted; private house |
| Joseph and Selena Templeman Property, James Ryan Tenement House | Bonavista | Registered Heritage Structures named in lists | Pages not opened |
| Trout River Crocker House, Hibb's Cove Porter House, Clarke's Beach Drogheda | Various | Named in lists | Pages not opened |

## Tips
- Each heritagenl.ca page ends with "Similar Heritage Properties", three more registered buildings in other towns: a quick way to find the next batch. Slugs are `<name>-registered-heritage-structure`, but some names carry the town or different spellings; a web search limited to heritagenl.ca finds the slug.
- `research/pages/*.html` holds the cached page; the map position is the `q=lat,lon` in its "Google map" link.
- Commons has Magicpiano's 2013 photographs of many Registered Heritage Structures, found "BY NAME ONLY" with no position; they are the right buildings.
- Wikipedia's list of National Historic Sites needs the raw wikitext (`action=raw`); `wiki_raw.py` drops the table.
