# leads_syfe: Leads: the Parachute Jump, Cape Lookout Light, Wassaic kilns, a Pinelands brick works, a Galveston brewery and five more
state: Michigan, Mississippi, New Jersey, New York, North Carolina, Pennsylvania, Texas, West Virginia
region: hud, mi, ms, nc, njs, nyc, paw, tx, wv
date: 2026-12-09
places: 10
file: data_leads_syfe.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`. Outcomes: 10 added, 0 on the map, 3 gone, 1 dropped, 2 nosource, 0 later; all 16 were reached. Added: the Parachute Jump (the one piece left of Steeplechase Park, for the lead "Steeplechase Park" from a video), Mollohan Mill (WV), Union Church Presbyterian Church (MS), Cape Lookout Lighthouse (NC; closed to climbing and under stabilization in 2026, lantern removed), the 1930 U.S. Post Office and Courthouse in Dallas, the Benedum Center (Stanley Theatre) in Pittsburgh, the Falstaff Brewery in Galveston, the Brooksbrae brick works ruins in the Pine Barrens, the Wassaic charcoal kilns (given to the Town of Amenia and opened to the public in July 2025) and St. Mary Star of the Sea in Jackson, MI. Gone: Hotel Gilpatrick, Milwaukee (razed 1941); Hotel Kensington, Boston (demolished 1967); Chamber of Commerce Building, Buffalo (demolished 1986). Dropped: Roy Wilkins Auditorium (a plain concrete Moderne arena wing, much altered, inside a convention complex). Nosource: the International Trust Company building in Denver (no source says which building the video meant or whether it stands) and the Table Rock sandstone quarry in Boise (no source places old workings visible from a public trail; Wikipedia says it is still a working quarry).

Sources were read with `wiki_raw.py`, `form.py` (Register forms for Mollohan Mill, Union Church and Falstaff) and `page.py` (NPS Cape Lookout pages, NYC Parks, Pittsburgh Cultural Trust, SAH Archipedia, the Diocese of Lansing, HMdb, Clio, the Millerton News, Untapped New York, Atlas Obscura, Pinelands Alliance, Preservation Ready Sites, JMK5 Holdings). Every pin was looked at on the aerial and the LiDAR sheet: the Wassaic pin was moved about 60 m onto the two kiln rings that show on the LiDAR; Mollohan Mill and Union Church are `area` because the building could not be picked out; Brooksbrae shows wall outlines on the LiDAR at Atlas Obscura's point. Not checked: hours for the Dallas post office lobby, St. Mary's Mass times (the diocese page gives none), Union Church's service times, Brendan T. Byrne State Forest's hours and rules, and the Benedum's tour times.

Where I hesitated: the Parachute Jump stands for a lead named "Steeplechase Park": the park is gone, and the tower is its only remnant, so the entry says both. The Falstaff Brewery is mostly 1960s concrete additions wrapped round an 1895 brewhouse; kept as an industrial complex, not a modernist building, but a reviewer may judge otherwise. Brooksbrae's ownership: the Pinelands Alliance lists it among Brendan T. Byrne State Forest's easily reached sites and Untapped New York puts it at the forest's edge, but the federal land map gave no unit at the point on a second try (the first try named the state forest), so the entry says the boundary is not confirmed. Its history (built 1905 by William J. Kelly, never in production, burned) rests on one book as quoted by Untapped New York, and is written as such. Mollohan Mill's owner is a private family; no name is given.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `tools/pad.py` gave the state forest for the Brooksbrae point once and nothing on two later tries; the pin check agreed with the later answer. Worth a second try before trusting either.
- The Millerton News (millertonnews.com) reads well with `page.py` and covers Amenia and the Harlem Valley in detail.
