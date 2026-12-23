# later_vmcz: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places that waited for a build date behind a page that would not open; nobody waited for an architect (`archs.py next 6 --tried` handed out none). One tab of the session's own, read only, closed at the end. No page showed a robot check, asked for a sign-in or told the session to do anything.

Four places got a date (two of them bare years), eight were recorded as looked, none as later. Facts that the pages state (wall material, a fire, a cost, a Masonic lodge) ride along in `facts_vmcz.py`.

## Each page

| Place | Page | Opened? | What it gave |
|---|---|---|---|
| old-hardy-county-courthouse-moorefield | Wikipedia article | yes | "1792-93", "about 1833"; no month or day. Looked. |
| bullion-plaza-school-miami | Wikipedia article | yes | "built in 1923" only |
| | National Register record (npgallery) | yes | architects and years only |
| | bullionplazamuseum.org front page | yes | no history on the front page |
| | National Register form (read from the shell with `form.py`) | yes | "constructed in the fall of 1923 and opened for use in March 1924": **opened 1924-03** |
| arlington-hotel-excelsior-springs-mo | Hall of Waters Commercial West district form, Missouri State Parks PDF (shell, `page.py`, whole text layer) | yes | "1899-1900" and the architect, nothing more. Looked. |
| sitka-womans-club-building | HistoryPointer | yes (the browser draws it) | address, other names, listing date; no building date |
| | Daily Sitka Sentinel article | no: the paper's site says Not Found (404); the article is gone | Looked, on the page that was read. |
| sac-county-courthouse-sac-city | Wikipedia article | yes | "built in 1889"; the 1873 courthouse burned by an arsonist in 1888. Looked. |
| corry-carnegie-library-former | library16407.com | yes | "housed the Corry Public Library for almost 80 years"; no date |
| | VisitErie member page | no: the site says the page is not there | Looked. |
| swayne-hall-talladega-college | Wikipedia article | yes | "built in 1857" |
| | Talladega College news page, 2023 | yes | a repair grant; nothing about building. Looked. |
| jesse-hunt-house-lawrenceburg | Historical Marker Database | yes | the marker's "1819 Hunt builds" |
| | sceindy.com | yes (the browser draws it) | "built circa 1820" |
| | Downtown Lawrenceburg district form (shell) | yes | "built in 1818". Looked: three different years, no day. |
| park-college-carnegie-library-mo | The Clio, entry 31744 | yes | first part "completed in 1908": **completed 1908**; the rest begun 1922 and occupied the next April is in the note |
| sioux-city-masonic-temple | Wikipedia article | yes | "built during 1921-1922", cost |
| | National Register form (shell, `form.py`) | yes | "December 9, 1922, opening dedication": **dedicated 1922-12-09** |
| warner-hill-fire-tower-derry | Forest Fire Lookout Association | yes | "constructed in 1939", steel tower |
| | NH Forests and Lands, fire towers page | yes | nothing on this tower |
| | NH Forests and Lands, Tower Quest brochure (PDF) | opened, but the browser gave no text from the PDF | Looked. |
| sombrero-key-light | Wikipedia article | yes | "put in service in 1858" |
| | National Register form (shell, `form.py`) | yes | building "began in 1856", "completed in early 1858", first lighted March 17, 1858: **begun 1856, completed 1858**, the lighting in the note |

## What was not checked

- The Wikipedia list pages for the two Carnegie libraries were not opened again (read before, no dates).
- The Bullion Plaza museum's inner pages were not opened; the Register form already gave the opening.
- The Sioux City form says "1921" is cut over the French doors; that is a reading for the words on the building, not recorded here.

## Tips

- Wikipedia opens every time in the browser, and its stubs almost never carry more than the Register form's years. Where the earlier try read no form, `form.py <reference number>` from the shell is the page that gives a date (three of three here).
- A PDF opened in Chrome gives no text to read; read PDFs from the shell with `page.py` or `form.py`.
