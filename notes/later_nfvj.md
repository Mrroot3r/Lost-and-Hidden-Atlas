# later_nfvj: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Eighteen places whose page would not open for the dates and architects jobs were tried in one tab of the owner's Chrome, read only. Files: `tools/built_nfvj.py`, `tools/archs_gazs.py`, `tools/facts_vspx.py`.

One place got a date, eight were recorded as looked, nine as later.

## Dates

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| kennard-house-lincoln | history.nebraska.gov, Kennard page | no: robot check ("Performing security verification"), left alone | later |
| dents-run-covered-bridge-laurel-point | Wikipedia, Dents Run Covered Bridge | yes | looked: "built in 1889" only |
| st-augustine-church-new-diggings | Wikipedia; SAH Archipedia node 21449 | yes, both | looked: 1844 only. Facts: material wood; style Greek Revival; Gothic Revival |
| kingstone-lisle-rugby | historicrugby.org front page | yes | looked: "1884 Kingstone Lisle" only |
| clinton-tunnel | Wikipedia, Clinton, Massachusetts | yes | looked: the line was abandoned in 1958; nothing on when the tunnel was built |
| davis-farm-covered-bridge-licking-county | two arcgis.com item pages | no: map pages drawn by script, no text | later |
| bank-of-sparks-nv | National Register form 07001013, read as text from the shell | yes | opened January 1905; note holds the January 15 opening the newspaper announced, "built 1904-1905" and the assessor's 1920. Facts: style, built as |
| mount-washington-carnegie-library | Wikipedia; carnegielibrary.org ?p=717 and ?p=735 | Wikipedia yes; the library's two pages answer "page doesn't exist" | looked: "built in 1900" only |
| masonic-temple-temple-theater-tacoma | Wikipedia | yes | looked: "Built 1927" only. Facts: masonic lodge; style Renaissance |
| old-presbyterian-church-weston-mo | Legends of America, Weston | yes | looked: "built in the 1840s" only |
| clinton-academy-town-house-east-hampton | East Hampton Historical Society, Clinton Academy | yes | looked: "constructed in 1784" only |
| public-hospital-1773-williamsburg-va | colonialwilliamsburg.org/locations/public-hospital/ | no: redirects to an Error 404 page | later |

## Architects

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| battery-hoskins-fort-crockett-galveston | fortwiki.com/Battery_Hoskins | no: robot check, left alone | later |
| ponca-carnegie-library-ne | libraries.ne.gov/ponca/about-us | gone: redirects to the front page of ponca.nelibrary.org, one notice, no history | later |
| idelman-mansion-cheyenne | issuu.com, #1 Properties newsletter | no: "Page not found" (404) | later |
| leland-house-mechanicville | brooksidemuseum.org PDF | no: "Page not found" again | later |
| kansas-city-call-building | kcpl.i8.dgicloud.com, Heeding the Call | no: did not load in one try | later |
| poestenkill-gorge | newyorkhistoryblog.com/2012/03/page/4 | no: "522: Connection timed out" | later |

## Sites that showed a robot check

history.nebraska.gov and fortwiki.com (both the same "Performing security verification" page). Neither was waited at or passed.

## Not checked

- The Bank of Sparks date rests on the Register form's own sentence; the Reno Evening Gazette it cites was not opened.
- No page told the session to do anything.

## Tips

- Wikipedia answered HTTP 429 to the shell all session and opened at once in the browser.
- Several "later" pages are simply gone (issuu, brooksidemuseum.org, carnegielibrary.org ?p=, colonialwilliamsburg.org, libraries.ne.gov/ponca): a further try at the same address will not help. The Ponca library's new site (ponca.nelibrary.org) may have an about page of its own; the place does not list it.
- The Wikipedia article on the Dents Run bridge names builders (W. A. Loar, stonework; Joseph and William Mercer, the wood bridge); nothing was recorded for them here, as the place was handed out for its date only.
