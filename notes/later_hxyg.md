# later_hxyg: the later pile, read through the owner's Chrome (December 24, 2026)

A scheduled run of job 13. Eighteen places from `built.py next 6 --tried` (three draws); `archs.py next 6 --tried` said nothing waits. No new places, no pins, no text about places. The files are `tools/built_hxyg.py` and `tools/facts_hxyg.py`.

**Result:** no place got a date. 10 recorded as looked (nothing there), 8 as later. Two fires rode along as facts (Malbone, 1766, the earlier house; Wilkins House, 1942, damaged).

No page showed a robot check, a sign-in or a request to pay. No page told the reader to do anything.

## What would not be read, and why

- **Every PDF opened in Chrome but gave no text.** The browser shows a PDF in its viewer, and the text reader finds nothing there ("No text content found"), whether the PDF is a scan or not. That covers the Park Service's forms (`npgallery.nps.gov/pdfhost/...pdf`, `/GetAsset/...`, `/NRHP/GetAsset/NRHP/..._text`), the Spindle City brochure and the Birmingham walking-tour PDF. A place whose only unread source is a PDF cannot be settled by this job as it stands.
- **The Park Service's record pages (`npgallery.nps.gov/AssetDetail/NRIS/...`) timed out** (504 Gateway Time-out) on both tries, some minutes apart, and one nomination address did not load; its other PDF addresses answered at the same time.
- **Wikipedia opened every time** (it had answered 429 to the shell). Eleven pages; none gave a start or a finish date.

## Each page

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| north-oriental-covered-bridge-meiserville | Wikipedia | yes: a stub, no year | later |
| | npgallery AssetDetail 79002247 | no: 504 time-out | |
| | npgallery 64000715_text | no: did not load | |
| cox-ford-covered-bridge-annapolis | Wikipedia | yes: built 1913 by J. A. Britton | later |
| | National Bridge Inventory row | yes: year built 1913, reconstructed 1977 | |
| | npgallery AssetDetail 78000390 | no: did not load | |
| | npgallery GetAsset 77e0da44 (PDF) | opened, no text | |
| masonic-temple-building-vermilion | npgallery pdfhost 64000654.pdf | opened, no text | later |
| worthing-baker-house-brownville-ne | Wikipedia, oldest buildings in Nebraska | yes: "ca. 1863" only | looked |
| point-montara-light | Wikipedia | yes: tower of 1881 from Mayo Beach, rebuilt here 1928; no day or month | later |
| | npgallery GetAsset 660fe25d (PDF) | opened, no text | |
| manning-manse-billerica | Wikipedia | yes: about 1696; fire 1994 | later |
| | npgallery pdfhost 82001912.pdf | opened, no text | |
| stand-rock-wisconsin-dells | wisconsinhistory.org CS3954 | the Society's own 404 page: the article is gone | looked |
| theresa-free-library | the library's history page | yes: Carnegie offer 1910, vote February 24, 1910; no building or opening date | looked |
| fulton-opera-house-lancaster | Wikipedia | yes: built 1852; October 2, 1873 is the remodelled opera house's opening | looked |
| | SAH Archipedia PA-02-LA12 | yes: 1852, Sloan and Stewart | |
| | thefulton.org/visit | yes: no history | |
| thomas-dodge-homestead-port-washington | Wikipedia | yes: dated to 1721 | looked |
| tomlinson-inn-little-meadows | Maryland Historical Trust NRID 197 | yes: constructed c. 1818 | looked |
| | HMdb 360 and 361 | yes: the Stone House "built in 1816" | |
| malbone-castle-newport | Wikipedia | yes: built 1848-49; the 1741 house burned 1766 | looked; fire fact |
| kutzs-mill-covered-bridge-kutztown | Wikipedia | yes: built 1854, Bitner & Ahrens | later |
| | npgallery 64000705_text (PDF) | opened, no text | |
| cohoes-city-hall | Spindle City brochure (PDF) | opened, no text | later |
| wilkins-house-greenville-sc | Wikipedia | yes: built 1878 (its box says 1876); 1942 attic fire | looked; fire fact |
| | SC Historic Properties Record | yes: constructed 1878 | |
| waters-building-birmingham | npgallery 80000697_text (PDF) | opened, no text | later |
| | visitors bureau walking tour (PDF) | opened, no text | |
| bullion-beck-headframe-eureka | Waymarking (the marker's words) | yes: constructed 1890 | looked |
| | Mining History Association tour page | yes: no date | |
| pont-grandchamp-sainte-genevieve-de-berthier | French Wikipedia | yes: 1918, replacing the bridge of 1883 | looked |

Not opened, because an earlier run had read them or they could hold nothing for a date: the HMdb pages for Stand Rock and Cohoes, the Cow Neck society's pages, Lighthousefriends, the Lighthouse Directory's long northern California page, the three other Stand Rock links, the Malbone, Kutz's Mill and Tomlinson record pages on npgallery (timing out), and the Birmingham district form (a PDF on the same site as the one that gave no text).

## Not checked

- Nothing was read from any PDF. The eight "later" places all hang on one.
- Wikipedia names builders and architects on several of these pages (Britton at Cox Ford, Bitner & Ahrens at Kutz's Mill, Sloan at the Fulton, Davis at Malbone, Cagle at the Wilkins House). This run was handed the places for dates only and recorded no names.

## Tip for the next session

The pile is now mostly places whose unread source is a Register PDF. Until the job has a way to read a PDF's text in the browser, a run will mostly turn Wikipedia's 429s into "looked" and leave the PDFs as "later".
