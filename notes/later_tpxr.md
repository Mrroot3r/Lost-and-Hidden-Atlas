# later_tpxr: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled "later" run (PROMPTS.md, job 13). Twelve places whose page would not open for the dates and architects jobs were tried in one tab of the owner's Chrome, read only. No new places, no pins, no place text. Files: `tools/built_tpxr.py`, `tools/archs_ffxg.py`, `tools/facts_qqhd.py`.

## For a build date (`built.py next 6 --tried`)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| overlook-castle-asheville | Wikipedia, Overlook Castle | yes | looked: "built from 1912 to 1914", years only |
| | National Register record 80002804 (npgallery) | yes | significant year 1914 only |
| hamilton-house-south-berwick | Wikipedia, Hamilton House | yes | looked: "built between 1787 and 1788"; facts material wood, style Georgian |
| sheldon-jackson-museum-sitka | Alaska State Museums, history page | yes | **dates**: construction began 1895, occupied since 1897; fact material concrete |
| ripley-union-township-library-carnegie | the library's own history page | yes | looked: "opened its doors in 1915" only; fact style Prairie |
| marcy-avenue-armory-brooklyn | State Military Museum survey sheet (PDF) | opened, no text to read | later |
| | Brownstoner, Walkabout | yes | "the 1884 building", no dates; fact cost $125,000 |
| santa-barbara-carnegie-library-ca | Wikipedia, List of Carnegie libraries in California | yes | grant date only |
| | National Register cover document (npgallery PDF) | not tried: a PDF, which the browser gives no text for | later |

## For an architect (`archs.py next 6 --tried`)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| carnegie-hall-library-alabama-am | Rocket City Now article | **robot check** ("Powered and protected by"), left alone | later |
| | Wikipedia, List of Carnegie libraries in Alabama | yes | names nobody |
| | National Register nomination (npgallery PDF) | not tried: a PDF | |
| frontier-homestead-iron-mission-museum-cedar-city-ut | Utah History Encyclopedia, Iron Mission | the site's own Page Not Found (404) | looked: the page is gone |
| parker-woodland-ruins | Audubon Society of Rhode Island, Parker Woodland | yes | names nobody |
| | Providence Journal on PressReader | opened, no text to read (drawn by script) | later |
| dividend-pond-mill-ruins | Rocky Hill Historical Society, historic places | opened, no text to read on the one try | later |
| blount-library-franklinville | Cattaraugus County NYGenWeb, Blount Library | yes (the text came on a second read of the same loaded page) | looked: names nobody. Also a **date**: dedicated May 10, 1915 |
| montana-state-hospital-mt | Montana Historical Society, DPHHS2022.pdf | the Society's own 404 page | looked: the report is gone from there |

## Counts

Pages: 10 opened and were read, 6 did not (1 robot check, 3 with no text to read, 2 gone with the site's own 404 page), 2 PDFs not tried. Places: 2 got a date (Sitka; Franklinville, which also was recorded as looked for an architect), 0 got a name, 6 recorded as looked, 5 as later.

## Not checked, and tips

- Sites that showed a robot check: rocketcitynow.com.
- PDFs (museum.dmna.ny.gov survey sheets, npgallery.nps.gov GetAsset documents) open in Chrome's viewer and give this job no text; a National Register document is better read with `tools/form.py`.
- sites.rootsweb.com and rhhistory.org answered "no text" when read at once after loading; rootsweb gave its text a moment later. rhhistory.org may do the same for a later run.
- The two 404 pages are their sites' own "not found" pages, read in the browser; the places were recorded as looked, since the page no longer exists rather than refusing.
- No page told the reader to do anything.
