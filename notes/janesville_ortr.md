# janesville_ortr: Janesville, Wisconsin: mill, churches and downtown blocks
state: Wisconsin
region: wi
date: 2026-11-29
places: 11
file: data_janesville_ortr.py

## What this batch is
Eleven standing buildings in downtown Janesville and on its edges, taken as leads from the names in one Old World Exploration walk-through video (the record is `source/videos/20260626_X5Bh0i3QaRY.md`) plus five Register listings in the same streets: the Janesville Cotton Mill, the Lappin-Hayes Block, St. Patrick's and St. Mary's (Nativity of Mary) Catholic churches, the First Congregational Church, the Court Street Methodist Church, the Fredendall Block, the Janesville Pumping Station, the Myers-Newhoff House, the Peter Myers Pork Packing Plant and the Frances Willard Schoolhouse. Sources: National Register forms through `form.py` (NPGallery text), Wisconsin Historical Society property records read with `page.py --all`, Wikipedia raw text, SAH Archipedia, Clio's Janesville tour and entries, the Rock County Historical Society's pages and the First Congregational church's own page (read with the web fetch tool). Pins were checked on the aerial; four Register points that fell in streets or a lot were moved to address points or onto the building. Not checked: anything on the ground; Mass times for the two Catholic churches (their parish sites refused both tools); opening hours for the Willard schoolhouse; whether the Lappin-Hayes brick is still painted; the exact building for the pumping station (the Register point and the 555 South River Street address point are 600 m apart; the pin is the Register point, marked area) and for the Willard schoolhouse on the historical society campus. Of the video's 33 names, 8 are gone and 13 were left not checked (the YMCA, the fire station, the city hospital, the Kimball and Lowell hardware store, the roundhouse and others).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First National Bank building | Janesville, 100 West Milwaukee Street | JP Cullen built it in 1912; its page says about three quarters was taken down and rebuilt as the Children's Museum of Rock County | Whether enough of the 1912 building is left to be worth a pin, and the museum's opening and hours |
| The Armory | Janesville (42.680278, -89.027778, Register list point) | 1930 Spanish Revival armory by Henry C. Hengels, Register 78000130; Commons photographs show it as "10 South" | Present use and access from its own page |
| Hodge and Buchholz Carriage Works | Janesville, East Milwaukee Street Historic District | Clio's tour: an 1860s carriage factory taking a whole block | A source for what stands and a position |

## Tips
- The parish sites for St. Patrick's and Nativity of Mary (`*.sites.ecatholic.com`, `nativitymary.org`) answered 403 or 503 to `page.py`, `hours.py` and the web fetch tool; `janesvilleucc.org` refused `page.py` but the web fetch tool read it.
- Clio's "Janesville Wisconsin Tour" (`theclio.com/tour/358`) reads in full with `page.py --all -n 60000` and says which old buildings are gone (Jefferson School 1947, the Jeffris Theater 2015, the second courthouse 1957).
- For Janesville the geocoder returns the North and South versions of a Main Street or Parker Drive address side by side; take the PointAddress line that matches the direction.
