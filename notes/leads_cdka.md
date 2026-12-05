# leads_cdka: Leads settled (Brooklyn, Catskills, Parris Island, Fredericton)
state: New Brunswick, New York, South Carolina
region: cat, nb, nyc, sc
date: 2026-12-05
places: 4
file: data_leads_cdka.py

## What this batch is
A scheduled leads run that settled 12 leads from `leadq.py next 12`: 4 added, 2 already on the map, 3 gone, 1 dropped, 1 with no source, and 1 put back for later. **Added:** the Williamsburgh Trust Company Building in Brooklyn (from the city Landmarks Preservation Commission's 2016 press release, which names the architects and the white glazed terra cotta facing); the Rip Van Winkle House site on the old Mountain House Road above Palenville (Catskill Mountaineer's history page and Sleepy Hollow Trail page, and Lost New England; the opening date differs between them, so `conf='mixed'`); the Charlesfort–Santa Elena site on Parris Island (Wikipedia, HMdb 20287, Clio, and the depot's own visitor page and 2018 reopening release, both read with the web fetch tool because `page.py` got 403); and the Fort Nashwaak plaque in Carleton Park, Fredericton (Parks Canada and the Canadian Register: the fort site has washed away, so the entry is a marker). **Onmap:** the Vaccaro soda water building in Kansas City and Linwood Presbyterian (the video's "l lywood Presbyterian"). **Gone:** the Kate Chopin House at Cloutierville (burned 2008, chimney bulldozed; NPS), the Tampa YMCA at Florida and Zack (burned 2005 and demolished; Old Tampa Photos), and Philadelphia's Empire Theatre at Broad and Locust (demolished 1895; Wikipedia). **Dropped:** the Launching 1790 Pioneer Cemetery on PEI, on private land with no visiting arrangement. **Nosource:** the video's "old Austin city hall and fire station", which cannot be tied to one building. **Later:** St. Lawrence Catholic Church in Muncie (see the Leads table). **Not checked:** nothing was seen on the ground. Williamsburgh's service times and interior, and the Rip Van Winkle trail's DEC rules and hours, were not checked; the Rip Van Winkle pin is a hiker's GPS reading, and the foundations do not show on the aerial or the LiDAR. The Fort Nashwaak pin is the park, not the plaque itself. Nobody confirmed whether the Charlesfort site has set hours. Its picture is a linen postcard of the Ribault monument from about 1930 to 1945, the only candidate Commons had.

Leads where I hesitated: Linwood Presbyterian rests on the video record's own "?" guess at a garbled name; the Kansas City church on the map is the only Linwood Presbyterian. For the Empire Theatre, the Wikipedia title resolves to the Broad and Locust house; the video's Empire may have been another, but none standing was found. For the Tampa YMCA, the 1909 building is the one historic Tampa YMCA found.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Lawrence Catholic Church | 820 East Charles Street, Muncie, IN | 1907 Diocese of Fort Wayne history (archive.org): Gothic cruciform church at Charles and Hackley streets dedicated 1895, oak altars, cost $43,000, 950 seats, after an 1869 brick church | Whether the 1895 church is the one standing now; the parish site (stlawrencemuncie.com) answered 403. Left in the queue with `later` |

## Tips
- `leadq.py done` refuses any reason containing a number like 401 or 403 followed by a two-word street name ("401 East Fifth Street"), reading it as an HTTP error; write "on East Fifth Street" instead.
- Wikipedia's "Empire Theatre (Philadelphia)" redirects to the Broad and Locust house demolished in 1895.
- The Parris Island depot's pages (mcrdpi.marines.mil) answer 403 to `page.py`, but the web fetch tool read them without asking for approval.
