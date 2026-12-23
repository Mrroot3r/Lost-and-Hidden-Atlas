# later_fxwx: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places, six from `built.py next 6 --tried` and six from
`archs.py next 6 --tried`. One new tab, read only, closed at the end. No date and no name was
recorded: one place is recorded as looked, eleven as later.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| stacker-house-dover | npgallery.nps.gov GetAsset (Register form) | no: did not finish loading in one try | later |
| | Wikipedia, Stewart County list | yes: listing date and address only | |
| fine-arts-flower-building-altamont | Wikipedia article | yes: "built in 1896" only | later |
| | npgallery AssetDetail 03001518 | no: did not finish loading in one try | |
| | altamontfair.com hours page | yes: nothing about the building | |
| martins-mill-covered-bridge-hartland | Wikipedia article | yes: "built about 1880 by James Tasker" | looked, no date |
| | npgallery AssetDetail 73000213 | yes: significant year 1880 | |
| daniel-school-wy | Wikipedia article | yes: built 1920, no dates | later |
| | sublette.com Daniel School House | no: Chrome's "Privacy error" (certificate), left | |
| pine-street-bridge-yankton | npgallery AssetDetail 99001697 | yes: significant year 1912 only | later |
| | npgallery nomination form (99001697_text) | opened as a PDF; the browser gave no text | |
| barton-county-courthouse-lamar | extension.missouri.edu publications/ued6005 | 404 page (site redesigned) | later |
| | courthouses.co Barton County | yes: "Built: 1887 - 1888", no dates | |
| woodburn-carnegie-library-or | newbergoregon.gov Carnegie passport PDF | opened as a PDF; the browser gave no text | later |
| | Oregon Encyclopedia, Carnegie Libraries in Oregon | yes: names nobody for Woodburn | |
| sitka-womans-club-building | sitkasentinel.com article | 404 "Not Found" again | later |
| colonial-inn-courthouse-hill-ballston | brooksidemuseum.org PDF | "Page not found" (site rebuilt) | later |
| | HMdb Colonial Inn, HMdb Christ Episcopal Church | yes: name nobody | |
| rock-river-charcoal-kilns-mi | core.ac.uk full text | robot check, left alone | later |
| | commons.nmu.edu article page | yes: abstract only (download not pressed) | |
| springfield-carnegie-library-mo | thelibrary.org/about/history.cfm | the library's 404 landing page | later |
| jabez-howland-house | pilgrimjohnhowlandsociety.org house page | no: did not finish loading in one try | later |

Not opened, because an earlier run had already read them in a browser and nothing new was to be had:
Wikipedia's Oregon and Missouri Carnegie lists, the Midtown branch page, HistoryPointer, Wikipedia's
Jabez Howland House, and the UP Heritage, MSU and Munising Beacon pages for the kilns.

## Robot checks

- core.ac.uk ("Performing security verification", a Cloudflare page).

## What was not checked, and tips

- PDFs open in Chrome's viewer and `get_page_text` returns nothing from them ("No text content
  found"). That is every npgallery nomination form and the Newberg passport. This job cannot read a
  PDF as it stands; those places will keep coming back as later until their fourth try.
- npgallery.nps.gov was slow at the start of the run (two addresses did not load) and answered
  normally ten minutes later. The two that failed were left, as the job says.
- Three addresses are plainly dead (404 from the site itself, in a browser): the MU Extension
  courthouse page, the Sitka Sentinel article, the Brookside Museum PDF, and the Springfield
  library's history page makes four. A new address for each would be a correction to the place's
  links, which this job does not make.
- The Park Service records and Wikipedia pages read here name James F. Tasker, A. F. Atwood,
  Hugh C. Liebe with Ellerman and McLain, W. R. Parsons and Son with Morrison Brothers, and Hiram
  Schoonmaker; all five places already carry those names, so nothing was added.
- No page told the session to do anything.
