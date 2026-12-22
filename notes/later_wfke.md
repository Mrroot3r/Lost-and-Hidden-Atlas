# later_wfke: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_wfke.py`, `tools/archs_taex.py`, `tools/facts_wsee.py`.

Seventeen addresses were tried in the browser. Thirteen opened and were read. Four did not: one robot check, two "Not found" pages and one PDF whose text the browser tools could not read. **Robot check, left alone: www.propertyshark.com (one page)**, "Performing security verification". No page asked for a sign-in or told the session to do anything. One Wikipedia list row (Theresa) was read from the shell with `tools/page.py`, which opened this time.

One place got a name (the Pythian Castle at Weiser, met while it was read for its date). Nine look-ups were recorded as looked and three as later; for all three it was the second failed try, so the tool says they rest.

## Dates (6 places: 0 got dates, 5 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| melfort-court-house | historicplaces.ca/en/rep-reg/place-lieu.aspx?id=7508 | yes | looked: only "Built in 1928" (construction dates given as the whole year). Facts: material brick, style Colonial Revival |
| territorial-governor-mansion-gum-springs-shawnee-ks | kansashistory.gov/resource/survey/jocosurveyreport2009.pdf | opened in the PDF viewer, text not readable | later |
| | kcur.org beginner's guide to Shawnee | yes | only "Built in the 1850s" |
| franklin-carnegie-library-in | estately.com listing, 196 E Madison Street | yes | looked: "1915 Carnegie Library", converted to five condos in 1990; no start or opening date |
| weston-historical-museum-mo | westonhistoricalmuseum.org (home page) | yes | no date for the building |
| | westonhistoricalmuseum.org/visit-us-in-weston/ (linked from the home page) | yes | hours and directions only |
| | achp.gov/node/9159 | yes | looked: "housed in the former Weston Baptist Church", no date |
| pythian-castle-weiser-id | en.wikipedia.org Knights of Pythias Lodge Hall (Weiser, Idaho) | yes | looked: only "built in 1904". Fact: material stone. It names the architect: see below |
| portal-ranger-station-az | en.wikipedia.org Portal Ranger Station | yes | only "built in 1934" |
| | livingnewdeal.org/projects/portal-ranger-station/ | yes | looked: office and pump house "built ... between 1934 and 1935"; not recorded as a start and a finish, because the page does not say work began in one year and ended in the other |

## Architects (6 places from the list and 1 met on the way: 1 name, 4 looked, 2 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| pythian-castle-weiser-id | the Wikipedia article above | yes | **Tourtellotte & Hummel** (the article's text; its fact box says Tourtellotte & Co.), builder Hamilton and Reader (the masonry) |
| rocky-ford-dam-manhattan | ksoutdoors.gov .../Rocky-Ford/History | no: the page says "Not found" | later |
| | ksoutdoors.gov .../Rocky-Ford | no: "Not found" | |
| wichita-falls-state-hospital-tx | tshaonline.org/handbook/entries/wichita-falls-state-hospital | yes | looked: names nobody |
| fort-collins-carnegie-library-co | fortcollins.gov/Venues/C4C | yes | looked: names nobody. Fact: now an arts centre |
| theresa-free-library | theresafreelibrary.org/history/ | yes | looked: names nobody |
| | Wikipedia list of Carnegie libraries in New York (Theresa row, read with page.py) | yes | grant and address only |
| wyoming-carnegie-library-il | illinoisheartland.org local history tour, vol. 1 | yes | looked: names nobody |
| st-johns-lutheran-church-central-ave-albany | propertyshark.com, 160 Central Avenue | no: robot check, left alone | later |

## Not checked

- The Wikipedia lists for Franklin (Indiana) and Wyoming (Illinois) were not read again: earlier sessions read them and recorded what they give.
- The Albany Lutheran history blog was not read again (an earlier session read it and found no name).
- The estately.com listing's "1915" for the Franklin library is an estate agent's figure, recorded only as what the page says.

## Tips for the next session

- The browser's page-text tool reads nothing from a PDF shown in Chrome's viewer; a place whose only unread source is a PDF stays "later".
- Both Rocky Ford addresses on ksoutdoors.gov now answer "Not found" in a real browser too: the pages have moved or gone, so that place needs a new source, not another try.
- westonhistoricalmuseum.org opens in a browser but says nothing about its own building.
