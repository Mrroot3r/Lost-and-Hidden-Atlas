# later_sbgq: the later pile, through the owner's Chrome (December 20, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_sbgq.py`, `tools/archs_wmwr.py`, `tools/facts_vdqd.py`.

No page showed a robot check, asked for a sign-in or told the session to do anything.

## Dates (6 places: 2 got a date, 4 looked)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| denver-woodbury-carnegie-library-co | history.denverlibrary.org/history-denver-public-library | yes | opened 1913 (contracts written 1912, all four branches opened in the summer of 1913; no day, no start) |
| van-buren-carnegie-library | vbpl.lib.in.us | yes | looked: the front page has no history; Wikipedia's list gives only the grant |
| marshfield-carnegie-library-mo | marshfieldmail.com story 68237 | the paper's "page can't be found" page | looked: the story is gone; the other sources give only the grant date |
| james-vanderpoel-house-kinderhook | cchsny.org/?p=415 | the society's "page could not be found" page | looked: the page is gone; Wikipedia's district article gives no date |
| union-pacific-depot-lawrence-ks | explorelawrence.com listing 5990 | yes | looked: restored March 1996, nothing on when the depot was built |
| four-gates-farm-kc-mo | theclio.com/entry/145381 | yes | completed 1927 (commissioned 1925; Wikipedia's "completed in 1925" category is kept as the other version); material brick and stone |

## Architects (6 places: none got a name, 5 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| badger-mine-shullsburg | badgermineandmuseum.com (passes to shullsburgwisconsin.org) | yes | looked: three links only, nobody named |
| weston-historical-museum-mo | westonhistoricalmuseum.org | yes | looked: the front page's text as read held only an events line; no other page of the site was read |
| kingstree-carnegie-library | scpictureproject.org, Williamsburg County Carnegie Library | yes | looked: built 1917, nobody named; material brick, built as a public library |
| duffields-depot | en.wikipedia.org/wiki/Duffields_station | yes | looked: built by the landowner, no architect or builder named; material limestone and wood |
| carnegie-schuyler-library-pana | cityofpana.org/city-library | the city's "no matching page" page | looked: the page is gone; Wikipedia's list names nobody |
| wellsville-carnegie-library-oh | wellsville.sb10.oplin.org/history | no: did not finish loading in one try | later (its second, so it rests) |

The Wikipedia lists and articles among the sources were read from the shell with `tools/page.py`, except Duffields station, which answered 429 there and was read in the browser.

## Not checked

- Nothing was looked up beyond the pages the tools listed.
- Weston: the museum's site may have a history page; only the front page's text was read.

## Tips for the next session

- Three of the twelve "would not open" pages are simply gone (a 404 in a real browser too). Recording them as looked, with the other sources' answer, settles them.
- Ask the browser for a short text (8,000 to 10,000 characters): the Denver history page is 61,000 characters and the Woodbury paragraph sits about 28,000 in.
- Carnegie-library lists on Wikipedia give the grant date only, never an architect or an opening.
