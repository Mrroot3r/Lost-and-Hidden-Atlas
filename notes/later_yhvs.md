# later_yhvs: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places from `built.py next 6 --tried` (twice); `archs.py next 6 --tried` had nothing waiting. One tab of the session's own, read only, closed at the end. No page showed a robot check, asked for a sign-in or told the reader to do anything.

Result: 2 places got a date, 9 recorded as looked, 1 as later. Facts: 2 costs, 3 wall materials.

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| melmar-huntingdon-valley | hmdb.org/m.asp?m=140715 (browser) | yes | looked: "built in 1910" only |
| | virtualglobetrotting.com/map/melmar/ (browser) | yes | the same |
| | Wikipedia, List of historic mansions in the United States (browser; 429 from the shell) | yes | Melmar is one row of the Pennsylvania table; the row's cells could not be pulled out of so long a page and were not read one by one |
| saluda-county-courthouse-saluda | scpictureproject.org (browser) | yes | looked: no building date at all |
| | waymarking.com wmN4R1 (browser) | yes | "built in 1917", a 1917 bond bill; material brick |
| eustis-estate-milton | historicnewengland.org/property/eustis-estate/ (browser) | yes, in part | later: the history text sits in closed panels; only the first words of each came through |
| bellinger-dutton-house-middleburgh | Wikipedia (shell, read in full) | yes | looked: "built in 1846" only |
| hoopeston-carnegie-library | wikiwand.com (browser) | yes | set: completed 1904 |
| | Wikipedia, List of Carnegie libraries in Illinois (shell) | yes | note: grant February 12, 1903 |
| old-dakota-county-courthouse-hastings-mn | mncourts.gov courthouse history (browser) | yes | note: "built ... in 1870 at a cost of $95,000"; cost and material (brick; stone) |
| | Wikipedia, Hastings City Hall (shell) | yes | set: completed 1871 |
| marshall-theater-manhattan | Register form 06001240 (shell, the theater's entry read in full) | yes | looked: "constructed in 1909 for $80,000"; cost |
| jonathan-sturges-house-fairfield | Wikipedia (browser; 429 from the shell) | yes | looked: "Built in 1840", four stages to 1895; material wood |
| preston-hollow-baptist-church | albanyhilltowns.com (browser) | yes | looked: "1846 when the present church was constructed" |
| tobias-peak-lookout-greenhorn-mountains | californialookouts.weebly.com (browser) | yes | looked: newspaper notes 1937 to 1976, no building date |
| | fire-lookouts.org, firelookout.org list (shell) | yes | "built in 1935 and manned in 1936" |
| gar-memorial-hall-nebraska-city | hmdb.org/m.asp?m=195041 (browser) | yes | looked: "designed and built in 1894–95" only |
| | Wikipedia, nebraskacitymuseums.org (shell) | yes | the same; "built in 1894" |
| cromers-mill-covered-bridge-carnesville | dlg.usg.edu marker record, northgeorgialiving.com (shell) | yes | looked: contracted 1907, "Built in 1907" |
| | Wikipedia (shell) | no, HTTP 429 | not needed: an earlier session read it |

## Not checked

- The dates were not checked against a second source beyond what the table shows.
- Melmar's row in the Wikipedia list was seen to exist and not read cell by cell.

## Tips

- Wikipedia answers the shell some of the time (429 on others in the same minute): try `page.py` first and keep the browser for the pages that refuse it.
- A page whose text sits in tabs or accordions (Historic New England's property pages) gives the browser's text reader only one panel; the rest comes through as the first hundred characters of each block. Its Eustis Estate history is still unread.
- The Waymarking page for the Saluda courthouse names an architect (Christopher Gadsden Sayre); this run was handed the place for dates only and did not record it.
