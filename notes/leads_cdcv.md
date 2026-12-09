# leads_cdcv: Leads settled, December 9
state: Nova Scotia
region: ns
date: 2026-12-09
places: 1
file: data_leads_cdcv.py

## What this batch is
A scheduled leads session. Sixteen leads were handed out by `leadq.py next 16`; thirteen were settled and three were not reached. Outcomes: added 1, onmap 0, gone 6, dropped 0, nosource 5, later 1, not reached 3 (Latter-day Saints' University in Salt Lake City, Union United Methodist Church in Brooklyn, Smyrna Historic District in Delaware; they stay in the queue).

Added: the Royal Battery at Louisbourg, from the Canadian Register statement (historicplaces.ca id 13393, which also gives the position) and Parks Canada's Royal Battery and walking-trail pages, read with `page.py`. The pin falls on the angle of the battery's two faces on the aerial. Not checked: anything on the ground, where exactly to park on Route 22 (no `th=`; the mapped lots nearby belong to the fortress), brick (left `?`). The lead was a group of four Nova Scotia forts: Grassy Island Fort, Fort McNab and Fort Charlotte (Georges Island) were already on the map (`grassy-island-fort-canso`, `fort-mcnab-mcnabs-island`, `georges-island-halifax`), so the lead was closed as added for the Royal Battery.

Gone: Blue Mountain depot, Arkansas (Wikipedia: demolished); Cheyenne Opera House (HMdb 95198: razed 1961); the German Insurance Building in Buffalo (Clio and Preservation Ready: 1876–1957, replaced by the Tishman Building); the Wilson packing plant in Omaha (Wikipedia: Kroc Center built on the site); Women's Hall at the Indiana State Normal School (Indiana State University's building history: the Women's Residence Hall of 1924–25, later Reeve Hall, razed 1998); Concrete College, Texas (HMdb 125622: walls crushed for road metal, only rubble, no owner or way in known).

Nosource: St. Joseph's Chapel, Minto (no position anywhere; the Register file's text is only photograph captions); Dix Dam (no owner page gives a public viewpoint or visitor rules); El Fuerte del Cibolo (marker gives no remains, site or owner); the Lafayette roundhouse (which one is not known); the Chicago and North Western depot in Sioux City (only a postcard record read).

Later: West Point on the Eno. Durham's notice answered 403; the Carolina Canoe Club's page says the park is closed until January 2027.

Where I hesitated: Women's Hall. The video record lists it under Paducah, but the video covered Paducah and Terre Haute, and the Indiana State Normal School is at Terre Haute; I took "women's hall" to be the Normal School's women's residence hall, the one the university's history names. Concrete College was closed as gone rather than added as a marker site, because nothing but rubble is there and no source names the owner.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py new` and `look` run past the two-minute command limit even for one place; start them in the background with output to a file.
- A facts command in a leads session wrote `facts_<other letters>.py` and the picture `pics_<other letters>.py`: the four letters differ from the lead file's, which is expected.
