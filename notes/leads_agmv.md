# leads_agmv: Leads: a printing plant, a campus library, a school turned brewery, two Island buildings
state: California, Colorado, District of Columbia, Prince Edward Island
region: ca, co, dc, pe
date: 2026-12-06
places: 5
file: data_leads_agmv.py

## What this batch is
A leads-queue run: twelve leads from `leadq.py next 12`, all settled. Outcomes: 4 added (5 places: the Alberton lead held two buildings, Institute Hall and Knutsford School), 2 onmap (Galveston City Hall 1916, Kristiania Lutheran Church at Atwater), 2 gone (Howard School, Warrensburg; Pembroke Arcade, Indianapolis), 1 dropped (Red Clay State Historic Park: its buildings are replicas), 3 nosource (Traverse City post office, the Hugus building in Newark, the intermediate District boundary stones), 0 later. Places added: the 1903 Government Printing Office building in Washington (GPO's own "A Short History of GPO" for dates, architect James G. Hill and materials), USC's Doheny Memorial Library (Wikipedia, USC Libraries' own pages and its fall 2026 hours PDF), Ivywild School in Colorado Springs (National Trust, Colorado Springs Gazette, Bristol Brewing's front page), Institute Hall at Alberton and Knutsford School No. 40 (Canada's Historic Places). Pages were read with `page.py` and `wiki_raw.py`; the web fetch tool only for postofficefans.com and livingnewdeal.org. Pins are geocoder address points or the Wikipedia coordinate, all looked at on the aerial; none is exact, all `site`. Not checked: GPO visitor access inside (none found), Ivywild School's opening hours (Bristol's own pages gave none; `hours='?'`), Knutsford's community-centre opening times, Institute Hall's interior. Doheny's brick: Wikipedia says "pale brick", the Commons photographs show a warm red-orange brick with limestone; recorded as red brick from the photographs and both stated in the look text.

Where I hesitated: Doheny's brick colour (above). Traverse City post office: a 1938 Treasury post office still in service whose 1941 wood relief is listed missing; no source read described the building, so closed as nosource rather than written up thin. Howard School: Wikipedia gives a roof collapse in 2014 and demolition in 2015, Historic Missouri says it collapsed in 2013; recorded as gone with both. Boundary stone SE No. 2 (4345 Southern Avenue): only an address and a photo; nothing says whether it stands on public ground or in a yard. Institute Hall's street number (524 Church Street) comes from the description of the Commons photograph.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The USC Libraries hours PDF reads fully with `page.py --all` though `-g` matched nothing in its one-line text layer.
- postofficefans.com cannot be reached from the shell; the web fetch tool reads it.
