# muscatine_ia_znem: Iowa: Muscatine County
state: Iowa
region: ia
date: 2026-12-31
places: 21
file: data_muscatine_ia_znem.py

## What this batch is
21 places in Muscatine, Wilton, West Liberty, Nichols and at Pine Creek, mostly National Register listings. Read: nominations and
Park Service records (tools/form.py), the Iowa Site Inventory layer (points and years), Wikipedia, and the pages of the bodies
that run the art museum, the West Liberty depot and the county's old jail and barn. Pins were checked on 2025 aerials; the two
at Pine Creek (church and bridge) only on 2018 pictures. NOT checked: anything on the ground, church service times, Wildcat Den
park hours (the state parks page refused), today's owner of the Alexander Clark house. The Clark-Blackwell House has no picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Welch Apartments | Muscatine, IA (41.4217, -91.0464) | Register 79000921; a fine brick block, photo on Commons | write-up from the nomination |
| Wesley United Methodist Church | downtown Muscatine, IA | stone church with a tower, photo on Commons | any source for its date |
| Melpine School No. 5 | Wildcat Den State Park, near Pine Creek Gristmill | restored one-room school (state park brochure; photo on Commons) | a pin seen on the ground or a map, its date |
| Benjamin F. and Susan M. Nichols House | Nichols, IA (41.4815, -91.3013) | Register 100009487 (no nomination online) | anything to write from |
| J. C. B. Warde House; Pliny and Adelia Fay House; W. Joseph Fuller House | Muscatine, IA | Register 79000920, 98000382, 82000416; brick houses | not written up (plainer) |
| George H. and Loretta Ward House; Leith House; Nicolaus House | West Liberty and Wilton, IA | Register 97000388, 100005657, 100000968 | not read |
| Big Slough Creek Bridge; Bridge near West Liberty | Muscatine County | 1937 rigid-frame bridges, Register 98000492, 98000491 | not written up (plain) |
| West Hill and Fair Oaks historic districts | Muscatine, IA | Register 08000356, 100004983 | not written up |

## Tips
- Iowa survey layer: the address fields are ST_NUMBER, ST_PREFIX, ST_NAME, ST_TYPE (there is no ADDRESS field; asking for one fails the whole query).
- Iowa survey points were good to a building here, better than the Register points.
- iowadnr.gov answers 403; publications.iowa.gov holds state park brochures as PDFs that page.py reads.
