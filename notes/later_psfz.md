# later_psfz: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Thirteen places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only; the tab was closed at the end. No new places, no pins, no text about places. Files: `tools/built_psfz.py`, `tools/archs_tdbq.py`, `tools/facts_ppcp.py`.

Twenty-two addresses were tried. Thirteen opened and were read. Nine did not: one showed a robot check, seven were PDFs that the browser showed but gave no text to read, and one PDF did not load in one try.

**Robot check: fortwiki.com** ("Performing security verification", the page title "Just a moment..."). It was left alone, as on the earlier run.

No place got a date or a name. Seven were recorded as looked and six as later; for all six it was the second failed try, so the tool says they rest. Two places got facts from the page read (a cost and wall materials).

## Dates (12 places: 0 got dates, 7 looked, 5 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| forbes-textile-mill-hespeler | cambridgetoday.ca/local-news/historic-hespeler-textile-building-site-project-gets-green-light-5606840 | yes | looked: only "Built in 1863" |
| vermont-covered-bridge-old-sturbridge-village | en.wikipedia.org/wiki/List_of_covered_bridges_in_Massachusetts | yes | looked: 1951 in the Built column (the year it was moved from Dummerston, Vermont); no date for the bridge's first building |
| firestone-building-kc | theclio.com/entry/156437 | yes | looked: only "erected in 1915"; facts: cost $300,000, material concrete; terracotta |
| clay-county-courthouse-liberty-mo | mostateparks.com/.../south-liberty-courthouse-square-hd.pdf | no: a PDF with no text the browser could read | later |
| chestnut-hill-library-carnegie | libwww.freelibrary.org/locations/chestnut-hill-library | yes | only "A new library building was built in 1907" |
| | en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_Pennsylvania | yes | no date for Chestnut Hill |
| | phila.gov/media/20200109130220/Historic-District-Carnegie-Libraries.pdf | no: did not load in one try | later |
| saranac-laboratory-museum | en.wikipedia.org/wiki/Church_Street_Historic_District_(Saranac_Lake,_New_York) | yes | no date for the laboratory |
| | goadirondack.com/entries/historic-saranac-lake | yes | hours and admission only |
| | cdn.lakeplacid.com/.../museum-brochure.pdf | no: a PDF with no text the browser could read | later |
| piermont-bridge-old-pier | en.wikipedia.org/wiki/Piermont_Bridge | yes | looked: only "built by the Boston Bridge Works in 1928" |
| richmond-county-family-courthouse-staten-island | en.wikipedia.org/wiki/Richmond_County_Family_Court | yes | looked: only "built in 1931" |
| himmels-church-covered-bridge-rebuck | en.wikipedia.org/wiki/Himmel's_Church_Covered_Bridge | yes | looked: only "Built in 1874" |
| adair-county-courthouse-columbia | en.wikipedia.org/wiki/Adair_County_Courthouse_(Kentucky) | yes | only "built in 1885" |
| | courthouses.co/us-states/h-l/kentucky/adair-county/ | yes | looked: "constructed in 1885 to 1887", years only; fact: material brick; stone |
| olympia-carnegie-library | en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_Washington_(state) | yes | grant date only (March 20, 1903) |
| | npgallery.nps.gov/GetAsset/130ad3ef-833c-4553-8f92-c3e939c7237a | no: a PDF with no text the browser could read | later |
| brown-covered-bridge-shrewsbury | home.nps.gov/.../Brown_Bridge_NHL_WSecFinal_2021_06_30.pdf | no: a PDF with no text the browser could read | later |

## Architects (1 place: 0 got a name, 0 looked, 1 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| battery-bienvenue | fortwiki.com/Fort_Bienvenue_(Louisiana) | no: robot check | later |
| | richcampanella.com/.../Advocate_Geographies_2020_03_Third-System-Forts.pdf | no: a PDF with no text the browser could read | later |

## What was not checked

- Sources that an earlier run had already read (Parks Canada for the Forbes mill, the city's landmark report for the Staten Island court, the Register text for Himmel's bridge, Wikipedia for Brown Bridge) were not opened again; the rows say "read before" where they lean on them.
- The Adair County courthouse page gives the span 1885 to 1887 in years only. It was recorded as looked, not as a start and a finish, because the page does not say when work began or ended.

## Tips for the next session

- **A PDF is not readable this way.** Chrome shows it, but the page-text tool answers "No text content found" for every one (seven of seven here: mostateparks.com, cdn.lakeplacid.com, richcampanella.com, npgallery.nps.gov/GetAsset, home.nps.gov). A place whose only unread source is a PDF goes to "later" each time and gains nothing from this job; the shell's `form.py` or `page.py` is the road for those.
- Wikipedia, cambridgetoday.ca, theclio.com, libwww.freelibrary.org, goadirondack.com and courthouses.co all open in the browser without trouble.
- No page told the session to do anything.
