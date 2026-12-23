# later_yvss: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Eighteen places whose pages would not open for the dates job were tried again in one tab of the owner's Chrome, read only. The architects list was empty ("Nothing waits"). No new places, no pins, no text about places. Files: `tools/built_yvss.py`, `tools/facts_yvss.py`.

Twenty-three addresses were tried. Twenty opened and were read. Three did not: a National Register record (npgallery.nps.gov) whose navigation did not finish, the Oxford Tree-Ring Laboratory page (the navigation ended without loading a page), and a GSA prospectus PDF that opened in the viewer and gave no text. **No page showed a robot check**, none asked for a sign-in, and none told the session to do anything.

Two places got dates, fourteen were recorded as looked, two as later (for both it was the second failed try, so the tool says they rest).

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| muenster-hotel | historicplaces.ca place 9248 | yes | looked: "constructed in 1905" only; fact material wood |
| excelsior-flour-mill-yankton | southdakotamagazine.com "Oldest Beer Joint in South Dakota"; npgallery record 76001757 | yes; no (did not finish loading) | looked: "built in 1872" only; fact material brick; stone |
| old-camden-county-courthouse-woodbine-ga | Wikipedia, Camden County Courthouse (Georgia) | yes | looked: "completion in 1928", year only |
| ben-hill-county-courthouse-fitzgerald-ga | Wikipedia, Ben Hill County Courthouse; courthouses.co Ben Hill County | yes; yes | looked: "completed in 1909" against "Built: 1909 - 1910"; fact cost |
| fugate-house-ruins-monkton | dendrochronology.com/FUGx1.html | no (no page loaded) | later |
| civil-courts-building-st-louis | Wikipedia, Civil Courts Building | yes | **dates**: construction started 1928, completed 1930 (courthouses.co's 1927-1930 in the note); facts cost, floors |
| iron-workers-cottage-lake-oswego-or | Wikipedia, Oregon Iron Company; lakeoswegopreservationsociety.org History Center & Museum | yes; yes | looked: "in about 1882" only |
| francis-hopkinson-house-bordentown | Wikipedia, Francis Hopkinson House | yes | looked: "built in 1750" only; fact material brick |
| federal-courthouse-paducah | gsa.gov prospectus PDF | no (viewer gave no text) | later |
| boucher-hill-lookout-palomar-mountain | californialookouts.weebly.com/boucher-hill.html | yes | looked: no building date |
| trego-county-courthouse-wakeeney | courthouses.co Trego County | yes | looked: "constructed in 1888 to 1889"; facts material, cost, floors |
| ron-george-round-barn-bolingbrook | Wikipedia, Ron George Round Barn | yes | looked: "c. 1912-13"; fact cost |
| graham-county-courthouse-safford | Wikipedia, Graham County Courthouse (Arizona) | yes (fact box and history read; the last section was not) | looked: "built in 1916"; facts material, cost, floors |
| kalispell-carnegie-library-mt | historicmt.org/items/show/78 | yes | **date**: opened January 12, 1904; fact material sandstone; brick |
| palace-theater-hilo | Wikipedia, Palace Theater (Hilo, Hawaii) | yes | looked: "Built in 1925" only |
| kiel-and-morgan-hotel-lynd | Wikipedia, Kiel and Morgan Hotel | yes | looked: "built in 1871" only |
| long-island-head-light-boston | Wikipedia, Long Island Head Light | yes | looked: "constructed in 1900-01", "First lit 1901"; fact material brick |
| bingham-waggoner-estate-independence-mo | independencemo.gov historic home tours (now leads to visitindependence.com); nps.gov Santa Fe Trail Park | yes; yes | looked: no building date |

## Not checked

- A finish given only as a bare year with no start ("completed in 1909", "completion in 1928", "First lit 1901") was recorded as looked, not as a date.
- Wikipedia's Graham County Courthouse article carries a banner saying it appears to hold machine-written text; only "built in 1916" and the cost were taken from it.
- The Wikipedia pages also name architects and builders for several of these places; none was recorded, because the architects list handed out nothing.

## Tips

- Wikipedia opens in the browser every time; the 429 it gives the shell is not met there.
- A PDF opens in Chrome's viewer but the page-text reader gets nothing from it: a place whose only unread source is a PDF will come out as later.
