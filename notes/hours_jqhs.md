# hours_jqhs: hours for the last waiting church and 28 California libraries, museums and theatres
state: several (British Columbia, California)
region: several
date: 2026-11-29
places: 0
file: hours_jqhs.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed one place of worship still waiting anywhere (the old Metropolitan Methodist Church in Victoria, now the Victoria Conservatory of Music); after it, California, which had the most other places waiting. Twenty-nine were looked up: twenty got times or a visiting arrangement from the page of whoever runs them, read in the session; nine are recorded `?`.

Hours recorded (street address on each page checked against the place):
- Metropolitan Methodist Church, Victoria: the Conservatory's Hours page gives building hours for its Victoria location (900 Johnson Street entrance); recorded without "open", since the page does not say the public may walk in outside concerts. The building is no longer a church.
- San Francisco Public Library: Richmond (351 9th Ave), Noe Valley (451 Jersey St), Sunset (1305 18th Ave), Chinatown (1135 Powell St). The SFPL pages give times as "10 - 6" with no a.m./p.m.; recorded as given.
- San Rafael (1100 E St), African American Museum and Library at Oakland (659 14th St), Paso Robles history museum (800 12th St), Yolo branch (37750 Sacramento St), Ocean Park branch (2601 Main St), Garfield Park branch, Santa Cruz (705 Woodrow Ave), Roseville Carnegie Museum (557 Lincoln St), East San José Carnegie branch (1102 E Santa Clara St, from SJPL's hours table), Vermont Square (1201 W 48th St), Grand Avenue branch, South San Francisco (306 Walnut Ave), South Pasadena (1100 Oxley St), Biggs (464A B St, Butte County Library's calendar site), Woodland (250 First St).
- Balboa Theatre, San Diego: San Diego Theatres FAQ: ticket office open on event days only.
- Los Angeles City Hall: the city's Office of Finance page says only "City Hall is Open by Appointment Only"; no observation-deck hours were found on a city page. Recorded without "open".
- The LAPL, South San Francisco and South Pasadena pages refuse the shell (403) and were read with the web fetch tool.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Hanford Carnegie Museum | carnegiemuseumofkingscounty.org (home, /visit) | Own site found, no hours on it |
| Lompoc Museum | lompocmuseum.org | Home page empty to a plain fetch (drawn by script); /visit 404 |
| Dixon Library | solanolibrary.gov Dixon page | Weekly hours drawn by script ("Loading..."); only holiday dates readable |
| Willows Museum | cityofwillows.org | Flier page 404; only chamber and map directories otherwise |
| Bayliss Library | cityofwillows.org library page | Gives Willows library hours only; Bayliss hours only in a chamber directory |
| Newman Museum | searches | Only directories |
| Riverbank Historic Museum | searches | Only newspaper items and directories |
| Downieville Museum | searches | Only a newspaper article and directories |
| Warnors Theatre, Fresno | warnorscenter.org box office page | No box office hours, only event times |

No church was found to be closed or sold. Not looked up this time: the U.S. Grant and Biltmore hotels (working hotels) and five more California places the list did not show.

## Tips for the next session
- No church waits anywhere now; the next hours session goes straight to museums (`hours.py list "<state>" --n 30` without `--kind worship`).
- `hours.py page` prints only 16 lines, and big library sites (SFPL, SJPL) list every branch's address first; read around the branch's own address or "Contact Email" instead.
- For script-drawn pages (Lompoc, Dixon) a later session with a browser might do better.
