# later_cvgx: the later pile, through the owner's Chrome (December 21, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_cvgx.py`, `tools/archs_tfaa.py`, `tools/facts_cgre.py`.

Fourteen addresses were tried: ten opened and were read, three were the site's own "page not found" page, and one was a PDF that Chrome showed in its viewer with no text to read. **No robot check** was met, no page asked for a sign-in, and no page told the session to do anything.

## Dates (6 places: 0 got dates, 5 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| holy-fellowship-church-greenwood | en.wikipedia.org, Holy Fellowship Episcopal Church (Greenwood, South Dakota) | yes | looked: only "built in 1886" |
| | npgallery.nps.gov/AssetDetail/NRIS/75001712 | yes | significant year 1886, architects unknown |
| liberty-building-buffalo | en.wikipedia.org, Liberty Building (Buffalo, New York) | yes | looked: "Built in 1925", "Completed 1925", no start |
| steamboat-house-new-iberia | en.wikipedia.org, Steamboat House (New Iberia, Louisiana) | yes | looked: only "built in 1896" |
| coleraine-carnegie-library-mn | itascahistorical.org/coleraine-carnegie-library/ | yes | looked: "built in 1910", "opened in 1911", years only; fact: cost $15,000 (the Carnegie gift) |
| caddo-parish-courthouse-1928-shreveport | nsula.edu/regionalfolklife/aamct/pages/02.html | yes | looked: "constructed between 1926 and 1928", years only |
| poteat-house-yanceyville | npgallery.nps.gov/AssetDetail/NRIS/79001688 | yes | significant years 1856 and 1929, architects unknown |
| | files.nc.gov/ncdcr/nr/CS0013.pdf | the PDF loaded in Chrome's viewer, which gives no text | later (its second, so it rests) |

## Architects (6 places: 1 got a builder, 5 looked)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| fort-pike | lastateparks.com/historic-sites/fort-pike-state-historic-site | yes | builder: James Bennett; Peter Morte (the contractors who took on the initial construction of Forts Macomb and Pike); no designer named; fact: material brick |
| market-street-power-plant | prcno.org/?p=103578 (the PRC's March 21, 2024 tour article) | yes | looked: names nobody |
| mitchell-carnegie-library-sd | mitchellcarnegie.com | yes | looked: "built in 1903", names nobody; fact: built as a library |
| coeymans-landing | spotlightnews.com brickmaking article (2019) | moved to dailygazette.com, which says "the page you're looking for cannot be found" (404) | looked: the article is gone; the other sources named nobody |
| rowlands-hollow-mill-ruin | brooksidemuseum.org PDF (Saratoga County History Center) | the museum's "Page not found. It may have moved when we rebuilt our website." | looked: the PDF is gone; the other sources name only the owner |
| vineland-carnegie-library | nj.gov/dep/hpo/1identify/nrsr_lists/CUMBERLAND.pdf | nj.gov's "404 Error: Page Not Found" | looked: the list is gone; the other four sources named nobody |

## What was not checked, and things a person may want to look at

- **Three gone pages were closed as "looked", not "later"** (Coeymans, Rowland's Hollow, Vineland): the browser reached each site and the site itself says the page no longer exists, so asking again would not help, and every other source on the place had already been read. The run `later_whgr` earlier today recorded a gone page as "later" instead. If "later" is the wanted answer for a gone page, these three rows in `archs_tfaa.py` are the ones to change.
- **Year ranges were not recorded as dates.** "Built in 1910 ... opened in 1911" (Coleraine) and "constructed between 1926 and 1928" (Caddo courthouse) are years with no named start of work, and an earlier session left the courthouse's same range unrecorded; the words are kept in the "looked" rows.
- Fort Pike already had build dates on file; the State Parks page's "Begun in 1819 and completed in 1826" is quoted in the architect row and no date row was changed.
- The Liberty Building and the Caddo courthouse already name their architects on the map (Alfred C. Bossom; Neild and Somdal), which is what the pages read here say too.

## Tips for the next session

- A PDF opens in Chrome's own viewer and the page-text reader gets nothing from it. PDF sources (state Register forms above all) are not worth a browser try by this road.
- The Brookside Museum (Saratoga County History Center) rebuilt its website; old `wp-content/uploads` addresses are gone.
- spotlightnews.com now redirects to dailygazette.com/spotlightnews/..., and old articles answer 404 there.
- Wikipedia and npgallery opened at once in the browser; the 429s the shell met do not happen there.

The phone-size smoke test was run on the workspace build (place page of Fort Pike): no page errors.
