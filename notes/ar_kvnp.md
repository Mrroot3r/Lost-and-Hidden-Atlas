# ar_kvnp: Arkansas: Lawrence County
state: Arkansas
region: ar
date: 2026-12-28
places: 20
file: data_ar_kvnp.py

## What this batch is
Lawrence County: six places in Powhatan Historic State Park beside the courthouse already on the map, Portia, Imboden,
Walnut Ridge, Black Rock, Smithville, Clover Bend, the Cache River truss and the abandoned concrete US 67. Read from
National Register records and forms, the Encyclopedia of Arkansas, Arkansas State Parks' page and Powhatan park map,
the Historical Marker Database, LocalWiki and Wikimedia Commons. Every place has a photograph. Pins were checked on
2025 aerials. Not checked: anything on the ground, present owners of the Portia buildings and the Commandant's House,
parking away from Powhatan, service times and opening hours outside the park, and whether the Walnut Ridge depot still
serves trains. National Register listings left out as too late: the 1965-66 county courthouse and the 1949 US 63 bridge.

## Leads
Places read about and not finished.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Alice French House | Lawrence County, AR | National Register 76000425; the form on file is a placeholder | Where it stands and whether it still does |
| Dr. F.W. Buercklin House | 104 Main St, Portia, AR (36.08755, -91.06701) | National Register record gives 1880; white frame house on a Commons photo; a private home | A source that says anything about it (the form served is for another building) |
| Army Flying School Building 29 (hangar) | Walnut Ridge airport, AR | National Register 12000856, a 1942 metal hangar | Whether it stands and whether it can be seen |
| Scott, Mt. Zion and Bethel cemeteries | Lawrence County, AR | National Register 100001009, 100006610 and 11000354 | Not researched |

## Tips
- tools/form.py said listing 03000397 had been removed from the Register; it had read the form's unticked "removed" box.
- tools/form.py served a Nebraska nomination as the form for Arkansas listing 98000882.
- Bridge grid references on older Arkansas forms are on the 1927 datum: add about 210 m to the north in this county.
- Commons pictures named "Powhatan Historic State Park Powhatan AR ###" and "Black Rock, AR ###" carry no position, so
  tools/photo_find.py mostly misses them: search by title.
