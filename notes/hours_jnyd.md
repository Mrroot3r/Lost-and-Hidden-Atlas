# hours_jnyd: hours for 28 places (one church, then libraries and museums) in nine states
state: several (Montana, Wisconsin, Iowa, Kansas, Ohio, Pennsylvania, Texas, Colorado, Oregon)
region: several
date: 2026-11-29
places: 0
file: hours_jnyd.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed one church waiting anywhere (St. Francis Xavier, Missoula); it was done first. With no church left, the rest came from `tools/hours.py list "<state>"` without `--kind worship`, starting with Wisconsin (most waiting), then Iowa, Ohio, Pennsylvania, Texas, Colorado, Oregon and Kansas wherever the page of whoever runs the place could be read from the shell. 27 got times from that page, read in the session, with the street address or town on the page checked against the place; one is recorded `?`.

Worth a person's look:
- **New London Public Library, New London WI** (`new-london-carnegie-library`): the place note says "Still the public library", but the city's Library & Museum page gives the library at 113 W. North Water Street now, and 406 S. Pearl Street (the Carnegie building) as the New London Public Museum. The museum's hours were recorded. The place's name and note may want updating.
- **Carnegie Library of Pittsburgh branches** (Lawrenceville, Mount Washington, South Side, West End, Homewood): every branch page showed Thursday closed, in Thanksgiving week. The row says so; check the Thursday hours after the holiday.
- **Denver Firefighters Museum**: its own page says hours were cut to Saturdays only while it "battles against permanent closure".
- **Ashtabula library**: the library's page gives 4335 Park Ave; its history page says the Carnegie-Conklin building of 1903 on West 44th Street is still the library, with later additions. Taken as the same building.
- **Ashland, Oregon**: the hours are the Ashland Library's (410 Siskiyou Boulevard, at Gresham Street), which takes in the Carnegie building.
- **Masonic Temple, Philadelphia**: tour times; the page lists many single tours cancelled in December.

Not checked: nothing was seen on the ground and no telephone call was made.

## Recorded `?`
| Place | Page tried | What happened |
|---|---|---|
| Frances Willard Schoolhouse, Janesville | rchs.us/plan-your-visit, rchs.us | The society's pages give only the December Holiday Tree Show's hours (in the Lincoln-Tallman house), nothing for the schoolhouse |

## Pages that would not open or gave nothing (left waiting, not recorded)
- Berlin Public Library WI (berlinlibrary.org/contact-us): page shows Thursday closed in its weekly hours, in Thanksgiving week; unclear whether that is regular, so not recorded.
- Post offices (New York's 20 or so): the USPS location pages (tools.usps.com/locations/details/…) are drawn by script; read from the shell they show a placeholder Washington office, so no hours could be taken. A session with a real browser could do them.
- Shell could not connect: superiorpublicmuseums.org (Fairlawn), rhinelanderlibrary.org (403), bayfieldlibrary.org (403), plymouthpubliclibrary.org (403), neillsvillelibrary.org, barronlibrary.org, every `*.lib.in.us` Indiana library site tried (Van Buren, Warren, Clinton, Orleans, Shoals, Pierceton, Roachdale and others), steubenvillelibrary.org, bristol-libraryoh.org, wellsville.sb10.oplin.org, libwww.freelibrary.org (403), cleburne.net (403), blm.gov (403), several Iowa and Kansas library guesses. The web fetch tool asks for approval and could not be used unattended.
- city.milwaukee.gov tours page: 403.
- racineheritagemuseum.org: drawn by script, empty from the shell.
- Youngstown (libraryvisit.org) and Dayton Arcade (arcadedayton.com): pages read, but no regular hours on them.

## Tips for the next session
- Many library sites print hours in a weekly table that `hours.py page` shows only in part; reading the whole page text shows all seven days. Several sites also show this week's holiday hours as if regular: look for a holiday banner before recording.
- Directories (Travel Wisconsin, chambers of commerce, whichmuseum, mapquest) come up first in searches; skip them.
