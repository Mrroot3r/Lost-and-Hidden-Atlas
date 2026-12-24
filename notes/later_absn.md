# later_absn: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates job were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_absn.py`, `tools/facts_absn.py`. The architects queue held nothing (`archs.py next 6 --tried`: "Nothing waits"), so there is no architects file.

Twenty-one addresses were tried. Fourteen opened and were read. Seven did not give their text: four National Register pages (npgallery.nps.gov) did not finish loading in one try or answered "504 Gateway Time-out", two newspaper pages opened but the browser returned only an unrelated headline and not the article, and one city PDF opened with no text the browser could read. **No page showed a robot check.** One page (ConstructConnect) laid a sign-up form over part of itself; what showed without it was read and the form was left alone. No page told the session to do anything.

No place got a date. Five were recorded as looked and seven as later; for all seven it was the second failed try, so the tool says they rest.

## Dates (12 places: 0 got dates, 5 looked, 7 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| flint-covered-bridge-tunbridge | en.wikipedia.org/wiki/Flint_Covered_Bridge | yes: "built in 1845" only | later (see next rows) |
| | npgallery.nps.gov/AssetDetail/NRIS/74000239 | no: did not finish loading | |
| | projects.constructconnect.com (the 2026 repair) | yes, in part (sign-up form over the rest): no build date | |
| lone-tree-saloon-brownville-ne | nebraskapassport.com (Lone Tree Saloon) | yes: built as a saloon, Italianate, "after 160 years", no year | looked; facts built_as, style, now |
| | en.wikipedia.org/wiki/List_of_the_oldest_buildings_in_Nebraska | opened; its row was found but not read through, and nothing was taken from it | |
| holladay-distillery-weston-mo | mccormickdistilling.com (now holladaydistillery.com) and its History page | yes: "founded this distillery in 1856", no building date | later (see next rows) |
| | kshb.com (2026 article) | yes: no date | |
| | plattecountylandmark.com (2019-05-31) | page opened, article text not returned | |
| greentree-whitney-estate-manhasset | en.wikipedia.org/wiki/Greentree | yes: "constructed ... in 1904", "Opened 1904" | looked |
| ymca-tacoma-market-street | npgallery.nps.gov/AssetDetail/NRIS/83003353 | yes: significant years 1908, 1909; no start or finish | later (see next row) |
| | cms.tacoma.gov landmarks register PDF | opened, no readable text | |
| fuller-bemis-house-waltham | npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001495.pdf | no: did not finish loading | later |
| peralta-adobe-san-jose-ca | npgallery.nps.gov/NRHP/GetAsset/NRHP/73000454_text | no: did not finish loading | later |
| sand-mountain-lookout-santiam-pass | firelookout.com/or/sandmtn.html | yes, whole: established 1932, cab burned 1968, tower erected 1989 (bare years) | looked; fact fire "1968 replaced" |
| dyckman-farmhouse-manhattan | en.wikipedia.org/wiki/Dyckman_House | yes (through the history sections): c. 1783-1785, sources disagree on the year | looked; facts style, material, built_as, now |
| trinity-lutheran-church-petit-jean-mountain | npgallery.nps.gov/AssetDetail/NRIS/76000396 | no: 504 Gateway Time-out | later |
| genesee-county-courthouse-batavia | geneseeny.gov Old Courthouse | yes: constructed 1841, first court session 1843 | looked; facts material, style |
| | courthouses.co/?p=11780 | yes: "Built: 1841 - 1843" | |
| | en.wikipedia.org/wiki/Genesee_County_Courthouse_(New_York) | opened: Wikipedia has no article of that name | |
| camp-intermission-lake-colby | adirondackdailyenterprise.com (2016), which now redirects to dailygazette.com | page opened, article text not returned | later |

## Not checked

- The dates were not looked for anywhere but the addresses the tool listed.
- The Register forms that are offered only as a download (the Tacoma YMCA's among them) were not opened: this job downloads nothing.

## Tips for the next session

- npgallery.nps.gov was slow or down for most of this run (one record of five opened). A place whose only unread source is on that site is better tried on a day it answers.
- The Wikipedia address for the Genesee County Courthouse in the place data leads to no article; courthouses.co gives "Architect: Holland Company", which reads as the land company and not a designer, and was not recorded.
- The Adirondack Daily Enterprise's 2016 articles now redirect to dailygazette.com, where the browser's text reader returns a sidebar headline only.
