# ar_wqjt: Arkansas: Logan County (Paris, Ratcliff, New Blaine, Magazine, Booneville)
state: Arkansas
region: ar
date: 2026-11-29
places: 10
file: data_ar_wqjt.py

## What this batch is
Ten standing places in Logan County, Arkansas, drawn from the Atlas's own gaps list (National Register listings it lacked) after `choose.py --claim --thinnest` gave Arkansas (81 places before, 91 after): the 1908 courthouse and the 1903 jail museum in Paris, Smith Hospital, St. Anthony's Church at Ratcliff, the Anhalt Barn, the Cove Lake and Jack Creek CCC/WPA bathhouses, Union Church and School, Magazine's concrete-block city hall and jail, and the Tuberculosis Sanatorium district at Booneville. Facts come from the Park Service record and nomination form (`form.py`), Wikipedia (`wiki_raw.py`) and web search results (jail museum hours, sanatorium use). Not checked: interiors, owners of the barn, Union church and St. Anthony's, parking, forest recreation areas' opening, sanatorium museum hours, whether Smith Hospital is in use. Six pins are area-only because the building was not picked out on the aerial. The task asked for a spread across the state; the claim tool said to work one county, so this is one county.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Paris Commercial Historic District | Paris, AR (35.29659, -93.73033) | Register district, 2009, around the courthouse square | its form was not read |
| Booneville Commercial Historic District, Bank of Booneville, Farmers and Merchants Bank (Masonic Lodge) | Booneville, AR (35.141, -93.9219) | Register listings, 2013 and 1993 | forms not read |
| Evelyn Gill Walker House, Tolbert Gill House, Park Hill | Paris, AR (35.2918, -93.7334) | Register houses on one street | forms not read |
| New Blaine group: Elizabeth Hall, New Blaine School, Lasater house, Farmer's State Bank | New Blaine, AR (35.2841, -93.4091) | Register listings | forms not read |
| Blue Mountain depot | Blue Mountain, AR | Wikipedia says it has been demolished | nothing to add |

## Tips
- `wiki_raw.py` gives the same Register-listing sentences as the form, so read the form's Summary paragraph only; a Python regex for "Summary" on `research/forms/<ref>.txt` was the quickest way in.
- `photo_find.py new` takes a minute or two with the login; run it in the background.
