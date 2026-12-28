# towns_jkdk: Old village centres: Clyde, Lyons, Waterloo, Morris
state: New York
region: cny, scho
date: 2026-12-28
places: 4
file: data_towns_jkdk.py

## What this batch is
Towns job, scheduled run. `choose.py` drew Rensselaer County, and New York was taken at large. The Park Service's map service answered 502, so `gaps.py --districts` listed nothing; districts were found in Wikipedia's county Register lists (`wiki_raw.py --rows`). Four town entries: Clyde (100004803), Lyons (100002190), Waterloo (100000895) and Morris (13000031). Each was written from the Register record and nomination form (`form.py`), checked against the village's Wikipedia article where it said anything useful, with FingerLakes1 for what has come down since. Not checked: anything on the ground, which shops are open, hours of the Galen Historical Society museum and the Otsego fairgrounds, and who owns the parking lots. Brick is `?` except Clyde (`some`: the form calls the 1914 Briggs Bank red brick). Pins were looked at on the leaf-off aerial; Lyons was moved into the courthouse park. Districts looked at and passed over without being set aside, because the form is not digitized and no other description was opened: Cherry Valley, Cazenovia, Palmyra, Oxford, Hamilton, Middlefield, Roxbury, Oneonta, Hammondsport, Nunda, Avon and Prattsburgh.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- With the Park Service map service down, `wiki_raw.py --rows "National Register of Historic Places listings in X County, New York" -g "Village[^|]{0,40}Historic District"` finds districts, and newer listings (numbers from 100000000) usually have a readable form.
- Read recent news before writing up a village centre: Clyde's nomination of 2019 still lists a block taken down in 2025.
