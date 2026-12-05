# leads_yzqs: Leads settled, December 5
state: Iowa, New York, Rhode Island
region: ia, midh, risouth
date: 2026-12-05
places: 4
file: data_leads_yzqs.py

## What this batch is
A scheduled leads session took twelve leads from the queue (`leadq.py next 12`) and settled all twelve: 4 added, 1 onmap, 1 gone, 1 dropped, 5 nosource, 0 later. Added: the Rock Island Old Stone Arch at Shelby, Iowa (Register form, Wikipedia, the City of Shelby's trail page, TrailLink, John Marvig's bridge page); the Shannock mill village and Horseshoe Falls dam in Richmond and Charlestown, Rhode Island (the 1983 Register form from the state's site, Wikipedia, The Day 2015, Explore RI on the fish passage); the Hammond House, a Philipsburg Manor tenant farmhouse in Eastview, New York (Wikipedia, Clio, the Register record); and the Denniston–Steidle House, an 1875 lime-concrete farmhouse in New Windsor (Wikipedia, the Register record; the form is not digitized). Onmap: the Ohio Masonic Home is `bushnell-hall-ohio-masonic-home-springfield`. Gone: the Swift packing plant in South Omaha (Wikipedia, past tense and among former buildings; no demolition year). Dropped: the Robert Sands Estate foundation in Rhinebeck (only a foundation after a 1999 fire, private). Nosource: Mount St. Mary's in Wichita (the 1915 motherhouse was to be deconstructed from 2024; whether it is down, and which building the video meant, not found), the old Gaston Avenue Baptist Church in Dallas (no source says whether the 1906 Gaston and Haskell building stands), St. Patrick's in Dallas, the Lincoln YMCA and the Salem Odd Fellows building (which building is meant could not be told). No page failed outright; TrailLink's PDF answered 404 and the trail page was read instead.

Not checked: hours for all four; parking at the Shelby arch (TrailLink's directions only, no `th=` point, as `parking.py` found no lot near Hackberry Road); who owns Knowles Mill park at Shannock and which mill building is which on the ground; the Hammond House's present condition beyond the aerial; red brick at the Hammond and Denniston–Steidle houses (`?`). Where I hesitated: the Shelby arch's date (Register form 1868, TrailLink 1883; both given, `conf='mixed'`); the Shannock fish ladder (2011 in Explore RI, 2012 in The Day); the Hammond House's year (Clio 1719, Wikipedia 1720s); Mount St. Mary's, which may be gone, left as nosource rather than gone because no source says the deconstruction was done.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mount St. Mary motherhouse (Sisters of St. Joseph) | Wichita, KS, 3700 E. Lincoln | Dedicated February 11, 1915; the order said in May 2024 it would be deconstructed, no timeline (Wichita diocese, Wichita Eagle) | Whether it still stands |

## Tips
- For a lead from an "Old World" video, the rows next to it in `source/videos/<date>_<id>.md` (same time mark) say what part of town the narrator was in; that is the quickest way to guess which building he meant.
