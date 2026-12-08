# leads_qfpm: Leads: New Haven, Grafton, Calgary, Mesilla, West Allis
state: Alberta, Connecticut, Illinois, New Mexico, Wisconsin
region: ab, ctsw, il, nm, wi
date: 2026-12-08
places: 5
file: data_leads_qfpm.py

## What this batch is
A scheduled leads run: 16 leads taken from `leadq.py next 16`, all 16 settled. **Added 5**: Dwight Hall, the old Yale College Library (Wikipedia, SAH Archipedia); the Paris Mason Building at Grafton, Illinois (Wikipedia, the Register record 94000017; the form is not digitized); Reader Rock Garden, Calgary (City of Calgary, Parks Canada, Canada's Historic Places); Mesilla Plaza, New Mexico (Wikipedia); and the Allis-Chalmers tractor division offices of 1928 and 1931 at West Allis, the survivors of the works' office complex (Wisconsin Historical Society inventory records 145103, 232217 and 9203; the main office block was demolished in 2020). **Onmap 1**: the Waterman & Katz Building is described in `port-townsend-historic-district`. **Gone 3**: the first St. Francis Hospital at La Crosse (under the later complex), the Ann Arbor High School of 1894 (burned 1904; its 1907 successor torn down 2007), the old Concordia College campus at Fort Wayne (its old halls demolished; the one survivor is a plain 1952 school building). **Dropped 0. Nosource 7**: Sixth Presbyterian Church, Newark; the Masonic Home, Philadelphia; the Elks Temple, Fort Wayne; the Elks Home, Elmira; the DeRuyter freight depot; Widow's Creek Bridge, Mississippi; First Presbyterian Church, Columbia, Missouri. **Later 0; none left untouched.** No page failed outright; HMdb refused `page.py` (403) and was read with the web fetch tool, and the ldsgenealogy.com Newark history likewise. Not checked: any place on the ground; interiors; the owner of the Paris Mason Building; hours of Dwight Chapel; brick colour at Calgary, Mesilla and West Allis (left `?`). The Paris Mason pin is the address point under trees (`area`). Where I hesitated: Reader Rock Garden is a garden with stone work and a reconstructed house, not a building, but it is a designed landscape of 1913-1943 and a National Historic Site, so it went in as `inst`. The Mesilla lead bundled six names; only the plaza was added and the rest are below. Sixth Presbyterian: OpenStreetMap puts a St. Paul's Presbyterian Church on the corner where the 1890-91 church stood, but nothing read ties the two. Widow's Creek: OpenStreetMap's bridge on Shalfer Road sits in unbroken forest on the aerial. West Allis: other works buildings (Erecting Shop, Machine Shop No. 6 on W. Washington Street) stand and are in the inventory but were not added.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Armijo House, Hadley-Ludwick House, Branigan Library, Green Bridge | Las Cruces, NM | Left from a bundled lead (note nm_fhtq) when Mesilla Plaza was added; Register records on tools/gaps.py nm "Dona Ana" | Forms not opened |
| Sixth Presbyterian Church (1890-91) | SW corner of Lafayette and Union Streets, Newark, NJ (40.73003, -74.16504, OpenStreetMap "Saint Paul's Presbyterian Church") | A History of the City of Newark (1913): cornerstone November 12, 1890, dedicated November 9, 1891 | A source saying the building on the corner is that church |

## Tips
- The Wisconsin Historical Society's Architecture and History Inventory pages (wisconsinhistory.org/Records/Property/HI<number>) read with `page.py` and carry a "Demolished" field and dated resurvey notes; read the kept copy for "Demolished Date" before trusting a record's description.
- A bundled lead (several names in one row) is closed whole by one `done`; put the names you did not finish back in the note's Leads table.
