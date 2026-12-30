# leads_fl_rveg: Old lookouts and a Charleston house
state: California, Florida, South Carolina
region: ca, fl, sc
date: 2026-12-30
places: 10
file: data_leads_fl_rveg.py

## What this batch is
A scheduled leads run, six leads from the queue, ten places: eight Florida fire towers, the Harvey Mountain lookout in California and the Benjamin Smith House in Charleston. Read: the National Historic Lookout Register, Forest Lookouts California, Historic Charleston Foundation's property file, Wikipedia on Benjamin Smith, federal survey marks. Every pin sits on a structure seen on an aerial picture. Not checked: visiting rules or owners' wishes at any tower, the year six of the towers were put up, the road to Harvey Mountain, the inside of the Charleston house. Dropped: Volunteer Lookout Cabin, Arizona (the register says it is closed to the public). Closed with no source: Burch's Quarters log house (the aerial cannot say which building the one roof is).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| East Fire Tower | Osceola National Forest, FL (30.382731, -82.329841) | National Historic Lookout Register: 100-foot Aermotor tower built in 1931, once the Taylor tower | No tower shows within 150 m of that point on any aerial looked at: its position, or a source that says it came down |
| Rough and Ready Cemetery | Southeast of Monticello, AR (33.61391, -91.78927) | Register 99001376; the form describes a 1 3/4 acre hill cemetery with stones from 1860 and two obelisks | Woods hide it on every aerial: a ground look or photograph |

## Tips
- nhlr.org/lookouts/us/<state>/<name>-fire-tower/ gives a position and often a year and tower model; the state's index page lists every registered name.
- The register's positions can fall 15 to 70 m off the tower. Check each on a close aerial (standing.py --half 30).
- At Harvey Mountain the newest Esri picture is snowy and hides the cabin; the USDA summer pictures (naip.py) show it.
