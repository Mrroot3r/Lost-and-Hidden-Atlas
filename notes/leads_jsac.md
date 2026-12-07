# leads_jsac: Leads settled, December 7 (jsac)
state: California, Michigan, North Dakota
region: ca, mi, nd
date: 2026-12-07
places: 3
file: data_leads_jsac.py

## What this batch is
A scheduled leads run. Handed 16 leads by `leadq.py next 16`: 3 added, 0 on the map, 3 gone, 0 dropped, 1 nosource, 2 later, 7 not reached (left in the queue). Added: the First National Bank Building at Hollywood and Highland (Wikipedia, the Los Angeles Daily Mirror 2014, Water and Power Associates), the Detroit Central Market vegetable shed now in Greenfield Village (The Henry Ford's own pages), and Fort Union Trading Post (Wikipedia, NPS pages). Gone: Bragdon's 1914 Rochester station (1965 and 1977), Hyde & Behman's Theatre in Brooklyn (later the Tivoli, demolished after a 1954 fire), Davenport's Turner Hall on West Third Street (Turner Grand Opera House, demolished 1975). Nosource: First Christian Church, South Bend (no building could be identified). Later: Richtmyer Tavern (county history 403; the marker says nothing of the building), the Denver pro-cathedral (historicdenver.org 404, denverite 403). Not checked: brick for all three places (`?`); the Hollywood building's present owner; Greenfield Village's day-by-day calendar; Fort Union's summer hours (nps.gov's hours page reads empty to page.py; the winter schedule is from the October 2023 notice). Fort Union is a 1980s partial reconstruction on the original site: the entry says so plainly; the lead asked whether a reconstruction is wanted, and it was added on the strength of being the real site, an NHL, rebuilt on excavated foundations. Remove it if reconstructions are not wanted.

Hesitations: Davenport "Turner Hall" was read as the main West Third Street hall (the video works from old photographs); the Northwest Davenport Turner Society Hall is a different, standing building and was not checked against the map. Mary Immaculate Seminary was researched but not closed: owned by Jaindl Land Company (Lehigh Valley Press, 2015 and 2021: $2.1 million state grant toward a resort hotel conversion), abandoned 2008 per a township supervisor; whether it can be seen from Cherryville Road and whether the hotel opened were not settled, so it stays in the queue.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Former cathedral school and pro-cathedral, 1842 Logan Street | Denver, CO | colfaxavenue.org (2016): 1890 brick and red sandstone, school above, pro-cathedral in the basement, Samaritan Shelter from 1982 | Whether it stands; whether it is the Cathedral High building in the 2026 hotel plans |

## Tips
- The web fetch tool on an nps.gov address that did not come from a search asked for approval and stalled five minutes; search first, then read result addresses with `page.py`.
- nps.gov/fous/planyourvisit/hours.htm reads as headings only through `page.py`; the park's dated news releases carry the hours in plain text.
