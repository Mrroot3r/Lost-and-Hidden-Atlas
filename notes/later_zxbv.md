# later_zxbv: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twenty-one places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only; the tab was closed at the end. No new places, no pins, no text about places. Files: `tools/built_zxbv.py`, `tools/archs_cmcy.py`, `tools/facts_qccx.py` (wall material for four places, from the pages read).

Twenty-four addresses were tried. Sixteen opened and were read (two of them only in part: the page reader was given one paragraph). Eight did not: four were the site's own "page not found" page, one said "Access denied", one opened but gave no text, one did not load as a page, and one did not finish loading. Four more were not tried (three PDFs, which give the browser's reader no text, and a second page on the site that did not load). **Robot check: none met.** No page asked for a sign-in or told the session to do anything.

No place got a date or a name. Nine were recorded as looked and twelve as later; for all twelve it was the second failed try, so the tool says they rest.

## Dates (12 places: 0 got dates, 9 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| akron-carnegie-library-in | akron.lib.in.us/?p=1218; akron.lib.in.us/about-us | no: "Page not found", both | later |
| kalamazoo-city-hall | sah-archipedia.org/buildings/MI-01-KZ2; Wikipedia, Bronson Park Historic District; kalamazoocity.org City Hall page | yes; yes; in part (one paragraph, on the City Manager) | looked: "1931" only; material concrete, granite, limestone |
| hancock-clarke-house-lexington | Wikipedia, Hancock-Clarke House | yes | looked: "In 1738 he built" (the write-up says 1737; the article's category says 1737 too) |
| star-grange-9-hounsfield | Wikipedia, Star Grange No. 9 | yes | looked: "built in 1931"; material wood |
| prattsville-commercial-building | Wikipedia, Prattsville Commercial Building | yes | looked: "built about 1824" |
| charles-drew-house-arlington | the landmark form on npgallery (PDF) | not tried: a PDF | later |
| nut-grove-albany | npgallery.nps.gov/AssetDetail/NRIS/74001215 | yes (on the second call; the tab was still held by the page before it) | looked: years 1845 and 1903 only |
| dedham-district-court-dedham | sah-archipedia.org/buildings/MA-01-DH4; courthouses.co/?p=46291 | yes; yes | looked: "in 1938" against "1938 to 1940", years only; material limestone, brick, granite |
| portland-armory-milk-street | Wikipedia, Portland Regency Hotel & Spa | yes | looked: "built in 1895"; material brick |
| hale-solar-laboratory-pasadena | npgallery.nps.gov/AssetDetail/NRIS/86000103 | yes | looked: years 1923, 1924, 1952 only |
| t-thomas-fortune-house-red-bank | Wikipedia, T. Thomas Fortune House; the landmark form on npgallery (PDF) | yes; not tried: a PDF | later ("built in stages in the mid-19th century") |
| butteville-store | butteville.org/butteville_store.html; Wikipedia, Butteville, Oregon | yes; yes | looked: ownership history only, "established in 1863" |

## Architects (9 places: 0 got a name, 0 looked, 9 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| beaver-falls-trestle-depot-lbr | lewiscountyny.gov/railtrailinitiative/; the parks.ny.gov nomination PDF | yes, names nobody; not tried (gone on an earlier run, and a PDF) | later |
| whiting-carnegie-library | whiting.lib.in.us/library-history | no: "Page not found" | later |
| murphy-carnegie-library-nc | ncl.ecu.edu/index.php/NCL/article/view/5433/4999 | no: did not load as a page | later |
| alexandria-carnegie-library-in | alexlibrary.net/copy-of-about | no: "404 Nothing here" | later |
| lyons-view-eastern-state-hospital-knoxville-tn | knoxvillehistoryproject.org/lakeshore-park/ | opened by its title, but no text for the reader | later |
| tremont-nail-factory-wareham | theweektoday.com article | no: "Access denied. You are not authorized to access this page." | later |
| brandywine-springs-park | archipediavm.upress.virginia.edu/buildings/DE-01-MC5 | no: did not finish loading | later |
| forge-farm-warwick | archipediavm.upress.virginia.edu/buildings/RI-01-WA9 | not tried: same site | later |
| pioneers-park-treasury-columns-lincoln | lincoln.ne.gov Pioneers Park page | in part: one paragraph, on a picnic shelter | later |

Not touched, and so still in the queue as they were: carnegie-hall-library-alabama-am and battery-bienvenue (each met a robot check on an earlier run), portland-carnegie-library-mi (a PDF).

## Not checked

- The two pages read "in part" (kalamazoocity.org, lincoln.ne.gov): the reader takes the page's article block, which on these city sites held one paragraph. What else the page says was not read.
- Courthouses.co gives the Dedham District Court as "constructed in 1938 to 1940" and SAH Archipedia as 1938. It was recorded as looked, with both quoted, not as a start and a finish: the page does not say work began in 1938 or name a finish.

## Tips for the next session

- The old SAH Archipedia host, archipediavm.upress.virginia.edu, does not load in a real Chrome either, and left the tab held for the next address. The same entries are at sah-archipedia.org/buildings/<the same code> (MI-01-KZ2 and MA-01-DH4 read at once there), but the place lists give only the old address, so this job could not go there: the links on brandywine-springs-park and forge-farm-warwick need the new host.
- Gone for good, not shut: the history or about pages of the Akron, Whiting and Alexandria (Indiana) libraries. A browser will not help; they need a new address.
- ncl.ecu.edu/index.php/NCL/article/view/... serves a file, not a page: the browser reported that the navigation ended without loading a page and that it may have started a download. Nothing was opened or kept by this session; the address should not be handed to this job again.
- theweektoday.com answers "Access denied" to the owner's Chrome as well.
