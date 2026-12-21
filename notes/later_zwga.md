# later_zwga: the later pile, through the owner's Chrome (December 21, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_zwga.py`, `tools/archs_zmhg.py`, `tools/facts_sygz.py`.

Eighteen addresses were tried: fifteen opened and were read, one was the site's own "page not found" page, and two opened but gave no text to read (a PDF in Chrome's viewer, and a page drawn by script). **Robot check: none met.** No page asked for a sign-in or told the session to do anything.

## Dates (6 places: 0 got dates, 5 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| shirley-shaker | en.wikipedia.org/wiki/Shirley_Shaker_Village | yes | looked: the village "began in 1793"; clapboard first, brick after the 1840s; no building's start or finish |
| metropolitan-opera-house-grand-forks | npgallery.nps.gov/NRHP/GetAsset/NRHP/99001048_text | opened as a PDF in the viewer, no text could be read | later (its second, so it rests) |
| bottom-house-perryville | en.wikipedia.org/wiki/Perryville_Battlefield_State_Historic_Site | yes | no date for the house |
| | npgallery.nps.gov/AssetDetail/NRIS/76000851 | yes | significant years 1810 and 1862, "Architects: Unknown" |
| | battlefields.org/learn/articles/perryville-then-now | yes, the first two thirds | looked: nothing on when the house was built. The Preservation Association's page was not tried |
| st-marys-assumption-church-new-orleans | en.wikipedia.org, St. Mary's Assumption Church (New Orleans, Louisiana) | yes | looked: "completed in 1860" and nothing more exact; style Baroque Revival |
| christ-church-rochester | en.wikipedia.org/wiki/Christ_Church_(Rochester,_New_York) | yes | a stub: built 1894, "rock-faced red Albion sandstone"; material sandstone |
| | npgallery.nps.gov/AssetDetail/NRIS/08000024 | yes | significant year 1894. The record's style line says Greek Revival where Wikipedia's text says Gothic Revival, so no style was recorded |
| | esm.rochester.edu/portfolio/the-craighead-saunders-organ | yes | looked: about the 2008 organ only |
| catskill-public-library | catskillpubliclibrary.org/catskill-public-library/ | yes | looked: established 1893, building from Carnegie's grant of 1901; no date begun or opened. The WAMC story was not tried |

## Architects (6 places: 1 got a name, 4 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| eureka-opera-house-nv | eurekacountynv.gov/recreation-culture-in-eureka-county/opera-house | yes | looked: address and telephone only |
| buzbys-general-store-chatsworth | npgallery.nps.gov/AssetDetail/NRIS/04000222 | yes | looked: the record names no architect; style Late Victorian. The forum address was not tried |
| parker-woodland-ruins | pressreader.com, Providence Journal, December 10, 2023 | opened, but gave no text (drawn by script) | later (its second, so it rests) |
| main-street-armory-rochester | museum.dmna.ny.gov/armories-arsenals/rochester-armory-east-main-street | yes | **George L. Heins** ("Architect: George L. Heins", constructed 1904 - 1907) |
| corry-carnegie-library-former | library16407.com | yes | names nobody |
| | visiterie.com/partners/member/670 | the site's "page not found" page | looked, on the restaurant's own page |
| st-josephs-church-troy | evangelist.org, "Light of God shines in Troy" | yes | names nobody; parish founded 1847 |
| | evangelist.org, "Troy parish notes 175 years of faith" | yes | looked: the article is about St. Peter's |

## Not checked

- Nothing was checked against a second source: each row is what one page says.
- The smoke test was not run in this session; the pull request holds answer files only.

## Tips for the next session

- A National Register form at `npgallery.nps.gov/NRHP/GetAsset/...` opens in Chrome as a PDF whose text the page reader cannot take; the record page at `AssetDetail/NRIS/<number>` reads well and gives the architect line and the significant years.
- museum.dmna.ny.gov (New York's armories) opens in the browser and gives architect and years in a few lines.
- PressReader articles give no text to the page reader.
