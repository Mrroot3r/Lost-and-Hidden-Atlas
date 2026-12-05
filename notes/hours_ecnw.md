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

## Second session, 2026-12-05: 32 places of worship
Fifty-seven places of worship were waiting again (no New York church among them except Old St. Ann's in Brooklyn, now a school's building, not looked up). Thirty-two were looked up: ten got hours from the page of whoever runs them, read in the session; twenty-two are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- St. James Cathedral, Toronto: cathedral contact page (106 King Street East). Open Monday to Saturday 10 to 3, Sunday for services.
- Holy Trinity Episcopal, Georgetown KY: parish home page (209 South Broadway).
- Plymouth Congregational, Coconut Grove: church home page (3400 Devon Road; the place's note says 3429, the same campus).
- United Lutheran, Grand Forks: church home page (324 Chestnut Street).
- Cathedral of St. Andrew, Honolulu: cathedral home page (229 Queen Emma Square); open cathedral Wednesdays 11 to 1.
- St. Michael the Archangel, Cordova AK: the Orthodox Church in America's parish page (Cordova; Sunday 10 a.m., lay readers).
- Casa Grande Stone Church (Museum of Casa Grande): museum home page (110 West Florence Blvd.); season September 19 to May 1.
- Presbyterian Kirk, St. George NB: the pastoral charge's worship page (180 Brunswick Street); 1st and 3rd Sundays only.

Not checked: nothing was seen on the ground and no telephone call was made.

### Pages that gave no times, or no page of the church's own (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Government Street UMC, Mobile | downtownmobile.org | A downtown directory only; no congregation page found |
| St. Luke's Memorial Episcopal, Tacoma | ecww.org venue page | Diocese lists only monthly evensongs; no Sunday times. A "saint-lukes" Squarespace site is Auburn, California |
| Church of the Nativity, Union SC | state and encyclopedia pages | No parish page found |
| Our Lady of Purification, Dona Ana; San Jose, La Mesa NM | rcdlc.org parish finder; 12381.sites.ecatholic.com | Diocese site 403 for parish pages; only Mass-time aggregators otherwise |
| Christ Church, Tracy City TN | edtn.org | Diocese lists it (530 10th St) with no times |
| Julia Street UMC, Boaz; St. Mary's, Crompton RI; St. Anthony, Hoven SD; Church of Sainte-Marie, Beauce | searches | Aggregators and directories only |
| Immanuel Lutheran, Springer NM | locator.lcms.org | The listing found is Immanuel, Las Vegas NM, not this church |
| Fogo United Church; Red House Presbyterian, Semora; Maui Jinsha Mission; Padgett's Creek Baptist; First Baptist, Lynn; Chapelle Saint-Bernard, Mont-Tremblant; Old First Presbyterian, Kosciusko; Troy Meeting House | searches | No page of the congregation's own found |
| Immaculate Conception (old church), Sparks NV | icsparks.org | That is the parish's newer church; the old building is used by another congregation, not named |
| B'nai Israel, Grand Forks | bnaiisraelnd.org | Says visitors are welcome at services, but gives no times |
| Lincolnville Center Meeting House | the UCC congregation's About page | Congregation keeps the 1820 meeting house; no service times on the pages read |

### Closed or sold
None found.

### Tips
- The Episcopal Asset Map (episcopalassetmap.org) gives service times for many Episcopal churches, but it is a map listing, so it was not used.
- Twenty-five or so places of worship still wait; most have no page of their own.
