# later_msdt: the later pile, through the owner's Chrome (December 21, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_msdt.py`, `tools/archs_zswx.py`, `tools/facts_aaes.py`.

Sixteen addresses were tried: twelve opened and were read, two did not finish loading in one try, and two were sent on to another site's front page. **No page showed a robot check**, and none asked for a sign-in, a payment or a permission. No page told the reader to do anything.

## Dates (6 places: 1 got a date, 4 looked, 1 later; and 1 date for a place on the architects list)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| carnegie-library-midland | archipediavm.upress.virginia.edu/buildings/PA-01-BE35 | no: did not finish loading in one try | later (its second, so it rests) |
| | beaverlibraries.org/Libraries/Midland | yes | events only, nothing about the building |
| maxon-mills-wassaic | wassaicproject.org/about/the-hamlet-of-wassaic | yes | looked: "followed by Maxon Mills in the 1950s"; seven floors, now an art exhibition space |
| dorcas-carey-public-library-carnegie | dorcascarey.sb10.oplin.org/about/history | no: did not finish loading in one try | not read |
| | waymarking.com waymark WM5RP7 | yes | **opened October 19, 1906** (the write-up calls that day the dedication: kept in the note); material brick |
| kansas-city-southern-railway-building-mo | en.wikipedia.org, the building's article | yes | looked: "built in 1914" only; style Early Commercial |
| christ-church-binghamton | en.wikipedia.org, Christ Church (Binghamton, New York) | yes | "built between 1853 and 1855" |
| | wicz.com, Binghamton's oldest church | yes | looked: a new building needed by 1853, two years to build, spire about 50 years later; no day or start named; style Gothic Revival |
| crum-creek-church | en.wikipedia.org, Oppenheim and St. Johnsville Union Society Church | yes | "built in 1853", brick cladding 1907 |
| | crumcreekchurchny.blogspot.com | yes | looked: constructed 1853, moved about 40 feet in 1906 before the brick (Wikipedia says the brick came in 1907); material wood and brick |
| littleton-carnegie-library-co | littletonco.gov, Carnegie Library (read for the architect) | yes | **opened August 31, 1917**; funds released July 1916 |

The Littleton row in `built_crnz.py` said "Looked" although the city's page had answered 403; the new row in `built_msdt.py` carries the date, and the build shows it.

## Architects (6 places: 1 got a name, 4 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| bloomfield-carnegie-library-ne | nlc.nebraska.gov/history/libraryfoundingdates.aspx | yes, as far as the Bloomfield row | looked: Carnegie building in other use, founded 1906 (or 1908); the table names no architects at all |
| st-marys-church-strawberry-hill-kck | theclio.com/entry/156470 | yes | looked: cornerstone 1890, dedicated June 21, 1903, limestone; nobody named |
| greenfield-carnegie-library-restaurant | blog.library.in.gov/indianas-carnegie-libraries/ | yes | looked: Greenfield appears only for a refused $30,000 request; no architect for it |
| littleton-carnegie-library-co | littletonco.gov, Carnegie Library | yes | **Jacques Benedict** (given as Jacques Jules Benois Benedict); contractors V. W. Robbins and the Watts Brothers; style Italian Renaissance, buff brick, now a restaurant |
| dowagiac-carnegie-library | leaderpub.com/?p=837998 and ?p=845945 | no: both sent on to a front page at heraldpalladium.com | later (its second, so it rests): the articles seem to be gone, not blocked |
| van-buren-carnegie-library | vbpl.lib.in.us | yes | looked: the home page has notices only |

## Not checked

- The Wikipedia lists of Carnegie libraries and the National Register PDF listed for some places were not opened again: earlier runs had read them.
- The phone-size smoke test was run on the workspace build with the Littleton library and passed (no page errors).

## Tips

- archipediavm.upress.virginia.edu has now failed to load in the browser in two runs; the two oplin.org library pages hung the same way.
- leaderpub.com's old `?p=` addresses now land on the Herald-Palladium's front page.
