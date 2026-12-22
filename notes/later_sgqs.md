# later_sgqs: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twenty-four places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_sgqs.py`, `tools/archs_abxx.py`, `tools/facts_kneh.py`.

Twenty-nine addresses were tried. Sixteen opened and were read. Thirteen did not give a page to read: two showed a robot check, four were PDFs that the browser's viewer showed but gave no text for, five were the site's own "page not found" (or a redirect to the front page), and two did not load in one try. **Robot checks: core.ac.uk and www.loc.gov** ("Just a moment... Performing security verification"); both were left alone.

One place got an architect. Ten were recorded as looked (all for dates) and fourteen as later (two for dates, twelve for an architect); for every one of the fourteen it was the second failed try, so the tool says they rest.

## Dates (12 places: 0 got dates, 10 looked, 2 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| cabin-run-covered-bridge-point-pleasant | Wikipedia, Cabin Run Covered Bridge | yes | looked: "built in 1871" only |
| bull-mansion-worcester | Wikipedia, Grand Army of the Republic Hall (Worcester) | yes | looked: "built in 1876" only. Fact: material granite. The page names the architect, recorded below |
| lexington-house | Wikipedia, Lexington House | yes | looked: "built ... in 1883" only |
| commercial-hotel-wapella | Canadian Register, id 16251 | yes | looked: the year 1901 only. Fact: material brick |
| churchill-mansion-darlings-lake | Canadian Register, id 5213 | yes | looked: "built ... in 1889-1890", years only. Fact: material wood |
| masonic-building-de-soto-ks | kansashistory.gov, Johnson County survey 2009 (PDF) | opened as a PDF, no text given | later |
| walker-charcoal-kiln | Wikipedia, Walker Charcoal Kiln | yes | looked: a sign's "constructed around 1880" only |
| goodrich-school-colonie | Wikipedia, Goodrich School | yes | looked: "built about 1922". Facts: material brick, style Classical Revival |
| jud-christie-covered-bridge-millville | Wikipedia, Jud Christie Covered Bridge No. 95 | yes | looked: "constructed in 1876" only |
| center-of-progress-building-nys-fairgrounds | Wikipedia, New York State Fair | yes | looked: built under the 1908 building plan, no date for this building |
| estes-flat-iron-building-fall-river | Fall River Historical Society, "Stuck in the Middle" | yes, in full this time | looked: "erected circa 1908". Fact: built as shops with flats above |
| fountain-green-power-plant-ut | Park Service record 89000277 | the record yes; the nomination is a PDF download, not taken | later |

## Architects (12 places: 0 of these got a name, 0 looked, 12 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| stephenson-charcoal-kilns-mi | commons.nmu.edu article page; core.ac.uk copy | the first yes (abstract only, names nobody); the second a robot check | later |
| firemans-fountain-chattanooga | npgallery 79002438_text (PDF); WUTC, March 2025 | PDF with no text; WUTC yes, names nobody | later |
| public-hospital-1773-williamsburg-va | Colonial Williamsburg, Public Hospital | "Error 404": gone | later |
| old-granville-jail-museum-oxford | granvillecounty.org/?p=37845 | sent to the county's front page: gone | later |
| ligonier-carnegie-library | in.gov, Town of Ligonier library page | "Page Not Found": gone | later |
| erie-station-elmira | loc.gov/item/ny0497; elmira-ny.com postcards | robot check; the postcards page yes, names nobody | later |
| brexton-st-josephs-sanitarium-asheville-nc | nps.gov Asheville itinerary, bre.htm | "Page not found (404)": gone | later |
| bryan-carnegie-library-tx | Brazos County history PDF; bcslibraries.org locations | PDF with no text; locations page yes, names nobody | later |
| wellsville-carnegie-library-oh | wellsville.sb10.oplin.org/history | did not finish loading in one try | later |
| community-of-christ-auditorium-independence-mo | Wikipedia, Auditorium (Community of Christ); cofchrist.org organ page | Wikipedia yes, names nobody; the organ page loaded but gave only a news teaser | later |
| nj-state-sanatorium-glen-gardner-nj | deptest.nj.gov/njnlt/?p=564 | did not load | later |
| spring-valley-carnegie-library | library.springvalleyil.us/?page_id=41 | sent on to richardmautinolibrary.org, "404": gone | later |

**A name recorded from a page read for a date:** bull-mansion-worcester, Calvert Vaux ("designed by Calvert Vaux"; the 1912 addition by Stephen C. Earle), with the style the page names.

## Not checked, and for a person to look at

- **The tool will not close a place whose page is gone.** `archs.py none` refused the Williamsburg hospital and the Granville jail because the words said a page was not there, although every other source of theirs had been read and names nobody. Six of the twelve architect places are in that state: the page is gone for good (404, or the site moved), not blocked, and nothing is left to read. They were recorded as later, which now rests them.
- **PDFs are not readable this way.** The browser shows a PDF in its viewer and the text reader gets nothing; reading one would need a download, which this job may not do. Four places wait behind a PDF alone (De Soto, the Chattanooga fountain, Bryan, Fountain Green).
- Two pages say who built a thing, and neither place was changed, since the builders were not what was asked and one place already has a row in another session's file: Wikipedia gives the Jud Christie bridge's builder as William L. Lanning, and quotes a sign that the Walker kiln was built by Jake and Joe Carmichael.
- The Spring Valley library's site has moved to richardmautinolibrary.org; its history page there was not looked for, being a different address from the one on the place.
- No page told the reader to do anything.
