# hours_yggw: the last 29 churches waiting anywhere, and two Vermont museums
state: several (Montana, Saskatchewan, Maryland, Quebec, Louisiana, Arkansas, Utah, New Brunswick, Rhode Island, Idaho, Alaska, Delaware, District of Columbia, Kentucky, New Mexico, South Dakota, North Carolina, South Carolina, Maine, Alabama, West Virginia, New York, Vermont)
region: several
date: 2026-12-05
places: 0
file: hours_yggw.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. It took the 29 places of worship still waiting anywhere (New York had one left), then two museums. Thirty-one places were looked up: 4 got a row from the page of whoever runs them, read in the session; 27 are recorded `?`. These churches were the leftovers that earlier sessions passed over, and almost none has a page of its own: most are small rural or historic-only buildings with nothing online but the Register form, Wikipedia, a marker site or directories (not sources).

Rows recorded:
- Grace Episcopal Church, Taylors Island MD: the Grace Foundation's page on oldtrinity.net. Used only occasionally for services; an annual service and meeting on the grounds each spring, date not given. Not marked open.
- St. Alexander Nevsky Chapel, Akutan AK: the Orthodox Church in America's parish page (OCA-AK-AKUSAN, mailing address Akutan). No service times; "Serviced by Deanery clergy". Not marked open.
- Hildene, Manchester VT: hildene.org/visiting/hours. Seasonal hours. Open.
- Bennington Battle Monument VT: the Vermont State Historic Sites hours page. The 2026 season (May 22 to October 31, daily 10 to 5); the dates will need reading again for 2027.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Corinth Baptist Church, Union SC | corinthbaptistchurch.thechurchco.com | That site is a Georgia church of the same name (770 telephone): not this one |
| Old St. Paul's, Odessa DE | historicodessa.org | The Historic Odessa Foundation's five properties do not include it |
| Central Congregational, Eastport ME | eastport-me.gov church list | 404 |
| Fort Pierre Congregational SD | historicpierrefortpierre.com | A historical society page quoting an old sign ("Worship Hour 11:00 A.M."), not the church's own; only a state directory otherwise |
| Holy Fellowship Episcopal, Greenwood SD | episcopalchurchsd.org find-a-church | Drawn by script, nothing readable |
| St. Radegonde, Lafleche SK | searches for an Archdiocese of Regina parish page | Only a mass-times aggregator found |
| Silver Bush (Anne of Green Gables Museum), Park Corner PEI | annemuseum.com | 403; left waiting |
| Knik Museum AK, Nathanael Greene Homestead RI | their own sites | Would not connect; left waiting |
| Museum of the Bible DC, Ganong Chocolate Museum NB | their own sites | Only "open today" lines or no times through the page reader; left waiting |
| The other 21 churches | Wikipedia, Register forms, marker and heritage-register pages | No congregation or denomination page found in two searches |

## Leads
None.

## Tips for the next session
- No church now waits anywhere: the next hours session takes museums and house museums (`hours.py list` without `--kind worship`).
- Old St. Ann's, Brooklyn is owned by Packer Collegiate Institute, a school; it is unlikely ever to have visiting hours.
- Bennington Battle Monument's row carries 2026 season dates; re-read the state page in spring 2027.
