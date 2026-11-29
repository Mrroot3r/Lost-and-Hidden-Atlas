# ak_tdwn: Alaska: Seward, Nome, Panhandle and Bristol Bay
state: Alaska
region: ak
date: 2026-11-29
places: 15
file: data_ak_tdwn.py

## What this batch is
Fifteen National Register listings spread across Alaska: Seward (hotel, church, depot, house), Cooper Landing, Nanwalek, Nome and the Nome-Council Highway (dredge, two roadhouses, saloon), Teller, Pilgrim Hot Springs, Angoon, Naknek and Cape Spencer. Read with tools/form.py (the Park Service record and form) and Wikipedia (tools/wiki_raw.py). Not checked: any managing body's page (none was opened), so hours are "not checked" and no place is marked open at set times except the Van Gilder Hotel (a working hotel, hours "?"); nothing was checked on the ground; ownership of most places; ways to reach the village churches. Pins: the Register point for the Seward Depot fell in the bay, so the street-address lookup (agrees with Wikipedia) is used. Cape Nome Roadhouse, Solomon Roadhouse, the Naknek chapel and Pilgrim Hot Springs are `prec='area'`: the aerial showed no building on the published coordinate and the pin notes say so. The Naknek chapel in particular was not found on the aerial at either the Register's or Wikipedia's point. Pictures: Wikipedia supplies 12; the Naknek chapel has a public-domain survey photograph chosen from Commons (tools/pics_xxbv.py); the others had nothing.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Alaska Nellie's Homestead | Lawing, Kenai Peninsula (60.40095, -149.36101) | Register listing 75002159; Wikipedia says the roadhouse was lost in the 1960s, other buildings remain, it was a bed and breakfast and was later vacated, and was on the state's ten most endangered list in 1998 | Which buildings stand now, who owns it |
| Brown & Hawkins Store | Seward (60.10217, -149.44079) | Founded 1904, oldest continuously run business in Seward; its owners announced in 2013 that they were retiring | Whether it still trades |
| Government Cable Office | Seward (60.10367, -149.43775) | Army Signal Corps telegraph office of 1905, in government hands to 1961 | Present use; the Wikipedia article was only half read |
| Thorn-Stingley House | Homer (59.65511, -151.50507) | Register listing 01000023 | No Wikipedia article; the Register form was not read |
| Swetman House, Lauritsen Cabin, Johnson Trapline Cabin, Holm Cabin, Berg Cabin, Soldotna Post Office, Cooper Landing Historic District | Kenai Peninsula | Register listings, not read | Everything but the name |
| Hasselborg and other Forest Service shelter cabins | Admiralty Island near Angoon | About sixteen Register listings of backcountry cabins | Forest Service access and booking pages, which were not read |

## Tips
- tools/gaps.py printed the Discovery Saloon at 65.39788 (a typo for 64.49788); Wikipedia's point was used.
- The Register's own point for Seward Depot is in the water; tools/geo.py on the street address gave the right spot.
- tools/photo_find.py look lists survey photographs with distances from the pin: for the Naknek chapel they were 201 m from the Register point, which says the Register point is off (the direction is not given).
- The eff list has no "air" or "ferry" word; for villages with no road I used 'boat'.
