# ms_pnlq: Mississippi: Panola County (Como, Batesville, Sardis)
state: Mississippi
region: ms
date: 2026-12-26
places: 4
file: data_ms_pnlq.py

## What this batch is
Four places in Panola County: the Batesville Historic District and the Como Commercial Historic District (both towns, pinned at their middles), the Popular Price Store in Como (1899, brick, the only extant commercial building by Andrew Johnson that is listed), and the Tait-Taylor House in Como (1892 Queen Anne, Andrew Johnson). Only four pins showed a building on the aerial, so the batch is short on purpose. Sources read: the Mississippi Department of Archives and History's inventory record for each building (name, address, date, style, National Register date, context), and the state inventory layer for the county (566 records, 24 flagged on the Register), whose points were checked against satellite and bare-ground pictures. Not checked: the Register list page (the Wikipedia address answered 429), on the ground, hours, present condition, interiors, brick colour, and whether the stores still trade.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Holy Innocents Episcopal Church | Como, 311 Main St N | 1872 Carpenter Gothic, NR 1987 (MDAH 24802); a strong one | The state point and the aerial show a street and a car park, no church. Needs a point from the ground or a clearer picture |
| Wardlaw-Swango House | Como, 204 Sycamore St | 1898 Queen Anne with tower (MDAH 24789) | No building clearly at the point |
| Fairhill (Short's Hill) | Sardis, 203 Childress St | 1870 to 71, Andrew Johnson (MDAH 24866) | Pin on a grass lot; the house is about 60 m north |
| The Well (Strickland Place) | 5 mi E of Sardis | c.1840 log dogtrot, oldest structure in the county, NR 1982 (MDAH 24944) | Pin is in woods; the two listing dates conflict (17 and 12 Dec 1982) |
| Fredonia Methodist Church | Fredonia | c.1848, oldest church in the county, NR 1978 (MDAH 24832) | Pin in a pasture; no building visible |
| Davis Chapel Methodist | Old Panola Rd | 1851 Greek Revival (MDAH 24945) | A metal-roofed building 20 m off looks modern |
| Hall-Roberson House | Sardis, 510 Main St S | 1885, Andrew Johnson (MDAH 24943) | A house about 26 m north of the point |
| Ballentine-Bryant House | Sardis, 506 Butler St | 1904 to 05 Queen Anne (MDAH 33387) | Pin on grass |
| Eureka Cinema | Batesville, 98 Eureka St | 1930 Art Deco (MDAH 40172) | Record only, no description; no aerial look yet |
| Single-pen house ruins | NW of Batesville, 34.37733, -90.04062 | c.1870, ruin (MDAH 24750) | Record only; not looked at |
| Orient Lodge No. 72 | Como area, 3752 Compress Rd E | c.1890, lodge and colored school (MDAH) | No second source |
| Barnacre (Robert M. Carrier House) | Batesville, Barnacre Rd | Dated c.1850 but Colonial Revival: the dates conflict | Settle the date first |

## Tips
- The state inventory's map points are the state's own, and in this county they are often 20 to 120 m off the building. The record pages (the apps.mdah.ms.gov facts view) carry the date, style and NR text, so use the record first, then the aerial.
- The Register list page for the county returned HTTP 429; gaps.py also failed (502). Try the list again on a later day.
- The street geocoder's points for Como and Sardis addresses are street-interpolated and were 40 to 120 m off the state points; they did not settle any pin.
