# al_ruhm: Alabama: Russell, Macon and Limestone counties
state: Alabama
region: al
date: 2026-12-02
places: 12
file: data_al_ruhm.py

## What this batch is
Twelve National Register places in three Alabama counties, taken from the thinnest state on the map (103 places before). Russell County (Fort No. 5, the Old Seale courthouse, Uchee Methodist Church, Bass-Perry House, Glenn-Thompson Plantation), Macon (Tuskegee courthouse, Creekwood) and Limestone (Belle Mina, Woodside, Donnell House, Blackburn House, the old Athens post office). Facts come from the Park Service record and form (`form.py`), the Wikipedia article and a web search for visiting details. Pictures: ten places have an article picture; the two others (Bass-Perry, Blackburn) got a Commons picture. Not checked: owners, hours, interiors, who manages Fort No. 5's land, whether Woodside's ruin is visible after the 2022 fire, and the Seale courthouse's present use (a search result says a museum, no page confirmed). Pins at Fort No. 5, Seale and Woodside mark the area; the Seale aerial is blurred. The Android `app_smoke.js` could not be run here (no app build), and this batch changes no app code.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Butler Chapel AME Zion Church | Tuskegee (32.41882,-85.69934) | National Register 95001022; no Wikipedia article | A source read for its history |
| Founders Hall | Athens State, Athens (34.80552,-86.96639) | National Register 85000254 | Wikipedia has no article; read the form |
| Cotton Hill | Athens (34.7325,-86.8985) | National Register 14001003 | Not read |
| Tuskegee VA Hospital district | Tuskegee (32.44464,-85.71313) | 1923 home for Black veterans, 27 buildings, listed 2012 | Which buildings stand, access |
| Girard, Phenix City, houses and districts | Phenix City | Eight Register listings (e.g. Girard High School, 83003480) | Not read |

## Tips
- `choose.py --thinnest` gave one region for the whole state; the county list from `gaps.py` was what narrowed the ground.
- Fort status uses `traces` and kind `fort`; `ruin` is not a valid kind or status (check.py says so only at merge time).
- `app_smoke.js` needs the Android build; against `dist/web` it times out waiting for "Start a field log".
