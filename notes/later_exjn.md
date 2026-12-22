# later_exjn: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_exjn.py`, `tools/archs_wtam.py`, `tools/facts_eevq.py` (one fact: the style of the Durango library, as its source names it).

Twenty addresses were tried. Twelve opened and were read. Eight did not: two showed a robot check, three did not finish loading in one try, two were PDFs that opened in the browser's PDF viewer with no text that could be read, and one was the site's own "page not found" page.

**Robot checks (left alone, not passed):** `fortwiki.com` and `core.ac.uk`, both "Performing security verification".

One place got a name. Four were recorded as looked and seven as later; for all seven it was the second failed try, so the tool says they rest.

## Dates (6 places: 0 got dates, 3 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| irwin-bank-building-rensselaer | Wikipedia, W. P. Irwin Bank Building | yes | looked: only "originally built in 1873", rear wing 1905 |
| washington-court-house-carnegie-library | cplwcho.org/hrsloc | yes | hours only, no history |
| | recordherald.com/?p=39692 | yes | looked: only "opened in 1904, according to" the director |
| cobalt-mining-museum | Wikipedia, Cobalt, Ontario | yes | looked: a mining district; no building's start or finish |
| oak-hill-school-house-marshall | Wikipedia, Oak Hill School House | yes | only "built about 1934" |
| | npgallery.nps.gov/AssetDetail/NRIS/100003339 | no, did not finish loading | |
| | npgallery.nps.gov/GetAsset/5294b9c1-… (the form, a PDF) | opened, no readable text | later |
| hiawatha-rooming-house-excelsior-springs-mo | npgallery.nps.gov/GetAsset/fb78e52d-… (the district form, a PDF) | opened, no readable text | later |
| st-georges-masonic-temple-schenectady | parks.ny.gov nomination PDF | no: sent on to parks.ny.gov/sites/default/files/… , "Page Not Found" | later |

## Architects (6 places: 1 got a name, 1 looked, 4 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| durango-carnegie-library-co | sah-archipedia.org/node/9087 | yes | **William E. Fisher; Arthur A. Fisher** ("1907, William E. and Arthur A. Fisher. 1967, addition, George King. 1993, restoration and addition, R. Michael Bell."); style Beaux-Arts |
| | Wikipedia, List of Carnegie libraries in Colorado | yes | "Completed in 1906", names nobody |
| voorheesville-depot | globalsecurity.org/military/facility/voorheesville.htm | yes | looked: built 1941, names nobody |
| kloman-charcoal-kilns-wilson-mi | commons.nmu.edu/upper_country/vol9/iss1/2 | yes | abstract only, names nobody |
| | core.ac.uk/download/524789615.pdf | no, robot check | later |
| jabez-howland-house | Wikipedia, Jabez Howland House | yes | "built by Jacob Mitchell" in 1667, the first owner |
| | pilgrimjohnhowlandsociety.org/The_Jabez_Howland_House | no, did not finish loading | later |
| battery-hoskins-fort-crockett-galveston | Wikipedia, Fort Crockett | yes | names nobody for the battery |
| | fortwiki.com/Battery_Hoskins | no, robot check | later |
| kansas-city-call-building | kcpl.i8.dgicloud.com/this-week-kc-history/heeding-call | no, did not finish loading | later |

## What was not checked

- The Durango names rest on SAH Archipedia alone. The same entry says 1907; Wikipedia's list says "Completed in 1906". No date was recorded for the place by this run.
- The Ohio list of Carnegie libraries on Wikipedia and the Waymarking page for Washington Court House were not opened again (an earlier run read Waymarking: "Year Built 1903").
- The Metroplex page for St. George's Masonic Temple was not opened again (an earlier run read it: no dates).

## Tips for the next session

- A National Register form on npgallery (`GetAsset/…`) opens in Chrome's PDF viewer and the page-text reader gets nothing from it: a PDF is not readable this way. The same will hold for any source that is a PDF.
- New York's nomination for St. George's Lodge No. 6 is not at the address on the place (now "Page Not Found" after a redirect to `parks.ny.gov/sites/default/files/`); `form.py` may know the present address.
- No page told the session to do anything.
