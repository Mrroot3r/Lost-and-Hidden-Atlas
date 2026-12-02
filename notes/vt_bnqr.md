# vt_bnqr: Bennington County, Vermont
state: Vermont
region: vt
date: 2026-12-02
places: 12
file: data_vt_bnqr.py

## What this batch is
Twelve places in Bennington County, the thinnest ground on the map (region vt, 8 places before): four covered bridges (Arlington Green, Silk, Burt Henry, Paper Mill Village), the Bennington Battle Monument, Old Bennington village, Park-McCullough House, the North Bennington depot, the Holden-Leonard Big Mill, Governor Galusha's homestead in Shaftsbury, Jenks Tavern in Rupert and Hildene in Manchester. Facts come from the National Register records and forms (form.py), Wikipedia articles read with wiki_raw.py, and the home pages of Park-McCullough, Hildene and the Vermont State Historic Sites (December 2026). Pins were looked at on the Vermont aerial; five were moved (Silk, Burt Henry, Park-McCullough, Jenks Tavern, Hildene a few metres), and the Register point for Galusha and for Hildene falls in woods, so Galusha is `prec='area'` on US 7 in Center Shaftsbury. Not checked: hours for Hildene and the Battle Monument (the pages read gave none; the state page says the observation level is closed), parking for any place, who owns the bridge roads, what Old First Church and the depot are used for now, and Hildene, Park-McCullough and Old Bennington brick (left `?`). Galusha is recorded as `lego='yes'`, `trig='yes'` from the 1979 Register form's own words about its Doric triglyph frieze and guttae. Five places have a Commons picture chosen by looking at the sheet; the depot has none on Commons.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Walloomsac Inn (abandoned wooden hotel) | Old Bennington, VT (about 42.8838, -73.2140) | A Commons photo of a derelict multi-storey wooden hotel with balconies lies about 190 m from the Old Bennington pin, captioned "Obviously haunted"; Wikipedia's Battle Monument article says President Harrison held a reception at the Walloomsac Inn in 1891 | A source naming the building, its date and whether it still stands |
| Bennington Railroad Station | Bennington, VT (42.88182, -73.19896) | Register listing 88001301 | Form read and a source on use today |
| Equinox House | Manchester, VT (43.16216, -73.07328) | Register listing 72000107, hotel and historic district | Sources read |
| Sheldon Store | Rupert, VT (43.25849, -73.22435) | Register listing 100007308 | Form read |
| Robert Frost Farm | South Shaftsbury, VT (42.94139, -73.1949) | Register record 68000047 (significant years 1930 and 1938); the form is not digitised | Any readable source and the right pin |

## Tips
- The Register list's coordinates were wrong for Hildene (about 500 m off) and Galusha (in woods about 300 m west of US 7); the Wikipedia point was right for Hildene.
- page.py cannot read guessed paths on hildene.org and parkmccullough.org; the home page gave Park-McCullough's hours but Hildene's page only listed events.
- photo_find.py showed, for Old Bennington, a Commons photo of a derelict wooden hotel: a lead.
- A 2018 Commons photo of the Galusha house shows a Shaftsbury Historical Society Museum sign: the house may now be open; a session with a readable society page could set acc and hours.
