# lplod_conu: Lodge halls, Colorado, New Mexico, Utah and Nevada
state: Colorado, Nevada, New Mexico, Utah
region: co, nm, nv, ut
date: 2026-12-23
places: 29
file: data_lplod_conu.py

## What this batch is

Twenty-nine lodge buildings from Wikipedia's lists of Masonic, Odd Fellows, Elks and Grange buildings: 21 in Colorado, 3 in New Mexico, 3 in Utah and 2 in Nevada. Three of them go by what they were built as: a bank (Castle Rock), a school (Springfield) and a house (Park City). For 21 of them a National Register form was read, their own or their historic district's; the others rest on History Colorado, SAH Archipedia, the Denver Architecture Foundation, a lodge's own page or a local history page. Every pin was looked at on satellite pictures. Not checked: brick color for the places marked "?", current use of Castle Rock, Trinidad, Beaver, Yerington and De Beque, whether the Elks are still in the Idaho Springs building, and parking anywhere. Gallup's pin is on one of two buildings side by side and should be checked against the house number. One row was left out: an Odd Fellows building in Boulder, for which nothing was found in a quick try.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Odd Fellows Hall (Wildflower Tack Shop), 122 Main Street | Elizabeth, Colorado | 1897, red brick with a false front and stepped brickwork; the Odd Fellows still used the upstairs (https://sah-archipedia.org/node/8628) | A position checked on the aerial, and what is on the ground floor now |

## Tips

- Wikipedia's coordinates were wrong for Franktown (a horse center to the north), Nevadaville (some 400 m), Yerington (about 600 m) and Austin (the wrong street). House numbers in OpenStreetMap and the Register form's lot measurements settled them.
- The Census address geocoder answers from the shell and helps with house numbers in western towns, though it only interpolates along the street.
- `facts.py` takes several wall materials only with a semicolon between them, and rhyolite has to go in as "stone".
- History Colorado, SAH Archipedia and New Mexico Magazine do not open from the shell.
- Las Vegas, New Mexico: two details (the lodge keeps the upper floors, and the yearly house tour) come from an article in New Mexico Magazine whose address was not kept, so the entry names it without a link.
