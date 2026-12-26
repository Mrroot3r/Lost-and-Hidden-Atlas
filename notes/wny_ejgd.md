# wny_ejgd: Genesee County: a poorhouse, a steam shovel, cobblestones and Le Roy
state: New York
region: wny
date: 2026-12-26
places: 16
file: data_wny_ejgd.py

## What this batch is
The first research session on Genesee County alone. Two places rated 4 (the county poorhouse at East Bethany and the
Marion steam shovel at Le Roy), six rated 3, eight rated 2. Read from Historical Marker Database pages and their
photographs, National Register forms and records, Wikipedia, the pages of the people who run the places, the Cobblestone
Info Base, and the state historic inventory for positions. Every pin was looked at on the state aerial photograph.
NOT checked: nothing was seen on the ground. No Wikimedia pictures (Commons refused). Hours were not found for the
Alexander museum, either cemetery, or service times at the two churches. Brick is not checked for Batavia Cemetery,
the Richmond library or Machpelah Cemetery. `tools/gaps.py` failed for New York (the Park Service map service answered
502), so no Register count. www.geneseeny.gov, visitgeneseeny.com, thebatavian.com and the Alexander town museum page
refuse or ask automated visitors to stay out, and were left out (one web fetch of a thebatavian.com page was tried by
mistake; it was skipped and nothing was read).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Newberry Building | Batavia, NY | 1881 brick commercial block, Register 100001585 (form read) | Not written up; a plain block |
| Tryon House | Batavia, NY | 1867 house, Register 13000074 | Private house, not written up |
| Mount Pleasant farm | Indian Falls, NY | Register 84002393 | No source read |
| Gifford-Walker Farm | North Bergen, NY | 1870 Carpenter Gothic farm, Register 80004276 | No second source, pin not checked |
| St. James Episcopal Church | Batavia, NY | 1908, architect Robert North, Register 04001062 | Not written up |
| First Presbyterian Church | Batavia, NY | Register 04001339 | Not read |
| Lake Street Historic District | Bergen, NY | Register 85001953 | Not read |
| Keeney House | Le Roy, NY | Register 79001583 | Not read |
| Southworth-Lamont House | Elba, NY | House of 1817, Historical Marker Database 77683 | Does it stand, and where |
| Le Roy airport of 1928 (D.W. Airport) | Le Roy, NY | Historical Marker Database 151510 | Whether a hangar survives |
| State School for the Blind | Batavia, NY | Opened 1866 to 1868 | Which old buildings survive |
| Morganville Pottery | Morganville, NY | Register site, address restricted | No public spot to pin |

## Tips
- Elba, Byron, Pavilion, Oakfield and Pembroke were not covered; a second batch could start there.
- The Cobblestone Info Base (cobblestonemuseum.org) catalogues the county's cobblestone buildings house by house.
- Historical Marker Database photographs often show the building itself, which settles brick when Commons is closed.
