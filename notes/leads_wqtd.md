# leads_wqtd: Leads: Armsmear, Fall River courthouse, two New Mexico Tech halls, and more
state: Connecticut, Indiana, Massachusetts, New Mexico, Pennsylvania
region: cthv, ctsw, in, nm, pae, south
date: 2026-12-12
places: 7
file: data_leads_wqtd.py

## What this batch is
A scheduled leads session (PROMPTS.md job 3). Handed 16 leads from `leadq.py next 16`; 15 were recorded and 1 was not reached. Outcomes: 6 added (7 places: Fitch Hall and Brown Hall both came from one lead), 0 onmap, 2 gone, 5 nosource, 0 dropped, 2 later, 1 not reached (the Custer County, South Dakota bundle of bridges, districts and homesteads, which needs several Register forms read: left in the queue).

Added: Armsmear (Hartford), the Bristol County Superior Courthouse in Fall River (now the Children's Museum of Greater Fall River), the Connecticut Savings Bank building (New Haven), the Hotel Adelphia (Philadelphia), Fitch Hall and Brown Hall (New Mexico Tech, Socorro) and the Bona Thompson Memorial Library (the one library left of Butler's old Irvington campus, Indianapolis). Sources: Wikipedia through wiki_raw.py; the Register record and form for 83000638 through form.py; the museum's own visit page, the New Haven Preservation Trust, the New Haven Independent (November 2022), the Skyscraper Center, PMC Property Group's page and the Irvington Historical Society, all through page.py. Pins looked at on the aerial (all on or by their buildings).

Not checked: any interior; the present use of the Connecticut Savings Bank building (empty and awaiting a new use in 2022); Brown Hall's present use; Armsmear's architect (Wikipedia only says "possibly"). The Bona Thompson centre's hours could not be read on the society's own site (drawn by script), so hours='?' and the access note gives Wikipedia's Saturday and Sunday 1 to 4 p.m. as not checked. The Adelphia's year: the Skyscraper Center gives completion 1914; a tenant review on the leasing page says 1912 (not used). The Connecticut Savings Bank: the video called it 1907; the Preservation Trust says completed 1906 (used). Pictures: the Fall River and Adelphia pictures were chosen by their Commons file names (both name the building) because their previews did not load; the Bona Thompson place has no picture chosen because Commons stopped answering (the look was cut off after nine minutes).

Hesitations: Butler College's "old campus buildings" was taken to mean what survives of the Irvington campus, the library; the other survivor, the president's house (now Irvington United Methodist Church), was not added. Coltsville worker houses: only Armsmear was added; the worker houses still want an entry of their own. Steinberg's Grand Opera House: closed as gone with no year of loss, since Wikipedia says the Lyric replaced it in 1915-16 and the block burned in 1923, and it is not clear which ended the opera house building. Chilson Bridge: closed as nosource because nothing read says what the 2023 rebuilding left of the 1929 truss.

Pages that failed: abandonedonline.net (403; Laurel Furnace, later), hikenewengland.com (would not connect; Ben Utter Trail mills, later), archipediavm.upress.virginia.edu (connection reset), yaledailynews.com (429), stoppingpoints.com (404), onondagacountyparks.com and irvingtonhistory.org front pages (drawn by script).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Colt worker houses | Hartford, CT (Huyshope and Van Block Avenues) | Wikipedia (Colt Armory): 10 of Colt's 20 worker houses survive | A source for which houses and where; the lead was closed with Armsmear |
| Irvington United Methodist Church (Butler president's house) | Indianapolis, IN (on the Irvington circle) | Wikipedia (Irvington Historic District): the old Butler president's house, now the "Church on the Circle" | Its own source, dates and service times |

## Tips
- photo_find.py look on four places ran past nine minutes with Commons slow; start it in the background from the first try.
