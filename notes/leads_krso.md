# leads_krso: Leads, December 7 (krso)
state: Arizona, Colorado, New York, Rhode Island
region: az, co, ribay, troy
date: 2026-12-07
places: 4
file: data_leads_krso.py

## What this batch is
A scheduled leads session took 12 leads from `leadq.py next 12` and settled 11: 4 added, 0 on the map, 3 gone, 1 dropped, 3 nosource, 0 later. One (the Burr Oak Woods pit, `bowca2`) was left open; see Tips. Added: the old St. Francis Hospital in Colorado Springs (the empty 1929 sanatorium block; Colorado Politics, November 2026, and The Gazette, 2013), the 1895 Emma Hart Willard monument on the Russell Sage campus in Troy (HMdb and the Commons file page), the Little Daisy Hotel in Jerome (Wikipedia and Arizona State Parks) and Forge Farm, Nathanael Greene's birthplace in Warwick (the 1974 Register form, read as text from the Rhode Island preservation office's PDF, and SAH Archipedia through the web fetch tool). All are view-only. Gone: the Melrose Hotel on Bunker Hill (a Calisphere photo record of its demolition in July 1957), the Belmont Avenue brewery in Newark (taken to be Krueger's, which the Newark library's 1997 article says was demolished) and the Pinckney Corners Methodist church (the cemetery's Register nomination says it is no longer standing). Dropped: Woodside at Delaplane, a private farmhouse in the middle of fields, far from any public road on the aerial. Nosource: the UNL "mechanical engineering building" (it could be Richards Hall, already on the map, or Stout Hall), the General Tire factory in Akron (no building could be identified) and the walled garden at Muttontown (no source names it). Not checked: brick on all four (`?`); the Forge Farm pin is the address point for 40 Old Forge Road on a white house, not confirmed as the 1684 house, and how much of it shows from the road was not checked; which block of St. Francis is the 1929 building was not settled from the aerial, so that pin marks the hospital site; the Russell Sage campus rules. No page failed outright apart from Calisphere's (404 to the shell; the web fetch tool read it) and a Huntington Library record (429).

Hesitations: the Belmont Avenue brewery, since the video gives only "belmont avenue brewery" and the only one found on Belmont Avenue is Krueger's; Forge Farm, added on the strength of the address match and a Register form that puts the house on high ground above the road; Woodside, dropped rather than added view-only because no road reaches within sight on the aerial.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stout Hall (Mechanic Arts Hall), University of Nebraska | Lincoln, NE | North wing dedicated October 28, 1898; damaged by fire in 1910 (UNL Historic Buildings) | Whether it stands, a pin |

## Tips
- `lidar.py check bowca2` now answers MAY PUBLISH WITH A CAVEAT (the public-land record names Burr Oak Woods Conservation Area at the point, access code RA). The lead was left open for a LiDAR session to draft through `lidar.py`; MDC gives the area's hours as 6 a.m. to 8 p.m. daily.
- `note.py` run before `publish.sh` leaves the clone dirty and `publish.sh` then refuses to start: write the note after publishing.
