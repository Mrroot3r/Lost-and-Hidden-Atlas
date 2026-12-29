# ar_kewl: Arkansas: Cross County (Wynne, Levesque, Village Creek and Parkin)
state: Arkansas
region: ar
date: 2026-12-27
places: 11
file: data_ar_kewl.py

## What this batch is
The county's first batch: downtown Wynne, six other Wynne buildings or houses, two country schools (one in Parkin's
state park), the concrete cotton gin at Levesque and the sunken Military Road in Village Creek State Park. Facts come
from National Register nominations (tools/form.py), the Encyclopedia of Arkansas, the Wynne "Walks through History"
tour script, the county historical society and Arkansas State Parks. Buildings were checked on USDA aerials of
August and September 2025, after the March 2023 Wynne tornado. NOT checked: nothing was visited; parking; current
owners; which roof at Levesque is the 1941 concrete gin (judged from the air); the worn road itself was not picked out
on LiDAR, so its pin is the trailhead. The state's AHPP survey layer was not read (a 403 was recorded on the first
try, and it was left alone). No free picture was found for the Block house, New Hope School or the gin.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Wittsburg Store and Gas Station | Wittsburg, AR | On the National Register (listing 00001386); a general store of the 1930s to 1970s | Which building it is, from a ground picture, and that it stands |
| Wynne wholesale district | Wynne, AR | Register district: waterworks of 1904 to 1908, water tower, 1917 grocery warehouse | A look showing the old buildings still stand |
| East Hamilton Avenue district | Wynne, AR | Register district of houses; the Register's coordinate is wrong | Street pictures and which houses survived 2023 |
| Parkin Main Street, north side | Parkin, AR | The south side burned about 1951 (a resident's account) | A source and picture for the north-side buildings |
| Vanndale | Vanndale, AR | County seat from 1884; courthouse of 1888 (Wynne tour script) | Whether any old building stands |
| Cherry Valley and Hickory Ridge | Cherry Valley and Hickory Ridge, AR | Old railroad towns (Encyclopedia of Arkansas) | A named old building with a source |

Gone, set aside in the skip list: Grace Episcopal Church (1917, wrecked in 2023), the Deadrick House (about 1850,
collapsed about 2013) and the Missouri Pacific depot (demolished 1993). Two other listings withhold their location.

## Tips
- A place with th= and no thn= stops tools/export.py (and so all.sh) with an AttributeError: give thn= too.
- Brandonrush's Commons pictures (2020) cover many Register listings here.
