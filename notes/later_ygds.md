# later_ygds: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twenty-four places whose pages would not open for the dates and architects jobs were tried again, in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_ygds.py` (12 places), `tools/archs_weqx.py` (12 places), `tools/facts_aqcw.py` (one cost).

One place got a date, eleven were recorded as looked, twelve as later.

**Robot checks, left alone ("Performing security verification"): www.bhamwiki.com (one page), history.nebraska.gov (two pages), hoxsie.org (two pages), exploregeorgia.org (one page).** No page asked for a sign-in or told the session to do anything.

## Each page, and what was recorded

Pages marked "shell" were read with `tools/page.py` or `tools/form.py`; the rest in the browser.

Dates:

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| maui-jinsha-mission-wailuku | Register form 78001028 (shell) | yes | **begun 1915-10** ("Actual construction began in October, 1915"); no finish given |
| ulster-county-courthouse-kingston | Wikipedia, Kingston Stockade District (shell); Friends of Historic Kingston tour PDF (no text in the browser; read from the shell) | yes | looked: "built in 1818" only |
| lincoln-carnegie-library-ca | Wikipedia list of Carnegie libraries in California (shell) | yes | looked: the table's "Dec 13, 1907" and $6,000, no building dates |
| jackson-house-portsmouth | Wikipedia (shell); Historic New England, Jackson House | yes; the browser gave only the page's land-history text | looked: "Built in 1664" only |
| st-francis-de-sales-paducah | Wikipedia (429 from the shell; opened in the browser) | yes | looked: "built in 1899" only |
| st-lukes-methodist-church-clinton-ave-albany | empireadc.org nali_322; Wikipedia, Clinton Avenue Historic District; NYGenWeb Albany churches | empireadc gave no text; the other two yes | later (Wikipedia: built 1883; NYGenWeb is a list of today's addresses) |
| morris-harris-farmstead-perry-ks | Kansas Historical Society, Jefferson County listings (shell) | yes | looked: "built for Morris Harris in 1909" |
| seavey-flarsheim-building-kc | Clio tour 3025/20 | yes | looked: "completed in 1902", a year only |
| albany-covered-bridge-albany-nh | Clio entry 198332; fs.usda.gov; nh.gov/nhdhr/bridges/p93.html | yes; yes; the state's page says "Page Not Found" | looked: built 1858, no month; cost $1,300 kept as a fact |
| knox-headquarters-vails-gate | Wikipedia (shell) | yes | looked: "built in 1754" (its box says 1755) |
| foreign-mission-school-stewards-house-cornwall | Wikipedia, doi.gov, Buildings of New England, HMdb (all shell) | yes | looked: no date for the house |
| madison-avenue-presbyterian-church-albany | hoxsie.org (the Ogdens); pewsearch (shell) | robot check; yes | later |

Architects:

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| bessemer-carnegie-library-al | bhamwiki.com | robot check | later |
| west-point-carnegie-library-ms | archipediavm.upress.virginia.edu MS-02-PR12 | did not load in one try | later |
| firemans-fountain-chattanooga | Register record 79002438 (shell) | 504, form a placeholder | later |
| norris-house-mccook | history.nebraska.gov | robot check | later |
| albany-public-school-9-sheridan-ave | hoxsie.org (schools of Albany, 1922) | robot check | later |
| bulow-plantation-ruins | floridastateparks.org | opened, no text given | later |
| spring-valley-iron-furnace-tower-wi | the Forest History Association PDF | not tried: a PDF gives the browser no text | later |
| union-carnegie-library-or | two PDFs that answered 404 before | not tried, for the same reason | later |
| noble-hill-school-cassville | exploregeorgia.org | robot check | later |
| hermits-castle-erving | mass.gov, the Erving draft plan | opened: "We can't find that page" (404) | looked: the document is gone; earlier sources name nobody |
| alliance-carnegie-library-ne | history.nebraska.gov | robot check | later |
| muscatatuck-state-school-in | dvidshub.net printable 384777; dishis.sitehost.iu.edu | did not finish loading; Chrome's "Privacy error" page, left alone | later |

## Not checked

- No date or name here was checked against a second source.
- Wikipedia names William Bull as the builder of Knox's Headquarters and Richard Jackson as the builder of his own house. Neither was recorded: these places were handed out for dates, not names.

## Tips for the next session

- The browser's page-text reader gives nothing for a PDF. `tools/page.py` read the Friends of Historic Kingston PDF from the shell.
- Wikipedia answered 429 to the shell for two pages and opened in the browser at once. `tools/form.py` read the Maui form, which gave the one date of the run.
- theclio.com and fs.usda.gov open in the browser with no check.
- A mass.gov address ending `/download` would start a download if the file were there. This one was a 404; such addresses are better left alone.
