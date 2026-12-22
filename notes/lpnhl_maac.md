# lpnhl_maac: National Historic Landmarks, Massachusetts, H to Q
state: Massachusetts
region: berk, bos, nshore, pv, south, worc
date: 2026-12-22
places: 21
file: data_lpnhl_maac.py

## What this batch is

Twenty-one National Historic Landmarks in Massachusetts outside Boston, names from H to Q on Wikipedia's state list, that the Atlas lacked. Read for each: the Wikipedia article, the Landmark or National Register form where its text could be read, and the page of whoever runs the place where it opens to visitors. The form for the Dorothy Quincy Homestead is pictures only and was not read. Left out: the Lowell locks and canals district (already on as `lowell-canals`), the Arthur D. Little Inc. Building in Cambridge (an ordinary office building of 1917) and the Kennedy Compound in Hyannis Port (a family's private home; no page read says anything of it can be seen from a public way). Every pin was looked at on the 2023 aerial. Not checked: main-season tour times at the Kennedy Birthplace and the Olmsted house, tour times at the Benjamin Lincoln House, daily hours at Historic Deerfield, the 2027 open days at the Quincy Homestead, museum hours on Nantucket, parking at Lexington Green, whether Harvard Yard and the passage in Memorial Hall are open on a given day, how much of the Minot house shows from the road, and whether the Putnam House still takes guests. The Natick parsonage is 16 Pleasant Street in its form and 14 on OpenStreetMap; the shape of the house on the aerial matches the form.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips

- When `form.py` answers 504 or "placeholder" for a form, `https://npgallery.nps.gov/pdfhost/docs/nrhp/text/<reference number>.pdf` usually opens from the shell; run `pdftotext -layout` on it.
- `osmnear.py` prints one corner of a building's outline, not its middle, so a pin copied from it can sit 5 to 25 m off, on a lawn or the house next door. Work out the middle of the outline, or move the pin with `pix.py` after looking.
- The scanned forms' text can drop a line: Memorial Hall's "red and black brick" lost the word "red" and was read from the page picture.
