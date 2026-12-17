# bing_popq: Binghamton, New York
state: New York
region: cny
date: 2026-12-17
places: 16
file: data_bing_popq.py

## What this batch is
Sixteen places in Binghamton and one in Port Dickinson, Broome County, New York, all standing: the Kilmer family's Swamp Root fortune (Jonas M. Kilmer's 1898 stone mansion by C. Edward Vosbury, with tours by the Friends of Kilmer Mansion, and the six-story 1903 Swamp Root laboratory on Lewis Street); the First Ward's immigrant and factory buildings (the 1917 Lithuanian National Association Hall, now the Tri-Cities Opera; the Endicott-Johnson Medical Clinic next door, now senior apartments; the General Cigar / Ansco camera factory, now the Ansco Lofts; Ansco's Charles Street plant; the Saints Cyril and Methodius Slovak school, now apartments); the Cameo Theatre (1928, empty, planned community center); the Marlborough hotel (1914, T. I. Lacey & Son); the Jones ("he pays the freight"), J. Stuart Wells (Isaac G. Perry) and Alfred Dunk houses; Emmanuel Evangelical church (1884, stone-sided about 1952); the Binghamton Railway Company complex on State Street; Spring Forest Cemetery (1866, Howard Daniels; the 1913 clothing factory fire victims); and the Bevier-Wright House in Port Dickinson. Read from Wikipedia, the Park Service records, the Park Service's forms for the Lithuanian hall and the clinic, the National Archives' copy of the Kilmer House form (read with the web fetch tool), Broome County's industrial-resources survey PDF (the General Cigar/Ansco forms), the City of Binghamton's list of Register properties, kilmermansion.org, Clio, WSKG, WICZ, WNBF, Cinema Treasures, Yahoo News (2025), the Community Preservation Corporation and HMdb. Not checked: the Railway Company complex has only the Register record and Wikipedia's stub (no description of its buildings, its present use or owner); the Marlborough, Jones, Cyril and Methodius and Emmanuel entries rest on Wikipedia and the record; brick colour is unknown for most; no service times for Emmanuel; no hours or owner for Spring Forest Cemetery; the Kilmer mansion pin is site-only (the synagogue wing and a large white flat-roofed building stand beside it).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Robert H. Rose House (Rose Mansion) | 3 Riverside Drive, Binghamton | Listed August 26, 1980; demolished September 17, 1980 (Wikipedia); one of the Kilmer-block mansions | Nothing to see: a site only |
| Binghamton Railway Company buildings | 375 State Street, Binghamton | Entry added from the record (1893, 1906, 1937) | The Register form: what each building was (car barn, power house), materials, present owner and use |
| Abel Bennett Tract Historic District | Riverside Dr., Seminary and St. John Aves., Beethoven St., Binghamton | 1,053 contributing buildings, 1887 (Wikipedia, record) | A source describing its streets and best buildings |
| John T. Whitmore House | 111 Murray Street, Binghamton | 1888 Queen Anne, brick, half-timber, stucco and shingle (Wikipedia) | Anything beyond the stub; private house |
| Building at 171-177 Clinton Street (Bruun and Co.; Agfa Ansco No. 99) | Binghamton | 1920 two-story brick commercial block, GAF offices from the 1940s (Wikipedia) | Present use |
| Binghamton's cigar factories | Binghamton | Nearly 50 cigar firms employed some 6,000 people in the late 1880s (Lithuanian hall Register form) | Which factory buildings still stand |
| Hotel Bennett, Stone Opera House | Downtown Binghamton | Named in the task only | Not researched; whether anything remains |
| Kilmer Building architect | 31 Lewis Street | Built 1903 (Clio, WSKG) | Architect; exterior material |

## Tips
- The National Archives' copies of New York Register forms at `s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/<ref>.pdf` answer 403 to `page.py`, but the web fetch tool read one (06000885, the Kilmer House) when a web search had listed the address; a made-up address of the same shape (06001076) failed.
- Broome County's GIS site holds the industrial-resources Multiple Property survey with full Register forms (`gis.broomecountyny.gov/website/gisweb/docs/MRS/...Section 4.0 Individual NR Forms.pdf`): the shell cannot connect, the web fetch tool reads it (120,000 characters; read on with offset 100000 for the Charles Street form).
- binghamton-ny.gov, hmdb.org, historypointer.com and livingplaces.com refuse the shell here; the web fetch tool read the first three. The city's document 40 is a list of its Register properties with street addresses.
- The Register list point for the Alfred Dunk House is 1 km east of 4 Pine Street; OpenStreetMap's address points matched every Binghamton building in one `nom.py` call.
