# later_whgr: the later pile, through the owner's Chrome (December 21, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_whgr.py`, `tools/archs_fdbe.py`, `tools/facts_tkxc.py`.

Sixteen addresses were tried: twelve opened and were read, one was the site's own "page not found" page, two did not finish loading in one try, and one showed a robot check. **Robot check:** hoxsie.org ("Just a moment... Performing security verification"), left alone. No page asked for a sign-in or told the session to do anything.

## Dates (6 places: 1 got dates, 4 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| ecole-fabrique-saint-francois-io | historicplaces.ca place-lieu.aspx?id=13045 | yes | looked: "construite vers 1830", construction dates given only as the year 1830; material wood, built as a school |
| bpl-eastern-parkway-library | hdc.org .../brooklyn-carnegie-libraries/eastern-parkway-branch/ | the site's "404: Page Not Found" page | later (its second, so it rests): the page is gone, not blocked |
| st-boniface-church-lafayette | homeofpurdue.com, must-see churches in downtown Lafayette | yes | looked: "The current church was built in 1865", spire and tower 1887; style Gothic Revival |
| | lcss.org/history | yes | the school system's timeline puts the second church, at Ninth and North, under 1863: a different year, kept in the row |
| elmira-college-old-campus | en.wikipedia.org/wiki/Elmira_College_Old_Campus | yes | looked: a short article on the district of eight buildings, "Built 1855" and nothing more |
| maryland-block-superior | wisconsinhistory.org/Records/Property/HI17834 | yes | looked: year built 1892; material brick, built as an office building with shops below |
| | npgallery.nps.gov/AssetDetail/NRIS/85001468 | yes | significant year 1892, "Architects: Unknown". The nomination form, a PDF, was left alone |
| mount-sterling-public-library-carnegie | mtsterlingpubliclibrary.org, history of our library | yes | **work begun September 1911, opened May 3, 1913** |

## Architects (6 places: 1 got a name, 2 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| first-christian-church-boulder-tulsa | okhistory.org press release 236931 | yes | names nobody |
| | gpsmycity.com, First Christian Church, Tulsa | yes | looked: it says "Construction began as early as 1902 under architect J. Walton and was brought to completion by V. Slyke in 1920", two surnames with initials from a walking-tour site, with a start that fits no other source. Quoted in the row, no name recorded |
| madison-carnegie-library-oh | madisonohiohistoricalsociety.org/?p=46 | no: did not finish loading in one try | later (its second, so it rests). The tab did arrive at the society's "About" page some seconds afterwards, so the site is not shut to a browser; it was not read |
| forge-farm-warwick | archipediavm.upress.virginia.edu/buildings/RI-01-WA9 | no: did not finish loading in one try | later (its second, so it rests) |
| knox-school-5-thompsons-lake | albanyhilltowns.com/Knox_School_District_No._5 | yes, read in full | looked: "This school was built in 1898" (the marker's words); no architect or builder named; material wood, built as a one-room schoolhouse, now a schoolhouse museum |
| denver-central-carnegie-library-co | artsandvenuesdenver.com, McNichols Civic Center Building | yes | names nobody; "In 1909, the cornerstone ... was laid"; style Greek Revival |
| | history.denverlibrary.org/history-denver-public-library | yes, as far as the end of its part on the Carnegie building | names no architect of it |
| | westword.com, the McNichols Building opens a new chapter | yes | names nobody. **Albert R. Ross** was then recorded from the Atlas's own write-up, which names him (the queue had handed the place out as naming nobody) |
| albany-public-school-9-sheridan-ave | hoxsie.org/2013/04/01/schools_of_albany_1922/ | no: a robot check | later (its second, so it rests) |

## For a person to look at

- **Denver Central Carnegie Library has a fuller set of dates than the map shows.** The library's own history page says "on August 7, 1906, groundbreaking began", "The building was completed in 1909, but the opening was delayed", and "On February 15, 1910, the Denver Public Library opened its new home ... a $430,000 Greek temple". The place already has a row in `tools/built_kcxc.py` (cornerstone 1909, dedicated February 1910, from the write-up). `built.py set` rewrote that row in that older file; this run put the file back as it was, because its pull request may hold only its own files, so the groundbreaking and the exact opening day are not on the map yet. The material (sandstone) and the cost are in the facts file.
- **Mt. Sterling's contractor**: the library's page names "R.C. Carney of Washington Court House, Ohio" as "the primary contractor with a bid of $7,265.02". A builder, not an architect; not recorded, since the place was handed out for its dates only.
- **Places that now rest with a page still unread**: Eastern Parkway Library (the page is gone), the Madison library and Forge Farm (slow pages), Albany School No. 9 (robot check). Each needs another source, not another try.

## Tips for the next run

- After a navigation that "has not finished", the tab can land on the page some seconds later, while the next navigation is under way; a read then fails with a security error. One slow site cost two places here.
- `built.py set` for a place that already has dates writes into the older file that holds the row. Look at which file the tool names before publishing.
