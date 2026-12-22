# later_yrgm: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs; their pages were read in one tab of the owner's Chrome, read only. Wikipedia pages were read from the shell with `tools/page.py`. No new places, no pins, no text about places. Files: `tools/built_yrgm.py`, `tools/archs_qraf.py`.

No page showed a robot check, asked for a sign-in, or told the reader to do anything.

## Dates (built.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| masonic-building-downieville | hmdb.org/m.asp?m=44242 | yes | looked: "replaced by the present building in 1864", no closer date. Wikipedia's Downieville page (shell) does not mention the building |
| juniata-carnegie-hall-museum | juniata.edu/academics/museum; admissions.juniata.edu/academics/museum/facility.php | yes, both | dedicated April 17, 1907 |
| cleburne-carnegie-library-tx | cleburne.net/1562/About-Layland | yes | opened May 25, 1905 |
| | archipediavm.upress.virginia.edu/buildings/TX-02-WC37 | no: did not finish loading in one try | |
| | atlas.thc.texas.gov/Details/5251000731 | yes | "completed in 1905", in the note |
| | Wikipedia: list of Carnegie libraries in Texas (shell) | no: HTTP 429 | |
| two-harbors-carnegie-library-mn | twoharborspubliclibrary.com/library-history/ | yes | grand opening July 20, 1909 |
| hartington-carnegie-library-ne | libraries.ne.gov/hartington/hours-and-location/ and /category/art-gallery | passed on to the front page of hartington.nelibrary.org, which says nothing of the building | looked |
| harrisburg-technical-high-school | Wikipedia's page (shell) | yes | looked: years only (1905, 1910) |

## Architects (archs.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| st-joan-of-arc-church-indianapolis | archindy.org Criterion article (now at criteriononline.com); sjoa.org | yes, both | looked: nobody named |
| mcrae-memorial-sanatorium-alexander-ar | livingnewdeal.org project page | yes | looked: WPA money for a 1935 building, nobody named |
| lincoln-beach-new-orleans | three nola.gov pages; Axios, July 24, 2024 | yes, all four | looked: only today's redevelopment designers named. Axios's 2025 article on the delay was not opened |
| nj-state-sanatorium-glen-gardner-nj | deptest.nj.gov/njnlt/?p=564 | no: ended without loading a page | later |
| north-judson-carnegie-library | blog.library.in.gov/indianas-carnegie-libraries/ | yes | looked: nobody named for North Judson |
| holdrege-carnegie-library-ne | libraries.ne.gov/holdrege/hours-and-location | passed on to the front page of holdregelibrary.org | later: the case-for-support PDF was not opened (a browser may download a PDF) |

## Not checked

- The dates were not compared with any second source beyond the ones named in each row.
- The smoke test was not run in this session: the pull request holds answer files only, and GitHub's check runs it.

## Tips for the next session

- The Nebraska library pages under `libraries.ne.gov/<town>/` have moved to each library's own site (`hartington.nelibrary.org`, `holdregelibrary.org`); the old addresses land on the new front page, so old deep links there give nothing.
- The Indiana State Library blog post says the last Carnegie building completed in Indiana was North Judson's, in 1922; the Atlas gives 1917 (the grant year on Wikipedia's list). Somebody with a source for the building may want to look.
- Juniata's and Cleburne's own pages, HMdb, Living New Deal, the Texas Historical Commission's atlas and nola.gov all open in a browser without any check.
