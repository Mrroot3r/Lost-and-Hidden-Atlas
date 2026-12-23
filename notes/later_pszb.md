# later_pszb: the later pile, through the owner's Chrome (December 23, 2026)

Job 13. Twelve places handed out by `built.py next 6 --tried`, twice. `archs.py next 6 --tried` had nothing waiting.
Eleven recorded as looked (no start or finish date in any source read), one as later. No place got a date.
Files: `tools/built_pszb.py`, `tools/facts_evjj.py` (four facts that the pages or forms state).

No page showed a robot check, a sign-in or a paywall. No page told the reader to do anything.

## Pages tried in the browser

| Place | Page | Opened? | What it gave |
|---|---|---|---|
| lincoln-school-atchison-ks | kansashistory.gov register list, Atchison County, pages 1, 3 and 4 | yes | "built in 1921", architect not listed. Looked |
| beal-house-lawrence-ks | kansashistory.gov register list, Douglas County | yes | "The 1950 Beal House", designed by George Malcolm Beal. Looked |
| zimmerman-house-lawrence-ks | kansashistory.gov register list, Douglas County, page 13 | yes | the listing only, architect not listed. Looked |
| zimmerman-house-lawrence-ks | npgallery form `74000833_text` | not tried in the browser | read from the shell instead (below) |
| robinson-house-lexington-mo | Wikipedia | yes | built about 1850. Looked |
| robinson-house-lexington-mo | mostateparks.com Lafayette County list | yes | the listing line only |
| arvada-parker-truss-bridge-wy | npgallery record 85000433 | yes | significant year 1914 (the Atlas says 1917), Monarch Engineering Co. Looked |
| odd-fellows-building-maquoketa | Wikipedia | yes | "Built in 1886"; the infobox names Warren, Smith and Lake, John as architects. Looked |
| odd-fellows-building-maquoketa | npgallery form `89002110_text` | opened as a scanned document, no text to read | nothing |
| lincoln-county-courthouse-ivanhoe | mncourts.gov courthouse history | yes | "built ... in 1919", more than $200,000. Looked |
| lincoln-county-courthouse-ivanhoe | npgallery record 80004541 | no: 504 Gateway Time-out | read from the shell instead (below) |
| old-tolland-county-courthouse-tolland | tollandhistorical.org/?p=127 | yes | "built in 1822". Looked |
| fifth-street-school-las-vegas-nv | Wikipedia | yes | "constructed in 1936". Looked |
| fifth-street-school-las-vegas-nv | lasvegasnevada.gov, Historic Fifth Street School | yes | hours and rentals, no history |
| chiselville-covered-bridge-sunderland | Wikipedia | yes | built 1870 by Daniel Oatman. Looked |
| chiselville-covered-bridge-sunderland | gribblenation.org | yes | built 1870, cost $2,307.31 (recorded as a fact) |
| burlington-county-courthouse-mount-holly | Wikipedia | yes (it was 404 before) | "constructed in 1796", architect Samuel Lewis, under Michael Rush. Looked |
| burlington-county-courthouse-mount-holly | courthouses.co | yes | "Built: 1797 - 1798": disagrees with Wikipedia; both are in the record |
| bradford-carnegie-library-former | archipediavm.upress.virginia.edu/buildings/PA-01-MK9 | no: did not finish loading | Later |
| bradford-carnegie-library-former | bradfordlibrary.org/about | yes | "original 1901 Carnegie Library", $25,000 grant |
| bradford-carnegie-library-former | thebeefeatersrestaurant.com | yes | no dates |

Not opened: the Tolland and Burlington Register record pages and courthouses.co for Lincoln County (earlier looks had read them), and Wikipedia's list of Carnegie libraries for Bradford.

## Read from the shell, not the browser

`tools/form.py` now reaches the Park Service's forms and Missouri's copies from the shell, so four nominations were read that way:
97001428 (Robinson House: "the actual construction date is unknown"), 06000469 (Lincoln School, Atchison: 1921, addition 1937, no closer date),
80004541 (Lincoln County Courthouse: "In 1919 the county constructed the present courthouse", $143,000, designed by C. Howard Parsons, built by Madsen and Peterson)
and 74000833 (Zimmerman House: "around 1870").

## For the next session

- A Register form's `_text` address opens in Chrome as a scanned document that the page-text reader cannot read. `tools/form.py <number>` from the shell is the road that works; `form.py <state> "<name>"` finds the number.
- The Kansas Historical Society's list is ten listings to a page; page N of a county is `.../search/page:N/county:XX`.
- Not recorded, because no architect was asked for these places: names the pages give for the Arvada bridge (Monarch Engineering Co.), the Maquoketa Odd Fellows building, the Burlington County courthouse (Samuel Lewis; Michael Rush) and the Lincoln County courthouse (C. Howard Parsons; Madsen and Peterson). Worth a look if those places name nobody.
- The Lincoln County courthouse's cost differs by source ($143,000 in the Register form, "more than $200,000" at mncourts.gov); neither was recorded as a fact.
