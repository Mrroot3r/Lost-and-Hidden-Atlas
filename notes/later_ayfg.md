# later_ayfg: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates job were tried again in one tab of the owner's Chrome, read only; the tab was closed at the end. No new places, no pins, no text about places. `archs.py next 6 --tried` said nothing waits for an architect. Files: `tools/built_ayfg.py`, `tools/archs_ayfg.py`, `tools/facts_ayfg.py`.

Twenty-one addresses were tried. Seventeen opened and were read, two of them as the site's own "page not found" page. Two did not finish loading in one try and were left: one National Register record on npgallery.nps.gov and one PDF on home.nps.gov. **No site showed a robot check**, a sign-in or a payment wall. No page told the reader to do anything.

Two places got a date, seven were recorded as looked, three as later (for all three the second failed try, so the tool says they rest). Five places got a name along the way: two an architect, three a builder (one place both).

| Place | Pages tried in the browser | Opened? | Recorded |
|---|---|---|---|
| site-historique-rapide-danseur | historicplaces.ca, place 11151 | yes | looked: laid out from 1941, no dates. Fact: material stone. The page names Charles-Auguste Dion as designer, which the map already had. |
| first-national-bank-monette | npgallery NRIS 07001423; Wikipedia | npgallery did not finish loading; Wikipedia yes | later: Wikipedia gives only "built 1918" |
| sampson-white-joiner-shop-duxbury | home.nps.gov executive summary PDF; udel.edu; popularwoodworking.com | PDF did not finish loading; the other two yes | later: only the painted 1789 |
| brotherhood-winery | Wikipedia; brotherhood-winery.com/tours; hmdb.org marker 105637 | all yes | looked: founded 1839, cellars dug in the late 19th century, no dates |
| southbury-training-school-ct | Wikipedia; npgallery NRIS 92000368 | both yes | looked: 1930s, 1940, no dates. Architect: Edwin A. Salmon (the record adds "et al.") |
| sarah-orne-jewett-house-south-berwick | Wikipedia; historicnewengland.org property page | both yes | date: work begun 1774 ("Starting construction in 1774"); no finish given |
| stephens-county-courthouse-toccoa-ga | Wikipedia | yes | date: completed 1908; no start given. Architect H. L. Lewman, builder Falls City Construction Co. (as the Register record lists them, through Wikipedia) |
| dingleton-hill-covered-bridge-cornish | Wikipedia; nh.gov/nhdhr/bridges/p43.html | Wikipedia yes; nh.gov opened as "Page Not Found" | looked: built 1882. Builder James Tasker; fact: cost $812 |
| gilbert-mansion-nashville | Wikipedia | yes | looked: built 1908 for Joseph Lightman, no dates |
| lowell-covered-bridge-lowell-or | Wikipedia | yes | looked: built and opened 1945, no start, no day or month |
| barkhurst-mill-covered-bridge-chesterhill | Wikipedia | yes | looked: built 1872. Builder Benjamin and John Pierpoint |
| whiting-carnegie-library | whiting.lib.in.us/library-history | opened as "This page doesn't seem to exist" | later: Wikipedia's long list of Indiana Carnegie libraries was not read |

## Not checked

- The dates and names were taken from the pages as read; none was checked against a second source.
- The Register forms that are PDFs (Stephens County Courthouse, Gilbert Mansion) and the other npgallery records of the second six places were not opened: the Wikipedia page that had failed before was read instead.
- Barkhurst Mill: Wikipedia also calls the bridge "a work of John Shrake and of E.W. Kirby" from the Register record without saying what each did, so neither was recorded as architect; the row says so.
- Southbury: "et al." in the record means other architects are not named there.

## Tips for the next session

- Wikipedia opens every time in the browser, and most of this pile's failures were Wikipedia answering 429 to the shell. It usually gives "built in" a year and no more.
- npgallery.nps.gov is uneven: one record hung, the next loaded at once. A PDF on home.nps.gov does not come back as a page the tab can confirm.
- Two listed addresses are dead and will never open: `nh.gov/nhdhr/bridges/p43.html` and `whiting.lib.in.us/library-history`.
