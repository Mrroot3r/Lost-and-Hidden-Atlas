# de_hzpt: Delaware: houses, churches, a depot and a broiler house, Kent and Sussex
state: Delaware
region: de
date: 2026-11-29
places: 13
file: data_de_hzpt.py

## What this batch is
Thirteen Register-listed standing places in Kent (Brecknock, Eden Hill, Tyn Head Court, Mordington, Star Hill AME Church, Woodside Methodist, the Milford Old Fire House) and Sussex (First Broiler House, Milford station, Fisher's Paradise, Spring Banke, Trinity Methodist at Bridgeville, the WCTU fountain at Rehoboth Beach). Facts come from the Park Service Register records and forms (form.py) and Wikipedia raw text (wiki_raw.py). Not checked: owners, parking, hours and interiors (no page of whoever runs these places was found; a search found none for the Star Hill Museum or the First Broiler House), and the aerial only shows buildings near the Register coordinates, so several pins are marked area. Brick is '?' where no source or picture gave its colour; the station is red brick from its Commons picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Georgetown Coal Gasification Plant | Georgetown, DE (38.69472, -75.38778) | Register 85002696; Wikipedia says the state's GIS lists it destroyed or demolished | Whether anything stands |
| Mispillion Lighthouse | Lewes, DE | Moved to Shipcarpenter Square in Lewes and rebuilt in 2004 as a replica with the old structure; steel tower at original site demolished 2008 (Wikipedia) | Whether anything public to see |
| West Potato House | Delmar, DE | Demolished per Wikipedia (Register 90001701) | Not added |
| Nanticoke Indian Community buildings | Millsboro, DE (38.606, -75.215) | Register 79003308-15: Indian Mission Church, Harmony Church, Indian Mission School | Tribal permission wording; a source for visiting |
| Smyrna Historic District | Smyrna, DE | Register 80000930 is the district; its form is long | Best buildings and the Opera House |

## Tips
- The Register coordinate for the WCTU fountain (09000052) in the NPS record is wrong (about 38.716, -75.697, inland west of the state); Wikipedia's point (-75.076) is at Rehoboth Beach.
- publish.sh makes a branch named after the batch key; this scheduled run was told to push to claude/admiring-fermi-9pjcsa instead.
- app_smoke.js needs the Android www build; for a places-only change smoke.js on dist/web is the right one.
