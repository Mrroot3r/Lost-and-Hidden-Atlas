# later_bdgf: the later pile, through the owner's Chrome (December 23, 2026)

Job 13. Twelve places waiting for a build date, read in one tab of the owner's Chrome, read only. No place was waiting for an architect (`archs.py next 6 --tried` handed out none).

One place got a date, seven were recorded as looked, four as later. Three facts rode along (`facts_kttd.py`).

## Each page

| Place | Page | Opened? | What was recorded |
|---|---|---|---|
| shoemaker-covered-bridge-iola | Wikipedia | yes | looked: "constructed in 1881" only |
| | npgallery.nps.gov/AssetDetail/NRIS/79003192 | yes | significant year 1881 only |
| | Register nomination PDF (64000712_text) | not tried: a PDF gives no text in the browser | |
| nicholas-switzer-house-wardensville | Wikipedia | yes | looked: text says 1788, box says 1778 |
| | npgallery.nps.gov/AssetDetail/NRIS/08001238 | yes | significant year 1778 only |
| edward-rutledge-house-charleston | Wikipedia | yes | looked: "built in 1760", "about 1760" |
| beauregard-parish-courthouse-deridder | Wikipedia | yes | **set**: completed 1915 ("Both buildings were completed in 1915"); contract September 1913 kept in the how, not as a start |
| | courthouses.co | yes | "Built: 1914 - 1915", in the note |
| | npgallery.nps.gov/AssetDetail/NRIS/83000490 | yes | significant year 1914, in the note |
| ponca-carnegie-library-ne | libraries.ne.gov/ponca/about-us | sent on to the front page of ponca.nelibrary.org, no history there | later |
| | npgallery.nps.gov/pdfhost/docs/NRHP/Text/64500387.pdf | opened in the PDF viewer, no text to read | |
| | Wikipedia, list of Carnegie libraries in Nebraska | yes | grant April 25, 1911; no building dates |
| swansonville-church-port-ludlow | Peninsula Daily News | yes | "built the church in 1904 and 1905" only |
| | Port Townsend Leader | **robot check** ("Solve this puzzle to prove you are human"), left alone | later |
| chapin-mesa-lookout-mesa-verde | firelookout.org/cohost-co/chapin.html | the site's "page can't be found" | later |
| | firelookout.org 2019 Colorado report (PDF) | not tried: a PDF gives no text in the browser | |
| mcdermott-covered-bridge-langdon | Wikipedia | yes | looked: 1840 bridge lost to a flood in October 1869, this one "built soon afterward"; fact cost $450 |
| | npgallery.nps.gov/AssetDetail/NRIS/73000177 | yes | significant year 1869 only |
| | nh.gov/nhdhr/bridges/p35.html | Page Not Found | |
| griffiths-chapel-williamsville | Wikipedia | yes | looked: "built in 1850" only |
| | npgallery.nps.gov/AssetDetail/NRIS/83001370 | yes | significant year 1850 only |
| pelton-mill-poughkeepsie | Wikipedia | yes | looked: "built about 1834 and rebuilt after the fire of 1854"; fact fire "1854 rebuilt" |
| | npgallery.nps.gov/AssetDetail/NRIS/82001156 | yes | years 1834 and 1854 only |
| | poklib.org/?p=12451 | yes | about the Peltons' house; the factory's fire of 1854 only |
| edgell-covered-bridge-lyme | Valley News | yes | looked: "first constructed 1885" |
| | coveredbridges.net | yes | "built in 1885 by Walter Piper"; fact cost $1,825.27 |
| | nh.gov/nhdhr/bridges/p49.html | Page Not Found | |
| raquette-lake-chapel | adk.bar-z.com/node/1766 | did not load in one try | later |

## Sites that showed a robot check

- ptleader.com (Port Townsend Leader): a letter puzzle. Not passed.

## Tips for the next session

- A PDF opened in Chrome's viewer gives the page-text reader nothing ("No text content found"), so the Park Service's scanned forms and the firelookout.org report cannot be read this way. Their places end as later.
- The New Hampshire Division of Historical Resources' covered-bridge pages at nh.gov/nhdhr/bridges/pNN.html are gone (Page Not Found, not a refusal). Any other covered bridge in the pile that lists one will meet the same.
- libraries.ne.gov/<town>/about-us now sends a browser to <town>.nelibrary.org's front page.
- npgallery.nps.gov/AssetDetail/NRIS/<number> opens in a browser and gives the record (architect, significant years), never a start or a finish.
- The record for Shoemaker Covered Bridge lists T.S. Christian and the one for the Cold River (McDermott) bridge Albert S. Granger under "Architects"; Wikipedia calls both the builder. Neither was recorded here: no place was handed out for a name.

## Not checked

- Nothing in this batch was looked at on the ground or on the aerial; it adds no place and moves no pin.
- The smoke test was not run in the session; the workspace build (`all.sh`) finished without error and `publish.sh` ran `check.py` on the sources with 0 errors.
