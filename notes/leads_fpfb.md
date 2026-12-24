# leads_fpfb: Leads settled: a 1786 stone house, an octagon, a paint works, a lost county seat's courthouse, a lookout and a jail
state: Michigan, Missouri, Montana, New York, Texas, Washington
region: hud, kcmo, mi, mt, tx, wa
date: 2026-12-24
places: 6
file: data_leads_fpfb.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads were handed out: **6 added, 1 on the map, 2 gone, 0 dropped, 4 nosource, 1 later, 2 not settled** (left in the queue).

Added (`data_leads_fpfb.py`):
- Van Bergen House, New Baltimore, NY: the Register record (architect field Thomas Houghtaling, Federal, 1786 and 1820) and Wikipedia (stubblestone, slate hipped roof, smokehouse). The Register form is a placeholder and New York's copy is not online. Pin is `area`: the list point falls on open ground between two houses; which one is the stone house was not told on the aerial.
- Currier House (octagon), Almont, MI: Register record and Wikipedia, which quotes the state marker. Wikipedia gives the listing as July 10, 1975, the record 6/10/1975; the entry says only 1975. Pin `area` (roof under trees).
- Sewall Paint and Glass Company Building, Kansas City: the nomination (Missouri State Parks copy) read in full. Red brick from the Commons photographs opened in this session (picture set). `apart=` to the Faultless Starch entry next door. Built date recorded (completed 1903).
- Old Pacific County Courthouse, Oysterville, WA: the Oysterville Historic District nomination (No. 10, "said to be" the first courthouse, early 1860s) and two HMdb markers (Daughters of the Pioneers: oldest house, courthouse 1863-1875; the 1875 courthouse marker). `conf='mixed'` since the dates are reported, not firm.
- Union Peak Lookout, Granite County, MT: Fire Lookouts of the Northwest (72 ft tower with tent; ground house 1952), the National Historic Lookout Register certificate on HMdb (tree platform 1930, 70 ft tower 1935, groundhouse 1963) and the FFLA list (ground, standing). Dates disagree, both given, `conf='mixed'`. Access `permit` from DNRC's public-use page (conservation license; public roads or roads signed open only); the road to the summit and its season were NOT checked, nor whether it is staffed.
- Old Sabine County Jail, Hemphill, TX: THC marker 7578 (contracted 1903, finished 1904, Huffman's local brick, remodeled 1925), THC museum listing (hours as of 2021, address 211 Starr Street), a Waymarking write-up (jail until 1982). The city's museum page answers 404, so hours are the 2021 listing's. Brick `?` (no picture looked at). Pin `area`: the marker is "in situ" on the courthouse grounds, but the museum's street address geocodes about 400 m west; the building was not confirmed on the aerial. Built date recorded (completed 1904).

Closed: Melcher Covered Bridge onmap; Leah Harvey Junior High (Santa Fe) gone, replaced by the county administration complex of 2019; Riegel Covered Bridge gone (arson 1979); Bedford Furnace, Red Hill tower (TN), Cox's Mill house, Zack Simmons House nosource; First Baptist Church, Mobile, later (alabamamosaic.org reset, mobilebaymag.com 403).

Not settled, left in the queue: West Myrtle Butte Lookout (no source says whether it came through the 2024 Falls fire; InciWeb updates read did not name it) and Slossfield Community Center (Bham Now, August 2026: redevelopment under way, completion due February 2027, so look after that).

Pictures: photo_find was run; Sewall has one; Van Bergen and Oysterville have none that fit; the look for Union Peak and the Sabine jail timed out twice and nothing was recorded for them.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py look` with five places ran past two minutes and later past five; ask for one or two places at a time.
- `page.py` read sah-archipedia.org on December 23, 2026, though the tools still list it among the sites the shell cannot reach: try it before recording "later".
