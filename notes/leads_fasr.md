# leads_fasr: Leads: a Galveston synagogue, the Star-Telegram building, the Belgravia and three more
state: Manitoba, New York, North Carolina, Pennsylvania, Texas
region: adk, mb, nc, pae, tx
date: 2026-12-08
places: 6
file: data_leads_fasr.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`; all sixteen settled or put back. Outcomes: 6 added, 1 onmap, 2 gone, 2 dropped, 3 nosource, 2 later, 0 not reached.

Added: Congregation Beth Jacob, Galveston (the Register nomination read in full for walls, architect, dedication and the 1963 addition; service time from the congregation's own page); the Fort Worth Star-Telegram Building (Historic Fort Worth's two pages); the Belgravia Hotel, Philadelphia (Register record and Wikipedia only: the form is not digitized, so the entry is short and brick is not checked); the Miller Homestead, Au Sable, NY (Register record and Wikipedia; whether it still opens as a museum is not confirmed, so it is view-only and conf mixed); the Brothers' Spring and African School marker, Winston-Salem (HMdb text; whether the spring survives and who owns the slope not checked); the Transcona Cordite Plant traces, Winnipeg (Manitoba Historical Society page; pin on the city's trail panels, about 4 km from the plant site, access to the plant site not checked). All pins looked at on the aerial and on their buildings or features. Pictures: one chosen (Star-Telegram, a 2009 view of a Star-Telegram entrance at the pin, which may show a later part of the complex), one none, the rest from Wikipedia or nothing on Commons.

Closed: Seton Hospital grotto is on the map as seton-hospital-grotto (its exact spot is still not pinned). First Radisson, Minneapolis: razed 1982 (Carlson Companies history). Los Angeles City Hall of 1888: demolished after 1928 (KCET Lost LA). Wichita First United Methodist: a 1964 mid-century modern church, dropped. Big V Ranch House: private ranch house with no known public view, dropped. Nosource: the Wichita "Pacific Hotel" (no such hotel found), the Cedar Rapids "old YMCA" (which building is unknown), Morningside Hospital, Tulsa (Wikipedia gives the 1918 brick building at 512 North Boulder but nothing on whether it stands).

Pages that failed (leads put back with `later`): St. Mary Catholic Church, Elgin (Diocese of Rockford parish page 403, Northwest Quarterly 403, Elgin chamber 403, catholicchurchtimes 429); Elgin Turners hall (historicelgin.com/112-villa-street 404, nothing else found).

Where I hesitated: Beth Jacob, because its 1963 addition is modern movement work; the 1932 front is a simplified Moorish Revival in buff brick and is the subject, so it was added. Big V, dropped rather than nosource, since the form was read and describes a private farmhouse. Morningside, nosource rather than gone: nothing read says the building is gone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Morningside Hospital first building | Tulsa, OK, 512 North Boulder Avenue | Wikipedia (Medical facilities in Tulsa): begun 1918 in a brick building there; Flower Hospital used it 1925 to 1941 | Whether it stands: look at the address on the aerial and find a source |

## Tips
- `start.py` region-code output can be got quickly with `start.py "Town, ST" | grep -A3 "Region codes"`.
- The Star-Telegram has two buildings on Commons named for it: the 1921 four-storey one at 400 W. Seventh and the tall Fair Building tower; only the first is this entry.
