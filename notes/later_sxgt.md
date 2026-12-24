# later_sxgt: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Fifteen places whose pages would not open for the dates job were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_sxgt.py`, `tools/archs_sxgt.py`, `tools/facts_sxgt.py`. The architects' own later pile was empty (`archs.py next 6 --tried`: "Nothing waits"), so every place here came from `built.py next 6 --tried`.

Twenty-one addresses were tried. Eighteen opened and were read. Three did not: one showed a robot check, one was the site's own "page not found" page, and one did not finish loading in one try. **Robot check: queensburyny.gov** ("Performing security verification"); it was left alone. No page told the session to do anything.

One place got a date, twelve were recorded as looked and two as later (for both it was the second failed try, so the tool says they rest). Seven of the places also got an architect or a builder that the page read for the date happened to name.

## Dates (15 places: 1 got a date, 12 looked, 2 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| iron-river-fire-tower-iron-river | wisconsinhistory.org/Records/Property/HI24653 | yes | looked: only "Year built 1934"; fact material metal |
| hickory-creek-stone-arch-bridge-marvin-chapel-tn | npgallery.nps.gov/AssetDetail/NRIS/87000526 | yes | looked: only the significant year 1912; architect R. M. Crick, as the record lists him |
| highpool-brookville | en.wikipedia.org/wiki/Long_Island_Lutheran_Middle_and_High_School | yes | no building date |
| | scifisland.com/?p=6132 | yes | looked: "built in 1926", project dated 1926 to 1928 in the firm's papers; architect Carrère & Hastings |
| mount-pleasant-covered-bridge-new-germantown | en.wikipedia.org/wiki/Mt._Pleasant_Covered_Bridge | yes | looked: only "constructed in 1918" |
| knox-county-courthouse-rockland | en.wikipedia.org/wiki/Knox_County_Courthouse_(Maine) | yes | **opened 1875** ("opened for business in 1875"); fact cost $83,000; architects Gridley J. F. Bryant and Lewis P. Rogers |
| | courthouses.co/?p=45039 | yes | in the note: "constructed in 1874 to 1875", cost $81,000; the contractors' names |
| land-bank-building-kc | theclio.com/tour/2310, then its stop 3 (theclio.com/tour/2310/3) | yes | looked: only "completed in 1924" |
| ephraim-williams-monument-queensbury | queensburyny.gov/location/ephraim-williams-monument/ | no: robot check | later |
| | en.wikipedia.org/wiki/Battle_of_Lake_George | opened, not read through | |
| stissing-mountain-fire-tower-pine-plains | en.wikipedia.org/wiki/Stissing_Mountain | yes | looked: built "in late 1933", first staffed 1935; fact material steel; builder the CCC |
| bests-covered-bridge-west-windsor | en.wikipedia.org/wiki/Best's_Covered_Bridge | yes | looked: only "built in 1889"; builder Stephen F. Hammond |
| bonham-house-flat-grove-saluda | en.wikipedia.org/wiki/Bonham_House | yes | looked: only "built around 1780"; fact material log |
| fort-lyon-kit-carson-chapel-co | bentcountyheritage.org/?p=3178 | yes | looked: no date for the fort's building or the chapel's |
| hammock-house-beaufort-nc | beaufortartist.blogspot.com/2015/07/hammock-house-was-built-in-1800.html | yes | looked: built 1800, from a letter of October 19, 1800 |
| old-butts-county-courthouse-jackson-ga | en.wikipedia.org/wiki/Butts_County_Courthouse | yes | looked: only "constructed in 1898"; architect Bruce & Morgan, builder J. H. McKenzie & Son |
| | courthouses.co/us-states/states-a-g/georgia/butts-county/ | yes | only "Built: 1897 – 1898" |
| beechwood-briarcliff-manor | en.wikipedia.org/wiki/Beechwood_(Vanderlip_mansion) | yes | looked: first portion 1780, enlarged in the 1890s and after 1906; architects R. H. Robertson and William Welles Bosworth |
| peanut-leap-italian-garden | njpalisades.org/cascade.html | no: the site's "Page not found" | later |
| | njhiking.com/?p=39534 | no: did not finish loading in one try | |

## What was not checked, and judgement calls

- The Knox County courthouse's finish is a bare year from Wikipedia with no start; it was recorded because the page states it as an opening apart from the year it was built. The Land Bank Building's "completed in 1924" was left as looked, since it says no more than the place's year already does.
- Wikipedia's box for the Mt. Pleasant bridge gives "Architect L.M. Wentzel" and, plainly by mistake, "Architectural style Queen M. King". The name was not recorded: on a covered bridge the Register's "architect" is usually the builder, and the page does not say which.
- R. M. Crick is recorded as the Register record lists him, under "Architects"; no page read says what he did on the bridge.
- The architect names come from the pages read for the dates, not from a second source.

## Tips for the next session

- The Park Service's record pages, Wikipedia, courthouses.co, Clio, the Wisconsin Historical Society and Blogspot all opened in the browser without trouble this run.
- A Clio tour address shows only the tour's blurb in the page text; the stop's own page is the same address with `/<stop number>` added.
- njpalisades.org/cascade.html is gone from the site, so that address will fail by any road.
