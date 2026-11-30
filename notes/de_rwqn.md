# de_rwqn: Delaware: lost follies and churches, farms and houses, Sussex and Kent
state: Delaware
region: de
date: 2026-11-30
places: 16
file: data_de_rwqn.py

## What this batch is
Sixteen places in Sussex and Kent counties, Delaware (ground from `choose.py --thinnest`; the state had 88 places, now 104): two vanished sites (the Portsville "Lighthouse" folly, Blackwater Presbyterian Church) and fourteen standing houses, farms, churches and schools. Sources: the Park Service's Register record for every place, the nomination form where its text could be read (Portsville, Blackwater, Golden Mine, Indian Mission School, Mifflin-Marim), and Wikipedia read as raw text for the rest. Teddy's Tavern's form is unreadable scanned menus, so its entry rests on Wikipedia, and its present use and condition were not checked. Not checked: hours, owners, parking, interiors, whether any trace of the two lost sites can be seen. Pins were looked at on the Esri aerial only (no LiDAR; nothing is in woods). Portsville's public fishing access rests on Wikipedia alone. The Delaware State Museum's pin is on the museum block, not on the church itself.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Spring Garden (Lewis Homestead) | near Laurel, Sussex (38.5645, -75.5669) | c. 1782 brick house, Wikipedia and Register record 82002362 | The Register point falls on North Laurel Elementary School's field; the house's real spot was not found |
| Mispillion Lighthouse | Milford / Lewes (Register 86002919) | 1873 lighthouse; tower burned after lightning, remains rebuilt as a replica in Lewes 2004 (Wikipedia) | Where the replica stands and whether it can be seen from public ground |
| Scott's Store, Cherbourg Round Barn, West Potato House, Burton Hardware Store, Perry-Shockley House | Sussex and Kent | All listed in the Register but demolished or burned (Wikipedia) | Nothing to see; not added |
| Georgetown Coal Gasification Plant | Georgetown (85002696) | Wikipedia: listed as destroyed or demolished in the state's records; the form is photographs only | Whether the brick building survives |
| Smyrna Opera House (old town hall) | Smyrna, Kent (80000930) | 1870s town hall with mansard roof, rebuilt after a 1948 fire (Smyrna district form) | A source about the building itself, not the whole district |

## Tips
- `gaps.py` lists West Woods Methodist Episcopal Church (07000246) under Sussex, but it is in Montgomery, Alabama; McColley's Chapel (11000859) is in Newark, New Castle County.
- Many Sussex listings are demolished (Wikipedia says so, the Register record does not): read the Wikipedia opening before spending time on a form.
- A gaps.py county list with no Wikipedia article for the item often has no readable form either (scans of menus, photographs only).
