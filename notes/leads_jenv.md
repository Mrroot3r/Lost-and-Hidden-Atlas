# leads_jenv: Leads finished: Memphis, Bulltown, Spring City, Milwaukee, Bridgeport, Philadelphia
state: Connecticut, Pennsylvania, Tennessee, Utah, West Virginia, Wisconsin
region: ctsw, pae, tn, ut, wi, wv
date: 2026-12-10
places: 6
file: data_leads_jenv.py

## What this batch is
A scheduled leads session (claude-opus-5-5) handed 16 leads by `leadq.py next 16`. Outcomes: 6 added, 2 onmap, 4 gone, 1 dropped, 2 nosource, 0 later, 1 not got to (Beaver Meadow LiDAR pit bemsf33, which wants a look on the ground and nothing more that can be done from here; it stays in the queue).

Added: Hunt-Phelan House, Memphis (Register form 71000834, Memphis Heritage, Downtown Memphis Commission); Bulltown Historic Area, West Virginia (Wikipedia for the Cunningham house and the Union fortification, American Battlefield Trust, the Corps' lake page and brochure; hours not found, `hours='?'`); Charles Crawforth Farmstead, Spring City, Utah (Register form 80003956 of 1978; condition today not checked, so `conf='mixed'`; pin read off the aerial from Wikipedia's "south side of Crawford Road, 300 yards west of Pigeon Hollow Road"); Johnston Hall, Marquette University (Register form 86000118, Wikipedia: the form gives Johnston's gift as $20,000 of $110,000, Wikipedia as $100,000, both kept); the Columbia / American Graphophone factory in Bridgeport, now Cherry Street Lofts (Connecticut Post 2015, Connecticut DECD, CT Mirror 2019, Arcadia's postcard history: the tower is gone, and whether the Hancock Avenue buildings survived the later phases was not confirmed, so `conf='mixed'`); Simpson House, Philadelphia, the Methodist Episcopal Home for the Aged's 1899 Olde Main (Methodist archives landmark page, Philadelphia Inquirer 2026 on its sale).

Not checked: any place on the ground; Bulltown's hours; parking in the cities; which wing of Simpson House is Olde Main on the aerial (pin left at the address point, `prec='site'`); brick for Bulltown, Crawforth (limestone with brick chimneys of unstated colour) and the Bridgeport factory.

Where I hesitated:
- Methodist Episcopal Home for the Aged (video lead): the video may have shown an earlier building of the home; the entry is the home's surviving 1899 building, Simpson House Olde Main. The Methodist archives' page names Clark Mills as the sculptor of the Simpson statue on the grounds; the Commons file of it says "sculptor unknown, dated 1896" (Mills died in 1883), so the statue line rests on that one page.
- Columbia factory (video lead): two sources place the Columbia works on the Howard Avenue, Cherry Street and Hancock Avenue block; the entry pins the long factory building beside the 375 Howard Avenue address point.
- Harford Furnace: dropped, not gone: the furnace store and charcoal shed stand but are private houses, and the stack was dismantled between 1876 and 1909 (Maryland's archaeology site summary, read with the web fetch tool after `page.py` got a 403).
- Savin Rock: closed as gone; the park's Looff carousel at Lake Compounce is already on the map.
- Osborne block, Lynn (video lead): nosource. Only a library photograph names it (Centre Street and Market Square); the National Register's Hickey-Osborne Block is in Peabody.
- Moody Hotel, Hot Springs (video lead): nosource. The Encyclopedia of Arkansas names the old Moody Hotel among the 1905 fire's losses; nothing was found on a rebuilt one.

Pages that failed: tennesseeencyclopedia.net (403), apps.jefpat.maryland.gov and apps.mht.maryland.gov (403 to `page.py`; the first read with the web fetch tool), a preservationsound.com page (404). The Harford Furnace Register form has no usable text layer.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Wikipedia's Marquette University article carries a vandalised sentence ("the oldest building in Wisconsin") about Johnston Hall; take the hall's facts from its own article and the Register form.
- Maryland's archaeology site summaries (apps.jefpat.maryland.gov) refuse `page.py` with a 403 but open with the web fetch tool.
