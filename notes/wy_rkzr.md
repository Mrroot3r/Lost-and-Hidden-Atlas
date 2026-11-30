# wy_rkzr: Wyoming: Crook, Sublette and Sweetwater
state: Wyoming
region: wy
date: 2026-11-30
places: 8
file: data_wy_rkzr.py

## What this batch is
Eight standing buildings from National Register listings the Atlas lacked (`gaps.py`), in three counties: Ranch A and the Sundance bank and school (Crook), the Old Headquarters Area at Devils Tower (Crook), the Daniel School (Sublette), and the Reliance School and Gymnasium, Slovenski Dom and Bairoil Town Hall (Sweetwater). Wyoming had 91 places before and 99 after. Sources: Park Service records and forms (`form.py`), Wikipedia as raw text, the Wyoming SHPO and NPS pages named in the links, and web-search results for access. Not checked: hours for every place (all `hours='?'`; web searches gave no current hours page), whether the Sundance, Reliance and Bairoil buildings are in use, parking points (no `th=`), and the interiors. Pins: the Park Service point for Reliance lay 1 km out in empty desert and the Ranch A point 380 m off in a meadow; both were moved to OpenStreetMap / Wikipedia points that fall on buildings in the aerial. The Devils Tower pin is the visitor centre under trees; the Daniel pin is on the building at the geocoder's point, which I could not tell from the aerial alone to be the school. Red brick: Reliance recorded `yes` from a Commons photograph; Sundance bank `no` (sandstone per the article); Daniel and Slovenski Dom `no` (wood); the rest `?`. `app_smoke.js` could not run here (its server on port 8772 was not up), so the Android check is left to the owner; `smoke.js` ran clean on a new place.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Church of St. Hubert the Hunter and Library | Bondurant, Sublette Co. (43.20146, -110.40672) | Register 01001525, significant 1940-43; the form's text layer is unreadable | A readable source and a look at the pin |
| Steele Homestead; Jensen Ranch; Circle Ranch; Sommers Ranch; Craig Cabin | Sublette Co. | Register listings (85000870, 88000552, 87000778, 09000454, 16000648) | Forms with text and public access |
| Elinore Pruitt Stewart Homestead | McKinnon, Sweetwater Co. (41.01404, -109.99425) | Register 85000871; c.1898 log cabin with c.1909 additions (Wikipedia) | Form text is photographs only; access and owner |
| Vienna Saloon; First National Bank; Gras House | Rock Springs | Register listings 93001492, 80004054, 86000355 | Own sources (the first two sit in the downtown district form) |
| South Superior Union Hall | Superior, Sweetwater Co. (41.76255, -108.96829) | Register 83004305 | Form text is a placeholder |
| Devils Tower entrance station, ladder, entrance road | Devils Tower | Register 00000852-855 | Not looked up |

## Tips
- `form.py` text for many Wyoming forms is only photo captions or a placeholder; Wikipedia's raw text and the SHPO listing pages carried the facts.
- The Park Service point can be a kilometre out (Reliance): always compare with `geo.py` and the Wikipedia list row, which differed.
- `pincheck.py` takes `--ids a b c` as separate arguments, not comma-separated.
