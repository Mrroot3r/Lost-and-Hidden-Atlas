# hours_bpyf: the last five churches, then museums, stores, halls and hotels in many states
state: several (Georgia, Utah, and the museums and others list across the US and Canada)
region: several
date: 2026-12-01
places: 0
file: hours_bpyf.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. New York had no church waiting; the only churches still waiting anywhere were four in Georgia (Thomasville and Rydal) and one in Utah (Manti). None of the five had a page of its own that gave service times, so all five are `?`, and **no church now waits anywhere**. After them, places from the museums-and-others list. 43 places were looked up: 3 got hours from the page of whoever runs them, read in the session, with the address on the page checked against the place; 40 are recorded `?`.

Hours recorded:
- Johnston Terminal, Winnipeg: The Forks' own page (25 Forks Market Road): building open daily 9 a.m. to 9 p.m.
- Brick Store, Bath NH: the store's own site (21 Lisbon Rd): store Monday to Saturday 7 a.m. to 7 p.m. (the creamery keeps its own seasonal hours, not recorded).
- Souris Town Hall, PEI: the Town of Souris page (75 Main Street): Monday to Friday 8:30 to 4:30.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Church of the Good Shepherd, Thomasville GA | goodshepherdthomasville.georgiaepiscopal.org; Episcopal Asset Map (515 N Oak St) | Parish page says "Join us for worship" with no times |
| Bethany Congregational, Thomasville GA | searches | No page of its own |
| B'nai Israel, Thomasville GA | searches | No page of its own |
| Pine Log Methodist Church and Campground, Rydal GA | searches; evhsonline.org (historical society) | No page of its own |
| Manti Presbyterian, Manti UT | searches | No page of its own |
| Moulin Légaré, Saint-Eustache QC | moulinlegare.com, saint-eustache.ca | Site would not connect; town page 404 |
| Governors' Cottage, Sorel-Tracy; Aux Trois Couvents, Château-Richer | searches | Only tourism directories |
| Bay City Hall MI; Portland City Hall ME | baycitymi.org; portlandmaine.gov | Both would not connect from here |
| Rankin County Courthouse, Brandon MS | rankincounty.org/courts | Refused (403). **A new Rankin County courthouse opened about 2020** (courts.ms.gov news): check whether the offices are still in the 1997-listed building |
| Great Northern Depot, Kalispell MT | searches | **The Kalispell Chamber of Commerce said in June 2023 it would leave the depot** (Flathead Beacon, Daily Inter Lake): the place text says the chamber is inside; check it |
| Ballard Carnegie Library, Seattle | not recorded | Note: the Seattle Public Library's Ballard branch page is for the new branch, not this building; do not use it |
| Carnegie Cultural Center, Luverne MN | carnegieculturalcenter.org | **That site is New Hampton, Iowa's**, not Luverne's; no Luverne page found |
| Miles City, Havre, Moline, Darlington, Oroville Carnegie buildings | own-site guesses and searches | No page of its own read (Havre's hill-county library page is the new library, not the gallery) |
| Walla Walla post office | USPS locator | Could not find this office's own locator page |
| Honokaa People's Theatre; Casino Star Theatre; Rose Theater Omaha | their own sites | Shows and films on dates only, no regular hours |
| Hotel Monteleone, Mizpah, Lakeside Inn, Beaumont, Arlington, Elk Mountain Hotel | own sites | No front-desk or public-room hours on the page; Elk Mountain is closed for the winter |
| LeJeune's Bakery, Jeanerette LA | own site | No shop hours on the page |
| Linden, Natchez; Holman Homestead, Summerside; Harry Packer Mansion | own B&B / inn sites or not reachable | No tour hours |
| Old Madison County Jail, Minto School museum, Val Marie Red Brick School, Tourist Pagoda, LeNoir Forge, Tergesen store, Intermountain Institute, Moose Factory | searches, guessed sites | No page of its own read |

No church was found closed or sold.

## Tips for the next session
- No church waits anywhere now; the museums-and-others list that is left is mostly hotels, theatres and stores whose sites give no hours. Hotels rarely publish front-desk hours, so expect `?`.
- `hours.py set` refuses a row that does not read as days and times ("open for shows on its calendar" is refused); record `?` for event-only theatres.
