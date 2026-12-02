# hours_mtng: hours for the last six churches waiting, two house museums and 20 hotels and shops
state: several (Maryland, Delaware, Michigan, Alabama, Illinois, Florida, Rhode Island, Saskatchewan, Colorado, New Jersey, Virginia, Oregon, British Columbia, South Carolina, Missouri, Connecticut, Kansas, North Carolina, Hawaii, Wyoming)
region: several
date: 2026-12-02
places: 0
file: hours_mtng.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only six places of worship were waiting anywhere (Maryland 3, Delaware 3); all six were looked up, so no church now waits. The rest came from `tools/hours.py list` without `--kind`: 28 places in all. Eleven got hours from the page of whoever runs the place, read in the session; seventeen are recorded `?`.

Hours recorded (address on each page checked against the place):
- St. Andrew's Church, Leonardtown/California MD: its own site, standrewsleonardtown.org (Sundays 8 and 10:30); the Episcopal asset map ties that site to 44078 St. Andrew's Church Road. Open.
- Tudor Hall, Leonardtown: St. Mary's County Historical Society's own page (41680 Tudor Place): Wednesday to Friday 11 to 4, second Saturday by appointment; the page also showed "Closed until February 18" (no year), which is put in the row.
- Greenbank Mill, Marshallton DE: greenbankmill.com, 500 Greenbank Road. The page's footer says "Hours: Tuesday–Saturday, 12pm–6pm"; it does not say whether that is the office or the mill and farm open to visitors. A person may want to check.
- Hotels on Marriott's own dining pages (address on each page matches the place): Bessborough (Saskatoon), Westin Book Cadillac and Hotel David Whitney (Detroit), Battle House (Mobile), Père Marquette (Peoria), Le Méridien in the old Tampa courthouse, Renaissance in the Masonic Temple (Providence; the page gives 5 Avenue of the Arts). The row gives the hours of the bar or restaurant a non-guest can walk into. Note: the David Whitney is now "Hotel David Whitney, Autograph Collection", no longer an Aloft; its place note still says Aloft.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Ignatius, St. Inigoes MD | stpeterclaverchurch.org; adw.org St. Peter Claver page | The parish pages give Mass times for St. Peter Claver church only; St. Ignatius appears only in the history |
| All Faith Church, Charlotte Hall MD | searches | No page of its own found; only directories |
| Welsh Tract Baptist, Newark DE | Delaware Public Archives page | No page of the congregation's own |
| Mill Creek Friends Meetinghouse, DE | Delaware Public Archives page; Hockessin Friends site | The archives page (from 1947) says only occasional meetings and an annual meeting the Sunday before Labor Day; Hockessin Meeting's site does not mention Mill Creek |
| Carey's Camp Meeting Ground, Millsboro DE | searches | No camp page of its own |
| Mining Exchange (Colorado Springs), Claridge (Atlantic City), Blackburn Inn (Staunton), Benson (Portland) | the hotels' own sites | Read, but no hours for public rooms (Mining Exchange gives only room-service hours) |
| Grove Park Inn | Omni tours page | Describes a 45-minute history tour but gives no days, times or whether non-guests may join |
| Moana Surfrider | Marriott experiences page | "Bi-weekly historical tours", included for guests; no days or times |
| Hotel Higgins, Glenrock | thehotelhiggins.com | Would not connect; no other page of its own found |
| Normal School (City Square), Vancouver | citysquarevan.com | Read, no hours |
| Drayton Mill, Spartanburg; Mutual Ice building, KC; Bishop Arcade, Bridgeport | searches | No page of the owner's with hours |
| Union Station (Track 15 food hall), Providence | track15pvd.com | 403 |
| Strang Line Car Barn, Overland Park | Johnson County Post, Feb. 2023 | Traditions Furniture, the shop the place note names, announced it was closing in 2023, and a later news item says the barn is being made over for a new business. The place note's "working furniture store" is probably out of date: a person should look |

No church was found to be closed or sold.

Still waiting after this session: 37 others (mostly hotels, shops and theatres; none are churches).

## Tips for the next session
- No church waits anywhere now; the remaining list is nearly all working hotels. For Marriott-brand hotels, the hotel's `marriott.com/en-us/hotels/<code>-<name>/dining` page opens with the web fetch tool when it appears in a search result, and gives the bar and restaurant hours, which is how a non-guest gets in. Other chains (Omni, Hilton, Hyatt) answered 403 or gave no hours.
- The web fetch tool refuses an address that did not come from a search result in an unattended run (its approval prompt times out); search first, then fetch the result's address.
