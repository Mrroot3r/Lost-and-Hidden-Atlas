# tn_ghmq: Tennessee: Grundy County
state: Tennessee
region: tn
date: 2026-12-03
places: 13
file: data_tn_ghmq.py

## What this batch is
Thirteen places in Grundy County on the Cumberland Plateau, the county `choose.py --thinnest` and `gaps.py` pointed to in Tennessee (24 Register listings missing): two coke-oven sites, Wonder Cave, the Marugg scythe works, three R. M. Crick stone arch bridges, the Savage Gulf stagecoach road, the Swiss-colony Stagecoach Inn, and four buildings (Christ Episcopal in Tracy City, the Coalmont bank, DuBose's Mission-style school, Wrenn's Nest). Every fact is from the Park Service record and form (`form.py`) of the listing; the state-park pages (tnstateparks.com) gave the access lines for Savage Gulf and Fiery Gizzard (Grundy Lakes). Not checked: ownership today of the coke ovens, bridges, inn and Wrenn's Nest; any hours (Wonder Cave's own site answered 403); whether any pin is on public land (the map data showed none of them on mapped public land, so the bridges, Grundy Lakes and the stagecoach road are marked view, not public). Pins: Wonder Cave, the inn and the stagecoach road are area pins (woods or no building to see); the rest were looked at on the aerial, but the bridges and ovens are hidden under trees and sit on the Register coordinates. Pictures: seven found on Commons by Skye Marthaler (the 2014 Register photo series) and one by another photographer; five places have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Monteagle Sunday School Assembly Historic District (82003974) | Monteagle, TN (35.24488, -85.83760) | Register district of 1982 with about 170 listed buildings (cottages, gates, a manager's house); its form is mostly photographs | text of its history and the best buildings; Wikipedia/the Assembly's own page |
| Wonder Cave Historic District | Monteagle, TN (35.27347, -85.84865) | Added as an area pin | exact cave entrance and the owner's hours (site returned 403) |
| Highlander Folk School Library Building (100007964) | Monteagle, TN (35.25508, -85.80863) | Listed recently; Park Service record only was found | no form text or state copy was read |
| Stoker-Stampfli Farm (87000525) | Gruetli, TN (35.39234, -85.64537) | 1869 house of a Swiss colonist, five outbuildings of about 1913, log barn dated 1927 (form read) | owner and any public view; probably private |
| Hampton, Shook and Patton houses; Frank White House; Woodlee and Northcutt houses; Northcutts Cove Chapel | Tracy City, Coalmont, Altamont | Register houses; forms for Hampton and Shook were downloaded but not written up; the chapel's file holds only photo captions | house forms read in full; ownership |
| Beersheba Springs Historic District (80003801) | Beersheba Springs, TN | Atlas place 1.4 km away may already cover it | check the existing entry before adding |

## Tips
- `choose.py --claim` printed Tracy City's old-town centre with no Atlas place; `start.py "Tracy City, Tennessee"` found no leads, so the gaps list was the only starting point.
- `photo_find.py look` took 412 s for five places while Commons would not accept the login, then 57 s for six once logged in: start it in the background early.
- `tools/smoke.js` needs `dist` served first (`python3 -m http.server 8766` in dist); `app_smoke.js` is for the Android build and fails on the hosted one.
- The 1987 Grundy County forms are short and plain: `awk '/DESCRIPTION:/{f=1} f'` on the kept text in research/forms gives the useful part.
