# hours_ecnw: hours for the last three waiting churches, three Manhattan libraries and nine museums and historic houses
state: several (Manitoba, Mississippi, Oklahoma, New York, Ontario, Alberta, Nova Scotia, British Columbia, Hawaii, Maine, Kentucky, Iowa, North Dakota)
region: several
date: 2026-11-28
places: 0
file: hours_ecnw.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three places of worship were still waiting anywhere, so after them the session took open-to-visitors places (New York first, then museums and house museums elsewhere). Twenty-four were looked up: thirteen got hours or a status from the page of whoever runs them, read in the session; eleven are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Holy Trinity Anglican, Winnipeg: the parish's own Worship page (postcode R3C 1K1). Open.
- Griffin Memorial Chapel, Norman OK: Preservation Oklahoma's Most Endangered Places page gives it as abandoned since the 1990s. Recorded as "No services", not open.
- Epiphany, Seward Park and 67th Street libraries (NYPL): the branch pages (street addresses on the pages match). Friday is given as "until 5 p.m." only, because the week read had a system-wide late opening that Friday.
- Bellevue House, Kingston: Parks Canada hours page (2026 seasons). Open.
- Colborne Lodge, Toronto: City of Toronto page. Open.
- Dickson Store, Alberta: Central Alberta Regional Museums Network page (1928 2 Ave, Dickson). Open.
- O'Dell House Museum, Annapolis Royal: the society's hours page says closed for the season, 2027 hours to come.
- Old Volcano House, Hawaii: Volcano Art Center's page (gallery inside the national park daily 9 to 5).
- Pownalborough Court House, Dresden ME: Lincoln County Historical Association page (23 Court House Rd.).
- Waveland, Lexington KY: Kentucky State Parks page.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Wesley Memorial Methodist, Greenwood MS | searches; aboutgreenwoodmississippi.com | No page of the congregation's or the conference's found; only directories |
| Six Brooklyn Carnegie branches (Pacific, Washington Irving, Saratoga, Eastern Parkway, Stone Avenue, Fort Hamilton) | bklynlibrary.org/locations/... | 403, then a Cloudflare bot check; the web fetch tool's approval went unanswered |
| Astoria Library (Queens) | queenslibrary.org | Picture-code check for bots |
| Old Hastings Mill Store, Vancouver | hastingsmillmuseum.ca | Connection reset, then a page with no hours |
| Ross-Thomson House, Shelburne NS | rossthomson.novascotia.ca | Home page has no hours; /visit-us is 404 |
| Painter-Bernatz Mill (Vesterheim), Decorah | vesterheim.org/visit/ | Cloudflare bot check |
| Campbell House, Grand Forks | grandforkshistory.com | Society pages give programme times only, no opening hours |

## Closed or sold
- Griffin Memorial Chapel, Norman OK: abandoned (Preservation Oklahoma), on a working state hospital's grounds.
- O'Dell House Museum: seasonal, closed now.

## Tips for the next session
- No church waits anywhere now; what is left is mostly post offices (USPS pages give the tools nothing), hotels, theatres and libraries. NYPL branch pages read well with a browser (Playwright) though not with hours.py page.
- Small historical-society museums (Missouri's especially) seldom have a page of their own; searches return directories only.
