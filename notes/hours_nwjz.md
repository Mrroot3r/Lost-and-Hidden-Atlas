# hours_nwjz: hours for the last 7 waiting churches (Manitoba, Alberta) and a first pass at museums
state: Manitoba, Alberta, Wisconsin, Texas, Iowa
region: mb, ab, wi, tx, ia
date: 2026-11-29
places: 0
file: hours_nwjz.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only seven places of worship waiting anywhere (five in Manitoba, two in Alberta); all seven were looked up, then museums. Five places got hours from the page of whoever runs them, read in the session; nine are recorded `?`.

Hours recorded (the page read is in the file):
- Church of the Transfiguration (Star Edna), near Lamont, Alberta: the Orthodox Church in America's page for Holy Transfiguration, Star (directions "from Lamont, 7 miles north and 2 miles east"; its history, consecrated 1900 and closed 1902 over the dispute, matches the entry). Divine Liturgy on the 2nd Sunday of the month or as scheduled.
- St. Mary's la Prairie, Portage la Prairie: the Diocese of Rupert's Land's page for the parish (Portage la Prairie R1N 2A1). Sunday 10 a.m.
- Lac Ste. Anne Pilgrimage: lacsteannepilgrimage.ca (Catholic Archdiocese of Edmonton), read with the web fetch tool because page.py got a 403. Its schedule page still shows the 2026 timetable; the home page gives 2027 as July 17 to 22. The hours line gives the 2027 dates and the 2026 daily Mass times as an example; re-check next summer.
- Racine Heritage Museum (Racine Carnegie Library): its own Omeka site, 701 Main St., Racine 53403 (the entry says 701 South Main Street).
- Fairlawn Mansion, Superior: Superior Public Museums' own page. The page shows two sets of hours with no season labels (Thursday to Sunday about noon to 3, and Monday to Saturday 10 to 4, Sunday 11 to 4); the shorter set is recorded with a note that the page lists longer hours. Worth a look by someone who can tell which is current.

No church was found to be closed or sold. Nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times
| Place | Page tried | What happened |
|---|---|---|
| Knox Presbyterian, Neepawa | pccweb.ca/knoxneepawa/ (guessed) | 404; two searches found no congregation page, only the Province's and MHS records |
| Old Kildonan Presbyterian, Winnipeg | kildonancommunitychurch.com (Google Sites) | Sunday 10:30 a.m., but Kildonan Community Church's directions (off Main Street, parking "just after" the Kildonan Presbyterian cemetery) do not prove it meets in the 201 John Black Avenue church. Recorded `?`; a lead if someone can confirm |
| Little Britain United Church | canadahelps.org listing | No congregation page found after two searches (interlaketourism.com is a tourism listing) |
| St. Paul's United, Boissevain | mhs.mb.ca | No congregation page found after two searches |
| Layland Museum, Cleburne | cleburne.net/1562/About-Layland | 403 to page.py; the web fetch tool's permission prompt could not be answered in an unattended run |
| Terrell Heritage Museum | discoverterrell.com | Gives Wednesday 10 to 4, Saturday and Sunday 1 to 4, but it is the visitors' bureau's listing, not the Heritage Society's page; not used |
| Carroll County Historical Museum, Carroll, Iowa | cityofcarroll.com | No hours; carrollcountymuseum.org is Carroll County, Indiana (Delphi) |
| Pocahontas County Historical Museum, Laurens | pchistoricalmuseum.blogspot.com | Society's blog gives no opening hours |
| Waupun Heritage Museum | waupun-wisconsin.com | Address only (22 South Madison Street), no hours |

## Tips for the next session
- The cloud shell cannot reach most small-library sites (`*.lib.in.us` resets the connection) or tools.usps.com's data (its location pages come back as an empty template with placeholder hours; the real hours load by script). So the Indiana Carnegie libraries and the 23 New York post offices waiting in `hours.py list` were left unrecorded, not marked `?`: a session with a working browser should do them.
- The web fetch tool reads a page only if its exact address came from a search result in the same session; a guessed address is refused in an unattended run.
- Museums still waiting with no own page found after one search (not marked): Charles City Arts Center, Le Mars Arts Center, New Hampton Carnegie Cultural Center, Eagle Grove museum, Butterfield Trail Museum, Ottawa (Kansas) Carnegie Cultural Center, Carnegie Center for the Arts (Dodge City), Cloud County Historical Museum, Old Jefferson Town, Jackson County Historical Society (Black River Falls; blackrivercountry.net posts a 2026 season series), Lafayette County Historical Society (Darlington), Langlade County museum (Antigo), Throckmorton jail museum, Fort Belknap.
