# later_mmrk: the later pile, read through the owner's Chrome (December 24, 2026)

A scheduled run of job 13. Twelve places from `built.py next 6 --tried` (twice); `archs.py next --tried` had nothing waiting. No place got a date. Ten were recorded as looked, two as later. One architect's name and two facts rode along.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| sanford-covell-house-newport | Wikipedia; National Register record 72000027 | both opened | looked: "built in 1870" only |
| south-bass-island-light | National Register record 90000473; Lighthouse Directory, Ohio (ibiblio.org) | both opened | looked: 1897 only (the Register form is not digitized) |
| newington-meeting-house | newingtonnh.org history page | did not load in one try | later (second time; it rests) |
| | Register form 87002106 (pdfhost PDF) | read from the shell with `form.py`, which answered today | first mention January 21, 1712; no start or finish |
| dr-smith-sanitarium-roundhouse-egg-harbor-city | Clio entry 17907; National Register record 91000267 | both opened | looked |
| | Register form 91000267 | read from the shell with `form.py` | built about 1905; no date |
| masonic-temple-harrison | Wikipedia (redirects to Harrison Commercial Historic District) | opened | looked |
| north-jay-grange-store | Register nomination 74000150 (pdfhost PDF) | opened in Chrome, but the PDF viewer gives no text; read from the shell with `form.py` | looked; fact fire "1895 replaced" |
| austin-house-hartford | Wadsworth Atheneum page | opened | looked |
| | Landmark form 94001189 | read from the shell with `form.py` | significant year 1930 only |
| winchester-mountain-lookout-twin-lakes | Forest Service page (fs.usda.gov) | opened | looked: "built in 1935" |
| twin-covered-bridge-rutland | dalejtravis.com 45-11-10 | opened | looked: 1850 only |
| acheson-house-monongahela | washcolandmarks.com | Chrome showed a privacy error; left alone | later (second time; it rests) |
| masonic-temple-jackson-mi | jtv.tv; wkar.org; cityofjackson.org | all three opened | looked; architect Claire Allen (JTV) |
| steele-county-courthouse-owatonna | mncourts.gov history page; courthouses.co | both opened | looked; fact cost "$30,000" |

## Robot checks

None met on this run. No page asked for a sign-in, and no page told the reader to do anything.

## Tips for the next session

- A PDF opened in Chrome (npgallery `pdfhost/...pdf`) shows in the viewer, and the page-text tool reads nothing from it. The `GetAsset/..._text` addresses were not opened in the browser, since they may start a download.
- The Park Service's server, which answered 504 to the shell when these places were first tried, answered `form.py` on this run: four forms were read that way (74000150, 87002106, 91000267, 94001189). For a place whose only failed page is an npgallery form, `form.py <number>` from the shell is worth one try before anything else.
- fs.usda.gov and mncourts.gov, which answer 403 to the shell, open in Chrome with no check.
- Two places already name an architect on the map, so nothing was recorded for them: the Steele County Courthouse (the court's page: T. D. Allen of Minneapolis, built by Leck and McLeod) and the Sanford-Covell House (Wikipedia: Emerson & Fehmer of Boston).

## Not checked

- Courthouses.co says the Steele County Courthouse was "constructed in 1890 to 1891"; the court's page says bonds were sold in 1891. Neither was recorded as a date: no source names a start or a finish as such.
