# ms_qdrb: Mississippi: Tupelo, Senatobia, Yazoo City, Aberdeen, Macon and Kosciusko
state: Mississippi
region: ms
date: 2026-12-03
places: 10
file: data_ms_qdrb.py

## What this batch is
Ten places in six Mississippi counties (Mississippi had 113 places; claimed with `choose.py --thinnest`): Tupelo (Lee County Courthouse, the 1904 fish hatchery superintendent's house), Senatobia (Tate County Courthouse), Yazoo City (Ricks library, the Afro-American Sons and Daughters Hospital site), Aberdeen (the 1869 Mobile and Ohio depot), Athens (the 1845 jail), Macon (the 1870 jail, Old Salem School) and Kosciusko (Old First Presbyterian Church). Sources: Park Service records and nomination forms (`form.py`), Wikipedia, the Tate County government's courthouse page, Clio, WCBI reports, Mississippi Preservation, and a web search per building for its present state. Not checked: interiors, owners today, hours (only the Tate courthouse has hours, from the county's page), and whether the Kosciusko church, the Aberdeen depot and the Macon jail are in use now. The hospital's pin shows what looks like a cleared lot, so it is marked "traces" with the doubt stated. The Noxubee jail pin was moved by eye from woods to the block at 503 South Washington Street and may be a building off. Pictures: five found on Commons; Athens jail got none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Running Water Creek Bridge | Shuqualak, Noxubee County (about 33.0164, -88.6139 from the 1988 survey's grid reference) | 1928 Hipco Pratt pony truss, Register 88002487 | A pin on the crossing: under trees on the aerial and the survey point did not show a bridge |
| Mobile and Ohio depot | Aberdeen | Added here | Current state (a 1994 page says it stood) |
| Aberdeen U.S. Courthouse and Post Office | Aberdeen (33.82492, -88.54483) | Register 76001104, 1885-87, architects Freret and Mifflin | The form was photographs only; no description read |
| Monroe, Attala and Noxubee house and district listings | Aberdeen, Kosciusko, Macon | Dozens of Register houses | Not opened this session |

## Tips
- `form.py` shows nothing on a form that is only photographs (76001104, 94000200): search the state's own copy.
- Register points were wrong for the Noxubee 1870 jail (in woods, 500 m off); check every small-town pin on the aerial.
- A `none` in photo_find leaves a row in the pics file; if you then drop the place, delete its row or check.py errors.
