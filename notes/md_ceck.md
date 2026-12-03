# md_ceck: Cecil County, Maryland: taverns, meetinghouses, a covered bridge and a canal pump house
state: Maryland
region: md
date: 2026-12-03
places: 13
file: data_md_ceck.py

## What this batch is
Thirteen standing places in Cecil County, Maryland (claimed with `choose.py --thinnest`; Maryland had 114 places before, 127 after). They come from the county's National Register listings the Atlas lacked. Sources: the Park Service records, Wikipedia read with `wiki_raw.py`, the Elk Landing hours page, the Maryland DNR park page, and web search results that quote museum listings. Pins were checked on the aerial; two moved or changed source (Gilpin's Falls Covered Bridge uses Wikipedia's point, Old Bohemia was moved about 140 m onto the buildings). Not checked: hours for Rodgers Tavern and the C&D Canal Museum (`hours='?'`; listings disagree or the page would not open), ownership and parking for most places, interiors, and brick colour (`brick='?'` where a source says brick with no colour). The Register forms were not read in full; facts come mainly from Wikipedia. One picture was chosen with `photo_find.py` (the pump house); the rest use their Wikipedia articles' pictures.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Indian Queen Tavern and Black's Store; Charlestown Historic District | Charlestown, MD (39.574, -75.977) | Register listings of 1975 | A source read for what stands; not opened |
| Mitchell House, Little Elk Farm, Hopewell, Bohemia Farm, Rose Hill, Greenfields, Woodlands | Cecil County | Register house listings; Hopewell is a mid-18th-century stone farmhouse, Bohemia Farm a c. 1743 brick house with rococo plasterwork (Wikipedia) | Access (private farms) and a second source |
| Port Deposit district, Tome School for Boys, Haviland House | Port Deposit, MD | Register listings | Not read |
| Worsell Manor, St. Stephen's Episcopal Church (Earleville) | Cecil County | Register listings | Not read |

## Tips
- `page.py` could not reach cecilcountyhistory.org, rodgerstavern.org or oldbohemia.org; web search gave only partial hours.
- Register points can fall in a field: the Old Bohemia and Gilpin's Falls points were 140 to 250 m off.
