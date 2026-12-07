# leads_hdcs: Leads settled: Birmingham, Galveston, Knoxville, Moore Township, Livingston, Portland
state: Alabama, Maine, New York, Pennsylvania, Tennessee, Texas
region: al, hud, mes, pane, tn, tx
date: 2026-12-07
places: 6
file: data_leads_hdcs.py

## What this batch is
A scheduled leads session took twelve leads from the queue (`leadq.py next 12`) and settled all twelve: 6 added, 1 onmap, 1 gone, 0 dropped, 3 nosource, 1 later.

Added: the Alabama Theatre in Birmingham (Wikipedia and the Encyclopedia of Alabama; the theatre's own site answered 403, so `hours='?'`; build dates recorded: ground April 1, opened December 26, 1927), the Garten Verein pavilion in Kempner Park, Galveston (Wikipedia, the Register record, Galveston.com, HMdb; 1879 against 1880 kept, `conf='mixed'`), Riverdale Mill, Knoxville (the 1987 Register form, read through its text layer, a Knoxville history site and Knox TN Today, which says it is now a home with its wheel; the form's "decade before 1858" against the county's c. 1830 kept), the Edelman Schoolhouse, Moore Township, Pennsylvania (the 2019 Register form; township-owned, meant as a museum, no opening times found, so `view`), the Burroughs–Foland Farm, Livingston, New York (the 2014 Register form; a private farm, `view` from Route 9) and the Printers' Exchange Block, Portland, Maine (Wikipedia, the city's walking tour and Buildings of New England; 1866 against 1866–1867 kept).

Pins: the Garten Verein, Foland House and Edelman Schoolhouse pins were moved onto the buildings seen on the aerial (the Register or Wikipedia points fell on a street corner, on Route 9 and in a farmyard). Riverdale Mill is under trees on the satellite picture. Nothing was checked on the ground; parking was not looked up for any of them. Red brick: Edelman (yes) and the Foland House (some: red-brick chimneys on stucco walls) from the Commons pictures chosen for them; Riverdale Mill no (wood on limestone, from the form); the other three `?`.

Closed without a place: Holtz Hall, the old K-State women's gymnasium, is on the map (`holtz-hall-ksu`). Gimbels, Philadelphia: gone, demolished 1979–1980 except the 1927 addition, now offices (Wikipedia). Nosource: the Bay State Wheel Company building in Lynn (no source names it; Massachusetts's Lynn survey report answered 404), "a school and a YMCA" in Utica (cannot tell which building), and the Knapp estate garden ruins at Shelving Rock (no source gives where they are). Later: Mount St. Mary convent, Fall River, because Digital Commonwealth, the one result that may name it, answered with a bot check.

Where I hesitated: Gimbels as gone and not dropped, since one addition of 1927 survives as an office building with nothing of the store about it; the Foland House chimneys as red brick, judged from a small Commons picture.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Digital Commonwealth (ark.digitalcommonwealth.org) answers `page.py` with an Anubis bot check and no content.
