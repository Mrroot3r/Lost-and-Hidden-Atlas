# ar_bxhr: Arkansas: Pike County, around Murfreesboro
state: Arkansas
region: ar
date: 2026-12-28
places: 15
file: data_ar_bxhr.py

## What this batch is
Fifteen places in Pike County: Murfreesboro, Delight, Glenwood, Langley and Daisy. Thirteen are on the map; the Self
Creek Bridge (1949) and the Langley Rock Gymnasium (1950-51) are behind the outside-the-rule switch. Read from National
Register forms (tools/form.py), the Encyclopedia of Arkansas, the state preservation survey and bridge map, park and
library pages, and Commons photographs. Pins were checked on USDA aerials of July 2025 (the trestle and Chaney Creek
Bridge also on older years). Eleven have a picture; the Mauney House, Chaney Creek Bridge, Rock Creek Trestle and the
gymnasium do not. NOT checked: nothing was seen on the ground; parking only at Crater of Diamonds; hours only for the
diamond park and the Delight library; who owns the private houses now; the trestle's date and whether trains use it;
whether the Delight library is the bank on the 1913 map; dates for the Lamb store and Delight school.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| O'Neel-Blackburn House | near Daisy, AR | National Register 76000446 | no form online, address restricted |
| Antoine jail | Antoine, AR | State survey PI0036 | only an equipment yard at the point on the July 2025 aerial |
| More Feed Barn; Buford Hendrix Store | Antoine, AR | State survey calls them eligible | no description or photograph |
| Antoine River railroad trestle (1908) | Antoine, AR | Encyclopedia of Arkansas says remains stand | position |
| Delight jail | Delight, AR | State survey PI0080 | description, photograph |
| Two-storey brick store | downtown Delight, AR | Commons "Downtown Delight, AR 001.jpg" | address |
| Old two-front painted building ("House of Guitars") | Glenwood, AR | seen in a photograph | position, date |
| Old gas station, bulk oil station, tourist court | Glenwood, AR | State survey PI0031, PI0057, PI0032 | photograph, what still stands |
| Stone building at Newhope | Newhope, AR | State survey PI0067; two buildings at the point | which one, a photograph |
| Pisgah Church of Christ | Pike County, AR | State survey PI0038; a small building on the aerial | photograph, date |
| Harrison house | Billstown, AR | State survey PI0039 | description, photograph |
| Kirby Fire Lookout | Kirby, AR | State survey PI0046 | no tower visible on the July 2025 aerial |
| Royston mill site | Pike County, AR | wooden dam base said to show at low water | position |
| Old cinnabar mines | round Lake Greeson | mercury was mined in the area | a named mine with a position |

## Tips
- The state preservation web map (arcgis item e9040629adab4162bd21b7dde5a5702d) holds its bridge list with build date, builder and owner; it found the 1928 Chaney Creek Bridge.
- tools/off.py places are not in build/sites.json, so photo_find.py cannot see them: put them back, set the picture, take them off again.
- Commons has 1913 and 1919 Sanborn maps of Murfreesboro and Glenwood and a 1913 one of Delight; Murfreesboro's courthouse square could make a town entry.
