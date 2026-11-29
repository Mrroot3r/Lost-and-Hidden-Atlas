# wv_pqdn: West Virginia: Pocahontas and Brooke counties
state: West Virginia
region: wv
date: 2026-11-29
places: 12
file: data_wv_pqdn.py

## What this batch is
Twelve places in two West Virginia counties that had few: Pocahontas (McNeel Mill, Pearl S. Buck Birthplace, the Marlinton courthouse, opera house and Hunter House museum, Huntersville's church and old jail, Seebert Lane Colored School) and Brooke (Old Bethany Church, the Campbell Mansion, the Nicholls House, Wellsburg Wharf). Read from Wikipedia (tools/wiki_raw.py), National Register records and forms (tools/form.py) and search-result text from the county tourism site, the Disciples of Christ Historical Society and Huntersville Historical Traditions. Not checked: interiors, who owns the Mill, Seebert school and Nicholls House, hours for the Opera House, Hunter House, McNeel Mill and Old Bethany Church, parking for all of them. Pins are Wikipedia coordinates looked at on the aerial only (no LiDAR); five are marked "area" because the building could not be told from its neighbours (Buck birthplace, Hunter House, Huntersville church and jail, Wellsburg Wharf moved onto the bank). The app smoke test could not load its page in this run (a browser error before any check), so it was not run to completion.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Marlinton C&O station | Marlinton, WV (38.2225, -80.09278) | Register 79002598; the 1901 frame station burned in 2008, the bunkhouse remains (Wikipedia) | A source for the bunkhouse today |
| Miller's Tavern | Wellsburg, WV (40.26917, -80.61389) | Register 78002790; 1797 Federal brick inn, torn down in 2019 (Wikipedia) | Nothing stands; not added |
| Pocahontas Times Print Shop, IOOF Lodge, Beard House, Pleasant Green church | Marlinton, Hillsboro, Seebert, WV | Register listings (tools/gaps.py wv Pocahontas) | Sources not opened |
| Wellsburg mansions (Kirker House, Beallmore, Elmhurst and others) | Wellsburg, WV (40.278, -80.606) | Register 86001069 to 86001076, a cluster in the historic district | Sources not opened |
| Old Davidsonville | Randolph County area, WV | Row already in LEADS.md | Park page not read |

## Tips
- tools/choose.py --thinnest gave West Virginia; the county list (tools/gaps.py) was the quickest way to a batch.
- WebSearch gave opening hours where tools/page.py could not reach a site; the Pocahontas County tourism page was the best of them.
