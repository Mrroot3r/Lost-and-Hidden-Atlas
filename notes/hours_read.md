# hours_read: hours for 23 places (the last churches, then libraries and museums in New York and Illinois)
state: Illinois
region: il
date: 2026-11-28
places: 0
file: hours_read.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. At the start only five places of worship waited anywhere (two in North Dakota, three in New Brunswick); all five were looked up. Then New York (Manhattan Carnegie branches of the New York Public Library) and Illinois (Carnegie libraries and library-museums). Each time is from the page of whoever runs the place, read in this session, with its street address or town checked against the place.

Hours recorded (19 with times, 2 with a status line, 2 recorded `?`):
- New Brunswick: St. Luke's, Gondola Point (Anglican diocese page: Sunday 10 a.m.); St. Anne's Chapel of Ease, Fredericton (diocese page for Christ Church Parish Church: the parish's Sunday services are listed for the parish, whose main church is the 1962 building beside the chapel; the chapel is named for Christmas Day only, so it was not marked open).
- New York: NYPL Hamilton Grange, St. Agnes, Washington Heights, Chatham Square, Muhlenberg, Webster, and the Schomburg Center (old 135th Street branch). NYPL pages show the coming week; Friday December 4 opens late at every branch, so only Friday's closing time is given.
- Illinois: History Museum on the Square, Quincy; Hume-Carnegie Museum, Mendota; Vermilion County War Museum, Danville; Greenup military museum (by appointment); libraries at Waverly, Jacksonville, Maywood, Ridge Farm, Winchester, Fulton (Schmaling) and Paxton.

Not checked: nothing was seen on the ground and no telephone call was made.

## Churches found closed or no longer used
- **St. Paul's United Church, Fredericton NB (500 George Street)**: the congregation's own site (stpaulsunited.ca/contact) says "We've Moved!": it is now in a shared ministry with St. Andrew's Presbyterian, 512 Charlotte Street. Recorded as such, without times. The place's access note should be updated by a places session (who owns the George Street building now was not checked).

## Recorded `?` (no page of its own)
| Place | Page tried | What happened |
|---|---|---|
| North Trinity Church, Nash ND | en.wikipedia.org/wiki/North_Trinity_Church; searches | Privately owned, no congregation; no page of its own |
| St. Catherine's Church of Lomice, Whitman ND | Wikipedia; searches | Privately owned; only aggregators |

## Pages that would not open (left waiting, not recorded `?`)
These have hours on their own pages but the pages are behind a bot check for the tools and for the web fetch tool; a session with a browser the owner approves could fill them quickly.
- Brooklyn Public Library branches (bklynlibrary.org/locations/...): DeKalb, Pacific, Park Slope, Leonard, Macon, Saratoga, Washington Irving, Bedford. Cloudflare check.
- Queens Public Library branches (queenslibrary.org): Poppenhusen, Richmond Hill, Astoria. Image-code check.
- Post offices (tools.usps.com/locations/details/...): the page is drawn by script; not done.
- Sterling IL: sterlinglibrary.org turned out to be a different Sterling (directions by Route 12 and 62 and a town common, so Massachusetts); not used. The Illinois library's own page was not found.
- Sycamore IL (sycamorelibrary.org, 103 E State St): the page lists M–Th 9–8, F 9–6, Sat 9–5, Sun 1–5 but also says "Our physical library is CLOSED"; why and for how long was not found, so nothing recorded.
- Aledo IL (Mercer County Carnegie): a 2019 radio report says the library moved to a new building under a new name (Edwards River Public Library); what the Carnegie building is now was not checked.
- Savanna IL (savanna-il.us library page: 404), Pana IL (cityofpana.org/city-library: 404), Mendota home page (403; the museum's own subpage worked).

## Tips for the next session
- NYPL branch pages are drawn by script: a plain Playwright render of nypl.org/locations/<branch> shows the week's hours.
- specialdistrict.org library sites keep hours at /hours or /hours-of-operation.
- The New Brunswick Anglican diocese's Find-a-Church pages (nb.anglican.ca/<deanery>/<church>) give service times and are readable by the tools.
