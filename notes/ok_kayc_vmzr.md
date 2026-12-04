# ok_kayc_vmzr: Kay County, Oklahoma
state: Oklahoma
region: ok
date: 2026-12-04
places: 13
file: data_ok_kayc_vmzr.py

## What this batch is
Thirteen places in Kay County, north Oklahoma, from Ponca City, Newkirk, Blackwell, Tonkawa and Washunga to the old 101 Ranch and the Chilocco school campus. Facts come from the Park Service record and nomination forms (`form.py`) and Wikipedia raw text. Pins were checked on the aerial; several were moved (Marland Grand Home, courthouse, Chilocco, 101 Ranch, Tonkawa armory) and the Tonkawa armory and Larkin Hotel took address-lookup points because the Wikipedia/Register points were off. Pictures for all 13 were chosen from Commons sheets. Hours: the Poncan Theatre box office hours and the Marland Grand Home hours come from search-result text only (the pages themselves were not opened); the Electric Park Pavilion museum has hours `?`. Not checked: what is inside any building, present owners of the Soldani Mansion, Larkin Hotel and Milling Elevator, whether the Santa Fe Depot is open since its 2026 reopening, and whether the Kaw agency's arched door survives. Brick is `?` for most because no source or picture settled the colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Big V Ranch House | Ponca City, OK (36.6192, -97.1753) | 1903 frame house, headquarters of the Vanselous ranch (NR 84003068) | Private ranch; no source on public view or present state |
| Mahoney House and Garage | Tonkawa, OK (36.6814, -97.3092) | 1928, NR 84003074 | The form is photographs only; no text read |
| Kaw City Depot | Kaw City, OK (36.7647, -96.8586) | Santa Fe depot 1902, NR 79001996 | Form is photographs only; no other source |
| Aupperle Dairy Barn | Newkirk, OK (36.9213, -97.0303) | 1934-1954 farm, NR 12001038 | Form read only for its listing data; private farm |
| Blackwell and Ponca City WPA/school listings | Kay County | Many Register-listed schools, armory, power plant | Not read |

## Tips
- `form.py` gave a readable form for most Kay County listings; the 1970s to 1980s ones are often photo captions only, so lean on Wikipedia and the Commons picture sheet.
- Wikipedia/Register list points were wrong for the Tonkawa Armory (in a field), Larkin Hotel and Chilocco; `tools/geo.py` with the street address was the fix. Commons pictures with a position ("NAMES IT") confirmed the Kaw agency and Larkin pins.
- Pincheck sheets are 420 px for 300 m; `look.py` pictures are 560 px for twice the half-width given, so a spot read from a wide look picture is many times further than it seems.
