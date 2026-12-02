# hours_pwsb: hours for 4 Idaho churches and 24 other places in seven states
state: several (Idaho, Wyoming, Colorado, Michigan, Missouri, Nebraska, Pennsylvania, Alabama)
region: several
date: 2026-11-30
places: 0
file: hours_pwsb.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. The only churches still waiting anywhere were four in Idaho; after them, open-to-visitors places in Wyoming, Colorado, Michigan, Missouri and a few others. Twenty-eight places were looked up: 4 got hours or a status from the page of whoever runs them, read in the session, with the address or town checked; 24 are recorded `?`.

Hours recorded:
- St. Paul's Episcopal, Blackfoot ID: the Episcopal Diocese of Idaho's church table (episcopalidaho.org/27-churches), row "Blackfoot, St. Paul's, 72 N Shilling Ave", Sunday 10:00am. Now marked open.
- Hotel Wolf, Saratoga WY: the hotel's own page (101 E. Bridge Avenue): restaurant lunch and dinner hours.
- Pahaska Tepee, near Cody WY: the resort's own page: daily tours of the old lodge Memorial Day to Labor Day (no times of day), closed in winter.
- Temple Theatre, Saginaw MI: the theatre's own box office page (201 N. Washington Ave): Tue-Fri noon-4. The page contradicts itself on how long before a show the box office opens (one hour in the text, three in its summary); the shorter is recorded.
- **State Theatre, Kalamazoo MI: the theatre's own page says new owners are stepping in to "revitalize and reopen" it, so it seems to be closed for now.** Recorded as "Closed for now" (still marked open; a person should check the place's access line).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| First Indian Presbyterian, Kamiah ID | PC(USA) and presbytery pages; lewisandclark.travel (a travel site, not used) | No page of its own; the travel site says services every Sunday, not open at other times |
| Bethany Memorial Chapel, Kendrick ID | University of Idaho Latah sites page | No page of its own |
| Blackfoot LDS Tabernacle ID | Wikipedia | A funeral home now; no visiting hours |
| Devils Tower old headquarters WY | nps.gov/deto hours page | Drawn by script; the fetch tool needed an approval nobody could give |
| Irma Hotel, Cody WY | irmahotel.com | No hours in the text; fetch tool blocked |
| Welty's General Store, Dubois WY | Fremont County museums page | No page of the store's own |
| Wyoming Mercantile, Aladdin WY | wyshs.org | No page of the store's own |
| J.C. Penney house, Kemmerer WY | WyoHistory.org | No operator page found |
| UP roundhouse, Evanston WY | evanstonwy.org front page | Only city hall's hours (1200 Main St), not the roundhouse's |
| Littleton Carnegie Library CO | City of Littleton history page | A restaurant now; its own page not found |
| Union Station, Denver CO | denverunionstation.com/about | No hours in the text; fetch tool blocked |
| Strater Hotel, Durango CO | strater.com Diamond Belle page | Hours behind a link not in the text |
| Paramount Theatre, Denver CO | paramountdenver.com | Show dates only |
| Michigan Union, Ann Arbor MI | uunions.umich.edu/union | Says to see another site for hours |
| Michigan Theatre, Jackson MI | michigantheatre.org/contact | No hours |
| Keystone Implement building (West Bottoms Whiskey), KC MO | the distillery's Tock pages | "Open 5 days a week", no days or times |
| The Ship, KC MO | Flatland news story | Not the bar's own page; none found |
| Edge of Hell, KC MO | Visit KC listing | Seasonal haunt; no page of its own read |
| Higginsville depot MO | Waymarking | No society page found |
| Genoa Indian School NE | genoaindianschool.org | No museum hours |
| Soldiers and Sailors Hall, Pittsburgh PA | soldiersandsailorshall.org | Events only, no museum hours |
| Mauch Chunk Opera House PA | mcohjt.com/about | No hours |
| Fort Payne Depot Museum AL | DeKalb tourism page | No museum page found |

## Tips for the next session
- The web fetch tool asks for an approval for most sites, and an unattended run cannot give it: almost every page that the shell could not read stayed unread. Nebraska's library pages (libraries.ne.gov) reset the shell's connection and were blocked for the fetch tool too; a session with a person watching could do the Nebraska Carnegie libraries (Ponca, Clay Center, O'Neill) quickly.
- What still waits outside New York is mostly hotels, shops and bars, which seldom have a visiting-hours page; post offices in New York give nothing usable.
