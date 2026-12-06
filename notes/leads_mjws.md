# leads_mjws: Leads: a stone-arch bridge, a gold-rush courthouse, a vice-regal house, a Wellsburg mansion, a canal abutment and a lost island graveyard
state: British Columbia, Missouri, Ohio, West Virginia, Wisconsin
region: bc, mo, oh, wi, wv
date: 2026-12-06
places: 6
file: data_leads_mjws.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, all settled. Outcomes: 6 added, 1 onmap (Fort McGilvray), 1 gone (Iroquois Hotel, Buffalo: demolished 1940), 1 dropped (Circus Maximus Theater, Atlantic City: a 1985 casino showroom), 3 nosource (Warner Brothers Corset factory, Bridgeport; Franklin High School, Portland; Dunbarton and Pleasant Vale mills, Middle Falls), 0 later. Added: the Palm Tree Road Bridge (Wisconsin Historical Society property record), the Atlin Courthouse (the Atlin Historical Society's own pages), Government House in Victoria (the Lieutenant Governor's history and tours pages, the Canadian Register, Wikipedia), Beallmore at Wellsburg (National Register record and form), the Mad River aqueduct abutment at Dayton (a canal photograph archive and an industrial-history blog) and the Smallpox Island Monument at West Alton (two HMdb transcriptions and a 2002 Southeast Missourian report). Pages were read with `page.py`, `form.py` and `wiki_raw.py`. Not checked: anything on the ground; opening hours for the Atlin library and gallery, the Government House grounds and the Lincoln-Shields Recreation Area (all `hours='?'` or "not checked"); parking except at West Alton; who manages the Mad River bike path (so that place is `view`, `conf='mixed'`, pin is a blog's position and the stones were not made out on the aerial).

Hesitations: (1) Wellsburg mansions: the lead named a cluster of nine Pleasant Avenue listings; only Beallmore has a full form text, the others' forms are photo-caption pages, so only Beallmore was added (the Register form says it is screened by plantings, so little may show from the avenue). (2) "Miami and Erie Canal aqueduct" from a Dayton video: taken to be the Mad River aqueduct, the one canal aqueduct in the city with something left; its sources are thin, hence `conf='mixed'`. Lock 17 and the canal office in Carillon Historical Park are another reading, not added. (3) The Alton "Lock and Dam 26 Confederate cemetery" lead: the graves are under the pool, so the entry is the Corps' 2002 monument across the river at West Alton. (4) Franklin High School: built 1916-17 to Floyd Naramore's designs, but nothing read says what of it shows after the 2015-17 rebuild. (5) The Palm Tree Road Bridge's year: the state inventory says 1900, the Register list 1901; both given, `conf='mixed'`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Seaside Institute | Bridgeport, CT (41.1675, -73.1883) | Register 82004374: Richardsonian Romanesque hall of 1887 by Warren R. Briggs, built by the Warner brothers for their corset workers (historicbuildingsct.com); a private school since 1994 (Atlas Obscura) | The Register form read, and a pin check |
| Other Pleasant Avenue mansions (Duval Mansion, Elmhurst, Fleming Mansion, Lewis Hall Mansion, Paull house) and Brooke Cemetery | Wellsburg, WV | Register 86001070 to 86001076: Park Service records give name, address, style and years; forms are photo captions only | A description of each from the state's copies or another source |
| Lock 17 and the Canal Superintendent's Office, Carillon Historical Park | Dayton, OH (39.7282, -84.2029) | HMdb 173744 and 173746: a lock of about 1833 moved from Huber Heights, and the 1895 canal office | Dayton History's own page and hours, and a check that the park is not already on the map under another name |

## Tips
- Wisconsin listings of the last few years have no Park Service record or form; the Wisconsin Historical Society's property record (wisconsinhistory.org/Records/Property/HI<number>) reads in full with `page.py --all` and carries the survey text.
- `archrule.py` refuses an `archw` that quotes the word "possibly"; quote the record's field instead.
