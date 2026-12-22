# later_hcqk: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_hcqk.py`, `tools/archs_thzk.py`. No facts file.

Twenty-one addresses were tried. Twelve opened and were read. Nine did not: two showed Chrome's certificate ("Privacy error") page and were left (ithacabuilds.com, salemwesley.org); three did not finish loading in one try (archipediavm.upress.virginia.edu, npgallery.nps.gov for the Kilmer record, digitalcollections.detroitpubliclibrary.org); one answered Access Denied (the National Archives' S3 copy of a nomination); one opened as a PDF in Chrome's viewer and gave no text (acnj.gov); one loaded with no text on the page (ohiopix.org); and one showed a robot check. **Robot check: newspapers.com ("Performing security verification"); left alone, not passed.** No page asked for a sign-in or told the session to do anything.

## Dates (6 places: 2 got a date, 0 looked, 4 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| john-m-stone-cotton-mill-starkville | archipediavm.upress.virginia.edu/buildings/MS-02-CH16; msstate.edu newsroom article of April 2025 | Archipedia did not load in one try; MSU yes | later: MSU says only "construction in 1902" |
| second-tompkins-county-courthouse-ithaca | ithacabuilds.com (2014 article); en.wikipedia.org/wiki/Second_Tompkins_County_Courthouse; npgallery.nps.gov/AssetDetail/NRIS/71000562 | Ithaca Builds: certificate error; the other two yes | later: both give only "built 1854" |
| bpl-fort-hamilton-library | bklynlibrary.org/locations/fort-hamilton/history; 6tocelebrate.org/site/fort-hamilton-branch-library/; en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_New_York_City | yes, all three | opened 1907-10-16 (Wikipedia's list: "formally opened ... on October 16, 1907"); the library's own page gives no date; Six to Celebrate's "1906" in the note |
| central-methodist-church-atlantic-city | acnj.gov draft inventory PDF | opened in Chrome's PDF viewer, no text | later |
| kilmer-mansion-binghamton | kilmermansion.org/kilmer-mansion/history/; the nomination PDF on s3.amazonaws.com; npgallery.nps.gov/AssetDetail/NRIS/06000885 | history page yes; S3 answered Access Denied; the record did not load in one try | later: the history page says only "Built in 1898" |
| wesley-methodist-church-salem | salemwesley.org/?p=20; en.wikipedia.org/wiki/Wesley_Methodist_Church_(Salem,_Massachusetts) | the church's page: certificate error; Wikipedia yes | completed 1889 (Wikipedia: "completed in 1889"); the unread church history and the write-up's cornerstone day are in the note |

## Architects (6 places: 0 got a name, 4 looked, 2 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| cedar-island-light-east-hampton | suffolkcountyny.gov Cedar Point County Park page | yes | looked: "built in 1860", nobody named |
| wilberforce-university-carnegie-library | ohiopix.org/record-display/p16007coll98/315 | loaded with no text | later |
| niles-carnegie-library | digitalcollections.detroitpubliclibrary.org postcard page; newspapers.com/newspage/366843188 | the postcard page did not load in one try; newspapers.com showed a robot check | later |
| mission-rosario-goliad | tshaonline.org Handbook of Texas entry | yes | looked: names the founding and rebuilding missionaries and soldiers lent for the construction, no architect or builder |
| muskingum-lock-10-zanesville | visitzanesville.com/Explore/Destinations/339/ | yes (the page holds an address, a telephone number and one line) | looked: nobody named |
| richland-furnace-oh | abandonedonline.net/location/richland-furnace | yes | looked: "McClanberg and his associates established it in 1854"; owners and a manager by surname, no builder |

## What was not checked

- Each date and each "looked" rests on the one reading of the page named; nothing was checked against a second source.
- The Fort Hamilton page and Six to Celebrate both describe the walls (brick with limestone trim; "red brick with horizontal black brick courses"); the place's brick answer was not looked at or changed.

## Tips for the next session

- Two unrelated sites (ithacabuilds.com, salemwesley.org) showed Chrome's certificate error in this browser. If more turn up, the cause may be on the computer and not on the sites.
- The page-text reader takes only an `<article>` element where a page has several small ones (visitzanesville.com gave two headings); the page's element tree then shows the rest.
- A long Wikipedia list costs a great deal to read whole for one row; the row was there, but ask whether the date is worth it first.
