# later_nbjs: the later pile, December 21, 2026

A scheduled "later" run (PROMPTS.md job 13). Twelve places: six that waited for a build date, six for an architect. No new places, no pins.
Files: `tools/built_nbjs.py`, `tools/archs_ttfx.py`, `tools/facts_cknn.py`.

## What was recorded

| Place | Page tried | Opened? | Recorded |
|---|---|---|---|
| waveland-carnegie-library | waveland.lib.in.us (browser) | yes; its "Read Our Full History" link did not open | date: work begun 1914 ("starting in the fall of 1914"); note: serving since 1915 |
| broome-county-forum-theatre-binghamton | npgallery record 07001451 and broomearenaforum.com/forum-about (browser); Wikipedia (shell) | yes, all three | dates: looked (only "1919"); architect: Herbert Brewster, from the Park Service's record; style fact |
| matt-brewery-utica | Wikipedia: Matt Brewing Company (shell) | yes | looked, no build date |
| coopers-run-baptist-church | Wikipedia (shell; the listed address opens now); npgallery record 83002559 (browser) | yes, both | looked (only "built in 1803"); material stone |
| cape-bear-lighthouse | PEI Lighthouse Society page (browser) | yes | looked (only "built in 1881") |
| stanley-institute-cambridge | Wikipedia (shell) | yes | looked ("built about 1865"); material wood |
| pioneers-park-treasury-columns-lincoln | City of Lincoln Pioneers Park page (browser) | the page opened, but the "Treasury Building Pillars" section stays folded and its text could not be read | later |
| fort-robinson-crawford | history.nebraska.gov/?p=368842 (browser); Wikipedia (shell) | History Nebraska: robot check, left alone; Wikipedia yes, names nobody | later |
| brandywine-springs-park | archipediavm.upress.virginia.edu/buildings/DE-01-MC5 (browser); Wikipedia (shell) | Archipedia did not load in one try; Wikipedia yes, names nobody | later |
| st-roch-chapel-cemetery-new-orleans | neworleanshistorical.org/items/show/1157 and the Clarion Herald page (browser) | yes, both | looked, nobody named; style Gothic, material brick |
| ligonier-carnegie-library | in.gov Ligonier library page (browser); Wikipedia list (shell) | in.gov: "Page Not Found" (the page is gone, not blocked); Wikipedia yes | later |
| marion-carnegie-library-sc | scpictureproject.org Marion County Library (browser) | yes | looked, nobody named; material brick, fire 1920 damaged |

Browser: 11 pages tried, 9 opened and were read (one of them, Lincoln's, only in part), 1 showed a robot check (history.nebraska.gov), 1 did not load (archipediavm.upress.virginia.edu). No page told the session to do anything.

## Not checked

- The Park Service's record for the Binghamton Theatre gives the architect as "Brewster, Herbert"; the nomination form itself was not read.
- The National Register nomination PDFs (a download) were not opened.

## Tips for the next session

- Wikipedia answered the shell again this hour (`tools/page.py -g`), so the HTTP 429 rows in the pile may clear without a browser; that saves the browser for pages the shell cannot reach.
- The Wikipedia address for Cooper's Run Baptist Church with its apostrophe opens as listed.
- lincoln.ne.gov keeps its history in folded sections that the page-text reader does not return, and a screenshot of that tab timed out.
- SAH Archipedia's public address is sah-archipedia.org; the archipediavm.upress.virginia.edu address on Brandywine Springs does not load. Somebody who may edit the place could change that source's address.
- The Town of Ligonier's library page on in.gov is gone for good; the library's own site would be the source to add.
