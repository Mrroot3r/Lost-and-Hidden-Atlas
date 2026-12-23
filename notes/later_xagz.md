# later_xagz: the later pile, read through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Eighteen places: twelve from `built.py next 6 --tried` (two rounds) and six from
`archs.py next 6 --tried`. One tab of its own, read only, closed at the end. No page showed a robot check, a sign-in
or a paywall, and none told the reader to do anything. No new places, no pins, no place text.

Files: `tools/built_xagz.py`, `tools/archs_rxnr.py`, `tools/facts_nzja.py`.

**Counts.** 1 place got dates, 6 were recorded as looked, 11 as later (5 for a date, 6 for an architect).
Of 27 addresses opened in Chrome, 15 gave a page that could be read and 12 did not. Three Wikipedia lists were read
from the shell with `page.py`, which Wikipedia answered this time (a fourth, the Michigan list, answered 429).

## Dates

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| fundy-park-headquarters-alma | historicplaces.ca place 10096 | yes | **set**: begun 1948, completed 1949, from the Register's "Construction Date(s)" line, which prints 1948/01/01 to 1949/01/01 (placeholder days; years only). Fact: material fieldstone. |
| kingston-presbyterian-church-conway | Wikipedia | yes | looked: "built in 1858" only. Fact: material wood; stucco. |
| goehners-marbleworks-lexington-mo | Wikipedia (district) | yes | looked: "c. 1857" only. |
| charles-minor-house-independence-mo | Waymarking; City of Independence list; Wikipedia county list (shell) | yes, all three | looked: the marker says "built ca. 1885"; the lists give name, address and listing date. |
| medical-tower-newark-nj | dana.njit.edu/items/show/45 | no: ended without loading a page | later |
| massachusetts-hall-harvard-cambridge | npgallery pdfhost PDF; Wikipedia | PDF no (did not finish loading); Wikipedia yes | later: Wikipedia gives only "constructed between 1718 and 1720". |
| columbia-covered-bridge-columbia | Wikipedia; nh.gov/nhdhr/bridges/p63.html | Wikipedia yes; nh.gov showed "Page Not Found" | later: Wikipedia says built 1911-12, by Charles Babbitt in 1912. Fact: fire 1911 replaced. |
| alasa-farms-sodus-shakers | Wikipedia | yes | looked: the two Shaker houses "built ... in 1833-1834". |
| fishing-bridge-museum | Wikipedia | yes | looked: "Built in 1931" in the text, "Built 1929" in the box. |
| johnson-county-courthouse-wrightsville-ga | Wikipedia | yes | looked: "built in 1895". Fact: material brick; stone. |
| mary-baker-eddy-house-lynn | Wikipedia; home.nps.gov landmark PDF | Wikipedia yes; PDF no (did not finish loading) | later: Wikipedia gives only "built between 1870 and 1871". |
| mechanic-street-covered-bridge-lancaster | nh.gov/nhdhr/bridges/p59.html; vermontbridges.org; Wikipedia list (shell) | nh.gov "Page Not Found"; vermontbridges its own page-not-found; the list yes | later: the list gives only 1862. |

## Architects

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| reedsburg-carnegie-library | development.reedsburglibrary.org/node/98; Wikipedia list (shell) | no: ended without loading a page; the list yes | later: the list names nobody. |
| tecumseh-carnegie-library-studios | Tecumseh Herald; HMdb 165631 | Herald sent on to mylenaweenews.com, 404; HMdb yes | later: HMdb names nobody. |
| lautenberg-post-office-courthouse-newark | dana-legacy.njit.edu/items/show/131; historynjdc.org | NJIT no: ended without loading a page; the society's page yes | later: the society's page says built in 1933, names nobody. |
| rocky-ford-dam-manhattan | ksoutdoors.gov, both pages | loaded with no text to read | later |
| st-lukes-methodist-church-clinton-ave-albany | empireadc.org nali_322 | loaded with no text to read | later |
| wilberforce-university-carnegie-library | ohiopix.org p16007coll98/315; HMdb 14062; Wikipedia list (shell) | ohiopix loaded with no text to read; HMdb and the list yes | later: neither names anybody. |

## Not checked, and for a person to look at

- **Fundy's dates are bare years from a register's date line**, not from a sentence that says work began and ended.
  They were recorded because the line is headed "Construction Date(s)" and runs from one year to the other; the row's
  "how" says exactly what the page prints. If that reads as too loose, change the row to a "Looked:" one.
- By the same caution, "constructed between 1718 and 1720" (Massachusetts Hall) and "built between 1870 and 1871"
  (the Eddy house) in Wikipedia's prose were not recorded as dates.
- Kingston Presbyterian's Wikipedia box names architects (Otis Eaton; Charles C. Benton and Sons; Walter D. Harper;
  Henry Pyle Little) without saying who did which of the 1858 church and the 1956 building. The place came from the
  dates queue, so nothing was recorded for the architect; Johnson County Courthouse's page likewise names
  Golucke & Stewart, with Wagner & Gorenflo as builder.

## Tips for the next session

- **A PDF does not load in one try through the extension** (npgallery pdfhost, home.nps.gov upload): both
  navigations came back "has not finished". Places whose only unread source is a PDF will not be settled this way.
- **Pages that load with no text to read**: ksoutdoors.gov, empireadc.org, ohiopix.org. They were left as they were,
  not looked into further, so whether a robot check stands behind them is not known.
- **Gone for good, by the look of it**: nh.gov/nhdhr/bridges/pNN.html (the state's own "Page Not Found"), the
  Tecumseh Herald article (404 after the move to mylenaweenews.com), the Vermont Covered Bridge Society's 2006 news
  page, and both NJIT Newark architecture hosts (dana.njit.edu, dana-legacy.njit.edu), which do not answer at all.
- Wikipedia opens in Chrome every time; from the shell it answered three times out of four in this run.
