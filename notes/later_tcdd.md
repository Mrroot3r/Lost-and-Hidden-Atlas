# later_tcdd: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places from `built.py next 6 --tried` (twice); `archs.py next 6 --tried` had nothing waiting. One tab of its own, read only, closed at the end. The file is `source/tools/built_tcdd.py`.

Result: 2 places got a date, 6 were recorded as looked, 4 as later.

## Each page, whether it opened, and what was recorded

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| nypl-96th-street-library | hdc.org, the 96th Street branch | answered, but 404: the page is gone | |
| | Wikipedia, List of Carnegie libraries in New York City | yes | **set**: opened September 22, 1905 |
| macomb-carnegie-library | visitforgottonia.com, the library | yes | **set**: opened October 28, 1904 |
| obadiah-smith-house-kings-park | Wikipedia; npgallery record 96001422; Patch | yes, all three | none: "about 1708" only |
| mount-sheridan-lookout-yellowstone | nps.gov Heart Lake trailhead; naturalretreats.com; firelookout.org Wyoming list | yes, all three | none: no year of building on any |
| eisenhower-house-newport | Wikipedia; npgallery record 74000043; riparks.ri.gov | yes, all three | none: "built in 1873" (record: 1872) only |
| | fortadams.org, Eisenhower House history | answered, but 404: the page is gone | |
| kochenderfer-covered-bridge-saville | Wikipedia; npgallery record 80003602; hmdb.org m=242041 | yes, all three (1919 only) | |
| | npgallery 64000707_text (the nomination) | not opened: a PDF file | later |
| | the National Bridge Inventory service address | not opened: a data service, not a page about the bridge | |
| le-sueur-county-courthouse-le-center | mncourts.gov courthouse history; Wikipedia; npgallery record 81000682 | yes, all three | none: "built ... in 1896" only |
| | courthouses.co, Le Sueur County | no: did not finish loading in one try | |
| montezuma-county-courthouse-cortez | courthouses.co, Montezuma County | no: did not finish loading in one try | later |
| | the Colorado County Court Houses book at Colorado College | not opened: a PDF file | |
| round-barn-dubuque | Wikipedia; encyclopediadubuque.org | yes, both ("1915", "around 1915") | |
| | npgallery 86001425_text (the form) | not opened: a PDF file | later |
| savanna-carnegie-library | savanna-il.us, public library | answered, but 404: the page is gone | later |
| | Wikipedia, List of Carnegie libraries in Illinois | yes: the grant and the address only | |
| lewis-clark-courthouse-helena | historicmt.org item 721 | yes | none: no building date |
| sir-wilfrid-laurier-house-saint-lin-laurentides | pc.gc.ca heritage designations; fr.wikipedia.org | yes, both | none: "constructed in 1870" only |
| | parks.canada.ca hours page | not opened: an hours page | |

Twenty-three pages opened and were read; three answered 404 (hdc.org, fortadams.org, savanna-il.us); two did not load (both on courthouses.co).

## Robot checks

No page showed a robot check, a sign-in or a paywall. courthouses.co did not finish loading either time and showed nothing to read; why is not known.

## Not checked, and for the next session

- **PDF files were not opened.** Three places (Kochenderfer bridge, the Dubuque round barn, the Montezuma County courthouse) have as their only unread source a PDF (npgallery `..._text` forms, a college-hosted book). This job is read only and may download nothing, and a PDF address may download, so they were left and the places recorded as later. All three now rest. If the owner wants them read, `tools/form.py <reference number>` from the shell is the road for the two Register forms.
- **Savanna** is recorded as later, not as looked: the Atlas's own write-up already gives a cornerstone on August 1, 1905 and an opening on August 15, 1906, but the city's page that would say so is gone and no page read here repeats it. A session that may record from the write-up could set those two dates.
- The pages for the Le Sueur County and Helena courthouses, the Kochenderfer bridge and the Eisenhower House name an architect or builder; each of the first two already has that name on the Atlas, and the other two were not looked into (this run was handed no architect places).
- No page told the session to do anything.

## Leads

None.
