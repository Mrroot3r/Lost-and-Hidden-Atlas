# later_ttzn: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_ttzn.py`, `tools/archs_dmxr.py`, `tools/facts_mkbd.py` (one fact, a cost).

Eighteen addresses were tried. Thirteen opened and were read. Five did not: one showed a robot check, one did not finish loading, one ended without loading a page, one was a PDF that opened with no text that could be read, and one was the site's own "page not found" page. **Robot check, left alone: www.loc.gov (one page)**, "Just a moment... Performing security verification". No page asked for a sign-in or told the session to do anything.

No place got a date or a name. Eight were recorded as looked and four as later; for all four it was the second failed try, so the tool says they rest.

## Dates (6 places: 0 got dates, 5 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| landsford-plantation-house | npgallery.nps.gov/AssetDetail/NRIS/86003520 | no: did not finish loading in one try (the first page of the run; the same site opened minutes later for other records) | later |
| jacksonville-terminal-complex-fl | npgallery.nps.gov/AssetDetail/NRIS/76000590 | yes | looked: significant years 1898 and 1919, no day |
| | en.wikipedia.org/wiki/Prime_F._Osborn_III_Convention_Center | yes | the second Union Station "opened in 1919", a year only, no start |
| rudolf-hotel-valley-city | npgallery.nps.gov/AssetDetail/NRIS/83001926 | yes | looked: significant years 1907 and 1909 |
| | en.wikipedia.org/wiki/Rudolf_Hotel | yes | "built in 1907" only |
| weston-methodist-church-mo | en.wikipedia.org/wiki/Weston_Historic_District | yes | looked: "Methodist Church (1868)", a year only |
| jonathan-child-house-rochester | libraryweb.org/rochimag/architecture/AdaptiveReuse/JonathanChild/JonathanChild.htm | yes (it answered 403 to the shell) | looked: "Date Built: ca. 1835-1837" |
| | npgallery.nps.gov/AssetDetail/NRIS/71000543 | yes | significant years 1837, 1838, 1849 |
| london-public-library-carnegie | mylondonlibrary.org/?p=12 | yes | looked: "Since 1905" only |
| | skipexplores.blogspot.com/2019/04/london-public-library.html | yes | built in 1905 with a $10,000 Carnegie grant, a year only |
| | clcohio.org/member-libraries/london-public-library/ | yes (it led to a 2014 news item) | no building date |

## Architects (6 places: 0 got a name, 3 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| cleveland-roller-mill-nm | clevelandrollermillmuseum.org | yes | looked: the home page gives only the name and that the museum is closed until May 29, 2027 |
| erie-station-elmira | loc.gov/item/ny0497/ | no: robot check, left alone | later |
| gallatin-reformed-church | historypointer.com/nris/resource/100006759 | yes | looked: address, listing date, other names; nobody named |
| moose-lake-state-hospital-mn | livingnewdeal.org/projects/minnesota-correctional-facility-moose-lake-mn/ | yes (it answered 403 to the shell) | looked: a PWA allotment, the list of buildings, nobody named; the fact cost $2,181,500 as the page quotes it |
| lautenberg-post-office-courthouse-newark | dana-legacy.njit.edu/items/show/131 | no: the navigation ended without loading a page | later |
| union-carnegie-library-or | newbergoregon.gov ... carnegie20passport20online.pdf | no: the PDF opened but gave no text | later |
| | oregon.gov/oprd/OH/Documents/OR_UnionCounty_LaGrandeCarnegieLibrary_form_senttoNPS.pdf | no: 404 page not found | |

## Not checked, and for a person

- Wikipedia's list of Carnegie libraries in Ohio was not opened for the London library; the three other pages give a year only.
- Pages met on the way name architects for places that were handed out for a date, not a name, so nothing was recorded from them here: the Park Service's record gives Kenneth M. Murchison and W.B.W. Howe for the Jacksonville terminal, John W. Ross for the Rudolf Hotel, and "Bragdon, Claude; et al." for the Jonathan Child House district; the Rochester library's page says "Architect/Builder: S.P. Hastings (possibly)", which is a guess and not a name.

## Tips

- The browser reads a PDF as a picture: `get_page_text` finds no text in one. A place whose only sources are PDFs will not be settled by this job.
- The first navigation of a run may not finish; the same site answered at once a few minutes later.
