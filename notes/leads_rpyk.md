# leads_rpyk: Leads: Superior, Helena, Ann Arbor, Benoit, Strode's Mill
state: Michigan, Mississippi, Montana, Pennsylvania, Wisconsin
region: mi, ms, mt, pae, wi
date: 2026-12-12
places: 5
file: data_leads_rpyk.py

## What this batch is
A scheduled leads session handed 16 leads by `leadq.py next 16`. Outcomes (in `tools/lead_rpyk.py`): 5 added, 1 on the map, 4 gone, 1 dropped, 4 nosource, 1 later, 0 not reached. Added: the Douglas County Courthouse in Superior, Wisconsin (Wikipedia, the Wisconsin Historical Society record, the 1981 survey form on NPGallery, the county's Hours and Holidays page); Hawthorne School in Helena, Montana (Helena As She Was and the Montana's Historic Landscapes blog); the Glazier Building, long the Ann Arbor Trust Company building (Ann Arbor District Library's text from *Historic Buildings, Ann Arbor*, the one source); Hollywood, the Burrus House, near Benoit, Mississippi (Wikipedia, SAH Archipedia, Country Roads magazine, the venue's own history page); and Strode's Mill in East Bradford Township, Pennsylvania (Wikipedia and the Register record), which closed the three-mill lead (Twaddell's, Brinton's, Strode's). On the map already: Newton Homestead (newton-homestead-octagon). Gone: Worcester's 1875 Union Station (tower razed 1959 for I-290, Lost New England), the Hershey Arms (razed 1957, LA Conservancy), the Phillips Block (PCAD: demolished, no date), New Orleans' Jewish Orphans' Home (built 1887, demolished about 1964, 64 Parishes). Dropped: Burritt on the Mountain (its row says it was left out on purpose). Nosource: Woodcroft Hospital in Pueblo (where it stood and what is left not found), Lincoln Country Club (a private club; only an estate agent's blog), the Mullen and Bluett store (the chain had five buildings; the video's name cannot say which), the Forestville Fireplace (only an automatic listing from the map point). Later: the Greenwood Quarry / Wayne City, Blue Mills and Liberty landings row, because the Oregon-California Trails Association's page on the Wayne City Landing marker answered 403.

Not checked: nothing was seen on the ground. Hesitations: the Burrus House pin is on the one house with outbuildings near the Register point, not confirmed from a picture (`prec='area'`). The courthouse pin is the Wikipedia point, on a building facing Belknap Street south of a larger block; which is the courthouse was not settled (`prec='site'`), and the 1981 form says the jail is both south and north of the courthouse. The courthouse form gives completion as 1918 and 1919 (both kept). Hawthorne's start year 1879 is from the heading of the Helena As She Was page only. Brick: the courthouse is '?' (Wikipedia says limestone and brick, colour not given); Hawthorne 'no' (brickwork removed and stuccoed after 1935). No pictures found on Commons for Hawthorne and the Glazier Building. The smoke test passed on the workspace build.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Brinton's Mill ("The Mill", Andrew Wyeth's) | Birmingham Township, PA (39.885278, -75.603611, Register point) | Wikipedia: grist mill about 1720, enlarged 1769, renovated 1824; bought and restored by Andrew and Betsy Wyeth in 1958 | Whether it can be seen from a public road, and who owns it now |
| Twaddell's Mill and House | Chadds Ford Township, PA (39.844167, -75.578611, Register point) | Wikipedia: stone bank house of 1810 to 1820 and a sawmill's foundation and walls; George A. Weymouth's home until 2016 | Owner now and whether anything can be seen from a road |
| Wayne City Landing Overlook | Independence, MO | HMdb's McCoy Park marker "An Epicenter of International Commerce" names a Wayne City Landing Overlook | Its position, what is to be seen, and the OCTA marker page (403 here) |

## Tips
- `leadq.py done ... nosource` refuses a reason that mentions an HTTP 403 even when the failed page was only one of several; write `later` then, as the rules say.
