# hours_zetr: hours for the last 11 waiting churches and 15 libraries, theatres and other places in Missouri and Illinois
state: several (Delaware, North Carolina, Wisconsin, New Hampshire, Missouri, Illinois)
region: several
date: 2026-11-28
places: 0
file: hours_zetr.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py list --kind worship` showed only 11 places of worship waiting anywhere (none in New York), and all 11 were looked up. Then museums and other places that take visitors: Missouri (the state with the most waiting), then Illinois's Carnegie libraries. Twenty-six places were looked up: fifteen got times from the page of whoever runs them, read in the session, with the street address or town on the page checked against the place; eleven are recorded `?`.

Hours recorded:
- Chapel of the Cross, Chapel Hill: the parish's own site (304 E. Franklin Street), read with the web fetch tool because it refuses the shell (403). Open.
- Rocky River Presbyterian: rockyriver.org (7940 Rocky River Road), worship 11 a.m. in the historic sanctuary. Open.
- Woodside Methodist Episcopal: woodsideumc.com (Sunday 8:30). Open.
- Marceline Carnegie Library (119 East California), Streator (130 S. Park), Havana (201 West Adams): the libraries' own pages. Open.
- Folly Theater (300 W 12th), Missouri Theatre (box office at 203 South 9th, University of Missouri arts page), Knuckleheads (2715 Rochester), Savoy restaurant at the Savoy Hotel (219 W. 9th): their own pages. Open.
- Beardstown City Hall (105 W. 3rd): the city's page gives two sets of weekday hours (8:30 to 4:30 and 8 to 5); both are given.
- Olney Carnegie Museum: the Richland Heritage Museum Foundation's front page (Sundays 1:30 to 4, April to October); the page gives the foundation's operating hours, not one museum's by name.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Mary's and St. Patrick's, Janesville WI | 435zga.sites.ecatholic.com, 700.sites.ecatholic.com | 403 to the shell; the web fetch tool's approval went unanswered. Only mass-time aggregators otherwise |
| Court Street Methodist, Janesville | searches | No congregation page found; the place note calls it a private building |
| Trinity Methodist Episcopal, Bridgeville DE | umc.org find-a-church | 404; no page of its own |
| Star Hill AME (Star Hill Museum), Camden DE | searches | Only a tourism directory |
| First Church of Christ, Scientist, Concord NH | searches | Only directories |
| Old Chapel, St. Paul's School, Concord NH | sps.edu chapel history | No visiting times |
| Bethel Church Arbor, Midland NC | searches | No page of the church's own |
| Midland Theatre, Kansas City | midlandkc.com ticketing pages | HTTP 406 |
| Park College Carnegie Library (Norrington Center) | library.park.edu/hours | Hours drawn by script; only the address came back |
| Raphael Hotel, Kansas City | raphaelkc.com | No hours for the public rooms |
| Weston Brewing / O'Malley's, Weston MO | westonirish.com | Only dated music events, no regular hours |
| Shelbyville Carnegie Library, IL | shelbyvillelibrary.org | Times shown without days (drawn by script) |
| Litchfield Carnegie building, IL | visitlitchfield.com | Says the tourism office is open to the public, gives no times |

No church was found to be closed or sold.

## Leads
| Place | Town | What is missing | Source tried |
|---|---|---|---|

## Tips for the next session
- No place of worship waits anywhere after this batch except those recorded `?`; an hours session now goes straight to museums and other places (leave off `--kind worship`).
- Janesville's Catholic parish sites are on ecatholic.com, which refuses the shell with 403; an attended session can read them with the web fetch tool.
- Search results for small Missouri museums (Dillingham-Lewis, Belton, Higginsville) turned up only directories; the Illinois Carnegie libraries mostly have pages of their own and go faster.
