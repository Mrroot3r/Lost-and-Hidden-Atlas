# later_bexx: the later pile, read through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose page would not open for the dates and architects
jobs were tried again in a browser: one tab of its own, read only, only the addresses the tools listed.
No place got a date or a name. Seven are recorded as looked (six for a date, one for an architect)
and five as later. Files: `tools/built_bexx.py`, `tools/archs_gnnz.py`.

## Each page, whether it opened, and what was recorded

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| norge-storage-site-teller | Wikipedia, Norge Storage Site | yes: "Built c. 1910" only | built: looked |
| | National Register record 74000441 (npgallery.nps.gov) | no: did not finish loading | |
| old-clay-county-courthouse-clay-wv | Wikipedia | yes: "built in 1902" only | built: looked |
| | SAH Archipedia, node 22085 | yes: "1902, Frank Packard" only | |
| railway-steel-spring-foundry-hudson | nystia.org, State Parks announcement of March 13, 2026 | yes: "Constructed in 1905" only | built: looked |
| fort-worth-union-depot-ashton | Wikipedia | yes: "Built 1899", "Opened 1900", bare years | built: looked |
| knechts-covered-bridge-springtown | Wikipedia | yes: "Built in 1873" only | built: looked |
| vineland-carnegie-library | 6abc, February 13, 2026 | yes: "dates back to 1904" only | built: looked |
| | NJ Monthly, April 8, 2013 | yes: no date for Vineland | |
| lowville-lbr-yard | Wikipedia, Lowville and Beaver River Railroad | yes: names no architect or builder | archs: looked |
| portland-carnegie-library-mi | Michigan marker PDF (www2.dnr.state.mi.us) | no: 404 | archs: later |
| niles-carnegie-library | newspapers.com page | no: robot check, left alone | archs: later |
| | Detroit Public Library postcard page | no: ended without loading a page | |
| pleasant-hill-depot-mo | Historical Marker Project | no: went to the site's "/lander" address, no text | archs: later |
| gallipolis-carnegie-library | Bossard Memorial Library, history | no: did not finish loading | archs: later |
| | free-images.com copy of the Commons picture | yes: names nobody | |
| | Wikipedia, Gallipolis City School District | yes: names nobody | |
| st-johns-lutheran-church-central-ave-albany | PropertyShark, 160 Central Avenue | no: robot check, left alone | archs: later |
| | Finding Your Past blog | yes: names nobody (its dedication day is already on the place) | |

## Sites that showed a robot check

- propertyshark.com ("Performing security verification"), for the second time.
- newspapers.com ("Performing security verification").

## What was not checked, and tips

- Pages not tried this run: the state review board PDF on parks.ny.gov (Railway Steel Spring), the New Jersey
  Historic Preservation Office PDF and the Rutgers download (Vineland), the other Bucks County pages (Knecht's),
  the Preservation Alliance page and the Register record (Clay), the Register record for Knecht's. PDF and
  download addresses were left because a browser offers them as downloads.
- The Historical Marker Project address now lands on a "/lander" page with no text: it looks parked, and
  the Pleasant Hill depot has no other source on file.
- The Michigan marker PDF address answers 404 in a browser as it did from the shell: the address is gone, not blocked.
- npgallery.nps.gov and bossard.sb10.oplin.org did not finish loading in one try in the browser either.
- Wikipedia opened every time in the browser; the earlier failures there were rate limits (HTTP 429) from the shell.
- No page told the session to do anything.
