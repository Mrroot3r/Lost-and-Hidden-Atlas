# barbour_wv_zbsm: West Virginia: Barbour County
state: West Virginia
region: wv
date: 2026-12-29
places: 16
file: data_barbour_wv_zbsm.py

## What this batch is
16 places: 8 National Register listings (forms read with tools/form.py; the 2025 Belington bank nomination from
wvculture.org) and 8 from the state historic property survey (1,876 of its Barbour forms downloaded and read as text or
OCR; the rest failed or have no file). Pins checked on the state's bare-leaf imagery and dated aerials. NOT checked: anything
on the ground; how much of each private house shows from the road; opening hours of the county museum (none found);
Adaland's tour dates (its own site refuses scripts, so the state tourism page was used). 9 places have no free picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Laurel Hill battlefield | Belington (39.008, -79.914) | 1861 camp; state tourism page says walking trails with signs; survey BB-0128 | A source saying which earthworks can be seen |
| Union Lunette | Belington (39.02172, -79.93256) | 1861 earthwork behind houses, survey BB-0172, condition fair | A description; whether it can be seen |
| Stemple house | Meadowville (39.11819, -79.90933) | Red brick, c. 1900, survey BB-0306, standing | Left out as plain |
| Grand Theatre | Philippi (39.15194, -80.03928) | Red brick, early 20th century, historic district #18 | More than one line about it |
| Moatsville School | Moatsville (39.20976, -79.93390) | 1887, survey BB-1822, vinyl sided, 1960s wings | Left out as altered |
| Concrete arch bridges of 1913-1915 | Teter, Pecks, Elk and Middle Fork creeks | Federal bridge inventory; several in survey BB-0176 to BB-0181 | A reason to single one out |

## Tips
- Valley Furnace is already on the map (data_wv_hqmn.py); start.py's 15 km list around Philippi does not reach it.
- Barbour's survey has 1,900 records and most 2016-2021 forms have a text layer: download, pdftotext, delete the PDF
  (the whole set is about 4.7 GB if kept). Forms marked "eligible" and the state bridge forms (BB-0176 to BB-0200) pay.
- Register points can be in a river (Whitescarver Hall); the old nomination grid reference on the 1927 datum was right.
- services.wvgis.wvu.edu .../wv_imagery_WVGISTC_leaf_off_mosaic/MapServer/export found a truss and a furnace that leaves hide.
- adaland.org answers 403 to page.py: left alone.
