# hours_kssm: the last 27 places waiting for hours (4 Prairie churches, then hotels, theatres and shops)
state: several (Alberta, Saskatchewan, and hotels in eleven states and Manitoba)
region: several
date: 2026-12-02
places: 0
file: hours_kssm.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `hours.py` counted 27 places that take visitors and had no hours: 4 churches (2 in Alberta, 2 in Saskatchewan) and 23 others, nearly all working hotels. All 27 were looked up; 4 got hours from the page of whoever runs them, read in the session, and 23 are recorded `?`. After this batch nothing waits for the hours job.

Hours recorded:
- St. Ambrose Anglican, Redcliff AB: the Anglican Diocese of Calgary's "Find a church" page, which gives 505 5th Street SE, Redcliff (the place's address). Sunday 10 a.m.; now marked open.
- Russo Greek Orthodox Church of St. Peter and St. Paul, Willingdon AB: the Orthodox Church in America's parish page (SS. Peter and Paul, Dickie Bush, on Highway 857 about 15 km north of Willingdon, mailing address Smoky Lake). The Register coordinate is about that far north of Willingdon, so it is taken to be this church; a person may want to confirm. Liturgy on the third Sunday of the month; now marked open.
- Gaiety Theatre, Gravelbourg SK: the Town of Gravelbourg's arts and culture page (412 Main Street). It gives no times, only that the theatre opens for shows and events and holds trivia on the first Friday of the month. The theatre itself has only a Facebook page.
- Olympic Hotel (Fairmont Olympic), Seattle: Fairmont's own page for The George, the hotel's restaurant (breakfast and dinner times).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Mary's Anglican, Maple Creek SK | quappelle.anglican.ca churches list and churches-and-clergy page | Maple Creek not listed; no parish page found. **May no longer be a working parish**: worth a look |
| Stone Church on Whyte Street, Heward SK | Register page; searches | No owner's page; the Register does not say whether it is used |
| Vilna Pool Hall and Barbershop AB | searches; only news and tourism directories (Lakeland Today, tourismealberta.ca) | No page of the society that runs it |
| Isaac Staples' sawmill, Stillwater MN | Staples Mill Antiques: only directories found; downtowndifferent.com timed out | |
| Warner Theatre, Atlantic City NJ | caesars.com page for "The Hook", the show staged there | **The page says that show's final performance was September 6, 2026**; no later use of the theatre found. Check the place text |
| Tutwiler, Birmingham; Graduate Providence; Embassy Suites Portland (Multnomah); Hilton Garden Inn Kalamazoo (Masonic Temple) | hilton.com hotel pages | Refused (403) |
| Bellevue, Philadelphia | hyatt.com | Refused (429) |
| Fort Garry Hotel, Winnipeg | fortgarryhotel.com | Drawn by script; nothing read |
| Park Place Hotel, Traverse City | park-place.com | Would not connect |
| Dennis Hotel (Bally's), Atlantic City | casinos.ballys.com | Would not connect |
| Broadview (Drury), Wichita; Magnolia, Dallas; Hard Rock Sioux City (Battery Building) | the hotels' own pages | Read, but give no hours |
| Great Southern Hotel and Southern Theatre, Columbus | capa.com venue page (21 E. Main St.) | No box-office or opening hours |
| Wellsworth Hotel (American Optical), Southbridge MA | searches | Only booking sites; no own page found |
| Ladysmith Carnegie Library B&B, Ladysmith WI | searches | Only directories; a B&B for guests |
| Yamase Building, Waimea HI | searches | Tenants not confirmed at this address |
| Holsum Studios; Parlin and Orendorff; Studebaker, Kansas City MO | searches; theclio.com | No tenant's page with hours |

## Tips for the next session
- A working hotel has no visiting hours as such; where its own page gives a restaurant's or bar's times, those are the useful row. Hilton and Hyatt pages refuse the shell; the web fetch tool may read them when someone is there to approve it.
- The hours job has nothing waiting after this batch; `waiting.py check hours` should now say STOP until new places come in.
