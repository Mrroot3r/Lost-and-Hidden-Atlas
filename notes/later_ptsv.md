# later_ptsv: the later pile, through the owner's Chrome (December 23, 2026)

A scheduled run of job 13. Eighteen places that waited for a build date behind a page that would not open were tried in one tab of the owner's Chrome, read only. No place waited for an architect (`archs.py next 6 --tried` handed out none). No new places, no pins, no text about places.

Result: 3 places got a date, 12 were recorded as looked (nothing there), 3 as later. 27 pages were tried in the browser: 23 opened and were read, 1 opened and was a "404, cannot be found" page, 3 did not load. No site showed a robot check, a sign-in wall or a permission request. No page told the reader to do anything.

## Each page

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| pont-saint-placide-baie-saint-paul | fr.wikipedia.org, Pont de Saint-Placide-de-Charlevoix | yes | looked: "construit en 1926" only. Facts: material wood, cost $2,076.21 |
| baldwin-house-newport | en.wikipedia.org, Charles H. Baldwin House | yes | looked: "built in 1877-78" |
| | npgallery record 71000018 | yes | years 1877, 1878 only |
| otsdawa-baptist-church | en.wikipedia.org, Otsdawa Baptist Church | yes | looked: "built in 1840" |
| bigelow-library-clinton-carnegie | bigelowlibrary.org/library-history/ | yes | looked: "opened in 1902", "dedication in 1903", no day or month and no start |
| | bigelowlibrary.org/status-of-project/ | yes | about a new library that was voted down; nothing on the 1902 building |
| | necarnegies.com/maclinton.htm | yes | the 1901 gift only |
| galion-public-library-carnegie | galioninquirer.com/?p=63713 | yes | **date**: dedicated April 28, 1904 (no start given) |
| first-congregational-walton | en.wikipedia.org, First Congregational Church of Walton | yes | 1840, lengthened 1862, nothing more |
| | npgallery.nps.gov/NRHP/GetAsset/NRHP/15000476_text | no: a file to download, it did not show as a page | **later** |
| draper-observatory-hastings | en.wikipedia.org, Henry Draper Observatory | yes | looked: "built about 1860". Fact: fire, 1905 damaged (the second dome burned and was rebuilt) |
| | hastingshistoricalsociety.org | yes | visiting hours, no history |
| west-engle-mill-covered-bridge-greene-county | daytondailynews.com dedication article | opened, but it is the paper's "404, cannot be found" page: the article is gone | looked |
| | remarkableohio.org marker 27-29 | yes (its lines were read from the shell with page.py, the page being 80,000 characters of menu) | "Built in 1877" only |
| eureka-masonic-college-richland-ms | gcofms.com/SchoolHouse.html | no: the navigation ended without loading a page | **later** |
| fairfield-carnegie-library-ne | libraries.ne.gov/fairfield/about-2/ | yes, but it now redirects to the home page of a new site, fairfieldnepubliclibrary.org, with no history | looked |
| frontier-drugstore-museum-guthrie | drugmuseum.org/ABOUT.html | yes | looked: "Gaffney Building (1890)" only |
| shangri-la-doris-duke-honolulu | en.wikipedia.org, Shangri La (Doris Duke) | yes | looked: "built between 1936 and 1938" |
| | bishopmuseum.org/shangrila/ | yes | tour times and prices only |
| odd-fellows-building-pikeville | en.wikipedia.org, Odd Fellows Building (Pikeville, Kentucky) | yes | looked: "built in 1915". Facts: material brick, floors 3 |
| | npgallery record 84001929 | yes | year 1915 only |
| black-mountain-lookout-bighorn-national-forest | livingnewdeal.org, Black Mountain Lookout Tower | yes | **date**: work begun 1939, completed 1940 ("Started: 1939, Completed: 1940") |
| | fs.usda.gov, Bighorn historic fire lookouts | yes | in the note: "constructed ... in 1939" |
| congress-hall-philadelphia | en.wikipedia.org, Congress Hall | yes | **date**: work begun 1787, completed 1789 ("construction began in 1787 and was completed two years later") |
| delaware-county-courthouse-media | sah-archipedia.org/buildings/PA-02-DE16 | yes | looked: "1849, Samuel Sloan" |
| | courthouses.co, Delaware County | yes | "Built: 1849 - 1851", no start or finish stated |
| vancouver-carnegie-library-wa | cchmuseum.org/?p=228 | no: it had not finished loading in one try | **later** |
| kirkwood-eutaw | npgallery record 76000327 | yes | looked: significant year 1857, architect "Unknown" |

Pages on a place's list that were not opened this time, because an earlier run had already read them and recorded what they say: the Wikipedia lists of Carnegie libraries, Richland Source (Galion), the Wikipedia pages for Eureka, Fairfield, Guthrie, the Clark County museum and Kirkwood, the Cowboy State Daily and Wyoming archaeology pages (Black Mountain), and the two nps.gov pages for Congress Hall. The two ArcGIS items on the Engle Mill bridge are maps. The Register district record 72000023 (Bellevue Avenue) was not opened: the Baldwin House's own record was.

## What was not checked, and things a person might look at

- **Register forms that are files.** The addresses of the form `npgallery.nps.gov/NRHP/GetAsset/...` and `npgallery.nps.gov/GetAsset/...` are PDF downloads, not pages. This job may not download, so those forms stay unread from the browser (Walton, Vancouver; Eureka's was read earlier from the shell). `form.py` is the road to them.
- **Fairfield Carnegie Library, Nebraska.** The write-up gives a cornerstone laid on July 7, 1913 by the Knights of Pythias and a finish that December. No page read this time or last gives those days (Wikipedia and the nomination were recorded as giving only 1913, and the library's old about page is gone), so nothing was recorded from them. Whoever finds the page they came from can record them.
- **Names seen on the way, not recorded** (no place waited for an architect, so `archs.py` was not run): the French Wikipedia page names the contractor of the Saint-Placide bridge as Joseph Normandeau; Wikipedia gives the Baldwin House to William Appleton Potter and Robert Anderson and the Park Service's record to Potter & Robinson; Courthouses.co and SAH Archipedia give the Delaware County Courthouse to Samuel Sloan.
- **Black Mountain Lookout**: "Started: 1939" is Living New Deal's field, taken as the day work began; the Forest Service's own page says only "constructed in 1939". Both are on the row.
- The three "later" places had failed once before, so the tool now lets them rest.

## Tips for the next run

- Wikipedia opens every time in the browser (the shell's trouble was the rate limit), and three or four of its pages can go in one batch.
- daytondailynews.com has moved its site: old article addresses answer with a 404 page.
